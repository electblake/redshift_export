# RedshiftExport

PowerShell module for exporting Redshift data with `UNLOAD` through AWS CLI.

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

- `Get-Redshift`
- `Export-Redshift`

## Examples

### List provisioned Redshift clusters

```powershell
Get-Redshift
```

### List Redshift Serverless workgroups

```powershell
Get-Redshift -Serverless
```

### Run an UNLOAD on a provisioned cluster

```powershell
Export-Redshift \
  -ClusterIdentifier my-cluster \
  -Database dev \
  -DbUser awsuser \
  -SelectSql "select * from public.orders" \
  -S3Uri "s3://my-bucket/exports/orders_" \
  -IamRoleArn "arn:aws:iam::123456789012:role/MyRedshiftRole" \
  -Format PARQUET \
  -AllowOverwrite \
  -Wait
```

### Run an UNLOAD on Redshift Serverless

```powershell
Export-Redshift \
  -WorkgroupName my-workgroup \
  -Database dev \
  -SecretArn "arn:aws:secretsmanager:us-east-1:123456789012:secret:redshift/dev" \
  -SelectSql "select * from public.orders" \
  -S3Uri "s3://my-bucket/exports/orders_" \
  -IamRoleArn "arn:aws:iam::123456789012:role/MyRedshiftRole" \
  -Format CSV \
  -IncludeHeader \
  -Wait
```
