function Get-RSTable {
  [CmdletBinding()]
  param(
    [Parameter(Mandatory)]
    [string]$ClusterIdentifier,
        
    [Parameter(Mandatory)]
    [string]$Database,
        
    [Parameter(Mandatory)]
    [string]$DbUser
  )

  Write-Progress -Activity "Querying Redshift" -Status "Listing tables for $Database" -CurrentOperation "Cluster: $ClusterIdentifier"
  
  $awsParams = @("redshift-data", "list-tables", "--output", "json")
  $awsParams += @("--cluster-identifier", $ClusterIdentifier)
  $awsParams += @("--database", $Database)
  $awsParams += @("--db-user", $DbUser)
    
  $result = @(aws @awsParams | ConvertFrom-Json).Tables
  
  Write-Progress -Activity "Querying Redshift" -Completed
  
  $result
}
