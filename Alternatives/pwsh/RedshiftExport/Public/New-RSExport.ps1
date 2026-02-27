function New-RSExport {
  [CmdletBinding()]
  param(
    [string]$Region = "us-east-1"
  )

  $BucketName = $RedshiftExportConfig.UnloadBucketName
  $RoleName = $RedshiftExportConfig.NamePrefix

  $bucketExists = $null -ne (aws s3api head-bucket --bucket $BucketName 2>$null)
  $roleExists = $null -ne (aws iam get-role --role-name $RoleName 2>$null)

  @(
    [PSCustomObject]@{ Resource = "S3 Bucket"; Name = $BucketName; Status = if ($bucketExists) { "exists" } else { "new" } }
    [PSCustomObject]@{ Resource = "IAM Role"; Name = $RoleName; Status = if ($roleExists) { "exists" } else { "new" } }
    [PSCustomObject]@{ Resource = "IAM Policy"; Name = "$($RoleName)-S3"; Status = if ($roleExists) { "exists" } else { "new" } }
  ) | Format-Table -AutoSize

  if ($bucketExists -and $roleExists) {
    Write-Output "Setup already complete."
    return @{
      BucketName = $BucketName
      RoleName   = $RoleName
      Region     = $Region
      RoleArn    = (aws iam get-role --role-name $RoleName --query 'Role.Arn' --output text)
    }
  }

  if (-not $bucketExists) {
    aws s3 mb "s3://$BucketName" --region $Region > $null
  }
  
  if (-not $roleExists) {
    $trustPolicy = @{
      Version   = "2012-10-17"
      Statement = @(@{
          Effect    = "Allow"
          Principal = @{ Service = "redshift.amazonaws.com" }
          Action    = "sts:AssumeRole"
        })
    } | ConvertTo-Json -Compress
    
    aws iam create-role --role-name $RoleName --assume-role-policy-document $trustPolicy > $null
    
    $s3Policy = @{
      Version   = "2012-10-17"
      Statement = @(@{
          Effect   = "Allow"
          Action   = @("s3:PutObject", "s3:AbortMultipartUpload", "s3:ListBucket")
          Resource = @("arn:aws:s3:::$BucketName", "arn:aws:s3:::$BucketName/*")
        })
    } | ConvertTo-Json -Compress
    
    aws iam put-role-policy --role-name $RoleName --policy-name "$($RoleName)-S3" --policy-document $s3Policy > $null
  }

  Write-Output "Setup complete."
  
  @{
    BucketName = $BucketName
    RoleName   = $RoleName
    Region     = $Region
    RoleArn    = (aws iam get-role --role-name $RoleName --query 'Role.Arn' --output text)
  }
}
