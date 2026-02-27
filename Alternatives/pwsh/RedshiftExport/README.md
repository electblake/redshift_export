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

- `New-RSExport`: ensures module-managed S3 bucket/role resources exist
- `Test-RSExport`: verifies module-managed S3 bucket/role resources
- `Get-RSCluster`: wraps `aws redshift describe-clusters`
- `Get-RSTable`: wraps `aws redshift-data list-tables`
- `Export-RSTable`: wraps `aws redshift-data execute-statement` for `UNLOAD` using module-managed bucket/role
- `Test-RSExportStatus`: lists UNLOAD objects in S3 and statement status

## Examples

### List provisioned Redshift clusters

```powershell
Get-RSCluster
```

### Run UNLOAD on a provisioned cluster

```powershell
New-RSExport | Out-Null

Export-RSTable \
  -ClusterIdentifier my-cluster \
  -Database dev \
  -DbUser awsuser \
  -TableName public.orders
```

### Check status and list `unloads` bucket objects

```powershell
$result = Export-RSTable \
  -ClusterIdentifier my-cluster \
  -Database dev \
  -DbUser awsuser \
  -TableName public.orders

Test-RSExportStatus -StatementId $result.Id
```
