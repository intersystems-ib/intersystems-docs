---
id: ASECURITYAPI
title: Using Security APIs and Role Escalation
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 14
source_pdf: PDF/pdfs.zip!pdfs/pdfs/ASECURITYAPI.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=ASECURITYAPI"
generated_by: pdf2md.py 1.0.0
---

# Using Security APIs and Role Escalation

## Contents

- [1 List of Security APIs](#ASECURITYAPI_list)
- [2 Acquiring Privileges](#ASECURITYAPI_privs)
- [3 Role Escalation](#ASECURITYAPI_escalation)
  - [3.1 Macros](#ASECURITYAPI_escalation_macros)
- [4 Caller Verification](#ASECURITYAPI_callerverification)
- [5 Querying Security Tables](#ASECURITYAPI_sql)
  - [5.1 Query API](#ASECURITYAPI_sql_queryapi)
  - [5.2 Embedded and Dynamic SQL](#ASECURITYAPI_sql_embeddeddynamic)

Starting with InterSystems IRIS 2025.2, all security APIs (that is, classes that access data stored in the IRISSECURITY database) require the following privileges:

- `%DB_IRISSYS:R`
- `%Admin_Secure:U`

The `OAuth2` classes also require one of the following, depending on the class and operation:

- `%Admin_OAuth2_Client:U`— Creating and using InterSystems IRIS as a client or resource server.
- `%Admin_OAuth2_Server:U` — Configuring and using InterSystems IRIS as an authorization server.
- `%Admin_OAuth2_Registration:U` — Revoking access tokens and registering clients for an InterSystems IRIS authorization server.

If a security API is called without these privileges, an `Access Denied` error is returned to the caller, and the attempt is recorded in the audit log as a `%System/%Security/AccessDenied` event.

<a id="ASECURITYAPI_list"></a>

## 1 List of Security APIs

A security API is defined as any class that accesses data stored in IRISSECURITY. The following is a list of all such classes:

- `OAuth2.AccessToken`
- `OAuth2.Client`
- `OAuth2.ResourceServer`
- `OAuth2.ServerDefinition`
- `OAuth2.ClientMetadata`
- `OAuth2.ServerDefinitionMetadata`
- `OAuth2.ServerMetadata`
- `OAuth2.ResourceServer.Mapping`
- `OAuth2.ResourceServer.Metadata`
- `OAuth2.Server.AccessToken`
- `OAuth2.Server.AuthMetadata`
- `OAuth2.Server.Client`
- `OAuth2.Server.Configuration`
- `OAuth2.Server.JWTid`
- `OAuth2.Server.RotatedRefreshToken`
- `OAuth2.Server.ServerClientMetadata`
- `%OAuth2.Server.Properties`
- `OAuth2.Server.Session`
- `Security.Applications`
- `Security.DocDBs`
- `Security.Domains`
- `Security.Events`
- `Security.KMIPServer`
- `Security.LDAPConfigs`
- `Security.Resource`
- `Security.Resources`
- `Security.Roles`
- `Security.Servers`
- `Security.Services`
- `Security.SQLAdminPrivilegeSet`
- `Security.SQLPrivileges`
- `Security.SQLRoleGrantOption`
- `Security.SSLConfigs`
- `Security.System`
- `Security.Users`
- `Security.WebAppPctAccess`
- `%SYS.FileSystemAccess`
- `%SYS.PhoneProviders`
- `%SYS.TokenAuth`
- `%SYS.X509Credentials`
- `%SYS.MFT.Connection.Base`
- `%SYS.MFT.Connection.Box`
- `%SYS.MFT.Connection.Dropbox`
- `%SYS.MFT.Connection.Kiteworks`
- `%SYS.OAuth2.Request`
- `%SYS.OpenAM.IdentityServices`

<a id="ASECURITYAPI_privs"></a>

## 2 Acquiring Privileges

You can get the required privileges in the following ways:

- Role assignment — Owning a role that has the privilege. The following is a list of each privilege and the predefined roles that have them:
  - `%DB_IRISSYS:R` — %DB_IRISSYS_READ, %Manager
  - `%Admin_Secure:U` — %Admin_Secure, %SecurityAdministrator
  - `%Admin_OAuth2_*:U` — %SecurityAdministrator
- Role escalation for IRISSYS routines — Executing a % routine or class which physically resides in the IRISSYS database and sets [`$ROLES`](RCOS.md#RCOS_vroles) directly.
- [Application or matching roles](GSA.md#GSA_manage_applications_props) escalation
- `%All` role — Having the `%All` role gives this (and all other) privileges.

The second method, role escalation, is the most versatile and is the primary subject of this article.

<a id="ASECURITYAPI_escalation"></a>

## 3 Role Escalation

A process can modify its privileges through role escalation by [adding a role to its `$ROLES` variable](RCOS.md#RCOS_vroles_set_roles) (for example, the predefined `%DB_IRISSYS_READ` and `%Admin_Secure` roles) if any of the following are true:

- The method or routine resides in the `IRISSYS` database.
- The method or routine is mapped to the `IRISSYS` database.

As a best practice, you should also use [**NEW $ROLES**](RCOS.md#RCOS_vroles_new_roles) to ensure that the role escalation only lasts until the end of the method or routine.

For example, a method can add use the role `NewRole` until the end of its call with the following:

```objectscript
 NEW $ROLES
 SET $ROLES=$ROLES_",NewRole"
```

You can use this to escalate roles for the relevant security APIs. For example, to escalate to the predefined role `%Admin_Secure`:

```objectscript
 NEW $ROLES
 SET $ROLES=$ROLES_",%Admin_Secure"
```

In this example, the routine **SECURITYAPI** is in the `USER` namespace and resides in the `USER` database (`IRISinstallDir\mgr\user\`). `AddRole()` attempts to modify the `$ROLES` value to escalate to `%Admin_Secure`:

```objectscript
AddRole() public {
    WRITE !,"$ROLES="_$ROLES
    SET $ROLES=$ROLES_",%Admin_Secure"
    WRITE !,"$ROLES="_$ROLES
    QUIT
}
```

However, executing this routine results in a `PROTECT` error because the routine does not reside in and is not mapped to the `IRISSYS` database, which are the prerequisites for **SET $ROLES**:

```objectscript
USER>DO AddRole^SECURITYAPI
$ROLES=%Developer,%DB_USER
SET $ROLES=$ROLES_",%Admin_Secure"
^
<PROTECT>SECURITYAPI+5^SECURITYAPI
USER 2d0>
```

To fix this, you can either move or map the routine to the `IRISSYS` database. Classes and routines that start with `%Z` or `%z` are [automatically mapped](RCOS.md#RCOS_appx_identifiers_irissys) to the IRISSYS database.

This example uses the mapping method, changing the name of the routine to `%ZSECURITYAPI`, which maps it to the `IRISSYS` database. This allows the process to run % routines and classes:

```
USER>DO AddRole^%ZSECURITYAPI
$ROLES=%Developer,%DB_USER
$ROLES=%Developer,%Admin_Secure,%DB_USER
USER>WRITE $ROLES
%Developer,%Admin_Secure,%DB_USER
```

For completeness, this is the same routine written in a `%Z` class:

```objectscript
Class %ZUSER.Security [ Abstract ]
{
ClassMethod AddRole()
{
    WRITE !,"$ROLES="_$roles
    SET $ROLES=$ROLES_",%Admin_Secure"
    WRITE !,"$ROLES="_$ROLES
    QUIT
}
}
```

Again, the class name starts with `%Z`, so it's automatically mapped to the `IRISSYS` database:

```objectscript
USER>DO ##Class(%ZUSER.Security).AddRole()
$ROLES=%Developer,%DB_USER
$ROLES=%Developer,%Admin_Secure,%DB_USER
USER>WRITE $ROLES
%Developer,%Admin_Secure,%DB_USER
```

<a id="ASECURITYAPI_escalation_macros"></a>

### 3.1 Macros

To make role escalation more convenient, you can define [macros in an include file](GCOS.md#GCOS_macros). In this example, the include file is called `%ZUSERSecurity.inc`:

```objectscript
 ; Escalates to %DB_IRISSYS_READ, giving the caller %IRISSYS:R
 #Define AddDBIRISSYSRead NEW $ROLES SET $ROLES=$ROLES_", %DB_IRISSYS_READ"
 ; Escalates to %Admin_Secure, giving the caller %Admin_Secure:U
 #Define AddAdminSecure NEW $ROLES SET $ROLES=$ROLES_",%Admin_Secure"
```

Building on the previous example class `%ZUSER.Security`, you can add the following to make it more idiomatic:

- Add the include file (in this case, `%ZUSERSecurity.inc`)
- Add **TRY**/**CATCH** error handling.
- Verify that the caller has the privileges to call the method.
- Restrict which classes and routines can call the method.

<a id="ASECURITYAPI_callerverification"></a>

## 4 Caller Verification

By default, any process in the system can call `%Z` and `%z` classes directly. To restrict this, you can add checks to the beginning of the method to verify that the caller fulfills the specified requirements:

- `%SYSTEM.Security.Check()` — Verifies that the calling user has the specified privileges. As a best practice, you should only explicitly check for permissions on user-defined resources; predefined resources can potentially change between InterSystems IRIS versions.
- `%SYSTEM.Process.CallingDatabase()` — Returns the directory name of the calling routine's database.
- `%SYSTEM.Process.CallingRoutine()` — Returns the name of the calling routine.

In general, you should use at least one of these checks for methods and routines that read or modify security data.

For example, you can add the following line to the beginning of a method to verify that the calling user has the user-defined `APPSECURITY:U` privilege:

```objectscript
 if '$SYSTEM.Security.Check("APPSECURITY","USE") QUIT $$$ERROR($$$AccessDenied)
```

Similarly, suppose you're running the class `USER.APP` in the `USER` namespace and want to call the method `GetUsernameInfo()`:

```objectscript
Class USER.APP [ Abstract ]
{
ClassMethod GetUsernameInfo(Username as %String, byRef Properties as %String) As %Status
{
    QUIT ##Class(%ZUSER.Security).GetUsernameInfo(Username,.Properties)
}
}
```

You can modify the method as follows to test the calling database and routine and verify it can only be called from the `USER.APP` class in the `USER` database:

```objectscript
Include (%ZUSERSecurity, %occErrors)
Class %ZUSER.Security [ Abstract ]
{
ClassMethod GetUsernameInfo(Username As %String, ByRef UserInfo As %String) As %Status
{
    TRY {
        #;Calling user must have the APPSECURITY:USE privilege
        IF '$SYSTEM.Security.Check("APPSECURITY","USE") $$$ThrowStatus($$$ERROR($$$AccessDenied))
        #;Calling class must be USER.APP and physically located in the USER database
        IF ($SYSTEM.Process.CallingRoutine()'="USER.APP.1") ||
($SYSTEM.Process.CallingDatabase()'="/iris/mgr/user/") $$$ThrowStatus($$$ERROR($$$AccessDenied))
        #;Required to change to %SYS namespace to use APIs
        $$$AddDBIRISSYSRead
        #;Required to access security APIs
        $$$AddAdminSecure
        #;On method exit, restore to calling namespace
        NEW $Namespace
        SET $Namespace="%SYS"
        $$$ThrowOnError(##Class(Security.Users).Get(Username,.UserInfo))
    } CATCH Exception {
        RETURN Exception.AsStatus()
    }
    QUIT $$$OK
}
}
```

Here, `GetUsernameInfo()` shows that the user `Bob` is enabled:

```objectscript
USER>SET Status=##Class(USER.APP).GetUsernameInfo("Bob",.UserInfo)
USER>WRITE UserInfo("Enabled")
UserInfo("Enabled")=1
```

The following method disables a user. Before performing role escalation with the `$$$AddDBIRISSYSREAD` and `$$$AddAdminSecure` macros, it verifies that the calling user has `APPSECURITY:U` and that the calling routine/method is either `USER.APP.1` or exists in the `USER` database:

```objectscript
 ClassMethod DisableUser(Username As %String) As %Status
 {
     TRY {
         IF '$SYSTEM.Security.Check("APPSECURITY","USE") $$$ThrowStatus($$$ERROR($$$AccessDenied))
         IF ($SYSTEM.Process.CallingRoutine()'="USER.APP.1") ||
($SYSTEM.Process.CallingDatabase()'="/iris/mgr/user/") $$$ThrowStatus($$$ERROR($$$AccessDenied))
         $$$AddDBIRISSYSRead
         $$$AddAdminSecure
         NEW $Namespace
         SET $Namespace="%SYS"
         SET Properties("Enabled")=0
         $$$ThrowOnError(##Class(Security.Users).Modify(Username,.Properties))
     } CATCH Exception {
         RETURN Exception.AsStatus()
     }
     QUIT $$$OK
 }
```

To disable the user `Bob`:

```objectscript
USER>SET Status=##Class(USER.APP).DisableUser("Bob")
 USER>WRITE Status
 1
 USER>DO ##Class(%ZUSER.Security).GetUsernameInfo("Bob",.UserInfo)
 USER>WRITE UserInfo("Enabled")
 0
```

This next example creates a new role `OAuthRole` which has the following privileges:

- `%Admin_OAuth2_Client:U`
- `%Admin_OAuth2_Server:U`
- `%Admin_OAuth2_Registration:U`

```objectscript
 ClassMethod CreateOAuthRole() As %Status
 {
     TRY {
         IF '$SYSTEM.Security.Check("APPSECURITY","USE") $$$ThrowStatus($$$ERROR($$$AccessDenied))
         IF ($SYSTEM.Process.CallingRoutine()'="USER.APP.1") ||
($SYSTEM.Process.CallingDatabase()'="/iris/mgr/user/") $$$ThrowStatus($$$ERROR($$$AccessDenied))
         $$$AddDBIRISSYSRead
         $$$AddAdminSecure
         NEW $Namespace
         SET $Namespace="%SYS"
         $$$ThrowOnError(##Class(Security.Roles).Create("OAuthRole","OAuth privilege role",
"%Admin_OAuth2_Client:Use,%Admin_OAuth2_Server:Use,%Admin_OAuth2_Registration:Use"))
         RETURN $$$OK
     } CATCH Exception {
         RETURN Exception.AsStatus()
     }
 }
```

For convenience, you can create a macro to escalate to the new `OAuthRole`:

```objectscript
 #Define AddOAuthRole New $Roles Set $Roles=$Roles_",OAuthRole"
```

<a id="ASECURITYAPI_sql"></a>

## 5 Querying Security Tables

Like globals, without `%All`, security tables are restricted and can only be accessed through security APIs.

You can query security tables with the following:

- [Query API](#ASECURITYAPI_sql_queryapi)
- [Embedded and Dynamic SQL](#ASECURITYAPI_sql_embeddeddynamic)

<a id="ASECURITYAPI_sql_queryapi"></a>

### 5.1 Query API

The Query API lets you query security tables with the following:

- Predefined `Query` methods
- Custom queries with `Security.SQLQuery`

Like all other security APIs and classes, these [require](#ASECURITYAPI_escalation) `%DB_IRISSYS:R` and `%Admin_Secure:U`.

The following example uses a predefined `Query` method. To get a list of roles, instead of querying the `Security.Roles` table, it uses the predefined `Security.Roles_List()` query:

```sql
SELECT Name,Description FROM Security.Roles_List()
```

The following example runs the `Security.Users_List()` to return the contents of the `Enabled` column:

```objectscript
 ClassMethod GetUsersEnabledState(ByRef Users As %String) As %Status
 {
     TRY {
         IF '$SYSTEM.Security.Check("APPSECURITY","USE") $$$ThrowStatus($$$ERROR($$$AccessDenied))
         IF ($SYSTEM.Process.CallingRoutine()'="USER.APP.1") ||
($SYSTEM.Process.CallingDatabase()'="/iris/mgr/user/") $$$ThrowStatus($$$ERROR($$$AccessDenied))
         KILL Users
         $$$AddDBIRISSYSRead
         $$$AddAdminSecure
         NEW $Namespace
         SET $Namespace="%SYS"
         SET stmt = ##class(%SQL.Statement).%New()
         $$$ThrowOnError(stmt.%PrepareClassQuery("Security.Users","List",0))
         SET rs = stmt.%Execute("*").%NextResult()
         IF rs.%SQLCODE < 0 $$$ThrowStatus($$$ERROR($$$SQLError, rs.%SQLCODE, rs.%Message))
         WHILE rs.%Next() {
             SET Users(rs.Name)=rs.Enabled
         }
         RETURN $$$OK
     } CATCH Exception {
         RETURN Exception.AsStatus()
     }
 }
```

If you want to create a custom query instead of using the predefined ones, you can create a class query with class `Security.SQLQuery`. For example:

```objectscript
 Query ListEnabled(ROWSPEC = "Name:%String,Enabled:%Boolean") As Security.SQLQuery [ SqlProc ]
 {
     SELECT Name,Enabled FROM Security.Users
     ORDER BY Name
 }
```

You can then use the custom query in your methods. For example, `GetUsersEnabledStateSQLQuery()` calls **ListEnabled**. Because this query, like all other security APIs, requires elevated privileges, this method and performs checks its callers before escalating to `%DB_IRISSYS_READ` and `%Admin_Secure`:

```objectscript
 ClassMethod GetUsersEnabledStateSQLQuery(ByRef Users As %String) As %Status
 {
     TRY {
         IF '$SYSTEM.Security.Check("APPSECURITY","USE") $$$ThrowStatus($$$ERROR($$$AccessDenied))
         IF ($SYSTEM.Process.CallingRoutine()'="USER.APP.1") ||
($SYSTEM.Process.CallingDatabase()'="/iris/mgr/user/") $$$ThrowStatus($$$ERROR($$$AccessDenied))
         KILL Users
         $$$AddDBIRISSYSRead
         $$$AddAdminSecure
         NEW $Namespace
         SET $Namespace="%SYS"
         SET stmt = ##class(%SQL.Statement).%New()
         $$$ThrowOnError(stmt.%PrepareClassQuery("%ZUSER.Security","ListEnabled",0))
         SET rs = stmt.%Execute().%NextResult()
         IF rs.%SQLCODE < 0 $$$ThrowStatus($$$ERROR($$$SQLError, rs.%SQLCODE, rs.%Message))
         WHILE rs.%Next() {
             SET Users(rs.Name)=rs.Enabled
         }
         RETURN $$$OK
     } CATCH Exception {
         RETURN Exception.AsStatus()
     }
 }
```

<a id="ASECURITYAPI_sql_embeddeddynamic"></a>

### 5.2 Embedded and Dynamic SQL

While you can query the security database with [Embedded](GSQL.md#GSQL_esql) and [Dynamic](GSQL.md#GSQL_dynsql) SQL, this accesses security globals directly (as opposed to the provided APIs); this form of direct access requires `%All`, which is more dangerous and not recommended.

The following examples use a macro to escalate to `%All`:

```objectscript
 #define AddAllRole New $Roles Set $Roles=$Roles_",%All"
```

To return the contents of the `Enabled` column with embedded SQL:

```objectscript
 ClassMethod GetUsersEnabledStateEmbeddedSQL(ByRef Users As %String) As %Status
 {
     TRY {
         IF '$SYSTEM.Security.Check("APPSECURITY","USE") $$$ThrowStatus($$$ERROR($$$AccessDenied))
         IF ($SYSTEM.Process.CallingRoutine()'="USER.APP.1") ||
($SYSTEM.Process.CallingDatabase()'="/iris/mgr/user/") $$$ThrowStatus($$$ERROR($$$AccessDenied))
         KILL Users
         $$$AddAllRole
         NEW $Namespace
         SET $Namespace="%SYS"
         &sql(DECLARE C1 CURSOR FOR
            SELECT Name,Enabled INTO :name,:enabled
            FROM Security.Users
            ORDER BY Name)
         &sql(OPEN C1)
           QUIT:(SQLCODE'=0)
         &sql(FETCH C1)
          WHILE (SQLCODE = 0) {
             SET Users(name)=enabled
             &sql(FETCH C1)
         }
         &sql(CLOSE C1)
         RETURN $$$OK
     } CATCH Exception {
         RETURN Exception.AsStatus()
     }
 }
```

Similarly, to return the contents of the `Enabled` column with dynamic SQL:

```objectscript
 ClassMethod GetUsersEnabledStateDynamicSQL(ByRef Users As %String) As %Status
 {
     TRY {
         IF '$SYSTEM.Security.Check("APPSECURITY","USE") $$$ThrowStatus($$$ERROR($$$AccessDenied))
         IF ($SYSTEM.Process.CallingRoutine()'="USER.APP.1") ||
($SYSTEM.Process.CallingDatabase()'="/iris/mgr/user/") $$$ThrowStatus($$$ERROR($$$AccessDenied))
         KILL Users
         $$$AddAllRole
         NEW $Namespace
         SET $Namespace="%SYS"
         SET query="SELECT * FROM Security.Users"
         SET rs=##class(%SQL.Statement).%ExecDirect(,query)
         IF (rs.%SQLCODE < 0) $$$ThrowStatus($$$ERROR($$$SQLError, rs.%SQLCODE, rs.%Message))
         WHILE rs.%Next(.sc) {
             Set Users(rs.%Get("Name"))=rs.%Get("Enabled")
         }
         RETURN $$$OK
     } CATCH Exception {
         RETURN Exception.AsStatus()
     }
 }
```
