function Test-RSExport {
  [CmdletBinding()]
  param()

  $BucketName = $RedshiftExportConfig.UnloadBucketName
  $RoleName = $RedshiftExportConfig.NamePrefix

  aws s3api head-bucket --bucket $BucketName 2>$null | Out-Null
  $bucketExists = $LASTEXITCODE -eq 0

  aws iam get-role --role-name $RoleName --output json 2>$null | Out-Null
  $roleExists = $LASTEXITCODE -eq 0

  $policyName = "$($RoleName)-S3"
  $policyExists = $false

  if ($roleExists) {
    aws iam get-role-policy --role-name $RoleName --policy-name $policyName 2>$null | Out-Null
    $policyExists = $LASTEXITCODE -eq 0
  }

  @(
    [PSCustomObject]@{
      ResourceType = "S3 Bucket"
      TargetName   = $BucketName
      Status       = if ($bucketExists) { "Exists" } else { "Missing" }
    }
    [PSCustomObject]@{
      ResourceType = "IAM Role"
      TargetName   = $RoleName
      Status       = if ($roleExists) { "Exists" } else { "Missing" }
    }
    [PSCustomObject]@{
      ResourceType = "IAM Role Policy"
      TargetName   = $policyName
      Status       = if ($policyExists) { "Exists" } else { "Missing" }
    }
  )
}
