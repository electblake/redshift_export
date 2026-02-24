STL\_UNLOAD\_LOG - Amazon Redshift

[Documentation](/index.html)[Amazon Redshift](/redshift/index.html)[Database Developer Guide](welcome.html)

[Table columns](#r_STL_UNLOAD_LOG-table-columns)[Sample query](#r_STL_UNLOAD_LOG-sample-query)

Amazon Redshift will no longer support the creation of new Python UDFs starting Patch 198.
Existing Python UDFs will continue to function until June 30, 2026. For more information, see the
[blog post](https://aws.amazon.com/blogs/big-data/amazon-redshift-python-user-defined-functions-will-reach-end-of-support-after-june-30-2026/).

# STL\_UNLOAD\_LOG

Records the details for an unload operation.

STL\_UNLOAD\_LOG records one row for each file created by an UNLOAD statement. For
example, if an UNLOAD creates 12 files, STL\_UNLOAD\_LOG will contain 12 corresponding
rows.

STL\_UNLOAD\_LOG is visible to all users. Superusers can see all rows; regular users can see only their own data. For more information, see [Visibility of data in system tables and
views](./cm_chap_system-tables.html#c_visibility-of-data).

###### Note

STL\_UNLOAD\_LOG only contains queries run on main provisioned clusters. It doesn't contain queries run on concurrency scaling clusters
or on serverless namespaces.
To access explain plans for queries run on both main clusters, concurrency scaling clusters, and serverless namespaces, we recommend that you use the SYS monitoring view
[SYS\_UNLOAD\_HISTORY](./SYS_UNLOAD_HISTORY.html) and
[SYS\_UNLOAD\_DETAIL](./SYS_UNLOAD_DETAIL.html)
. The data in the SYS monitoring view is formatted to be easier to use and understand.

## Table columns

| Column name | Data type | Description |
| --- | --- | --- |
| userid | integer | ID of the user who generated the entry. |
| query | integer | The query ID. |
| slice | integer | Number that identifies the slice where the query was running. |
| pid | integer | Process ID associated with the query statement. |
| path | character(1280) | The complete Amazon S3 object path for the file. |
| start\_time | timestamp | Start time for the transaction. |
| end\_time | timestamp | End time for the transaction. |
| line\_count | bigint | Number of lines (rows) unloaded to the file. |
| transfer\_size | bigint | Number of bytes transferred. |
| file\_format | character(10) | Format of unloaded file. |

## Sample query

To get a list of the files that were written to Amazon S3 by an UNLOAD command, you can
call an Amazon S3 list operation after the UNLOAD completes. You can also query STL\_UNLOAD\_LOG.

The following query returns the pathname for files that were created by an UNLOAD
for the last query completed:

```
select query, substring(path,0,40) as path
from stl_unload_log
where query = pg_last_query_id()
order by path;
```

This command returns the following sample output:

```
 query |             path
-------+--------------------------------------
  2320 | s3://amzn-s3-demo-bucket/venue0000_part_00
  2320 | s3://amzn-s3-demo-bucket/venue0001_part_00
  2320 | s3://amzn-s3-demo-bucket/venue0002_part_00
  2320 | s3://amzn-s3-demo-bucket/venue0003_part_00
(4 rows)
```

![Warning](https://d1ge0kk1l5kms0.cloudfront.net/images/G/01/webservices/console/warning.png) **Javascript is disabled or is unavailable in your browser.**

To use the Amazon Web Services Documentation, Javascript must be enabled. Please refer to your browser's Help pages for instructions.

[Document Conventions](/general/latest/gr/docconventions.html)

STL\_UNIQUE

STL\_USAGE\_CONTROL

Did this page help you? - Yes

Thanks for letting us know we're doing a good job!

If you've got a moment, please tell us what we did right so we can do more of it.

Did this page help you? - No

Thanks for letting us know this page needs work. We're sorry we let you down.

If you've got a moment, please tell us how we can make the documentation better.