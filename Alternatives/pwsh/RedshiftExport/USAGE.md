# Usage

## Select one table and export it

Run this from the `Redshift` directory.

~~~powershell
Import-Module ./RedshiftExport/RedshiftExport.psd1 -Force

New-RSExport | Out-Null

$cluster = (Get-RSCluster)[0]
if (-not $cluster) {
  throw "No clusters returned by Get-RSCluster."
}

$table = (Get-RSTable -ClusterIdentifier $cluster.ClusterIdentifier -Database $cluster.DBName -DbUser $cluster.MasterUsername)[0]
if (-not $table) {
  throw "No tables returned by Get-RSTable for cluster '$($cluster.ClusterIdentifier)'."
}

$tableName = "$($table.schema).$($table.name)"

$result = Export-RSTable -ClusterIdentifier $cluster.ClusterIdentifier -Database $cluster.DBName -DbUser $cluster.MasterUsername -TableName $tableName
$result

$status = Test-RSExportStatus -StatementId $result.Id
$status
~~~
