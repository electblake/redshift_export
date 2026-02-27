$runId = Get-Date -Format 'yyyyMMdd-HHmmss'
$prefix = "redshift-backup/$runId"
$localOutputDir = Join-Path -Path $PSScriptRoot -ChildPath ("exports/redshift-backup-" + $runId)

$tables = @(
  Get-Content -LiteralPath (Join-Path -Path $PSScriptRoot -ChildPath 'backofffice-prod-tables.json') -Raw |
    ConvertFrom-Json |
    Where-Object {
      ($_.type -eq 'TABLE' -or $_.type -eq 'EXTERNAL TABLE') -and
      $_.schema -ne 'pg_catalog' -and
      $_.schema -ne 'information_schema'
    } |
    Sort-Object schema, name -Unique
)

New-Item -ItemType Directory -Path $localOutputDir -Force | Out-Null

foreach ($table in $tables) {
  $schemaName = [string]$table.schema
  $tableName = [string]$table.name

  $quotedSchema = '"' + $schemaName.Replace('"', '""') + '"'
  $quotedTable = '"' + $tableName.Replace('"', '""') + '"'

  $s3Target = "s3://redshift-export-pwsh-403888327586-20260224194713/$prefix/$schemaName/$tableName/part_"
  $escapedTarget = $s3Target.Replace("'", "''")

  $sql = @"
UNLOAD ('SELECT * FROM $quotedSchema.$quotedTable')
TO '$escapedTarget'
IAM_ROLE 'arn:aws:iam::403888327586:role/lambda-s3-redshift-role'
FORMAT AS PARQUET
ALLOWOVERWRITE
PARALLEL ON;
"@

  Write-Host "UNLOAD $schemaName.$tableName"

  $statementId = (
    aws --no-cli-pager --region us-east-1 redshift-data execute-statement --cluster-identifier northone-backoffice-core-prod-redshiftcluster-1fgeptaajucrt --database backoffice-prod --db-user northone --sql $sql --output json |
      ConvertFrom-Json
  ).Id

  $status = ''
  while ($status -ne 'FINISHED' -and $status -ne 'FAILED' -and $status -ne 'ABORTED') {
    Start-Sleep -Seconds 3
    $status = (
      aws --no-cli-pager --region us-east-1 redshift-data describe-statement --id $statementId --output json |
        ConvertFrom-Json
    ).Status
  }

  Write-Host "STATUS $schemaName.$tableName => $status"
}

$sourcePrefix = "s3://redshift-export-pwsh-403888327586-20260224194713/$prefix/"
aws --no-cli-pager --region us-east-1 s3 sync $sourcePrefix $localOutputDir --only-show-errors

Write-Host "Local path: $localOutputDir"
Write-Host "S3 prefix: $sourcePrefix"
