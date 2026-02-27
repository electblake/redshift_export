$bucket = 'redshift-export-pwsh-403888327586-20260224194713'
$region = 'us-east-1'
$prefix = 'redshift-backup/'
$localRoot = Join-Path -Path $PSScriptRoot -ChildPath 'exports'

if (-not (Get-Command aws -ErrorAction SilentlyContinue)) {
  Write-Host 'AWS CLI is not installed or not in PATH.'
  exit 1
}

if (-not (Test-Path -LiteralPath $localRoot)) {
  New-Item -ItemType Directory -Path $localRoot -Force | Out-Null
}

$runStats = @()
$tablesByRun = @{}
$totalObjects = 0
$totalBytes = [int64]0

$menu = @(
  [PSCustomObject]@{ key = 'S'; action = 'Scan'; detail = 'Scan S3 and summarize runs' },
  [PSCustomObject]@{ key = 'T'; action = 'Tables'; detail = 'Show per-table counts/sizes for one run' },
  [PSCustomObject]@{ key = 'R'; action = 'Run Download'; detail = 'Download full run' },
  [PSCustomObject]@{ key = 'A'; action = 'Table Download'; detail = 'Download one schema.table' },
  [PSCustomObject]@{ key = 'M'; action = 'Summary'; detail = 'Show last summary again' },
  [PSCustomObject]@{ key = 'X'; action = 'Exit'; detail = 'Quit' }
)

Write-Host 'S3 Export Monitor'
Write-Host "Bucket: $bucket"
Write-Host "Prefix: $prefix"
Write-Host "Local exports: $localRoot"

$start = (Read-Host 'Type C to continue or X to exit').Trim().ToUpperInvariant()
if ($start -eq 'X') {
  exit 0
}

while ($true) {
  Write-Host ''
  $menu | Format-Table -AutoSize
  $choice = (Read-Host 'Choose action key').Trim().ToUpperInvariant()

  switch ($choice) {
    'S' {
      Write-Host ''
      Write-Host 'Checking bucket access...'
      aws --no-cli-pager --region $region s3api head-bucket --bucket $bucket | Out-Null

      Write-Host 'Reading object metadata from S3...'
      $objects = @(
        aws --no-cli-pager --region $region s3api list-objects-v2 --bucket $bucket --prefix $prefix --query "Contents[].{Key:Key,Size:Size}" --output json |
          ConvertFrom-Json
      )

      $runMap = @{}
      $totalObjects = 0
      $totalBytes = [int64]0

      foreach ($obj in $objects) {
        $key = [string]$obj.Key
        $size = [int64]$obj.Size

        $totalObjects++
        $totalBytes += $size

        $parts = $key.Split('/')
        if ($parts.Count -lt 5) {
          continue
        }

        if ($parts[0] -ne 'redshift-backup') {
          continue
        }

        $runId = $parts[1]
        $schemaName = $parts[2]
        $tableName = $parts[3]

        if ([string]::IsNullOrWhiteSpace($runId) -or [string]::IsNullOrWhiteSpace($schemaName) -or [string]::IsNullOrWhiteSpace($tableName)) {
          continue
        }

        if (-not $runMap.ContainsKey($runId)) {
          $runMap[$runId] = @{
            s3_files = 0
            s3_bytes = [int64]0
            tables = @{}
          }
        }

        $runMap[$runId].s3_files += 1
        $runMap[$runId].s3_bytes += $size

        $tableKey = "$schemaName.$tableName"
        if (-not $runMap[$runId].tables.ContainsKey($tableKey)) {
          $runMap[$runId].tables[$tableKey] = @{
            schema = $schemaName
            table = $tableName
            s3_files = 0
            s3_bytes = [int64]0
          }
        }

        $runMap[$runId].tables[$tableKey].s3_files += 1
        $runMap[$runId].tables[$tableKey].s3_bytes += $size
      }

      $runStats = @()
      $tablesByRun = @{}

      foreach ($runId in ($runMap.Keys | Sort-Object)) {
        $tableRows = @()
        foreach ($tableKey in ($runMap[$runId].tables.Keys | Sort-Object)) {
          $tableData = $runMap[$runId].tables[$tableKey]
          $tableRows += [PSCustomObject]@{
            schema = $tableData.schema
            table = $tableData.table
            s3_files = $tableData.s3_files
            s3_mb = [math]::Round([double]$tableData.s3_bytes / 1MB, 2)
          }
        }

        $tablesByRun[$runId] = $tableRows

        $localRunPath = Join-Path -Path $localRoot -ChildPath ("redshift-backup-" + $runId)
        $localDownloaded = Test-Path -LiteralPath $localRunPath
        $localFiles = 0
        $localBytes = [int64]0

        if ($localDownloaded) {
          $localAllFiles = @(Get-ChildItem -LiteralPath $localRunPath -File -Recurse)
          $localFiles = $localAllFiles.Count
          if ($localFiles -gt 0) {
            $localBytes = [int64](($localAllFiles | Measure-Object -Property Length -Sum).Sum)
          }
        }

        $runStats += [PSCustomObject]@{
          run = $runId
          tables = $tableRows.Count
          s3_files = $runMap[$runId].s3_files
          s3_gb = [math]::Round([double]$runMap[$runId].s3_bytes / 1GB, 2)
          local = $(if ($localDownloaded) { 'YES' } else { 'NO' })
          local_files = $localFiles
          local_gb = [math]::Round([double]$localBytes / 1GB, 2)
        }
      }

      Write-Host ''
      Write-Host 'Bucket exists: YES'
      Write-Host "Total objects under prefix: $totalObjects"
      Write-Host "Total size under prefix (GB): $([math]::Round([double]$totalBytes / 1GB, 2))"
      Write-Host "Runs found: $($runStats.Count)"
      Write-Host ''

      if ($runStats.Count -gt 0) {
        $runStats | Format-Table -AutoSize
      }
      else {
        Write-Host 'No runs found under prefix.'
      }

      Read-Host 'Press Enter to continue' | Out-Null
      continue
    }

    'T' {
      if ($runStats.Count -eq 0) {
        Write-Host 'No scan data loaded yet. Run Scan first.'
        Read-Host 'Press Enter to continue' | Out-Null
        continue
      }

      $runId = Read-Host 'Enter run id (example: 20260225-123456)'

      if (-not $tablesByRun.ContainsKey($runId)) {
        Write-Host 'Run not found in last scan.'
        Read-Host 'Press Enter to continue' | Out-Null
        continue
      }

      $localRunPath = Join-Path -Path $localRoot -ChildPath ("redshift-backup-" + $runId)
      $tableRows = @($tablesByRun[$runId] | Sort-Object schema, table)
      $tableDisplay = @()

      foreach ($row in $tableRows) {
        $localTablePath = Join-Path -Path (Join-Path -Path $localRunPath -ChildPath $row.schema) -ChildPath $row.table
        $localExists = Test-Path -LiteralPath $localTablePath
        $localFiles = 0
        $localBytes = [int64]0

        if ($localExists) {
          $localTableFiles = @(Get-ChildItem -LiteralPath $localTablePath -File -Recurse)
          $localFiles = $localTableFiles.Count
          if ($localFiles -gt 0) {
            $localBytes = [int64](($localTableFiles | Measure-Object -Property Length -Sum).Sum)
          }
        }

        $tableDisplay += [PSCustomObject]@{
          schema = $row.schema
          table = $row.table
          s3_files = $row.s3_files
          s3_mb = $row.s3_mb
          local = $(if ($localExists) { 'YES' } else { 'NO' })
          local_files = $localFiles
          local_mb = [math]::Round([double]$localBytes / 1MB, 2)
        }
      }

      Write-Host ''
      Write-Host "Run: $runId"
      Write-Host "Tables in run: $($tableDisplay.Count)"
      $tableDisplay | Format-Table -AutoSize

      Read-Host 'Press Enter to continue' | Out-Null
      continue
    }

    'R' {
      $runId = Read-Host 'Enter run id to download'
      $source = "s3://$bucket/$prefix$runId/"
      $target = Join-Path -Path $localRoot -ChildPath ("redshift-backup-" + $runId)

      Write-Host "Downloading run: $source"
      Write-Host "To local path: $target"
      aws --no-cli-pager --region $region s3 sync $source $target --only-show-errors

      Write-Host 'Run download complete.'
      Read-Host 'Press Enter to continue' | Out-Null
      continue
    }

    'A' {
      $runId = Read-Host 'Enter run id'
      $tableRef = Read-Host 'Enter table as schema.table'

      if (-not $tableRef.Contains('.')) {
        Write-Host 'Invalid format. Use schema.table'
        Read-Host 'Press Enter to continue' | Out-Null
        continue
      }

      $parts = $tableRef.Split('.', 2)
      $schemaName = $parts[0]
      $tableName = $parts[1]

      $source = "s3://$bucket/$prefix$runId/$schemaName/$tableName/"
      $target = Join-Path -Path (Join-Path -Path $localRoot -ChildPath ("redshift-backup-" + $runId)) -ChildPath (Join-Path -Path $schemaName -ChildPath $tableName)

      Write-Host "Downloading table: $source"
      Write-Host "To local path: $target"
      aws --no-cli-pager --region $region s3 sync $source $target --only-show-errors

      Write-Host 'Table download complete.'
      Read-Host 'Press Enter to continue' | Out-Null
      continue
    }

    'M' {
      Write-Host ''
      if ($runStats.Count -eq 0) {
        Write-Host 'No scan data loaded yet. Run Scan first.'
      }
      else {
        Write-Host "Bucket: $bucket"
        Write-Host "Total objects under prefix: $totalObjects"
        Write-Host "Total size under prefix (GB): $([math]::Round([double]$totalBytes / 1GB, 2))"
        Write-Host "Runs found: $($runStats.Count)"
        Write-Host ''
        $runStats | Format-Table -AutoSize
      }

      Read-Host 'Press Enter to continue' | Out-Null
      continue
    }

    'X' {
      break
    }

    default {
      Write-Host 'Invalid key. Use S, T, R, A, M, or X.'
      Read-Host 'Press Enter to continue' | Out-Null
      continue
    }
  }
}
