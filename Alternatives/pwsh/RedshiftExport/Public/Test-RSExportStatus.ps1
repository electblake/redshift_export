function Test-RSExportStatus {
  [CmdletBinding()]
  param(
    [string]$StatementId,
    [int]$MaxStatements = 20,
    [int]$MaxObjects = 200
  )

  $bucketName = $RedshiftExportConfig.UnloadBucketName
  $prefix = $RedshiftExportConfig.UnloadPrefix
  $normalizedPrefix = if ([string]::IsNullOrWhiteSpace($prefix)) { "" } else { "$($prefix.Trim('/'))/" }

  $statementItems = @()
  if ($StatementId) {
    $statementRaw = aws redshift-data describe-statement --id $StatementId --output json 2>$null
    if ($LASTEXITCODE -eq 0 -and $statementRaw) {
      $statementItems = @($statementRaw | ConvertFrom-Json)
    }
  } else {
    $listRaw = aws redshift-data list-statements --max-results $MaxStatements --output json 2>$null
    if ($LASTEXITCODE -eq 0 -and $listRaw) {
      $statementItems = @(
        @((ConvertFrom-Json $listRaw).Statements) |
          Where-Object { $_.QueryString -match '^\s*UNLOAD\b' } |
          Sort-Object -Property CreatedAt -Descending
      )
    }
  }

  $s3Params = @(
    "s3api", "list-objects-v2",
    "--bucket", $bucketName,
    "--max-keys", $MaxObjects,
    "--output", "json"
  )
  if ($normalizedPrefix) {
    $s3Params += @("--prefix", $normalizedPrefix)
  }

  $bucketAccessible = $false
  $s3Objects = @()
  $s3Raw = aws @s3Params 2>$null
  if ($LASTEXITCODE -eq 0 -and $s3Raw) {
    $bucketAccessible = $true
    $s3Response = $s3Raw | ConvertFrom-Json
    if ($s3Response.Contents) {
      $s3Objects = @($s3Response.Contents | Sort-Object -Property LastModified -Descending)
    }
  }

  $latestObject = @($s3Objects)[0]
  $totalBytes = if ($s3Objects.Count -gt 0) {
    [int64](($s3Objects | Measure-Object -Property Size -Sum).Sum)
  } else {
    [int64]0
  }

  $statusCounts = @()
  if ($statementItems.Count -gt 0 -and $statementItems[0].PSObject.Properties.Name -contains "Status") {
    $statusCounts = @(
      $statementItems |
        Group-Object -Property Status |
        Sort-Object -Property Count -Descending |
        ForEach-Object {
          [PSCustomObject]@{
            Status = $_.Name
            Count  = $_.Count
          }
        }
    )
  }

  [PSCustomObject]@{
    BucketName            = $bucketName
    Prefix                = $normalizedPrefix
    BucketAccessible      = $bucketAccessible
    ObjectCount           = $s3Objects.Count
    TotalBytes            = $totalBytes
    LatestObjectKey       = if ($latestObject) { $latestObject.Key } else { $null }
    LatestObjectTimestamp = if ($latestObject) { $latestObject.LastModified } else { $null }
    StatementCount        = $statementItems.Count
    StatementStatusCounts = $statusCounts
    Statements            = $statementItems
    Objects               = $s3Objects
  }
}
