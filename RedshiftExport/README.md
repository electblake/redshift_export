# RedshiftExport

PowerShell module with thin wrappers around AWS CLI Redshift commands.

Authentication is not managed by this module. Configure credentials in AWS CLI outside this module.

## Requirements

- PowerShell 7+
- AWS CLI available on `PATH`

## Install Dependencies with mise

```toml
[tools]
awscli = { version = "latest", symlink_bins = "true" }
pipx = "latest"
powershell = "7"
```

## Import Module

```powershell
Import-Module ./RedshiftExport.psd1 -Force
```

## Commands

- `Get-Redshift`: wraps `aws redshift describe-clusters`
- `Export-Redshift`: wraps `aws redshift-data execute-statement` for `UNLOAD`

## Examples

### List provisioned Redshift clusters

```powershell
Get-Redshift
```

### Run UNLOAD on a provisioned cluster

```powershell
Export-Redshift \
  -ClusterIdentifier my-cluster \
  -Database dev \
  -SelectSql "select * from public.orders" \
  -S3Uri "s3://my-bucket/exports/orders_" \
  -IamRoleArn "arn:aws:iam::123456789012:role/MyRedshiftRole"
```

### Run UNLOAD on Redshift Serverless

```powershell
Export-Redshift \
  -WorkgroupName my-workgroup \
  -Database dev \
  -SelectSql "select * from public.orders" \
  -S3Uri "s3://my-bucket/exports/orders_" \
  -IamRoleArn "arn:aws:iam::123456789012:role/MyRedshiftRole"
```
