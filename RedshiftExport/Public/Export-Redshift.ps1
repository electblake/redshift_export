function Export-Redshift {
    [CmdletBinding(DefaultParameterSetName = 'Cluster', SupportsShouldProcess = $true)]
    param(
        [Parameter(Mandatory)]
        [ValidateNotNullOrEmpty()]
        [string]$Database,

        [Parameter(Mandatory)]
        [ValidateNotNullOrEmpty()]
        [string]$SelectSql,

        [Parameter(Mandatory)]
        [ValidateNotNullOrEmpty()]
        [string]$S3Uri,

        [Parameter(Mandatory)]
        [ValidateNotNullOrEmpty()]
        [string]$IamRoleArn,

        [Parameter(Mandatory, ParameterSetName = 'Cluster')]
        [ValidateNotNullOrEmpty()]
        [string]$ClusterIdentifier,

        [Parameter(Mandatory, ParameterSetName = 'Serverless')]
        [ValidateNotNullOrEmpty()]
        [string]$WorkgroupName,

        [Parameter(ParameterSetName = 'Cluster')]
        [string]$DbUser,

        [string]$SecretArn,

        [ValidateSet('PARQUET', 'CSV', 'JSON')]
        [string]$Format = 'PARQUET',

        [ValidateNotNullOrEmpty()]
        [ValidateLength(1, 1)]
        [string]$Delimiter = ',',

        [switch]$IncludeHeader,

        [switch]$AllowOverwrite,

        [switch]$Manifest,

        [switch]$ParallelOff,

        [ValidateNotNullOrEmpty()]
        [string]$StatementName = 'RedshiftExport-Unload',

        [string]$Region,

        [switch]$Wait,

        [ValidateRange(1, 3600)]
        [int]$PollIntervalSeconds = 3,

        [switch]$PassThruSql,

        [switch]$RawOutput
    )

    if ($Wait -and $RawOutput) {
        throw 'The -Wait and -RawOutput switches cannot be used together.'
    }

    if ($Format -ne 'CSV') {
        if ($IncludeHeader) {
            throw 'The -IncludeHeader switch is only supported when -Format CSV is used.'
        }

        if ($Delimiter -ne ',') {
            throw 'The -Delimiter parameter is only supported when -Format CSV is used.'
        }
    }

    $escapedSelectSql = $SelectSql.Replace("'", "''")
    $escapedS3Uri = $S3Uri.Replace("'", "''")
    $escapedIamRoleArn = $IamRoleArn.Replace("'", "''")

    $unloadLines = @(
        "UNLOAD ('$escapedSelectSql')",
        "TO '$escapedS3Uri'",
        "IAM_ROLE '$escapedIamRoleArn'"
    )

    switch ($Format) {
        'PARQUET' {
            $unloadLines += 'FORMAT AS PARQUET'
        }
        'CSV' {
            $escapedDelimiter = $Delimiter.Replace("'", "''")
            $unloadLines += 'FORMAT AS CSV'
            $unloadLines += "DELIMITER AS '$escapedDelimiter'"
            if ($IncludeHeader) {
                $unloadLines += 'HEADER'
            }
        }
        'JSON' {
            $unloadLines += "FORMAT AS JSON 'auto'"
        }
    }

    if ($AllowOverwrite) {
        $unloadLines += 'ALLOWOVERWRITE'
    }

    if ($Manifest) {
        $unloadLines += 'MANIFEST'
    }

    if ($ParallelOff) {
        $unloadLines += 'PARALLEL OFF'
    }

    $unloadSql = ($unloadLines -join "`n")

    $targetName = if ($PSCmdlet.ParameterSetName -eq 'Serverless') {
        "Redshift serverless workgroup '$WorkgroupName'"
    }
    else {
        "Redshift cluster '$ClusterIdentifier'"
    }

    if (-not $PSCmdlet.ShouldProcess($targetName, 'Run UNLOAD via aws redshift-data execute-statement')) {
        return
    }

    $awsArgs = @(
        'redshift-data',
        'execute-statement',
        '--database',
        $Database,
        '--sql',
        $unloadSql,
        '--statement-name',
        $StatementName,
        '--output',
        'json'
    )

    if ($PSCmdlet.ParameterSetName -eq 'Serverless') {
        $awsArgs += @('--workgroup-name', $WorkgroupName)
    }
    else {
        $awsArgs += @('--cluster-identifier', $ClusterIdentifier)
        if (-not [string]::IsNullOrWhiteSpace($DbUser)) {
            $awsArgs += @('--db-user', $DbUser)
        }
    }

    if (-not [string]::IsNullOrWhiteSpace($SecretArn)) {
        $awsArgs += @('--secret-arn', $SecretArn)
    }

    if (-not [string]::IsNullOrWhiteSpace($Region)) {
        $awsArgs += @('--region', $Region)
    }

    $executeResultRaw = & aws @awsArgs 2>&1
    $executeExitCode = $LASTEXITCODE
    $executeText = ($executeResultRaw | ForEach-Object { $_.ToString() }) -join [Environment]::NewLine
    $executeText = $executeText.Trim()

    if ($executeExitCode -ne 0) {
        $joinedArgs = $awsArgs -join ' '
        throw "AWS CLI command failed with exit code ${executeExitCode}: aws $joinedArgs`n$executeText"
    }

    if ($RawOutput) {
        return $executeText
    }

    if ([string]::IsNullOrWhiteSpace($executeText)) {
        throw 'AWS CLI execute-statement returned empty output.'
    }

    try {
        $executionResult = $executeText | ConvertFrom-Json -Depth 100
    }
    catch {
        throw "AWS CLI execute-statement output could not be parsed as JSON. Raw output:`n$executeText"
    }

    if (-not $Wait) {
        if ($PassThruSql) {
            return [pscustomobject]@{
                UnloadSql = $unloadSql
                Result    = $executionResult
            }
        }

        return $executionResult
    }

    if (-not $executionResult.Id) {
        throw 'The execute-statement response did not include a statement Id, so wait mode cannot continue.'
    }

    do {
        Start-Sleep -Seconds $PollIntervalSeconds

        $describeArgs = @(
            'redshift-data',
            'describe-statement',
            '--id',
            $executionResult.Id,
            '--output',
            'json'
        )

        if (-not [string]::IsNullOrWhiteSpace($Region)) {
            $describeArgs += @('--region', $Region)
        }

        $describeResultRaw = & aws @describeArgs 2>&1
        $describeExitCode = $LASTEXITCODE
        $describeText = ($describeResultRaw | ForEach-Object { $_.ToString() }) -join [Environment]::NewLine
        $describeText = $describeText.Trim()

        if ($describeExitCode -ne 0) {
            $joinedArgs = $describeArgs -join ' '
            throw "AWS CLI command failed with exit code ${describeExitCode}: aws $joinedArgs`n$describeText"
        }

        if ([string]::IsNullOrWhiteSpace($describeText)) {
            throw "AWS CLI describe-statement returned empty output for statement $($executionResult.Id)."
        }

        try {
            $statementStatus = $describeText | ConvertFrom-Json -Depth 100
        }
        catch {
            throw "AWS CLI describe-statement output could not be parsed as JSON. Raw output:`n$describeText"
        }

        if ($statementStatus.Status -in @('FAILED', 'ABORTED')) {
            $errorMessage = if ([string]::IsNullOrWhiteSpace($statementStatus.Error)) {
                "UNLOAD statement $($executionResult.Id) ended with status $($statementStatus.Status)."
            }
            else {
                "UNLOAD statement $($executionResult.Id) failed: $($statementStatus.Error)"
            }

            throw $errorMessage
        }
    }
    while ($statementStatus.Status -in @('SUBMITTED', 'PICKED', 'STARTED'))

    if ($PassThruSql) {
        return [pscustomobject]@{
            UnloadSql = $unloadSql
            Result    = $statementStatus
        }
    }

    $statementStatus
}
