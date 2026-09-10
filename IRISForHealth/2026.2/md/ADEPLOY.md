---
id: ADEPLOY
title: Adding Compiled Code to Customer Databases
product: IRISForHealth
version: 2026.2
release: Version 2026.2
doc_date: 2026-09-09
pages: 8
source_pdf: PDF/pdfs.zip!pdfs/pdfs/ADEPLOY.pdf
source_url: "https://docs.intersystems.com/irisforhealth20262/csp/docbook/DocBook.UI.Page.cls?KEY=ADEPLOY"
generated_by: pdf2md.py 1.0.0
---

# Adding Compiled Code to Customer Databases

## Contents

- [1 Requirements](#ADEPLOY_upgradelive_reqts)
- [2 Deploying Compiled Code](#ADEPLOY_upgradelive_howto)
- [3 Limitations for DeployToFile() and InstallFromFile()](#ADEPLOY_upgradelive_limitations)
- [4 Example](#ADEPLOY_upgradelive_example)
- [5 Effect on Running Processes](#ADEPLOY_running_processes)

This page describes how to add compiled code to the customers’ databases, so that you can provide your customers with new code that does not need to be recompiled.

> [!IMPORTANT]
> InterSystems highly recommends that you test this procedure with your specific classes in a test environment before using it on a live system.

<a id="ADEPLOY_upgradelive_reqts"></a>

## 1 Requirements

The requirements are as follows:

- The InterSystems IRIS® version must be the same on the system where you create and compile the code as it is on the

  system where you are installing it.

- The SQL delimited identifier setting must be the same on both systems.

<a id="ADEPLOY_upgradelive_howto"></a>

## 2 Deploying Compiled Code

To deploy compiled code, do the following:

1. Create a project that contains class definitions, routines, and globals. To do so, use methods of the `%Studio.Project` class.
2. Make sure that all the code in the project has been compiled.
3. Obtain an OREF to the project, by using methods of `%Studio.Project`.
4. Call the `DeployToFile()` instance method of the project. For example:

  ```objectscript
   set sc=projectoref.DeployToFile("c:\test\myglobal.xml",,1)
  ```

  Because the third argument is 1, the generated file does not contain the source code and intermediate code. The following shows the method signature and details:

  ```
  method DeployToFile(file As %String,
                     qspec As %String,
                     removesource As %Boolean = 0) as %Status
  ```

  Generates a file that contains the packaged code belonging to this project. *file* is the name of the file, and *qspec* is a string containing the standard compile qualifiers; see [Flags and Qualifiers](RCOS.md#RCOS_vsystem_flags_qualifiers). Note in particular that you should ensure that the `/exportselectivity` qualifier is specified as you want it. You can also specify the `k` flag, which controls whether the source code of generated routines is kept.

  *removesource* is a boolean value. If *removesource* is 1, the global does not contain the routine and method sources, nor the intermediate code (regardless of the setting of the `k` flag).

  For information on deployed mode, see [Putting Classes in Deployed Mode](GOBJ.md#GOBJ_deploy_classes).

5. Provide this file to your customers with instructions. Customers should use the [ObjectScript shell](GCLI.md#GCLI_intro), switch to the appropriate namespace, and call the `InstallFromFile()` method of `%Studio.Project`, as follows:

  ```objectscript
  set sc=##class(%Studio.Project).InstallFromFile("c:\test\myglobal.xml")
  ```

`DeployToFile()` automatically adds, to the list of items being deployed, any parent classes and any child classes referenced by relationships in this class.

<a id="ADEPLOY_upgradelive_limitations"></a>

## 3 Limitations for DeployToFile() and InstallFromFile()

The `DeployToFile()`and `InstallFromFile()` methods have the following limitations:

- The `DeployToFile()` and `InstallFromFile()` methods do not handle any class projections, for example, classes that project to Java files.
- These methods do not do any dependency checking and thus do not automatically include subclasses. It is your responsibility to insert all the classes you need into the package.

  For example, `InstallFromFile()` does not check the location into which it installs the code. As an additional example, you could potentially deploy a subclass to a system that does not have the superclass installed.

> [!IMPORTANT]
> InterSystems highly recommends that you test this procedure with your specific classes in a test environment before using it on a live system.

<a id="ADEPLOY_upgradelive_example"></a>

## 4 Example

The following example shows a simple routine. Note that this routine creates a project but does not save it; there is no need to save the project before calling `DeployToFile()`.

```objectscript
 ; deployexample
 set p=##class(%Studio.Project).%New()
 do p.AddItem("Sample.Customer.cls")
 do p.AddItem("Sample.Person.cls")
 do p.DeployToFile("c:\test\myglobal.xml",,1)
```

For demonstration purposes, this simple routine does not include error checking.

<a id="ADEPLOY_running_processes"></a>

## 5 Effect on Running Processes

This section describes the effect on any running processes when you load a new, compiled version of the code into a system where code is currently executing:

- Routines and class methods that are currently executing will continue to use the old code. If the routine or class method is called again from the same process after the compilation is complete, it will load the new code.
- If a routine or class method invokes another routine or class method and then returns to the caller, the process continues to use the old version of the calling code. For example, suppose that routine A invokes routine B, after which control returns to routine A. If you recompile routine A while routine A is running (or while routine B is running), when control returns to routine A, the process continues to use the old code for routine A.
- Any open process continues to use the in-memory version of any OREFs.
- Instance methods are dependent on an instance of an object. Any object will use the version of the instance methods that existed when the object was instantiated. The object will continue to use that code until the OREF is discarded and a new object is instantiated. So if you instantiate an object and then import a new version of the class (or delete it totally), you can still continue to call methods on the instance, which will use the version of the class that existed when the object was instantiated.

Note that you can query an OREF to see if the instance is using the latest version of the class code:

```objectscript
 Write oref.%ClassIsLatestVersion()
```

The `%ClassIsLatestVersion()` method returns 1 if the instance is using the latest version of the class code; otherwise it returns 0.

The preceding comments also apply when you recompile code in a given instance.

> [!NOTE]
> The comments here apply on the instance where you are compiling the class. On another instance over ECP or an mirror member, the routine or class can briefly be inconsistent and can throw errors.
