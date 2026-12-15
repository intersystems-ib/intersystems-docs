---
id: GIEMISC
title: General Installation Details
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 38
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GIEMISC.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=GIEMISC"
generated_by: pdf2md.py 1.0.0
---

# General Installation Details

## Contents

- [1 Installation Directory](#1-installation-directory)
  - [1.1 Reusing Installation Files](#GIEMISC_file_reuse)
- [2 Setup Types](#2-setup-types)
  - [2.1 Setup Types](#GIEMISC_type_setup)
  - [2.2 Preexisting CSP Gateway](#GIEMISC_type_csp)
- [3 Character Width Setting](#3-character-width-setting)
- [4 Port Numbers](#4-port-numbers)
- [5 Creating and Using an Installation Manifest](#5-creating-and-using-an-installation-manifest)
  - [5.1 Overview of an Installation Manifest](#GIEMISC_manifest_overview)
  - [5.2 Creating an Installation Manifest](#GIEMISC_manifest_basics)
    - [5.2.1 Manifest Class Definition](#GIEMISC_manifest_class)
    - [5.2.2 Common Manifest Options](#GIEMISC_manifest_options)
    - [5.2.3 Variables Within <Manifest> Tags](#GIEMISC_manifest_vars)
    - [5.2.4 List of <Manifest> Tags](#GIEMISC_manifest_tags)
  - [5.3 Using the Manifest](#GIEMISC_manifest_invoke)
    - [5.3.1 Manually](#531-manually)
    - [5.3.2 During Installation](#GIEMISC_manifest_invoke_auto)
  - [5.4 Installation Manifest Examples](#GIEMISC_manifest_example)
    - [5.4.1 Blank Template](#GIEMISC_manifest_example_template)
    - [5.4.2 Create a Namespace](#GIEMISC_manifest_example_namespace)
    - [5.4.3 Compile After an Upgrade](#GIEMISC_manifest_example_compile)
- [6 Configuring Multiple InterSystems IRIS Instances](#6-configuring-multiple-intersystems-iris-instances)
- [7 Changing the InterSystems IRIS Language](#7-changing-the-intersystems-iris-language)
- [8 Troubleshooting Web Server Setup](#8-troubleshooting-web-server-setup)
  - [8.1 Documentation Links Not Working](#GIEMISC_wstroubleshoot_doc)
  - [8.2 Windows and IIS](#GIEMISC_wstroubleshoot_iis)
    - [8.2.1 VS Code Troubleshooting](#821-vs-code-troubleshooting)
    - [8.2.2 Restarting IIS](#GIEMISC_wstroubleshoot_iis_restart)
    - [8.2.3 Repairing or Modifying Your Instance](#GIEMISC_wstroubleshoot_iis_repair)
- [9 Healthcare Specific Tasks](#9-healthcare-specific-tasks)
  - [9.1 Changing the HS_Services Password](#GIEMISC_healthcare_hsservices)

<a id="GIEMISC_defaultdir"></a>

## 1 Installation Directory

The installation directory is the directory in which an InterSystems IRIS instance is installed. In general, this directory should be empty before installation. Throughout the documentation, this is referred to as *install-dir*. Once InterSystems IRIS is installed, it is impossible to change the installation directory.

There are several restrictions to what you can specify as the *install-dir*. The directory must be a fully resolved physical path, containing no symbolic links. The name of the directory can only use characters in the US ASCII character set, and cannot contain a caret (^). Also, InterSystems IRIS *cannot* be installed into a directory that is:

- a UNC (non-local) path.
- at the root level of a drive (such as `C:\`).
- anywhere under the `\Program Files` directory.

If unspecified during installation, *install-dir* uses a default value. This default varies by platform, installation type, and user choice, as shown in the following table:

| Platform | Installation Type | Default Directory |
| --- | --- | --- |
| Windows | attended | C:\InterSystems\Iris (or IrisN when multiple instances exist), unless<br>installing user specifies otherwise. |
|  | unattended | C:\InterSystems\Iris (or IrisN when multiple instances exist), unless<br>INSTALLDIR property specifies otherwise. |
| ®<br>UNIX , Linux,<br>macOS | attended | No default; installing user must specify.<br>Do not choose the /home directory, any of its subdirectories, or the<br>/usr/local/etc/irissys directory. |
|  | unattended | No default; ISC PACKAGE INSTALLDIR parameter required.<br>_ _ |

<a id="GIEMISC_file_reuse"></a>

### 1.1 Reusing Installation Files

In general, you should install InterSystems IRIS to an empty directory. If you specify a non-empty directory (for example, the directory of a different, previously uninstalled instance), your new installation of InterSystems IRIS automatically reuses any relevant files, like [`iris.cpf`](RACS.md#RACS_cpf) and your license file. While this can be useful for certain use cases like configuring failover clusters, this can cause issues if these files are invalid or incompatible with your new installation. For example, installation will fail if the license is expired, and your instance will not start if there are invalid configuration parameters in `iris.cpf`.

<a id="GIEMISC_type"></a>

## 2 Setup Types

During installation, you can choose which components of InterSystems IRIS you would like to install. The options are:

<a id="GIEMISC_type_setup"></a>

### 2.1 Setup Types

- **Development** — Includes the InterSystems IRIS Database Engine (SQL Gateway, Server Monitoring Tools, [InterSystems Package Manager](AIPM.md)), Web Gateway, all supported language bindings, and database drivers. Select this option if you plan to use this instance to perform both client and server tasks.
- **Server** — Includes InterSystems IRIS Database Engine (SQL Gateway, Server monitoring tools, [InterSystems Package Manager](AIPM.md)) and Web Gateway. Select this option if you plan to use this instance as an InterSystems IRIS database server which can be accessed by InterSystems IRIS clients.
- **Custom** — Allows user to specify specific components to install or uninstall. Select this option if you plan to install or remove specific InterSystems IRIS components.

On Windows, you can choose from these two additional setup types:

- **Client** — Includes ODBC and JDBC drivers and the InterSystems IRIS Application Development components. Select this option if you plan to use this instance as a client to an InterSystems IRIS database server on this or another computer.
- **Web Server** — Includes Web Gateway. Select this option if you want to install only those parts of InterSystems IRIS that are required for the Web Gateway.

The following table identifies which components are installed for each setup type. When performing a custom installation, you may include only individual components from a group.

<a id="GIEMISC_type_tbl"></a>

**Table 2–1: Components Installed by Setup Type**

| Component Group | Components | Development | Server | Client | Web |
| --- | --- | --- | --- | --- | --- |
| InterSystems IRIS<br>Database Engine<br>(InterSystems IRIS<br>Server) | Server Monitoring Tools<br>SQL Gateway<br>Agent Service (ISCAgent)<br>HotJVM RenderServer/QueuingRen-<br>derServer for Zen Reports<br>Apache FOP (Formatting Objects<br>Processor)<br>InterSystems Package Manager | X | X |  |  |
| InterSystems IRIS<br>launcher (on Windows<br>only) |  | X | X | X |  |
| Database Drivers | ODBC Driver<br>Java Database Connectivity | X |  | X |  |
| InterSystems IRIS<br>Application Development | Java Binding for InterSystems IRIS<br>InterSystems IRIS shared library<br>support<br>.NET Binding for InterSystems IRIS<br>Threaded Server Libraries<br>Other Samples | X |  | X |  |
| Web Gateway | Web Gateway binaries for IIS<br>Web Gateway binaries for Apache<br>2.4.x | X | X |  | X |

<a id="GIEMISC_type_csp"></a>

### 2.2 Preexisting CSP Gateway

If the CSP Gateway is already installed on your system when you install the Web Gateway, the installer automatically upgrades the CSP Gateway to the Web Gateway. However, the installer creates a new copy of the `CSP.ini` file. To preserve the `CSP.ini` file from the CSP Gateway, perform the following steps:

1. Create a backup of the `CSP.ini` file, located in *install-dir*`/CSP/bin`.
2. Execute the Web Gateway installer.
3. Restore the backup of `CSP.ini`.

> [!NOTE]
> Installing the Web Gateway does not close any old connections. To remove these old connections, you must manually close them from the [System Status](GCGI.md#GCGI_check) page.

<a id="GIEMISC_charwidth"></a>

## 3 Character Width Setting

You must choose between 8-bit or Unicode (16-bit) character width for your installation. An 8-bit instance cannot process data in 16-bit format, while a Unicode instance can process both 8-bit and 16-bit data.

If you need your instance to store and process data in a language that uses only Unicode character sets, such as Japanese, you must select Unicode. If the base character set for the locale your instance uses is based on the Latin-1 character set, ISO8859-1, you can select 8-bit, but bear in mind:

- If you select 8-bit, the data stored by your instance is portable only to 8-bit locales based on the same character set.
- If you select Unicode, the data stored by the instance is not portable to an 8-bit instance.

<a id="GIEMISC_ports"></a>

## 4 Port Numbers

A standard installation sets the following port numbers for an InterSystems IRIS instance:

- [*Superserver port number*](RACS.md#RACS_DefaultPort) — `1972`. If taken, then `51773` or the first available subsequent number.
- [*Telnet*](RACS.md#RACS_port) — 23

You can assign different port numbers during a new installation by performing a **Custom** installation (see [Setup Type](#GIEMISC_type)). You cannot enter a port number greater than `65535`.

For information about setting the port numbers on an already-installed instance of InterSystems IRIS, see [Set Port Numbers](GSA.md#GSA_using_instance_port_numbers).

<a id="GIEMISC_manifest"></a>

## 5 Creating and Using an Installation Manifest

This topic describes how to use the `%Installer` utility to create an installation manifest that describes a specific InterSystems IRIS® data platform configuration and use it to generate code to configure an InterSystems IRIS instance.

<a id="GIEMISC_manifest_overview"></a>

### 5.1 Overview of an Installation Manifest

The `%Installer` utility lets you define an installation manifest that describes and configures a specific InterSystems IRIS configuration, rather than a step-by-step installation process. To do so, you create a class that contains an XData block describing the configuration you want, using variables that contain the information usually provided during installation (superserver port, operating system, and so on). You also include in the class a method that uses the XData block to generate code to configure the instance. This appendix provides [installation manifest examples](#GIEMISC_manifest_example) that you can copy and paste to get started.

Once you have defined the manifest, you can call it during installation, from a Terminal session, or from code. The manifest must be run in the `%SYS` namespace.

<a id="GIEMISC_manifest_basics"></a>

### 5.2 Creating an Installation Manifest

This section contains the information needed to create an installation manifest, broken into the following subjects:

- [Manifest Class Definition](#GIEMISC_manifest_class)
- [Common Manifest Options](#GIEMISC_manifest_options)
- [Variables Within <Manifest> Tags](#GIEMISC_manifest_vars)
- [List of <Manifest> Tags](#GIEMISC_manifest_tags)

<a id="GIEMISC_manifest_class"></a>

#### 5.2.1 Manifest Class Definition

To create a class that defines an installation manifest, create a class that meets the following criteria (or start from the blank template in the [Installation Manifest Examples](#GIEMISC_manifest_example) section below):

- The class must include the `%occInclude` include file.
- The class must contain an XData block specifying the details of the installation. The name of the XData block will be used later as an argument. The root element in the XData block must be `<Manifest>`. For details, see “[List of <Manifest> Tags](#GIEMISC_manifest_tags)”.
- The class must define a `setup()` method that refers to the XData block by name, as seen in the [Installation Manifest Examples](#GIEMISC_manifest_example) section.

<a id="GIEMISC_manifest_options"></a>

#### 5.2.2 Common Manifest Options

This section describes some of the common tasks an installation manifest is used to perform. The following options are described:

- [Define Namespaces](#GIEMISC_manifest_namespaces)
- [Add Users and Passwords](#GIEMISC_manifest_userpw)
- [Write to the Manifest Log](#GIEMISC_manifest_messages)
- [Perform Post-Upgrade Tasks](#GIEMISC_manifest_upgrade)

<a id="GIEMISC_manifest_namespaces"></a>

**5.2.2.1 Define Namespaces**

To define namespaces, add any number of `<Namespace>` tags within the `<Manifest>` tag.

If you want to define databases or mappings for a namespace, put a `<Configuration>` tag inside the `<Namespace>` tag. For each database the namespace contains, add a `<Database>` tag within the `<Configuration>` tag. To define mappings, add `<GlobalMapping>`, `<RoutineMapping>`, and `<ClassMapping>` tags beneath the appropriate `<Database>` tag. The `</Configuration>` tag activates the defined mappings.

Also within a `<Namespace>` tag, you can load globals, routines, and classes using the `<Import>` tag. You can also invoke class methods, which in turn can execute routines and access globals that have been imported, with the `<Invoke>` tag.

You can define variables with the `<Var>` tag. To reference a variable within the manifest, use the `${var_name}` syntax. For more information, see [Variables Within <Manifest> Tags](#GIEMISC_manifest_vars) below.

<a id="GIEMISC_manifest_userpw"></a>

**5.2.2.2 Add Users and Passwords**

There are multiple ways to add users (including their roles and passwords) to the installed instance:

- Include a [`<User>`](#GIEMISC_manifest_tags_user) tag in an installation manifest, as described in the [List of <Manifest> Tags](#GIEMISC_manifest_tags).

  The *PasswordVar* parameter of the `<User>` tag specifies the variable containing the password for the user; for example, by defining `PasswordVar="Pwd"`, you are specifying that the value of the variable *Pwd* is the password for a user. There are a variety of ways to populate this variable, but it is ultimately up to you to do this. You might consider using a remote method invocation to another instance of InterSystems IRIS or a web service; the problem with these approaches is that the server that is installing InterSystems IRIS may need internet access. Other possibilities include importing the method you are using to the instance you are installing, or adding a client-side form to the install that prompts for users and passwords, which can be passed to your manifest.

- Edit users in the Management Portal after installation is complete, as described in [Users](GSA.md#GSA_config_user_accounts).
- Using the `Security.Users` class on a staging instance of InterSystems IRIS, as follows:
  1. Export the user information by using the `Security.Users.Export()` method.
  2. Import the user information by adding the following at the beginning of your manifest class (in the `%SYS` namespace):

    ```xml
    <Invoke Class="Security.Users" Method="Import" CheckStatus="true">
    <Arg Value="PathToExportedUserInformation"/>
    </Invoke>
    ```

    where *PathToExportedUserInformation* is the location of the output file specified in the `Security.Users.Export()` method.

<a id="GIEMISC_manifest_messages"></a>

**5.2.2.3 Write to the Manifest Log**

You can define messages to be added to the manifest log by incorporating [<Log>](#GIEMISC_manifest_tags_log) tags in your class, in the following format:

```
<Log Level="<level>" Text="<text>"/>
```

The log level must be in the range of -1 to 3, where -1 is “none” and 3 is “verbose”; if the log level specified in the `setup()` method is equal to or greater than the `Level` property in the `<Log>` tag, the message is logged. The text is limited to 32,000 characters.

You set the log level via the second argument of the `setup()` method (for more information, see “[Using the Manifest](#GIEMISC_manifest_invoke)” later in this appendix). Since this cannot be passed to the manifest from the install, you must set it in the class as follows:

```objectscript
ClassMethod setup(ByRef pVars, pLogLevel As %Integer = 3,
   pInstaller As %Installer.Installer,
   pLogger As %Installer.AbstractLogger)
   As %Status [ CodeMode = objectgenerator, Internal ]
```

You can direct where messages are displayed via the fourth argument (`%Installer.AbstractLogger`) of the `setup()` method; for example, if you instantiate a `%Installer.FileLogger` object referencing an operating system file, all `%Installer` and log messages are directed to that file. (Without this argument, all messages are written to the primary device if `setup()` is called directly, and are ignored if it is executed by the installer.)

<a id="GIEMISC_manifest_upgrade"></a>

**5.2.2.4 Perform Post-Upgrade Tasks**

When upgrading an instance of InterSystems IRIS, you can use an installation manifest to automatically perform any necessary [post-upgrade tasks](GCI.md#GCI_post), such as recompiling code. You do this by using the [`<Invoke>`](#GIEMISC_manifest_tags_invoke) tag to call the class methods described in the [How to Compile Namespaces](GUPE.md#GUPE_compile) section of the “Upgrading InterSystems IRIS” chapter of this book.

See the [Installation Manifest Examples](#GIEMISC_manifest_example) section of this appendix for an example of a manifest that can be used during an upgrade.

<a id="GIEMISC_manifest_vars"></a>

#### 5.2.3 Variables Within <Manifest> Tags

Some tags can contain expressions (strings) that are expanded when the manifest is executed. There are three types of expressions that can be expanded, as follows:

`${<var_name>}` **— Variables**

Expands to the value of the variable. In addition to the predefined variables described in this section, you can specify additional variables with the [<Var>](#GIEMISC_manifest_tags_var) tag.

`${#<param_name>}` **— Class Parameters**

Expands to the value of the specified parameter for the manifest class.

`#{<ObjectScript_expression>}` **— ObjectScript Expressions**

Expands to the specified InterSystems IRIS Object Script expression (which must be properly quoted).

> [!NOTE]
> Parameter expressions are expanded at compile time, which means they can be nested within variable and ObjectScript expressions. Additionally, variable expressions are expanded before ObjectScript expressions and thus can be nested within the latter.

The following table lists the predefined variables that are available to use in the manifest:

| Variable Name | Description |
| --- | --- |
| SourceDir | (Available only when the installer is run) Directory from which the installation<br>(setup irisdb.exe or irisinstall) is running.<br>_ |
| ISCUpgrade | (Available only when the installer is run) Indicates whether this is a new installation or an<br>upgrade. This variable is either 0 (new installation) or 1 (upgrade). |
| CFGDIR | See INSTALLDIR. |
| CFGNAME | Instance name. |
| CPUCOUNT | Number of operating system CPUs. |
| CSPDIR | CSP directory. |
| HOSTNAME | Name of the host server. |
| INSTALLDIR | Directory into which InterSystems IRIS is installed. |
| MGRDIR | Manager (mgr) directory. |
| PLATFORM | Operating system. |
| PORT | InterSystems IRIS superserver port. |
| PROCESSOR | Processor chip. |
| VERSION | InterSystems IRIS version number. |

<a id="GIEMISC_manifest_tags"></a>

#### 5.2.4 List of <Manifest> Tags

All the information for code generation is contained in the outermost XML tag, `<Manifest>`. The tags within `<Manifest>` describe a specific configuration of InterSystems IRIS. This section contains a list of these tags and their function. Not all tags and attributes are listed here; for a complete list, see the %Installer class reference documentation. The default value for an attribute, if any, is listed in square brackets next to each attribute.

> [!IMPORTANT]
> Null arguments cannot be passed in tags in a manifest class. For example, the `<Arg/>` tag passes an empty string, equivalent to `<Arg=""/>`, not null.

- [<Arg>](#GIEMISC_manifest_tags_arg)
- [<ClassMapping>](#GIEMISC_manifest_tags_classmap)
- [<Compile>](#GIEMISC_manifest_tags_compile)
- [<Configuration>](#GIEMISC_manifest_tags_config)
- [<CopyClass>](#GIEMISC_manifest_tags_copyclass)
- [<CopyDir>](#GIEMISC_manifest_tags_copydir)
- [<CopyFile>](#GIEMISC_manifest_tags_copyfile)
- [<CSPApplication>](#GIEMISC_manifest_tags_CSPApplication)
- [<Credential>](#GIEMISC_manifest_tags_credential)
- [<Database>](#GIEMISC_manifest_tags_database)
- [<Default>](#GIEMISC_manifest_tags_default)
- [<Else>](#GIEMISC_manifest_tags_else)
- [<Error>](#GIEMISC_manifest_tags_error)
- [<ForEach>](#GIEMISC_manifest_tags_foreach)
- [<GlobalMapping>](#GIEMISC_manifest_tags_globalmap)
- [<If>](#GIEMISC_manifest_tags_if)
- [<IfDef>](#GIEMISC_manifest_tags_ifdef)
- [<IfNotDef>](#GIEMISC_manifest_tags_ifnotdef)
- [<Import>](#GIEMISC_manifest_tags_import)
- [<Invoke>](#GIEMISC_manifest_tags_invoke)
- [<LoadPage>](#GIEMISC_manifest_tags_loadpage)
- [<Log>](#GIEMISC_manifest_tags_log)
- [<Manifest>](#GIEMISC_manifest_tags_manifest)
- [<Namespace>](#GIEMISC_manifest_tags_namespace)
- [<Production>](#GIEMISC_manifest_tags_production)
- [<Resource>](#GIEMISC_manifest_tags_resource)
- [<Role>](#GIEMISC_manifest_tags_role)
- [<RoutineMapping>](#GIEMISC_manifest_tags_routinemap)
- [<Setting>](#GIEMISC_manifest_tags_setting)
- [<SystemSetting>](#GIEMISC_manifest_tags_systemset)

<a id="GIEMISC_manifest_tags_arg"></a>

- [<User>](#GIEMISC_manifest_tags_user)
- [<Var>](#GIEMISC_manifest_tags_var)

`<Arg>`

Parent tags: [<Invoke>](#GIEMISC_manifest_tags_invoke), [<Error>](#GIEMISC_manifest_tags_error)

Passes an argument into a method called via `<Invoke>` or `<Error>`.

- `Value`—Value of an argument.

<a id="GIEMISC_manifest_tags_classmap"></a>

  ```objectscript
  <Error Status="$$$NamespaceDoesNotExist">
          <Arg Value="${NAMESPACE}"/>
  />
  ```

`<ClassMapping>`

Parent tag: [<Configuration>](#GIEMISC_manifest_tags_config)

Creates a class mapping from a database to the namespace which contains this `<Configuration>` item.

- `Package`—Package to be mapped.
- `From`—Source database used for mapping.

  ```
  <ClassMapping Package="MYAPP"
       From="MYDB"/>
  ```

<a id="GIEMISC_manifest_tags_compile"></a>

`<Compile>`

Parent tag: [<Namespace>](#GIEMISC_manifest_tags_namespace)

Compiles the specified class name by calling `%SYSTEM.OBJ.Compile`(*Class*, *Flags*).

- `Class`—Name of class to be compiled.
- `Flags`—Compilation flags [`ck`].
- `IgnoreErrors`—Continue on error? [`0`]

  ```
  <Compile
      Class="MyPackage.MyClass"
      Flags="ck"
  ```

<a id="GIEMISC_manifest_tags_config"></a>

  ```
      IgnoreErrors=0/>
  ```

`<Configuration>`

Parent tag: [<Namespace>](#GIEMISC_manifest_tags_namespace)

Child tags: [<ClassMapping>](#GIEMISC_manifest_tags_classmap), [<Database>](#GIEMISC_manifest_tags_database), [<GlobalMapping>](#GIEMISC_manifest_tags_globalmap), [<RoutineMapping>](#GIEMISC_manifest_tags_routinemap)

Required as parent tag of configuration tags within <Namespace>. The closing tag (`</Configuration>`) activates the mappings for the databases in the namespace and updates the `.cpf` file.

No properties.

<a id="GIEMISC_manifest_tags_copyclass"></a>

```
<Configuration>
    <Database> . . . />
    <ClassMapping> . . . />
/>
```

`<CopyClass>`

Parent tag: [<Namespace>](#GIEMISC_manifest_tags_namespace)

Copies or moves the source class definition to the target.

- `Src`—Source class.
- `Target`—Target class.
- `Replace`—Overwrite target class? [`0`]

<a id="GIEMISC_manifest_tags_copydir"></a>

  ```
  <CopyClass
      Src="MyPackage.MyClass"
      Target="NewPackage.NewClass"
      Replace="0"/>
  ```

`<CopyDir>`

Parent tag: [<Manifest>](#GIEMISC_manifest_tags_manifest)

Copies the source directory to a target.

- `Src`—Source directory.
- `Target`—Target directory.
- `IgnoreErrors`—Continue on error? [`0`]

  ```
  <CopyDir
      Src="${MGRDIR}"
      Target="F:\MyTargetDir"
  ```

  `IgnoreErrors="0"/>`

<a id="GIEMISC_manifest_tags_copyfile"></a>

`<CopyFile>`

Parent tag: [<Manifest>](#GIEMISC_manifest_tags_manifest)

Copies the source file to a target.

- `Src`—Source file.
- `Target`—Target file.
- `IgnoreErrors`—Continue on error? [`0`]

  ```
  <CopyFile
      Src="${MGRDIR}\messages.log"
      Target="F:\${INSTANCE}_log"
  ```

<a id="GIEMISC_manifest_tags_CSPApplication"></a>

  `IgnoreErrors="0"/>`

`<CSPApplication>`

Parent tag: [<Namespace>](#GIEMISC_manifest_tags_namespace)

Defines one or more web [applications](GSA.md#GSA_manage_applications), as defined within the `Security.Applications` class. (Also see [Create and Edit Applications](GSA.md#GSA_manage_applications_createedit) for more details on each of these fields.)

- `AuthenticationMethods`—Enabled authentication methods. (For supported authentication methods and the corresponding values to provide, see the `AutheEnabled` property in Security.Applications. For example, commonly used values are 4=`Kerberos`, 32=`password`, and 64=`unauthenticated`.
- `AutoCompile`—Automatic compilation for [tag-based CSP pages](https://docs.intersystems.com/latest/csp/docbook/DocBook.UI.Page.cls?KEY=GCSP_TAGBASED). This option should never be used in production systems. (in CSP settings)? [`1`]

  If you enable `AutoCompile`, you must also give the `CSPSystem` user the necessary privileges for compiling classes, including the write privilege on the routine database of the web application's namespace.

- `CSPZENEnabled`—CSP/ZEN enabled? [`1`]
- `ChangePasswordPage`—Path to change password page.
- `CookiePath`—Session cookie path.
- `CustomErrorPage`—Path to custom error page.
- `DefaultSuperclass`—Default superclass.
- `DefaultTimeout`—Session timeout.
- `Description`—Description.
- `Directory`—Path to CSP files.
- `EventClass`—Event class name.
- `Grant`—List of roles assigned upon logging in to the system.
- `GroupById`—Group by ID?
- `InboundWebServicesEnabled`—Inbound web services enabled? [`1`]
- `IsNamespaceDefault`—Default application for the namespace? [`0`]
- `LockCSPName`—Lock CSP name? [`1`]
- `LoginClass`—Path to login page.
- `PackageName`—Package name.
- `PermittedClasses`—Permitted classes.
- `Recurse`—Recurse (serve subdirectories)? [`0`]
- `Resource`—Resource required to access web app.
- `ServeFiles`—Service files? [`1`]
  - 0—No
  - 1—Always
  - 2—Always and cached
  - 3—Use CSP security
- `ServeFilesTimeout`—Time, in seconds, of how long to cache static files.
- `TwoFactorEnabled`—Two-step authentication enabled? [`0`]
- `Url`—Name of the web application.
- `UseSessionCookie`—Use cookies for the session?

  ```
  <CSPApplication
      Url="/csp/foo/bar"
      Description=""
      Directory="C\InterSystems\IRIS\CSP\Democode1"
      Resource=""
      Grant="%DB_%DEFAULT"
      Recurse="1"
  ```

<a id="GIEMISC_manifest_tags_credential"></a>

  ```
      LoginClass=""
      CookiePath="/csp/demo1"
      AuthenticationMethods="64"/>
  ```

`<Credential>`

Parent tag: [<Production>](#GIEMISC_manifest_tags_production)

Creates or overrides the access credentials.

- `Name`—Name of the access credentials.
- `Username`—User name.
- `Password`—User password.
- `Overwrite`—Overwrite if the account already exists.

<a id="GIEMISC_manifest_tags_database"></a>

  ```
  <Credential
      Name="Admin"
      Username="administrator"
      Password="123jUgT540!f3B$#"
  ```

  `Overwrite="0"/>`

`<Database>`

Parent tag: [<Configuration>](#GIEMISC_manifest_tags_config)

Defines a database within a namespace.

See [Configuring Databases](GSA.md#GSA_config_database) in the “Configuring InterSystems IRIS” chapter of the *System Administration Guide* for information about the database settings controlled by the following properties.

- `BlockSize`—Block size for database (`4096`, `8192`, `16384`, `32768`, `65536`).
- `ClusterMountMode`—Mount database as a part of a cluster at startup?
- `Collation`—Default collation for globals created in the database.
- `Create`—Create a new database (yes/no/overwrite)? [`yes`]
- `Dir`—Database directory.
- `Encrypted`—Encrypt database?
- `EncryptionKeyID`—ID of encryption key.
- `InitialSize`—Initial size of the database, in MB.
- `ExpansionSize`—Size in MB to expand the database by when required.
- `MaximumSize`—Maximum size the database can expand to.
- `MountAtStartup`—Mount when launching the installed instance?
- `MountRequired`—Require mounting of database at every instance startup?
- `Name`—Database name.
- `PublicPermissions`—The Permission value to be assigned to the Resource if it must be created. It is ignored if the Resource already exists. Read-only or read-write.
- `Resource`—Resource controlling access to the database.
- `StreamLocation`—Directory in which streams associated with the database are stored.

  ```
  <Database Name="${DBNAME}"
      Dir="${MGRDIR}/${DBNAME}"
      Create="yes"
      Resource="${DBRESOURCE}"
      Blocksize="8192"
      ClusterMountMode="0"
      Collation="5"
      Encrypted="0"
      EncryptionKeyID=
      ExpansionSize="0"
      InitialSize="1"
  ```

  `MaximumSize="0"` `MountAtStartup="0"` `MountRequired="0"`

  ```
      StreamLocation=
      PublicPermissions=""/>
  <Database Name="MYAPP"
      Dir="${MYAPPDIR}/db"
      Create="no"
      Resource="${MYAPPRESOURCE}"
  ```

  `Blocksize="8192"` `ClusterMountMode="0"` `Collation="5"` `Encrypted="0"`

  ```
      EncryptionKeyID=
  ```

<a id="GIEMISC_manifest_tags_default"></a>

  `ExpansionSize="0"` `InitialSize="1"` `MaximumSize="0"` `MountAtStartup="0"` `MountRequired="0"`

  ```
      StreamLocation=
      PublicPermissions=""/>
  ```

`<Default>`

Parent tag: [<Manifest>](#GIEMISC_manifest_tags_manifest)

Sets the variable value if it is not already set.

- `Name`—Variable name.
- `Value`—Variable value.
- `Dir`—Variable value, if a path to a folder or file

  ```
  <Default Name="blksiz"
      Value="8192" />
  ```

<a id="GIEMISC_manifest_tags_else"></a>

`<Else>`

Parent tags: [<If>](#GIEMISC_manifest_tags_if)

Executed when the conditional defined by the preceding `<If>` statement is false.

No properties.

```objectscript
<If Condition='#
{##class(%File).Exists(INSTALL_"mgr\iris.key")}
'>
<Else/>
<CopyFile Src="C:\\InterSystems\key_files\iris300.key" Target="${MGRDIR}\iris.key"
IgnoreErrors="0"/>
```

<a id="GIEMISC_manifest_tags_error"></a>

```
</If>
```

`<Error>`

Parent tag: [<Manifest>](#GIEMISC_manifest_tags_manifest)

Child tag: [<Arg>](#GIEMISC_manifest_tags_arg)

Generates an error.

- `Status`: Error code.
- `Source`: Source of the error.

<a id="GIEMISC_manifest_tags_foreach"></a>

  ```objectscript
  <Error Status="$$$NamespaceDoesNotExist" Source=>
      <Arg Value="${NAMESPACE}"/>
  </Error>
  ```

`<ForEach>`

Parent tag: [<Manifest>](#GIEMISC_manifest_tags_manifest)

Defines values for iterations of the specified index key.

- `Index`—Variable name.
- `Values`—List of variable values.

<a id="GIEMISC_manifest_tags_globalmap"></a>

  ```xml
  <ForEach
      Index="TargetNameSpace"
      Values="%SYS,User">
      <!--Code for each iteration of TargetNameSpace-->
  </ForEach>
  ```

`<GlobalMapping>`

Parent tag: [<Configuration>](#GIEMISC_manifest_tags_config)

Maps a global to the current namespace.

- `Global`: Global name.
- `From`: Source database of the global.
- `Collation`: Global collation [`IRIS Standard`]

  ```
  <GlobalMapping Global="MyAppData.*"
      From="MYAPP" Collation="30"/>
  <GlobalMapping Global="cspRule"
      From="MYAPP"/>
  ```

<a id="GIEMISC_manifest_tags_if"></a>

`<If>`

Parent tags: [<Manifest>](#GIEMISC_manifest_tags_manifest), [<Namespace>](#GIEMISC_manifest_tags_namespace)

Child tag: [<Else>](#GIEMISC_manifest_tags_else)

Specifies a conditional action.

- `Condition`: Conditional statement.

  ```objectscript
  <If Condition='$L("${NAMESPACE}")=0'>
      <Error Status="$$$NamespaceDoesNotExist" Source=>
          <Arg Value="${NAMESPACE}"/>
      </Error>
  ```

<a id="GIEMISC_manifest_tags_ifdef"></a>

  ```
  </If>
  ```

`<IfDef>`

Parent tags: [<Manifest>](#GIEMISC_manifest_tags_manifest), [<Namespace>](#GIEMISC_manifest_tags_namespace)

Specifies a conditional action if a variable has been set.

- `Var`: Variable name.

  ```
  <IfDef Var="DBCreateName">
     <Database Name="${DBNAME}"
         Dir="${MGRDIR}/${DBNAME}"
  ```

<a id="GIEMISC_manifest_tags_ifnotdef"></a>

  ```
         Create="yes"
         ...
  </IfDef>
  ```

`<IfNotDef>`

Parent tags: [<Manifest>](#GIEMISC_manifest_tags_manifest), [<Namespace>](#GIEMISC_manifest_tags_namespace)

<a id="GIEMISC_manifest_tags_import"></a>

Specifies a conditional action if a variable has not been set.

- `Var`: Variable name.

`<Import>`

Parent tag: [<Namespace>](#GIEMISC_manifest_tags_namespace)

Imports files by calling `%SYSTEM.OBJ.ImportDir`(*File*,*Flags*,*Recurse*) or `%SYSTEM.OBJ.Load`(*File*,*Flags*).

- `File`—File or folder for import.

<a id="GIEMISC_manifest_tags_invoke"></a>

- `Flags`—Compilation flags [`ck`].
- `IgnoreErrors`—Continue on error? [`0`].
- `Recurse`—Import recursively? [`0`].

`<Invoke>`

Parent tag: [<Namespace>](#GIEMISC_manifest_tags_namespace)

Child tag: [<Arg>](#GIEMISC_manifest_tags_arg)

Calls a class method and returns the execution result as the value of a variable.

- `Class`—Class name.
- `Method`—Method name.
- `CheckStatus`—Check the returned status?
- `Return`—Name of variable to write result to.

  ```xml
  <Invoke Class="SECURITY.SSLConfigs" Method="GetCertificate" CheckStatus="1" Return="CertContents">
      <Arg Value="iris.cer"/>
  </Invoke>
  ```

<a id="GIEMISC_manifest_tags_loadpage"></a>

`<LoadPage>`

Parent tag: [<Namespace>](#GIEMISC_manifest_tags_namespace)

Loads a CSP page by calling `%SYSTEM.CSP.LoadPage`(*PageURL*,*Flags*) or `%SYSTEM.CSP.LoadPageDir`(*DirURL*,*Flags*). These methods require [`%Development_CodeModify:USE`](GSA.md#GSA_using_resources_admindev_dev).

- `Name`—URL of CSP page.
- `Dir`—URL of directory containing CSP pages.
- `Flags`—Compilation flags [`ck`].

<a id="GIEMISC_manifest_tags_log"></a>

- `IgnoreErrors`—Continue on error? [`0`].

`<Log>`

Parent tag: [<Manifest>](#GIEMISC_manifest_tags_manifest)

Writes a message to the log specified by the `setup()` method if the log level specified by the `setup()` method is greater or equal to the `level` property provided.

- `Level`—Log level, from -1 (none) to 3 (verbose).

<a id="GIEMISC_manifest_tags_manifest"></a>

- `Text`—Log message (string up to 32,000 characters in length).

  See [Write to the Manifest Log](#GIEMISC_manifest_messages) for more information.

`<Manifest>`

Parent tag: n/a (Root tag, containing all other tags.)

Child tags: [<CopyDir>](#GIEMISC_manifest_tags_copydir), [<CopyFile>](#GIEMISC_manifest_tags_copyfile), [<Default>](#GIEMISC_manifest_tags_default), [<Else>](#GIEMISC_manifest_tags_else), [<Error>](#GIEMISC_manifest_tags_error), [<ForEach>](#GIEMISC_manifest_tags_foreach), [<If>](#GIEMISC_manifest_tags_if), [<IfDef>](#GIEMISC_manifest_tags_ifdef), [<IfNotDef>](#GIEMISC_manifest_tags_ifnotdef), [<Log>](#GIEMISC_manifest_tags_log), [<Namespace>](#GIEMISC_manifest_tags_namespace), [<Resource>](#GIEMISC_manifest_tags_resource), [<Role>](#GIEMISC_manifest_tags_role), [<SystemSetting>](#GIEMISC_manifest_tags_systemset), [<User>](#GIEMISC_manifest_tags_user), [<Var>](#GIEMISC_manifest_tags_var)

No properties.

```
<Manifest>
    <Namespace ... >
```

<a id="GIEMISC_manifest_tags_namespace"></a>

```xml
        <Configuration>
            <Database .../>
            <Database .../>
        </Configuration>
    </Namespace>
</Manifest>
```

`<Namespace>`

Parent tag: [<Manifest>](#GIEMISC_manifest_tags_manifest)

Child tags: [<Compile>](#GIEMISC_manifest_tags_compile), [<Configuration>](#GIEMISC_manifest_tags_config), [<CopyClass>](#GIEMISC_manifest_tags_copyclass), [<CSPApplication>](#GIEMISC_manifest_tags_CSPApplication), [<Else>](#GIEMISC_manifest_tags_else), [<If>](#GIEMISC_manifest_tags_if), [<IfDef>](#GIEMISC_manifest_tags_ifdef), [<IfNotDef>](#GIEMISC_manifest_tags_ifnotdef), [<Import>](#GIEMISC_manifest_tags_import), [<Invoke>](#GIEMISC_manifest_tags_invoke), [<LoadPage>](#GIEMISC_manifest_tags_loadpage), [<Production>](#GIEMISC_manifest_tags_production)

Defines a namespace.

- `Name`—Name of the namespace.
- `Create`—Create a new namespace (yes/no/overwrite)? [`yes`]
- `Code`—Database for code.
- `Data`—Database for data.
- `Ensemble`—interoperability-enabled namespace? [`0`]

  (Other properties are applicable to Interoperability web applications.)

  ```xml
  <Namespace Name="${NAMESPACE}"
       Create="yes"
       Code="${NAMESPACE}"
       Data="${NAMESPACE}">
            <Configuration>
                 <Database Name="${NAMESPACE}" . . . />
            </Configuration>
  ```

<a id="GIEMISC_manifest_tags_production"></a>

  ```
  </Namespace>
  ```

`<Production>`

Parent tag: [<Namespace>](#GIEMISC_manifest_tags_namespace)

Child tags: [<Credential>](#GIEMISC_manifest_tags_credential), [<Setting>](#GIEMISC_manifest_tags_setting)

Defines a production.

- `Name`—Production name.
- `AutoStart`—Automatically launch production? [`0`]

<a id="GIEMISC_manifest_tags_resource"></a>

  ```
  <Production Name="${NAMESPACE}"
       AutoStart="1" />
  ```

`<Resource>`

Parent tag: [<Manifest>](#GIEMISC_manifest_tags_manifest)

Defines a resource.

- `Name`—Resource name.
- `Description`—Resource description.
- `Permission`—Public permissions.

<a id="GIEMISC_manifest_tags_role"></a>

  ```
  <Resource
      Name="%accounting_user"
      Description="Accounting"
      Permission="RW"/>
  ```

`<Role>`

Parent tag: [<Manifest>](#GIEMISC_manifest_tags_manifest)

Defines a role.

- `Name`—Role name.
- `Description`—Role description (cannot contain commas).
- `Resources`—Privileges (resource-privilege pairs) held by the role.
- `RolesGranted`—Roles granted by the named role.

  ```
  <Role
      Name="%DB_USER"
      Description="Database user"
      Resources="MyResource:RW,MyResource1:RWU"
      RolesGranted= />
  ```

<a id="GIEMISC_manifest_tags_routinemap"></a>

`<RoutineMapping>`

Parent tag: [<Configuration>](#GIEMISC_manifest_tags_config)

Defines a routine mapping.

- `Routines`: Routine name.
- `Type`: Routine type (`MAC`, `INT`, `INC`, `OBJ`, `ALL`).
- `From`: Source database of the routine.

<a id="GIEMISC_manifest_tags_setting"></a>

  ```
  <RoutineMapping Routines="MyRoutine"
      Type="ALL" From="${NAMESPACE}" />
  ```

`<Setting>`

Parent tag: [<Production>](#GIEMISC_manifest_tags_production)

Configures an item in the production by calling the `Ens.Production.ApplySettings()` method.

- `Item`—Item name.
- `Target`—Setting type (Item, Host, Adapter).
- `Setting`—Setting name.
- `Value`—Value to configure for setting.

  ```
  <Production Name="Demo.ComplexMap.SemesterProduction">
      <Setting Item="Semester_Data_FileService"
          Target="Item"
          Setting="PoolSize"
          Value="1"/>
      <Setting Item="Semester_Data_FileService"
          Target="Host"
          Setting="ComplexMap"
          Value="Demo.ComplexMap.Semester.SemesterData"/>
      <Setting Item="Semester_Data_FileService"
  ```

<a id="GIEMISC_manifest_tags_systemset"></a>

  ```
          Target="Adapter"
          Setting="FilePath"
          Value="C:\Practice\in\"/>
  </Production>
  ```

`<SystemSetting>`

Parent tag: [<Manifest>](#GIEMISC_manifest_tags_manifest)

Sets the value for a property of any `Config` class that inherits its `Modify()` method from `Config.CommonSingleMethods`.

<a id="GIEMISC_manifest_tags_user"></a>

- `Name`—*Class.property* of the `Config` class.
- `Value`—Value to assign to property.

`<User>`

Parent tag: [<Manifest>](#GIEMISC_manifest_tags_manifest)

Defines a user; if `PasswordVar` is included, the user’s password must be provided in the specified variable name.

- `Username`—Username.
- `PasswordVar`—Name of variable containing user password (see [<Var>](#GIEMISC_manifest_tags_var) below).
- `Roles`—List of roles to which user is assigned.
- `Fullname`—User’s full name.
- `Namespace`—User’s startup namespace.
- `Routine`—User’s startup routine.
- `ExpirationDate`—Date after which user login is disabled.
- `ChangePassword`—Require user to change password on next login?
- `Enabled`—Is user enabled?
- `Comment`—Optional comment.

  ```
  <User
      Username="Clerk1"
      PasswordVar="clerk1pw"
      Roles="Dataentry"
      Fullname="Data Entry Clerk"
      Namespace=
      Routine=
      ExpirationDate=
      ChangePassword=
  ```

<a id="GIEMISC_manifest_tags_var"></a>

  ```
      Enabled=
      Comment=""/>
  ```

`<Var>`

Parent tag: [<Manifest>](#GIEMISC_manifest_tags_manifest)

Defines and sets variables that can be used in the manifest.

- `Name`—Variable name.
- `Value`—Value to assign to variable.

  ```
  <Var Name="Namespace" Value="MUSIC"/>
  <Var Name="GlobalDatabase" Value="${Namespace}G"/>
  <Var Name="RoutineDatabase" Value="${Namespace}R"/>
  <Var Name="AppDir" Value="C:\MyApp\${CFGNAME}"/>
  <Var Name="GlobalDatabaseDir" Value="${AppDir}\${GlobalDatabase}"/>
  <Var Name="RoutineDatabaseDir" Value="${AppDir}\${RoutineDatabase}"/>
  <Var Name="Resource" Value="%DB_${Namespace}"/>
  <Var Name="Role" Value="${Namespace}"/>
  <Var Name="CSPResource" Value="CSP_${Namespace}"/>
  ```

<a id="GIEMISC_manifest_invoke"></a><a id="GIEMISC_manifest_invoke_manual"></a>

### 5.3 Using the Manifest

You can run a manifest manually, or as part of an installation.

#### 5.3.1 Manually

In the `%SYS` namespace, enter the following command in the Terminal:

```objectscript
%SYS>do ##class(MyPackage.MyInstaller).setup()
```

You can pass an array of variables to the `setup()` method by reference. Each subscript is used as a [variable name](#GIEMISC_manifest_tags_var), and the node as the value. For example:

```objectscript
%SYS>set vars("SourceDir")="c:\myinstaller"
%SYS>set vars("Updated")="Yes"
%SYS>do ##class(MyPackage.MyInstaller).setup(.vars,3)
```

The second argument in this example (`3`) is the log level.

<a id="GIEMISC_manifest_invoke_auto"></a>

#### 5.3.2 During Installation

Export the manifest class as `DefaultInstallerClass.xml` to the same directory where the InterSystems IRIS install (either `.msi`, `setup_irisdb.exe`, or `irisinstall`) is run. It is imported into `%SYS` and compiled, and the `setup()` method is executed.

> [!NOTE]
> Make sure that the user running the installation has write permission to the manifest log file directory. The installation does not proceed if the log file cannot be written.

In addition, if you are installing with a single-file kit, you will need to extract the files from the `.exe` file into the installation directory to get the expected behavior.

Note that if you use the export technique, you cannot pass arguments directly to the `setup()` method. The following sections describe how to pass arguments [on Windows](#GIEMISC_manifest_invoke_windows) or [on UNIX®, Linux, and macOS](#GIEMISC_manifest_invoke_unix):

<a id="GIEMISC_manifest_invoke_windows"></a>

**5.3.2.1 On Windows**

You can modify the `.msi` install package to pass variable name/value pairs to the `setup()` method.

You can also use command-line arguments with the installer to pass the location of the exported manifest class, variables, log file name, and log level, as shown in the following example:

```
setup.exe INSTALLERMANIFEST="c:\MyStuff\MyInstaller.xml"
INSTALLERMANIFESTPARAMS="SourceDir=c:\mysourcedir,Updated=Yes"
INSTALLERMANIFESTLOGFILE="installer_log" INSTALLERMANIFESTLOGLEVEL="2"
```

> [!NOTE]
> Variable names passed using the `INSTALLERMANIFESTPARAMS` argument may contain only alphabetic and numeric characters (`A-Za-z0-9`) and underscores (`_`), and may not start with an underscore.

For more information, see the [Command Line Reference](GIEWIN.md#GIEWIN_clref).

<a id="GIEMISC_manifest_invoke_unix"></a>

**®, Linux, and macOS**

**5.3.2.2 On UNIX**

On UNIX®, Linux, and macOS systems, you can set environment variables to define the location of the exported manifest class, variables, log file name, and log level prior to running either **irisinstall** or **irisinstall_silent**, as shown in the following example:

```
ISC_INSTALLER_MANIFEST="/MyStuff/MyInstaller.xml"
ISC_INSTALLER_PARAMETERS="SourceDir=/mysourcedir,Updated=Yes"
ISC_INSTALLER_LOGFILE="installer_log"
ISC_INSTALLER_LOGLEVEL="2"
./irisinstall
```

For more information, see [Unattended Installation Parameters](GIEUNIX.md#GIEUNIX_unattended_parameters).

<a id="GIEMISC_manifest_example"></a>

### 5.4 Installation Manifest Examples

This section contains examples of installation manifests that do the following:

- [Blank Template](#GIEMISC_manifest_example_template)
- [Create a Namespace](#GIEMISC_manifest_example_namespace)
- [Compile After an Upgrade](#GIEMISC_manifest_example_compile)

<a id="GIEMISC_manifest_example_template"></a>

#### 5.4.1 Blank Template

The following is a basic manifest template:

```objectscript
Include %occInclude
/// Simple example of installation instructions (Manifest)
Class MyInstallerPackage.SimpleManifest
{
XData SimpleManifest [ XMLNamespace = INSTALLER ]
{
<Manifest>
   <Log Level="3" Text="Start manifest" />
   <Namespace Name="">
      <Import File="" />
      <Invoke Class="" Method="" CheckStatus="" Return="">
         <Arg Value=""/>
      </Invoke>
   </Namespace>
   <CopyFile Src="" Target="" IgnoreErrors=""/>
   <CopyDir Src="" Target="" IgnoreErrors=""/>
   <Log Level="3" Text="End manifest" />
</Manifest>
}
/// This is a method generator whose code is generated by XGL.
ClassMethod setup(ByRef pVars, pLogLevel As %Integer = 3,
   pInstaller As %Installer.Installer,
   pLogger As %Installer.AbstractLogger)
   As %Status [ CodeMode = objectgenerator, Internal ]
{
    #; Let our XGL document generate code for this method.
    Quit ##class(%Installer.Manifest).%Generate(%compiledclass, %code, "SimpleManifest")
}
}
```

<a id="GIEMISC_manifest_example_namespace"></a>

#### 5.4.2 Create a Namespace

The manifest in this example creates a namespace (`MyNamespace`) and three databases. The `MyDataDB` and `MyRoutinesDB` databases are the default databases for globals and routines, respectively, while the `MyMappingDB` database is another globals database. The `<GlobalMapping>` tag creates a mapping to `MyMappingDB` for `t*` globals in the `MyNamespace` namespace, which overrides the default mapping.

```objectscript
Include %occInclude
/// Simple example of installation instructions (Manifest)
Class MyInstallerPackage.SimpleManifest
{
XData SimpleManifest [ XMLNamespace = INSTALLER ]
{
<Manifest>
    <Namespace Name="MyNamespace" Create="yes"
        Code="MyRoutinesDB" Data="MyDataDB">
      <Configuration>
        <Database Name="MyRoutinesDB" Create="yes"
            Dir="C:\MyInstallerDir\MyRoutinesDB"/>
        <Database Name="MyDataDB" Create="yes"
            Dir="C:\MyInstallerDir\MyDataDB"/>
        <Database Name="MyMappingDB" Create="yes"
            Dir="C:\MyInstallerDir\MyMappingDB"/>
        <GlobalMapping Global="t*" From="MyMappingDB"/>
      </Configuration>
    </Namespace>
</Manifest>
}
/// This is a method generator whose code is generated by XGL.
ClassMethod setup(ByRef pVars, pLogLevel As %Integer = 3,
   pInstaller As %Installer.Installer,
   pLogger As %Installer.AbstractLogger)
   As %Status [ CodeMode = objectgenerator, Internal ]
{
    #; Let our XGL document generate code for this method.
    Quit ##class(%Installer.Manifest).%Generate(%compiledclass,
    %code, "SimpleManifest")
}
}
```

<a id="GIEMISC_manifest_example_compile"></a>

#### 5.4.3 Compile After an Upgrade

The manifest in this example recompiles code in a namespace called `APPTEST`, and is intended to be run after an upgrade. It performs the following tasks, two of which involve code compilation and therefore require [`%Development_CodeModify:USE`](GSA.md#GSA_using_resources_admindev_dev):

1. Writes a message to the manifest log indicating the start of the manifest installation process.
2. Sets the current namespace to `APPTEST`, which contains the code that needs to be recompiled after the upgrade.
3. Invokes the method `%SYSTEM.OBJ.CompileAll()` to compile the classes in the namespace.
4. Invokes the method `%Routine.CompileAll()` to compile the custom routines in the namespace.
5. Writes a message to the manifest log indicating the end of the manifest installation process.

```objectscript
Include %occInclude
/// Simple example of installation instructions (Manifest)
Class MyInstallerPackage.SimpleManifest
{
XData SimpleManifest [ XMLNamespace = INSTALLER ]
{
<Manifest>
    <Log Level="3" Text="The Installer Manifest is running."/>
    <Namespace Name="APPTEST">
        <Invoke Class="%SYSTEM.OBJ" Method="CompileAll" CheckStatus="1">
            <Arg Value="u"/>
        </Invoke>
        <Invoke Class="%Routine" Method="CompileAll" CheckStatus="1"/>
        </Namespace>
    <Log Level="3" Text="The Installer Manifest has completed."/>
</Manifest>
}
/// This is a method generator whose code is generated by XGL.
ClassMethod setup(ByRef pVars, pLogLevel As %Integer = 3,
   pInstaller As %Installer.Installer,
   pLogger As %Installer.AbstractLogger)
   As %Status [ CodeMode = objectgenerator, Internal ]
{
   #; Let our XGL document generate code for this method.
   Quit ##class(%Installer.Manifest).%Generate(%compiledclass, %code, "SimpleManifest")
}
}
```

<a id="GIEMISC_multiple"></a>

## 6 Configuring Multiple InterSystems IRIS Instances

You can install and simultaneously run multiple instances on a single machine. To do so, install InterSystems IRIS as for a single installation, giving each instance a unique name, a unique installation directory, and a unique port number.

Please refer to the [Multiple InterSystems IRIS Instances](GSA.md#GSA_using_instance_multi) section of the *System Administration Guide* for more detailed information.

There are additional considerations for configuring access to applications when running multiple instances. For details on this, see [Access Applications on Multiple InterSystems IRIS Servers](GCGI.md#GCGI_remote_csp_multi).

> [!NOTE]
> The installer automatically configures URLs with root-level application paths to route toward the instance it is currently installing for the convenience of users who only need one InterSystems IRIS instance installed at a time, and who therefore do not need to specify an instance name in the URL.

However, this means that if you have a system with multiple instances configured and you uninstall the most recently configured instance, requests to root-level application paths no longer succeed. You must manually update the Web Gateway application access profiles for the `/` (root) and `/csp` paths to direct requests to a default application server other than the one which you have uninstalled. You can then remove the obsolete server access profile for that instance.

<a id="GIEMISC_changelang"></a>

## 7 Changing the InterSystems IRIS Language

When you install InterSystems IRIS, all supported language-specific utility DLLs are installed in the *install-dir*`\bin` directory. Each DLL contains localized strings and messages.

The format of the name of the DLL is `UTILaaa.DLL`, where *aaa* is a 3-letter code that signifies the following languages:

| Code | Language |
| --- | --- |
| CHS | Chinese (Simplified) |
| DEU | German (Standard) |
| ENU | English (United States) |
| ESP | Spanish (Spain) |
| FRA | French |
| ITA | Italian (Standard) |
| JPN | Japanese |
| KOR | Korean |
| NLD | Dutch (Standard) |
| PTB | Portuguese (Brazilian) |
| RUS | Russian |

For information about changing the locale of an InterSystems IRIS installation, see [Using the NLS Settings Page of the Management Portal](GSA.md#GSA_config_nls_portal) in the “Configuring InterSystems IRIS” chapter of the *InterSystems IRIS System Administration Guide.*

> [!NOTE]
> You can change only among 8-bit locales or Unicode locales, not from 8-bit to Unicode or vice versa. See the %SYS.NLS entry in the *InterSystems Class Reference* for more information.

<a id="GIEMISC_wstroubleshoot"></a>

## 8 Troubleshooting Web Server Setup

If you have installed a web server prior to installing InterSystems IRIS, then the InterSystems IRIS installation process will configure the web server automatically. This section provides some troubleshooting steps for addressing web server setup.

<a id="GIEMISC_wstroubleshoot_doc"></a>

### 8.1 Documentation Links Not Working

If links to documentation within the Management Portal (or the Windows Launcher) are not working, you may need to [redirect the documentation links](GCGI.md#GCGI_pws_manual_docs). There are different steps for [Apache](GCGI.md#GCGI_pws_manual_docs_apache) and [Microsoft IIS](GCGI.md#GCGI_pws_manual_docs_iis) web servers.

<a id="GIEMISC_wstroubleshoot_iis"></a><a id="GIEMISC_wstroubleshoot_iis_vscode"></a>

### 8.2 Windows and IIS

#### 8.2.1 VS Code Troubleshooting

Additional steps may be required to allow VS Code to connect with your InterSystems IRIS instance. See [Configure IIS to Enable VS Code](GCGI.md#GCGI_pws_manual_winvsc) for details.

If VS Code works, but debugging does not, you may need to [enable the **WebSockets** feature](GCGI.md#GCGI_pws_manual_winvsc_websock).

<a id="GIEMISC_wstroubleshoot_iis_restart"></a>

#### 8.2.2 Restarting IIS

You must restart the IIS web server for some changes to take effect.. It is recommended that you restart your web server after making any changes to the web server or Web Gateway configurations, including after the installation process is completed. To restart the IIS web server:

1. Using a Windows command line interface, run the following command to stop the web server:

  ```
  sc stop W3SVC
  ```

2. After the web server stops, run the following command to start the web server again:

  ```
  sc start W3SVC
  ```

<a id="GIEMISC_wstroubleshoot_iis_repair"></a>

#### 8.2.3 Repairing or Modifying Your Instance

You can initiate auto-configuration of the IIS web server after installation in the event it was skipped during the installation process. To do so, run an installation using the same executable file you originally used to install the instance. Choose to **Repair** or **Modify** depending on whether the **CSP for IIS** component was included in your initial installation:

If the **CSP for IIS** component *was* originally installed, but IIS was either not configured or the configuration was manually deleted, you can run a **Repair** to initiate auto-configuration of the IIS web server.

> [!IMPORTANT]
> The only way to include the **CSP for IIS** component without auto-configuring your instance is to specify `CSPSKIPIISCONFIG=1`. This flag can only be specified for an unattended installation, or when executing the installation file from the command line. If you did not include this flag during your installation, you should not run a **Repair**. You can instead **Modify** the instance to initiate auto-configuration.

If **CSP for IIS** was *not* included in your original installation, you can **Modify** your installation and select the **CSP for IIS** component. This will cause the installer to initiate auto-configuration of the IIS web server.

In either case, after the installation finishes you should verify additional configuration steps in order for all features to work properly:

1. To enable Management Portal access, [set the CSPSystem account credentials](GCGI.md#GCGI_add_server_connectionsec) for your instance within its [server access profile](GCGI.md#GCGI_config_serv). For details, see Step 6 of [Automatic Configuration Behavior](GCGI.md#GCGI_pws_auto).
2. To enable the Launcher links, you need to configure the following [InterSystems IRIS Server Manager](GSA.md#GSA_connect_remote_define) parameters:
  - Set **Web Server Port** to the port number your web server is using (80 by default).
  - Set **CSP Server Instance** to the lowercase version of your instance name (for example, `iris`).

<a id="GIEMISC_healthcare"></a>

## 9 Healthcare Specific Tasks

<a id="GIEMISC_healthcare_hsservices"></a>

### 9.1 Changing the HS_Services Password

For security purposes, the password of the `HS_Services` user account that was created by the installation process must be changed immediately after installing. To change the password:

1. Open the Management Portal.
2. Navigate to **System Administration** > **Security** > **Users**.
3. Select `HS_Services` from the list of users.
4. Select **Enter new password**.
5. Enter the new password and confirm it.
6. Select **Save**.
