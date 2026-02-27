function Get-RSCluster {
    [CmdletBinding()]
    param(
        [Parameter()]
        [string]$Region
    )

    $awsParams = @("redshift", "describe-clusters", "--output", "json")
    if ($Region) {
        $awsParams += @("--region", $Region)
    }
    
    @(aws @awsParams | ConvertFrom-Json).Clusters
}
