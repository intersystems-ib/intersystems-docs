---
id: GSTUDIO
title: Using Studio
product: Components
version: current
release: ""
doc_date: 2026-12-16
pages: 144
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GSTUDIO.pdf
source_url: "https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=GSTUDIO"
generated_by: pdf2md.py 1.0.0
---

# Using Studio

## Contents

- [1 Introduction to Studio](#1-introduction-to-studio)
  - [1.1 Enabling Studio Connections](#GSTUDIO_access)
  - [1.2 Enabling Studio to Use Non-Latin1 Encoding](#GSTUDIO_encodings)
  - [1.3 Overview of the Studio Window](#GSTUDIO_overview)
  - [1.4 Visibility of Code](#GSTUDIO_code_visibility)
  - [1.5 Projects](#GSTUDIO_Int_Projects)
  - [1.6 Class Definitions](#GSTUDIO_Int_Class_Def)
  - [1.7 CSP Files (Legacy)](#GSTUDIO_Int_CSPFiles)
  - [1.8 Routine Editor](#GSTUDIO_Int_RoutineEdit)
  - [1.9 Multiple User Support](#GSTUDIO_Int_MultipleUserSupp)
  - [1.10 Importing and Exporting Documents Locally](#GSTUDIO_Int_ImpExp)
  - [1.11 Debugging](#GSTUDIO_intro_debug)
    - [1.11.1 Debugging Object-Based Applications](#GSTUDIO_Int_Debug_OB)
  - [1.12 Security](#GSTUDIO_intro_sec)
  - [1.13 Source Control Hooks](#GSTUDIO_intro_schooks)
  - [1.14 Running Studio from the Command Line](#GSTUDIO_command)
- [2 Creating Class Definitions](#2-creating-class-definitions)
  - [2.1 Creating New Class Definitions](#GSTUDIO_Create_NewClassDefs)
    - [2.1.1 New Class Wizard](#GSTUDIO_class_wizard)
    - [2.1.2 Results of Running the New Class Wizard](#GSTUDIO_results)
  - [2.2 Opening Class Definitions](#GSTUDIO_openclassdef)
  - [2.3 Editing Class Definitions](#GSTUDIO_edit_class_def)
  - [2.4 Saving and Deleting Class Definitions](#GSTUDIO_Save_class_def)
  - [2.5 Compiling Class Definitions](#GSTUDIO_Compile_class_defs)
    - [2.5.1 Incremental Compilation](#GSTUDIO_class_inccompile)
  - [2.6 Renaming Class Definitions](#GSTUDIO_Rename_classdefs)
  - [2.7 Class Inspector](#GSTUDIO_classes_inspector)
    - [2.7.1 Starting the Class Inspector](#GSTUDIO_View_classinspec)
    - [2.7.2 Activating the Class Inspector](#GSTUDIO_Activate_classinspec)
  - [2.8 Class Browser](#GSTUDIO_classes_browser)
  - [2.9 Superclass Browser and Derived Class Browser](#GSTUDIO_classes_super)
    - [2.9.1 Superclass Browser](#GSTUDIO_superclass)
    - [2.9.2 Derived Class Browser](#GSTUDIO_derived)
  - [2.10 Package Information](#GSTUDIO_classes_package)
- [3 Adding Properties to a Class](#3-adding-properties-to-a-class)
  - [3.1 New Property Wizard](#GSTUDIO_property_wizard)
    - [3.1.1 Name and Description Page](#GSTUDIO_name_descrip)
    - [3.1.2 Property Type Page](#GSTUDIO_property_type)
    - [3.1.3 Property Characteristics Page](#GSTUDIO_property_char)
    - [3.1.4 Data Type Parameters Page](#GSTUDIO_datatype_param)
    - [3.1.5 Property Accessors Page](#GSTUDIO_property_access)
    - [3.1.6 Results of Running the New Property Wizard](#GSTUDIO_results_newprop)
- [4 Adding Methods to a Class](#4-adding-methods-to-a-class)
  - [4.1 New Method Wizard](#GSTUDIO_method_wizard)
    - [4.1.1 Name and Description Page](#GSTUDIO_name_descrip_method)
    - [4.1.2 Method Signature Page](#GSTUDIO_method_sig)
    - [4.1.3 Method Characteristics Page](#GSTUDIO_method_chars)
    - [4.1.4 Implementation Page](#GSTUDIO_implementation)
    - [4.1.5 Results of Running the New Method Wizard](#GSTUDIO_results_new_method)
  - [4.2 Overriding a Method](#GSTUDIO_methods_override)
- [5 Adding Class Parameters to a Class](#5-adding-class-parameters-to-a-class)
  - [5.1 New Class Parameter Wizard](#GSTUDIO_parameter_wizard)
- [6 Adding Relationships to a Class](#6-adding-relationships-to-a-class)
  - [6.1 New Property Wizard to Create a Relationship Property](#GSTUDIO_new_wiz_relationship)
    - [6.1.1 Name and Description Page](#GSTUDIO_name_descripp)
    - [6.1.2 Property Type Page](#GSTUDIO_prop_type)
    - [6.1.3 Relationship Characteristics Page](#613-relationship-characteristics-page)
    - [6.1.4 Additional Changes](#GSTUDIO_add_changes)
    - [6.1.5 Results of Creating a New Relationship with the New Property Wizard](#GSTUDIO_results_new_relationship)
- [7 Adding Queries to a Class](#7-adding-queries-to-a-class)
  - [7.1 New Query Wizard](#GSTUDIO_query_wizard)
    - [7.1.1 Name, Implementation, and Description Page](#GSTUDIO_name_implement_descrip)
    - [7.1.2 Input Parameters Page](#GSTUDIO_input_param)
    - [7.1.3 Columns Page](#GSTUDIO_columns_page)
    - [7.1.4 Conditions Page](#GSTUDIO_cond_page)
    - [7.1.5 Order By Page](#GSTUDIO_orderbypage)
    - [7.1.6 Row Specification Page](#GSTUDIO_row_spec)
    - [7.1.7 Results of Running the New Query Wizard](#GSTUDIO_results_run_newquery)
- [8 Adding Indexes to a Class](#8-adding-indexes-to-a-class)
  - [8.1 New Index Wizard](#GSTUDIO_index_wizard)
    - [8.1.1 Name and Description Page](#GSTUDIO_name_descrip_page)
    - [8.1.2 Index Type Page](#GSTUDIO_index_type)
    - [8.1.3 Index Properties Page](#GSTUDIO_index_props)
    - [8.1.4 Index Data Page](#GSTUDIO_index_data)
    - [8.1.5 Results of Running the New Index Wizard](#GSTUDIO_results_new_index)
  - [8.2 Populating an Index](#GSTUDIO_populating_index)
- [9 Adding Projections to a Class](#9-adding-projections-to-a-class)
  - [9.1 New Projection Wizard](#GSTUDIO_projection_wizard)
    - [9.1.1 Name and Description Page](#GSTUDIO_namedescript)
    - [9.1.2 Projection Type Page](#GSTUDIO_projection_type)
    - [9.1.3 Results of Running the New Projection Wizard](#GSTUDIO_results_project)
- [10 Adding XData Blocks to a Class](#10-adding-xdata-blocks-to-a-class)
  - [10.1 New XData Wizard](#GSTUDIO_newxdata)
- [11 Adding SQL Triggers and Foreign Keys to a Class](#11-adding-sql-triggers-and-foreign-keys-to-a-class)
  - [11.1 SQL Aliases](#GSTUDIO_sqlaliases)
  - [11.2 SQL Stored Procedures](#GSTUDIO_sqlstored_procedures)
    - [11.2.1 Query-Based Stored Procedure](#GSTUDIO_query-based)
    - [11.2.2 Creating Method-Based Stored Procedure](#GSTUDIO_SQL_storedproc)
  - [11.3 Adding SQL Triggers to a Class](#GSTUDIO_addsql_triggers)
    - [11.3.1 New SQL Trigger Wizard](#GSTUDIO_trigger_wizard)
  - [11.4 Adding New SQL Foreign Keys to a Class](#GSTUDIO_SQL_fkey)
    - [11.4.1 New SQL Foreign Key Wizard](#GSTUDIO_fkey_wizard)
- [12 Adding Storage Definitions to a Class](#12-adding-storage-definitions-to-a-class)
  - [12.1 Adding Storage Definitions to a Class](#GSTUDIO_add_storagedefs)
    - [12.1.1 Using the New Storage Wizard](#GSTUDIO_storage_wizard)
  - [12.2 Using the Class Inspector with Storage Definitions](#GSTUDIO_use_classinspec_stordefs)
  - [12.3 Using the Class Editor with Storage Definitions](#GSTUDIO_use_classedit_stordefs)
- [13 Working with Routines and Include Files](#13-working-with-routines-and-include-files)
  - [13.1 Routine Editor](#GSTUDIO_routine_editor)
  - [13.2 Routine Source Formats](#GSTUDIO_routine_source_formats)
  - [13.3 Creating a New Routine or Include File](#GSTUDIO_create_new_routine)
  - [13.4 Opening an Existing Routine or Include File](#GSTUDIO_open_exist_routine)
  - [13.5 Routine Template File](#GSTUDIO_routine_template)
  - [13.6 Saving, Compiling, and Deleting Routines](#GSTUDIO_save_compile_routines)
  - [13.7 Save Automatically Backs Up Routines and Include Files](#137-save-automatically-backs-up-routines-and-include-files)
- [14 Using the Studio Debugger](#14-using-the-studio-debugger)
  - [14.1 Sample Debugging Session: Debugging a Routine](#GSTUDIO_sample_debug)
  - [14.2 Debugger Settings for the Current Project](#GSTUDIO_debug_settings)
    - [14.2.1 Debug Target](#GSTUDIO_Debugger_S3_DebugTarget)
    - [14.2.2 Breakpoints](#GSTUDIO_breakpoints)
    - [14.2.3 Watchpoints](#GSTUDIO_watchpoints)
  - [14.3 Debug Menu](#GSTUDIO_debug_menu)
  - [14.4 Watch Window](#GSTUDIO_watch_window)
    - [14.4.1 Debugger Watch Window Context Menu](#GSTUDIO_watchmenu1)
- [15 Adding Custom Menus (Source Control or Other)](#15-adding-custom-menus-source-control-or-other)
  - [15.1 Basics](#GSTUDIO_custmenu_basics)
  - [15.2 Details](#GSTUDIO_custmenu_details)
  - [15.3 See Also](#GSTUDIO_custmenu_seealso)
- [16 Using Studio Templates](#16-using-studio-templates)
  - [16.1 Accessing Studio Templates](#GSTUDIO_Templates_Using)
  - [16.2 Standard Studio Templates](#GSTUDIO_Templates_Standard)
    - [16.2.1 Templates](#GSTUDIO_csptemplates)
    - [16.2.2 Class Definition Templates](#GSTUDIO_classdef_temps)
    - [16.2.3 Add-In Templates](#GSTUDIO_addin)
- [17 Studio Menu Reference](#17-studio-menu-reference)
  - [17.1 File Menu](#GSTUDIO_Commands_File)
  - [17.2 Edit Menu](#GSTUDIO_Commands_Edit)
    - [17.2.1 Basic Editing](#GSTUDIO_basic_editing)
    - [17.2.2 Find and Replace](#GSTUDIO_Commands_Edit_Search)
    - [17.2.3 Bookmarks](#GSTUDIO_Commands_Edit_Bookmarks)
    - [17.2.4 Advanced Editing](#GSTUDIO_advanced_editing)
  - [17.3 View Menu](#GSTUDIO_Commands_View)
    - [17.3.1 Toolbars](#GSTUDIO_toolbars)
    - [17.3.2 Customize Toolbars](#GENSYM__9)
  - [17.4 Project Menu](#GSTUDIO_Commands_Project)
    - [17.4.1 Common Project Tasks](#GSTUDIO_common_tasks)
  - [17.5 Class Menu](#GSTUDIO_Commands_Class)
  - [17.6 Build Menu](#GSTUDIO_Commands_Build)
  - [17.7 Debug Menu](#GSTUDIO_Commands_Debug)
  - [17.8 Tools Menu](#GSTUDIO_Commands_Tools)
  - [17.9 Utilities Menu](#GSTUDIO_Commands_Utilities)
  - [17.10 Window Menu](#GSTUDIO_Commands_Window)
  - [17.11 Help Menu](#GSTUDIO_Commands_Help)
  - [17.12 Context Menus](#GSTUDIO_Commands_Context)
    - [17.12.1 Editor Context Menu](#GSTUDIO_Commands_EditorContext)
    - [17.12.2 Workspace Context Menu](#GSTUDIO_workspace_context)
    - [17.12.3 Inspector Context Menu](#GSTUDIO_inspector_context)
    - [17.12.4 Tab Context Menu](#GSTUDIO_tab_context)
    - [17.12.5 Window Display Context Menu](#GSTUDIO_window_context)
    - [17.12.6 Debugger Watch Context Menu](#GSTUDIO_watchmenu)
  - [17.13 Keyboard Accelerators](#GSTUDIO_Commands_Accel)
    - [17.13.1 General](#GSTUDIO_Commands_Accel_General)
    - [17.13.2 Display](#GSTUDIO_Commands_Accel_Display)
    - [17.13.3 Navigation](#GSTUDIO_Commands_Accel_Nav)
    - [17.13.4 Editing](#GSTUDIO_Commands_Accel_Edit)
    - [17.13.5 Find and Replace](#GSTUDIO_Commands_Accel_Search)
    - [17.13.6 Bookmarks](#GSTUDIO_Commands_Accel_Bookmarks)
    - [17.13.7 Build and Compile](#GSTUDIO_Commands_Accel_BuildCompile)
    - [17.13.8 Debugging](#GSTUDIO_Commands_Accel_Debug)
    - [17.13.9 Templates](#GSTUDIO_Commands_Accel_Templates)
    - [17.13.10 Wizards: Arguments for New Method wizard and Parameters for New Query wizard](#171310-wizards-arguments-for-new-method-wizard-and-parameters-for-new-query-wizard)
  - [17.14 Adding to a Studio Menu](#GSTUDIO_add_studio_menu)
- [18 Setting Studio Options](#18-setting-studio-options)
  - [18.1 Environment Options](#GSTUDIO_environ_options)
  - [18.2 Editor Options](#GSTUDIO_options_editor)
  - [18.3 Compiler Options](#GSTUDIO_Options_Class)
  - [18.4 SQL Options](#GSTUDIO_options_sql)
  - [18.5 Studio Look Options](#GSTUDIO_look_options)
- [19 Using the XML Schema Wizard](#19-using-the-xml-schema-wizard)
  - [19.1 Using the Wizard](#GSTUDIO_schema_wizard_using)
  - [19.2 See Also](#GSTUDIO_schema_wizard_seealso)
- [20 Using the XSL Transform Wizard](#20-using-the-xsl-transform-wizard)
  - [20.1 Using the Wizard](#GSTUDIO_xslt_wizard_using)
  - [20.2 See Also](#GSTUDIO_xslt_wizard_seealso)
- [21 Using the SOAP Wizard](#21-using-the-soap-wizard)
  - [21.1 Using the Wizard](#GSTUDIO_soapwizard_using)
  - [21.2 SOAP Wizard Options to Control Class Generation and Compilation](#212-soap-wizard-options-to-control-class-generation-and-compilation)
  - [21.3 SOAP Wizard Options for XML Namespaces](#GSTUDIO_soapwizard_xml_options)
  - [21.4 SOAP Wizard Rules for Class Package Names](#GSTUDIO_soapwizard_package_names)
  - [21.5 See Also](#GSTUDIO_soapwizard_seealso)
- [22 Using the Web Service/Client Configuration Wizard](#22-using-the-web-serviceclient-configuration-wizard)
  - [22.1 Using the Wizard](#GSTUDIO_wswcconfig_using)
  - [22.2 Security Policy Descriptions](#GSTUDIO_wswcconfig_policies)
    - [22.2.1 SSL/TLS Connection Security](#GSTUDIO_wsscconfig_tlsssl)
    - [22.2.2 Username Authentication over SSL/TLS](#GSTUDIO_wsscconfig_username_token_tlsssl)
    - [22.2.3 X.509 Certificate Authentication over SSL/TLS](#GSTUDIO_wsscconfig_x509_certs_tlsssl)
    - [22.2.4 Authentication with Symmetric Keys](#GSTUDIO_wsscconfig_authentication_with_symmetric_key)
    - [22.2.5 Symmetric Keys with Endorsing Certificate](#GSTUDIO_wsscconfig_symmetric_keys_with_endorsing_certificate)
    - [22.2.6 Mutual X.509 Certificates Security](#GSTUDIO_wsscconfig_mutual_x509)
    - [22.2.7 SAML Authorization over SSL/TLS](#GSTUDIO_wsscconfig_saml_tlsssl)
    - [22.2.8 SAML with X.509 Certificates](#GSTUDIO_wsscconfig_saml_x509)
  - [22.3 Policy Option Reference](#GSTUDIO_wswcconfig_options)
    - [22.3.1 Credential Sets](#GSTUDIO_wsscconfig_options_credsets)
  - [22.4 See Also](#GSTUDIO_wswcconfig_seealso)
- [Appendix A: Frequently Asked Questions About Studio](#appendix-a-frequently-asked-questions-about-studio)

<a id="GSTUDIO_Intro"></a>

## 1 Introduction to Studio

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

InterSystems Studio, a client application running on Windows systems, is an IDE for developing ObjectScript code on an InterSystems IRIS instance.

Studio offers features that help you develop applications rapidly, in a single, integrated environment including:

- An editor in which to create classes and routines.
- Integrated syntax coloring and syntax checking for ObjectScript, Java, SQL, JavaScript, HTML, and XML.
- Support for teams of developers working with a common repository of application source code.
- A graphical source code debugger.
- The ability to organize application source code into projects.

Studio is a client application that runs on Windows-based operating systems. It can connect to any InterSystems server regardless of what platform and operating system that server is using, and [supports SSL/TLS-protected connections](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_tls_studio).

<a id="GSTUDIO_access"></a>

### 1.1 Enabling Studio Connections

For Studio for connect to an InterSystems IRIS server, that server needs to be in the connection list of the [InterSystems IRIS Server Manager](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GSA_connect_remote_define).

The user credentials that you use to authenticate to the InterSystems IRIS server must also have adequate privileges to resources on that server, as described in [Security](#GSTUDIO_intro_sec).

You must also ensure that the InterSystems IRIS server’s web server parameters are configured correctly. See [Advanced Web Server Configuration](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GSA_connect_remote_define_optserver) and review the settings for [WebServerName](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=RACS_WebServerName), [WebServerPort](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=RACS_WebServerPort), and [WebServerURLPrefix](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=RACS_WebServerURLPrefix) for the server you want to connect to. Also make sure that the `%Service_Bindings` [service](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GSA_manage_services_andauthe) is enabled.

<a id="GSTUDIO_encodings"></a>

### 1.2 Enabling Studio to Use Non-Latin1 Encoding

Because Studio uses non-Unicode encoding, in order to handle non-Latin1 character encoding, used for languages such as Russian, language encoding must be configured at the Windows OS level. Consult the Windows OS documentation for more information.

<a id="GSTUDIO_overview"></a>

### 1.3 Overview of the Studio Window

<a id="GENSYM__1"></a>

The main components of the Studio user interface are shown below:

**Figure 1–1: Studio Components**

> **Figure 1** — image omitted (see PDF page 12)

1. *Editor window: Class Editor* for editing class definitions, *Routine Editor* for editing routines and include files, and *CSP Editor* for editing CSP definition text. Using CSP files with InterSystems IRIS® is not recommended.
2. *Class Browser window:* for viewing existing classes.
3. *Workspace window:* three tabs let you display the contents of the current project, all open windows, or the content of the current namespace.
4. *Class Inspector window:* for viewing and modifying keywords in a class definition.
5. *Watch window:* displays variables.
6. *Title Bar:* displays *ConnectionName/Namespace@UserName - ProjectName.prj – Studio – ActiveDocument*. If the active document is maximized, the name shows in square brackets.

In addition to the windows displayed above, Studio contains wizards and templates for assisting with common tasks. These include:

- *Find in Files window:* displays a search window.
- *Output window:* displays output from the InterSystems server (such as messages generated during class compilation).
- *Code Snippets window:* for viewing and dragging user-created code snippets.
- *New Class wizard:* defines a new class.
- *Class member wizards that add members to class definitions for*: properties, indexes, relationships, methods, parameters, SQL triggers, queries, projections, storage, foreign keys, and XData blocks.
- *Wizards that create classes from other technologies; from*: Java classes and jar files, SML schema, SOAP client classes, that provide access to COM objects, and DLL assembly files from .NET.
- *HTML templates that add:* colors, tables, tags, and scripts.
- *CSP Form wizard*: creates an HTML form bound to an object in a CSP page. Using CSP files with InterSystems IRIS is not recommended.

> [!NOTE]
> Studio is not a Unicode application, because it is built with controls that do not support Unicode. In particular, the Find in Files window does not support Unicode.

<a id="GSTUDIO_code_visibility"></a>

### 1.4 Visibility of Code

The **Namespace** tab of the Workspace window displays the code in the current [namespace](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GORIENT_enviro_namespace_yours), with the following exceptions:

- If you are in the `%SYS` namespace, all classes and routines are displayed, including classes and routines with names that start with `%`.
- If you are in any other namespace, all classes and routines available in that namespace are visible by default, *except* for classes and routines with names that start with `%`. To display such classes and routines, select the **Show System** check box in the Open dialog box (**File** > **Open**).

<a id="GSTUDIO_Int_Projects"></a>

### 1.5 Projects

Studio uses *projects* to organize application source code.

A project is a set of class definitions, routines, and include files. For example, you might create a Studio project to group all classes for a single application.

You are *always* in a project, either one that you created or the default project that is created when you first open Studio. The default project is called `Default_`*yourusername* (a prefix of `Default_` followed by your username).

All files in a single project must be in the same namespace (and on the same InterSystems server). Each class or routine can be associated with any number of projects. Each namespace can contain any number of projects.

The project stores information such as the class hierarchy in a given InterSystems namespace, used when you edit classes. The project also stores debugging information (such as how to start the application you want to debug).

<a id="GSTUDIO_Int_Class_Def"></a>

### 1.6 Class Definitions

A *class definition* defines a class. A class definition consists of class members (such as properties and methods) and other items, called *keywords*, each with associated values, that specify details of the class behavior.

Class definitions reside in a database where they are stored in the class dictionary. A class definition can be compiled, a process which creates executable code that can create object instances based on the class definition. The source code for the executable code created for a class consists of one or more routines. These generated routines can also be viewed in Studio.

A class definition can be projected for use by other technologies. In the case of SQL, this projection is automatic. In the case of Java, there is an additional compilation step in which a Java class is generated that corresponds to the class definition. For details, see [Adding Class Projections](#GSTUDIO_Projections).

Within Studio, class definitions can be displayed and edited in a Class Editor window. Class definitions can also be viewed in the Class Inspector window as keywords and their corresponding values in tables.

<a id="GSTUDIO_Int_CSPFiles"></a>

### 1.7 CSP Files (Legacy)

Legacy applications may also include CSP files, which are used in tag-based development. In the tag-based development model, the developer creates .csp files contained within the directory structure accessed by the web application. The files contain a mix of HTML and specialized tags that provide for communication with the server. The CSP compiler reads the files and generate class definitions from them, and the class definitions generate the actual runtime HTML. For information on tag-based development, consult [Tag-based Development with CSP](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCSP_TAGBASED) in the Caché/Ensemble documentation.

Using CSP files (tag-based development) with InterSystems IRIS is not recommended. You can instead create CSP classes; see [Using CSP](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCSP).

<a id="GSTUDIO_Int_RoutineEdit"></a>

### 1.8 Routine Editor

Using the Routine Editor, you can directly create and edit the source for specific routines in a syntax-coloring editor. You also use the Routine Editor to edit include files.

<a id="GSTUDIO_Int_MultipleUserSupp"></a>

### 1.9 Multiple User Support

Studio is an object-based, client-server application. The source files — class definitions, routines, and include files — that you can create and edit with Studio are stored in an InterSystems server and are represented as objects.

When you save a source file from Studio, it is saved in the InterSystems server you are connected to. If a source file is modified on the server while you are viewing it in Studio, you are notified and asked if you want to load the newer version.

Studio automatically detects when multiple users view the same source components simultaneously and manages access concurrency. If you attempt to open a file that is being edited by another user, you are notified and asked if you want to open the file in read-only mode.

<a id="GSTUDIO_Int_ImpExp"></a>

### 1.10 Importing and Exporting Documents Locally

Normally any documents you work with in Studio (such as class definitions or routines) are stored in an InterSystems database (which may be on a remote machine). You can import from and export to local files using **Tools > Export** and **Tools > Import**.

Class definitions and routines are stored in local files as XML documents.

<a id="GSTUDIO_intro_debug"></a>

### 1.11 Debugging

Studio includes a source-level, GUI debugger. The debugger attaches (or starts up and attaches to) a target process running on the same InterSystems server that Studio is connected to. The debugger controls this target process remotely and allows you to watch variables, step through code, and set breakpoints.

You typically must have a project open in order to use the debugger; the project contains the information needed to start the debug target (name of a routine, method, or client application). In addition, the project stores a list of breakpoints that were set in a prior debugging session.

You can attach and break into a running process without having a project open. In this case Studio does not remember breakpoint settings from previous sessions. See more about debugging in [Using the Studio Debugger](#GSTUDIO_Debugger).

<a id="GSTUDIO_Int_Debug_OB"></a>

#### 1.11.1 Debugging Object-Based Applications

At this time, Studio only allows source-level debugging of INT (ObjectScript routine). To step through, or set breakpoints within classes, open the corresponding INT and use the debugging commands in it.

To make sure that the generated source code for a class is available:

1. Select **Tools > Options**.
2. Navigate to **Compiler > Flags & Optimization** in the left-hand pane.
3. Select the **Keep generated source code** check box.

<a id="GSTUDIO_intro_sec"></a>

### 1.12 Security

InterSystems security features control the use of Studio, the ability of Studio to connect to any InterSystems server, and [support for SSL/TLS-protected connections](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_tls_studio). When you start Studio, it presents a login screen; to use Studio, you must log in as a user who holds the following privileges:

- `%Development:Use` - Use permission on the [%Development](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GSA_using_resources_admindev_dev) resource grants access to various development-related resources.
- `%Service_Object:Use` - Use permission on the `%Service_Object` resource grants access to the [%Service_Bindings](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GSA_manage_services_notes_bindings) service, which controls access to Studio.
- Read permission for the default globals database of the namespace which you want to connect to (in other words, `%DB_<database-name>:Read`).
- Read permission for the database which stores any code which you want to open (in other words, `%DB_<database-name>:Read` or `%DB_<database-name>:Write`).
- Write permission for the database which stores any code which you want to save or compile (in other words, `%DB_<database-name>:Write`).

> [!NOTE]
> To attach to a process using the [Studio Debugger](#GSTUDIO_Debugger), the user must also have the `Use` privilege for the `%System_Attach` resource.

The way in which a user is granted these various privileges depends on the instance’s initial security level, as described in the following list. (Note that Studio access may also be affected by any changes to default settings that have occurred since installation.)

- For an instance with minimal security, all users, including UnknownUser, have all privileges and access to all namespaces. When presented with the Studio login screen, either leave the **Username** and **Password** fields blank or enter _SYSTEM and SYS as the username-password pair.
- For an instance with normal security, you must be explicitly granted the specified privileges. This is established by being assigned to a role or roles that holds these privileges.
- For an instance with locked-down security, the service that governs access to Studio (`%Service_Bindings`) is disabled by default. By default, no user has access to Studio.

To change Studio authentication settings for `%Service_Bindings`:

1. Open the Management Portal for the instance to which you’d like to connect.
2. Select **System Administration > Security > Services**.
3. Select **Go** in the **View or edit service definitions** section.
4. Select `%Service_Bindings`.
5. Select or clear the check boxes under **Allowed Authentication Methods**.

<a id="GSTUDIO_intro_schooks"></a>

### 1.13 Source Control Hooks

Studio includes a mechanism for implementing custom *hooks* — code that is executed on the InterSystems server whenever a document is loaded or saved. Typically these hooks are used to implement a connection to a source or revision control system. Refer to [Integrating InterSystems IRIS with Source Control Systems](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=ASC) for more details.

<a id="GSTUDIO_command"></a>

### 1.14 Running Studio from the Command Line

You can run Studio from the system's command line using the command `Cstudio.exe` (in the *install-dir\*`bin` directory). The command and its parameters are case-sensitive.

| Parameter | Description |
| --- | --- |
| ? | Help info |
| /Servername=ServerName | Connect to the server named ServerName. |
| /Server=cn iptcp:127.0.0.1[51773]::<br>_ | Connect to the server at ip address[port]. |
| /Namespace=User | Connect to the User namespace.You must also<br>define a server. |
| /Project=MyProject | Open project MyProject.You must also define a<br>server and a namespace. |
| cn iptcp://127.0.0.1:51773/User/test.int<br>_ | Load routine test.int. cn iptcp is a case sensitive<br>_<br>protocol identifier. |
| /files="tag+1^myroutine.int",User.Class1.cls | Open listed documents and set cursor in specified<br>position.You must also define a server and a<br>namespace. |
| /pid=123 | Attach to process.You must also define a server<br>and a namespace. |
| /fastconnect=127.0.0.1[51773]:USER: SYSTEM:SYS<br>_ | Connect without connection definition in registry<br>using ip address[port]:USER:username:password |

<a id="GSTUDIO_Classes"></a>

## 2 Creating Class Definitions

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

Studio lets you create and edit class definitions. A class definition specifies the contents of a particular class including its members (such as methods and properties) and characteristics (such as superclasses).

With Studio you can work with class definitions with several tools:

- Wizards to quickly create classes and class members
- Class Inspector to view and edit class characteristics in a table
- Class Editor to directly edit the class definition. The Class Editor is a full-featured text editor that provides syntax coloring, syntax checking, and code completion drop-down menus of available options.

You can use all of these techniques interchangeably; Studio automatically ensures that all of these representations are synchronized.

This topic discusses general aspects of creating class definitions. Most of the following chapters describe how to create class members, such as [properties](#GSTUDIO_Properties), [methods](#GSTUDIO_Methods), [parameters](#GSTUDIO_ClassParameters), and so forth.

<a id="GSTUDIO_Create_NewClassDefs"></a>

### 2.1 Creating New Class Definitions

You can create a new class definition in Studio by using the New Class wizard.

> [!NOTE]
> You must have an open project before you can work with class definitions in Studio. When working with class definitions, Studio performs numerous interactions with the InterSystems IRIS® server (such as for providing lists of classes, class compiling, etc.). Internally, Studio uses projects to manage the details of this server interaction.

<a id="GSTUDIO_class_wizard"></a>

#### 2.1.1 New Class Wizard

To open the New Class wizard, select **File > New > General** and select `Class Definition`.

The New Class wizard prompts you for information. Select **Finish** at any time (in this case, default values are provided for any information you have not specified).

**2.1.1.1 Name and Description Page**

The New Class wizard prompts you for the following information (with the exception of class and package name, you can later modify any of these values):

**Package Name**

Package to which the new class belongs. You can select an existing package name or enter a new name. If you enter a new name, the new package is automatically created when you save your class definition. The only punctuation marks that property names can contain are a dot (.) and a leading percent sign (%).

For more information on packages, see [Package Options](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_packages).

**Class Name**

Name of your new class. This must be a valid class name and must not conflict with the name of a previously defined class. Note that you cannot change this class name later.

See [Rules and Guidelines for Identifiers](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=RCOS_appx_identifiers).

**Description**

(optional) Description of the new class. This description is used when the class' documentation is displayed in the online class library documentation.

A description may include HTML formatting tags. See [Creating Class Documentation](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_classdoc) in *Defining and Using* *Classes*.

**2.1.1.2 Class Type Page**

The New Class wizard asks you what type of class you would like to create. You can either extend (inherit from) a previously defined class or create a new class by selecting one of the following options:

**Persistent**

Create a definition for a persistent class. Persistent objects can be stored in the database.

**Serial**

Create a definition for a serial class. Serial objects can be embedded in persistent objects to create complex data types such as addresses.

**Registered**

Create a definition for a registered class. Registered objects are not stored in the database.

**Abstract**

Create a definition for an abstract class with no superclass.

**Datatype**

Create a definition for a data type class. A data type class is used to create user-defined data types.

**CSP (used to process HTTP events)**

Create a definition for a `%CSP.Page` class. A CSP class is used to create a CSP event handling class. This is a programmatic way to create CSP Pages or to respond to HTTP events (for example, to create an XML server). Using CSP files with InterSystems IRIS is not recommended.

**Extends**

Extend an existing class: check `Extends` and enter (or choose from a list) the name of an existing superclass.

**2.1.1.3 Data Type Class Characteristics Page**

If you are creating a new data type class, the New Class wizard prompts for certain items particular to data type classes. These include:

**Client Data Type**

The data type used by clients to represent this data enter a client application.

**ODBC Data Type**

The data type used by ODBC or JDBC to represent this data type. Choose a type that corresponds to how you want this data type to appear to ODBC/JDBC based applications.

**SQL Category**

The SQL Category used by the InterSystems SQL Engine when it performs logical operations on this data type.

**2.1.1.4 Persistent, Serial, Registered Class Characteristics Page**

If you are creating a new persistent, serial, or registered class, the New Class wizard prompts for certain items particular to persistent or serial classes. These include:

**Owner**

(optional) For a persistent class, enter the SQL username to be the owner of the new class. This username controls privileges when this class is used via SQL. If this field is left blank, then the default owner, `_system`, is used.

**SQL Table Name**

(optional) For a persistent class, enter a name to be used for the SQL table that corresponds to this class. If this field is left blank, then the SQL table name is identical to the class name. If the class name is not a valid SQL identifier, you must enter an SQL table name here.

**XML Enabled**

(optional) If selected, the class is XML-enabled; that is, it has the ability to project itself as an XML document. It can also be used in Web Service methods. This is equivalent to adding the `%XML.Adaptor` class to the class' superclass list.

For more information see [*Using XML Tools*](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GXML) as well as [*Creating Web Services and Web Clients*](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GSOAP).

**Zen DataModel**

This feature is not supported in InterSystems IRIS.

**Data Population**

(optional) If you select this option, your new class supports automatic data population. This is equivalent to adding the `%Library.Populate` class to the class' superclass list.

Automatic data population allows you to easily create random data with which you can test the operation of your class. To populate a class, compile it and then execute the class' **Populate** method (inherited from the `%Library.Populate` class). For example, using the Terminal:

```objectscript
 Do ##class(MyApp.Person).Populate(100)
```

For more information see [InterSystems IRIS Data Population Utility](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_populate).

**2.1.1.5 CSP Class Characteristics Page**

If you are creating a new CSP class, the New Class wizard prompts for the following value:

**Content Type**

Specifies what the content type served by this CSP class is. The available options are `HTML` or `XML.` This option is used to set the value of the *CONTENTTYPE* parameter of the new class to `text/html` or `text/xml` respectively. You can later change this to whatever value you want.

Using CSP files with InterSystems IRIS is not recommended.

<a id="GSTUDIO_results"></a>

#### 2.1.2 Results of Running the New Class Wizard

After running the New Class wizard, Studio displays a new Class Editor window. The Class Editor window contains your new class definition. For example:

```objectscript
/// This is a Person class
class MyApp.Person extends %Persistent
{
}
```

You can save this class definition in the InterSystems IRIS database, add class members such as [properties](#GSTUDIO_Properties) or [methods](#GSTUDIO_Methods), or edit the class definition using the Class Inspector.

<a id="GSTUDIO_openclassdef"></a>

### 2.2 Opening Class Definitions

You can open a previously saved class definition and display it in a Class Editor window by selecting the class in the Project tab of the Workspace window and double-clicking it with the mouse.

If the class definition you want to open is not part of the current project, first add it to the current project using **Project >** **Add Class**.

If the class definition you want to open is currently being edited by someone else, you are asked if you want to open the class definition for read-only access.

<a id="GSTUDIO_edit_class_def"></a>

### 2.3 Editing Class Definitions

You may modify any of the characteristics of a newly created or previously existing class definition (with the exception of the class or package name). You can do this in two ways:

- Using the Class Inspector to change the value of a class or class member keyword.
- Changing a value in the class definition using the Class Editor.

For a list of class keywords and their meanings, see [*Defining and Using Classes*](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_classes). For details on class definitions, see the [Class Definition Language](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=ROBJ) reference.

<a id="GSTUDIO_Save_class_def"></a>

### 2.4 Saving and Deleting Class Definitions

If you have modified a class definition, save it to the InterSystems IRIS database in either of the following ways:

- Use **File > Save** to save the contents of the current window.
- Use **Save Project** to save all modified class definitions in the current project.

To delete a class definition, in the Workspace window, select a class and select **Edit > Delete class** *classname*. The class and all of its generated files are deleted.

<a id="GSTUDIO_Compile_class_defs"></a>

### 2.5 Compiling Class Definitions

You can compile class definitions from Studio by:

**•**

Using **Build > Compile** or the **Compile** icon,  . This saves all modified class definitions and compiles the current class definition (the one displayed in the active editor window).

**•**

Using **Build > Rebuild All** or the **Rebuild All** icon,  . This saves all open, modified class definitions and compiles all classes in the current project.

> [!NOTE]
> You can control how classes are compiled using options on **Tools > Options** dialog, **Compiler** tab.

<a id="GSTUDIO_class_inccompile"></a>

#### 2.5.1 Incremental Compilation

Studio can do incremental compilation of classes. The feature is enabled with the **Skip Related Up-to-date Classes** option. To find this option, open the **Tools > Options** dialog, **Compiler, Flags & Optimization** tab.

When enabled, if changes have been made to source code in one or more methods, only those methods are compiled with **Build > Compile**. (Use **Build > Rebuild All** to override.) Any changes to the class interface (properties, method signatures, etc.) or storage definition cause a full compilation.

Incremental compilation is typically much faster than a full compilation and speeds up the process of making incremental changes to methods (application logic) during development.

Incremental compilation works as follows:

1. The Class Compiler finds all methods whose implementation has changed, places their runtime code into a new routine, such as `MyApp.MyClass.5.INT`, and compiles this routine.
2. The Class Compiler then modifies the runtime class descriptor for the class to use the new implementations of the compiled methods. When an application invokes one of these methods, the new code is dispatched to and executed.
3. The rest of the class definition (compiled meta-information, storage information for persistent classes, runtime SQL information) is left unchanged. Note that the previous implementation of the modified methods remains in the runtime code, but is not executed.

When a full (non-incremental) compilation is performed, all of the extra routines containing incrementally compiled methods are removed. Perform a full compilation on all classes before deploying an application to avoid having extra routines.

<a id="GSTUDIO_Rename_classdefs"></a>

### 2.6 Renaming Class Definitions

Once you have created a class definition you cannot change its name. You can perform the equivalent of this operation by creating a copy of the class with a new name as follows:

1. Select **Tools > Copy Class**.
2. Select the class you want to rename in the **From** field.
3. Enter the new class name in the **To** field.
4. Select any of the three options: `Add new class to project`, `Replace instances of the class name`, or `Copy Storage Definition`.
5. Select **OK**.
6. You have a new Class Editor window containing a copy of the original class definition. Using the Class Editor, you can make any additional changes you desire. You can save this new class definition when you like.
7. You can, if you want, delete the old class definition.

<a id="GSTUDIO_classes_inspector"></a>

### 2.7 Class Inspector

The Class Inspector displays the current class definition in an editable table. The main components of the Class Inspector are described below:

<a id="GENSYM__2"></a>

**Figure 2–1: Class Inspector**

> **Figure 2** — image omitted (see PDF page 25)

1. Member Selector: Controls which set of keywords is displayed. You can choose to view either the Class-wide keywords or the keywords for a specific class member (such as properties or methods).
2. Item Selector: Controls which specific class member is displayed (such as a particular property). The contents of the list depend on the value of the Member Selector. Selecting `(Summary)` displays a list of all the members of the type specified by the Member Selector.
3. Keywords: Lists the keywords for the current class or class member selected by the Member and Item Selectors. Highlighting a keyword displays its description and allows editing select **Edit** at the right of the value or directly edit the value). Keywords whose value was set explicitly (not inherited or set by default) are shown in `bold`.
4. Values: Lists the values of keywords displayed in the keyword list. Values modified since the last time the class definition has been saved are displayed in blue.

<a id="GSTUDIO_View_classinspec"></a>

#### 2.7.1 Starting the Class Inspector

To start the Class Inspector, select **View > Inspector**. The Class Inspector shares a pane with the Workspace; click on the **Inspector** tab to access the Class Inspector.

> **Figure 3** — image omitted (see PDF page 26)

<a id="GSTUDIO_Activate_classinspec"></a>

#### 2.7.2 Activating the Class Inspector

The Class Inspector displays current information when it is activated (it is gray when inactive). To activate the Class Inspector:

1. Make sure that the current editor window contains a class definition (the Class Inspector does not work with Routines).
2. Select the Class Inspector

When the Class Inspector is activated, its background turns white and its contents are updated to reflect the current class definition. If you modify any keyword values using the inspector, the corresponding Class Editor window becomes inactive (turn gray). When you are finished with the inspector, select the original Class Editor window. It becomes active and displays the result of the modifications you made using the Class Inspector.

If you right-click in the Class Inspector, it displays a popup menu allowing you to perform operations such as adding new class members.

<a id="GSTUDIO_classes_browser"></a>

### 2.8 Class Browser

Studio includes a class browsing utility that lets you view all available classes arranged by class hierarchy. Within each class you can view class members such as properties and methods, including those inherited from superclasses. The Class Browser displays class members in a table. By select a column title, you can sort the class members by that column.

1. Open the Class Browser with **Tools > Class Browser**.
2. Right-click an item in the Class Browser and select whether to add it to the project, open it in the Class Editor, or view documentation.

<a id="GSTUDIO_classes_super"></a>

### 2.9 Superclass Browser and Derived Class Browser

Studio includes two additional browsers, one for listing all superclasses and one for listing derived classes from the current class definition.

<a id="GSTUDIO_superclass"></a>

#### 2.9.1 Superclass Browser

Open the Superclass Browser using **Class > Superclasses** to display an alphabetical list of all superclasses of the current class.

Select a class and then select a button to either add it to the current project, open it in the Class Editor, or view documentation.

<a id="GSTUDIO_derived"></a>

#### 2.9.2 Derived Class Browser

Open the Derived Class Browser using **Class > Derived Classes** to display a list, in alphabetical order, of all the classes derived from the current class definition.

Select a class and then select a button to either add it to the current project, open it in the Class Editor, or view documentation.

<a id="GSTUDIO_classes_package"></a>

### 2.10 Package Information

Within Studio, you can view and edit information about a specific class package using the Package Settings dialog.

<a id="GENSYM__3"></a>

To open Package Information, in the Workspace window, in the `Project` tab, right-click the package name and select **Package Information**.

**Figure 2–2: Package Settings dialog**

> **Figure 4** — image omitted (see PDF page 27)

The Package Information window displays the following information:

| Parameter | Description |
| --- | --- |
| Package Name | Name of the package. |
| Description | Description of the package |
| Owner | SQL Owner name of this package.This is used to provide Schema-wide<br>privileges to the SQL representation of the package. |
| SQL Name | Name of the SQL Schema used to represent the package relationally. |
| Client Name | Package name used for the generated projection of this package's<br>classes. For example, if this package contains a class named<br>bank.account, and you give it a client package name of<br>com.mycompany.bank. when the class is compiled, a Java projection of<br>this class is put into com.mycompany.bank.account. |
| Routine Prefix | String that is used as a prefix for the routines generated from classes<br>in this package |
| Global Prefix | String that is used as a prefix for the default global names used by<br>persistent classes in this package |

For more information on class packages, see [Packages](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_packages).

<a id="GSTUDIO_Properties"></a>

## 3 Adding Properties to a Class

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

This topic describes how to add properties in a class definition.

The data, or state, of an object is stored in its properties. Every class definition may contain zero or more property definitions.

You can add a new property to a class in two ways:

- Adding the property to the class definition in the Class Editor.
- Using the New Property wizard

To add a property using the Class Editor, position the cursor on a blank line in the Class Editor and enter a property declaration:

```objectscript
Class MyApp.Person Extends %Persistent
{
Property Name As %String;
Property Title As %String;
}
```

Alternatively, copy an existing property declaration, paste it into a new location, and edit it.

For details on property definitions, see [Defining and Using Literal Properties](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_proplit) and subsequent chapters. Also see [Property Definitions](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=ROBJ_classdef_property) in the *Class Definition Reference.*

<a id="GSTUDIO_property_wizard"></a>

### 3.1 New Property Wizard

To open the New Property wizard, select **Class > Add > Property** . Alternatively, right-click the Class Inspector and select **Add > New Property** or, if only properties are displayed (`Property` heads the left column), right-click and select **New**

**Property** or select the **New Property** icon,   from the toolbar.

The New Property wizard prompts you for information. Select **Finish** at any time; default values are provided for any information you have not specified.

<a id="GSTUDIO_name_descrip"></a>

#### 3.1.1 Name and Description Page

The New Property wizard prompts you for the following information (you can later modify any of these values):

**Property Name**

(required) Name of the new property. This name must be a valid property name and must not conflict with the name of a previously defined property. The only punctuation marks that property names can contain are a dot (.) and a leading percent sign (%).

See [Rules and Guidelines for Identifiers](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=RCOS_appx_identifiers).

**Description**

(optional) Description of the new property. This description is used when the class' documentation is displayed in the online class library documentation.

A description may include HTML formatting tags. See [Creating Class Documentation](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_classdoc) in *Defining and Using* *Classes*.

<a id="GSTUDIO_property_type"></a>

#### 3.1.2 Property Type Page

The New Property wizard asks you to select the property type: single-valued, a collection, a stream, or a relationship. You can further refine each of these choices by specifying additional characteristics, such as data type.

**Single Valued**

A single-valued property is just that; it contains a single value. A single-valued property has a type associated with it. This type is the name of an InterSystems IRIS® class. If the class used as a type is a data type class, then the property is a simple literal property; if it is a persistent class, then the property is a reference to an instance of that class; if it is a serial class, then the property represents an embedded object.

You can enter a class name directly or choose from a list of available classes, including streams, using the **Browse** button.

For a description of the basic data type classes provided with InterSystems IRIS, see [Data Types](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_datatypes).

**Collection**

A collection property contains multiple values. There are two collection types, List (a simple, ordered list) and Array (a simple dictionary with elements associated with key values). As with a single-valued property, a collection property also has a data type. In this case, the data type specifies the type of the elements contained in the collection.

See [Working with Collections](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_propcoll).

**Relationship**

A relationship property defines an association between two objects. For more details on relationships, see [Defining and Using Relationships](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_relationships).

<a id="GSTUDIO_property_char"></a>

#### 3.1.3 Property Characteristics Page

If you are adding a new property to a class definition for a persistent or serial object, the New Property wizard asks for additional characteristics. These include:

**Required**

(optional) This is only relevant for persistent or serial classes. Specifies that this property is required (NOT NULL in SQL terminology). For persistent or serial objects, a required property must be given a value or else any attempt to save the object fails.

**Indexed**

(optional) This is only relevant for persistent classes. Specifies that an index should be created based on this property. This is equivalent to creating an index based on this field.

**Unique**

(optional) This is only relevant for persistent classes. Specifies that the value of this property must be unique in the extent (set of all) objects of this class. This is equivalent to creating a unique index based on this field.

**Calculated**

(optional) A calculated property has no in-memory storage allocated for it when an object instance is created. Instead, you must provide accessor (Get or Set) methods for the property. If you choose this option, the New Property wizard can generate an empty Get accessor method for you.

**SQL Field Name**

(optional) In the case of a persistent class, this is the name that should be used for the SQL field that corresponds to this property. By default (when this field is blank) the SQL field name is identical to the property name. Provide an SQL field name if you want to use a different field name or if the property name is not a valid SQL identifier.

<a id="GSTUDIO_datatype_param"></a>

#### 3.1.4 Data Type Parameters Page

Every property has a list of parameter values which is determined by the type of the property. The values of these parameters control aspects of the property's behavior. Using the table displayed on the Parameters page of the New Property wizard, you can specify the value of particular parameters.

For information on the common parameters, [Defining and Using Literal Properties](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_proplit).

<a id="GSTUDIO_property_access"></a>

#### 3.1.5 Property Accessors Page

You can override the Set method (used to set the value of a property) and Get method (used to retrieve the value of a property) for a property by selecting the corresponding override check box. Choosing one of these options creates an empty Set or Get method which you have to fill in later. See [Using and Overriding Property Methods](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_propmethods).

<a id="GSTUDIO_results_newprop"></a>

#### 3.1.6 Results of Running the New Property Wizard

After running the New Property wizard, the Class Editor is updated to include the new property definition. For example:

```objectscript
/// This is a Person class
Class MyApp.Person extends %Persistent
{
Property Name As %String;
}
```

You can use the Class Editor or the Class Inspector to make additional changes to this property.

<a id="GSTUDIO_Methods"></a>

## 4 Adding Methods to a Class

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

This topic discusses how to add and edit method definitions in a class definition.

You can add a new method to a class definition in two ways:

- Adding a method to the class definition using the Class Editor.
- Using the New Method wizard

To add a method using the Class Editor, position the cursor on a blank line in the Class Editor and enter a method declaration such as:

```objectscript
Class MyApp.Person Extends %Persistent
{
Method NewMethod() As %String
{
    Quit ""
}
}
```

Alternatively, you can do this by copying and pasting an existing method declaration and then editing it.

For details on method definitions, see [Defining and Calling Methods](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_methods). Also see [Method Definitions](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=ROBJ_classdef_method) in the *Class Definition* *Reference.*

<a id="GSTUDIO_method_wizard"></a>

### 4.1 New Method Wizard

You can invoke the New Method wizard by selecting **Class > Add > Method**. Alternatively, right-click the Class Inspector

and select **Add > New Method**. You can also click the **New Method** button   from the toolbar.

The New Method wizard prompts you for information. Click **Finish** at any time (default values are provided for any information you have not specified).

<a id="GSTUDIO_name_descrip_method"></a>

#### 4.1.1 Name and Description Page

The New Method wizard prompts you for the following information (you can later modify any of these values):

**Method Name**

(required) Name of the new method. This name must be a valid method name and must not conflict with the name of a previously defined method.

See [Rules and Guidelines for Identifiers](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=RCOS_appx_identifiers).

**Description**

(optional) Description of the new method. This description is used when the class' documentation is displayed in the online class library documentation.

A description may include HTML formatting tags. See [Creating Class Documentation](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_classdoc) in *Defining and Using* *Classes*.

<a id="GSTUDIO_method_sig"></a>

#### 4.1.2 Method Signature Page

Every method has a signature that indicates its return type (if any) as well as its formal argument list (if any). For a method signature you may specify the following:

**Return Type**

(optional) Indicates the type of the value returned by this method. This type is the name of an InterSystems IRIS® class. You can type this name in directly or choose from a list of available classes using the **Browse** button.

For example, a method that returns a true (1) or false (0) value would have a return type of `%Boolean`. Leave this field empty if your new method has no return value.

**Arguments**

(optional) Indicates the names, types and default values of the method's formal arguments along with how data is passed (by reference or by value). The arguments are displayed in order in a table. You can add a new item to the

argument list by clicking the **Add** button   located on the side of the table. This displays a popup dialog allowing you to specify the name of the argument, its type, its optional default value, and whether it is passed by value or by reference. Using the other buttons, you can remove and rearrange the order of items in the list.

<a id="GSTUDIO_method_chars"></a>

#### 4.1.3 Method Characteristics Page

You may specify additional characteristics for your method. These include:

**Private**

(optional) Indicates whether this method is public or private. Private methods can only be invoked from other methods of the same class.

**Final**

(optional) Indicates whether this method is final. Final methods cannot be overridden by subclasses.

**Class Method**

(optional) Indicates that the new method is a class method (as opposed to an instance method). Class methods may be invoked without having an object instance.

**SQL Stored Procedure**

(optional) Indicates that this method is accessible to an ODBC or JDBC client as a stored procedure. Only class methods may be projected as SQL Stored Procedures.

<a id="GSTUDIO_implementation"></a>

#### 4.1.4 Implementation Page

If you want, you may enter the implementation (code) for the new method by typing lines of source code into the Class Editor. You can also enter this source code after running the wizard.

<a id="GSTUDIO_results_new_method"></a>

#### 4.1.5 Results of Running the New Method Wizard

After running the New Method wizard, the Class Editor is updated to include the new method definition. You can edit it using either the Class Editor or the Class Inspector. For example:

```objectscript
/// This is a Person class
class MyApp.Person extends %Persistent
{
Method Print() As %Boolean
{
    Write "Hello"
    Quit 1
}
}
```

<a id="GSTUDIO_methods_override"></a>

### 4.2 Overriding a Method

> [!NOTE]
> The **Refactor** submenu is available only when Studio is connected to a Windows server. The **Override** menu item is available in other platforms.

One of the powerful features of object-based development is that classes inherit methods from their superclasses. In some cases, you may want to override, that is, provide a new implementation for, a method inherited from a superclass.

**Class > Refactor > Override** simplifies the process of overriding a class method by displaying a list of all the methods defined by superclasses that can be overridden by the current class.

For example, in a persistent class, you may want to override the default implementation of the `%OnValidateObject` method provided by the `%RegisteredObject` class in order to specify custom validation that occurs when an instance of your class is saved.

To do this, follow these steps:

1. Open (or create) a persistent class definition in Studio.
2. Select **Class > Refactor > Override** and select the **Methods** tab. This displays a dialog window containing a list of methods which you can override.
3. Select `%OnValidateObject` from the list and select **OK** button.

Your class definition now includes a definition for an `%OnValidateObject` method:

```objectscript
class MyApp.Person extends %Persistent
{
// ...
Method %OnValidateObject() As %Status
{
}
}
```

At this point, you can use the Class Editor to add code to the body of the method.

<a id="GSTUDIO_ClassParameters"></a>

## 5 Adding Class Parameters to a Class

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

A class parameter defines a constant value for all objects of a given class. When you create a class definition (or at any point before compilation), you can set the values for its class parameters. By default, the value of each parameter is the null string; to set a parameter's value, you must explicitly provide a value for it. At compile-time, the value of the parameter is established for all instances of a class. This value cannot be altered at runtime.

You can add a class parameter to a class definition in two ways:

- Adding a class parameter to the class definition using the Class Editor.
- Using the New Class Parameter wizard.

To add a parameter using the Class Editor, position the cursor on a blank line in the Class Editor and enter a class parameter such as:

```objectscript
Parameter P1 = "x";
```

For details on parameter definitions, see [Defining and Referring to Class Parameters](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_parameters). Also see [Parameter Definitions](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=ROBJ_classdef_parameter) in the *Class Definition Reference.*

<a id="GSTUDIO_parameter_wizard"></a>

### 5.1 New Class Parameter Wizard

You can use the New Class Parameter Wizard to create a new class parameter. You can open the New Class Parameter wizard by selecting **Class > Add > Class Parameter** . Alternatively, right-click the Class Inspector and select **Add > New**

**Class Parameter**. You can also click the **New Class Parameter** button   on the toolbar.

The New Class Parameter wizard prompts you for information. Select **Finish** at any time (default values are provided for any information you have not specified).

The New Class Parameter wizard prompts you for the following information (you can later modify any of these values):

**Name**

(required) Name of the class parameter. This name must be a valid parameter name and must not conflict with the name of a previously defined parameter.

See [Rules and Guidelines for Identifiers](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=RCOS_appx_identifiers).

**Description**

(optional) Description of the new class parameter. This description is used when the class' documentation is displayed in the online class library documentation.

A description may include HTML formatting tags. See [Creating Class Documentation](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_classdoc) in *Defining and Using* *Classes*.

**Default**

Default value for the class parameter. This will be the default value for this parameter for all instances of this class.

<a id="GSTUDIO_Relationships"></a>

## 6 Adding Relationships to a Class

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

A relationship is a special type of property that defines how two or more object instances are associated with each other. For example, a `Company` class that represents a company could have a one-to-many relationship with an `Employee` class that represents an employee (that is, each company may have one or more employees while each employee is associated with a specific company).

A relationship differs from a property in that every relationship is two-sided: for every relationship definition there is a corresponding inverse relationship that defines the other side.

For more information on relationships, see [Relationships](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_relationships).

You can add a new relationship to a class definition in two ways:

- Adding a relationship to the class definition using the Class Editor.
- Using the New Property wizard

To add a relationship using the Class Editor, position the cursor on a blank line in the Class Editor and enter a relationship declaration:

```objectscript
Class MyApp.Company Extends %Persistent
{
Relationship TheEmployees As Employee [cardinality=many, inverse=TheCompany];
}
```

A relationship definition must specify values for both the cardinality and inverse keywords.

As this relationship has two sides, also enter the inverse relationship in the class definition of `Employee`:

```objectscript
Class MyApp.Employee Extends %Persistent
{
Relationship TheCompany As Company [cardinality=one, inverse=TheEmployees];
}
```

If the two sides of the relationship do not correctly correspond to each other, there are errors when you try to compile.

<a id="GSTUDIO_new_wiz_relationship"></a>

### 6.1 New Property Wizard to Create a Relationship Property

You can use the New Property Wizard to create a new relationship property. To invoke this wizard, select **Class > Add >** **Property**. Alternatively, right-click the Class Inspector and select **Add > New Property**. You can also click the **New Property** button on the toolbar.

The New Property wizard prompts you for information. The procedure is identical to creating a new, non-relationship property except that you specify `Relationship` on the property type.

<a id="GSTUDIO_name_descripp"></a>

#### 6.1.1 Name and Description Page

The New Property wizard prompts you for the following information (you can later modify any of these values):

**Property Name**

(required) Name of the relationship. This name must be a valid relationship (property) name and must not conflict with the name of a previously defined relationship or property.

See [Rules and Guidelines for Identifiers](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=RCOS_appx_identifiers).

**Description**

(optional) Description of the new relationship. This description is used when the class' documentation is displayed in the online class library documentation.

A description may include HTML formatting tags. See [Creating Class Documentation](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_classdoc) in *Defining and Using* *Classes*.

<a id="GSTUDIO_prop_type"></a><a id="GSTUDIO_relationship_chars"></a>

#### 6.1.2 Property Type Page

The New Property wizard asks you to choose from a variety of property types. Choose `Relationship` and enter the name of the class on the inverse side of the relationship.

#### 6.1.3 Relationship Characteristics Page

The New Property wizard asks for additional relationship characteristics. These include:

`Cardinality`

**One: one other object**

This relationship property refers to a single instance of the related object. The resulting property acts like a simple reference field.

**Many: many other objects**

This relationship property refers to a one or more instances of the related object. The resulting property acts like a collection of objects.

**Parent: this object's parent**

Identical to cardinality of `one` except that it is a dependent relationship and this property refers to the parent of this object. When you create a parent-child relationship, you are not given the option to create an index because children aren't stored independently but within the parent; you can see that by looking at the global structure. The children are indexed automatically by creating an extra subscript.

**Children: the object's children**

Identical to cardinality of `many` except that this is a dependent relationship and this property refers to a collection of child objects.

`Inverse:`

**This relationship property references objects of the following type**

Select a class by clicking the Browse button or enter a new class name for the inverse side of the relationship.

**The name of the corresponding property in the referenced class**

Select a property from the class or enter a new property name for the inverse side of the relationship.

<a id="GSTUDIO_add_changes"></a>

#### 6.1.4 Additional Changes

Select any of the additional changes that you would like to implement:

**Create a new class <inverse class>**

This field is active only if the class name you specified on the previous page of the wizard does not exist. Select this option to add the new class to the package. You must compile the new class before you can compile the class that contains the relationship.

**Create a new property Parent in class <inverse class>**

This field is active only if the property of the referenced class that you specified on the previous page of the wizard does not exist. Select this option to add this new property to the class. You must compile the class with this new property before you can compile the class that contains the relationship.

**Modify property Parent of class <inverse class>**

This field is active only if the property of the referenced class already exists. Select this option to modify the referenced property to be a relationship with the property that you are defining.

**Define an index for this relationship.**

Select to define an index for this property. This is applicable only for One-To-Many relationships; it is disabled for Parent-Child relationships

<a id="GSTUDIO_results_new_relationship"></a>

#### 6.1.5 Results of Creating a New Relationship with the New Property Wizard

After creating a new relationship with the New Property wizard, the Class Editor is updated to include the new relationship definition. For example:

```objectscript
/// This is an Employee class
class MyApp.Employee extends %Persistent
{
/// We have a one-to-many relationship with Company
Relationship Company As Company [cardinality=one, inverse=Employees];
}
```

If you want to make further modifications to this relationship, you can do this using either the Class Editor or the Class Inspector.

Additionally, you can use the Modify Relationship wizard, which has the advantage of automatically determining the changes required to the inverse of a relationship.

To open the Modify Relationship wizard:

1. Display the list of properties in the Class Inspector.
2. Right-click the desired relationship in the list of properties and select **Add/Modify Relationship** from the pop-up menu.

<a id="GSTUDIO_Queries"></a>

## 7 Adding Queries to a Class

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

InterSystems IRIS® class definitions may contain query definitions.

For an introduction, see [Defining and Using Class Queries](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_queries). For details, see [Query Definitions](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=ROBJ_classdef_query) in the *Class Definition Reference*.

You can add a new query to a class definition in two ways:

- Edit the class definition using the Class Editor.
- Use the New Query wizard.

To add a query using the Class Editor, position the cursor on a blank line in the Class Editor and enter a query declaration such as:

```objectscript
Class MyApp.Person Extends %Persistent
{
Property Name As %String;
/// This query provides a list of persons ordered by Name.
Query ByName(ByVal name As %String) As %SQLQuery(CONTAINID = 1)
{
    SELECT ID,Name FROM Person
    WHERE (Name %STARTSWITH :name)
    ORDER BY Name
}
}
```

Alternatively, you can copy and paste an existing query declaration and then edit it.

<a id="GSTUDIO_query_wizard"></a>

### 7.1 New Query Wizard

You can use the New Query wizard to add a new query to a class definition. You can open the New Query wizard by selecting **Class > Add > Query**. Alternatively, right-click the Class Inspector and select **Add > New Query**. You can also click

the **New Query** button   in the toolbar.

Select **Finish** at any time; default values are provided for any information you have not specified.

<a id="GSTUDIO_name_implement_descrip"></a>

#### 7.1.1 Name, Implementation, and Description Page

The New Query wizard prompts you for the following information (you can later modify any of these values):

**Query Name**

(required) Name of the new query. This name must be a valid query name and must not conflict with the name of a previously defined query.

See [Rules and Guidelines for Identifiers](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=RCOS_appx_identifiers).

**Implementation**

(required) You must specify if this query is based on an SQL statement (which the wizard generates for you) or on user-written code (in which case you have to provide the code for the query implementation).

**Description**

(optional) Description of the new query. This description is used when the class documentation is displayed in the online class library documentation.

A description may include HTML formatting tags. See [Creating Class Documentation](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_classdoc) in *Defining and Using* *Classes*.

<a id="GSTUDIO_input_param"></a>

#### 7.1.2 Input Parameters Page

A query may take zero or more input parameters (arguments).

You can specify the names, types, and default values for these parameters. The arguments are displayed in order in a table.

You can add a new item to the argument list using the **Add** icon   located on the side of the table. This displays a popup

dialog allowing you to specify the name of the argument, its type, its optional default value. Using up,  , and down arrows,

, you can rearrange the order of items in the list.

<a id="GSTUDIO_columns_page"></a>

#### 7.1.3 Columns Page

For an SQL-based query, you must specify the object properties (columns) that you want included in the result set (this is the SELECT clause of the generated SQL query).

To add a column to the query, select an item from the left-hand list of available properties and move it to the right-hand list using the **>** (Move To) button. You can also move the properties by double-clicking them.

<a id="GSTUDIO_cond_page"></a>

#### 7.1.4 Conditions Page

For an SQL-based query, you can specify conditions to restrict the result set (the SQL WHERE clause of the generated SQL query).

You can build a set of conditions by selecting values from the set of combo boxes. The expression box can contain an expression (such as a literal value) or a query argument (as an SQL host variable with a prepended : colon character).

<a id="GSTUDIO_orderbypage"></a>

#### 7.1.5 Order By Page

For an SQL-based query, you can specify any columns you want to use to sort the result set (the SQL ORDER BY clause of the generated SQL query).

<a id="GSTUDIO_row_spec"></a>

#### 7.1.6 Row Specification Page

For a user-written query, you must specify the names and types of the columns that are to be returned by the query.

The wizard does not prompt for this information for SQL-based queries as the class compiler can determine it by examining the SQL query.

<a id="GSTUDIO_results_run_newquery"></a>

#### 7.1.7 Results of Running the New Query Wizard

After you run the New Query wizard, the Class Editor window is updated to include the new query definition. For example:

```objectscript
/// This is a Person class
class MyApp.Person extends %Persistent
{
Query ByName(ByVal name As %String) As %SQLQuery(CONTAINID = 1)
{
    SELECT ID,Name FROM Person
    WHERE (Name %STARTSWITH :name)
    ORDER BY Name
}
}
```

If you want to make further modifications to this query you can do this using either the Class Editor or the Class Inspector.

If you specified a user-written query, the Class Editor contains both the new query definition as well as skeletons of the query methods you are expected to implement. For example:

```objectscript
Class MyApp.Person Extends %Persistent
{
// ...
ClassMethod MyQueryClose(
        ByRef qHandle As %Binary
        ) As %Status [ PlaceAfter = MyQueryExecute ]
{
    Quit $$$OK
}
ClassMethod MyQueryExecute(
        ByRef qHandle As %Binary,
        ByVal aaa As %Library.String
        ) As %Status
{
     Quit $$$OK
}
```

```objectscript
ClassMethod MyQueryFetch(
        ByRef qHandle As %Binary,
        ByRef Row As %List,
        ByRef AtEnd As %Integer = 0
        ) As %Status [ PlaceAfter = MyQueryExecute ]
{
    Quit $$$OK
}
Query MyQuery(
        ByVal aaa As %Library.String
        ) As %Query(ROWSPEC = "C1,C2")
{
}
}
```

<a id="GSTUDIO_Indices"></a>

## 8 Adding Indexes to a Class

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

This topic discusses how to add and edit index definitions to a persistent class definition.

An index definition instructs the InterSystems IRIS® class compiler to create an index for one or more properties. Indexes are typically used to make SQL queries more efficient. See [Defining and Building Indexes](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GSQLOPT_indexes) in the *SQL Optimization Guide*.

You can add an index to a class definition in two ways:

- Editing the class definition using the Class Editor.
- Using the New Index wizard

To add an index using the Class Editor, position the cursor on a blank line in the Class Editor and enter an index declaration:

```objectscript
Index NameIndex On Name;
```

Alternatively, copy and paste an existing index declaration and then edit it.

For details, see [Index Definitions](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=ROBJ_classdef_index) in the *Class Definition Reference*.

<a id="GSTUDIO_index_wizard"></a>

### 8.1 New Index Wizard

You can invoke the New Index wizard using the **Class > Add > Index**. Alternatively, right-click the Class Inspector and

select **Add > New Index**. You can also click the **New Index** button   from the toolbar.

The New Index wizard prompts you for information. If you click **Finish** before completing all of the wizard screens, default values are set for any information you did not provide.

<a id="GSTUDIO_name_descrip_page"></a>

#### 8.1.1 Name and Description Page

The New Index wizard prompts you for the following information (you can later modify any of these values):

**Index Name**

(required) Name of the new index. This name must be a valid index name and must not conflict with the name of a previously defined index.

See [Rules and Guidelines for Identifiers](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=RCOS_appx_identifiers).

**Description**

(optional) Description of the new index. This description is used when the class' documentation is displayed in the online class library documentation.

A description may include HTML formatting tags. See [Creating Class Documentation](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_classdoc) in *Defining and Using* *Classes*.

<a id="GSTUDIO_index_type"></a>

#### 8.1.2 Index Type Page

InterSystems IRIS supports the following types of indexes.

**Normal Index**

A normal index is used for indexing on property values. You can further qualify a normal index by selecting one of the following:

| Parameter | Description |
| --- | --- |
| Unique Index | The set of properties associated with this index must have a combined value<br>that is unique in the extent of objects of this class. |
| IDKEY | The set of properties associated with this index are used to create the Object<br>ID value used to store instances of this class in the database.You cannot<br>modify the values of properties that are part of an IDKEY definition once an<br>object has been saved. IDKEY implies that the property or properties are<br>unique (as with a Unique Index). |
| SQL Primary Key | The set of properties associated with this index is reported as the SQL Primary<br>Key for the SQL table projected for this class. This implies that the property<br>or properties are unique (as with a Unique Index). |

**Extent Index**

An extent index is used to keep track of which objects belong to a specific class in a multiclass extent of objects. It differs from a normal index in that you cannot specify additional characteristics for it.

You can also select how the index is physically implemented in the database:

**Standard Index**

This index is a traditional cross-index on the specified property or properties.

**Bitmap Index**

A bitmap index uses a compressed representation of a set of object ID values that correspond to a given indexed value. See [Bitmap Indexes](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GSQLOPT_indexes_bitmap) in *InterSystems SQL Optimization Guide* for more information.

**Bitslice Index**

A bitslice index is a specialized form of index that enables very fast evaluation of certain expressions, such as sums and range conditions. See [Bitslice Indexes](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GSQLOPT_indexes_bitslice) in *InterSystems SQL Optimization Guide* for more information.

<a id="GSTUDIO_index_props"></a>

#### 8.1.3 Index Properties Page

On the Index Properties page, you can enter a list of one or more properties on which the index is based. For each property you can override the default collation function used to transform values stored in the index as well as any parameters for the collation function.

> [!IMPORTANT]
> There must not be a sequential pair of vertical bars (||) within the values of any property used by an IDKEY index, unless that property is a valid reference to an instance of a persistent class. This restriction is imposed by the way in which the InterSystems IRIS SQL mechanism works. The use of || in IDKey properties can result in unpredictable behavior.

<a id="GSTUDIO_index_data"></a>

#### 8.1.4 Index Data Page

On the Index Data page, elect to store a copy of the data for any properties in the index.

You cannot store copies of data values with a bitmap index.

<a id="GSTUDIO_results_new_index"></a>

#### 8.1.5 Results of Running the New Index Wizard

After running the New Index wizard, the Class Editor is updated to include the new index definition. For example:

```objectscript
/// This is a Person class
class MyApp.Person extends %Persistent
{
Property Name As %String;
Index NameIndex On Name;
}
```

You can edit the index definition with either the Class Editor or the Class Inspector.

<a id="GSTUDIO_populating_index"></a>

### 8.2 Populating an Index

After you add an index definition to a class and compile, you can populate the index (place data into it) by using **Rebuild** **Indexes**, found in the Management Portal. For more information, see [Building Indexes](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GSQLOPT_indexes_build) in the *InterSystems SQL Optimization* *Guide*.

Studio does not automatically index existing data.

<a id="GSTUDIO_Projections"></a>

## 9 Adding Projections to a Class

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

This topic discusses how to add projection definitions in a class definition.

A projection definition instructs the InterSystems IRIS® class compiler to perform specified operations when a class definition is compiled or removed. A projection defines the name of a projection class (derived from the `%Projection.AbstractProjection` class) that implements methods that are called when either of the following is true:

- The compilation of a class is complete.
- A class definition is removed either because it is being deleted or because the class is about to be recompiled.

A class can contain any number of projection definitions. The actions for all of them are invoked when the class is compiled (the order in which they are invoked is not defined).

InterSystems IRIS includes predefined projection classes that generate client code that allows access to a class from Java, MV, and so on.

<a id="GENSYM__10"></a>

**Table 9–1: Projection Classes**

| Class | Description |
| --- | --- |
| %Projection.Java | Generates a Java client class to enable access to the class from Java. |
| %Projection.Monitor | Registers this class as a routine that works with Log Monitor. Metadata<br>is written to Monitor.Application, Monitor.Alert, Monitor.Item and<br>Monitor.ItemGroup. A new persistent class is created called<br>Monitor.Sample. |
| %Projection.MV | Generates an MV class that enables access to the class from MV. |
| %Projection.StudioDocument | Registers this class as a routine that works with Studio. |
| %Studio.Extension.Projection | Projects the XData 'menu' block to the menu table. |

You can also create your own projection classes and use them from Studio as you would any built-in projection class.

You can add a new projection to a class definition in two ways:

- Editing the class definition using the Class Editor.
- Using the New Projection wizard

To add a projection using the Class Editor, position the cursor at a blank line and enter a projection declaration.

Alternatively, you can copy and paste an existing projection declaration and then edit it.

For details, see [Projection Definitions](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=ROBJ_classdef_projection) in the *Class Definition Reference*.

<a id="GSTUDIO_projection_wizard"></a>

### 9.1 New Projection Wizard

You can invoke the New Projection wizard by selecting **Class > Add > Projection**. Alternatively right-click in the Class Inspector and select **Add > New Projection**.

The New Projection wizard displays pages prompting you for information about the new projection. You can click **Finish** before completing all of the wizard pages; in this case, default values are provided for any information you have not specified.

<a id="GSTUDIO_namedescript"></a>

#### 9.1.1 Name and Description Page

The New Projection wizard prompts you for the following information (you can later modify any of these values):

**Projection Name**

(required) Name of the new projection. This name must be a valid projection name and must not conflict with the name of a previously defined projection.

See [Rules and Guidelines for Identifiers](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=RCOS_appx_identifiers).

**Description**

(optional) Description of the new projection.

<a id="GSTUDIO_projection_type"></a>

#### 9.1.2 Projection Type Page

The projection type determines what actions happen when your class definition is compiled or removed. You can select what kind of projection you would like to define.

**Projection Type**

Name of a projection class whose methods are executed when a class definition is compiled or removed.

**Projection Parameters**

A set of name-value pairs that control the behavior of the projection class. The list of available parameter names is determined by the selected projection class.

<a id="GSTUDIO_results_project"></a>

#### 9.1.3 Results of Running the New Projection Wizard

When you finish running the New Projection wizard, the Class Editor window is updated to include the new projection definition. For example:

```objectscript
/// This is a Person class
class MyApp.Person extends %Persistent
{
Property Name As %String;
Projection JavaClient As %Projection.Java;
}
```

To edit this projection definition, use either the Class Editor or the Class Inspector.

<a id="GSTUDIO_XData"></a>

## 10 Adding XData Blocks to a Class

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

An XData block is a block of XML code that you can add to your class definition.

You can add an XData block to a class definition in two ways:

- Editing the class definition using the Class Editor.
- Using the XData wizard

To add an XData block using the Class Editor, position the cursor at a blank line and enter an XData declaration such as:

```
XData ProductionDefinition
    {
    <Production>
    <ActorPoolSize2/ActorPoolSize>
    </Production>
    }
```

Alternatively, you can copy and paste an existing XData block and then edit it.

<a id="GSTUDIO_newxdata"></a>

### 10.1 New XData Wizard

You can invoke the New XData wizard using the **Class > Add > XData**.

The New XData wizard displays a single page prompting you for a name for the XData block and a description. To end, select **Finish**. Add XML code into the Class Editor window to complete the XData block.

The New XData wizard prompts you for the following information (you can later modify any of these values):

**XData Name**

(required) Name of the new XData. This name must be a valid name and must not conflict with the name of a previously defined XData.

See [Rules and Guidelines for Identifiers](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=RCOS_appx_identifiers).

**Description**

(optional) Description of the new XData.

For details, see [XData Definitions](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=ROBJ_classdef_xdata) in the *Class Definition Reference*.

<a id="GSTUDIO_SQL"></a>

## 11 Adding SQL Triggers and Foreign Keys to a Class

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

Every persistent InterSystems IRIS® class is automatically projected as an SQL table. This topic discusses how you can use Studio with those parts of a class definition that control its SQL behavior.

Also see [Using Triggers](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GSQL_triggers) and [Using Foreign Keys](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GSQL_foreignkeys). For details, see [Trigger Definitions](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=ROBJ_classdef_trigger) and [Foreign Key Definitions](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=ROBJ_classdef_foreignkey) in the *Class Definition Reference*.

<a id="GSTUDIO_sqlaliases"></a>

### 11.1 SQL Aliases

You can give classes as well as most class members an alternate name for use by SQL. This is useful because:

- There is a long list of SQL reserved words that cannot be used as identifiers.
- InterSystems IRIS does not support the underscore character in class or class member names.

To specify an SQL table name for a class, view the Class information in the Class Inspector and edit the value for the `SqlTableName` keyword.

To specify an SQL name for a class member, select the desired property in the Class Inspector and edit the value for its appropriate SQL name keyword (such as `SqlFieldName` for properties and `SqlName` for indexes).

<a id="GSTUDIO_sqlstored_procedures"></a>

### 11.2 SQL Stored Procedures

An SQL stored procedure is an InterSystems IRIS method or class query than can be invoked from an ODBC or JDBC client as a stored procedure.

InterSystems IRIS supports two styles of SQL stored procedure:

- Procedures based on class queries.
- Procedure based on class methods and that do not return a result set.

<a id="GSTUDIO_query-based"></a>

#### 11.2.1 Query-Based Stored Procedure

To create an SQL stored procedure that returns a result set, add a query definition to a class definition and then set the query's `SqlProc` keyword to true. Do this as follows:

1. Select **Class > Add > Query** to open the New Query Wizard.
2. Complete the wizard to add a new query to the class definition.
3. Using the Class Inspector, set the value of the query definition keyword `SqlProc` to `True`.

You should end up with something similar to:

```objectscript
Class Employee Extends %Persistent
{
/// A class query listing employees by name.
Query ListEmployees() As %SQLQuery(CONTAINID = "1") [SqlProc]
{
    SELECT ID,Name
    FROM Employee
    ORDER BY Name
}
}
```

You can invoke this stored procedure from an ODBC or JDBC client using a **CALL** statement:

```
CALL Employee_ListEmployees()
```

Following this call, the ODBC or JDBC application can fetch the contents of the result set returned by the class query.

Note that you can use this same technique with query definitions that are based on custom-written code; you are not limited to defining stored procedures solely based on SQL statements.

<a id="GSTUDIO_SQL_storedproc"></a>

#### 11.2.2 Creating Method-Based Stored Procedure

To create an SQL stored procedure that does not return a result set, add a class method to a class definition and then set the method's keyword `SqlProc` to `True`. Do this as follows:

1. Create a class method in a class definition using the New Method wizard.
2. Using the Class Inspector, set the value of method's keyword `SqlProc` to `True`.

You should end up with something similar to:

```objectscript
Class Employee Extends %Persistent
{
  ClassMethod Authenticate(
        ctx As %SQLProcContext,
        name As %String,
        ByRef approval As %Integer
        ) [SqlProc]
  {
    // ...
    Quit
  }
}
```

Note that the first argument of a method used as an SQL stored procedure is an instance of a `%SQLProcContext` object. For more information, see [Defining and Using Stored Procedures](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GSQL_procedures).

You can invoke this stored procedure from an ODBC client using a **CALL** statement:

```
CALL Employee_Authenticate('Elvis')
```

To invoke this stored procedure from a JDBC client, you can use the following code:

```
prepareCall("{? = call Employee_Authenticate(?)}")
```

<a id="GSTUDIO_addsql_triggers"></a>

### 11.3 Adding SQL Triggers to a Class

An SQL trigger is code that is fired by the SQL Engine in response to certain events.

Note that SQL triggers are not fired during object persistence (unless you are using `%Storage.SQL` storage class).

You can add an SQL trigger to a class definition in two ways:

- Editing the class definition using the Class Editor.
- Using the New SQL Trigger wizard

To add an SQL trigger using the Class Editor, position the cursor on a blank line in the Class Editor and enter a trigger declaration such as:

```objectscript
Class MyApp.Company Extends %Persistent
{
/// This trigger updates the Log table for every insert
Trigger LogEvent [ Event = INSERT ]
{
    // ...
}
}
```

<a id="GSTUDIO_trigger_wizard"></a>

#### 11.3.1 New SQL Trigger Wizard

You can use the New Trigger wizard to create a new SQL trigger. You can open the New SQL Trigger wizard using **Class** **> Add > SQL Trigger**. Alternatively, right-click in the Class Inspector and select **Add > New SQL Trigger** .

The New SQL Trigger wizard prompts you for information. Select **Finish** at any time (default values are provided for any information you have not specified).

**11.3.1.1 Name and Description Page**

The New SQL Trigger wizard prompts you for the following information (you can later modify any of these values):

**Trigger Name**

(required) Name of the trigger. This name must be a valid trigger name and must not conflict with the name of a previously defined trigger.

See [Rules and Guidelines for Identifiers](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=RCOS_appx_identifiers).

**Description**

(optional) Description of the new trigger. This description is used when the class' documentation is displayed in the online class library documentation.

**11.3.1.2 Trigger Event Page**

The New SQL Trigger wizard asks you to indicate when you want the new trigger to be fired by specifying the event and time for the trigger.

**Event Type**

This specifies which SQL event fires the trigger. The choices are `Insert` (when a new row is inserted), `Update` (when a row is updated), or `Delete` (when a row is deleted).

**Event Time**

This specifies when the trigger is fired. The choices are `Before` or `After` the event occurs.

**11.3.1.3 Trigger Code**

The New SQL Trigger wizard lets you enter the source code for the trigger if you want.

**11.3.1.4 Results of Running the New SQL Trigger Wizard**

After you finish using the New SQL Trigger wizard, the Class Editor is updated to include text for the new trigger definition.

You can edit the trigger using either the Class Editor or the Class Inspector.

<a id="GSTUDIO_SQL_fkey"></a>

### 11.4 Adding New SQL Foreign Keys to a Class

An SQL foreign key defines an integrity constraint between one or more fields in a table and a key (unique index) in another table.

Object applications typically do not use foreign keys; they instead use relationships, which offer better object-based navigation. Relationships automatically impose integrity constraints (for both SQL and object access) that are equivalent to manually defining foreign key definitions.

Typically you use foreign key definitions in applications that are originally purely relational in nature.

You can add an SQL foreign key to a class definition in two ways:

- Editing the class definition using the Class Editor.
- Using the New SQL Foreign Key wizard

To add an SQL foreign key using the Class Editor, position the cursor on a blank line in the Class Editor and enter a foreign key declaration such as:

```objectscript
Class MyApp.Company Extends %Persistent
{
Property State As %String;
ForeignKey StateFKey(State) References StateTable(StateKey);
}
```

<a id="GSTUDIO_fkey_wizard"></a>

#### 11.4.1 New SQL Foreign Key Wizard

Open the New SQL Foreign Key wizard using the **Class > Add > Foreign Key**. Alternatively, you can right-click the Class

Inspector and select **Add > New Foreign Key**. You can also click the **New Foreign Key** button   from the toolbar.

The New SQL Foreign Key wizard prompts you for information. When you have filled in the required information, select **Finish** (default values are provided for any information you have not specified).

**11.4.1.1 Name and Description Page**

The New SQL Foreign Key wizard prompts you for the following information (you can later modify any of these values):

**Foreign Key Name**

(required) Name of the foreign key. This name must be a valid foreign key name and must not conflict with the name of previously defined foreign key.

See [Rules and Guidelines for Identifiers](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=RCOS_appx_identifiers).

**Description**

(optional) Description of the new foreign key. This description is used when the class' documentation is displayed in the online class library documentation.

A description may include HTML formatting tags. See [Creating Class Documentation](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_classdoc) in *Defining and Using* *Classes*.

**11.4.1.2 Attributes Page**

The second page of the wizard asks you to select one or more properties of the class that you want constrained by the foreign key.

**11.4.1.3 Key Construction Page**

The third page of the wizard asks you to select both the class and a key (unique index) in that class that specify the values used to constrain the foreign key properties.

**11.4.1.4 Results of Running the New SQL Foreign Key Wizard**

After running the New SQL Foreign Key wizard, the Class Editor is updated to include the new foreign key definition.

You can make changes to this foreign key using either the Class Editor or the Class Inspector.

<a id="GSTUDIO_Storage"></a>

## 12 Adding Storage Definitions to a Class

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

The physical storage used by a persistent or serial class is specified by means of a *storage definition*. You can use Studio to view and edit such storage definitions.

> [!NOTE]
> Storage definitions are a fairly advanced feature of InterSystems IRIS® objects. In most cases, you do not need

to work with storage definitions; the InterSystems IRIS class compiler automatically creates and manages storage definitions for persistent objects.

If you use storage definitions, you typically work with them in the following cases:

- You need detailed control over the storage used by a persistent object, perhaps for performance tuning.
- You are mapping an object definition on top of a preexisting data structure.

A class can have any number of storage definitions, though only one can be used at one time. A new class does not have a storage definition until either you save and compile the class or you explicitly add one to the class. You can add a new storage definition to a class using **Class > Add > Storage**.

> [!NOTE]
> Compiling a class automatically generates its storage definition. Only persistent and serial classes have storage definitions.

Within Studio, you can view and edit the storage definitions for a class in two different ways:

- *Visually* using the Storage Inspector in the Class Inspector window: select `Storage` in the Class Inspector and select the desired storage definition.
- *Textually* using the Class Editor; the storage definition is in the body of the class definition.

These techniques are described in the following sections.

<a id="GSTUDIO_add_storagedefs"></a>

### 12.1 Adding Storage Definitions to a Class

You can add a new storage definition to a class definition in two ways:

- Adding a storage definition to the class definition using the Class Editor and **Class > Add > Storage**.
- Using the New Storage wizard.

<a id="GSTUDIO_storage_wizard"></a>

#### 12.1.1 Using the New Storage Wizard

You can use the New Storage wizard to add a new storage definition to a class definition. You can start the New Storage wizard using **Class > Add > Storage**. Alternatively, right-click in the Class Inspector and select **Add > New Storage** . You

can also click the **New Storage** button   from the toolbar.

The New Storage wizard prompts you for information. Select **Finish** at any time (in this case, default values are provided for any information you have not specified).

**12.1.1.1 Name,Type, Description Page**

The New Storage wizard prompts you for the following information (you can later modify any of these values):

**Storage Name**

(required) Name of the new storage definition. This name must be a valid class member name and must not conflict with the name of a previously defined storage definition.

See [Rules and Guidelines for Identifiers](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=RCOS_appx_identifiers).

**Storage Type**

(required) Type of storage used by this storage definition. The type specifies which storage class is responsible for implementing the storage interface for this class. The choices are:

- Storage — this storage definition is based on the `%Storage.Persistent` class. This is the default storage type used for new persistent classes.
- SQL Storage — this storage definition is based on the `%Storage.SQL` class. This storage type uses SQL statements to perform storage operations. This storage type is used for mapping objects to existing data structures or to communicate with remote RDBMS via the InterSystems SQL Gateway.
- Custom Storage — this storage definition is based on a user-defined storage class.

**Description**

  (optional) Description of the new storage definition.

  A description may include HTML formatting tags. See [Creating Class Documentation](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GOBJ_classdoc) in *Defining and Using* *Classes*.

**12.1.1.2 Global Characteristics of a %Storage.Persistent Definition Page**

For a `%Storage.Persistent` storage definition, the New Storage wizard lets you specify some characteristics of the globals (persistent multidimensional arrays) used to store the data and indexes for the persistent class. These characteristics include:

**DataLocation**

Name of the global as well as any leading subscripts used to store instances of the persistent class. For example, to specify that data should be stored in the global *^data*, enter `^data` in this field. To specify that data should be stored in the global subnode *^data("main")*, enter `^data("main")`.

**IndexLocation**

Name of the global as well as any leading subscripts used to store index entries for the persistent class. By default, indexes are stored in the Index Reference global with an additional subscript based on the Index name. You can override this on an index-by-index basis.

**IdLocation**

Name of the global as well as any leading subscripts used to contain the default object ID counter. The object ID counter is used to maintain the ID number of the next object instance of this type.

<a id="GSTUDIO_use_classinspec_stordefs"></a>

### 12.2 Using the Class Inspector with Storage Definitions

You can use the Class Inspector to visually view and edit a class' storage definition. The Class Inspector displays a list of storage definitions in the same way that it displays methods or properties.

To view an existing storage definition in the Class Inspector:

1. Select the Class Inspector.
2. Select `Storage` in the Inspector's Member list pull-down.
3. Double-click a storage definition.

At this point, the Class Inspector displays storage keywords along with their values.

Several of the storage keywords warrant special attention:

**Data Nodes**

Represents the set of data mappings used by the `%Storage.Persistent` storage class. The Data Nodes editor, which you can invoke by double-clicking on the `Data Nodes` keyword, allows you to view and edit the set of data node specifications for the storage definition: that is, you can directly specify how your class' properties are stored in global nodes.

**SQL Storage Map**

Represents the set of data mappings used by the `%Storage.SQL` storage class. The SQL Storage Map editor, which you can invoke by double-clicking the `SQL Storage Map` keyword, allows you to view and edit the set of mappings used to map object properties to existing data structures.

<a id="GSTUDIO_use_classedit_stordefs"></a>

### 12.3 Using the Class Editor with Storage Definitions

You can use the Class Editor to view and edit a class' storage definition. You can toggle the display of a class storage definitions using **View > Expand Code**.

A storage definition is displayed as an in-line XML island in the body of the class definition using the same XML elements that are used in the external, XML-representation of a class definition.

For example, suppose you have a simple persistent `MyApp.Person` class:

```objectscript
/// A simple persistent class
Class User.Person Extends %Persistent
{
Property Name As %String;
Property City As %String;
}
```

After compiling this class (to ensure that the class compiler has created a storage definition for it), display its storage definition using the **View > Expand Code** (or select plus icon next to the top line of the block). This results in following display in the Class Editor:

```objectscript
/// A simple persistent class
Class User.Person Extends %Persistent
{
Property Name As %String;
Property City As %String;
Storage Default
{
<Data name="PersonDefaultData">
    <Value name="1">
        <Value>%%CLASSNAME</Value>
    </Value>
    <Value name="2">
        <Value>Name</Value>
    </Value>
    <Value name="3">
        <Value>City</Value>
    </Value>
</Data>
<DataLocation>^User.PersonD</DataLocation>
<DefaultData>PersonDefaultData</DefaultData>
<IdLocation>^User.PersonD</IdLocation>
<IndexLocation>^User.PersonI</IndexLocation>
<StreamLocation>^User.PersonS</StreamLocation>
<Type>%Storage.Persistent</Type>
}
}
```

The XML storage definition includes all the defined storage keywords and their corresponding values represented as XML elements.

You can directly edit this definition in the Class Editor as you would any other part of the class definition. If you enter invalid XML syntax, the editor colors it as an error.

The storage definition can be useful in cases where you need to do simple or repetitive modifications.

For example, suppose you want to change the name of a property `City` to `HomeCity`, while preserving the physical storage layout (that is, you want the new property name to access the values stored with the old name). You can do this using the Class Editor as follows:

1. Load the class definition into a Studio Class Editor window and display its storage.
2. Use the Editor's **Replace** command to replace all occurrences of the property `City` with `HomeCity`. You must be careful to only change those occurrences of `City` that represent the property name (such as in the property definition, method code, descriptions, and in the body of the storage definition); do not replace the values of any class definition keywords.
3. Save and recompile the class definition.

<a id="GSTUDIO_Routines"></a>

## 13 Working with Routines and Include Files

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

A routine is the unit of execution in an InterSystems IRIS® server; all application logic running on an InterSystems IRIS server is executed by invoking routines and entry points in routines. Routines are executed in a virtual machine that is built into the InterSystems IRIS server environment. Routines are portable to all platforms supported by InterSystems IRIS and automatically shareable across an InterSystems IRIS environment.

Include files (`.inc` files) contain macro definitions (or other include files) and can be included in `.mac` routines or class definitions. For more information on macros, see [Using Macros](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCOS_macros).

<a id="GSTUDIO_routine_editor"></a>

### 13.1 Routine Editor

Using the Routine Editor, you can directly create and edit the source for routines or include files. The Routine Editor uses syntax coloring and indicates syntax errors with a wavy red line.

When class definitions are compiled, the class compiler generates a set of routines containing the implementation for the class. If you want to view and edit this generated source code, you must specify that the compiler should keep a copy of the generated code. To keep a copy of the generated code:

1. Select **Tools > Options**.
2. Navigate to **Compiler > Flags & Optimization** in the left-hand pane.
3. Select **Keep Generated Source Code**.

<a id="GSTUDIO_routine_source_formats"></a>

### 13.2 Routine Source Formats

There are several kinds of routine source formats (files) in InterSystems IRIS. The Routine Editor provides syntax coloring and checking for each of these formats. The formats include:

- MAC - Macro source files with a `.mac` extension, processed by the InterSystems IRIS macro preprocessor to resolve macros, embedded SQL statements, and embedded HTML, which results in an `.int` file.
- INT - Intermediate source files, which are compiled directly into executable InterSystems IRIS object (OBJ) code.
- INC - Include files. Not routines per se, `.inc` files contain macro definitions that can be included by `.mac` routines.

By default, when you create a new ObjectScript routine, it is saved as a `.mac` routine. Select **File > Save As** to save this as a different type of routine (changing the extension from `.mac` to `.inc` for example).

Select **View > View Other** to display `.int` code corresponding to a given `.mac` file and vice versa.

<a id="GSTUDIO_create_new_routine"></a>

### 13.3 Creating a New Routine or Include File

To create a new routine or include file, select **File > New**. A dialog displays the templates you can choose from. For an include file, select ObjectScript. This opens a new Routine Editor window with a default name, such as `Untitled`. You can save this with a different name with **File > Save As**.

<a id="GSTUDIO_open_exist_routine"></a>

### 13.4 Opening an Existing Routine or Include File

Open an existing routine with **File > Open** . In the drop-down list of **Files of Type** , select the file extension of interest (such as `.mac`, `.int`, or **All Files**) and select a routine.

When you attempt to open a previously saved routine or include file, the **Open** dialog uses wildcard matching (using the * (asterisk to match any number of any character) and ? (question mark to match a single character) to display a list of available routines or include files. The routine type - BAS, MAC, INT, or INC - is used as a file extension for purposes of wildcard matching.

<a id="GSTUDIO_routine_template"></a>

### 13.5 Routine Template File

When you create a new routine in Studio, it opens a new Routine Editor window. If a Routine template file exists, it is copied into the new file. To create a Routine template file, create a file with the contents that you want in your template. Save the file as `Default.mac` in the same directory as the Studio executable file (`CStudio.exe`).

<a id="GSTUDIO_save_compile_routines"></a>

### 13.6 Saving, Compiling, and Deleting Routines

You can save routines to the database by selecting **File > Save** or **File > Save As**. By default, saving a routine does not cause it to be compiled. To change this behavior so the routine is compiled every time it is saved:

1. Select **Tools > Options**.
2. Navigate to **Compiler > Behavior** in the left-hand pane.
3. Select **Compile Routine on Save**.

To compile a routine directly, select **Build > Compile** (which also causes it to be saved).

To delete a routine, in a Workspace window, highlight the routine and select **Edit > Delete**. The routine and any generated files are deleted.

<a id="GSTUDIO_backup"></a>

### 13.7 Save Automatically Backs Up Routines and Include Files

When you save an existing routine (or include file), Studio automatically creates a backup file. It automatically saves up to five backup files, naming them with a `;#` (semicolon number) suffix. For example, a file named `setup.MAC` which has been saved six times has five backup files named:

```
setup.MAC;1
setup.MAC;2
setup.MAC;3
setup.MAC;4
setup.MAC;5
```

Specifically, files with the following extensions are automatically backed up: `.BAS`, `.INC`, `.INT`, `.MAC`, `.OBJ`, `.MVB`, `.MVI`, `.CSP`

To see what backup files exist, use a semi-colon in the search field of the **File > Open** option. You can use the following syntax examples:

| Syntax | Results |
| --- | --- |
| *.*;* | Displays all backup files in this folder. |
| *.mac;* | Displays all backup files with a .MAC extension. |
| setup.*;* | Displays all backup files named setup. |

> [!NOTE]
> You can use this syntax to find backup files when you are opening routine and include files from the Management Portal. To open backup files from the Management Portal:

1. Select Management Portal from the InterSystems IRIS launcher.
2. Select **System Explorer > Routines**.
3. Click **Go**.
4. Enter the backup file syntax in the **Routines and Include Files** search box in the left-hand pane.

<a id="GSTUDIO_Debugger"></a>

## 14 Using the Studio Debugger

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

The Studio debugger lets you step through the execution of programs running on an InterSystems IRIS® server. Programs that can be debugged include INT files, BAS files, MAC files, methods within CLS files, server-side methods invoked from Java, or server-hosted applications. To step through, or set breakpoints within classes, open the corresponding INT or BAS file and use the debugging commands in it. Before you can view INT source code files, you must:

1. Select **Tools > Options**.
2. Navigate to **Compiler > Flags & Optimization** in the left-hand pane.
3. Select **Keep Generated Source Code**.

You can connect the debugger to a target process in one of the following ways:

- Select **Debug > Attach** and choose a running process on an InterSystems IRIS server. To attach to a running process, you must have one of the following:
  - The `%ALL` role
  - A role with the `Use` privilege for the `%System_Attach` resource
  - The same *$USERNAME* as the process you are trying to debug
- Define a debug target (name of program or routine to debug) for the current project using **Project > Settings > Debugging** **> Debug Target** (or **Debug > Debug Target**). Then select **Debug > Go** to start the target program and connect to its server process.

> [!NOTE]
> Sometimes using command-line debugging with the **zbreak** command can give you better control. For more information on **zbreak**, see [Command-Line Routine Debugging](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCOS_debug) in *Using ObjectScript*.

<a id="GSTUDIO_sample_debug"></a>

### 14.1 Sample Debugging Session: Debugging a Routine

The following example demonstrates how to debug a routine.

1. Start Studio and select **File > New Project** to create a new project called **Project1**.
2. Create a new routine by selecting **File > New > General tab > ObjectScript Routine**.
3. Enter code for this routine:

  ```objectscript
  MyTest ; MyTest.MAC
  Main() PUBLIC {
      Set a = 10
      For i = 1:1:10 {
          Set b = i
               Write b," "
      }
  }
  ```

4. Save and compile the new routine as `MyTest.MAC` using **File > Save As**.
5. Define a debug target for the project by selecting the **Debug > Debug Target** tab, selecting **Class Method or Routine**, and entering the name of the entry point in your new routine, `Main^MyTest`.
6. Set a breakpoint in the routine: Position the cursor anywhere on the line `Set a = 10` and press **F9**, the Toggle

  Breakpoint key. A breakpoint indicator appears in the left margin,  .

7. Select **Debug > Go** to begin debugging. When the debugger stops at your breakpoint, the next command to be executed is outlined with a yellow box. The INT file opens in a new window. If the INT file does not open, make sure you have enabled the **Keep Generated Source Code** option. (Select **Tools > Options**, click **Compiler > Flags & Optimization** in the left-hand pane, and select **Keep generated source code**.)
8. Enter `b` and `a` in the Watch window (**View > Watch**) so that you can watch the values.
9. Step through execution of the program by repeatedly selecting **Debug > Step Into** (F11) and notice the `b` value change.

You can stop debugging by stepping to the end of the program or by selecting **Debug > Stop**.

> **Figure 5** — image omitted (see PDF page 72)

<a id="GSTUDIO_debug_settings"></a>

### 14.2 Debugger Settings for the Current Project

Some debug settings are defined and stored in the current project. These include:

- Debug target
- Breakpoints
- Watchpoints

<a id="GSTUDIO_Debugger_S3_DebugTarget"></a>

#### 14.2.1 Debug Target

A debug target tells Studio what process you want to debug.

To specify a debug target for a project, select **Project > Settings > Debugging > Debug Target** or select **Debug > Debug Target**. Choose one of the following, which is started when you select **Debug > Go**. You can also set a debug target by placing the cursor next to an item in a editor window, right-clicking, and selecting **Set xxxx as debug target**.

**Class Method or Routine**

The routine (and tag), class, or method that you want to debug when **Debug > Go** is executed. For example, enter `Test^MyRoutine()` to begin execution at the tag `Test` in the routine `MyRoutine`. Or enter the name of a class method to execute, such as `##class(MyApp.Person).Test(1)`.

**CSP Page (URL, CSP or class)**

The CSP page to be accessed when you invoke **Debug > Go**. The debugger connects to the InterSystems server process that is servicing the CSP page's HTTP request. Use this option for debugging CSP applications, for example, to step through the code for the `Test.csp` page, enter `/csp/user/Test.csp` as a debug target. Using CSP files with InterSystems IRIS is not recommended.

<a id="GSTUDIO_breakpoints"></a>

#### 14.2.2 Breakpoints

When you start debugging a project’s debug target (with **Debug > Go**), the breakpoints defined by the project are set in the target process.

The quickest way to set and remove a breakpoint is to place the cursor on the line of code and press **F9** to toggle the breakpoint on and off. You can also place the cursor at the breakpoint location and select **Debug > Breakpoints > Toggle** **Breakpoint**. To view breakpoints and set breakpoints with conditions, select **Debug > Breakpoints > View Breakpoints**. You can also add or remove breakpoints using **Project > Settings > Debugging > Breakpoints**.

> [!NOTE]
> The maximum number of breakpoints that can exist in a routine is 20. If more than 20 breakpoints are set, the Debugger displays `<ROUTINELOAD>^%Debugger.System.1` and stops debugging.

<a id="GSTUDIO_watchpoints"></a>

#### 14.2.3 Watchpoints

A watchpoint is a variable that causes execution to stop whenever its value changes or it is killed. To view watchpoints and set watchpoints with conditions, select **Debug > Breakpoints > View Breakpoints**. You can also add or remove watchpoints using **Project > Settings > Debugging > Watchpoints**.

<a id="GSTUDIO_debug_menu"></a>

### 14.3 Debug Menu

**Debug** menu options are described below:

| Menu Option | Action |
| --- | --- |
| Attach | Displays a list of processes currently running on the InterSystems server and lets you<br>attach to one to debug.<br>If you select a process and select OK, Studio breaks into the selected target process and<br>allows you to start debugging it.<br>If you generated source for the current routine executing in the target process, the source<br>is displayed in an editor window.<br>If you later terminate debugging with Debug > Stop, the target process resumes executing. |
| Go | If you are not currently debugging, Go starts the target specified by the Project's debug<br>target.<br>If you haven't set a target, you are asked for one. A debug target is the name of routine<br>or method to execute; you can set this using the Debug Target dialog.<br>Once the target is started, it runs until the first breakpoint. If you did not set any break-<br>points in your application, it runs to completion without stopping. |
| Restart | Halts execution of the target process, restarts it, and resumes debugging (as if the Go<br>command was used). |
| Stop | Stops debugging and either halts the target process or detaches from it. If the target<br>process was running and attached to with Attach, then the target process continues run-<br>ning. If the target process was started as a result of the Go command, then it is terminated. |
| Break | Pauses execution of the target process (that is, if the debugger is attached to a target<br>process that is currently running, not stopped). |
| Interrupt | Interrupts execution of the current command. |
| Step Into | Executes the current command in the target process and stops on the next command,<br>stepping into any function calls or loop bodies. |
| Step Over | Executes the current command in the target process and stops on the next command.<br>The debugger steps over any function calls or code blocks (such as loops) it encounters;<br>it stops on the command following the function call or code block. |
| Step Out | Advances the execution of the target process by leaving or stepping out of the current<br>code block or function and stops on the next command at this outer level. |
| Run To Cursor | Available only for documents containing INT routines.<br>Starts execution of the target process and stops when it reaches the line on which the<br>cursor is currently located. This is equivalent to setting a breakpoint at the current line<br>in the editor window, executing the Go command, and clearing the breakpoint when the<br>program halts. |
| Breakpoints | Toggle Breakpoints Sets or clears a breakpoint on the current line in the current document.<br>View Breakpoints: Opens the Breakpoints dialog with which you can list, add, and remove<br>breakpoints. |
| Debug Target | Enter a debug target – a method or routine. See also Debug Target. |

<a id="GSTUDIO_watch_window"></a>

### 14.4 Watch Window

The Watch Window displays a table in which you can watch the values of variables and simple expressions. All variables and expressions listed in the Watch Window are evaluated after each debugger operation (such as **Step Over**) and their resulting values are displayed in the second column of the Watch Window. If the value of a variable or expression changes after a debugger operation, it is displayed in red. If a variable in the watch list is undefined when it is evaluated, then the value is displayed as: <UNDEFINED>. Similarly, any expression whose result is an error displays an error message for its value. You can also see the value of a variable by hovering your mouse over the variable in the debugger.

To add a variable or expression to the Watch Window, double-click an empty cell in the first column and enter the variable or expression. Alternatively, you can use your mouse to highlight text in an editor window, drag it over an empty cell in the Watch Window and drop it. You can edit the contents of the Watch Window by double-clicking on a variable or expression and typing.

The following are examples of variables and expressions you could enter into the Watch Window:

- a
- a + 10
- a(10,10)
- $L(a)
- person.Name

You can also change the value of a variable in the target process by entering a new value in the Value column of the Watch Window.

<a id="GSTUDIO_watchmenu1"></a>

#### 14.4.1 Debugger Watch Window Context Menu

Right-clicking a debugger watch window displays the following context menu:

| Menu Option | Action |
| --- | --- |
| Remove | Removes the active variable from the watch list. |
| View As | Select view type from list. |
| Dump Object | Displays result of %SYSTEM.OBJ.Dump() on selected variable. |
| Refresh | Refreshes the watch list. |
| Remove All | Removes all active variables from the watch list. |
| Add to Watch | Adds selected element of array or object property to be added to watch menu as an<br>independent entry. |

<a id="GSTUDIO_custmenu"></a>

## 15 Adding Custom Menus (Source Control or Other)

This page describes briefly how to add custom menus to Studio, so that you can add custom source control options or other customizations.

<a id="GSTUDIO_custmenu_basics"></a>

### 15.1 Basics

To add custom menus to Studio:

- Define a new class that extends either `%Studio.Extension.Base` or `%Studio.SourceControl.Base`; in your subclass, implement callbacks and define the menu options as needed. See the next section.

  You can add up two menus with 19 menu items each.

- As described in [Activating a Source Control Class](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ASC_Hooks_activating_sc_class), use the Management Portal to activate that extension class for the namespace or namespaces where it should work. If an extension class is active in a given namespace, and if that class defines an XDATA menu block, those menu items are added to InterSystems IRIS.

<a id="GSTUDIO_custmenu_details"></a>

### 15.2 Details

> [!NOTE]
> Users must have the %Developer role in order to use the Studio source control menus.

The `%Studio.Extension.Base` class provides the following methods, which all use the internal name of the InterSystems IRIS document:

- Empty **Login** and **Logout** methods that you can implement as needed. The variable *$username* records the current user. (In the **Login** method, the *Username* argument is provided for backward compatibility; it is recommended that you use the variable *$username* instead.)
- Basic methods to indicate the status of a given InterSystems IRIS document: **GetStatus**, and **IsInSourceControl**. Implement these methods as needed.
- Callback methods that are executed when a user performs some action on an InterSystems IRIS document. These methods include **OnBeforeLoad**, **OnAfterLoad**, **OnBeforeCompile**, **OnAfterCompile**, **ItemIconState**.

> [!NOTE]
> Studio class compilation can use multiple processes. Therefore, do not use properties of `%Studio.Extension.Base` to pass information from MenuItem to **OnBeforeCompile**. Instead, use a temporary global.

`%Studio.SourceControl.Base` is a subclass of `%Studio.Extension.Base` and provides the following additional elements:

- An XDATA block named `Menu` that defines an additional menu for InterSystems IRIS: **Source Control**. By default, this menu contains the menu items **Check In**, **Check Out**, **Undo Check Out**, **Get Latest**, and **Add To Source Control**. This XDATA block also defines additional menu items for the context menu in Studio.

  All these menu items call methods also defined in this class.

- Methods named `CheckIn()`, `CheckOut()`, `UndoCheckOut()`, `GetLatest()`, and `AddToSourceControl()`, which do nothing by default.

<a id="GSTUDIO_custmenu_seealso"></a>

### 15.3 See Also

- [Integrating InterSystems IRIS with Source Control Systems](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ASC) (for an explanation of InterSystems IRIS documents)

<a id="GSTUDIO_Templates"></a>

## 16 Using Studio Templates

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

This topic describes how to use Studio Templates.

Templates are a repeatable way to insert functionality into Studio editor windows. There are two types of templates:

- *Text Template* — (what is meant by the word *Template*) A *Simple Text Template* inserts generated text into a document. An *Interactive Text Template* includes user input. To access text templates, select **Tools > Templates > Templates...**.
- *Add-in Template* — Creates a new tool in Studio. An Add-in Template differs from a Text Template in that it does not inject text into a document and does not require an open document.

  Add-ins are available using **Tools > Add-ins**. For information on using the SOAP Web client wizard, see [*Creating Web* *Services and Web Clients*](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GSOAP). For information on using the XML Schema Wizard, see [Using the XML Schema Wizard](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GXML_schema_wizard).

> [!NOTE]
> To ensure that Studio templates open quickly, disable the automatic detection of proxy settings in Internet Explorer.

  1. Open Internet Explorer and select **Tools > Internet Options** and the **Connections** tab.
  2. Select **LAN Settings** and uncheck any checked boxes. Make sure nothing on this page is checked and then select **OK** twice to close the Internet Options dialog.

<a id="GSTUDIO_Templates_Using"></a>

### 16.1 Accessing Studio Templates

You can open a template using **Tools > Templates**, as well as with the right-click menu in the editor window. Each template is associated with one or more document types; only templates associated with the current window's document type are shown in the Template list.

There are two styles of text templates: simple and interactive. A *simple template* inserts text at the cursor point with no further user interaction. An *Interactive Template* displays one or more screens soliciting additional information, like a wizard.

Any text that is highlighted when you open a template is replaced by the template. Many templates use the currently highlighted text as input to the template program.

<a id="GSTUDIO_Templates_Standard"></a>

### 16.2 Standard Studio Templates

Studio comes with a set of templates. You can see a list of all templates in Studio in the %SYS namespace, **Workspace** window, **Namespace** tab, under **CSP files**. To see templates usable in the current document, use **Tools > Templates > Templates**. These templates are described below.

> [!NOTE]
> By default, Studio templates use a session timeout of 90 seconds. If you are entering data into a Studio template, the session ends after 90 seconds of no user input.

<a id="GSTUDIO_csptemplates"></a>

#### 16.2.1 Templates

<a id="GENSYM__11"></a>

This section contains three tables defining the templates available in Studio:

**Table 16–1:Templates**

| Template | Description |
| --- | --- |
| HTML Color | Select to insert an HTML color value string (such as #F0F0F0) at the cursor point. |
| HTML Input | Select to insert an HTML input control at the cursor point. |
| HTML Script | Select to insert a <SCRIPT> tag at the cursor point, with the specified language and<br>content. |
| HTML Table | Select to insert an HTML table at the cursor point with the specified characteristics.<br>Select Preview to display a preview window. |
| HTML Tag | Select to insert an HTML tag at the cursor point, selected from a list with specified<br>attributes. Or if you highlight an existing HTML tag and then invoke the template, you<br>can edit the displayed attribute values. |

<a id="GENSYM__4"></a>

***Figure 16–1: Example of an Interactive Template, the HTML Color Table***

> **Figure 6** — image omitted (see PDF page 81)

<a id="GSTUDIO_classdef_temps"></a>

#### 16.2.2 Class Definition Templates

<a id="GENSYM__12"></a>

Many of the templates are available for use in class definitions (they can be useful in &html<> blocks). In addition, the following templates are available:

**Table 16–2: Class Definition Templates**

| Template | Description |
| --- | --- |
| SQL Statement | Select to insert code for a specified SQL Statement at the cursor point. Select Preview<br>to see test results of the table (using data in the database) in a popup preview window.<br>You can specify whether the template returns only the SQL text or an embedded SQL<br>cursor based on the SQL text. It can also return a %ResultSet object based on the<br>®<br>SQL text, but this is not recommended in InterSystems IRIS . |
| Web Form Wizard | Select to open a Wizard with which you can create a CSP form, specifying class<br>members and a table style for the form to use. |

<a id="GSTUDIO_addin"></a>

#### 16.2.3 Add-In Templates

The **Tools > Add-Ins** menu contains a list of wizards with which you can add items to your project. The menu contains the following add-ins.

<a id="GENSYM__13"></a>

**Table 16–3: Add-Ins**

| Add-In | Function | For More Information |
| --- | --- | --- |
| Activate Wizard | This wizard option is not for use with<br>InterSystems IRIS. | For documentation on this wizard,<br>click here. |
| SOAP Wizard | Reads a WSDL (Web Services Description<br>Language) document and creates one or more<br>Web client classes or Web service classes. | Creating Web Services and Web<br>Clients |
| XML Schema wizard | Reads an XML schema and creates a set of<br>corresponding classes. | Using the XML Schema Wizard. |
| XSL Translate<br>Wizard | Transforms an XML file using a specified XSL<br>stylesheet. | Performing XSLT Transformations. |

<a id="GSTUDIO_Commands"></a>

## 17 Studio Menu Reference

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

This topic describes menu and keyboard options available from the Studio menus.

<a id="GSTUDIO_Commands_File"></a>

### 17.1 File Menu

The **File** menu contains options for opening and saving documents and projects. Options vary depending on whether a file is open. See also [Keyboard Accelerators](#GSTUDIO_Commands_Accel).

| Menu Option | Action |
| --- | --- |
| New Studio | ®<br>Use to connect to a different InterSystems IRIS server. |
| Change Namespace<br>... | Use to change to a different namespace. |
| New ... | Use to create a new document (such as class definition or routine) in an editor win-<br>dow.You can also drag and drop files into Studio. Document types are grouped<br>under four tabs:<br>• General - for creating a new ObjectScript routine, InterSystems IRIS class definition<br>(with the New Class wizard), Web Service/Client Configuration, or Web Service.<br>• CSP File - for creating a new CSP page, XML file, JavaScript file, or cascading<br>style sheet (CSS) file. Using CSP files with InterSystems IRIS is not recom-<br>mended.<br>• Zen — for creating a new Zen application, component, page, report, form, or<br>Web Service. Using Zen applications with InterSystems IRIS is not recommended.<br>• Custom - for a new InterSystems Business Intelligence KPI (formerly known as<br>DeepSee KPI). For information, see Advanced Modeling for InterSystems Busi-<br>ness Intelligence Guide. |
| Open .... | Allows you to open an existing item from the current InterSystems IRIS namespace<br>and server.<br>The Open dialog is displayed for the current namespace. Select a file type as needed.<br>Press Ctrl+A to Select All.<br>If the item is in use by another user, you can open it for Read Only access.<br>To open automatically-saved backup files, see Save Automatically Backs Up Routines,<br>Include Files.<br>Studio allows you to edit class definitions and routines only from the current server<br>and namespace. To open an item from a different server or namespace, use File ><br>Change Namespace to change to a different namespace or switch to a different server.<br>Use File > New Studio to open a second Studio window.<br>If you select an item and right-click Delete, the item and all subitems are deleted.<br>Examples: if you select an .INT file, both .INT and .OBJ files are deleted. If you select<br>a .cls file, all associated .INT and .OBJ files are deleted also. |
| Open URL | Displays HTML source in an editor. This is useful when you are developing a<br>Web-based application to view progress. |
| Close | Closes the current editor. |
| Save | Saves the contents of the current editor. |
| Save As ... | Saves the contents of the current editor with a name that you specify. |
| Save All | Saves the contents of all open windows. |
| New Project | Creates a new project in the current InterSystems IRIS server and namespace. |
| Open Project ... | Opens an existing project in the current InterSystems IRIS server and namespace.<br>You can also drag and drop a project into Studio.<br>To open a project from a different server or namespace, use File > Change Namespace<br>to change to a different namespace or switch to a different server. Use File > New<br>Studio to open a project in a second Studio window. |
| Save Project | Saves setting for the current project. It does not save any modified documents<br>belonging to the project. |
| Save Project As | Saves the current project with a name you specify. |
| Close Project | Closes the current project. |
| Print ... | Prints the current document. |
| Print Preview | Displays the document as it will look when printed. |
| Print Setup ... | Opens the Print Setup dialog with which you can set how documents are printed. |
| Recent Files ... | Lists recently used files. More shows files (if they exist) in categories Today, Yesterday,<br>Last 7 days, Last 30 days and All. All is limited to 100 documents. Select Clear History<br>to clear all. Select Open Document to open a selected document. |
| Recent Projects ... | Lists recently used projects. |
| Exit | Ends the current Studio session. |

<a id="GSTUDIO_Commands_Edit"></a>

### 17.2 Edit Menu

The **Edit** menu contains editing and navigation options. Most of the options have [keyboard shortcuts](#GSTUDIO_Commands_Accel); see [Keyboard Accelerators](#GSTUDIO_Commands_Accel).

<a id="GSTUDIO_basic_editing"></a>

#### 17.2.1 Basic Editing

| Menu Option | Action |
| --- | --- |
| Undo | Reverses the last action.<br>Note that changes made to classes with the Class Inspector cannot be reversed using<br>Undo. |
| Redo | Reverses the most recent Undo. |
| Cut | Deletes the current text selection and copies it to the clipboard. |
| Copy | Copies the current text selection to the clipboard. |
| Paste | Inserts the contents of the clipboard at the current cursor location. |
| Delete | Deletes the current text selection without copying it to the clipboard. If you highlight an<br>item in the Workspace window, the item and any of its generated files are deleted. |
| Select All | Selects all the contents of the current document. |

<a id="GSTUDIO_Commands_Edit_Search"></a>

#### 17.2.2 Find and Replace

| Menu Option | Action |
| --- | --- |
| Find | Searches for text in the current document.You can use wildcard matching with the *<br>(asterisk to match any number of any character) and ? (question mark to match a single<br>character). To find the character * or ? or \ (asterisk, question mark, or backslash) ,<br>escape it with a backslash (\).To find a tab, use \t. See More on Find beneath this table<br>to specify an element type to search within and an explanation of the backslash escape. |
| Find In Files | Searches for text in multiple files on the InterSystems IRIS server. Enter a string to search<br>for, select the type of file to search (such as .cls for class definitions), and click Find. See<br>Find in Files beneath this table for specifics. |
| Search | Searches for a class in the current project. In the Search window, type in a class name.<br>The list shows matching entries. To open a class, double-click a class or select a row<br>and click GoTo. |
| Cancel | Cancels a Find in Files search or a class compilation that is running. |
| Replace | Replaces one text string with another in the current document. |
| Go To | Moves the cursor to a location in the current document, specified as either a line number<br>or (for routines and class definitions) a tag or class member. |
| Go Back | After a Go To action, returns the cursor to the previous location — before the Go To action. |
| Bookmarks | See Bookmarks below. |
| Advanced | See Advanced. |
| Next Error | Moves the cursor to the next error in a CSP file. Using CSP files with InterSystems IRIS<br>is not recommended. |
| Previous Error | Moves the cursor to the previous error in a CSP file. Using CSP files with InterSystems<br>IRIS is not recommended. |
| Next Warning | Moves the cursor to the next warning in a file. |
| Previous Warning | Moves the cursor to the previous warning in a file. |

<a id="GSTUDIO_matchelement"></a>

**17.2.2.1 More on Find**

**Backslash Escape**

The search engine normally interprets a backslash (\) as a metacharacter; that is, a character that means something other than itself. In this case — the backslash and the following character form a two-character code. When you want to search for the backslash itself, you need to create a two-character code since the search engine always looks for a second character when it sees a backslash. Create a two-character code with a second backslash (\\). The search engine interprets this as the backslash character itself.

This convention was implemented during the development of the UNIX grep command and the convention, if not the underlying C code, has been duplicated many times since.

**Match Element Type**

To find text that is in a particular element type (such as a command, variable, operator, and so on), enter the desired text in the **Find what** field and select the **Match Element Type** check box.

> [!NOTE]
> **Find** displays the searched-for text in all elements of that type in the open file, *regardless of language selected*. In the **Language** field, select the language that you are interested in *to limit the number of element types shown* in the **Element** list. In the **Element** field, select the element type that contains the text you are looking for and select **Find Next**.

For example, searching for the word `Set` in a **Comment** with the **Class Definition Language** selected matches all instances of the word `Set` in comments that exist in any language in the file.

<a id="GSTUDIO_findinfiles"></a>

**17.2.2.2 Find in Files**

When you select **Find** in the Find in Files dialog, Studio searches the selected files in the current InterSystems IRIS namespace and returns a list of all (up to the first 5,000) files that contain the search string. Double-click an item in the search results to open the file and display the item, highlighted. Line & column numbers for the selected item are displayed in the right corner of the status bar.

Find in Files searches stored data; it does not search modified open documents. If you search only in the current project and the current project is either a new project or a modified project, you are prompted to save the project. If you refuse, Find in Files is canceled.

To find a backslash (\) in Find in Files, you need to escape the backslash with another backslash (\\).

The **Filter** field can contain the elements in the list below. You can use SQL AND and OR logical operators to enter more than one filter. For example, `Type=5 AND Modified>01/01/08`. The contents of the **Filter** field forms part of an SQL WHERE clause. The fields come from the `%Studio.OpenDialogItems` class.

You can enter your own custom mask in the **In files/file types** field, such as `al*.mac`. Use a comma delimited list to enter multiple filters in any field.

If the **Enable pattern matching** check box is selected, the **Find what:** field accepts question mark (?) to stand for any single character, and asterisk (*) to stand for 0 or more characters.

You can use the following items in the **Filter** field.

| Filter Element | Usage |
| --- | --- |
| IsTrue=1 or 0 | Specify 1 to find a document. Specify 0 to find a directory. |
| Name=file name | Enter a file name to search within selected files. |
| Characters=number of characters | Filters for documents of a certain size. Can include SQL relational<br>operators. |
| Type=# | Type is followed by an integer which filters according to file type list,<br>shown in %Studio.OpenDialogItems.Type.This can filter to a finer degree<br>than the file type field. To search for only .mac files, for example,<br>enter Type=5. |
| Modified=last modified timestamp | Can include SQL relational operators. |
| Generated=1 or 0 | Specify 1 to find a generated file. Specify 0 to find a user-created<br>file. |
| Description=description | Enter a description to search for within files. |

<a id="GSTUDIO_Commands_Edit_Bookmarks"></a>

#### 17.2.3 Bookmarks

You can use bookmarks to keep track of locations in your application source. Bookmarks are stored on the local machine in which Studio is running; they are not shared among multiple users. The bookmark options are:

| Menu Option | Action |
| --- | --- |
| Toggle Bookmark | Adds or removes a bookmark at the current line in the current document. |
| Clear Bookmarks | Removes all bookmarks defined for the current document. |
| Next Bookmark | Moves the cursor to the next bookmark in the current document. |
| Previous Bookmark | Moves the cursor to the previous bookmark in the current document. |

<a id="GSTUDIO_advanced_editing"></a>

#### 17.2.4 Advanced Editing

The Advanced Editing menu contains some commands that are displayed in certain circumstances only.

| Menu Option | Action |
| --- | --- |
| Expand Commands | Displays when you have an ObjectScript routine open and text is highlighted.<br>Replaces all abbreviated ObjectScript commands contained in the currently selected<br>text with their full names. For example, the following code:<br>S x = 10<br>Is replaced with:<br>Set x = 10 |
| Compress Commands | Displays when you have an ObjectScript routine open and text is highlighted.<br>Replaces all ObjectScript commands contained in the currently selected text with<br>their abbreviated versions. For example:<br>Set x = 10<br>Would be replaced with:<br>S x = 10 |
| Increase Line Indent | Increases indent for selected lines. |
| Decrease Line Indent | Decreases indent for selected lines. |
| Make Uppercase | Uppercases selected text. |
| Make Lowercase | Lowercases selected text. |
| Comment Line | Turns a selected line into a comment by adding comment delimiters to the beginning<br>of the line.The selection must start at the beginning of the line, including any leading<br>whitespace, and include the final character of the line. |
| Uncomment Line | Turns a selected comment into a regular line by removing comment delimiters from<br>the beginning of the line. |
| Comment Block | Turns a selected block of text into a commented block by adding comment delimiters<br>to the beginning and end of the block. The selection must extend from the first<br>character of the block to the last, and cannot include any empty lines outside of the<br>block. If the selection is inside a method or routine, it must include any leading<br>whitespace, and delimiters are added only to the beginning of the lines, as for<br>Comment Line. |
| Uncomment Block | Turns a selected commented block of text into a regular block by removing comment<br>delimiters. If the delimiters enclose the block, the selection must extend from the first<br>delimiter character at the beginning of the block to the last delimiter character at the<br>end. If delimiters are at the beginning of the lines, acts like a multi-line Uncomment<br>Line. |
| Tabify Selected Lines | Adds a tab to the beginning of each of a set of selected lines. |
| Untabify Selected<br>Lined | Removes a tab from the beginning of each of a set of selected lines. |

<a id="GSTUDIO_Commands_View"></a>

### 17.3 View Menu

The **View** menu contains options that control what is displayed. Which options are shown on this menu depends on where your cursor is. See also [Keyboard Accelerators](#GSTUDIO_Commands_Accel).

| Menu Option | Action |
| --- | --- |
| Workspace | Shows or hides the Workspace window.The Workspace window has three tabs:<br>• Project - Displays the contents of the current project.<br>• Windows - Displays a list of all current windows.<br>• Namespace - Displays the contents of the current namespace. |
| Inspector | Shows or hides the Inspector. The Inspector displays class definitions in an<br>editable table. Some aspects of class definitions can be changed in a file only;<br>some can be changed in a file or in the Inspector; and some can be edited only<br>in the Inspector. |
| Output | Shows or hides the Output window. The Output window displays output from<br>the server (such as error messages resulting from compilation).You can enter<br>ObjectScript commands into this window; they are executed on the server. Line<br>& column numbers for the selected information are displayed in the right corner<br>of the status bar. |
| Watch | Shows or hides the Watch window. The Watch window displays the values of<br>variables and simple expressions when debugging. |
| Toolbars | Lets you select Studio toolbars to show or hide. |
| Full Screen | Expands Studio to occupy the full screen. |
| Text Size | Lets you Increase, return to Normal, or Decrease size of text in Studio. |
| Show Special Characters | Displays spaces, tabs, and end-of-line characters in the Editor windows. |
| Show Line Numbers | Displays line numbers. |
| Reload | If a document is active, reloads the saved version of current document. If the<br>Workspace window is active, reloads the window or project. If the Namespace<br>tab of the Workspace window is active, reloads the subtree parent of the selected<br>item; highlight the topmost level to reload the entire tree. |
| View Other Code | Displays any source code generated by the compiler, such as .INT and .MAC<br>files, related to the position of the cursor. This option works only if the current<br>window has one or more source files currently generated for it. |
| View Other Documents | Displays other documents related to the current document. In some situations,<br>View Other Code results in the same behavior as View Other Documents. |
| Web Page | Available only when in a CSP file.<br>Opens your default Web browser and displays the current CSP file, so that you<br>can see how your CSP pages will look as you develop Web applications.<br>If needed, you can change the portion of the HTTP address that comes before<br>the application path by going to Project > Settings > General > Advanced. (See<br>Structure of an InterSystems Web Application URL.)<br>Using CSP files with InterSystems IRIS is not recommended. |
| Expand Code | Available only in some files. Displays complete code in text editor window. |
| Contract Code | Available only in some files. Contracts some code sections in text editor window.<br>Select the plus icon to expand a section. |
| Show Class<br>Documentation | Available only in class definition files or when a class is selected. Displays online<br>documentation for the current class derived from the (saved) descriptions of<br>class members. |
| Language Mode | Available only when you are in a source code file, such as .INT or .MAC.<br>Select from a list of InterSystems IRIS language versions as appropriate for your<br>site. |

<a id="GSTUDIO_toolbars"></a>

#### 17.3.1 Toolbars

The Toolbars menu lets you toggle the display of toolbars and lets you customize toolbars.

| Menu Option | Action |
| --- | --- |
| Standard | Toggles display of the Standard toolbar. |
| Debug | Toggles display of the Debug toolbar. |
| Members | Toggles display of the class Members toolbar. |
| Status Bar | Toggles display of the status bar at the bottom of the Studio window. From left to right,<br>this bar shows a status message and the location of the cursor by line and column. The<br>four buttons on the right, if highlighted, show that the Caps Lock key is on, that the Num<br>Lock key is on, that the Insert key is on (Overwrite), and that the current file is a read-only<br>file. The status bar also displays line and column numbers for Find in Files and Output<br>windows, where appropriate. |
| Bookmark | Toggles display of the Bookmark toolbar. |
| Customize | Opens the Customize dialog. |

Toolbars, displaying text labels, are shown below. To display text labels in Studio, choose **View > Toolbars > Customize**, the Toolbars tab. Select a toolbar and select **Show text labels**. (If a toolbar is already selected, uncheck the toolbar, recheck

<a id="GENSYM__5"></a>

the toolbar, and check **Show text labels**.)

**Figure 17–1: Standard Toolbar**

<a id="GENSYM__6"></a>

> **Figure 7** — image omitted (see PDF page 91)

**Figure 17–2: Debug Toolbar**

<a id="GENSYM__7"></a>

> **Figure 8** — image omitted (see PDF page 91)

**Figure 17–3: Class Members Toolbar**

> **Figure 9** — image omitted (see PDF page 91)

<a id="GENSYM__8"></a>

The BPL toolbar is only applicable in InterSystems IRIS.

**Figure 17–4: BPL Toolbar**

**Figure 17–5: Bookmarks Toolbar**

> **Figure 10** — image omitted (see PDF page 91)

<a id="GENSYM__9"></a><a id="GSTUDIO_customizemenu"></a>

#### 17.3.2 Customize Toolbars

The Customize menu consists of four tabs for customizing parts of the Studio interface: Commands, Toolbars, Tools, and Options.

| Menu Option | Action |
| --- | --- |
| Commands | Lists menus and all commands on Studio menus. Drag a command and drop it into an<br>open toolbar. To remove a command from a toolbar, drag it off the toolbar. |
| Toolbars | Select check boxes to display toolbars. Toolbars can include text labels if you select<br>Show text labels. The Menu Bar cannot be cleared. Select New to create a new toolbar. |
| Tools | Adds menu items to the Studio Tools menu. Specify an item name, its command, any<br>arguments, and its initial directory. |
| Options | Select check boxes to turn on the display of screen tips, screen tips including shortcut<br>keys, and large icons. |

<a id="GSTUDIO_Commands_Project"></a>

### 17.4 Project Menu

The **Project** menu contains options for working with projects.

| Menu Option | Action |
| --- | --- |
| Add Item | Adds the item in the current editor window to the current project. |
| Remove Item | Removes the item in the current editor window from the current project. |
| Settings | Select to edit settings for the current project:<br>• General: HTTP Address used by Studio to set Web pages for this project: Set the portion of<br>the HTTP address that comes before the application path of the web pages for this<br>project. (See Structure of an InterSystems Web Application URL.) Defines: Define a<br>macro that is applied when you compile the project.You can define a debug macro<br>which can be tested by other macros and turns on additional checking in the code.<br>For example, debug=1 defines the macro $$$debug to be 1.<br>• Debugging: Set Debug target and Breakpoints. See Using the Studio Debugger for<br>details. |

<a id="GSTUDIO_common_tasks"></a>

#### 17.4.1 Common Project Tasks

To delete a project, select **File > Open Project** and right-click the project that you want to delete.

To import a project, select **Tools > Import Local** and select the `.xml`  file that contains the project.

To export a project, open the project, select **Tools > Export**, select **Export Current Project**, browse to the output directory, and enter a file name.

Project names cannot include the characters .,;/\ (that is, period, comma, semi-colon, slash, or backslash).

<a id="GSTUDIO_Commands_Class"></a>

### 17.5 Class Menu

The **Class** menu contains options for editing class definitions and is available only when you are in a class definition file.

The class options are arranged in an **Add** submenu and an **Override** dialog. The options include:

| Menu Option | Action |
| --- | --- |
| Add | Select one of: Property, Method, Class Parameter, Query, Index, SQL Trigger, Foreign Key,<br>Storage, Projection, or XData Opens a wizard for the item and inserts an item definition into<br>the current class definition. See separate chapters for details on options for each of these<br>class members. |
| Refactor or<br>Override | (Refactoring is available only when Studio is connected to a Windows server (it may be<br>Override on other platforms). Some features may partially work on non-Windows platforms,<br>but you should not use these features, because you may get unexpected results.)<br>Override: Opens a window that lists items that the current class inherits that you can<br>select. It inserts an override definition into the selected class definition. Items listed<br>include Properties, Methods, Parameters, Queries, SQL Triggers, and XData routines.<br>Rename: Enter a new name.The new name replaces the old name in all locations in the<br>document. (Studio does not refactor code inside literal strings, such as in an embedded<br>SQL statement or in a method that takes a string with a column name.) . If you check<br>Reset Storage (for a class) or New Storage Slot (for a property), the renamed item is created<br>without storage and default storage is generated.You see a confirmation box which if<br>you choose to delete an old class, its storage extent definition is also deleted.<br>Refactoring delays applying changes to the database until you are finished reviewing<br>changes across all documents. When you select Accept Changes, changes are saved in<br>a temporary location. When you select Finish all changes are applied. If you select Finish<br>but haven’t accepted changes to all documents, you are prompted Not all documents<br>modified. Proceed anyway? and you can accept changes for more documents or<br>finish.<br>Note: Do not use refactoring in a production environment. Use only during development.<br>Studio does not allow any data manipulation. |
| Superclasses | Lists superclasses of the current class alphabetically.You can pick from these to Add to<br>Project, Show Documentation, or Open. |
| Derived Classes | Lists classes derived from the current class (subclasses).You can pick from these to<br>Add to Project, Show Documentation, or Open. |
| Create Subclass | Displays the New Class Wizard. A class created using this option becomes a derived<br>class of the class in the current window and inherits its members, including properties,<br>methods, class parameters, applicable class keywords, and the parameters and keywords<br>of the inherited properties and inherited methods. |

A projection automatically creates related files for other languages when you compile a class. For example, adding a Projection of type `%Projection.Java` generates a new Java class when it compiles so that you can use your class from a Java application.

<a id="GSTUDIO_Commands_Build"></a>

### 17.6 Build Menu

The **Build** menu contains options for compiling and building applications. The behavior of the **Build** options is controlled by the [Compile](#GSTUDIO_Options_Class) settings in the Studio Options dialog (**Tools > Options**).

The build options include:

| Menu Option | Action |
| --- | --- |
| Compile | Compiles the contents of the current window. Uses settings of the Compiler tab from<br>Tools > Options. Any messages from the compiler are displayed in the Output Window.<br>If Skip Related Up-to-date Classes is enabled then:<br>• The current class definition is only compiled if it has been modified.<br>• If possible, Studio performs an incremental compile; if the only change to a class<br>definition is in the implementation of one or more methods, then only these<br>methods are compiled. |
| Compile with Options | Use to select options for this session only or to change the default compile options.<br>Default options can also be set with the Tools > Options, Compiler tab. |
| Rebuild All | Compiles all the components in the current project whether or not they have been<br>modified from the last compile. |

<a id="GSTUDIO_Commands_Debug"></a>

### 17.7 Debug Menu

The **Debug** menu contains debugging options. To see the Debug Menu options, see [Debug Menu](#GSTUDIO_debug_menu). See also [Keyboard Accelerators](#GSTUDIO_Commands_Accel).

<a id="GSTUDIO_Commands_Tools"></a>

### 17.8 Tools Menu

The **Tools** menu contains miscellaneous options.

The tools options include:

| Menu Option | Action |
| --- | --- |
| Class Browser | Opens the Studio Class Browser.The Class Browser displays a list of all classes<br>in the current namespace as well as their members (defined and inherited). |
| Show Plan for SQL<br>Statement | Opens dialog for an SQL statement. An SQL statement selected in the active<br>document is displayed and editable in the dialog. Selecting Show Plan displays<br>the query execution plan in a web page. |
| Templates | Displays a list of Studio Templates. A template injects a stream of text at the<br>current cursor location. Studio provides templates. In addition, you can create<br>your own. For more information see Studio Templates. |
| Add-Ins | Contains a list of wizards that help you add items to an open Studio file or connect<br>to existing files using standard formats. See Add-In Templates. |
| Task List | Displays a list of tasks.You can add, edit, or delete a task in the New Task<br>window. Each task includes a server, namespace, document name, line #, and<br>optional description. The current line code or selected text is used by default for<br>the task description. GoTo takes you to selected document and line #. If needed,<br>Studio connects to specified by task server/namespace using current security<br>credentials. |
| Export | Exports one or more items (class definitions, projects, routines, include files) to<br>either a local file or a file on the server system. |
| Export Special | Export RO, the format created with the %RO utility. |
| Import Remote | Lets you import an item from a remote file (a file that is on the same machine<br>as the server that Studio is connected to). All imported items are placed into new<br>document windows.<br>You can use this option to import a project, class definition, routines, or include<br>files from either XML, or .RTN (%RO Routine format files).<br>The Import Remote option displays a dialog that lists all the items contained in the<br>file from which you can select.You can also specify whether the imported items<br>should be added to the current project and if they should be compiled.<br>The hand icon indicates that the file you are importing is older than the file<br>on the system. |
| Import Local | Lets you import an item from a local file (that is a file on the same machine as<br>Studio). All imported items are placed into new document windows.<br>You can use this option to import a project, class definition, routines, or include<br>files from either XML, or .RTN (%RO Routine format files).<br>The Import Local option displays a dialog that lists all the items contained in the<br>file.You can select which items you want to import.You can also specify whether<br>the imported items should be added to the current project and if they should be<br>compiled. The list of items to import must be less than 32K.<br>The hand icon indicates that the file you are importing is older than the file<br>on the system. |
| Compare | Compares an open file to one that you select with Browse.You must have<br>specified an external compare tool with the Compare setting in Tools > Options ><br>Environment > General.To work correctly, the compare tool must be able to accept<br>command line parameters as tool.exe file1 file2. Tested compare tools are<br>Microsoft Windiff and Perforce p4Diff.exe. |
| Copy Class | Creates a copy of an existing class with a new name. |
| Generate C++ Projection | This option applies only to Cache & Ensemble. |
| Import and Export Settings | Opens Import and Export Studio settings wizard. In this wizard you can set file<br>and directory for import and export and save these settings to a text file in format<br>compatible with regedit.exe. This file can be imported by wizard or executed<br>directly from command prompt or explorer on any windows computer. Import<br>and reset settings cause a Studio restart. Import on Windows Vista requires<br>administrator privileges to run. |
| Options | Lets you set Studio options. For details on options, see Studio Options. |
| Customize | Opens Customize window, in which you can customize aspects of the Studio<br>UI, such as menus and toolbars. |

<a id="GSTUDIO_Commands_Utilities"></a>

### 17.9 Utilities Menu

The Utilities menu contains links to resources outside of Studio, such as:

- Management Portal
- Telnet

<a id="GSTUDIO_Commands_Window"></a>

### 17.10 Window Menu

The **Window** menu contains standard window options for manipulating the windows in Studio.

<a id="GSTUDIO_Commands_Help"></a>

### 17.11 Help Menu

The **Help** menu contains options for accessing online Help.

The help options include:

| Menu Option | Action |
| --- | --- |
| Studio Documentation | Displays the table of contents for Studio documentation. |
| Studio Commands | Displays the list of Studio options and short descriptions. |
| Online Documentation | Displays the home page of the InterSystems IRIS Online Documentation. |
| ObjectScript Reference | Displays the ObjectScript online reference. |
| SQL Reference | Displays the InterSystems IRIS SQL online reference. |
| Class Definition Syntax | Displays the online reference for class definition syntax. |
| InterSystems on the Web | Provides links to useful pages on the InterSystems Web Site. |
| About Studio | Displays version information about Studio. |

<a id="GSTUDIO_Commands_Context"></a>

### 17.12 Context Menus

Right-clicking areas in Studio displays different context menu. These include those described in the following sections.

<a id="GSTUDIO_Commands_EditorContext"></a>

#### 17.12.1 Editor Context Menu

Right-clicking in the Studio Editor window displays a context menu. Within this context menu are many items available from the main menus, such as on the Editor menu are Cut, Copy, Paste, Find, Toggle Breakpoint, and Go Back, and so on. There are also additional options that are not available from the main menu. These include:

| Menu Option | Action |
| --- | --- |
| Help | The Help option displays context-sensitive help for selected syntactical elements. To<br>use, right-click text and select Help.<br>For example, if you right-click the word Do in ObjectScript code and select Help , the<br>reference page for the Do command is displayed in your browser. |
| Add Task | Opens the Add Task window, in which you can add a task to the task list. See also<br>Tools Menu. |
| Set Syntax Color | Displays a dialog in which you can choose the color used to display a specific syn-<br>tactical element.<br>To use, right-click text and select Set Syntax Color. |
| Goto <TAG> | Available when editing an ObjectScript routine. Lets you jump to the code that defines<br>the ObjectScript tag.<br>To use, in an ObjectScript routine, right-click a tag and select Goto <TAG> . If the<br>right-clicked tag is defined in another routine, Studio automatically opens this routine. |
| Set current item as<br>debug target | Sets the current item as the debug target. |
| Toggle Word Highlight | Highlights all instances of the word the cursor is pointing to in the document . |

<a id="GSTUDIO_workspace_context"></a>

#### 17.12.2 Workspace Context Menu

Right-clicking the Workspace window displays a context menu. Which menu is displayed depends on the cursor location. Different context menus are displayed if the cursor is on a package, a class, and so on. This table below shows items on the Workspace Package context menu not available on the menu bar.

| Menu Option | Action |
| --- | --- |
| Add | Adds a class selected from the displayed list to the current package. |
| Remove Package “name” | Removes the current package from this project. |
| Compile Package “name” | Compiles the current package. |
| Delete Package “name” | Deletes the current package. |
| Export | Exports the current package to an xml file. (To import a package, select<br>Tools > Import and select an xml file.) |
| Add to Project | Adds the highlighted item to the current project. |
| Source Control | Select from Source Control options Check Out, Undo Checkout, Check In,<br>Get Latest<br>For more information see Integrating InterSystems IRIS with Source<br>Control Systems. |
| Close | Closes the current document. |
| Close All But This | Closes all documents except the highlighted document. |
| Close All | Closes all documents. |

<a id="GSTUDIO_inspector_context"></a>

#### 17.12.3 Inspector Context Menu

Right-clicking the Inspector window displays a context menu with the following items (if they are applicable to the current document in the editor window):

| Menu Option | Action |
| --- | --- |
| Add | Adds a member selected from the displayed list to the current class definition. |
| Override | Opens a window that lists items inherited by the current class, from which you select.<br>An override definition is inserted into the current class definition window. |
| Reset to Default | Resets selected item to default. |
| Delete | Deletes the displayed item. |
| Locate | Available when a class member is displayed. Displays the member in the editor<br>window. |
| Show Inherited<br>Members | Toggles the inclusion of inherited members in the window display. |
| Show Headers | Toggles the display of the column headers, Name and Value, in the Inspector window. |

<a id="GSTUDIO_tab_context"></a>

#### 17.12.4 Tab Context Menu

Right-clicking the tabs header displays a context menu with these items:

| Menu Option | Action |
| --- | --- |
| Close | Closes the current tab. |
| Close All But This | Closes all tabs except the current tab. |
| Close All | Closes all tabs. |

<a id="GSTUDIO_window_context"></a>

#### 17.12.5 Window Display Context Menu

Right-clicking a window where no other context menus apply shows the generic window context menu:

| Menu Option | Action |
| --- | --- |
| Floating | Disconnects the selected window from a fixed location; that is, it can be dragged<br>freely to a desired location. |
| Docking | Glues the selected window to a default location. |
| Hide | Conceals the selected window. |

<a id="GSTUDIO_watchmenu"></a>

#### 17.12.6 Debugger Watch Context Menu

To see the Debugger Watch Window Context Menu, see [Debugger Watch Context Menu](#GSTUDIO_watchmenu1).

<a id="GSTUDIO_Commands_Accel"></a>

### 17.13 Keyboard Accelerators

<a id="GSTUDIO_blocktext"></a>

The following sections list Studio’s keyboard accelerators (keyboard shortcuts) — combinations of keys that, you can press to perform a Studio function.

**block of text**

In the following table, a *block of text* means a number of whole lines. To select a block of text, put the caret at the start of the first line, press **Shift**, and select the **down arrow** till all of the relevant lines are highlighted. The caret is then displayed at the start of the line beneath the last whole line.

<a id="GSTUDIO_Commands_Accel_General"></a>

#### 17.13.1 General

| Accelerator | Action |
| --- | --- |
| F1 | Context Help |
| F4 | Change Namespace or Connection |
| F8 | Toggles Full Screen Display of Studio menus and editor window. |
| Ctrl+N | New Document |
| Ctrl+O | Open Document |
| Ctrl+Shift+O | Open Project |
| Ctrl+P | Print<br>Opens the Print dialog. If text is selected, Selection is checked. |
| Ctrl+S | Save |
| Ctrl+Shift+I | Export |
| Ctrl+I | Import Local |

<a id="GSTUDIO_Commands_Accel_Display"></a>

#### 17.13.2 Display

| Accelerator | Action |
| --- | --- |
| Ctrl++ | Expand All<br>Expands all sections in the document that can be expanded.<br>Select minus icon to collapse a section or Ctrl+- to collapse all sections. |
| Ctrl+Left Select plus icon | Expand All Block Sections<br>Expands all sections in this code block that can be expanded.<br>Select minus icon to collapse a block or Ctrl+- to collapse all blocks. |
| Ctrl+- | Collapse All<br>Collapses all sections that can be collapsed. |
| Ctrl+W | Show Class Browser |
| Ctrl+Shift+V | View Other<br>Opens documents related to the current document, such as MAC or INT<br>routines. |
| Alt+1 | Toggles Inspector window display |
| Alt+2 | Toggles Output window display<br>The Output window has tabs for Result and Find in Files. |
| Alt+3 | Toggles Workspace window display |
| Alt+4 | Toggles Watch window display |
| Alt+5 | Toggles Code Snippets window display |
| Alt+6 | Toggles Find in Files window display |
| Alt+7 | Toggles Class View window display |
| Ctrl+Alt++ | Increase Font<br>(Press Ctrl and Alt and the equal sign key — here called the plus sign.) |
| Ctrl+Alt+- | Decrease Font<br>(Press Ctrl and Alt and the minus key.) |
| Ctrl+Alt+Space | Toggles display of Whitespace Symbols, spaces, newlines, and tabs |
| Ctrl+B | Toggle Bracket Matching<br>Turns bracket matching on and off for the current window. |
| Ctrl+Shift+N | Toggles Line Numbers Display. |
| Ctrl+Tab | Next Window |
| Ctrl+Shift+Tab | Previous Window |

<a id="GSTUDIO_Commands_Accel_Nav"></a>

#### 17.13.3 Navigation

| Accelerator | Action |
| --- | --- |
| Home | Go To Beginning of Line<br>Subsequent presses hops the caret between the beginning of the line and<br>the beginning of text on the line. |
| Ctrl+Home | Go To Beginning of Document |
| End | Go To End of Line |
| Ctrl+End | Go To End of Document |
| Ctrl+- | Back |
| Ctrl+Shift+- | Forward |
| Page Up | Page Up |
| Page Down | Page Down |
| Ctrl+Page Up | Go To Top of Visible Page |
| Ctrl+Page Down | Go To Bottom of Visible Page |
| Ctrl+ | Scroll Down |
| Ctrl+ | Scroll Up |
| Ctrl+G | Goto |
| Ctrl+Shift+G or F12 | Goto Documentation for Tag |
| Ctrl+F3 | Go To Next Error |
| Ctrl+Shift+F3 | Go To Previous Error |
| Alt+F3 | Go to Next Warning |
| Alt+Shift+F3 | Go to Previous Warning |
| Ctrl+] | Go To Bracket<br>Moves the cursor between the innermost pair of brackets (or parentheses<br>or braces). Pairs of all three kinds (one of each) can be highlighted if they<br>are nested.This accelerator works only if bracket matching is turned on (see<br>Ctrl+B). |

<a id="GSTUDIO_Commands_Accel_Edit"></a>

#### 17.13.4 Editing

| Accelerator | Action |
| --- | --- |
| Insert | Toggle Insert/Overwrite Mode<br>Toggles between Insert mode (new characters are inserted when typing)<br>and Overwrite mode (new characters replace existing characters when typ-<br>ing). |
| Ctrl+Delete | Delete Next Word or to End of Word<br>If caret is at the start of a word, deletes the word. If caret is in the middle of<br>a word, deletes from the caret to the end of word. |
| Ctrl+Backspace or<br>Ctrl+Shift+Delete | Delete Previous Word or to Start of Word<br>If the caret is at the end of a word, deletes the word. If caret is in the middle<br>of a word, deletes from caret to start of word. |
| Ctrl+Shift+L | Delete Line |
| Ctrl+C or Ctrl+Insert | Copy |
| Shift+Delete or Ctrl+X | Cut |
| Ctrl+L | Cut Line |
| Ctrl+V or Shift+Insert | Paste |
| Ctrl+A | Select All |
| Ctrl+Y or Ctrl+Shift+Z | Redo |
| Ctrl+Z | Undo |
| Ctrl+Space | Show Popup<br>If the cursor is in an appropriate location, this displays the Studio Assist<br>popup, which shows options available for this location (such as classes,<br>methods, properties, and so on, as appropriate). |
| Ctrl+~ | Toggle Tab Expansion<br>Toggles whether tabs or spaces are entered when you press Tab. |
| Ctrl+U | Uppercase Selection |
| Ctrl+Shift+U | Lowercase Selection |
| Ctrl+Alt+O | Toggles the Delay Parsing option. |
| Ctrl+Alt+U | Titlecase (Initial Caps) Selection |
| Ctrl+( | Insert Open and Close Parentheses. (Does not work on German and Swiss<br>keyboards.*) |
| Ctrl+{ | Insert Open and Close Braces. |
| Ctrl+[ | Insert Open and Close Square Brackets. |
| Ctrl+< | Inserts Open and Close Angle Brackets. |
| Ctrl+= | Indentation Cleanup. Cleans up indentation on a selected block of whole<br>lines of text. |
| Ctrl+/ | Comment Line<br>Turns a selected line into a comment by adding a # (pound sign) to the<br>beginning of the line. |
| Ctrl+Shift+/ | Uncomment Line<br>Turns a selected comment into a regular line by removing a # (pound sign)<br>from the beginning of the line. |
| Ctrl+/ | Comment Block of Text<br>Pressing Ctrl+/ while a block of text is selected comments the block of text;<br>that is, adds #; (pound semi-colon) to the start of each line (for ObjectScript<br>routine) or appropriate marker based on the document’s language. (Does<br>not work on German and Swiss keyboards.*) |
| Ctrl+Shift+/ | Uncomment Block of Text<br>Pressing Ctrl+Shift+/ while a block of text is selected uncomments the block<br>of text (that is, removes the #; from the start of each line for Objectscript<br>routine — or other marker based on the document’s language). (Does not<br>work on German and Swiss keyboards.*) |
| Ctrl+Alt+/ | Comment Markers Added to Block of Text<br>Inserts block type comments (such as /*...*/) for specific language if block<br>comments are supported. If block type comments do not exist, then single<br>line comment marker is inserted. (Does not work on German and Swiss<br>keyboards.*) |
| Ctrl+Shift+Alt+/ | Comment Markers Removed from Block of Text<br>Removes block type comments (such as /*...*/) for specific language if block<br>comments are supported. If block type comments do not exist, then single<br>line comment marker is inserted. (Does not work on German and Swiss<br>keyboards.*) |
| Ctrl+E | In an ObjectScript document, commands in a selection are replaced with<br>their full names. |
| Ctrl+Shift+E | Compress Commands<br>In an ObjectScript document, commands in a selection are replaced with<br>their abbreviated names. |
| Ctrl+. | Insert Dots<br>With a block of text selected, Insert dots at the start of each line (after leading<br>white space). Lines must start with leading whitespace. This is for use in<br>block structuring with leading periods with argumentless DO commands. |
| Ctrl+Shift+. | Remove Dots<br>Remove leading dots from the start of the selected block of text (for use in<br>block structuring with leading periods with argumentless DO commands). |
| Ctrl+Shift+T | Add Task |

<a id="GSTUDIO_Commands_Accel_Search"></a>

#### 17.13.5 Find and Replace

| Accelerator | Action |
| --- | --- |
| Ctrl+F | Find |
| F3 | Find Next |
| Shift+F3 | Find Previous |
| Ctrl+Shift+F | Find in Files |
| Ctrl+, (comma) | Search |
| Ctrl+H | Replace |
| Ctrl+Shift+G | Go To |
| Ctrl+Alt+G | Go Back |

<a id="GSTUDIO_Commands_Accel_Bookmarks"></a>

#### 17.13.6 Bookmarks

| Accelerator | Action |
| --- | --- |
| Ctrl+F2 | Toggle Bookmark on Current Line |
| F2 | Go to Next Bookmark |
| Shift+F2 | Go to Previous Bookmark |
| Ctrl+Shift+F2 | Clear All Bookmarks |

<a id="GSTUDIO_Commands_Accel_BuildCompile"></a>

#### 17.13.7 Build and Compile

| Accelerator | Action |
| --- | --- |
| F7 | Rebuilds All Documents in Project |
| Ctrl+F7 | Compile Active Document |
| Ctrl+Shift+F7 | Compile with Options |
| F5 | View as Web Page |

<a id="GSTUDIO_Commands_Accel_Debug"></a>

#### 17.13.8 Debugging

| Accelerator | Action |
| --- | --- |
| Ctrl+Alt+L | Toggle Studio Debug Logging<br>Turns logging on or off. If on, information is sent to the file<br>/irisinstall/bin/CD###.log for Studio debugging purposes.This file can become<br>very large. Use carefully. |
| Ctrl+Shift+A | Debug Attach<br>Attach the debugger to a process. |
| F9 | Debug Toggle Breakpoint on Current Line |
| Ctrl+F5 | Debug Start |
| Ctrl+Shift+F5 | Debug Restart |
| Ctrl+F10 | Debug Run to Cursor<br>Resumes program execution and pauses at the cursor line or a breakpoint. |
| F11 | Debug Step Into<br>From a break or an interrupt, step into the next loop. |
| Shift+F11 | Debug Step Out<br>Step out of the current process. |
| F10 | Debug Step Over<br>Skip over the next process. |
| Shift+F5 | Debug Stop |

<a id="GSTUDIO_Commands_Accel_Templates"></a>

#### 17.13.9 Templates

| Accelerator | Action |
| --- | --- |
| Ctrl+Shift+1 - Ctrl+Shift+9 | Open Template<br>Can be used as accelerators for Studio Templates. To set an accelerator,<br>add an attribute in the form accelerator="#" to the template (in either the<br>csp:StudioInteractiveTemplate tag or the<br>csp:StudioSimpleTemplate tag). This sets an accelerator of Ctrl+Shift+#<br>for the template. The number (#) can be 0-9. |
| Ctrl+T | Open Templates |

<a id="GSTUDIO_Commands_Accel_Wizards"></a>

#### 17.13.10 Wizards: Arguments for New Method wizard and Parameters for New Query wizard

| Accelerator | Action |
| --- | --- |
| Alt+A | Add |
| Alt+R | Remove |
| Alt+U | Up |
| Alt+D | Down |

<a id="GSTUDIO_add_studio_menu"></a>

### 17.14 Adding to a Studio Menu

To add a menu item to a Studio menu,

1. In the Studio toolbar, right-click the menu name and select **Customize**.
2. Select the **Tools** tab, add the`.exe` file.

<a id="GSTUDIO_Options"></a>

## 18 Setting Studio Options

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

You can modify the behavior of aspects of Studio by selecting **Tools > Options**.

The **Options** dialog contains tabs described in the following sections.

<a id="GSTUDIO_environ_options"></a>

### 18.1 Environment Options

These options control the Studio environment:

**General**

**Preferred Language**: Sets the default language version used to create new classes.

**Items shown in recently used lists**: Specifies the number of items displayed in the most recently used file list (under the **File** menu).

**Open File Added to Project**: If enabled, adding a file to the current project automatically opens the file in Studio.

**Tabbed Document Selector**: If enabled, displays a tab for each open document. You can choose whether the row displays on the top or bottom of the Studio window.

**When open project show documents from last time**: If selected, when you start Studio all documents that were open the last time you were in the current namespace are reopened. To bypass this option, hold down **Shift** when Studio opens.

**Hide Find and Replace window after operation complete**: If selected, the **Find and Replace** dialog exits when it completes it task.

**Compare**: Select a document to compare this document to using **Tools > Compare**.

**Font**

Specifies the typeface and size of the fonts used in the following windows and print: **Editor Window**, **Output Window**, **Print**, **Workspace**, **Inspector**. Each window can use any Windows font but it is limited to a single typeface and size.

**Keyboard**

**Show commands containing**: Specify a command to search for.

**Shortcut for selected command**: Shows whether the selected command has a shortcut key assigned to it.

**Press new shortcut key**: Enter a shortcut key to assign to the selected command.

**Shortcut currently used by**: Shows whether the shortcut key you entered is currently assigned to another command.

**Reset All** Resets all keyboard shortcuts to original settings.

**Remove** Removes an existing shortcut key for the selected command.

**Open Dialog**

**Automatically apply last mask.** If checked, the last search mask is used automatically in the **File > Open** dialog.

**Use additional dedicated server process. Recommended only on very large systems if user want option to abort** **data collection.**  In rare situations on very large systems, searching for a file in the **File > Open** dialog can take a significant amount of time. To solve this, check this option to run the search in a separate process. If the search take more than .2 seconds, Studio displays a progress bar with a **Cancel** button. If you check this box and an additional process is started, it affects the license count.

**Server defined colors**

You can select a color for the status panel background or the document background for a software instance. Display a color palette by selecting the square to the far right of the instance. Select a color from the palette, which is shown by a color swatch and its hexadecimal color code.

**Documentation and Proxy**

**HTTP Address used to serve on-line documentation**: Specifies the location Studio uses to fetch on-line documentation. Select **Automatic** to use the default location associated with the instance, or **HTTP Address** to supply a different HTTP address. Enter the portion of the address that comes before the application path. See [Structure of an InterSystems Web Application URL](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCGI_intro_howitworks_url).

**Templates and add-ins will use Proxy server for ‘IRIS_instance’**: Specify the server address and port number of a Proxy server to load templates and add-ins for the current instance. The **Address** field supports the address formats `http://` and `https://`, as well as address such as `localhost`. If no `://` detected in the address, Studio adds `http://`.

**Class**

**Multiline Method Arguments**: If selected, method arguments are displayed in the class editor one per line. If Multiline Method Argument is enabled and you use Find in Files, and then select a line in the Find in Files output of a file that has multiline method arguments, the cursor may go to the wrong line number. Disable Multiline Method Arguments if this is a problem.

**Option explicit**: If selected, you see a syntax error if you refer to a variable that hasn't been declared using [#DIM](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCOS_variables_declare). Select this and [Studio Assist](#GSTUDIO_options_editor) to display undeclared local variables when entering a #DIM statement in a method.

**Show internal class members in Studio Assist**: If selected, Studio Assist lists class members marked as internal.

**Track variables**: If selected, a green wavy underline indicates any questionable use of a variable. For example, this option highlights a variable that is used that has no value, was never created, or has already been killed.

**Open class in contracted view**: If selected, by default a class opens with all collapsible sections contracted (as though Ctrl+- had been pressed). If not selected, a class opens with collapsible sections open (as though Ctrl++ had been pressed).

**Code Snippets**

**Display Snippets** Check the types of code snippets you want Studio to display. You can define your own sets of code snippets by specifying a name and a text file. Use **Create Code Snippet** from the document's context (right-click) menu. The snippet is created in your currently-active user-defined set or if no set is currently-active, then in the first set.

**Advanced**

**Auto Save** prevents you from losing changes to Studio documents in the case of a software or system failure. By default, Auto Save is enabled and saves every 5 minutes. It saves any document that is open and has been modified since the last save into a file that is a text representation of the document, `C:\Documents and` `Settings\<username>\Local Settings\Temp\CST*.tmp`. If you subsequently save (or close) the document, this `.tmp` file is deleted. If Studio crashes, the next time that Studio is opened, you get a message telling you that the temporary file exists. If you open this temporary document, you can paste the relevant portions into a Studio document.

**Enable server status check (Recommended)** determines how often Studio checks to see if open documents and/or the open project changed on the Server outside of this Studio process. If Studio is the active application, it uses the first setting, **Studio is active application (2–60 sec)**. If Studio is running in the background, it uses the second setting: **Studio is background application (30–600 sec)**. If you are on a slow system, you can uncheck this option. As a result Studio will not check server status and will not be able timely detect if documents or project on server were modified or studio lost connection. Use with caution.

**Automatically reload document when it is modified on the server and it has not been edited in Studio**: If selected and you have a document open in an editor, but have not yet edited it, and someone else saves a new version to the server, the file in your window is automatically updated. This setting can be enabled on a namespace basis using a global: `Set ^%SYS("Studio","Reload")=1` (or 0 to turn off).

**Show generated documents in Namespace tree**: If selected, the namespace window in workspace shows generated files. If not selected, generated files are not displayed.

**Use INT as default for ObjectScript**: If selected, when you select **File > New > Objectscript Routine**, an `INT` file is opened. If not selected, a `MAC` file is opened.

**Pass credentials to View Web Page**: If selected, Studio checks your permissions when you select `View Web` `Page`.

**Use default language (will cause reset toolbars and restart)**. If checked, Studio loads language specific resources. To override your system’s default language (that is, to see all menus in English), uncheck this box. When you accept the changes, toolbars are reset and Studio is restarted

**Export flags**: Enter flags that you want to use when exporting files. See the [Flags and Qualifiers](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=RCOS_vsystem_flags_qualifiers) section of the $SYSTEM entry in the *ObjectScript Reference* for more information.

<a id="GSTUDIO_options_editor"></a>

### 18.2 Editor Options

The editor options allow you to control the behavior of the Studio text editor. These options include:

**Syntax Check and Assist**

**Enable Syntax Checking**: If enabled, syntax errors are highlighted. You can specify when syntax checking should be performed - either on each change (each character that you type or erase) (**Syntax Check on Change**) or when the cursor leaves the current line (**Syntax Check on Leave Line**). You can specify whether you also want the errors to be underlined with a wavy red line (**Underline Errors**).

**Enable Bracket Matching**: If enabled, pairs of matching brackets enclosing the current cursor point are bolded. Depending on the language you are in, *brackets* include [ ] square brackets, ( ) parentheses, and < > angle brackets. Note that for **Enable Bracket Matching** to work, **Enable Syntax Checking** must be checked. **Bracket Matching Line** **Limit** Limits the number of lines to search above and below the caret position to locate a matching bracket (as an unlimited search in a long file would slow the editor down significantly).

**Studio Assist**: Enables *code completion*. As you are entering ObjectScript code, a drop-down menu is displayed showing available options for what you can enter next. If you type a package name, available classes are listed. If you type a class, available methods are listed. If you type a method, available arguments are listed. Available options may be listed in other locations as well, such as with **#dim** declarations and trigger code.

To display undeclared local variables when entering a #DIM statement, you must be in a method, and you must have selected Studio Assist and [Option Explicit](#GSTUDIO_environ_options). To be listed, a variable must not begin with %, must not be a parameter or in the public list, and must not have been declared already.

If you type $$$, available macros are listed as follows: User-defined macros are listed if they are defined in the current file and if they are defined in an include file and, within the include file, they are preceded by a line beginning with three slashes, ///. System-defined macros are listed if the current file is a class file.

Following a partial member name, Studio displays a list of matching members as follows: If the partial entry begins with double-quotes (or a single quote), the popup contains only members whose names must be quoted in the program; that is, they contain spaces or other non-alphanumeric characters. If the partial entry does NOT begin with double-quotes, the popup contains only members whose names do not need to be quoted. If Studio Assist is triggered directly after a period, the popup contains all member names.

**Parsing delay. Check if parsing slow. Uncheck if line flashing.** If **Syntax Check on Change** and **Parsing delay** are both enabled and you are entering text faster than the parser can reparse, the text flashes between black and the parsed color. If the text is flashing, disable **Parsing Delay** by clearing this option or pressing **Ctrl+Alt+O**. Response may slow slightly since every keystroke causes a reparse, but the flashing stops. This switch needs to be set at the start of each Studio session.

Studio Assist provides code completion and assistive popups for RESTSpec XData blocks.

**Colors**

The Studio syntax checker uses a different coloring scheme for each language it supports. This option lets you specify the colors used to highlight syntactic elements when Studio syntax coloring is enabled.

To change the color used by the Studio Editor for a specific syntax element, do the following in the **Options** dialog, **Appearance** tab:

1. Select a language (such as ObjectScript) from the available options.
2. Select a syntax element (such as comments).
3. Select the desired foreground (and background color) color.
4. Select **Apply** to use the new color scheme.

  **Reset** reverts the selected syntax element to its default color.

  **Reset All** reverts all syntax colors to their default values.

> [!NOTE]
> You can also change the color for a particular syntax element by right-clicking it in the editor window and selecting **Set Syntax Color.**

**Keyword Expansion Case**

  This feature only applies to ObjectScript routines.

  Specifies the case (**Use Current Case**, **Uppercase**, **Lowercase**, or **Mixed Case**) used to expand ObjectScript commands when you select **Edit > Advanced > Expand Commands**. Set this option, highlight the code you want to expand, then select **Edit > Advanced > Expand Commands**. This also applies if you are compressing commands.

**Indentation**

  Defines characteristics of automatic indentation.

- **Basic**: If enabled, if a line begins with a tab, a space, or any combination of spaces and tabs, when you press Enter, the next line is started automatically with the same combination of spaces and tabs.
- **User-defined ('/t' for tab)**

  If enabled, you can specify any characters that you would like to be automatically entered at the start of each subsequent line. For example, if you enter the set of characters `\t.#/;` (tab, dot, pound, slash, semi-colon) and if a line begins with any of these characters or any combination of these characters, when you press Enter, the next line is started automatically with the same combination of characters.

- **None**: No automatic indentation is provided.

**Comment**

  Displays a table of comment delimiters for Studio document types. Select in a cell to enter a delimiter. Highlight a block of text in a Studio document and press **Ctrl + Alt + /** to delimit the block with Multi-Start and Multi-End characters.

**View**

  Controls the display of some items.

- **Show Special Characters**: If enabled, the editor displays newline and tab characters using special symbols.
- **Show Line Numbers**: If enabled, the editor displays line numbers.
- **Convert tabs to spaces**: If enabled, the editor converts tabs to spaces.
- **Cloudy background color for generated files**: If enabled, the editor displays generated files with a greyed background color to differentiate them from user-created files.
- **Tab Size**: Specifies the size of a tab by number of spaces.

<a id="GSTUDIO_Options_Class"></a>

### 18.3 Compiler Options

These options affect how Studio compiles your code. There are two pages, **Flags and Optimization** and **Behavior**.

**Flags and Optimization**

This page includes 3 sections: **Compile Flags**, **Optimization Level**, and **Flags**.

The **Compile Flags** section includes **Keep Generated Source Code**: If enabled, specifies that the compiler should not delete any intermediate source code (routines) that it creates as a consequence of compiling.

**Compile Dependent Classes**: If enabled, the compiler compiles all of a class' dependent subclasses.

**Skip Related Up-to-date Documents**: If enabled, this sets the Do not compile up-to-date documents flag and the compiler does not compile related documents that have not been modified since their last compilation. The document that is current in the editor is always, however, recompiled.

**Compile In-use Classes**: If enabled, the compiler compiles a class even if there currently are instances of the class in active use.

In the **Optimization Level** section, you can set the level of optimization to improve execution speed. If optimization is enabled, the compiler reorganizes the code for maximum benefit, including the copying of expressions between classes to eliminate method calls. Levels are:

- **No optimization**: Recommended during development. It does not recompile dependent classes and it keeps a strong correspondence between source and object code so it is easier to read and debug.
- **Optimize properties**: Optimizes any reference to `..property`  to the instance variable reference (for simple properties described by datatypes where the **get**/**set** method is not overridden).
- **Optimize within class and calls to library classes**: Optimizes classes, as well as calls to system (`%` ) classes (as code may be extracted and moved during the process). Incremental compile no longer works for optimized classes.

  In the **Flags** field, enter compiler flags you want used.

  To see this list of flags in the terminal, enter: `d ##class(%SYSTEM.OBJ).ShowFlags()`

  To see a list of qualifiers, enter: `d ##class(%SYSTEM.OBJ).ShowQualifiers()`

| Flag | Effect |
| --- | --- |
| a | Include application classes. This flag is set by default. |
| b | Include sub classes. |
| c | Compile. Compile the class definition(s) after loading. |
| d | Display. This flag is set by default. |
| e | Delete extent. |
| h | Generate help. |
| I | Validate XML export format against schema on Load. |
| k | Keep source. When this flag is set, source code of generated routines is kept. |
| l | Lock classes while compiling. This flag is set by default. |
| p | Percent. Include classes with names of the form %*. |
| r | Recursive. Compile all the classes that are dependency predecessors. |
| s | Process system messages or application messages. |
| u | Update only. Skip compilation of classes that are already up-to-date. |
| v | Include classes that are related to the current class in the way that they either reference<br>to or are referenced by the current class in SQL usage. |

> [!NOTE]
> Flags may be turned off by preceding them with a dash (-).

**Behavior**

- **Before Compile**: You can choose a default behavior for Studio to take when you select **Compile**. You can select that, before compiling, Studio will **automatically save all modified documents**, **prompt to save modified documents**, or **do not save modified documents**.
- **Compile Routine on Save** Select this option to have the system compile any modified routines when you select **Save**. By default, this option is turned off.

<a id="GSTUDIO_options_sql"></a>

### 18.4 SQL Options

Use these options if you primarily use Studio to create classes that map onto existing legacy data.

**Legacy Mode: Enable Legacy SQL Mode For Classes**

If enabled, the other default settings on this tab are enabled. This option effects only how Studio wizards operate; it does not affect the runtime behavior of applications.

**Default Storage Type**: Specifies the storage class used when the New Class wizard creates a new class.

**Default $Piece Separator**: Specifies the default data delimiter used when defining a mapping to legacy data structures.

**Default Collation**: Specifies the default index collation used when defining a mapping to legacy data structures.

**Private Row ID**: Specifies whether new classes should have their [SqlRowIdPrivate](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=ROBJ_class_SqlRowIdPrivate) flag set by default.

**Automatically Generate Row ID**: Automatically creates a row id field when mapping data to existing storage structures.

<a id="GSTUDIO_look_options"></a>

### 18.5 Studio Look Options

Select a theme from the list to change the color scheme of Studio using this option.

<a id="GSTUDIO_schema_wizard"></a>

## 19 Using the XML Schema Wizard

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

Studio add-ins (such as the one described on this page) are still included with installations of InterSystems IRIS. These add-ins can be launched within a [VS Code ObjectScript development environment](GVSCO.md#GVSCO_intro) by opening the [Server Actions](GVSCO.md#GVSCO_serveractions_perform) menu and selecting **Open Studio Add-In...**.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

Studio provides a wizard that you can use to generate XML-enabled classes from an XML schema.

<a id="GSTUDIO_schema_wizard_using"></a>

### 19.1 Using the Wizard

To use the XML Schema Wizard:

1. Select **Tools** > **Add-Ins** > **XML Schema Wizard**.
2. On the first screen, you specify the XML schema to use. Do one of the following:
  - For **Schema File**, select **Browse** to select an XML schema file.
  - For **URL**, specify the URL of the schema.
3. Select **Next**.

  The next screen displays the schema so that you can verify that you have chosen the correct one.

4. Optionally select the following options:
  - **Keep Empty Classes**, which specifies whether to keep unused classes that have no properties. If you select this option, such classes are not removed at the end of the wizard; otherwise, they are removed.
  - **Create No Array Properties**, which controls whether the wizard generates array properties. If you select this option, the wizard does not generate array properties but instead generates another form.
  - **Generate XMLNIL property parameter for nillable elements**, which controls whether the wizard specifies the *XMLNIL* property parameter for applicable properties in the generated classes.

    This option applies to each property that corresponds to an XML element that is specified with `nillable="true"`. If you select this option, the wizard adds `XMLNIL=1` to the property definition. Otherwise, it does not add this parameter.

  - **Generate XMLNILNOOBJECT property parameter for nillable elements**, which controls whether the wizard specifies the *XMLNILNOOBJECT* property parameter for applicable properties in the generated classes.

    This option applies to each property that corresponds to an XML element that is specified with `nillable="true"`. If you select this option, the wizard adds `XMLNILNOOBJECT=1` to the property definition. Otherwise, it does not add this parameter.

5. Select **Next**.

  The next screen displays some basic information on options about the classes to generate.

6. On this screen, specify the following options:
  - Optionally select **Compile generated classes** if you want the wizard to compile the generated classes.
  - Optionally select **Add NAMESPACE Class Parameter** to specify the *NAMESPACE* parameter. In this case, *NAMESPACE* is set to the value of the targetNamespace in the schema.

    If you leave this option clear, *NAMESPACE* is not specified.

    It is recommended to select this option in all cases, because every XML-enabled class should be assigned to an XML namespace. (For backward compatibility, however, it is possible to leave this option clear.)

  - If you want the generated classes to be persistent classes, select **Create Persistent Classes**. Then the classes extend `%Persistent`.

    You can change this later in the wizard for individual classes.

  - If you generate persistent classes, you have options to determine how to handle a <complexType> A that consists of a <sequence> of another <complexType> B. When the wizard generates a persistent class containing property A, there are three possible forms for this property. It can be defined as a list of objects, as a one-to-many relationship (the default), or as a parent-child relationship. The options are summarized in the following table:

| Use Relationships<br>for Collection<br>Properties in<br>Persistent Classes | Add index to<br>many-one<br>relationship | Use parent-child<br>relationship | Form of the<br>generated property<br>A |
| --- | --- | --- | --- |
| selected (default) | not selected | not selected | One-to-many<br>relationship with no<br>index |
| selected (default) | selected | not selected | One-to-many<br>relationship with index<br>on the many side |
| selected (default) | This option is ignored if<br>you select Use<br>parent-child relationship | selected | Parent-child<br>relationship |
| not selected | not selected | not selected | List of objects |

    Also, if **Use parent-child relationship** is *not* selected, optionally select the option **Add %OnDelete method to classes** **in order to cascade deletes**. If you select this option, when the wizard generates class definitions, it includes an implementation of the `%OnDelete()` callback method in those classes. The generated `%OnDelete()` method deletes all persistent objects that are referenced by the class. Do not select this option if you do select **Use parent-child** **relationship**; a parent-child relationship already provides similar logic.

> [!NOTE]
> If you modify the generated classes, be sure to modify the `%OnDelete()` callback method as needed.

  - If you generate persistent classes, the wizard can add a transient property to each object-type class so that you can project an InterSystems IRIS internal identifier for the objects. The choices are as follows:
    - **None** — If you select this option, the wizard does not add any of the properties described here.
    - **Use Id** — If you select this option, the wizard adds the following property to each object-type class:

      ```objectscript
      Property %identity As %XML.Id (XMLNAME="_identity", XMLPROJECTION="ATTRIBUTE") [Transient];
      ```

    - **Use Oid** — If you select this option, the wizard adds the following property to each object-type class:

      ```objectscript
      Property %identity As %XML.Oid (XMLNAME="_identity", XMLPROJECTION="ATTRIBUTE") [Transient];
      ```

    - **Use GUID** — If you select this option, the wizard adds the following property to each object-type class:

      ```objectscript
      Property %identity As %XML.GUID (XMLNAME="_identity", XMLPROJECTION="ATTRIBUTE") [Transient];
      ```

  - The table at the bottom lists XML namespaces in the schema. Here, specify the package to contain the classes for the XML namespace shown in that row. To do so, specify a package name in the **Package Name** field for that row.
7. Select **Next**.
8. On the next screen, specify the following options:
  - **Java Enabled** — If you select this option, each class includes a Java projection.
  - **Data Population** — If you select this option, each class extends `%Populate` in addition to `%XML.Adaptor`.
  - **SQL Column Order** — If you select this option, each property specifies a value for the SqlColumnNumber keyword, so that the properties have the same order in SQL that they have in the schema.
  - **No Sequence Check** — If you check this option, the wizard sets the *XMLSEQUENCE* parameter to 0 in the generated classes. This option is useful in some situations in which your XML files do not have elements in the same order as the XML schema.

    By default, the *XMLSEQUENCE* parameter is set to 1 in the generated classes. This ensures that the properties are included within the class definition in the same order as in the schema.

  - **XMLIGNORENULL** — If you select this option, the wizard adds `XMLIGNORENULL=1` to the class definitions. Otherwise, it does not add this parameter.
  - **Use Streams for Binary** — If you select this option, the wizard generates a property is of type `%Stream.GlobalBinary` for any element of type `xsd:base64Binary`. If this option is clear, the property is of type `%xsd.base64Binary` instead.

    Note that the wizard ignores any *attributes* of type `xsd:base64Binary`.

  - Below the check boxes, the table lists the classes that the wizard will generate. For each class, make sure that **Extends/Type** is set appropriately. Here you choose one of the following:
    - **Persistent** — If you select this option, the class is a persistent class.
    - **Serial** — If you select this option, the class is a serial class.
    - **Registered Object** — If you select this option, the class is a registered object class.

All generated classes also extend `%XML.Adaptor`.

  - In the right column of the table, select **Index** for each property that should be indexed.
9. Select **Finish**.

The wizard then generates the classes and, if requested, compiles them.

For properties of these classes, if the corresponding element in the schema has a name that starts with an underscore (`_`), the name of the property starts with a percent sign (`%`).

<a id="GSTUDIO_schema_wizard_seealso"></a>

### 19.2 See Also

- [Generating Classes from XML Schemas](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GXML_schema_wizard)

<a id="GSTUDIO_xslt_wizard"></a>

## 20 Using the XSL Transform Wizard

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

Studio add-ins (such as the one described on this page) are still included with installations of InterSystems IRIS. These add-ins can be launched within a [VS Code ObjectScript development environment](GVSCO.md#GVSCO_intro) by opening the [Server Actions](GVSCO.md#GVSCO_serveractions_perform) menu and selecting **Open Studio Add-In...**.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

Studio provides a wizard that performs an XSLT transformation, which is useful when you want to quickly test a style sheet or your custom XSLT extension functions.

<a id="GSTUDIO_xslt_wizard_using"></a>

### 20.1 Using the Wizard

To use the XSLT Transform Wizard:

1. Select **Tools** > **Add-Ins** > **XSLT Transform Wizard**.
2. Specify the following required details:
  - For **XML File**, select **Browse** to select the XML file to transform.
  - For **XSL File**, select **Browse** to select the XSL style sheet to use.
  - For **Render As**, select either **Text** or **XML** to control how the transformation is displayed.
3. If you have created a subclass of `%XML.XSLT.CallbackHandler` that you want to use in this transformation, specify the following details:
  - For the first drop-down list in **XSLT Helper Class**, select a namespace.
  - For the second drop-down list in **XSLT Helper Class**, select that class.
4. Select **Finish**.

  The bottom of the dialog box displays the transformed file. You can copy and paste from this area.

5. To close this dialog box, select **Cancel**.

<a id="GSTUDIO_xslt_wizard_seealso"></a>

### 20.2 See Also

- [Performing XSLT Transformations](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GXML_xslt)

<a id="GSTUDIO_soapwizard"></a>

## 21 Using the SOAP Wizard

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

Studio add-ins (such as the one described on this page) are still included with installations of InterSystems IRIS. These add-ins can be launched within a [VS Code ObjectScript development environment](GVSCO.md#GVSCO_intro) by opening the [Server Actions](GVSCO.md#GVSCO_serveractions_perform) menu and selecting **Open Studio Add-In...**.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

Studio provides a wizard that you can use to generate web service classes, web client class, or both from a WSDL.

> [!NOTE]
> If you have enabled a proxy server, Studio uses it when communicating from templates such as the SOAP Wizard.

<a id="GSTUDIO_soapwizard_using"></a>

### 21.1 Using the Wizard

To use the SOAP wizard:

1. In Studio, click **Tools** > **Add-ins** > **SOAP Wizard**.
2. On the first screen of the **SOAP Wizard**, specify the location of the WSDL and the SSL configuration required to access it:
  a. Click **URL** or **FILE** to indicate the format of the WSDL.
  b. Type the WSDL URL, or browse to the WSDL file.
  c. If you specify a URL that requires SSL authentication (that is, if the URL begins with `https`), do the following:
    1. Select an SSL configuration from the **SSL Configuration** drop-down list.

> [!IMPORTANT]
> The **SSL Configuration** field specifies only the SSL configuration that the wizard uses to access the WSDL.

    2. Optionally, clear the **When making an SSL connection check that the server identity in the server certificate** **matches the name of the system being connected to** check box.

      When the check box is selected, the wizard determines whether the certificate server name matches the DNS name used to connect to the server. If the names do not match, the connection is not permitted. This default behavior prevents man in the middle attacks and is described in [RFC 2818](https://datatracker.ietf.org/doc/html/rfc2818), section 3.1. You can also see [RFC 2595](https://datatracker.ietf.org/doc/html/rfc2595), section 2.4 for more information.

  d. Click **Next**.

    The wizard attempts to access and display the WSDL.

    If the wizard is unsuccessful, an error appears.

> [!TIP]
> If the wizard cannot access the WSDL URL after several attempts, you can save the WSDL as a file and browse to it instead.

    If the wizard is successful, the **Step 2** screen appears.

  e. If the WSDL URL requires password authentication, specify your credentials:
    1. Select the type of credentials to use:
      - For InterSystems IRIS credentials, select **InterSystems IRIS user name and password**.
      - For HTTP Basic authentication credentials, select **HTTP authentication user name and password**.
    2. Fill in the **Username** and **Password** fields.
    3. Click **Try Again**.

      The wizard does not save your entries.

      If the username and password are valid, the **Step 2** screen appears.

3. On the **Step 2** screen of the **SOAP Wizard**, specify how the wizard generates classes from the WSDL:
  a. Configure the settings in the **Options to control class generation and compilation** area.

    For descriptions of the settings, see [SOAP Wizard Options to Control Class Generation and Compilation](#GSTUDIO_soapwizard_class_options).

  b. Click **Next**.

    The **Step 3** screen appears.

4. On the **Step 3** screen of the **SOAP Wizard**, specify how the wizard packages the classes it generates from the WSDL:
  a. Configure the settings at the top of the screen to determine how the wizard generates class packages from the XML namespaces in the WSDL.

    For descriptions of the settings, see [SOAP Wizard Options for XML Namespaces](#GSTUDIO_soapwizard_xml_options).

  b. Optionally edit the class package names.

    For information about the **Package Name** fields, see [SOAP Wizard Rules for Class Package Names](#GSTUDIO_soapwizard_package_names).

  c. Click **Next**.

    The wizard generates, compiles, and lists the classes. Then, the **Step 4** screen appears.

> [!NOTE]
> If the name of an element in the schema begins with an underscore (`_`), then properties of the class generated for the element begin with a percent sign (`%`).

5. Click **Finish**.

<a id="GSTUDIO_soapwizard_class_options"></a>

### 21.2 SOAP Wizard Options to Control Class Generation and Compilation

The **Step 2** screen of the SOAP wizard includes the following options, which enable you to specify the types of classes that the wizard generates from the WSDL.

**Create Client for Web Service**

Indicates whether the wizard generates proxy classes that function as a client for the web service defined by the WSDL.

**Create Web Service**

Indicates whether the wizard generates classes that function as an InterSystems IRIS web service based on the WSDL.

**Compile generated classes**

Indicates whether the wizard compiles classes after generating them.

If you select **Compile generated classes**, you can control the behavior of the compiler by specifying flags in the **Compile flags** field. For more information, execute the following command:

```objectscript
 Do $System.OBJ.ShowFlags()
```

**Class Type**

Specifies the type of classes that the wizard generates from the WSDL. You can select one of the following options:

- **Persistent** — Specifies that the classes inherit from `%Persistent`, and collections are defined as lists.
- **Persistent using one-many relationships** — Specifies that the classes inherit from `%Persistent`, and collection properties are defined as one-to-many relationships.
- **Persistent using indexed one-many relationships** — Specifies that the classes inherit from `%Persistent`, collection properties are defined as one-to-many relationships, and InterSystems IRIS defines an index for each relationship.
- **Persistent using parent-child for relationships** — Specifies that classes inherit from `%Persistent`, and any collection properties are defined as parent-child relationships.
- **Serial** — Specifies that classes inherit from `%SerialObject`.
- **Registered** — Specifies that classes inherit from `%RegisteredObject`.

**Add %OnDelete method to classes in order to cascade deletes**

For persistent class types, indicates whether to implement the `%OnDelete()` callback method for each generated class definition. Do not use this option if you select **Persistent using parent-child for relationships**.

The generated `%OnDelete()` method deletes all persistent objects that are referenced by the class.

If you modify the generated classes, be sure to modify the corresponding `%OnDelete()` callback methods as needed.

**Proxy Class Package**

Package name for the web client and any generated classes.

The default package name is the service name.

If you specify an existing package name, the tool overwrites any existing class that has the same name as a newly generated class by default.

**Create Business Operation**

Indicates whether to generate a business operation and related request and response message classes, which you can use in a production.

If you select **Create Business Operation**, you must specify the following values:

- **Business Operation Package** — Package name for the business operation class.
- **Request Package** — Package name for the request message class.
- **Response Package** — Package name for the response message class.

<a id="GSTUDIO_soapwizard_xml_options"></a>

### 21.3 SOAP Wizard Options for XML Namespaces

The Step 3 screen of the SOAP wizard includes the following options, which enable you to configure the class packages generated from the WSDL:

**Add NAMESPACE class parameter**

Indicates whether the generated type class will include the *NAMESPACE* class parameter set equal to the namespace of the web service.

- If the WSDL explicitly indicates the namespace to which a given type belongs, **Add NAMESPACE Class** **Parameter** is selected and grayed out. In this case, the generated type class includes the *NAMESPACE* class parameter set equal to that namespace.
- If the WSDL does not indicate the namespace for a given type, you can select or clear **Add NAMESPACE Class** **Parameter**.

**Use unwrapped message format for document style web methods**

Indicates whether to use an unwrapped message format for the methods in the generated web client. This option affects only methods that have SoapBindingStyle equal to `"document"`.

If either of the following statements are true of the WSDL, select this check box:

- The `<message>` elements contain multiple parts.
- The types used by the response messages belong to multiple namespaces.

  Alternatively, the wizard fails and displays an error message such as the following:

  ```
  ERROR #6425: Element 'wsdl:binding:operation:msg:input' - message 'AddSoapOut'
  Message Style must be used for document style message with 2 or more parts.
  ```

**Do not create array properties**

  Indicates whether the wizard generates array properties.

  If you select this option, the wizard does not generate array properties but instead generates another form.

**Generate XMLNIL property parameter for nillable elements**

Indicates whether the wizard specifies the *XMLNIL* property parameter for applicable properties in the generated classes.

This option applies to each property that corresponds to an XML element that is specified with `nillable="true"`. If you select this option, the wizard adds `XMLNIL=1` to the property definition. Otherwise, it does not add this parameter.

**Generate XMLNILNOOBJECT property parameter for nillable elements**

Indicates whether the wizard specifies the *XMLNILNOOBJECT* property parameter for applicable properties in the generated classes.

This option applies to each property that corresponds to an XML element that is specified with `nillable="true"`. If you select this option, the wizard adds `XMLNILNOOBJECT=1` to the property definition. Otherwise, it does not add this parameter.

**Set XMLSEQUENCE parameter to 0**

Indicates whether the wizard sets the *XMLSEQUENCE* class parameter in the generated classes to `0`.

By default, the wizard sets this parameter to 1 in the generated classes, which ensures that the classes respect the order of elements as given in the schema in the WSDL. This value is useful when the schema has multiple elements of the same name within a given parent.

**Generate XMLIGNORENULL parameter set to 1**

Indicates whether the wizard specifies the *XMLIGNORENULL* class parameter in the generated classes.

If you select this option, the wizard adds `XMLIGNORENULL=1` to the class definitions, including the generated web client (or web service). Otherwise, it does not add this parameter.

**Use Streams for Binary**

Indicates whether the wizard generates a property of type `%Stream.GlobalBinary` for each element of type `xsd:base64Binary`.

If you select this option, the generated properties are of type `%Stream.GlobalBinary`. Alternatively, the properties are of type `%xsd.base64Binary`.

The wizard ignores any *attributes* of type `xsd:base64Binary`.

**Specify SECURITYIN class parameter**

Specifies the value of the *SECURITYIN* class parameter in the generated client class.

If you are using Web-Services security, use `REQUIRE` or `ALLOW`, depending on whether you want the client to require the elements or simply validate them. Otherwise, `IGNORE` or `IGNOREALL` is generally suitable.

The *SECURITYIN* parameter is ignored if there is a security policy in an associated (and compiled) configuration class.

<a id="GSTUDIO_soapwizard_package_names"></a>

### 21.4 SOAP Wizard Rules for Class Package Names

The SOAP Wizard applies the following rules for class package names:

- The packages specified in the **Web Client Package** and **Web Service Package** fields contain the main generated web client or web service class. These values are initialized by your entry in the previous page of the wizard.
- If the wizard generates a policy class as well (because the WSDL contains WS-Policy information), that class is in the same package by default. To specify a different package, specify a value for **Configuration Sub-Package**.

  By default, the class name is the web client or service name, with `Config` appended to it. If you specify a value for **Configuration Sub-Package**, then this generated class has the same name as the web client or service (but is in the given subpackage instead).

- For any supporting classes that are generated, the wizard detects all the namespaces used in the WSDL. By default, it organizes the generated classes into packages, with one package for each namespace.

  Optionally edit these package names.

  Not all namespaces necessarily correspond to generated classes. For example, the WSDL used in this example uses the namespaces `https://schemas.xmlsoap.org/wsdl`, `https://schemas.xmlsoap.org/wsdl/mime`, and `https://schemas.xmlsoap.org/wsdl/soap`. No generated classes are in these namespaces in this case, and the corresponding packages are not generated.

<a id="GSTUDIO_soapwizard_seealso"></a>

### 21.5 See Also

- [Projecting Objects to XML](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GXMLPROJ)
- [Creating Web Services and Web Clients](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSOAP)
- [Creating Web Services and Web Clients in Productions](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ESOAP)
- [Securing Web Services](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSOAP)

<a id="GSTUDIO_wswcconfig"></a>

## 22 Using the Web Service/Client Configuration Wizard

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

Studio provides a wizard that you can use to create and attach policies (WS-Policy) that apply to InterSystems IRIS web services or web clients.

<a id="GSTUDIO_wswcconfig_using"></a>

### 22.1 Using the Wizard

To use the Web Service/Client Configuration Wizard:

1. Click **File > New...**.
2. On the **General** tab, click **Web Service/Client Configuration**.
3. Click **OK**.

  Studio then displays a dialog box.

4. Select the web service or a web client to which the policies will apply. The wizard lists only the services and clients that are compiled.

  To do so, click either the **Service** or the **Client** drop-down menu as appropriate and then click the web service class or web client class.

5. Click **Next**.

  Studio then displays another dialog box.

6. Optionally edit the configuration class name, which is shown in the second field on this dialog box.

> [!NOTE]
> If this class already exists, this wizard ignores its existing contents and overwrites it. The new class is not created until you reach the end of the wizard.

  The default configuration class name is the web service or client class name, with `Config` appended to it.

7. For details on the rest of this page, see [Security Policy Descriptions](#GSTUDIO_wswcconfig_policies) and [Policy Option Reference](#GSTUDIO_wswcconfig_options).
8. Click **Finish**.

  The wizard creates and saves the class.

9. Review the generated configuration class, which also includes a policy expression that adds timestamps to outbound messages:

  ```
  <sp:IncludeTimestamp/>
  ```

10. Optionally edit the configuration class and re-save it.

You would do this, for example, to add policy alternatives or to fine-tune the policy created by the wizard.

The class is not automatically compiled and the policy is not in effect until the class is compiled.

> [!TIP]
> If you compile the configuration class and then want to disable it, comment out the XData block and recompile it.

<a id="GSTUDIO_wswcconfig_policies"></a>

### 22.2 Security Policy Descriptions

The primary purpose of the wizard is to provide configurable security policies. The choices for **Security Policy** are as follows:

- No Security Policy
- [SSL/TLS Connection Security](#GSTUDIO_wsscconfig_tlsssl)
- [Username Authentication over SSL/TLS](#GSTUDIO_wsscconfig_username_token_tlsssl)
- [X.509 Certificate Authentication over SSL/TLS](#GSTUDIO_wsscconfig_x509_certs_tlsssl)
- [Authentication with Symmetric Keys](#GSTUDIO_wsscconfig_authentication_with_symmetric_key)
- [Symmetric Keys with Endorsing Certificate](#GSTUDIO_wsscconfig_symmetric_keys_with_endorsing_certificate)
- [Mutual X.509 Certificates Security](#GSTUDIO_wsscconfig_mutual_x509)
- [SAML Authorization over SSL/TLS](#GSTUDIO_wsscconfig_saml_tlsssl)
- [SAML with X.509 Certificates](#GSTUDIO_wsscconfig_saml_x509)

The following [section](#GSTUDIO_wswcconfig_options) lists all the policy options.

<a id="GSTUDIO_wsscconfig_tlsssl"></a>

#### 22.2.1 SSL/TLS Connection Security

This policy requires use of HTTP over SSL/TLS (HTTPS) between the web client and the web service. It provides confidentiality and integrity of the data stream, authentication of the server, and optional authentication of the client.

<a id="GSTUDIO_wsscconfig_username_token_tlsssl"></a>

#### 22.2.2 Username Authentication over SSL/TLS

This policy requires the client to send a `<UsernameToken>` (with username and password). This policy also requires HTTP over SSL/TLS (HTTPS), which provides confidentiality and integrity of the data stream, authentication of the server, and optional authentication of the client.

At runtime, the web client must create and add the username token with the default password type. See [Securing Web Services](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSOAP).

<a id="GSTUDIO_wsscconfig_x509_certs_tlsssl"></a>

#### 22.2.3 X.509 Certificate Authentication over SSL/TLS

This policy requires the client to send messages with signed body and timestamp and the X.509 certificate that can verify the signature. WS-Addressing headers, if included, are also signed. This policy also requires HTTP over SSL/TLS (HTTPS), which provides confidentiality and integrity of the data stream, authentication of the server, and optional authentication of the client.

<a id="GSTUDIO_wsscconfig_authentication_with_symmetric_key"></a>

#### 22.2.4 Authentication with Symmetric Keys

This policy requires a single, shared secret key that is used to both sign and encrypt the message. This symmetric key is generated at runtime and is encrypted using the public key of the service’s certificate.

The service can optionally require an encrypted username and password with the default password type for authentication; if you choose this option, the client must add the `<UsernameToken>` at runtime, as described in [Securing Web Services](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSOAP). It is not necessary to manually encrypt the `<UsernameToken>`; InterSystems IRIS automatically encrypts it.

<a id="GSTUDIO_wsscconfig_symmetric_keys_with_endorsing_certificate"></a>

#### 22.2.5 Symmetric Keys with Endorsing Certificate

This policy requires a single, shared secret key that is used to both sign and encrypt the message. This symmetric key is generated at runtime and is encrypted using the public key of the service’s certificate.

The service can optionally require an encrypted username and password with the default password type for authentication; if you choose this option, the client must add the `<UsernameToken>` at runtime, as described in [Securing Web Services](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSOAP). It is not necessary to manually encrypt the `<UsernameToken>`; InterSystems IRIS automatically encrypts it.

This mechanism uses an endorsing client certificate to augment the token associated with the message signature.

<a id="GSTUDIO_wsscconfig_mutual_x509"></a>

#### 22.2.6 Mutual X.509 Certificates Security

This policy requires all peers to sign the message body and timestamp, as well as WS-Addressing headers, if included. It also optionally encrypts the message body with the public key of the peer's certificate.

The service can optionally require an encrypted username and password with the default password type for authentication; if you choose this option, the client must add the `<UsernameToken>` at runtime, as described in [Securing Web Services](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSOAP). It is not necessary to manually encrypt the `<UsernameToken>`; InterSystems IRIS automatically encrypts it.

<a id="GSTUDIO_wsscconfig_saml_tlsssl"></a>

#### 22.2.7 SAML Authorization over SSL/TLS

This policy requires the client to send a SAML token that contains an X.509 certificate or a public key. The corresponding private key signs the message body and timestamp, as well as WS-Addressing headers, if included. This policy also requires HTTP over SSL/TLS (HTTPS), which provides confidentiality and integrity of the data stream, authentication of the server, and optional authentication of the client.

<a id="GSTUDIO_wsscconfig_saml_x509"></a>

#### 22.2.8 SAML with X.509 Certificates

This policy requires the client to send a SAML token. This policy also signs the message body and timestamp, as well as WS-Addressing headers, if included. It also optionally encrypts the message body with the public key of the peer's certificate.

<a id="GSTUDIO_wswcconfig_options"></a>

### 22.3 Policy Option Reference

The predefined policies have many of the same options. The following list provides details on all the options, following the order they are shown in the wizard.

**Establish Secure Session (Secure Conversation)**

*Where applicable:* All security policies.

If you select this option, the web service and web client establish and use a shared, secret security context. Then both parties can generate the same symmetric key and use it for signing, encryption, signature validation, and decryption.

**Require Derived Keys**

*Where applicable:* All security policies.

This option is applicable only if the previous option is also selected. If you select **Require Derived Keys**, then a derived key is used in the messages, rather than the original session key.

**Reliable Message Delivery**

*Where applicable:* All security policies.

This option specifies that the WS-ReliableMessaging protocol must be used when sending messages. This protocol allows SOAP messages to be reliably delivered even in the presence of software component, system, or network failures.

> [!NOTE]
> You can specify parameters in an InterSystems IRIS web service to fine-tune its behavior with WS-ReliableMessaging. See [Securing Web Services](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSOAP).

**SSL Configuration**

*Where applicable:* All policies that use SSL/TLS. Applies only to the client.

SSL/TLS configuration for the client to use.

In all applicable policies, you can either choose an SSL/TLS configuration within the wizard (hardcoding that selection), or you can programmatically select and add one in the web service or client; see [Securing Web Services](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSOAP).

**SSL/TLS Connection Requires Client Certificate**

*Where applicable:* All policies that use SSL/TLS.

Optionally select this option if the SSL/TLS connection requires the client to authenticate itself. See the comments for **SSL Configuration**.

**Encrypt SOAP Body**

*Where applicable:* All policies that do not use SSL/TLS.

Optionally select this to encrypt the SOAP body with the public key of the peer’s certificate.

**Encrypt Before Signing**

*Where applicable:* All policies that do not use SSL/TLS.

Optionally select this to require that the messages are encrypted before being signed. If this option is not selected, the messages are signed and then encrypted.

**Token Protection - Signature must cover the token used to generate the signature**

*Where applicable:* All policies that do not use SSL/TLS.

Optionally select this to require that the message signature is applied to the binary security token that carries the certificate whose associated private key signs the message.

**X.509 Credentials**

*Where applicable:* X.509 Certificate Authentication over SSL/TLS. Applies only to the client.

InterSystems IRIS credential set for the client to use when signing messages. The signature uses the private key in the associated certificate. See the subsection [Credential Sets](#GSTUDIO_wsscconfig_options_credsets).

**Include Encrypted Username Token**

*Where applicable:* Several policies.

Optionally select this to require the client to send an encrypted element that contains a `<UsernameToken>`.

If you choose this option, you must add the `<UsernameToken>` at runtime as described in [Securing Web Services](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSOAP). It is not necessary to manually encrypt the `<UsernameToken>`; InterSystems IRIS automatically encrypts it.

**Protection Token**

*Where applicable:* Policies that use symmetric keys. Applies only to the client.

InterSystems IRIS credential set for the client to use to generate the symmetric key; this should be the certificate of the service. The symmetric key is generated with the public key of the certificate. See [Securing Web Services](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSOAP).

**Endorsing Token**

*Where applicable:* [Symmetric Keys with Endorsing Certificate](#GSTUDIO_wsscconfig_symmetric_keys_with_endorsing_certificate). Applies only to the client.

InterSystems IRIS credential set for the client to use to endorse the protection token. This should be the certificate of the client. See the subsection [Credential Sets](#GSTUDIO_wsscconfig_options_credsets).

**Initiator Token**

*Where applicable:* [Mutual X.509 Certificates Security](#GSTUDIO_wsscconfig_mutual_x509) and [SAML with X.509 Certificates](#GSTUDIO_wsscconfig_saml_x509). Applies only to the client.

InterSystems IRIS credential set for the web client to use. The client uses the associated private key for message signing and sends the initiator token to the service to enable the service to verify signatures and encrypt the response. See the subsection [Credential Sets](#GSTUDIO_wsscconfig_options_credsets).

**Recipient Token**

*Where applicable:* [Mutual X.509 Certificates Security](#GSTUDIO_wsscconfig_mutual_x509) and [SAML with X.509 Certificates](#GSTUDIO_wsscconfig_saml_x509).

InterSystems IRIS credential set for the web service to use. The client uses the public key in the certificate in the recipient token to encrypt the outbound message body. The service uses the associated private key for message signing. See the subsection [Credential Sets](#GSTUDIO_wsscconfig_options_credsets).

**Algorithm Suite**

*Where applicable:* All security policies.

Algorithm suite for the web server and client to use. For details, see section 6.1 in the [WS-SecurityPolicy specification](https://docs.oasis-open.org/ws-sx/ws-securitypolicy/v1.2/ws-securitypolicy.html).

**Strict Security Header Layout**

*Where applicable:* All security policies.

Optionally select this option to enforce a strict layout of security header elements.

**Enable WS-Addressing**

*Where applicable:* All policies.

If you select this option, the web service or web client includes WS-Addressing header elements in outbound messages and expects them in inbound messages.

If you use **Enable WS-Addressing**, InterSystems IRIS uses a default set of WS-Addressing header elements.

Even when you select **Enable WS-Addressing**, you can manually create WS-Addressing header elements and attach them as described in [Securing Web Services](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSOAP); if you do so, the web service or client uses those header elements instead of the default ones.

**Optimize transfer of binary data (MTOM)**

*Where applicable:* All policies.

If you select this option, the web service or web client uses MTOM packaging in outbound messages and expects MTOM packaging in inbound messages.

<a id="GSTUDIO_wsscconfig_options_credsets"></a>

#### 22.3.1 Credential Sets

In many of the policies, you can select an InterSystems IRIS credential set as follows:

- Select a credential set from the **X.509 Credentials** drop-down list.
- Select a credential set by specifying the value of a field in the certificate. To do so, select a field from the **Field** drop-down list and then enter a value in the type-in box.

  The available fields are as follows:

  - **Alias**
  - **SubjectKeyIdentifier**
  - **Thumbprint**
  - **SerialNumber**
  - **IssuerDN**
  - **IssuerName** — Acts as search string for the IssuerDN field. The system selects the first credential set whose IssuerDN field *contains* the given string. (In contrast, if you use IssuerDN, the match must be exact.)
  - **SubjectDN**
  - **SubjectName** — Acts as search string for the SubjectDN field. The system selects the first credential set whose SubjectDN field *contains* the given string. (In contrast, if you use SubjectDN, the match must be exact.)

Or you can programmatically select a credential set. In this case, you also need to package the certificate in a binary security token and add it to the outbound messages.

<a id="GSTUDIO_wswcconfig_seealso"></a>

### 22.4 See Also

- [Creating Web Services and Web Clients](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSOAP)
- [Securing Web Services](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSOAP)

<a id="GSTUDIO_Studiofaq"></a>

## Appendix A: Frequently Asked Questions About Studio

> [!IMPORTANT]
> InterSystems® Studio has been [deprecated](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features). Beginning with version 2024.2, it is no longer included with

installations of InterSystems IRIS®, and it is no longer receiving maintenance updates. An upgrade to InterSystems IRIS 2024.2 or later will remove any Studio installation which is associated with the instance.

The version of InterSystems Studio which was included with InterSystems IRIS 2024.1 is available as a stand-alone component from the InterSystems Software Distribution Platform ([https://downloads.intersystems.com/components](https://downloads.intersystems.com/components)). Select **InterSystems Studio** under **All Components**. Neither upgrades nor new installations of InterSystems IRIS will affect a stand-alone Studio installation.

InterSystems provides the following documentation about Studio 2024.1 for legacy support only. InterSystems recommends that all users develop ObjectScript code using the [InterSystems ObjectScript Extension Pack for Visual Studio Code](GVSCO.md). See [Migrate from Studio](GVSCO.md#GVSCO_fromstudio).

This page answers some common questions about Studio.

**Projects**

**What is a project?**

A project is a collection of class definitions and routines that you can group together for the sake of convenience.

Using projects gives you an easy way to return to your work when you start a Studio session. For example, you can place all the classes related to an application, or part of an application, in a project. When you start Studio, open this project and the Project tab of the Workspace window displays all the classes in a convenient list.

You can also export and import entire projects to and from a single external file, making it easy to save or pass around application code.

**How do I add an item to a project?**

Here are some of the ways to add items to the current project:

- Before opening one or more items (with **File > Open**), select the **Add to Project** check box in the **Open** dialog.
- To add the item in the current editor window to the current project, select **Project > Add Item**.
- In the workspace window, highlight an item, right-click, and select **Add to Project**.

**Can I add something from another namespace to my project?**

No. A project can only contain items that are visible to the current InterSystems IRIS® namespace.

**Can an item belong to multiple projects?**

Yes. A project is a specified set of items (class definitions and routines) that you choose to group together. The items themselves have no link back to the projects they may belong to. There is no limit to how many projects an item can belong to.

**What if I don't want to use projects?**

You are not required to use projects with Studio; you can completely ignore them if you like. To ignore projects, do not add any items to the default project and ignore the prompt asking you if you want to save your project when you exit Studio.

**Can I export a project?**

Yes. Select **Tools > Export > Export Project**. Enter a file name and press **OK**. This exports the entire contents of the current project (including the project definition) to a single XML file.

**How do I delete a project?**

Select **File > Open** to list all your projects. Right-click a project and select **Delete**.

Note that you can use **File > Open** to delete any type of item on the server in this way.

**Opening Files**

**How do I open a class definition?**

To open an existing class definition (that is, one saved on the InterSystems IRIS server), do the following:

1. Make sure you are connected to the InterSystems IRIS namespace and server containing the class definition.
2. Select **File > Open**.
3. In the **Open** dialog, make sure that class definitions are listed by selecting `Class Definitions` (.CLS) or `All` in the **File Types** combo box.
4. Package names are listed in the file list as folders. Select a package name to list all the classes (or subpackages) within the package.
5. Double-click a class name to open it.

Alternatively, you can enter the name of the class you want directly into the filename edit box with a `.cls` extension (such as `Sample.Person.cls`) and select **Open**.

**How do I open a routine?**

To open an existing routine (that is, one saved in the InterSystems IRIS server), do the following:

1. Make sure you are connected to the InterSystems IRIS namespace and server containing the routine.
2. Select **File > Open**.
3. In the **Open** dialog, make sure that routines are listed by selecting either `MAC routines` (.MAC), `INT routines` (.INT), or `All` in the File Types combo box.
4. Double-click a routine name.

Alternatively, you can enter a routine name with extension directly into the filename edit box (such as `MyRoutine.MAC`) and select **Open**.

**How do I open a CSP file?**

You can open a CSP file in the same way that you open a class definition or a routine. The main difference is that the **Open** dialog lists CSP Applications (for example, `/csp/samples`) as folders; select the name of an application to see the CSP pages within it. Using CSP files with InterSystems IRIS is not recommended.

**What does the Show System check box in the Open dialog do?**

If the **Show System** check box is selected, then the **File > Open** dialog lists system items (items whose names start with the `%` character and are stored in the IRISLIB database) along with items in the current namespace.

**Can I use pattern matching in the File > Open dialog?**

Yes. You can use the * character as a wildcard to match any number of any character as you can in a standard **File > Open** dialog. You can use file extensions to filter certain items; for example, *.cls lists all Class Definitions in the selected package. You can use the ? character to match any character. These are Windows pattern matching conventions, not InterSystems IRIS pattern matching.

**How do I open a routine from a different namespace?**

The **File > Open** dialog lists items from the current namespace and server only. To open a routine from a different namespace or server:

1. Select **File > Change Namespace**.
2. Open the desired routine.

**Can I open a** `%` **class?**

Yes. You can list `%` classes (classes whose package name starts with a `%` character and are stored within the IRISLIB database) from the **File > Open** dialog by selecting the **Show System** check box at the bottom.

Studio opens `%` classes as read-only if you open them while connected to a namespace other than %SYS.

**What does File > Connect do?**

Studio maintains a connection to a specific InterSystems IRIS namespace and server. It uses this connection to provide a list of classes (such as for specifying property types, super classes, etc.). It also uses this connection for debugging. **File >** **Connect** lets you connect to a different server.

**Debugging**

**How do I start the debugger?**

You can connect the debugger to a target process in of the following ways:

- Define a debugging target (name of program or routine to debug) for the current project with **Project > Settings**. Then select **Debug > Go** to start the target program and connect to its server process.
- Select **Debug > Attach** to select from a list of running processes on an InterSystems IRIS server.

For more details, refer to [Using the Studio Debugger](#GSTUDIO_Debugger).

**How can I debug a class?**

The Studio debugger lets you step through the execution of programs running on an InterSystems IRIS server. These programs can include INT files, MAC files, methods within CLS files, server-side methods invoked from Java, or server-hosted applications.

1. To view the INT file during debugging and to save the INT for further review later, set the **Keep Generated Source** **Code** option before you compile your class. This option is located on the **Tools > Options > Compiler > Flags & Optimization** page.
2. Set a breakpoint at the desired location in a class method (or any of the other files mentioned above) by pressing **F9** (toggles breakpoint) on the desired source line.
3. Set a debug target to specify where you want the debugger to begin code execution using **Debug > Debug Target**. Enter the name of the class and the method that you want to step through.
4. Start the debugger with **Ctrl+F5** or **Debug > Go**.

**Can I watch variables?**

Yes. While debugging, enter a variable name (or an expression) in the left-hand column of the Studio Watch Window. Each time the debugger pauses, the variable or expression is reevaluated.

**Editing**

**What do the different colors in the editor mean? Can I change the colors in the editor?**

Studio uses colors to differentiate the syntax elements of a given language.

You can change the colors used for the various syntax elements as follows:

1. Select **Tools > Options > Editor > Colors**.
2. Select a language.
3. Select an element (comment, variable, etc.) — the list of available elements depends on the selected language.
4. Select Foreground and Background colors and select **OK**.

**Why is there a wavy, red line underneath my code?**

The wavy, red line indicates that the underlined code (or possibly code before it) contains syntax errors.

**Does Studio support Kanji and Chinese characters?**

Yes. Studio has complete support for Unicode and Kanji characters.

**Does Studio support Hebrew and Arabic characters?**

Yes. The Studio Editor supports Hebrew and Arabic characters, as well as bidirectional editing.

**Importing Files**

**Can I import class definitions or routines from external files?**

Yes. Select **Tools > Import**.

**What is the difference between Local and Remote files?**

Studio is a client-server application; Studio itself runs on a client system and talks to a server. The server can either be on the same machine or on a remote machine. Studio uses the terms Local and Remote to refer to operating system files (such as when you are importing or exporting) that are stored on the client and server systems, respectively.

If both the client and server are on the same system, there is no difference between Local and Remote.

**Printing**

**Can I print from Studio?**

Yes. Select **File > Print** or **File > Print Preview**.

**Templates**

**What is a Template?**

Templates are a mechanism for creating user-defined Studio add-ins. A template is a program that enters a code fragment into the current document at the current cursor point. You can customize the code fragment to your needs. See [Using Studio Templates](#GSTUDIO_Templates) for more information.

**Is there a list of available Templates?**

Yes. Select **Tools > Templates > Templates**.

**Can I create a new Template?**

Yes. See [Using Studio Templates](#GSTUDIO_Templates).

**Multiuser Support**

**Does Studio support development by multiple users?**

Yes. You can do this in several ways:

- Set up a common InterSystems IRIS server system and have all developers store their code on it.
- Use local InterSystems IRIS servers (on the developer's system) and store source code in a source control system as exported XML files. See [Integrating InterSystems IRIS with Source Control Systems](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=ASC) for more information.

**What happens if I try to open a class (or routine) that someone else is editing?**

Studio displays a dialog stating that the class (or routine) is in use by someone else and asks you if you want to open it in read-only mode.

**What if someone wants to edit a super class of a class that I am working on?**

Studio does not prevent another developer from modifying the super class of a class you are working on.

While Studio could take out locks on all subclasses whenever a class is opened for editing, in practice this would be annoying and unwieldy. Instead, a development team needs to work out rules and procedures for defining and modifying super classes. This is similar to how development teams in other languages (for example, Java) usually work with class definitions in source control systems.

**Classes**

**How do I create a new class?**

Use the **File > New** and select Class Definition. This invokes the New Class Wizard.

For more details, see [Class Definitions](#GSTUDIO_Classes).

**Can I see the source code generated for my class?**

Yes. You can see all the source code generated by the Class Compiler with **View > View Other Code** (available when the current window contains a class definition).

Make sure that the **Keep Generated Source Code** option is set before you compile your class. This option is located on the **Tools > Options > Compiler > Flags & Optimization** page.

**When I try to compile my class, Studio says it is up-to-date and does not need to be compiled. Can I force a compile** **to happen?**

Yes. Turn off the **Skip related up-to-date documents** option. This option is located on the **Tools > Options > Compiler > Flags** **& Optimization** page.

**Routines**

**How do I create an INT routine?**

Create a new ObjectScript routine by selecting **File > New** and then save the new routine using a name with a `.INT` extension. You can create an include (`.INC`) file in the same fashion.

**SQL**

**How do I define an SQL View?**

Studio does not include a mechanism for defining SQL views. To do this, as well as other SQL tasks, use the Management Portal.

**Source Control**

**Does Studio integrate with external Source Control systems?**

Yes. For details, see [Integrating InterSystems IRIS with Source Control Systems](https://docs.intersystems.com/iris20241/csp/docbook/DocBook.UI.Page.cls?KEY=ASC).

**Compatibility**

**Can I run Studio on Linux?**

The Studio client only runs on Windows platforms. You can use a Windows-client to talk to any server. You can also use a partition manager, such as VMWARE, to run both Windows and Linux partitions on your development system and run Studio in the Windows partition with InterSystems IRIS running in the Linux partition. The only trick is to configure your networking so that the Windows partition can talk to the Linux partition via TCP/IP. Studio can also run under Windows on an Intel-based Macintosh.

**Studio Implementation**

**Why doesn't Studio use the licensed components of Microsoft Visual Studio?**

There are several reasons why Studio was built from the ground up instead of licensing or extending Visual Studio:

- The Studio editor uses advanced parsing technology not available within the Microsoft Studio framework.
- Microsoft cannot guarantee the compatibility of future versions of Visual Studio.

**Why wasn't the Studio interface developed using Java?**

At this time, the only way to get acceptable performance for the Studio editor is to use direct calls to the Windows API. While there are syntax-coloring editors developed using Java, they do not offer the sophisticated multi-language parsing used by Studio and they typically require very high performance computers for decent performance.
