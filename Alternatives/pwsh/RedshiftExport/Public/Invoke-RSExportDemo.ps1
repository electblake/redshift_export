function Invoke-RSExportDemo {
  [CmdletBinding()]
  param()

  New-RSExport | Out-Null

  $cluster = @(Get-RSCluster)[0]
  if (-not $cluster) {
    throw "No clusters returned by Get-RSCluster."
  }

  $table = @(Get-RSTable -ClusterIdentifier $cluster.ClusterIdentifier -Database $cluster.DBName -DbUser $cluster.MasterUsername)[0]
  if (-not $table) {
    throw "No tables returned by Get-RSTable for cluster '$($cluster.ClusterIdentifier)'."
  }

  $qualifiedTableName = "$($table.schema).$($table.name)"
  $exportResult = Export-RSTable -ClusterIdentifier $cluster.ClusterIdentifier -Database $cluster.DBName -DbUser $cluster.MasterUsername -TableName $qualifiedTableName

  [PSCustomObject]@{
    ClusterIdentifier = $cluster.ClusterIdentifier
    Database          = $cluster.DBName
    DbUser            = $cluster.MasterUsername
    TableName         = $qualifiedTableName
    S3Uri             = $exportResult.S3Uri
    IamRoleArn        = $exportResult.IamRoleArn
    StatementId       = $exportResult.Id
    ExportResult      = $exportResult
  }
}
