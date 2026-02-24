@{
    RootModule = 'RedshiftExport.psm1'
    ModuleVersion = '0.1.0'
    GUID = '515f68a6-b95a-4fcc-97aa-77121a86dedc'
    Author = 'electblake'
    CompanyName = 'electblake'
    Copyright = '(c) electblake. All rights reserved.'
    Description = 'PowerShell module for Redshift exports using AWS CLI UNLOAD commands.'
    PowerShellVersion = '7.0'
    CompatiblePSEditions = @('Core')

    FunctionsToExport = @(
        'Get-Redshift',
        'Export-Redshift'
    )

    CmdletsToExport = @()
    VariablesToExport = @()
    AliasesToExport = @()

    PrivateData = @{
        PSData = @{
            Tags = @('AWS', 'Redshift', 'UNLOAD', 'Export', 'PowerShell')
            ProjectUri = 'https://github.com/electblake/PowerShell-RedshiftExport'
            ReleaseNotes = 'Initial 0.1.0 release with Get-Redshift and Export-Redshift.'
        }
    }
}
