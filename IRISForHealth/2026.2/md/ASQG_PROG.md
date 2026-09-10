---
id: ASQG_PROG
title: Using the SQL Gateway Programmatically
product: IRISForHealth
version: 2026.2
release: Version 2026.2
doc_date: 2026-09-09
pages: 14
source_pdf: PDF/pdfs.zip!pdfs/pdfs/ASQG_PROG.pdf
source_url: "https://docs.intersystems.com/irisforhealth20262/csp/docbook/DocBook.UI.Page.cls?KEY=ASQG_PROG"
generated_by: pdf2md.py 1.0.0
---

# Using the SQL Gateway Programmatically

## Contents

- [1 FetchSamples Example](#ASQG_PROG_fetch)
- [2 Creating and Using an External Data Set](#ASQG_PROG_dataset)
- [3 Calling ODBC Functions Directly](#ASQG_PROG_odbc)
- [4 Quick Reference for %SQLGatewayConnection](#ASQG_PROG_refapi)
  - [4.1 Overview of the %SQLGatewayConnection API](#ASQG_PROG_refapi_overview)
  - [4.2 %SQLGatewayConnection Methods and Properties](#ASQG_PROG_refapi_methods)
  - [4.3 Supported ODBC Function Calls](#ASQG_PROG_refapi_p-user)

> [!IMPORTANT]
> This article is intended only for developers who need to maintain existing legacy code. When developing new code to access the ODBC SQL Gateway programmatically, InterSystems strongly recommends use of the XDBC Gateway, which provides a much simpler and more maintainable way to accomplish the same tasks.

> [!NOTE]
> This article assumes that you have significant experience using ODBC API calls — it is not intended to provide details on how to use ODBC functions. If you encounter any problems, you can monitor the SQL Gateway by enabling logging for both InterSystems IRIS and ODBC (see the “Logging and Environment Variables” chapter in *Using the InterSystems ODBC Driver*).

If you require options that are not provided by the SQL Gateway wizards, you can use the `%Library.SQLGatewayConnection` class to call ODBC functions from ObjectScript. You can either execute a dynamic query (obtaining a result set) or you can perform low-level ODBC programming. The following topics are discussed in this chapter:

- [FetchSamples Example](#ASQG_PROG_fetch) — lists a simple program that opens a connection, runs a query, and accesses the result set.
- [Creating and Using an External Data Set](#ASQG_PROG_dataset) — demonstrates using `%SQL.Statement` methods to run queries and access data sets.
- [Calling ODBC Functions Directly](#ASQG_PROG_odbc) — demonstrates how to call ODBC query functions directly, rather than through `%SQL.Statement`.
- [Quick Reference for %SQLGatewayConnection](#ASQG_PROG_refapi) — provides details about the supported methods and properties.

In the rest of this chapter, `%Library.SQLGatewayConnection` is referred to by its abbreviated name, `%SQLGatewayConnection`.

<a id="ASQG_PROG_fetch"></a>

## 1 FetchSamples Example

The following example provides a simple demonstration of how to open a connection, prepare and execute a query, and access the resulting data set. See the entries in “[Quick Reference for %SQLGatewayConnection](#ASQG_PROG_refapi)” for information on [`Connect()`](#ASQG_PROG_refapi_connect), [`Disconnect()`](#ASQG_PROG_refapi_disconnect), [ConnectionHandle](#ASQG_PROG_refapi_p-connection-handle), and [sqlcode](#ASQG_PROG_refapi_p-sqlcode). See the Quick Reference section on “[Supported ODBC Function Calls](#ASQG_PROG_refapi_odbdfunc)” for a list of supported ODBC functions and the `%SQLGatewayConnection` methods that call them.

**ClassMethod FetchSamples**

```objectscript
ClassMethod FetchSamples()
{
   #include %occInclude
   //Create new SQL Gateway connection object
   set gc=##class(%SQLGatewayConnection).%New()
   if gc=$$$NULLOREF quit $$$ERROR($$$GeneralError,"Cannot create %SQLGatewayConnection.")
   //Make connection to target DSN
   set pDSN="Cache Samples"
   set usr="_system"
   set pwd="SYS"
   set sc=gc.Connect(pDSN,usr,pwd,0)
   if $$$ISERR(sc) quit sc
   if gc.ConnectionHandle="" quit $$$ERROR($$$GeneralError,"Connection failed")
   set sc=gc.AllocateStatement(.hstmt)
   if $$$ISERR(sc) quit sc
   //Prepare statement for execution
   set pQuery= "select * from Sample.Person"
   set sc=gc.Prepare(hstmt,pQuery)
   if $$$ISERR(sc) quit sc
   //Execute statement
   set sc=gc.Execute(hstmt)
   if $$$ISERR(sc) quit sc
   //Get list of columns returned by query
   set sc=gc.DescribeColumns(hstmt, .columnlist)
   if $$$ISERR(sc) quit sc
   //display column headers delimited by ":"
   set numcols=$listlength(columnlist)-1  //get number of columns
   for colnum=2:1:numcols+1 {
      Write $listget($listget(columnlist,colnum),1),":"
   }
   write !
   //Return first 200 rows
   set sc=gc.Fetch(hstmt)
   if $$$ISERR(sc) quit sc
   set rownum=1
   while((gc.sqlcode'=100) && (rownum<=200)) {
      for ii=1:1:numcols {
         set sc=gc.GetData(hstmt, ii, 1, .val)
         write " "_val
         if $$$ISERR(sc) break
      }
      set rownum=rownum+1
      write !
      set sc=gc.Fetch(hstmt)
      if $$$ISERR(sc) break
   }
   //Close cursor and then disconnect
   set sc=gc.CloseCursor(hstmt)
   if $$$ISERR(sc) quit sc
   set sc=gc.Disconnect()
   quit sc
}
```

<a id="ASQG_PROG_dataset"></a>

## 2 Creating and Using an External Data Set

To create and use a data set that queries an external database, do the following:

1. Create an instance of `%SQLGatewayConnection` via the `%New()` method.
2. Call the [`Connect()`](#ASQG_PROG_refapi_connect) method of that instance, passing arguments that specify the ODBC data source name, as well as the username and password that are needed to log in to that source, if necessary.

  The `Connect()` method has the following signature:

  ```
  method Connect(dsn, usr, pwd, timeout) as %Status
  ```

  Here *dsn* is the DSN for the data source, *usr* is a user who can log in to that data source, *pwd* is the corresponding password, and *timeout* specifies how long to wait for a connection.

3. Create an instance of `%ResultSet` via the `%New()` method, providing the string argument `"%DynamicQueryGW:SQLGW"`.

> [!NOTE]
> This is slightly different from the argument that you use with a typical dynamic query (`"%DynamicQuery:SQL"`).

4. Invoke the `Prepare()` method of the result set. The first argument should be a string that consists of a SQL query, the second argument should be omitted, and the third argument should be the instance of `%SQLGatewayConnection`.
5. Call the `Execute()` method of the result set, optionally providing any arguments in the order expected by the query. This method returns a status, which should be checked.

To use the result set, you generally examine it one row at a time. You use methods of `%ResultSet` to retrieve information such as the value in a given column. Typically you iterate through all the rows using `Next()`, as demonstrated in the following example:

**Example**

```objectscript
ClassMethod SelectAndWrite() as %Status
{
    Set conn=##class(%SQLGatewayConnection).%New()
    Set sc=conn.Connect("AccessPlayground","","")
    If $$$ISERR(sc) do $System.Status.DisplayError(sc) quit
    Set res=##class(%ResultSet).%New("%DynamicQueryGW:SQLGW")
    Set sc=res.Prepare("SELECT * FROM PEOPLE",,conn)
    If $$$ISERR(sc) do $System.Status.DisplayError(sc) quit
    Set sc=res.Execute()
    If $$$ISERR(sc) do $System.Status.DisplayError(sc) quit
    While res.Next()
    { Write !,res.GetData(1)," ",res.GetData(2)," ",res.GetData(3)
    }
    Set sc=conn.Disconnect()
    Quit sc
}
```

For more information on `%ResultSet`, see the chapter “[Using Dynamic SQL](GSQL.md#GSQL_dynsql)” in [*Using InterSystems SQL*](GSQL.md). Also see the class documentation for `%ResultSet`.

<a id="ASQG_PROG_odbc"></a>

## 3 Calling ODBC Functions Directly

If `%SQL.Statement` does not provide enough control, you can use the `%SQLGatewayConnection` class to access ODBC directly. It provides a set of methods that correspond to ODBC functions (see “[Supported ODBC Function Calls](#ASQG_PROG_refapi_odbdfunc)”), as well as other utility functions. You can connect to and use an ODBC-compliant database and then perform low-level ODBC programming. The overall procedure is as follows:

1. Create an instance of `%SQLGatewayConnection` via the `%New()` method.
2. Call the [`Connect()`](#ASQG_PROG_refapi_connect) method of that instance, passing arguments that specify the ODBC data source name, as well as the username and password that are needed to log in to that source, if necessary.
3. Call the [`AllocateStatement()`](#ASQG_PROG_refapi_allocate-statement) method and receive (by reference) a statement handle.
4. Call other methods of the SQL Gateway instance, using that statement handle as an argument. Most of these methods call ODBC functions.

The following simple example demonstrates this procedure. It is similar to the example in the previous section, but it uses the `%SQLGatewayConnection` versions of `Prepare()` and `Execute()` to call ODBC query functions `SQLPrepare()` and `SQLExecute()` directly, rather than using the `%SQL.Statement` methods:

**Executing a query using** `%SQLGatewayConnection` **methods**

```objectscript
ClassMethod ExecuteQuery(mTable As %String)
{
   set mDSN="DSNtest"
   set mUsrName="SYSDBA"
   set mUsrPwd="masterkey"
   // Create an instance and connect
   set gateway=##class(%SQLGatewayConnection).%New()
   set status=gateway.Connect(mDSN,mUsrName,mUsrPwd)
   if $$$ISERR(status) do $System.Status.DisplayError(status) quit $$$ERROR()
   set hstmt=""
   // Allocate a statement
  set status=gateway.AllocateStatement(.hstmt)
   if $$$ISERR(status) do $System.Status.DisplayError(status) quit $$$ERROR()
   // Use %SQLGatewayConnection to call ODBC query functions directly
   set status=gateway.Prepare(hstmt,"SELECT * FROM "_mTable)
   if $$$ISERR(status) do $System.Status.DisplayError(status) quit $$$ERROR()
   set status=gateway.Execute(hstmt)
   if $$$ISERR(status) do $System.Status.DisplayError(status) quit $$$ERROR()
   quit gateway.Disconnect()
}
```

> [!NOTE]
> **Null Values and Empty Strings**

When you use the methods described in this chapter, remember that InterSystems IRIS and SQL have the following important differences:

- In SQL, `""` represents an empty string.
- In InterSystems IRIS, `""` equals null.
- In InterSystems IRIS, `$char(0)` equals an empty string.

<a id="ASQG_PROG_refapi"></a>

## 4 Quick Reference for %SQLGatewayConnection

- [Overview of the %SQLGatewayConnection API](#ASQG_PROG_refapi_overview)
- [%SQLGatewayConnection Methods and Properties](#ASQG_PROG_refapi_methods)
- [Supported ODBC Function Calls](#ASQG_PROG_refapi_odbdfunc)

<a id="ASQG_PROG_refapi_overview"></a>

### 4.1 Overview of the %SQLGatewayConnection API

The `%SQLGatewayConnection` class provides properties and methods that you can use to manage the connection to the external data source, check status information, and get information about the ODBC shared library. The methods and properties covered in this reference are listed below, organized by usage (see “[Supported ODBC Function Calls](#ASQG_PROG_refapi_odbdfunc)” for methods not listed here):

**Managing the Connection**

The `%SQLGatewayConnection` class provides properties and methods that you can use to manage the connection to the external data source.

- [DSN](#ASQG_PROG_refapi_p-dsn) — (%String property) Data source name of the ODBC-compliant data source to which you want to connect.
- [User](#ASQG_PROG_refapi_p-user) — (%String property) Username to log in to the data source.
- [Password](#ASQG_PROG_refapi_p-password) — (%String property) Associated password
- [ConnectionHandle](#ASQG_PROG_refapi_p-connection-handle) — (%Binary property) The current connection handle to the ODBC-compliant data source.
- [`Connect()`](#ASQG_PROG_refapi_connect) — Establishes a connection to a DSN.
- [`GetConnection()`](#ASQG_PROG_refapi_get-connection) — Establishes a connection using configuration settings to determine the DSN, username, and password.
- [`SetConnectOption()`](#ASQG_PROG_refapi_set-connect-option) — Invokes the ODBC function **SQLSetConnectAttr**.
- [`Disconnect()`](#ASQG_PROG_refapi_disconnect) — Closes the connection.

**Status and Query Methods**

  Most of the methods of `%SQLGatewayConnection` return a status, which you should check. Status information is also available via the following properties and methods:

- [sqlcode](#ASQG_PROG_refapi_p-sqlcode) — (%Integer property) Contains the SQL code return by the last call (if any).
- [GatewayStatus](#ASQG_PROG_refapi_p-gateway-status) — (%Integer property) Indicates the status of the last call.
- [`GetLastSQLCode()`](#ASQG_PROG_refapi_get-last-sql-code) — Returns an SQL code for the last call if this call does not return an SQL code.
- [`GatewayStatusGet()`](#ASQG_PROG_refapi_gateway-status-get) — Returns an error code for the last call.

  The following methods get rows from the result set:

- [`FetchRows()`](#ASQG_PROG_refapi_fetch-rows) — Returns (by reference) a specified number of rows for the given connection handle.
- [`GetOneRow()`](#ASQG_PROG_refapi_get-one-row) — Returns (by reference) the next row for the given connection handle.

  The following methods get and set the values of bound query parameters:

- [`GetParameter()`](#ASQG_PROG_refapi_get-parameter) — Returns (by reference) the current value of the indicated parameter.
- [`SetParameter()`](#ASQG_PROG_refapi_set-parameter) — Sets the value of a previously bound parameter.

**Using the Shared Library**

  The `%SQLGatewayConnection` class provides properties and methods that you can call to get information about the shared library used by the ODBC SQL Gateway.

- [DLLHandle](#ASQG_PROG_refapi_p-dll-handle) — (%Binary property) Handle for the shared library, as currently in use. This is set when you connect.
- [DLLName](#ASQG_PROG_refapi_p-dll-name) — (%String property) Name of the shared library currently in use. This is set when you connect.
- [`GetGTWVersion()`](#ASQG_PROG_refapi_get-gtw-version) — Returns the current version of the shared library.
- [`GetUV()`](#ASQG_PROG_refapi_get-uv) — Returns (by reference) whether the shared library was built as Unicode. Note that this method always returns a status of `$$$OK`.
- [`UnloadDLL()`](#ASQG_PROG_refapi_unload-dll) — Unloads the shared library from the process memory.

<a id="ASQG_PROG_refapi_methods"></a>

### 4.2 %SQLGatewayConnection Methods and Properties

This is an alphabetical listing of selected methods and properties. See “[Supported ODBC Function Calls](#ASQG_PROG_refapi_odbdfunc)” for methods not listed here.

<a id="ASQG_PROG_refapi_allocate-statement"></a>

**AllocateStatement()**

Invokes ODBC function `SQLAllocHandle()` and creates the corresponding structures in the SQL Gateway.

```
method AllocateStatement(ByRef hstmt) as %Status
```

<a id="ASQG_PROG_refapi_connect"></a>

**Connect()**

Establishes a connection to a DSN.

```
method Connect(dsn, usr, pwd, timeout) as %Status
```

If username and password are both empty, this method calls the ODBC function `SQLDriverConnect()`. If that call is unsuccessful or username/password are specified, the method calls the ODBC function `SQLConnect()`.

To connect with an [access token](ROARS.md#ROARS_iam_oauth), specify it with the `ACCESSTOKEN` parameter. For example: (`cs`, the connection string, contains a database name, port, and server):

```objectscript
set cs = cs _ ";ACCESSTOKEN=" _token_";
s gc = ##class(%SQLGatewayConnection).%New()
s st = gc.Connect(cs, "", "")
```

<a id="ASQG_PROG_refapi_p-connection-handle"></a>

If the timeout parameter is not 0, `SQLSetConnectAttr()` is first called to set `SQL_ATTR_LOGIN_TIMEOUT`.

<a id="ASQG_PROG_refapi_disconnect"></a>

**ConnectionHandle property**

`%Binary` property that provides the current connection handle to the ODBC-compliant data source.

**Disconnect()**

<a id="ASQG_PROG_refapi_p-dll-handle"></a>

Closes the connection.

```
method Disconnect() as %Status
```

<a id="ASQG_PROG_refapi_p-dll-name"></a>

**DLLHandle property**

`%Binary` property that provides the handle for the shared library, as currently in use. This is set when you connect.

<a id="ASQG_PROG_refapi_p-dsn"></a>

**DLLName property**

`%String` property that provides the name of the shared library currently in use. This is set when you connect.

<a id="ASQG_PROG_refapi_fetch-rows"></a>

**DSN property**

`%String` property that provides the data source name of the ODBC-compliant data source to which you want to connect.

**FetchRows()**

Returns (by reference) a specified number of rows for the given connection handle.

```
method FetchRows(hstmt, Output rlist As %List, nrows As %Integer) as %Status
```

Here *hstmt* is the connection handle, returned (by reference) from `AllocateStatement()`. Also, *rlist* is the returned list of rows; this is an InterSystems IRIS `$list`. Each item in the list contains a row. If there is no data (`SQL_CODE` `= 100`), fetching is assumed to be successful but the return list is empty.

> [!CAUTION]
> This method is primarily useful for testing, and it truncates character fields up to 120 characters so that more fields would fit in a row. Use `GetData()` instead when you need non-truncated data.

<a id="ASQG_PROG_refapi_p-gateway-status"></a>

**GatewayStatus property**

`%String` property that provides the status of the last call. Status value will be one of the following:

- 0 - success
- -1 - SQL error
- -1000 - critical error

<a id="ASQG_PROG_refapi_gateway-status-get"></a>

**GatewayStatusGet()**

  Returns an error code for the last call.

  ```
  method GatewayStatusGet() as %Integer
  ```

  It does not initialize the error code and can be called multiple times. See the previous notes for the `GatewayStatus` property.

<a id="ASQG_PROG_refapi_get-connection"></a>

**GetConnection()**

  Establishes a connection, using configuration file entries to determine the DSN, user name, and password.

<a id="ASQG_PROG_refapi_get-gtw-version"></a>

  ```
  method GetConnection(conn, timeout) as %Status
  ```

**GetGTWVersion()**

  Returns the current version of the shared library.

<a id="ASQG_PROG_refapi_get-last-sql-code"></a>

  ```
  method GetGTWVersion() as %Integer
  ```

**GetLastSQLCode()**

  Returns an SQL code for the last call if this call does not return an SQL code (for example, if you used `SQLGetData()`).

<a id="ASQG_PROG_refapi_get-one-row"></a>

  ```
  method GetLastSQLCode() as %Integer
  ```

**GetOneRow()**

  Returns (by reference) the next row for the given connection handle.

  ```
  method GetOneRow(hstmt, ByRef row) as %Status
  ```

  Here *hstmt* is the connection handle, returned (by reference) from `AllocateStatement()`. Also, *row* is the returned row, an InterSystems IRIS `$list`. Each item in the list contains a field. If there is no data (SQL_CODE = 100), fetching is assumed to be successful but the return list is empty.

<a id="ASQG_PROG_refapi_get-parameter"></a>

> [!CAUTION]
> This method is primarily useful for testing, and it truncates character fields up to 120 characters so that more fields would fit in a row. Use `GetData()` instead when you need non-truncated data.

**GetParameter()**

  Returns (by reference) the current value of the indicated parameter.

  ```
  method GetParameter(hstmt, pnbr, ByRef value) as %Status
  ```

  Here *hstmt* is the connection handle returned (by reference) from `AllocateStatement()` and *pnbr* is the ordinal number of the parameter.

<a id="ASQG_PROG_refapi_get-uv"></a>

**GetUV()**

  Returns (by reference) whether the shared library was built as Unicode.

  ```
  method GetUV(ByRef infoval) as %Status
  ```

  Note that this method always returns a status of `$$$OK`.

<a id="ASQG_PROG_refapi_p-password"></a>

**Password property**

<a id="ASQG_PROG_refapi_set-connect-option"></a>

  `%String` property that provides the associated password.

**SetConnectOption()**

  Invokes the ODBC function `SQLSetConnectAttr()`.

  ```
  method SetConnectOption(opt, val) as %Status
  ```

<a id="ASQG_PROG_refapi_set-parameter"></a>

  Only integer values are supported. Integer values for the *opt* argument may be taken from the `sql.h` and `sqlext.h` header files.

**SetParameter()**

  Sets the value of a previously bound parameter.

  ```
  method SetParameter(hstmt, pvalue, pnbr) as %Status
  ```

  Here *hstmt* is the connection handle returned (by reference) from `AllocateStatement()`, *pvalue* is the value to use, and *pnbr* is the ordinal number of the parameter. The parameters are stored in `$list` format. If the allocated buffer

<a id="ASQG_PROG_refapi_p-sqlcode"></a>

  is not sufficient, a new buffer will be allocated.

<a id="ASQG_PROG_refapi_unload-dll"></a>

**sqlcode property**

  `%Integer` property that provides the SQL code returned by the last call (if any).

**UnloadDLL()**

  Unloads the shared library for the ODBC SQL Gateway from the process memory.

  ```
  method UnloadDLL() as %Status
  ```

**User property**

  `%String` property that provides the username to log in to the data source.

<a id="ASQG_PROG_refapi_p-user"></a><a id="ASQG_PROG_refapi_odbdfunc"></a>

### 4.3 Supported ODBC Function Calls

The following table lists ODBC functions directly supported by corresponding `%SQLGatewayConnection` methods, and links to the class documentation for those methods. See “[Calling ODBC Functions Directly](#ASQG_PROG_odbc)” for an example that calls

<a id="GENSYM__1"></a>

methods to invoke ODBC functions **SQLPrepare** and **SQLExecute**.

This chapter is not intended as a detailed reference for these methods. For details on method arguments, actions, and return values, see the InterSystems Class Library reference for `%SQLGatewayConnection`.

***Table 1: Calling ODBC Functions from %SQLGatewayConnection***

| ODBC Function | ObjectScript methods that call the function |
| --- | --- |
| SQLAllocHandle | AllocateStatement() |
| SQLBindParameter | BindParameter(), BindParameters() |
| SQLCloseCursor | CloseCursor() |
| SQLColAttribute | DescribeColumns() |
| SQLColumnPrivileges | ColumnPrivileges(), ColumnPrivilegesW() |
| SQLColumns | Columns(), ColumnsW() |
| SQLDescribeCols | DescribeColumns() |
| SQLDescribeParam | DescribeParameters() |
| SQLDiagRec | GetErrorList() |
| SQLEndTran | Transact() |
| SQLExecute | Execute() |
| SQLFetch | Fetch() |
| SQLForeignKeys | ForeignKeys(), ForeignKeysW() |
| SQLFreeHandle | DropStatement() |
| SQLFreeStmt | UnbindParameters() |
| SQLGetData | GetData(), GetDataL(), GetDataLW(), GetDataW() |
| SQLGetInfo | GetInfo() |
| SQLGetTypeInfo | GetTypeInfo() |
| SQLMoreResults | MoreResults() |
| SQLNumParams | DescribeParameters() |
| SQLParamData | ParamData() |
| SQLPrepare | Prepare(), PrepareW() |
| SQLPrimaryKeys | PrimaryKeys(), PrimaryKeysW() |
| SQLProcedureColumns | DescribeProcedureColumns(), DescribeProcedureColumnsW() |
| SQLProcedures | DescribeProcedures(), DescribeProceduresW() |
| SQLPutData | PutData(), PutDataW() |
| SQLRowCount | RowCount() |
| SQLSetConnectAttr | SetConnectOption() |
| SQLSetStmtAttr | SetStmtOption() |
| SQLSpecialColumns | SpecialColumns(), SpecialColumnsW() |
| SQLStatistics | Statistics(), StatisticsW() |
| SQLTablePrivileges | TablePrivileges(), TablePrivilegesW() |
| SQLTables | Tables(), TablesW() |
