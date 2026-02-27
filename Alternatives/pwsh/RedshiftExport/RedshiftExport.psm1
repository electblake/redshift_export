Set-StrictMode -Version Latest

$RedshiftExportConfig = @{
    NamePrefix         = "redshift-export-pwsh"
    UnloadBucketName   = "unloads"
    UnloadPrefix       = ""
    DefaultIamRoleArn  = ""
}

$publicScripts = Get-ChildItem -Path (Join-Path -Path $PSScriptRoot -ChildPath 'Public') -Filter '*.ps1' -File -ErrorAction SilentlyContinue | Sort-Object -Property Name
foreach ($script in $publicScripts) {
    . $script.FullName
}

if ($publicScripts.Count -gt 0) {
    Export-ModuleMember -Function $publicScripts.BaseName
}
