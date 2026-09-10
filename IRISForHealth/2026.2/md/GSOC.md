---
id: GSOC
title: Configure SQL Performance Options
product: IRISForHealth
version: 2026.2
release: Version 2026.2
doc_date: 2026-09-09
pages: 28
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GSOC.pdf
source_url: "https://docs.intersystems.com/irisforhealth20262/csp/docbook/DocBook.UI.Page.cls?KEY=GSOC"
generated_by: pdf2md.py 1.0.0
---

# Configure SQL Performance Options

## Contents

- [1 Configure Parallel Query Processing](#1-configure-parallel-query-processing)
  - [1.1 System-Wide Parallel Query Processing](#GSOC_parallel_system)
  - [1.2 Parallel Query Processing for a Specific Query](#GSOC_parallel_specific)
    - [1.2.1 %PARALLEL in Subqueries](#GSOC_parallel_specific_subq)
  - [1.3 Parallel Query Processing Ignored](#GSOC_parallel_ignore)
  - [1.4 Shared Memory Considerations](#GSOC_parallel_memory)
  - [1.5 SQL Statements and Plan State](#GSOC_parallel_stmnts)
- [2 Using Runtime Plan Choice](#2-using-runtime-plan-choice)
  - [2.1 Application of RTPC](#GSOC_rtpc_application)
  - [2.2 Overriding or Disabling RTPC](#GSOC_rtpc_disable)
- [3 Configure Frozen Plans](#3-configure-frozen-plans)
  - [3.1 How to Use Frozen Plans](#GSOC_frozenplans_using)
  - [3.2 Frozen Plans After Software Version Upgrade](#GSOC_frozenplans_upgrade)
  - [3.3 Frozen Plans Interface](#GSOC_frozenplans_freeze)
    - [3.3.1 Privileges](#GSOC_frozenplans_fplanspriv)
    - [3.3.2 Frozen Plan Different](#GSOC_frozenplans_newplan)
    - [3.3.3 Frozen Plan in Error](#GSOC_frozenplans_fplansbad)
  - [3.4 %NOFPLAN Keyword](#GSOC_frozenplans_nofplan)
  - [3.5 Exporting and Importing Frozen Plans](#GSOC_frozenplans_expimp)
- [4 Using Adaptive Mode to Improve Performance](#4-using-adaptive-mode-to-improve-performance)
  - [4.1 Runtime Plan Choice](#GSOC_adaptive_rtpc)
  - [4.2 System-Wide Auto-Parallel](#GSOC_adaptive_parallel)
  - [4.3 Freeze Plans on Upgrade](#GSOC_adaptive_freeze)
  - [4.4 Auto-Tune](#GSOC_adaptive_tune)
  - [4.5 Turning Adaptive Mode Off](#GSOC_adaptive_off)
- [5 Working with Cached Queries](#5-working-with-cached-queries)
  - [5.1 Cached Queries Improve Performance](#GSOC_cachedqueries_performance)
  - [5.2 Creating a Cached Query](#GSOC_cachedqueries_create)
    - [5.2.1 Cached Query Names for Dynamic SQL](#GSOC_cachedqueries_names)
    - [5.2.2 Cached Query Names for Embedded SQL](#GSOC_cachedqueries_esqlname)
    - [5.2.3 Separate Cached Queries](#GSOC_cachedqueries_nomatch)
  - [5.3 Literal Substitution](#GSOC_cachedqueries_litsub)
    - [5.3.1 Literal Substitution and Performance](#GSOC_cachedqueries_litsubpred)
  - [5.4 Cached Query Result Set](#GSOC_cachedqueries_rs)
  - [5.5 Listing Cached Queries](#GSOC_cachedqueries_existing)
    - [5.5.1 Counting Cached Queries](#GSOC_cachedqueries_counting)
    - [5.5.2 Listing Cached Queries](#GSOC_cachedqueries_listing)
    - [5.5.3 Listing Tables Referenced by a Cached Query](#GSOC_cachedqueries_listtables)
  - [5.6 Executing Cached Queries](#GSOC_cachedqueries_execute)
  - [5.7 Cached Query Lock](#GSOC_cachedqueries_lock)
  - [5.8 Purging Cached Queries](#GSOC_cachedqueries_purge)
    - [5.8.1 Remote Systems](#GSOC_cachedqueries_purgeremote)
  - [5.9 SQL Commands That Are Not Cached](#GSOC_cachedqueries_notcached)
- [6 Specify Optimization Hints in Queries](#6-specify-optimization-hints-in-queries)
  - [6.1 Standard Diagnostic Hints](#GSOC_hints_clausekeys)
  - [6.2 Advanced Diagnostic Hints](#GSOC_hints_advanced)

<a id="GSOC_parallel"></a>

## 1 Configure Parallel Query Processing

Parallel query hinting directs the system to perform parallel query processing when running on a multi-processor system. This can substantially improve performance of certain types of queries. The SQL optimizer determines whether a specific query could benefit from parallel processing, and performs parallel processing where appropriate. Specifying a parallel query hint does not force parallel processing of every query; it is only applied to those queries that may benefit from parallel processing. If the system is not a multi-processor system, this option has no effect. To determine the number of processors on the current system use the `%SYSTEM.Util.NumberOfCPUs()` method.

Adaptive Mode controls parallel query processing by default. If it has been turned off, you can specify parallel query processing in two ways:

- [System-wide](#GSOC_parallel_system), by setting the auto parallel option.
- [Per query](#GSOC_parallel_specific), by specifying the %PARALLEL keyword in the FROM clause of an individual query.

Parallel query processing is applied to **SELECT** queries. It is not applied to **INSERT**, **UPDATE**, or **DELETE** operations.

Avoid parallel processing for queries that involve process-specific functions such as $job and $tlevel. Also avoid them in queries of process-specific variables such as %ROWID.

<a id="GSOC_parallel_system"></a>

### 1.1 System-Wide Parallel Query Processing

When Adaptive Mode is off, you can still turn on system-wide parallel query processing separately by using either of the following options:

- From the Management Portal choose **System Administration**, then **Configuration**, then **SQL and Object Settings**, then **SQL**. View or change the **Execute queries in a single process** check box. Note that the default for this check box is unselected, which means that parallel processing is activated by default.
- Invoke the `$SYSTEM.SQL.Util.SetOption()` method, as follows: `SET` `status=$SYSTEM.SQL.Util.SetOption("AutoParallel",1,.oldval)`. The default is 1 (automatic parallel processing activated). To determine the current setting, call `$SYSTEM.SQL.CurrentSettings()` which displays the `Enable auto hinting for %PARALLEL` option.

Note that changing this configuration setting purges all cached queries in all namespaces.

For more information about what system-wide parallel query processing entails, see [Auto-Parallel](#GSOC_adaptive_parallel) in [Using Adaptive Mode to Improve Performance](#GSOC_adaptive).

<a id="GSOC_parallel_specific"></a>

### 1.2 Parallel Query Processing for a Specific Query

The optional %PARALLEL keyword is specified in the FROM clause of a query. It suggests that InterSystems IRIS perform parallel processing of the query, using multiple processors (if applicable). This can significantly improve performance of some queries that uses one or more [COUNT](RSQL.md#RSQL_count), [SUM](RSQL.md#RSQL_sum), [AVG](RSQL.md#RSQL_avg), [MAX](RSQL.md#RSQL_max), or [MIN](RSQL.md#RSQL_min) aggregate functions, and/or a [GROUP BY](RSQL.md#RSQL_groupby) clause, as well as many other types of queries. These are commonly queries that process a large quantity of data and return a small result set. For example, `SELECT AVG(SaleAmt) FROM %PARALLEL User.AllSales GROUP BY Region` would likely use parallel processing.

A “one row” query that specifies only aggregate functions, expressions, and subqueries performs parallel processing, with or without a GROUP BY clause. However, a “multi-row” query that specifies both individual fields and one or more aggregate functions does not perform parallel processing unless it includes a GROUP BY clause. For example, `SELECT` `Name,AVG(Age) FROM %PARALLEL Sample.Person` does not perform parallel processing, but `SELECT` `Name,AVG(Age) FROM %PARALLEL Sample.Person GROUP BY Home_State` does perform parallel processing.

If a query that specifies %PARALLEL is compiled in Runtime mode, all constants are interpreted as being in ODBC format.

Specifying %PARALLEL may degrade performance for some queries. Running a query with %PARALLEL on a system with multiple concurrent users may result in degraded overall performance.

Parallel processing can be performed when querying a view. However, parallel processing is never performed on a query that specifies a [%VID](GSQL.md#GSQL_views_vid), even if the %PARALLEL keyword is explicitly specified.

For further details, refer to the [FROM](RSQL.md#RSQL_from) clause.

<a id="GSOC_parallel_specific_subq"></a>

#### 1.2.1 %PARALLEL in Subqueries

%PARALLEL is intended for **SELECT** queries and their subqueries. An [INSERT](RSQL.md#RSQL_insert) command subquery cannot use %PARALLEL.

%PARALLEL is ignored when applied to a subquery that is correlated with an enclosing query. For example:

```sql
SELECT name,age FROM Sample.Person AS p
WHERE 30<(SELECT AVG(age) FROM %PARALLEL Sample.Employee WHERE Name = p.Name)
```

%PARALLEL is ignored when applied to a subquery that includes a complex predicate, or a predicate that optimizes to a complex predicate. Predicates that are considered complex include the FOR SOME and FOR SOME %ELEMENT predicates.

<a id="GSOC_parallel_ignore"></a>

### 1.3 Parallel Query Processing Ignored

Regardless of the auto parallel option setting or the presence of the %PARALLEL keyword in the FROM clause, some queries may still use linear processing, not parallel processing. InterSystems IRIS makes the decision whether or not to use parallel processing for a query after applying other query optimization options (if specified). InterSystems IRIS may determine that the optimized form of the query is not suitable for parallel processing, even if the user-specified form of the query would appear to benefit from parallel processing. You can determine if and how InterSystems IRIS has partitioned a query for parallel processing using [Show Plan](GSOE.md#GSOE_interpret).

In the following circumstances specifying %PARALLEL does not perform parallel processing. The query executes successfully and no error is issued, but parallelization is not performed:

- The query contains both a [TOP clause](RSQL.md#RSQL_top) and an [ORDER BY clause](RSQL.md#RSQL_order). This combination of clauses optimizes for fastest time-to-first-row which does not use parallel processing. Adding the FROM clause %NOTOPOPT *optimize-option* keyword optimizes for fastest retrieval of the complete result set. If the query does not contain an aggregate function, this combination of %PARALLEL and %NOTOPOPT performs parallel processing of the query.
- The query references a view and returns a [view ID (%VID)](GSQL.md#GSQL_views_vid).
- %PARALLEL is intended for tables using standard data storage definitions. Its use with customized storage formats may not be supported. %PARALLEL is not supported for [GLOBAL TEMPORARY tables](RSQL.md#RSQL_createtable_desc_temp) or tables with extended global reference storage.
- %PARALLEL is intended for a query that can access all rows of a table, a table defined with row-level security (*ROWLEVELSECURITY*) cannot perform parallel processing.
- %PARALLEL is intended for use with data stored in the local database. It does not support global nodes mapped to a remote database.
- %PARALLEL is ignored on queries when the process-level NLS collation does not exactly match the NLS collation of all globals involved in query processing. When parallel processing is ignored in this way, [Show Plan](GSOE.md#GSOE_interpret) includes the following warning:

  ```
  WARNING: IRISTEMP globals and at lease one global in table %Dictionary.PropertyDefinition have NLS
   collations that are different from the NLS collation of this process. This may result in wrong
  results.
  ```

<a id="GSOC_parallel_memory"></a>

### 1.4 Shared Memory Considerations

For parallel processing, InterSystems IRIS supports multiple InterProcess Queues (IPQ). Each IPQ handles a single parallel query. It allows parallel work unit subprocesses to send rows of data back to the main process so the main process does not have to wait for a work unit to complete. This enables parallel queries to return their first row of data as quickly as possible, without waiting for the entire query to complete. It also improves performance of aggregate functions.

Parallel query execution uses shared memory from the [generic memory heap](RACS.md#RACS_gmheap) (gmheap). Users may need to [increase gmheap size](RACS.md#RACS_gmheap_change) if they are using parallel SQL query execution.

Failing to allocate adequate gmheap results in errors reported to messages.log. SQL queries may fail. Other errors may also occur as other subsystems try to allocate gmheap. For example:

```
ERROR #7828: Unable to allocate IPQ due to lack of shared memory heap, current IPQ used '1587281920'
and shared memory heap free '50734886015' configured shared memory heap size '52428800000:1'.
```

To review gmheap usage by an instance, including IPQ usage in particular, from the home page of the Management Portal choose **System Operation** then **System Usage**, and click the **Shared Memory Heap Usage** link; see [Generic (Shared) Memory Heap Usage](GCM.md#GCM_dashboard_performance_heapusagetable) for more information.

<a id="GSOC_parallel_stmnts"></a>

### 1.5 SQL Statements and Plan State

An SQL query which uses %PARALLEL can result in multiple SQL Statements. The **Plan State** for these SQL Statements is Unfrozen/Parallel. A query with a plan state of Unfrozen/Parallel cannot be frozen by user action. Refer to [SQL Statements](GSOE.md#GSOE_analyze) for further details.

<a id="GSOC_rtpc"></a>

## 2 Using Runtime Plan Choice

Runtime Plan Choice (RTPC) is a configuration option that allows the SQL optimizer to take advantage of [outlier value information](GSOD.md#GSOD_opttable_query_opt_fselect) at run time (query execution time). When [Adaptive Mode](#GSOC_adaptive) is turned on, RTPC is turned on; however, you may still turn RTPC on even if you have turned Adaptive Mode off.

When RTPC is activated, query preparation includes detecting whether the query contains a condition on a field that has an outlier value. If the prepare detects one or more outlier field conditions, the query is not sent to the optimizer; instead, a Runtime Plan Choice stub is generated. At execution time, the optimizer uses this stub to choose which query plan to execute: a standard query plan that ignores outlier status or an alternative query plan that optimizes for outlier status. If there are multiple outlier value conditions, the optimizer can choose from multiple alternative run time query plans.

Note that the display of the RTPC query plan differs based on the source of the SQL code:

- The **Show Plan** button in Management Portal SQL interface may display an alternative run time query plan because this Show Plan takes its SQL code from the SQL interface text box.
- If the statement has values for all parameters, the plan returned takes those values into account when preparing an optimal plan using RTPC. However, if any parameters have ? as a placeholder, a plan that does not make use of parameter values and contains the text “`Different parameters may use a different plan`” is returned.
- If RTPC is not activated, or the query does not contain appropriate outlier field conditions, the optimizer creates a standard SQL Statement and a corresponding cached query.
- If an RTPC stub is [frozen](#GSOC_frozenplans), all associated alternative run time query plans are also frozen. RTPC processing remains active for a frozen query even when the RTPC configuration option is turned off.
- You can manually suppress literal substitution when writing the query by specifying parentheses: `SELECT` `Name,HaveContactInfo FROM t1 WHERE HaveContactInfo=(('Yes'))`. If you suppress literal substitution of the outlier field in a condition, RTPC is not applied to the query. In this case, the optimizer creates a standard cached query with literal substitution.

<a id="GSOC_rtpc_application"></a>

### 2.1 Application of RTPC

For SELECT and CALL statements, the system applies RTPC to any field that [the automatic collected statistics utility](GSOD.md#GSOD_opttable_colvfix_coll) has determined to have an outlier value, when that field is specified in a condition where it is compared to a literal. This comparison condition can be:

- A [WHERE clause](RSQL.md#RSQL_where) condition using an equality (=), non-equality (!=), [IN](RSQL.md#RSQL_in), or [%INLIST](RSQL.md#RSQL_inlist) predicate.
- An [ON clause](RSQL.md#RSQL_join) join condition with an equality (=), non-equality (!=), [IN](RSQL.md#RSQL_in), or [%INLIST](RSQL.md#RSQL_inlist) predicate.

If RTPC is applied, the optimizer determines at run time whether to apply the standard query plan or an alternative query plan.

RTPC is not applied to INSERT, UPDATE, or DELETE statements or in the following cases:

- The query contains unresolved [? input parameters](GSQL.md#GSQL_dynsql_executemethod_inparams).
- The query specifies the literal value surrounded by double parentheses, suppressing literal substitution.
- The literal is supplied to the outlier field condition by a subquery that does not contain an outlier field condition.

<a id="GSOC_rtpc_disable"></a>

### 2.2 Overriding or Disabling RTPC

You can override RTPC for a specific query by specifying the [%NORUNTIME restriction keyword](RSQL.md#RSQL_select_args_keyword). If the query `SELECT` `Name,HaveContactInfo FROM t1 WHERE HaveContactInfo=?` would result in RTPC processing, the query `SELECT %NORUNTIME Name,HaveContactInfo FROM t1 WHERE HaveContactInfo=?` would override RTPC, resulting in a standard query plan.

When Adaptive Mode is turned off, you can enable or disable RTPC for all processes system-wide using the `$SYSTEM.SQL.Util.SetOption()` method, as follows: `SET` `status=$SYSTEM.SQL.Util.SetOption("RTPC",flag,.oldval)`. The *flag* argument is a boolean used to set (1) or unset (0) RTPC. The *oldvalue* argument returns the prior RTPC setting as a boolean value.

To determine the current settings, call `$SYSTEM.SQL.CurrentSettings()`.

<a id="GSOC_frozenplans"></a>

## 3 Configure Frozen Plans

Most SQL statements have an associated Query Plan. A query plan is created when an SQL statement is prepared. By default, operations such as adding an index and recompiling the class purge this Query Plan. The next time the query is invoked it is re-prepared and a new Query Plan is created. Frozen plans enable you to retain (freeze) a existing Query Plan across compiles. Query execution uses the frozen plan, rather than performing a new optimization and generating a new query plan.

Changes to system software may also result in a different Query Plan. Usually, these upgrades result in better query performance, but it is possible that a software upgrade may worsen the performance of a specific query. Frozen plans enable you to retain (freeze) a Query Plan so that query performance is not changed (degraded or improved) by a system software upgrade.

<a id="GSOC_frozenplans_using"></a>

### 3.1 How to Use Frozen Plans

There are two strategies for using frozen plans — the optimistic strategy and the pessimistic strategy:

- Optimistic: use this strategy if your assumption is that a change to the system software or to a class definition will improve performance. Run the query and [freeze the plan](#GSOC_frozenplans_freeze). [Export (backup) the frozen plan](#GSOC_frozenplans_expimp). [Unfreeze the plan](#GSOC_frozenplans_freeze). Make the software change. Re-run the query. This generates a new plan. Compare the performance of the two queries. If the new plan did not improve performance, you can [import the prior frozen plan](#GSOC_frozenplans_expimp) from the backup file.
- Pessimistic: use this strategy if your assumption is that a change to the system software or to a class definition will probably not improve performance of a specific query. Run the query and [freeze the plan](#GSOC_frozenplans_freeze). Make the software change. Re-run the query with the [%NOFPLAN](#GSOC_frozenplans_nofplan) keyword (which causes the frozen plan to be ignored). Compare the performance of the two queries. If ignoring the frozen plan did not improve performance, keep the plan frozen and remove %NOFPLAN from the query.

<a id="GSOC_frozenplans_upgrade"></a>

### 3.2 Frozen Plans After Software Version Upgrade

When you upgrade InterSystems IRIS® data platform to a new major version and Adaptive Mode has been manually disabled, existing query plans are invalidated and the system generates a new optimized query plan upon the statement’s first execution on the new system. This new query plan employs any enhancements made to SQL processing, such as improvements to the query optimizer, [Runtime Plan Choice](#GSOC_rtpc), and code generation.

However, if Adaptive Mode is off when you execute a query for the first time after upgrading, the query is marked as Frozen/Upgrade. Further invocations of the query continue to use this plan. This behavior may be desirable in highly controlled environments, as it ensures query performance remains the same across upgrades, even though it may imply missed opportunities to take advantage of SQL processing enhancements. After such an upgrade, you can [manually unfreeze query plans](#GSOC_frozenplans_freeze) immediately or test their performance using %NOFPLAN. The following steps describe how to compare the performance of a frozen query plan against the performance of a new query plan generated by the new version of InterSystems IRIS:

1. Execute the frozen query plan and [monitor its performance](GSOE.md#GSOE_analyze_detailsbox).
2. Add the [%NOFPLAN](#GSOC_frozenplans_nofplan) keyword to the query, then execute and monitor performance. This keyword optimizes the query plan using the SQL optimizer provided with the software upgrade. It does not unfreeze the existing query plan.
3. Compare the performance metrics.
  - If the %NOFPLAN performance is better, the software upgrade improved the query plan. Unfreeze the query plan. Remove the %NOFPLAN keyword.
  - If the %NOFPLAN performance is worse, the software upgrade degraded the query plan. Keep the query plan frozen and remove the %NOFPLAN keyword.
4. After testing your performance-critical queries, you can unfreeze all remaining frozen plans.

Query plans that had been marked as Frozen/Upgrade can be promoted to Frozen/Explicit by using any of the methods described in [Frozen Plans Interface](#GSOC_frozenplans_freeze). Commonly, you would perform this upgrade to selectively promote Frozen/Upgrade plans that you want to retain, then unfreeze all remaining Frozen/Upgrade plans.

> [!NOTE]
> The behavior described in this section applies to upgrades to InterSystems 2023.3 or above, where the instance being upgraded from has Adaptive Mode enabled, as introduced in InterSystems IRIS 2022.2. When upgrading to a release below 2023.3 or upgrading from a release below 2022.2, Adaptive Mode is considered to be off and the corresponding automatic freezing of query plans applies as described above.

<a id="GSOC_frozenplans_freeze"></a>

### 3.3 Frozen Plans Interface

You can use the [FREEZE PLANS](RSQL.md#RSQL_freezeplans) and [UNFREEZE PLANS](RSQL.md#RSQL_unfreezeplans) commands to freeze and unfreeze query plans individually, by table, by schema, or by namespace. To freeze or unfreeze an individual plan, find the `Hash` for the desired `Statement` by querying `INFORMATION_SCHEMA.STATEMENTS`. You can then use FREEZE PLANS or UNFREEZE PLANS to change the plan state of a specific statement by providing the Statement’s `Hash`.

When you unfreeze a query plan, the system marks any [cached queries](#GSOC_cachedqueries) that use that query plan as stale. Furthermore, if any table accessed in the newly stale query plan is a sharded table, the system immediately purges any cached queries that use said plan.

You can list the plan state for all SQL Statements in the current namespace by querying the `INFORMATION_SCHEMA.STATEMENTS` table for the `Frozen` property. The values in the `Frozen` column can be: Unfrozen (0), Frozen/Explicit (1), Frozen/Upgrade (2), or Unfrozen/Parallel (3). You can also use [EXPLAIN](RSQL.md#RSQL_explain) on a specific query to determine whether it is frozen or not.

You can also freeze or unfreeze one or more plans using the `$SYSTEM.SQL.Statement` Freeze and Unfreeze methods. You can specify the scope of the freeze or unfreeze operation by specifying the appropriate method: `FreezeStatement()` for a single plan; `FreezeRelation()` for all plans for a relation; `FreezeSchema()` for all plans for a schema; `FreezeAll()` for all plans in the current namespace. There are corresponding Unfreeze methods.

<a id="GSOC_frozenplans_fplanspriv"></a>

#### 3.3.1 Privileges

A user can view only those SQL Statements for which they have execute privileges, including for `INFORMATION.SCHEMA.STATEMENTS` class queries. For catalog access to SQL Statements, you can see the statements if you are privileged to execute the statement or you have “USE” privilege on the %Development resource.

For `$SYSTEM.SQL.Statement` Freeze or Unfreeze method calls, you must have “U” privilege on the %Developer resource.

Management Portal **SQL Statements** access requires “USE” privilege on the %Development resource. Any user that can see an SQL Statement in the Management Portal can freeze or unfreeze it.

<a id="GSOC_frozenplans_newplan"></a>

#### 3.3.2 Frozen Plan Different

If a plan is frozen, you can determine if unfreezing the plan would result in a different plan without actually unfreezing the plan. This information can assist you in determining which SQL statements are worth testing using [%NOFPLAN](#GSOC_frozenplans_nofplan) to determine if unfreezing the plan would result in better performance.

You can list all frozen plans of this type in the current namespace using the `INFORMATION.SCHEMA.STATEMENTS` `FrozenDifferent` property.

A frozen plan may be different from the current plan due to any of the following operations:

- Recompiling the table or a table referenced by the table.
- Using `SetMapSelectability()` to activate or deactivate an index. You can view whether or not an index is active by querying the `INFORMATION_SCHEMA.INDEXES` catalog table and viewing the value of the `MAP_SELECTABLE` column.
- [Collecting table statistics on a table](GSOD.md#GSOD_opttable).
- [Upgrading the InterSystems software version](#GSOC_frozenplans_upgrade).

Recompiling automatically purges existing cached queries. For other operations, you must manually purge existing cached queries for a new query plan to take effect.

These operations may or may not result in a different query plan. You can scan all frozen plans to determine whether a new query plan will be generated.

**3.3.2.1 Automatic Daily Frozen Plan Check**

InterSystems SQL automatically scans all frozen statements in the SQL Statement listing every night at 2:00am. This scan lasts for, at most, one hour. If the scan is not completed in one hour, the system notes where it left off, and continues from that point on the next daily scan.

You can check the results of this scan by invoking `INFORMATION.SCHEMA.STATEMENTS`. The following example returns the SQL Statements for all frozen plans, indicating whether the frozen plan is different from what the plan would be if not frozen. Note that an unfrozen statement may be Frozen=0 or Frozen=3:

```sql
SELECT Frozen,FrozenDifferent,Timestamp,Statement FROM INFORMATION_SCHEMA.STATEMENTS
WHERE Frozen=1 OR Frozen=2
```

<a id="GSOC_frozenplans_fplansbad"></a>

#### 3.3.3 Frozen Plan in Error

If a statement's plan is frozen, and something changes to a definition used by the plan to cause the plan to be invalid, an error occurs. For example, if an index was deleted from the class that was used by the statement plan:

- The statement's plan remains frozen.
- On the SQL Statement Details page the **Compile Settings** area displays a [Plan Error](GSOE.md#GSOE_analyze_det_compilesec) field. For example, if a query plan used an index name indxdob and then you modified the class definition to drop index indxdob, a message such as the following displays: `Map 'indxdob' not defined in table 'Sample.Mytable', but it was` `specified in the frozen plan for the query.`
- On the SQL Statement Details page the **Query Plan** area displays `Plan could not be determined due to` `an error in the frozen plan`.

If the query is re-executed while the frozen plan is in an error state, InterSystems IRIS does not use the frozen plan. Instead, the system creates a new Query Plan that will work given the current definitions and executes the query. This Query Plan is assigned the same cached query class name as the prior Query Plan.

The plan in error remains in error until either the plan is unfrozen, or the definitions are modified to bring the plan back to a valid state.

If you modify the definitions to bring the plan back to a valid state, go to the SQL Statement Details page and press the **Clear Error** button to determine if you have corrected the error. If corrected, the **Plan Error** field disappears; otherwise the **Plan Error** message re-displays. If you have corrected the definition, you do not have to explicitly clear the plan error for SQL to begin using the frozen plan. If you have corrected the definition, the **Clear Error** button causes the SQL Statement Details page **Frozen Query Plan** area to again display the execution plan.

A **Plan Error** may be a “soft error.” This can occur when the plan uses an index, but that index is currently not selectable by the query optimizer because its selectability has been set to 0 by `SetMapSelectability()`. This was probably done so the index could be [re]built. When InterSystems IRIS encounters a soft error for a statement with a frozen plan, the query processor attempts to clear the error automatically and use the frozen plan. If the plan is still in error, the plan is again marked in error and query execution uses the best plan it can.

<a id="GSOC_frozenplans_nofplan"></a>

### 3.4 %NOFPLAN Keyword

You can use the %NOFPLAN keyword to override a frozen plan. An SQL statement containing the %NOFPLAN keyword generates a new query plan. The frozen plan is retained but not used. This allows you to test generated plan behavior without losing the frozen plan.

The syntax of %NOFPLAN is as follows:

```
DECLARE <cursor name> CURSOR FOR SELECT %NOFPLAN ...   SELECT %NOFPLAN ....   INSERT [OR UPDATE] %NOFPLAN
 ...   DELETE %NOFPLAN ...   UPDATE %NOFPLAN
```

In a **SELECT** statement the %NOFPLAN keyword can only be used immediately after the first **SELECT** in the query: it can only be used with the first leg of a **UNION** query, and cannot be used in a subquery. The %NOFPLAN keyword must immediately follow the **SELECT** keyword, preceding other keywords such as DISTINCT or TOP.

<a id="GSOC_frozenplans_expimp"></a>

### 3.5 Exporting and Importing Frozen Plans

You can export or import SQL Statements as an XML-formatted text file. This enables you to move a frozen plan from one location to another. SQL Statement exports and imports include an encoded version of the associated query plan and a flag indicating whether the plan is frozen. For details, refer to [Exporting and Importing SQL Statements](GSOE.md#GSOE_analyze_exim).

<a id="GSOC_adaptive"></a>

## 4 Using Adaptive Mode to Improve Performance

InterSystems SQL packages multiple options that define query planning and execution behavior in [Adaptive Mode](RACS.md#RACS_AdaptiveMode), an on by default setting that ensures the best out of the box performance for a wide set of use cases. Specifically, Adaptive Mode controls [Runtime Plan Choice](#GSOC_rtpc) (RTPC), [parallel processing](#GSOC_parallel), [freezing plans on upgrade](#GSOC_frozenplans_upgrade), and automatically runs [TUNE TABLE](GSOD.md#GSOD_opttable) to optimize the efficiency of query execution. The individual features that Adaptive Mode governs cannot be controlled independently without turning Adaptive Mode off.

<a id="GSOC_adaptive_rtpc"></a>

### 4.1 Runtime Plan Choice

RTPC is turned on when Adaptive Mode is active, enabling the optimizer to take advantage of runtime parameter values supplied within a query to determine the most optimal plan. For more information about the how RTPC functions, see [Configure Runtime Plan Choice](#GSOC_rtpc)

Note that RTPC can only be effective when it has accurate information about the contents of the table. As a result, the efficacy of RTPC relies on the table statistics collected by calling [TUNE TABLE](GSOD.md#GSOD_opttable).

<a id="GSOC_adaptive_parallel"></a>

### 4.2 System-Wide Auto-Parallel

When Adaptive Mode is on, system-wide automatic parallel query processing is turned on. However, this does not mean that all queries are executed with parallel processing. The SQL Optimizer may decide that a query is not a good candidate for parallel processing and ignore the hint. For a list of some examples where parallel processing is not applied, even when Adaptive Mode is applied, see [Parallel Query Processing Ignored](#GSOC_parallel_ignore).

The auto parallel threshold configuration parameter will also determine whether a query is executed in parallel or not. The higher the threshold value is, the lower the chance that parallel processing will be used. This threshold is used in complex optimization calculations, but you can think about this value as the minimal number of tuples that must reside in the visited map before the optimizer considers parallel query processing worthwhile. By default, this value is 3200. The minimum is 0. You may change the value of this setting by using `$SYSTEM.SQL.Util.SetOption("AutoParallelThreshold",n,.oldval)` , where `n` is the value you would like to set for the auto parallel threshold (`.oldval` is a return variable that will hold the overwritten value).

In a sharded environment, all queries will be executed with parallel processing, regardless of the parallel threshold value, when Adaptive Mode is turned on.

For more information about memory usage with parallel processing, see [Shared Memory Considerations](#GSOC_parallel_memory) in [Configure Parallel Processing](#GSOC_parallel).

<a id="GSOC_adaptive_freeze"></a>

### 4.3 Freeze Plans on Upgrade

When Adaptive Mode is on, upgrading InterSystems IRIS® data platform to a new major version does not automatically freeze existing query plans. Instead, it keeps them unfrozen to engage the performance enhancements of the latest upgrade.

Turning Adaptive Mode off before upgrade, however, freezes query plans on the new major version. For more information about how to use frozen plans after a software upgrade — and whether such an approach is right for you — see [Configure Frozen Plans](#GSOC_frozenplans_upgrade).

<a id="GSOC_adaptive_tune"></a>

### 4.4 Auto-Tune

For the query optimizer to choose the most efficient query plans, your tables will need to have an up-to-date set of statistics that accurately describe the data contained within the table. These statistics can be gathered through an efficient sampling using the TUNE TABLE command or by hard-coding them in the table definition. New tables will typically not have these statistics until a call to TUNE TABLE has been made. Adaptive Mode ensures that TUNE TABLE is run automatically on tables that do not have any statistics and are eligible for fast block sampling before the first query issued against them is executed. This facility ensures that no query misses out on the substantial performance benefits that come with gathering a set of table statistics.

For more information about some of the statistics that TUNE TABLE collects, see [Table Statistics for Query Optimizer](GSOD.md#GSOD_opttable).

> [!NOTE]
> It is still appropriate to run TUNE TABLE after a table has been loaded with representative data or making significant changes to its contents. The auto-tune facility only operates once, when the table is queried for the first time, which may occur before the table is populated with representative data.

<a id="GSOC_adaptive_off"></a>

### 4.5 Turning Adaptive Mode Off

In the uncommon case that you want to turn Adaptive Mode off, you can do so by navigating to **System Administration** > **Configuration** > **SQL and Object Settings** > **SQL** and selecting the check box labelled “Turn off Adaptive Mode to disable run time plan choice and automatic tuning.”

When Adaptive Mode is off, InterSystems recommends that you consider manually configuring Runtime Plan Choice and parallel processing based on the needs of your application, and that you run TUNE TABLE manually when the distribution of your data changes significantly.

<a id="GSOC_cachedqueries"></a>

## 5 Working with Cached Queries

The system automatically maintains a cache of prepared SQL statements (“queries”). This permits the re-execution of an SQL query without repeating the overhead of optimizing the query and developing a Query Plan. A cached query is created when certain SQL statements are [prepared](GSQL.md#GSQL_dynsql_preparemethods). Preparing a query occurs at runtime, not when the routine containing the SQL query code is compiled. Commonly, a prepare is immediately followed by the first execution of the SQL statement, though in [Dynamic SQL](GSQL.md#GSQL_dynsql) it is possible to prepare a query without executing it. Subsequent executions ignore the prepare statement and instead access the cached query. To force a new prepare of an existing query it is necessary to purge the cached query.

All invocations of SQL create cached queries, whether invoked in an ObjectScript routine or a class method.

- [Dynamic SQL](GSQL.md#GSQL_dynsql), ODBC, JDBC, and the `$SYSTEM.SQL.DDLImport()` method create a cached query when the query is [prepared](GSQL.md#GSQL_dynsql_preparemethods). The [Management Portal execute SQL interface](GSQL.md#GSQL_smp_sqlexecute), the [InterSystems SQL Shell](GSQL.md#GSQL_shell_invoke), and the `%SYSTEM.SQL.Execute()` method use Dynamic SQL, and thus use a prepare operation to create cached queries.

  They are listed in the Management Portal general **Cached Queries** listing for the namespace (or specified schema), the Management Portal Catalog Details **Cached Queries** listings for each table being accessed, and the [SQL Statements](GSOE.md#GSOE_analyze_list) listings. Dynamic SQL follows the [cached query naming conventions](#GSOC_cachedqueries_names) described on this page.

- [Class Queries](GSQL.md#GSQL_queries_named_class) create a cached query upon prepare ([%PrepareClassQuery() method](GSQL.md#GSQL_dynsql_prepareclassquery)) or first execution ([CALL](RSQL.md#RSQL_call)).

  They are listed in the Management Portal general **Cached Queries** listing for the namespace. If the class query is defined in a Persistent class, the cached query is also listed in the Catalog Details **Cached Queries** for that class. It is not listed in the Catalog Details for the table(s) being accessed. It is not listed in the [SQL Statements](GSOE.md#GSOE_analyze_list) listings. Class queries follow the [cached query naming conventions](#GSOC_cachedqueries_names) described on this page.

- [Embedded SQL](GSQL.md#GSQL_esql) creates a cached query upon first execution of the SQL code, or the initiation of code execution by invoking the OPEN command for a declared cursor. Embedded SQL cached queries are listed in the Management Portal **Cached Queries** listings with a **Query Type** of `Embedded cached SQL`, and the [SQL Statements](GSOE.md#GSOE_analyze_list) listings. Embedded SQL cached queries follow a different [cached query naming convention](#GSOC_cachedqueries_esqlname).

Cached queries of all types are deleted by all [purge cached queries operations](#GSOC_cachedqueries_purge).

SQL query statements that generate a cached query are:

- **SELECT**: a **SELECT** cached query is shown in the **Catalog Details** for its table. If the query references more than one table, the same cached query is listed for each referenced table. Purging the cached query from any one of these tables purges it from all tables. From the table’s **Catalog Details** you can select a cached query name to display cached query details, including **Execute** and **Show Plan** options. A **SELECT** cached query created by the `$SYSTEM.SQL.Schema.ImportDDL("IRIS")` method does not provide **Execute** and **Show Plan** options.

  **DECLARE name CURSOR FOR SELECT** creates a cached query. However, cached query details do not include **Execute** and **Show Plan** options.

- **CALL**: creates a cached query shown in the **Cached Queries** list for its schema.
- **INSERT**, **UPDATE**, **INSERT OR UPDATE**, **DELETE**: create a cached query shown in the **Catalog Details** for its table.
- **TRUNCATE TABLE**: creates a cached query shown in the **Catalog Details** for its table. Note that `$SYSTEM.SQL.Schema.ImportDDL("IRIS")` does not support **TRUNCATE TABLE**.
- **SET TRANSACTION**, **START TRANSACTION**, `%INTRANSACTION`, **COMMIT**, **ROLLBACK**: create a cached query shown in the **Cached Queries** list for every schema in the namespace.

A cached query is created when you [Prepare the query](GSQL.md#GSQL_dynsql_preparemethods). For this reason, it is important not to put a `%Prepare()` method in a loop structure. A subsequent `%Prepare()` of the same query (differing only in specified [literal values](#GSOC_cachedqueries_litsub)) uses the existing cached query rather than creating a new cached query.

Changing the `SetMapSelectability()` value for a table invalidates all existing cached queries that reference that table. A subsequent Prepare of an existing query creates a new cached query and removes the old cached query from the listing.

A cached query is deleted when you [purge cached queries](#GSOC_cachedqueries_purge). Modifying a table definition automatically purges any queries that reference that table. Issuing a Prepare or Purge automatically requests an exclusive system-wide lock while the query cache metadata is updated. The System Administrator can modify the [timeout value for the cached query lock](#GSOC_cachedqueries_lock).

The creation of a cached query is not part of a transaction. The creation of a cached query is not journaled.

<a id="GSOC_cachedqueries_performance"></a>

### 5.1 Cached Queries Improve Performance

When you first prepare a query, the SQL Engine optimizes it and generates a program (a set of one or more InterSystems IRIS® data platform routines) that will execute the query. The optimized query text is then stored as a cached query class. If you subsequently attempt to execute the same (or a similar) query, the SQL Engine will find the cached query and directly execute the code for the query, bypassing the need to optimize and code generate.

Cached queries provide the following benefits:

- Subsequent execution of frequently used queries is faster. More importantly, this performance boost is available *automatically* without having to code cumbersome stored procedures. Most relational database products recommend using only stored procedures for database access. This is not necessary with InterSystems IRIS.
- A single cached query is used for similar queries, queries that differ only in their [literal values](#GSOC_cachedqueries_litsub). For example, `SELECT` `TOP 5 Name FROM Sample.Person WHERE Name %STARTSWITH 'A'` and `SELECT TOP 1000 Name` `FROM Sample.Person WHERE Name %STARTSWITH 'Mc'` only differ in the literal values for TOP and the %STARTSWITH condition. The cached query prepared for the first query is automatically used for the second query. For other considerations that result in two “identical” queries resulting in separate cached queries, see below.
- The query cache is shared among all database users; if User 1 prepares a query, then User 1023 can take advantage of it.
- The Query Optimizer is free to use more time to find the best solution for a given query as this price only has to be paid the first time a query is prepared.

InterSystems SQL stores all cached queries in a single location, the [IRISLOCALDATA database](GORIENT.md#GORIENT_enviro_database_system). However, cached queries are namespace specific. Each cached query is identified with the namespace from which it was prepared (generated). You can only view or execute a cached query from within the namespace in which it was prepared. You can purge cached queries either for the current namespace or for all namespaces.

A cached query does not include comments.

Since a cached query uses an existing query plan, it provides continuity of operation for existing queries. Changes to the underlying tables such as adding indexes or redefining the table optimization statistics have no effect on an existing cached query if the plan is frozen. However, you unfreeze a frozen query plan, all associated cached queries that use that plan are marked as stale, for later cleanup. For use of cached queries when changing a table definition, refer to [SQL Statements and Frozen Plans](#GSOC_frozenplans).

<a id="GSOC_cachedqueries_create"></a>

### 5.2 Creating a Cached Query

When InterSystems IRIS Prepares a query it determines:

1. If the query matches a query already in the query cache. If not, it assigns an increment count to the query.
2. If the query prepares successfully. If not, it does not assign the increment count to a cached query name.
3. Otherwise, the increment count is assigned to a cached query name and the query is cached.

<a id="GSOC_cachedqueries_names"></a>

#### 5.2.1 Cached Query Names for Dynamic SQL

The SQL Engine assigns a unique class name to each cached query, with the following format:

```
%sqlcq.namespace.clsnnn
```

Where *namespace* is the current namespace, in capital letters, and *nnn* is a sequential integer. For example, `%sqlcq.USER.cls16`.

Cached queries are numbered sequentially on a per-namespace basis, starting with 1. The next available *nnn* sequential number depends on what numbers have been reserved or released:

- A number is reserved when you begin to prepare a query if that query does not match an existing cached query. A query matches an existing cached query if they differ only in their [literal values](#GSOC_cachedqueries_litsub) — subject to certain additional considerations: [suppressed literal substitution](AGSOS_preparse.md), different [comment options](#GSOC_hints), or the situations described in [Separate Cached Queries](#GSOC_cachedqueries_nomatch).
- A number is reserved but not assigned if the query does not prepare successfully. Only queries that Prepare successfully are cached.
- A number is reserved and assigned to a cached query if the query prepares successfully. This cached query is listed for every table referred to in the query, regardless of whether any data is accessed from that table. If a query does not refer to any tables, a cached query is created but cannot be listed or purged by table.
- A number is released when [a cached query is purged](#GSOC_cachedqueries_purge). This number becomes available as the next *nnn* sequential number. Purging individual cached queries associated with a table or purging all of the cached queries for a table releases the numbers assigned to those cached queries. Purging all cached queries in the namespace releases all of the numbers assigned to cached queries, including cached queries that do not reference a table, and numbers reserved but not assigned.

  Purging cached queries resets the *nnn* integer. Integers are reused, but remaining cached queries are not renumbered. For example, a partial purge of cached queries might leave `cls1`, `cls3`, `cls4`, and `cls7`. Subsequent cached queries would be numbered `cls2`, `cls5`, `cls6`, and `cls8`.

A **CALL** statement may result in multiple cached queries. For example, the SQL statement `CALL` `Sample.PersonSets('A','MA')` results in the following cached queries:

```
%sqlcq.USER.cls1: CALL Sample . PersonSets ( ? , ? )
%sqlcq.USER.cls2: SELECT name , dob , spouse FROM sample . person
                     WHERE name %STARTSWITH ? ORDER BY 1
%sqlcq.USER.cls3: SELECT name , age , home_city , home_state
                     FROM sample . person WHERE home_state = ? ORDER BY 4 , 1
```

In Dynamic SQL, after preparing an SQL query (using the [%Prepare()](GSQL.md#GSQL_dynsql_prepare) or [%PrepareClassQuery()](GSQL.md#GSQL_dynsql_prepareclassquery) instance method) you can return the cached query name using the `%Display()` instance method or the `%GetImplementationDetails()` instance method. See [Results of a Successful Prepare](GSQL.md#GSQL_dynsql_prepare_results).

The cached query name is also a component of the result set OREF returned by the `%Execute()` instance method of the `%SQL.Statement` class (and the *%CurrentResult* property). Both of these methods of determining the cached query name are shown in the following example:

```objectscript
  SET randtop=$RANDOM(10)+1
  SET randage=$RANDOM(40)+1
  SET myquery = "SELECT TOP ? Name,Age FROM Sample.Person WHERE Age < ?"
  SET tStatement = ##class(%SQL.Statement).%New()
  SET qStatus = tStatement.%Prepare(myquery)
   IF qStatus'=1 {WRITE "%Prepare failed:" DO $System.Status.DisplayError(qStatus) QUIT}
  SET x = tStatement.%GetImplementationDetails(.class,.text,.args)
  IF x=1 { WRITE "cached query name is: ",class,! }
  SET rset = tStatement.%Execute(randtop,randage)
  WRITE "result set OREF: ",rset.%CurrentResult,!
  DO rset.%Display()
  WRITE !,"A sample of ",randtop," rows, with age < ",randage
```

In this example, the number of rows selected (TOP clause) and the WHERE clause predicate value change with each query invocation, but the cached query name does not change.

<a id="GSOC_cachedqueries_esqlname"></a>

#### 5.2.2 Cached Query Names for Embedded SQL

The SQL Engine assigns a unique class name to each Embedded SQL cached query, with the following format:

```
%sqlcq.namespace.hash
```

Where *namespace* is the current namespace, in capital letters, and *hash* is a unique hash value. For example, `%sqlcq.USER.xEM1h5QIeF4l3jhLZrXlnThVJZDh`.

Embedded SQL cached queries are listed in the Management Portal for each table in the **Catalog Details Cached Queries** listing for each table with this **Class Name** and a **Query Type** of `Embedded cached SQL`.

<a id="GSOC_cachedqueries_nomatch"></a>

#### 5.2.3 Separate Cached Queries

Differences between two queries that shouldn’t affect query optimization nevertheless generate separate cached queries:

- Different syntactic forms of the same function generate separate cached queries. Thus `ASCII('x')` and `{fn` `ASCII('x')}` generate separate cached queries, and `{fn CURDATE()}` and `{fn CURDATE}` generate separate cached queries.
- A case-sensitive [table alias](RSQL.md#RSQL_select_args_tablealias) or [column alias](RSQL.md#RSQL_select_args_columnalias) value, and the presence or absence of the optional AS keyword generate separate cached queries. Thus `ASCII('x')`, `ASCII('x') AChar`, and `ASCII('x') AS AChar` generate separate cached queries.
- Using a different [ORDER BY clause](RSQL.md#RSQL_order).
- Using TOP ALL instead of [TOP](RSQL.md#RSQL_top) with an integer value.

<a id="GSOC_cachedqueries_litsub"></a>

### 5.3 Literal Substitution

When the SQL Engine caches an SQL query, it performs literal substitution. The query in the query cache represents each literal with a “?” character, representing an input parameter. This means that queries that differ only in their literal values are represented by a single cached query. For example, the two queries:

```sql
SELECT TOP 11 Name FROM Sample.Person WHERE Name %STARTSWITH 'A'
```

```sql
SELECT TOP 5 Name FROM Sample.Person WHERE Name %STARTSWITH 'Mc'
```

Are both represented by a single cached query:

```sql
SELECT TOP ? Name FROM Sample.Person WHERE Name %STARTSWITH ?
```

This minimizes the size of the query cache, and means that query optimization does not need to be performed on queries that differ only in their literal values.

Literal values supplied using [input host variables](GSQL.md#GSQL_esql_hvars) (for example, `:myvar`) and [? input parameters](GSQL.md#GSQL_dynsql_executemethod_inparams) are also represented in the corresponding cached query with a “?” character. Therefore, the queries `SELECT Name FROM t1 WHERE` `Name='Adam'`, `SELECT Name FROM t1 WHERE Name=?`, and `SELECT Name FROM t1 WHERE Name=:namevar` are all matching queries and generate a single cached query.

You can use the [%GetImplementationDetails() method](GSQL.md#GSQL_dynsql_prepare_results) to determine which of these entities is represented by each “?” character for a specific prepare.

The following considerations apply to literal substitution:

- Plus and minus signs specified as part of a literal generate separate cached queries. Thus `ABS(7)`, `ABS(-7)`, and `ABS(+7)` each generate a separate cached query. Multiple signs also generate separate cached queries: `ABS(+?)` and `ABS(++?)`. For this reason, it is preferable to use an unsigned variable `ABS(?)` or `ABS(:num)`, for which signed or unsigned numbers can be supplied without generating a separate cached query.
- Precision and scale values usually do not take literal substitution. Thus `ROUND(567.89,2)` is cached as `ROUND(?,2)`. However, the optional precision value in `CURRENT_TIME(n)`, `CURRENT_TIMESTAMP(n)`, `GETDATE(n)`, and `GETUTCDATE(n)` does take literal substitution.
- A boolean flag does not take literal substitution. Thus `ROUND(567.89,2,0)` is cached as `ROUND(?,2,0)` and `ROUND(567.89,2,1)` is cached as `ROUND(?,2,1)`.
- A literal used in an [IS NULL or IS NOT NULL condition](RSQL.md#RSQL_null) does not take literal substitution.
- Any literal used in an [ORDER BY clause](RSQL.md#RSQL_order) does not take literal substitution. This is because ORDER BY can use an integer to specify a column position. Changing this integer would result in a fundamentally different query.
- An alphabetic literal must be enclosed in single quotes. Some functions permit you to specify an alphabetic format code with or without quotes; only a quoted alphabetic format code takes literal substitution. Thus `DATENAME(MONTH,64701)` and `DATENAME('MONTH',64701)` are functionally identical, but the corresponding cached queries are `DATENAME(MONTH,?)` and `DATENAME(?,?)`.
- Functions that take a variable number of arguments generate separate cached queries for each argument count. Thus `COALESCE(1,2)` and `COALESCE(1,2,3)` generate separate cached queries.

<a id="GSOC_cachedqueries_litsubpred"></a>

#### 5.3.1 Literal Substitution and Performance

The SQL Engine performs literal substitution for each value of an [IN](RSQL.md#RSQL_in) predicate. A large number of **IN** predicate values can have a negative effect on cached query performance. A variable number of **IN** predicate values can result in multiple cached queries. Converting an **IN** predicate to an [%INLIST](RSQL.md#RSQL_inlist) predicate results in a predicate with only one literal substitution, regardless of the number of listed values. `%INLIST` also provides an order-of-magnitude SIZE argument, which SQL uses to optimize performance.

If you [suppress literal substitution](AGSOS_preparse.md) for a certain value, the system creates a separate cached query for each query that has a different value for the suppressed value.

<a id="GSOC_cachedqueries_rs"></a>

### 5.4 Cached Query Result Set

When you execute a cached query it creates a result set. A cached query result set is an Object instance. This means that the values you specify for literal substitution input parameters are stored as object properties. These object properties are referred to using [i%PropName](GOBJ.md#GOBJ_objapi_instancevar) syntax.

<a id="GSOC_cachedqueries_existing"></a>

### 5.5 Listing Cached Queries

You can count and list existing cached queries in the current namespace:

- [Counting cached queries](#GSOC_cachedqueries_counting)
- [Listing cached queries](#GSOC_cachedqueries_listing) using the InterSystems IRIS Management Portal
- [Listing tables referenced](#GSOC_cachedqueries_listtables) by a cached query or a stored procedure using the InterSystems IRIS Management Portal

<a id="GSOC_cachedqueries_counting"></a>

#### 5.5.1 Counting Cached Queries

You can determine the current number of cached queries for a table by invoking the `GetCachedQueryTableCount()` method of the `%Library.SQLCatalog` class. This is shown in the following example:

```objectscript
  SET tbl="Sample.Person"
  SET num=##class(%Library.SQLCatalog).GetCachedQueryTableCount(tbl)
  IF num=0 {WRITE "There are no cached queries for ",tbl }
  ELSE {WRITE tbl," is associated with ",num," cached queries" }
```

Note that a query that references more than one table creates a single cached query. However, each of these tables counts this cached query separately. Therefore, the number of cached queries counted by table may be larger than the number of actual cached queries.

<a id="GSOC_cachedqueries_listing"></a>

#### 5.5.2 Listing Cached Queries

You can list (and manage) the contents of the query cache using the InterSystems IRIS Management Portal. From **System** **Explorer**, select **SQL**. Select a namespace with the **Switch** option at the top of the page; this displays the list of available namespaces. On the left side of the screen open the **Cached Queries** folder. Selecting one of these cached queries displays the details.

The **Query Type** can be one of the following values:

- `%SQL.Statement Dynamic SQL`: a Dynamic SQL query using [%SQL.Statement](GSQL.md#GSQL_dynsql).
- `Embedded cached SQL`: an [Embedded SQL](GSQL.md#GSQL_esql) query.
- `ODBC/JDBC Statement`: a dynamic query from either ODBC or JDBC.

The **Statement** is displayed for a Dynamic SQL cached query. This consists of the [statement hash](GSOE.md#GSOE_analyze_det_detailssec), which is a selectable link that takes you to the SQL Statement Details, and the [plan state](#GSOC_frozenplans_freeze), such as `(Unfrozen)` or `(Frozen/Explicit)`.

When you successfully prepare an SQL statement, the system generates a new class that implements the statement. If you have set the **Retain cached query source** system-wide configuration option, the source code for this generated class is retained and can be opened for inspection. To do this, go to the InterSystems IRIS Management Portal. From **System** **Administration**, select **Configuration**, then **SQL and Object Settings**, then **SQL**. On this screen you can set the **Retain cached** **query source** option. If this option is not set (the default), the system generates and [deploys the class](GOBJ.md#GOBJ_deploy_classes) and does not save the source code.

You can also set this system-wide option using the `$SYSTEM.SQL.Util.SetOption()` method, as follows: `SET` `status=$SYSTEM.SQL.Util.SetOption("CachedQuerySaveSource",flag,.oldval)`. The *flag* argument is a boolean used to retain (1) or not retain (0) query source code after a cached query is compiled; the default is 0. To determine the current setting, call `$SYSTEM.SQL.CurrentSettings()`.

<a id="GSOC_cachedqueries_listtables"></a>

#### 5.5.3 Listing Tables Referenced by a Cached Query

A cached query can reference multiple tables, views, and procedures.

- For tables referenced by a given cached query or stored procedure, use Management Portal **SQL Statements** tab to [list SQL Statements](GSOE.md#GSOE_analyze_list). You can use the **Filter** option provided with this tab to filter by a **Location(s)** column value:
  - Cached Query: For example, the **Location(s)** column value `%sqlcq.USER.cls2.1` lists all the tables referenced by that cached query in the **Table/View/Procedure Name(s)** column.
  - Stored Procedure: For example, the **Location(s)** column value `Sample.procNamesJoinSP.1` lists all the tables referenced by that stored procedure in the **Table/View/Procedure Name(s)** column.
- For cached queries for a given table, use the Management Portal display of [cached queries](#GSOC_cachedqueries_listing).

<a id="GSOC_cachedqueries_execute"></a>

### 5.6 Executing Cached Queries

- From Dynamic SQL: A `%SQL.Statement` Prepare operation (`%Prepare()`, `%PrepareClassQuery()`, or `%ExecDirect()`) creates a cached query. A Dynamic SQL [%Execute()](GSQL.md#GSQL_dynsql_execute) method using the same instance executes the most recently prepared cached query.
- From the Management Portal SQL Interface: Follow the [Listing Cached Queries](#GSOC_cachedqueries_listing) instructions above. From the selected cached query’s **Catalog Details** tab, click the **Execute** link.

<a id="GSOC_cachedqueries_lock"></a>

### 5.7 Cached Query Lock

Issuing a Prepare or Purge statement automatically requests an exclusive system-wide lock while the cached query metadata is updated. SQL supports the system-wide CachedQueryLockTimeout option of the `$SYSTEM.SQL.Util.SetOption()` method. This option governs lock timeout when attempting to acquire a lock on cached query metadata. The default is 120 seconds. This is significantly longer than the standard SQL lock timeout, which defaults to 10 seconds. A System Administrator may need to modify this cached query lock timeout on systems with large numbers of concurrent Prepare and Purge operations, especially on a system which performs bulk purges involving a large number (several thousand) cached queries.

`SET status=$SYSTEM.SQL.Util.SetOption("CachedQueryLockTimeout",seconds,.oldval)` method sets the timeout value system-wide:

```objectscript
SetCQTimeout
   SET status=$SYSTEM.SQL.Util.SetOption("CachedQueryLockTimeout",150,.oldval)
   WRITE oldval," initial value cached query seconds",!!
SetCQTimeoutAgain
   SET status=$SYSTEM.SQL.Util.SetOption("CachedQueryLockTimeout",180,.oldval2)
   WRITE oldval2," prior value cached query seconds",!!
ResetCQTimeoutToDefault
   SET status=$SYSTEM.SQL.Util.SetOption("CachedQueryLockTimeout",oldval,.oldval3)
```

CachedQueryLockTimeout sets the cached query lock timeout for all new processes system-wide. It does not change the cached query lock timeout for existing processes.

<a id="GSOC_cachedqueries_purge"></a>

### 5.8 Purging Cached Queries

Whenever you modify (alter or delete) a table definition, any queries based on that table are automatically purged from the query cache on the local system. If you recompile a persistent class, any queries that use that class are automatically purged from the query cache on the local system.

You can explicitly purge cached queries via the Management Portal using one of the [Purge Cached Queries](GSQL.md#GSQL_smp_actions) options. You can explicitly purge cached queries using the SQL command [PURGE CACHED QUERIES](RSQL.md#RSQL_purgecachedqueries). You can explicitly purge cached queries using the SQL Shell [PURGE command](GSQL.md#GSQL_shell_purgecq).

You can use the `$SYSTEM.SQL.PurgeQueries()` method to supply various qualifiers to purge multiple cached queries (such as those that have a particular cached query class name). When called with no qualifiers, the method purges all cached queries in the current namespace.

Purging a cached query also purges related [query performance statistics](GSOE.md#GSOE_profile_statsset).

Purging a cached query also purges related [SQL Statement list entries](GSOE.md#GSOE_analyze_list). SQL Statements listed in the Management Portal may not be immediately purged, you may have to press the **Clean stale** button to purge these entries from the SQL Statements list.

> [!CAUTION]
> When you change the [system-wide default schema name](GSQL.md#GSQL_tables_schema), the system automatically purges all cached queries in all namespaces on the system.

<a id="GSOC_cachedqueries_purgeremote"></a>

#### 5.8.1 Remote Systems

Purging a cached query on a local system does not purge copies of that cached query on mirror systems. Copies of a purged cached query on a remote system must be manually purged.

When a persistent class is modified and recompiled, the local cached queries based on that class are automatically purged. InterSystems IRIS does not automatically purge copies of those cached queries on remote systems. This could mean that some cached queries on a remote system are “stale” (no longer valid). However, when a remote system attempts to use a cached query, the remote system checks whether any of the persistent classes that the query references have been recompiled. If a persistent class on the local system has been recompiled, the remote system automatically purges and recreates the stale cached query before attempting to use it.

<a id="GSOC_cachedqueries_notcached"></a>

### 5.9 SQL Commands That Are Not Cached

The following non-query SQL commands are not cached; they are purged immediately after use:

- Data Definition Language (DDL): CREATE TABLE, ALTER TABLE, DROP TABLE, CREATE VIEW, ALTER VIEW, DROP VIEW, CREATE INDEX, DROP INDEX, CREATE FUNCTION, CREATE METHOD, CREATE PROCEDURE, CREATE QUERY, DROP FUNCTION, DROP METHOD, DROP PROCEDURE, DROP QUERY, CREATE TRIGGER, DROP TRIGGER, CREATE DATABASE, USE DATABASE, DROP DATABASE
- User, Role, and Privilege: CREATE USER, ALTER USER, DROP USER, CREATE ROLE, DROP ROLE, GRANT, REVOKE, %CHECKPRIV
- Locking: LOCK TABLE, UNLOCK TABLE
- Miscellaneous: SAVEPOINT, SET OPTION

Note that if you issue one of these SQL commands from the Management Portal [Execute Query](GSQL.md#GSQL_smp_sqlexecute) interface, the Performance information includes text such as the following: `Cached Query: %sqlcq.USER.cls16`. This appears in indicate that a cached query name was assigned. However, this cached query name is not a link. No cached query was created, and the incremental cached query number `.cls16` was not set aside. InterSystems SQL assigns this cached query number to the next SQL command issued.

<a id="GSOC_hints"></a>

## 6 Specify Optimization Hints in Queries

The InterSystems SQL query optimizer uses sophisticated and flexible algorithms to optimize the performance of complex queries. It incorporates detailed knowledge of table statistics, parallelization strategies, and schema definitions. In the vast majority of cases, the optimizer produces the optimal query plan and delivers the best possible performance without any use intervention.

However, in some situations, such as when investigation unexpected performance behavior, you may with to influence specific aspects of query execution. InterSystems SQL provides query hints for this purpose. These hints should be used selectively and primarily as diagnostic tools.

There are two ways to provide such hints to the query optimizer to force it to employ certain optimizations or avoid others. The first is employing keywords in a **FROM** clause of a **SELECT** statement; the second is specifying comment options.

<a id="GSOC_hints_clausekeys"></a>

### 6.1 Standard Diagnostic Hints

**SELECT** statements can make use of diagnostic hint keywords to assist with diagnosing query performance issues. These keywords selectively enable or disable specific components of query processing, allowing you to isolate the impact of these components. You may also specify multiple keywords, separated by blank spaces, but it is typically more useful to test one component at a time. These hints are supplied in the [**FROM** clause](RSQL.md#RSQL_from), unless otherwise noted.

The following hints are safe for exploratory use and can help identify the root cause of suboptimal performance:

- *%DORUNTIME* and *%NORUNTIME*: Enable or disable Runtime Plan Choice for use in your query. Unlike the other keywords, these options must be specified in the **SELECT** statement, not the **FROM** clause.
- *%FIRSTTABLE*: Identifies a table, specified later in the JOIN sequence, that the query optimizer should use to begin the join sequence. Unlike other keywords, this %FIRSTTABLE takes an argument, `tablename`. See below for an example of its usage in a FROM clause:

  ```
  FROM %FIRSTTABLE P Sample.Employee AS E
    JOIN Sample.Person AS P ON E.Name = P.Name
  ```

- *%INORDER*: Force the query optimizer to perform **JOIN** operations in the order that the tables are listed in the **FROM** clause.
- *%NOFIXEDSTATS*: Ignore fixed table statistics, allowing the optimizer to rely on collected table statistics instead.
- *%NOFPLAN*: Disable the use of frozen plans, ensuring the optimizer generates a new plan.
- *%NOINDEX*: Prevent the query optimizer from using an index on a specific condition in a **WHERE** clause. For example, `WHERE %NOINDEX Age >= 18`.
- *%PARALLEL* and *%NOPARALLEL*: These keywords enable and disable, respectively, parallel execution.

<a id="GSOC_hints_advanced"></a>

### 6.2 Advanced Diagnostic Hints

Other query hints influence internal optimizer behavior and other low-level components. These hints are intended for advanced tuning scenarios that arise when the optimizer may not be selecting the best plan automatically and should never be used without guidance from the InterSystems Worldwide Response Center (WRC). Such hints include (but are not limited to): %ALLINDEX, %FIRSTTABLE, %NOFLATTEN, and %NOTOPOPT.

If the standard diagnostic hint keywords do not help you pinpoint what may be causing suboptimal query performance, contact the WRC, which can help discover the root cause of your issues and may direct you to use these advanced diagnostic hints.
