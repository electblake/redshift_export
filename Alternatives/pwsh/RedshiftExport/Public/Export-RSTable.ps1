function Export-RSTable {
  [CmdletBinding()]
  param(
    [Parameter(Mandatory)]
    [string]$ClusterIdentifier,
    
    [Parameter(Mandatory)]
    [string]$Database,
    
    [Parameter(Mandatory)]
    [string]$DbUser,
    
    [Parameter(Mandatory)]
    [string]$TableName
  )

  $safeTableName = $TableName -replace '[^a-zA-Z0-9_.-]', '_'
  $timestamp = Get-Date -Format "yyyyMMddHHmmss"
  $prefixRoot = if ([string]::IsNullOrWhiteSpace($RedshiftExportConfig.UnloadPrefix)) {
    ""
  } else {
    "$($RedshiftExportConfig.UnloadPrefix.Trim('/'))/"
  }
  $S3Uri = "s3://$($RedshiftExportConfig.UnloadBucketName)/$prefixRoot$safeTableName/$timestamp/part_"

  $IamRoleArn = $RedshiftExportConfig.DefaultIamRoleArn
  if ([string]::IsNullOrWhiteSpace($IamRoleArn)) {
    $IamRoleArn = aws iam get-role --role-name $RedshiftExportConfig.NamePrefix --query 'Role.Arn' --output text 2>$null
  }
  if ([string]::IsNullOrWhiteSpace($IamRoleArn) -or $IamRoleArn -eq "None") {
    throw "Unable to resolve IAM role ARN from module config. Run New-RSExport first or set RedshiftExportConfig.DefaultIamRoleArn."
  }

  $unloadSql = "UNLOAD (SELECT * FROM $TableName) TO '$S3Uri' IAM_ROLE '$IamRoleArn';"
  
  Write-Progress -Activity "Executing Redshift UNLOAD" -Status "Exporting $TableName" -CurrentOperation "Cluster: $ClusterIdentifier"
  
  $awsParams = @("redshift-data", "execute-statement", "--output", "json")
  $awsParams += @("--cluster-identifier", $ClusterIdentifier)
  $awsParams += @("--database", $Database)
  $awsParams += @("--db-user", $DbUser)
  $awsParams += @("--sql", $unloadSql)
  
  $result = aws @awsParams | ConvertFrom-Json

  if ($result) {
    $result | Add-Member -NotePropertyName S3Uri -NotePropertyValue $S3Uri -Force
    $result | Add-Member -NotePropertyName IamRoleArn -NotePropertyValue $IamRoleArn -Force
    $result | Add-Member -NotePropertyName BucketName -NotePropertyValue $RedshiftExportConfig.UnloadBucketName -Force
  }
  
  Write-Progress -Activity "Executing Redshift UNLOAD" -Completed
  
  $result
}
