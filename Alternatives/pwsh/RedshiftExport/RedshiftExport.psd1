@{
    RootModule           = 'RedshiftExport.psm1'
    ModuleVersion        = '0.1.0'
    GUID                 = '515f68a6-b95a-4fcc-97aa-77121a86dedc'
    Author               = 'electblake'
    CompanyName          = 'electblake'
    Copyright            = '(c) electblake. All rights reserved.'
    Description          = 'PowerShell module for Redshift exports using AWS CLI UNLOAD commands.'
    PowerShellVersion    = '7.0'
    CompatiblePSEditions = @('Core')

    FunctionsToExport    = @(
        'New-RSExport',
        'Test-RSExport',
        'Get-RSCluster',
        'Get-RSTable',
        'Export-RSTable',
        'Test-RSExportStatus',
        'Invoke-RSExportDemo'
    )

    CmdletsToExport      = @()
    VariablesToExport    = @()
    AliasesToExport      = @()

    PrivateData          = @{
        PSData = @{
            Tags         = @('AWS', 'Redshift', 'UNLOAD', 'Export', 'PowerShell')
            ProjectUri   = 'https://github.com/electblake/PowerShell-RedshiftExport'
            ReleaseNotes = 'Current cmdlets use module-managed UNLOAD bucket/role and include Test-RSExportStatus for S3/object status checks.'
        }
    }
}
