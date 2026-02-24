[AWS CLI Command Reference](../../index.html)

* [Home](../../index.html)
* [User Guide](https://docs.aws.amazon.com/cli/latest/userguide/)
* [Forum](https://forums.aws.amazon.com/forum.jspa?forumID=150)
* [GitHub](https://github.com/aws/aws-cli)

### Navigation

* [index](../../genindex.html "General Index")
* [next](get-statement-result.html "get-statement-result") |
* [previous](describe-table.html "describe-table") |
* [AWS CLI 2.33.28 Command Reference](../../index.html) »
* [aws](../index.html) »
* [redshift-data](index.html) »
* execute-statement

* [← describe-table](describe-table.html "previous chapter (use the left arrow)")
  /
* [get-statement-result →](get-statement-result.html "next chapter (use the right arrow)")

[![Amazon Web Services logo](../../_static/logo.png)](../../index.html)

### [Table of Contents](../../index.html)

* execute-statement
  + [Description](#description)
  + [Synopsis](#synopsis)
  + [Options](#options)
  + [Global Options](#global-options)
  + [Output](#output)

### Quick search

Search box

Search

### Feedback

Did you find this page useful? Do you have a suggestion to improve the documentation? [Give us feedback](https://docs.aws.amazon.com/forms/aws-doc-feedback?hidden_service_name=AWS%20Command%20Line%20Interface&hidden_guide_name=Reference&topic_url=https%3A%2F%2Fdocs.aws.amazon.com%2Fcli%2Flatest%2Freference/redshift-data/execute-statement.html).

If you would like to suggest an improvement or fix for the AWS CLI, check out our [contributing guide](https://github.com/aws/aws-cli/blob/develop/CONTRIBUTING.md) on GitHub.

### User Guide

First time using the AWS CLI? See the
[User Guide](https://docs.aws.amazon.com/cli/latest/userguide/) for
help getting started.

[ [aws](../index.html#cli-aws) . [redshift-data](index.html#cli-aws-redshift-data) ]

# execute-statement[¶](#execute-statement "Permalink to this heading")

## Description[¶](#description "Permalink to this heading")

Runs an SQL statement, which can be data manipulation language (DML) or data definition language (DDL). This statement must be a single SQL statement. Depending on the authorization method, use one of the following combinations of request parameters:

* Secrets Manager - when connecting to a cluster, provide the `secret-arn` of a secret stored in Secrets Manager which has `username` and `password` . The specified secret contains credentials to connect to the `database` you specify. When you are connecting to a cluster, you also supply the database name, If you provide a cluster identifier (`dbClusterIdentifier` ), it must match the cluster identifier stored in the secret. When you are connecting to a serverless workgroup, you also supply the database name.
* Temporary credentials - when connecting to your data warehouse, choose one of the following options:
  + When connecting to a serverless workgroup, specify the workgroup name and database name. The database user name is derived from the IAM identity. For example, `arn:iam::123456789012:user:foo` has the database user name `IAM:foo` . Also, permission to call the `redshift-serverless:GetCredentials` operation is required.
  + When connecting to a cluster as an IAM identity, specify the cluster identifier and the database name. The database user name is derived from the IAM identity. For example, `arn:iam::123456789012:user:foo` has the database user name `IAM:foo` . Also, permission to call the `redshift:GetClusterCredentialsWithIAM` operation is required.
  + When connecting to a cluster as a database user, specify the cluster identifier, the database name, and the database user name. Also, permission to call the `redshift:GetClusterCredentials` operation is required.

For more information about the Amazon Redshift Data API and CLI usage examples, see [Using the Amazon Redshift Data API](https://docs.aws.amazon.com/redshift/latest/mgmt/data-api.html) in the *Amazon Redshift Management Guide* .

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/redshift-data-2019-12-20/ExecuteStatement)

## Synopsis[¶](#synopsis "Permalink to this heading")

```
  execute-statement
--sql <value>
[--cluster-identifier <value>]
[--secret-arn <value>]
[--db-user <value>]
[--database <value>]
[--with-event | --no-with-event]
[--statement-name <value>]
[--parameters <value>]
[--workgroup-name <value>]
[--client-token <value>]
[--result-format <value>]
[--session-keep-alive-seconds <value>]
[--session-id <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
```

## Options[¶](#options "Permalink to this heading")

`--sql` (string) [required]

> The SQL statement text to run.

`--cluster-identifier` (string)

> The cluster identifier. This parameter is required when connecting to a cluster and authenticating using either Secrets Manager or temporary credentials.
>
> Constraints:
>
> * min: `1`
> * max: `63`
> * pattern: `[a-z][a-z0-9]*(-[a-z0-9]+)*`

`--secret-arn` (string)

> The name or ARN of the secret that enables access to the database. This parameter is required when authenticating using Secrets Manager.

`--db-user` (string)

> The database user name. This parameter is required when connecting to a cluster as a database user and authenticating using temporary credentials.

`--database` (string)

> The name of the database. This parameter is required when authenticating using either Secrets Manager or temporary credentials.

`--with-event` | `--no-with-event` (boolean)

> A value that indicates whether to send an event to the Amazon EventBridge event bus after the SQL statement runs.

`--statement-name` (string)

> The name of the SQL statement. You can name the SQL statement when you create it to identify the query.
>
> Constraints:
>
> * min: `0`
> * max: `2048`

`--parameters` (list)

> The parameters for the SQL statement.
>
> Constraints:
>
> * min: `1`
>
> (structure)
>
> > A parameter used in a SQL statement.
> >
> > name -> (string) [required]
> >
> > > The name of the parameter.
> > >
> > > Constraints:
> > >
> > > * pattern: `[0-9a-zA-Z_]+`
> >
> > value -> (string) [required]
> >
> > > The value of the parameter. Amazon Redshift implicitly converts to the proper data type. For more information, see [Data types](https://docs.aws.amazon.com/redshift/latest/dg/c_Supported_data_types.html) in the *Amazon Redshift Database Developer Guide* .
> > >
> > > Constraints:
> > >
> > > * min: `1`

Shorthand Syntax:

```
name=string,value=string ...
```

JSON Syntax:

```
[
  {
    "name": "string",
    "value": "string"
  }
  ...
]
```

`--workgroup-name` (string)

> The serverless workgroup name or Amazon Resource Name (ARN). This parameter is required when connecting to a serverless workgroup and authenticating using either Secrets Manager or temporary credentials.
>
> Constraints:
>
> * min: `3`
> * max: `128`
> * pattern: `.*((^[a-z0-9-]{3,63}$)|^(arn:(aws(-[a-z]+)*):redshift-serverless:[a-z]{2}(-gov|(-iso[a-z]?))?-[a-z]+-\d{1}:\d{12}:workgroup/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}))`

`--client-token` (string)

> A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
>
> Constraints:
>
> * min: `1`
> * max: `64`

`--result-format` (string)

> The data format of the result of the SQL statement. If no format is specified, the default is JSON.
>
> Possible values:
>
> * `JSON`
> * `CSV`

`--session-keep-alive-seconds` (integer)

> The number of seconds to keep the session alive after the query finishes. The maximum time a session can keep alive is 24 hours. After 24 hours, the session is forced closed and the query is terminated.
>
> Constraints:
>
> * min: `0`
> * max: `86400`

`--session-id` (string)

> The session identifier of the query.
>
> Constraints:
>
> * pattern: `[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?`

`--cli-input-json` | `--cli-input-yaml` (string)
Reads arguments from the JSON string provided. The JSON string follows the format provided by `--generate-cli-skeleton`. If other arguments are provided on the command line, those values will override the JSON-provided values. It is not possible to pass arbitrary binary values using a JSON-provided value as the string will be taken literally. This may not be specified along with `--cli-input-yaml`.

`--generate-cli-skeleton` (string)
Prints a JSON skeleton to standard output without sending an API request. If provided with no value or the value `input`, prints a sample input JSON that can be used as an argument for `--cli-input-json`. Similarly, if provided `yaml-input` it will print a sample input YAML that can be used with `--cli-input-yaml`. If provided with the value `output`, it validates the command inputs and returns a sample output JSON for that command. The generated JSON skeleton is not stable between versions of the AWS CLI and there are no backwards compatibility guarantees in the JSON skeleton generated.

## Global Options[¶](#global-options "Permalink to this heading")

`--debug` (boolean)

Turn on debug logging.

`--endpoint-url` (string)

Override command’s default URL with the given URL.

`--no-verify-ssl` (boolean)

By default, the AWS CLI uses SSL when communicating with AWS services. For each SSL connection, the AWS CLI will verify SSL certificates. This option overrides the default behavior of verifying SSL certificates.

`--no-paginate` (boolean)

Disable automatic pagination. If automatic pagination is disabled, the AWS CLI will only make one call, for the first page of results.

`--output` (string)

The formatting style for command output.

* json
* text
* table
* yaml
* yaml-stream

`--query` (string)

A JMESPath query to use in filtering the response data.

`--profile` (string)

Use a specific profile from your credential file.

`--region` (string)

The region to use. Overrides config/env settings.

`--version` (string)

Display the version of this tool.

`--color` (string)

Turn on/off color output.

* on
* off
* auto

`--no-sign-request` (boolean)

Do not sign requests. Credentials will not be loaded if this argument is provided.

`--ca-bundle` (string)

The CA certificate bundle to use when verifying SSL certificates. Overrides config/env settings.

`--cli-read-timeout` (int)

The maximum socket read time in seconds. If the value is set to 0, the socket read will be blocking and not timeout. The default value is 60 seconds.

`--cli-connect-timeout` (int)

The maximum socket connect time in seconds. If the value is set to 0, the socket connect will be blocking and not timeout. The default value is 60 seconds.

`--cli-binary-format` (string)

The formatting style to be used for binary blobs. The default format is base64. The base64 format expects binary blobs to be provided as a base64 encoded string. The raw-in-base64-out format preserves compatibility with AWS CLI V1 behavior and binary values must be passed literally. When providing contents from a file that map to a binary blob `fileb://` will always be treated as binary and use the file contents directly regardless of the `cli-binary-format` setting. When using `file://` the file contents will need to properly formatted for the configured `cli-binary-format`.

* base64
* raw-in-base64-out

`--no-cli-pager` (boolean)

Disable cli pager for output.

`--cli-auto-prompt` (boolean)

Automatically prompt for CLI input parameters.

`--no-cli-auto-prompt` (boolean)

Disable automatically prompt for CLI input parameters.

## Output[¶](#output "Permalink to this heading")

Id -> (string)

> The identifier of the SQL statement whose results are to be fetched. This value is a universally unique identifier (UUID) generated by Amazon Redshift Data API.
>
> Constraints:
>
> * pattern: `[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?`

CreatedAt -> (timestamp)

> The date and time (UTC) the statement was created.

ClusterIdentifier -> (string)

> The cluster identifier. This element is not returned when connecting to a serverless workgroup.
>
> Constraints:
>
> * min: `1`
> * max: `63`
> * pattern: `[a-z][a-z0-9]*(-[a-z0-9]+)*`

DbUser -> (string)

> The database user name.

DbGroups -> (list)

> A list of colon (:) separated names of database groups.
>
> (string)

Database -> (string)

> The name of the database.

SecretArn -> (string)

> The name or ARN of the secret that enables access to the database.

WorkgroupName -> (string)

> The serverless workgroup name or Amazon Resource Name (ARN). This element is not returned when connecting to a provisioned cluster.
>
> Constraints:
>
> * min: `3`
> * max: `128`
> * pattern: `.*((^[a-z0-9-]{3,63}$)|^(arn:(aws(-[a-z]+)*):redshift-serverless:[a-z]{2}(-gov|(-iso[a-z]?))?-[a-z]+-\d{1}:\d{12}:workgroup/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}))`

SessionId -> (string)

> The session identifier of the query.
>
> Constraints:
>
> * pattern: `[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?`

* [← describe-table](describe-table.html "previous chapter (use the left arrow)")
  /
* [get-statement-result →](get-statement-result.html "next chapter (use the right arrow)")

### Navigation

* [index](../../genindex.html "General Index")
* [next](get-statement-result.html "get-statement-result") |
* [previous](describe-table.html "describe-table") |
* [AWS CLI 2.33.28 Command Reference](../../index.html) »
* [aws](../index.html) »
* [redshift-data](index.html) »
* execute-statement

© Copyright 2026, Amazon Web Services. Created using [Sphinx](https://www.sphinx-doc.org/).