function Get-Redshift {
    [CmdletBinding(DefaultParameterSetName = 'Cluster')]
    param(
        [Parameter(ParameterSetName = 'Cluster')]
        [ValidateNotNullOrEmpty()]
        [string]$ClusterIdentifier,

        [Parameter(ParameterSetName = 'Serverless')]
        [switch]$Serverless,

        [Parameter(ParameterSetName = 'Serverless')]
        [ValidateNotNullOrEmpty()]
        [string]$WorkgroupName,

        [string]$Region,

        [switch]$RawOutput
    )

    $awsArgs = @()

    if ($PSCmdlet.ParameterSetName -eq 'Serverless') {
        if ([string]::IsNullOrWhiteSpace($WorkgroupName)) {
            $awsArgs += @('redshift-serverless', 'list-workgroups', '--output', 'json')
        }
        else {
            $awsArgs += @('redshift-serverless', 'get-workgroup', '--workgroup-name', $WorkgroupName, '--output', 'json')
        }
    }
    else {
        $awsArgs += @('redshift', 'describe-clusters', '--output', 'json')
        if (-not [string]::IsNullOrWhiteSpace($ClusterIdentifier)) {
            $awsArgs += @('--cluster-identifier', $ClusterIdentifier)
        }
    }

    if (-not [string]::IsNullOrWhiteSpace($Region)) {
        $awsArgs += @('--region', $Region)
    }

    $awsResult = & aws @awsArgs 2>&1
    $exitCode = $LASTEXITCODE
    $textResult = ($awsResult | ForEach-Object { $_.ToString() }) -join [Environment]::NewLine
    $textResult = $textResult.Trim()

    if ($exitCode -ne 0) {
        $joinedArgs = $awsArgs -join ' '
        throw "AWS CLI command failed with exit code ${exitCode}: aws $joinedArgs`n$textResult"
    }

    if ($RawOutput) {
        return $textResult
    }

    if ([string]::IsNullOrWhiteSpace($textResult)) {
        return $null
    }

    try {
        $textResult | ConvertFrom-Json -Depth 100
    }
    catch {
        throw "AWS CLI output could not be parsed as JSON. Raw output:`n$textResult"
    }
}
