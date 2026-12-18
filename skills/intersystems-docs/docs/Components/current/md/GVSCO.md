---
id: GVSCO
title: Use Visual Studio Code as a Development Environment for InterSystems Applications
product: Components
version: current
release: ""
doc_date: 2026-12-16
pages: 112
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GVSCO.pdf
source_url: "https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=GVSCO"
generated_by: pdf2md.py 1.0.0
---

# Use Visual Studio Code as a Development Environment for InterSystems Applications

## Contents

- [1 Introduction](#1-introduction)
- [2 Key Concepts for New Users of VS Code](#2-key-concepts-for-new-users-of-vs-code)
  - [2.1 Settings](#GVSCO_vscodenotes_settings)
  - [2.2 Workspaces](#GVSCO_intro_vscodenotes_workspaces)
  - [2.3 The Command Palette](#GVSCO_intro_vscodenotes_palette)
- [3 Set Up Your Development Environment to Use the InterSystems ObjectScript Extension Pack](#3-set-up-your-development-environment-to-use-the-intersystems-objectscript-extension-pack)
  - [3.1 Install VS Code](#GVSCO_install_vscode)
  - [3.2 Install the InterSystems ObjectScript Extensions](#GVSCO_install_extensions)
  - [3.3 Configure API Communication](#GVSCO_install_webserver)
    - [3.3.1 The Web Server](#GVSCO_install_webserver_server)
    - [3.3.2 The /api/atelier Web Application](#GVSCO_install_webserver_app)
  - [3.4 Authorize Access](#GVSCO_install_auth)
    - [3.4.1 Optional: Configure OAuth 2.0 Authentication](#GVSCO_install_auth_oauth)
- [4 Get to Know the User Interface for the InterSystems ObjectScript Extension Pack](#4-get-to-know-the-user-interface-for-the-intersystems-objectscript-extension-pack)
  - [4.1 Editor Enhancements](#GVSCO_ui_editor)
  - [4.2 Explorer View Context Menu Enhancements](#GVSCO_ui_explorer)
  - [4.3 InterSystems View Container](#GVSCO_ui_cosview)
    - [4.3.1 InterSystems Servers](#GVSCO_ui_cosview_server)
    - [4.3.2 ObjectScript Explorer](#GVSCO_ui_cosview_explorer)
  - [4.4 Open an InterSystems Document by Name](#GVSCO_ui_opendoc)
  - [4.5 ObjectScript Output Channel](#GVSCO_ui_output)
  - [4.6 Server Connection Status Bar](#GVSCO_ui_statusbar)
- [5 Define and Manage Connection Details for Your InterSystems Servers](#5-define-and-manage-connection-details-for-your-intersystems-servers)
  - [5.1 Prerequisites](#GVSCO_serverprofile_prereq)
  - [5.2 Add a New Server Connection Profile](#GVSCO_serverprofile_add)
  - [5.3 Import an Existing Connection Profile from the Windows Registry](#53-import-an-existing-connection-profile-from-the-windows-registry)
  - [5.4 Edit a Connection Profile](#GVSCO_serverprofile_edit)
    - [5.4.1 Establish an HTTPS Connection Using a Self-Signed Certificate](#GVSCO_serverprofile_edit_selfsignedhttps)
  - [5.5 Alternative: Connect to a Server Deployed as a Docker Compose Service](#55-alternative-connect-to-a-server-deployed-as-a-docker-compose-service)
- [6 Connect a Workspace to Your InterSystems Server](#6-connect-a-workspace-to-your-intersystems-server)
  - [6.1 Compare Client-Side and Server-Side Workflows](#GVSCO_connect_workspaces)
    - [6.1.1 Client-Side: Single-Root, Local or Remote File System Folder](#GVSCO_connect_workspaces_client)
    - [6.1.2 Server-Side: Multi-Root, Virtual isfs Folders](#GVSCO_connect_workspaces_server)
  - [6.2 Sign into a Server](#GVSCO_connect_auth)
    - [6.2.1 Manage Signed-In Accounts](#GVSCO_connect_auth_manage)
- [7 Edit Code from a Client File System](#7-edit-code-from-a-client-file-system)
  - [7.1 Connect a Server to a Client-Side Workspace](#GVSCO_clientflow_connect)
  - [7.2 Edit Connection Settings (the settings.json File)](#GVSCO_clientflow_file)
  - [7.3 Export Code from the Server](#GVSCO_clientflow_export)
    - [7.3.1 Export from the ObjectScript Explorer View](#GVSCO_clientflow_export_explorer)
    - [7.3.2 Invoke the ObjectScript: Export Code from Server... Command](#GVSCO_clientflow_export_command)
    - [7.3.3 Extract the Contents of an XML Export File](#GVSCO_clientflow_export_xml)
  - [7.4 Import Edits into the Server](#GVSCO_clientflow_import)
    - [7.4.1 Import from the Explorer View](#GVSCO_clientflow_import_explorer)
  - [7.5 Work with Other Document Types](#GVSCO_clientflow_abstractdocs)
- [8 Edit Code Directly on an InterSystems Server](#8-edit-code-directly-on-an-intersystems-server)
  - [8.1 Add a Virtual Folder to Your Workspace](#GVSCO_serverflow_addfolder)
    - [8.1.1 Configure a Custom Virtual Folder](#GVSCO_serverflow_addfolder_custom)
  - [8.2 Open an InterSystems Document](#GVSCO_serverflow_open)
  - [8.3 Edit Workspace Settings (the .code-workspace File)](#GVSCO_serverflow_workspacefile)
    - [8.3.1 Advanced Workspace Configurations](#GVSCO_serverflow_workspacefile_advanced)
    - [8.3.2 Web Application (CSP) Files](#GVSCO_serverflow_workspacefile_webapp)
    - [8.3.3 Other Filter and Display Options](#GVSCO_serverflow_workspacefile_filters)
  - [8.4 Configure an InterSystems Server to Maintain Folder-Specific Settings](#84-configure-an-intersystems-server-to-maintain-folder-specific-settings)
  - [8.5 Work with Projects](#GVSCO_serverflow_project)
    - [8.5.1 Use the InterSystems Projects Explorer](#GVSCO_serverflow_project_explorer)
    - [8.5.2 Create a Project](#GVSCO_serverflow_project_create)
    - [8.5.3 Modify a Project](#GVSCO_serverflow_project_modify)
    - [8.5.4 Delete a Project](#GVSCO_serverflow_project_delete)
    - [8.5.5 Add a Virtual Folder for a Project](#GVSCO_serverflow_project_edit)
    - [8.5.6 Resolve Project Privilege Errors](#GVSCO_serverflow_project_notes)
- [9 Configure and Perform Server Actions within VS Code](#9-configure-and-perform-server-actions-within-vs-code)
  - [9.1 Perform a Server Action](#GVSCO_serveractions_perform)
    - [9.1.1 Studio Add-ins](#GVSCO_serveractions_perform_addins)
    - [9.1.2 Custom Server-Side Menus (Source Control or Other)](#GVSCO_serveractions_perform_sc)
  - [9.2 Add Custom Options to the Server Actions Menu](#GVSCO_serveractions_addcustom)
- [10 Develop ObjectScript Unit Tests](#10-develop-objectscript-unit-tests)
  - [10.1 Prerequisites](#GVSCO_unittest_prerequisites)
  - [10.2 Setup](#GVSCO_unittest_setup)
    - [10.2.1 How the Extension Locates Your Unit Tests](#GVSCO_unittest_setup_detect)
    - [10.2.2 Autoload Client-Side Resources](#GVSCO_unittest_setup_autoload)
  - [10.3 Run and Debug Your Unit Tests](#GVSCO_unittest_run)
    - [10.3.1 View Test Results](#GVSCO_unittest_run_results)
- [11 Run and Debug Your ObjectScript Code](#11-run-and-debug-your-objectscript-code)
  - [11.1 Create a Debug Configuration](#GVSCO_debug_config)
  - [11.2 Starting a Debugging Session](#GVSCO_debug_start)
  - [11.3 Debug REST Services](#GVSCO_debug_rest)
  - [11.4 Troubleshoot Debugger Issues](#GVSCO_debug_troubleshoot)
  - [11.5 Using the InterSystems Lite Terminal](#GVSCO_debug_websocket)
    - [11.5.1 Troubleshoot InterSystems Lite Terminal Issues](#GVSCO_debug_websocket_debug)
- [12 Back Up and Migrate Code Using XML Export Files](#12-back-up-and-migrate-code-using-xml-export-files)
  - [12.1 Export Documents as an XML File](#GVSCO_xml_export)
  - [12.2 Import Documents from an XML File](#GVSCO_xml_import)
- [13 Low-Code Editors](#13-low-code-editors)
  - [13.1 Supported Editors](#GVSCO_lowcode_supported)
  - [13.2 Open a Low-Code Editor](#GVSCO_lowcode_open)
  - [13.3 How They Work](#GVSCO_lowcode_how)
- [14 Troubleshoot Common Problems Encountered When Editing InterSystems Applications with VS Code](#14-troubleshoot-common-problems-encountered-when-editing-intersystems-applications-with-vs-code)
  - [14.1 Server Connection Issues](#GVSCO_editproblems_connection)
    - [14.1.1 Check the Connection from a Web Browser](#GVSCO_editproblems_connection_check)
    - [14.1.2 Log REST Traffic Between the ObjectScript Extension and Your Server](#GVSCO_editproblems_connection_log)
  - [14.2 HTTP Error Response Body Is Not JSON](#GVSCO_editproblems_nonjson)
  - [14.3 Cannot Save Routine: Illegal Header Line, ROUTINE Header Is Required](#143-cannot-save-routine-illegal-header-line-routine-header-is-required)
- [15 Report an Issue](#15-report-an-issue)
- [Appendix A: Settings Reference](#appendix-a-settings-reference)
  - [A.1 InterSystems Language Server](#GVSCO_settings_langserv)
  - [A.2 InterSystems ObjectScript](#GVSCO_settings_objectscript)
  - [A.3 InterSystems Server Manager](#GVSCO_settings_servermanager)
- [Appendix B: Migrate from Studio](#appendix-b-migrate-from-studio)
  - [B.1 Server-Side Editing](#GVSCO_fromstudio_ssedit)
    - [B.1.1 Replicate the Structure of the Studio Workspace Pane](#GVSCO_fromstudio_ssedit_workspace)
  - [B.2 Server-Side Source Control](#GVSCO_fromstudio_sourcecontrol)
    - [B.2.1 Adapt Web Page User Actions for VS Code](#GVSCO_fromstudio_sourcecontrol_webpageaction)
  - [B.3 Add-in Wizards](#GVSCO_fromstudio_addins)
  - [B.4 Server-Side Projects](#GVSCO_fromstudio_ssprojects)
  - [B.5 Accurate Syntax Coloring](#GVSCO_fromstudio_syntaxcolor)
  - [B.6 Import Server Definitions from Your Windows Registry](#GVSCO_fromstudio_serverdef)
  - [B.7 Load Studio Snippets Command](#GVSCO_fromstudio_snippets)
  - [B.8 Load Studio Syntax Colors Command](#GVSCO_fromstudio_importcolors)
  - [B.9 New File Commands](#GVSCO_fromstudio_newfiles)
  - [B.10 Keyboard Shortcuts](#GVSCO_fromstudio_shortcuts)

<a id="GVSCO_intro"></a>

## 1 Introduction

Visual Studio Code (VS Code) is a free source code editor made by Microsoft for Windows, Linux and macOS. It provides built-in support for JavaScript, TypeScript and Node.js. You can add extensions to provide support for numerous other languages such as C++, C#, Java, Python, PHP, and Go, and runtimes such as .NET and Unity.

The InterSystems® ObjectScript Extension Pack for VS Code enables you to use VS Code to develop and deploy ObjectScript or Python code on an InterSystems server. The pages which follow describe how to install, configure, and use these extensions. These operations require some prior understanding of how to use VS Code. For your convenience, [Useful Information about VS Code](#GVSCO_vscodenotes) introduces those aspects of the VS Code environment which are explicitly referenced in instructions on later pages. For a more comprehensive understanding, consult the official [Visual Studio Code Documentation](https://code.visualstudio.com/docs).

Developing an InterSystems application involves both your local client machine (where you write the code), and an InterSystems IRIS server (where you compile and run the code). Because both resources are required, the available workflows are different from the typical workflow of many languages:

- With [client-side editing](#GVSCO_clientflow), source code files are created on or exported to a client system. Edits are saved locally on the client machine’s file system, where they can be managed using a client-side version control system. Edited code is then imported into an InterSystems IRIS server, where it can be compiled, run, and debugged.
- With [server-side editing](#GVSCO_serverflow), source code files are edited and source controlled directly on one or more InterSystems servers. Source files can then be compiled, run, and debugged on said servers.

[Compare Client-Side and Server-Side Workflows](#GVSCO_connect_workspaces) provides more information about the differences between these two workflows.

For former InterSystems Studio users, the InterSystems ObjectScript extension for VS Code supports Studio Add-ins as well as Studio extensions, as provided by `%Studio.Extension.Base`. If you rely on Studio extensions such as source control hooks, you can continue to use them in VS Code. See [Migrate from Studio](#GVSCO_fromstudio) for more information.

The ObjectScript extension pack is supported by InterSystems Caché® and Ensemble 2016.2 and higher, and all versions of InterSystems IRIS.

> [!NOTE]
> Documentation about the InterSystems ObjectScript extension pack reflects the behavior exhibited by the current versions of the extensions—that is, those which are currently [distributed](#GVSCO_install) by the Visual Studio Marketplace and the Open VSX registry. For the best experience, ensure that you are using the most up-to-date versions of the extensions.

<a id="GVSCO_vscodenotes"></a>

## 2 Key Concepts for New Users of VS Code

The InterSystems® ObjectScript Extension Pack for Visual Studio Code (VS Code) integrates with and extends VS Code to provide a feature-rich environment for connecting to InterSystems servers and developing InterSystems applications using ObjectScript or Python.

To fully leverage the capabilities of these extensions, you must be familiar with the VS Code environment. This page provides an initial orientation to those elements of the VS Code interface to which instructions on subsequent pages regularly refer; for a more comprehensive understanding of how to use VS Code, consult the official [Visual Studio Code Documentation](https://code.visualstudio.com/docs).

<a id="GVSCO_vscodenotes_settings"></a>

### 2.1 Settings

VS Code settings enable you to customize various aspects of its behavior by using the [Settings editor](https://code.visualstudio.com/docs/getstarted/settings#_settings-editor) or by modifying the appropriate settings file. VS Code stores settings at three scopes. Settings which you apply to a more specific scope take precedence over settings which you apply to a more general scope. The three scopes are as follows:

- User — User settings are stored in a `settings.json` file in a location specific to your operating system user account. User settings apply globally to any VS Code session that you open while logged in as a particular operating system user.
- [Workspace](#GVSCO_intro_vscodenotes_workspaces) — Workspace settings are stored in a file (or files) within the workspace directory structure. Workspace settings apply to any actions performed within a workspace. They do not apply to any other workspace context.
- Folder — You can specify specific settings for an individual root folder within a [multi-root workspace](#GVSCO_intro_vscodenotes_workspaces) by using a folder-scoped settings directory or by selecting the folder from the Folder drop down list on the VS Code Settings page. These settings apply to actions performed within that folder. They do not apply to other root folders in the workspace.

The extensions in the ObjectScript extension pack supply additional settings which you can use to configure connections to InterSystems servers and customize VS Code for InterSystems application development. The instructions on the pages which follow describe the use of particular settings as they become relevant to the InterSystems development workflow. For a complete list of the settings which these extensions make available, refer to the [Settings Reference](#GVSCO_settings).

For general information about settings in VS Code, refer to the VS Code documentation’s [User and Workspace Settings](https://code.visualstudio.com/docs/getstarted/settings) page and the [Settings](https://code.visualstudio.com/docs/editor/multi-root-workspaces#_settings) section of the VS Code documentation’s [Multi-Root Workspaces](https://code.visualstudio.com/docs/editor/multi-root-workspaces) page.

<a id="GVSCO_intro_vscodenotes_workspaces"></a>

### 2.2 Workspaces

A VS Code *workspace* consists of the folder (or set of folders) that you use to store and organize your work on a particular project. Workspace folders can be locations on your local filesystem, or they can represent a collection of documents on a remote server. See [https://code.visualstudio.com/docs/editor/workspaces](https://code.visualstudio.com/docs/editor/workspaces) for a detailed introduction to VS Code workspaces.

You can configure your workspace by defining [settings](#GVSCO_vscodenotes_settings) in one of two ways:

- For a workspace which consists of a single root folder (or for a single root folder within a multi-root workspace), you can maintain configuration details as two files stored in a `/.vscode/` folder within the root folder:
  - a [`settings.json` file](#GVSCO_clientflow_file), which contains most of the configuration settings for the folder.
  - a `launch.json` file, which contains debugging configurations. ([Run and Debug](#GVSCO_debug) details how to use this file to debug ObjectScript code.)

This is the default way that the ObjectScript extension pack stores workspace settings for single-root workspaces.

- For a multi-root workspace, you must maintain configuration details in a file with the extension `.code-workspace`, which can be stored anywhere within the workspace. This file is required to define which root folders a multi-root workspace consists of; it can also contain those settings which would otherwise be stored in a `/.vscode/settings.json` or a `/.vscode/launch.json` file.

  For more information about VS Code’s multi-root workspace feature, see [https://code.visualstudio.com/docs/editor/multi-root-workspaces](https://code.visualstudio.com/docs/editor/multi-root-workspaces).

How you configure your workspace to develop using the ObjectScript extension pack depends upon whether you will be editing your code client-side or server-side.

> [!NOTE]
> The aforementioned folder-scoped and workspace-scoped configuration methods are not mutually exclusive. You can define settings for one root folder within a multi-root workspace using a `/.vscode/settings.json` or `/.vscode/launch.json` file within that root folder. You can also store settings for a workspace in a `.code-workspace` file even when the workspace has only a single root folder. (In fact, VS Code uses files with this extension to save a workspace’s configuration regardless of the workspace’s structure.)

However: keep in mind that settings in a folder-scoped `/.vscode/settings.json` or `/.vscode/launch.json` file will override settings in a workspace-scoped `.code-workspace` file. Also keep in mind that if you choose to define folder-scoped settings for a [server-side virtual folder](#GVSCO_serverflow), [special server-side configuration is required](#GVSCO_serverflow_folderspec).

<a id="GVSCO_intro_vscodenotes_palette"></a>

### 2.3 The Command Palette

The VS Code user interface includes the *Command Palette*, a launcher which allows the user to perform all available functions within VS Code using the keyboard. You can open VS Code’s Command Palette by pressing the key combination **Ctrl+Shift+P** (on Microsoft Windows) or **Cmd+Shift+P** (on macOS).

The InterSystems ObjectScript extension and the InterSystems Server Manager also make their functionality available using the Command Palette. In the pages which follow, the instructions for performing a task will usually provide the name of the Command Palette command which you can invoke as an alternative to the procedure being described.

To make it easy to search among available commands, the ObjectScript extension pack commands are grouped under the following prefixes:

- `ObjectScript` (for the InterSystems ObjectScript extension)
- `InterSystems Server Manager` (for the InterSystems Server Manager)

For more information about the VS Code Command Palette, see [https://code.visualstudio.com/docs/getstarted/userinterface#_command-palette](https://code.visualstudio.com/docs/getstarted/userinterface#_command-palette).

<a id="GVSCO_install"></a>

## 3 Set Up Your Development Environment to Use the InterSystems ObjectScript Extension Pack

<a id="GVSCO_install_vscode"></a>

### 3.1 Install VS Code

If you have not already done so, you must install Visual Studio Code (VS Code) before you install the InterSystems® ObjectScript Extension Pack for VS Code.

Installation media for Visual Studio Code (VS Code) is available on the [Visual Studio Code download page](https://marketplace.visualstudio.com/VSCode). Simply download the appropriate build for your platform and follow the installation procedure.

<a id="GVSCO_install_extensions"></a>

### 3.2 Install the InterSystems ObjectScript Extensions

To develop InterSystems applications using VS Code, you must install the following extensions:

- InterSystems Language Server
- InterSystems ObjectScript
- InterSystems Server Manager

These extension are grouped together in the InterSystems ObjectScript Extension Pack. You can install these locations from the following Visual Studio Code Marketplace page: [https://marketplace.visualstudio.com/items?itemName=intersystems-community.objectscript-pack](https://marketplace.visualstudio.com/items?itemName=intersystems-community.objectscript-pack). Select the **Install** button to initiate the installation within VS Code.

> [!NOTE]
> The extensions are also available for download on the Open VSX Registry, which is commonly used with forks or alternative distributions of VS Code. You can download the ObjectScript extension pack from the Open VSX Registry here: [https://open-vsx.org/extension/intersystems-community/objectscript-pack](https://open-vsx.org/extension/intersystems-community/objectscript-pack).

Alternatively, you can install these extensions within VS Code by performing the following steps:

1. Run VS Code.
2. From within the application, click the extensions button in the Activity Bar on the left edge of the VS Code window:

> **Figure 1** — image omitted (see PDF page 14)

3. Type `intersystems` in the search field to find the relevant extensions in the Marketplace, as illustrated in the following image:

> **Figure 2** — image omitted (see PDF page 14)

4. Select the **Install** button for the **InterSystems ObjectScript Extension Pack**. Alternatively, you can install each extension independently by selecting the **Install** button for each of the required extensions.

> [!NOTE]
> If you are using an Nginx web server to connect to InterSystems IRIS, you must [configure Nginx to use VS Code](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GCGI_nginx_ide) with the InterSystems ObjectScript Extension Pack.

<a id="GVSCO_install_webserver"></a>

### 3.3 Configure API Communication

The extensions connect with an InterSystems instance using the API which is provided by the instance’s `/api/atelier` [web application](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSA_manage_applications#GSA_manage_applications_typecsp). To connect to an InterSystems server using VS Code, you (or your organization’s administrator) must ensure that your web server is directing requests to this application successfully, and that the application is properly configured.

<a id="GVSCO_install_webserver_server"></a>

#### 3.3.1 The Web Server

Often, no further web server configuration is necessary if your web server is already configured to serve other built-in web applications on the InterSystems server (such as the Management Portal). However, the following exceptions apply:

- If your Apache installation does not allow WebSockets by default, you must configure it to do so in order to use the extensions’ [debugging tool](#GVSCO_debug). Refer to the Apache documentation for detailed guidance: [https://httpd.apache.org/docs/2.4/mod/mod_proxy_wstunnel.html](https://httpd.apache.org/docs/2.4/mod/mod_proxy_wstunnel.html).
- If you are using Nginx, you must modify your configuration as described in [Additional Configuration Required to Use IDEs](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GCGI_webserver_nginx_ide).
- If you are using IIS, you must ensure that your web server is configured as described in [Enable Editing and Debugging with VS Code](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GCGI_pws_manual_winvsc).

<a id="GVSCO_install_webserver_app"></a>

#### 3.3.2 The /api/atelier Web Application

Next, you (or your organization’s administrator) must ensure that the `/api/atelier` web application is enabled, and that it is properly configured to accept incoming requests from the extensions. To do so, [review the configuration for the `/api/atelier` web application](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSA_manage_applications#GSA_manage_applications_edit_web), ensuring that the following conditions are met:

- **Enable Application** is selected. If you deployed the InterSystems server using **Locked Down** security settings, you must manually enable this application.
- The application’s **Allowed Authentication Methods** include the authentication method (or methods) that you intend to use to connect to the instance. The ObjectScript extensions support the following authentication methods:
  - **Password** — use your InterSystems user account credentials to connect to the instance. This is the default authentication method.
  - **Unauthenticated** — use the UnknownUser account to connect to the instance, with no password requirement. InterSystems discourages the use of this API without authentication.
  - **OAuth2** — connect to the instance by authenticating to an [OAuth 2.0](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_iam_oauth) authorization server using the OpenID Connect protocol.

<a id="GVSCO_install_auth"></a>

### 3.4 Authorize Access

Finally, you (or your organization’s administrator) must ensure that you are authorized to send requests to your InterSystems server’s `/api/atelier` API from VS Code. Specifically, a VS Code user must hold the following permissions:

- Use permission on the resource the `/api/atelier` web application requires. Beginning with version 2026.3, InterSystems IRIS uses [a specific `%Development_IDE` resource](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSA_using_resources_admindev_dev) to secure communication between VS Code and your instance, independently of other development operations. (Previous versions provided a single `%Development` resource to secure all development operations.)
- As needed, Read and Write permissions on the resources that protect the databases where target documents are stored.

If you have chosen to authenticate to the `/api/atelier`API using **Password** authentication, you must ensure that your InterSystems user account on the InterSystems server [has been assigned one or more roles](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSA_config_user_accounts#GSA_config_user_accounts_modroles) which collectively grant the aforementioned permissions. If you have chosen to connect to the API without authentication (that is, using the **Unauthenticated** method), then the InterSystems server’s UnknownUser user account must be assigned roles which grant these permissions. If you have chosen to authenticate using OAuth 2.0, you must configure authorization as described [in the next section](#GVSCO_install_auth_oauth).

<a id="GVSCO_install_auth_oauth"></a>

#### 3.4.1 Optional: Configure OAuth 2.0 Authentication

To enable an OAuth 2.0 authorization server to authorize connections between your VS Code environment and your InterSystems server using OpenID Connect authentication, you (or your organization’s administrator) must ensure that the following conditions are met:

1. [OAuth 2.0 authentication must be enabled](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_iam_oauth#ROARS_iam_oauth_enable) on the InterSystems server.
2. [A description for the authorization server](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_iam_oauth#ROARS_iam_oauth_client_config_ui_server) must be defined on the InterSystems server.
3. VS Code must be registered as a client of the authorization server, observing the following criteria:
  - The configuration must specify that it is a public client, using the authorization code workflow with PKCE.
  - The configuration must specify a redirect URI of the following form: `vscodeScheme://intersystems-community.servermanager/oauth2-callback`. In the preceding URI, *vscodeScheme* represents the URI scheme which your edition of VS Code handles. This is usually `vscode`, but it may be different if you are using a preview build or a fork.
  - For authorized requests, access tokens must include a claim that identifies the roles that are granted to the user. The names of these roles must exactly match roles that you have defined on the InterSystems server, and they must collectively possess the privileges required for the desired operations. In most cases, authorization servers use the `groups` or `roles` claim for this purpose.
  - The token claim that will serve as the **UserClaim** for the InterSystems instance’s resource server must not specify a username that matches the name of an InterSystems password user account on the instance.
  - Optionally, you can allow the client to receive refresh tokens by specifying the `offline_access` scope, which the VS Code extensions always request. Without refresh tokens, users must sign in again through the browser each time an access token expires.

If you are using an InterSystems server as an authorization server, refer to [Creating Client Definitions on an InterSystems IRIS OAuth 2.0 Authorization Server](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_iam_oauth#ROARS_iam_oauth_authzclient) for further guidance.

4. The InterSystems server must be [configured as an OAuth 2.0 resource server](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_iam_oauth#ROARS_iam_oauth_resource), observing the following criteria:
  - The **Audiences** field must include the same value that your authorization server specifies within an access token’s `aud` claim. If the authorization server inherits this value from the client request, then you must specify a URL with the form `protocol://hostname:port/` as the required audience, where *protocol* represents the protocol that VS Code will use to communicate with the InterSystems server, and *hostname* and *port* represent the hostname and port at which your web server publishes the InterSystems server’s web applications. For example: `https://example.com:443/`.
  - The **Required Scope** field must either be left blank or it must specify one of the standard OpenID Connect scopes that the VS Code extensions request (`openid`, `profile`, `email`, or `offline_access`). If you specify any other scope, the resource server rejects VS Code’s requests.
  - If the resource server uses the default authenticator (`%OAuth2.ResourceServer.SimpleAuthenticator`), the **RoleClaim** field must identify the token claim that the authorization server uses to identify the roles that are granted to the user. The InterSystems Server Manager only requests standard OpenID Connect scopes from the authorization server, so the default **RoleClaim** for this authenticator (`scope`) is not sufficient.
  - If the resource server uses the default authenticator, the **UserClaim** field must identify the token claim that provides the user’s name. (If unspecified, this authenticator uses the `sub` claim as the default **UserClaim**.)
  - The first resource server on an InterSystems server is mapped to all web applications and namespaces by default. However, if the InterSystems server features more than one resource server, you must explicitly map the `/api/atelier` web application to the resource server that you intend to validate requests from VS Code.
5. **OAuth2** must be one of the [Allowed Authentication Methods](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSA_manage_applications#GSA_manage_applications_edit_web_secsettings) within the `/api/atelier` web application’s configuration.

<a id="GVSCO_ui"></a>

## 4 Get to Know the User Interface for the InterSystems ObjectScript Extension Pack

When you [install the InterSystems® ObjectScript Extension Pack for Visual Studio Code (VS Code)](#GVSCO_install), it adds additional capability to the VS Code user interface to support development on an InterSystems server using ObjectScript or Python. This page summarizes those added capabilities.

For more information about the features of VS Code’s standard UI, refer to the section [User Interface](https://code.visualstudio.com/docs/getstarted/userinterface) in the VS Code documentation.

<a id="GVSCO_ui_editor"></a>

### 4.1 Editor Enhancements

The ObjectScript extension pack accelerates InterSystems application development within VS Code editor in various ways. The [LSP](https://microsoft.github.io/language-server-protocol/)-compliant InterSystems Language Server extension integrates support for ObjectScript and embedded languages within the editor’s user interface, adding features which include the following:

- code highlighting, formatting, and linting
- tooltip assistance for ObjectScript constructs, including method signatures, class reference documentation previews, and class keyword definitions
- code completion suggestions and one-click debugging
- commands for navigating though and correcting your code.

For a comprehensive list of the Language Server extension’s features, refer to [the extension’s Visual Studio Marketplace page](https://marketplace.visualstudio.com/items?itemName=intersystems.language-server).

The InterSystems ObjectScript extension provides a graphic user interface for [debugging your REST service](#GVSCO_debug_rest) directly within VS Code. On supported systems, it also adds the ability to open InterSystems IRIS Interoperability components such as DTL transformations in an embedded [low-code editor](#GVSCO_lowcode).

Additionally, the ObjectScript extension implements a class member menu. When you have an ObjectScript class open in an editor, the class member menu allows you to quickly search through all the members (methods, properties, and so on) which are included in the class—including members which the class has inherited from a superclass. To access the class

member menu, select the **Show All Class Members** button   in the editor’s heading bar, as illustrated in the following image:

> **Figure 3** — image omitted (see PDF page 18)

When you do so, a menu appears, as illustrated in the following image:

> **Figure 4** — image omitted (see PDF page 18)

Search through the members of the class using the search bar. Selecting a member from the menu allows you to view the member in the editor: if the member is defined within the class itself, the current editor updates to display the part of the class which contains the member; if the member is part of a superclass, the extension opens the superclass in a new editor.

<a id="GVSCO_ui_explorer"></a>

### 4.2 Explorer View Context Menu Enhancements

The Explorer view is a standard VS Code view which allows you to view and organize directories and files within your

> **Figure 5** — image omitted (see PDF page 18)

open workspace. Access the Explorer view by selecting the Explorer button   from the Activity Bar.

The ObjectScript extension pack adds the following items to context menus within this view:

- **Add Server Namespace to Workspace...** in the context menu of folders.

> [!NOTE]
> When the current workspace contains one or more client-side folders, this menu option only allows you to create [server-side virtual folders](#GVSCO_serverflow) in read-only mode. This prevents the editing of files on the client-side and server-side simultaneously, which can lead to conflicting edits and lost work.

- **Import and Compile** in the context menu of folders and files when a workspace is connected to an InterSystems server for [client-side](#GVSCO_clientflow) editing.
- **Import Without Compilation** in context menu of folders and files when a workspace is connected to an InterSystems server for [client-side](#GVSCO_clientflow) editing.
- **Server Command Menu...** — Allows you to select a command from menus which are defined by a source control class on the server.
- **Server Source Control...** — Allows you to select a command from menus which are defined by a source control class on the server.

<a id="GVSCO_ui_cosview"></a>

### 4.3 InterSystems View Container

The InterSystems extension pack provides most of the capabilities necessary to support development within the InterSystems

> **Figure 6** — image omitted (see PDF page 19)

view container. To access the InterSystems view container, select the InterSystems button   in the Activity bar.

By default, the InterSystems view container includes three views, as illustrated in the following screenshot:

> **Figure 7** — image omitted (see PDF page 19)

These views include:

1. The [InterSystems Servers view](#GVSCO_ui_cosview_server), which you can use to manage connections to your InterSystems servers and add [server-side virtual folders](#GVSCO_serverflow) to your workspace.
2. The [ObjectScript Explorer view](#GVSCO_ui_cosview_explorer), which you can use to explore files on an InterSystems server which is connected to a [client-side workspace](#GVSCO_connect_workspaces).
3. The InterSystems Projects Explorer view, which you can use to create, manage, and explore projects on an InterSystems server which is open in a [server-side workspace](#GVSCO_connect_workspaces). For more information on using this view, see [Work with Projects](#GVSCO_serverflow_project).

When there is no workspace open in the Explorer, the InterSystems Servers view displays available server connections. The ObjectScript Explorer view and the InterSystems Projects Explorer view provide options to connect a client-side folder to a server and to add a server-side virtual folder to a new workspace, respectively. When you open a client-side workspace, VS Code displays the ObjectScript Explorer and hides the InterSystems Projects Explorer. When you open a server-side workspace, VS Code displays the InterSystems Projects Explorer and hides the ObjectScript Explorer.

> [!NOTE]
> Views within the InterSystems view container can be dragged to a different view container. This means, for example, that you could move the InterSystems Servers view into VS Code’s main Explorer view container.

When a VS Code container has only a single view in it, the view header merges with the container header, with the two names separated by a colon.

<a id="GVSCO_ui_cosview_server"></a>

#### 4.3.1 InterSystems Servers

This view displays a directory tree outlining the contents of servers for which you have configured [connection profiles](#GVSCO_serverprofile), as illustrated by the following image:

> **Figure 8** — image omitted (see PDF page 20)

The view groups your servers into several folders: alongside a folder which includes all your servers (**All Servers**), it includes folders for servers which are currently in use (**Current**), servers which you have marked as your favorites (**Favorite**), and servers which you have recently used (**Recent**).

Within the view, you can perform operations on your servers. When you move the cursor over a server listing, a command button appears which lets you mark the server as a favorite, as illustrated by the following image:

> **Figure 9** — image omitted (see PDF page 21)

When you move the cursor over a namespace within a server, command buttons appear which let you open an InterSystems Lite Terminal in the namespace, add an [add a server-side virtual folder](#GVSCO_serverflow) for that namespace within your current workspace, and more. These command buttons are depicted in the following image:

> **Figure 10** — image omitted (see PDF page 21)

**4.3.1.1 Server Context Menu**

Servers listed in the InterSystems Server view provide a context menu which includes options to refresh the server, edit the `settings.json` specification for the server, and set the color of the icon for the server in the tree view, as illustrated by the following image:

> **Figure 11** — image omitted (see PDF page 21)

<a id="GVSCO_ui_cosview_explorer"></a>

#### 4.3.2 ObjectScript Explorer

If the current workspace is not connected to an InterSystems server, the ObjectScript Explorer provides a button that lets you select a server and namespace to connect to. When the workspace contains a client-side folder which is connected to an server, the ObjectScript Explorer displays the files on the server, grouped by type.

If the current workspace is configured for server-side editing, the ObjectScript Explorer is not available. In this configuration, the VS Code Explorer view provides access to files on the server through virtual folders. This renders the ObjectScript Explorer view irrelevant.

<a id="GVSCO_ui_opendoc"></a>

### 4.4 Open an InterSystems Document by Name

Using the ObjectScript extension, you can open client-side and server-side documents by name using VS Code’s Open (**Ctrl+O**) or Quick Open (**Ctrl+P**) commands. However, these commands are subject to the following limitations for server-side documents:

- You must [enable the Proposed APIs](https://github.com/intersystems-community/vscode-objectscript#enable-proposed-apis) to search for server-side documents by name using the Quick Open command.
- If you are searching for a server-side document that has a name beginning with the percent character (`%`), you must precede the search string with a space.
- Neither command provides full support for accessing a server-side document using its alias—for example, by searching for `%Float.cls` instead of `%Library.Float.cls`. While the ObjectScript extension is able to open the document by its alias successfully, it is unable to identify the document by its canonical name in subsequent communications with the InterSystems server. This results in the failure of some server-side operations.

To overcome these limitations, the ObjectScript extension provides the **Open InterSystems Document...** command. This command can be used in any workspace with an active connection to an InterSystems server. For server-side workspaces, the command opens the server-side document. For [client-side workspaces](#GVSCO_clientflow), the command opens the local copy of the specified document, if one exists. If there is no local copy of the specified document, it opens a read-only copy of the document that is present on the server.

To use the **Open InterSystems Document...** command, perform the following steps:

1. Invoke the command in one of the following ways:
  - Select **ObjectScript: Open InterSystems Document...** from the [Command Palette](#GVSCO_intro_vscodenotes_palette).

**•**

> **Figure 12** — image omitted (see PDF page 22)

    Navigate to the **Explorer** view container  . Within the **Explorer**, select the **Open InterSystems Document...**

    button   beside the name of the current workspace.

2. If more than one workspace folder has an active server connection, select the workspace folder which contains the document that you would like to open.
3. Type (or paste) a search string into the lookup field, as illustrated in the following image:

> **Figure 13** — image omitted (see PDF page 22)

  The menu includes buttons which allow you to view or hide **System** documents  , **Generated** documents  , and

  documents that are **Mapped** from another database  .

> [!NOTE]
> Documents are not searchable by their aliases. However, you can still open a document by name using its alias, as described in the next step.

4. To open a document which appears in the list of results, select it or highlight it and then press **Enter**. Alternatively, you can type or paste the document’s full name (including its extension) into the lookup field, and then press **Enter**. To open a document using its alias, you must type the full alias with its extension (for example, `%Float.cls`).

<a id="GVSCO_ui_output"></a>

### 4.5 ObjectScript Output Channel

The ObjectScript extension pack provides an ObjectScript channel for VS Code’s **Output** [panel](https://code.visualstudio.com/docs/getstarted/userinterface#_basic-layout). This channel displays the output of ObjectScript commands which run on a connected InterSystems server as a result of actions you perform within VS Code. For example, when you import files onto a server from a client-side workspace and compile them, you can use the ObjectScript output channel to review the progress of the operation, as demonstrated in the following image:

> **Figure 14** — image omitted (see PDF page 23)

To view the ObjectScript output channel:

1. View the **Output** panel by selecting the **Output** option from the **View** menu or by selecting the panel’s **Output** tab.
2. Select the **ObjectScript** option from the drop-down menu in the **Output** panel’s menu bar.

As with other output channels, you can access various options for viewing, editing, and saving ObjectScript output using the **Output** panel’s menu bar.

<a id="GVSCO_ui_statusbar"></a>

### 4.6 Server Connection Status Bar

The connection status of the current server can be seen in the [VS Code status bar](https://code.visualstudio.com/api/ux-guidelines/status-bar). If the server connection is active, the connected server and namespace will be shown in the status bar. If the server connection info is defined in the [`intersystems.servers` settings object](#GVSCO_settings_objectscript), the name of the server and namespace appears:

> **Figure 15** — image omitted (see PDF page 24)

Otherwise, the host, port, and namespace appear:

> **Figure 16** — image omitted (see PDF page 24)

Hover over the status bar item to see more detailed connection information, like a full connection URL and the username of the connection. Click on the status bar item to open the [Server Actions](#GVSCO_serveractions) menu.

If the server connection is inactive, the status bar displays the connection info or the word `ObjectScript` will be shown, along with an error or warning icon:

> **Figure 17** — image omitted (see PDF page 24)

Hover over the status bar item to see more detailed error information. Click on the status bar item to open a menu that will help you activate your connection.

<a id="GVSCO_serverprofile"></a>

## 5 Define and Manage Connection Details for Your InterSystems Servers

Whether you are using the InterSystems® ObjectScript Extension Pack for Visual Studio Code (VS Code) to edit code on the [client-side or server-side](#GVSCO_connect_workspaces), your workflow requires a connection to an InterSystems server.

The InterSystems Server Manager extension for VS Code implements the authentication provider which facilitates connections between your VS Code environment and your InterSystems servers. To connect a workspace to a server or initiate a debugging session, InterSystems Server Manager requires you to provide connection details for that server by defining a *server connection profile* or [a `docker-compose` connection configuration](#GVSCO_serverprofile_dockercompose). This page describes how to create and manage these connection details for each InterSystems server to which you would like to connect.

<a id="GVSCO_serverprofile_prereq"></a>

### 5.1 Prerequisites

The ObjectScript extension pack communicates with an InterSystems server instance using the instance’s `/api/atelier` web application.

Therefore, you must ensure that your environment is configured so that the extensions can communicate with this web application, as follows:

- Your web server and Web Gateway must be configured to [route requests](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GCGI_remote_csp) for the instance’s `/api/atelier` URL endpoint (or for a parent path containing that endpoint) to the instance.

  The InterSystems IRIS installer’s automatic web server configuration procedure configures the web server and Web Gateway to serve all requests for the prefix path `/<instanceName>` to the instance; this is sufficient, provided that you configure the path prefix for the server’s connection profile accordingly.

- [The instance’s `/api/atelier` web application must be enabled](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSA_manage_applications#GSA_manage_applications_edit_web_genlsettings).
- Both the instance and the `/api/atelier` web application must be configured to support the authentication method that you intend to use to connect to the instance using VS Code.
  - If you intend to connect to the instance by authenticating with your InterSystems user account credentials, you must ensure that your user account is assigned a role which holds permissions on the resource which secures the instance’s `/api/atelier` web application, as described in [Authorize Access](#GVSCO_install_auth). If you intend to connect to the instance without authentication, the UnknownUser user account on the instance must hold permissions on this resource.
  - If you intend to connect to the instance by authenticating to an OAuth 2.0 authorization server using the OpenID Connect protocol, you must perform the configuration steps described in [Configure OAuth 2.0 Authentication](#GVSCO_install_auth_oauth).

<a id="GVSCO_serverprofile_add"></a>

### 5.2 Add a New Server Connection Profile

To add a new connection profile for an InterSystems IRIS server, select the plus sign (+) in the title bar of the [InterSystems Servers view](#GVSCO_ui_cosview_server). Doing so opens a wizard, which issues a series of prompts.

> **Figure 18** — image omitted (see PDF page 26)

> [!NOTE]
> You can define a server connection profile for a server that is not currently running.

As prompted by the wizard, provide the following values:

- **Settings scope** — the [settings scope](#GVSCO_vscodenotes_settings) where you would like to store this server’s details. If you intend to connect to this server across multiple workspaces, select **Global** to save the server connection details to your user settings. Otherwise, you can choose to save it within a folder’s `/.vscode/settings.json` file or within a workspace configuration file (that is, a `.code-workspace` file).
- **Name of new server definition** — an arbitrary name to identify this server. The name may contain only lowercase letters (`a`–`z`), digits, hyphens (`-`), underscores (`_`), and tildes (`~`).
- **Description** (optional) — a brief description of the server.
- **Base URL used to connect to the server** — the URL at which the web server publishes your target InterSystems server’s web applications. Refer to [Structure of an InterSystems Web Application URL](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GCGI_intro#GCGI_intro_howitworks_url) for guidance to determine your instance’s URL.

  If you prefer, you can specify the components of the base URL separately (**hostname/IP**, **port**, and **path prefix**).

- **Authentication method** — the authentication method that you intend to use to authorize the connection to the server. The InterSystems Server Manager supports the following options:
  - **Basic** — authenticate using your InterSystems user account credentials. If you select this option, the wizard prompts you to provide the following details:
    - **Username** (optional) — the username VS Code should use when it authenticates to this server. If a username is not provided, the InterSystems Server Manager authentication provider prompts you to provide one each time you connect to the server.
  - **OAuth2** — authenticate to an OAuth 2.0 authorization server using the OpenID Connect protocol. If you select this option, the wizard prompts you to provide the following additional details:
    - **OAuth2 authority URL (issuer)** — the authorization server’s issuer endpoint.
    - **OAuth2 client ID** — the client ID that VS Code received when you registered it with the authorization server.
  - **Unauthenticated** — access the target InterSystems server using the server’s UnknownUser user account, with no password required.

> [!IMPORTANT]
> In general, you should secure access to an InterSystems server’s `/api/atelier` interface. Unauthenticated connections are not recommended.

- **Confirm connection type** — the protocol used for connections. Possible values are `http` and `https`.

> [!NOTE]
> Additional configuration may be necessary if you want to [establish an HTTPS connection using a self-signed certificate](#GVSCO_serverprofile_edit_selfsignedhttps).

Once you have entered these values, the extension stores the server definition as a JSON object in the settings file for the settings scope that you chose (or the user-level `settings.json`, if the wizard did not present you with an option). Within the [InterSystems Servers view](#GVSCO_ui_cosview_server), the new server appears at the top of the **Recent** folder and in the **All Servers** folder.

You can edit a server connection profile at any time; see [Edit a Connection Profile](#GVSCO_serverprofile_edit) for instructions.

<a id="GVSCO_serverprofile_import"></a>

### 5.3 Import an Existing Connection Profile from the Windows Registry

The InterSystems Server Manager can create connection profiles for all the servers that you previously defined with the original Windows application of the same name. If you are [migrating from InterSystems Studio](#GVSCO_fromstudio), this means you do not have to redefine your connection profiles manually.

To import existing server connection profiles from the Windows Registry, select **Import Servers from Windows Registry** from the `...` (ellipsis) menu in the title bar of the [InterSystems Servers view](#GVSCO_ui_cosview_server), as illustrated in the following image:

> **Figure 19** — image omitted (see PDF page 27)

Alternatively, you can invoke this command by selecting the **InterSystems Server Manager: Import Servers from Windows** **Registry** menu option from [the command palette](#GVSCO_intro_vscodenotes_palette).

<a id="GVSCO_serverprofile_edit"></a>

### 5.4 Edit a Connection Profile

The Server Manager stores server connection profile details for each server as a JSON object in the settings file for the settings scope that you selected when you added it using the wizard.

If you need to modify an existing server connection profile, perform the following steps:

1.

> **Figure 20** — image omitted (see PDF page 27)

Select the **InterSystems** button   to navigate to the InterSystems view container.

2. In the Servers view, locate the entry for the server connection profile that you would like to edit. Profiles are identified using the names you specified; hover the cursor over an entry to view a tooltip containing the server’s base URL.
3. Right-click on the entry for the server connection profile that you would like to edit, and select **Edit Settings** from the context menu, as illustrated in the following image:

> **Figure 21** — image omitted (see PDF page 28)

Alternatively, to view and edit all of the server connection profiles within the user-level `settings.json` file, select the `...` (**More** `Actions...`) button in the title bar of the **Servers** view, and then select the **Edit Settings** option:

> **Figure 22** — image omitted (see PDF page 28)

The server connection profile object has the following schema, populated with the values which you provided using the server connection profile wizard:

```json
{
    "intersystems.servers": {
        "iris-1": {
            "webServer": {
                "scheme": "https",
                "host": "example.com",
                "port": 443,
                "pathPrefix": "/iris-1"
            },
            "description": "Primary production server for MENA",
            "username": "jimdavis",
            "oauth2": {
                "authority": "https://www.example.com/operations/oauth",
                "clientId": "hXf$r20%HrIb^ahURfYgEF08W2G5OXw*"
            }
        }
    }
}
```

> [!NOTE]
> A functional server connection profile object does not contain every property listed in the preceding example: some properties within the `"webServer"` object may not be necessary to construct the URL for the server, and properties that are related to one authentication method render others unnecessary.

If the server connection profile object contains properties related to both **OAuth2** and **Basic** authentication, the Server Manager uses the **OAuth2** properties (that is, the `"oauth2"` object) to open the login page for the OAuth 2.0 authorization server; it ignores **Basic** authentication properties (such as `"username"`).

A server connection profile object may contain the following elements:

- `"iris-1"` — the arbitrary name to identify the InterSystems IRIS server. The name may contain only lowercase letters (`a`–`z`), digits, hyphens (`-`), underscores (`_`), and tildes (`~`). VS Code cannot connect to the server if the specified name contains other characters.
- `"webServer"` — the collection of properties which provide the information necessary for the ObjectScript extension to connect to the InterSystems server through your web server and its associated [InterSystems Web Gateway](https://docs.intersystems.com/iris20231/csp/docbook/Doc.View.cls?KEY=GCGI_intro). These may include:
  - `"scheme"` — the protocol used for connections (`"http"` or `"https"`).

> [!NOTE]
> Additional configuration may be necessary if you want to [establish an HTTPS connection using a self-signed certificate](#GVSCO_serverprofile_edit_selfsignedhttps).

  - `"host"` — the host name or IP address for the web server.
  - `"port"` — the port number for the web server.
  - `"pathPrefix"` — where applicable, the directory path under which the web server publishes the target InterSystems IRIS server’s web services.
- `"username"` — when you are using basic authentication: the username that the ObjectScript extension uses to authenticate to the server. If you are allowing unauthenticated access, this property must specify the username `"UnknownUser"`.
- `"password"` — when you are using basic authentication: the password for the specified username.

> [!IMPORTANT]
> Although supported, storing passwords as plaintext within a settings file is not secure. For security reasons, InterSystems recommends [using InterSystems Server Credentials](#GVSCO_connect_auth) to manage passwords. InterSystems Server Credentials securely stores and retrieves passwords from the workstation’s operating system keychain.

- `"oauth2"` — when you are using an OAuth 2.0 authorization server to authenticate: the collection of properties which provide the information necessary for the InterSystems Server Manager extension to dispatch the necessary requests to the authorization server. These include:
  - `"authority"` — the URL for the authorization server’s issuer endpoint.
  - `"clientId"` — the client ID that VS Code received when you registered it with the authorization server.

<a id="GVSCO_serverprofile_edit_selfsignedhttps"></a>

#### 5.4.1 Establish an HTTPS Connection Using a Self-Signed Certificate

Your organization may issue self-signed certificates to facilitate HTTPS connections to development or testing servers.

In order for VS Code to allow an HTTPS connection to an InterSystems server using a self-signed certificate, perform either of the following configuration changes:

- Within the [VS Code User Settings](https://code.visualstudio.com/docs/getstarted/settings), set variables as follows:
  - `"http.proxyStrictSSL": false`
  - `"http.proxySupport": "fallback"` or `"http.proxySupport": "off"`

Then, save the configuration and reload VS Code.

> [!CAUTION]
> This configuration disables certificate checking, and is therefore inappropriate for use outside of a secure private network.

- Add the self-signed certificate to your operating system’s root certificates. (Refer to the documentation for your operating system for specific instructions about how to do this.) Then, reload VS Code.

<a id="GVSCO_serverprofile_dockercompose"></a>

### 5.5 Alternative: Connect to a Server Deployed as a Docker Compose Service

Docker Compose provides a convenient platform for expediently [deploying a containerized InterSystems server (and Web Gateway)](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ADOCK) which you can use to test your edits. One notable feature of this approach is that [Docker can automatically map ports](https://docs.docker.com/get-started/docker-concepts/running-containers/publishing-ports/#publishing-to-ephemeral-ports) which you expose within the container onto an arbitrary open ports on the host. This spares the user who is running multiple services on the host from the need to manage port assignments manually. However, using a server connection profile to connect to an InterSystems server deployed in this way would be inconvenient: each time the container was redeployed, the user would need to determine the new host port assignment for the web server port and then update the server connection profile’s `port` property accordingly.

For this reason, the ObjectScript extension provides an alternative method for connecting to a server which is deployed as a Docker Compose service. Using this method, it is *not* necessary to define an `intersystems.servers` connection profile for the server. Instead, provide connection details about the containerized server directly within the `objectscript.conn` settings of your workspace folder’s `/.vscode/settings.json` file using a `docker-compose` object, as in the following example:

```json
{
    "objectscript.conn": {
        "docker-compose": {
            "service": "irisserverconn",
            "file": "dockercompose2.yml",
            "internalPort": 80
        },
        "ns": "USER",
        "username": "jrdev",
        "active": true
    }
}
```

The components of the `docker-compose` settings object include the following unique fields:

- `"service"` — The name of the Docker Compose service where the port for the InterSystems server’s `/api/atelier` endpoint is exposed.
- `"file"` — (Optional.) The name of the YAML file for the Docker Compose deployment where the service is defined. If not specified, `"docker-compose.yml"` is assumed as the default.
- `"internalPort"` — (Optional.) The internal port number where the InterSystems server’s `/api/atelier` endpoint is exposed. The ObjectScript extension automatically determines the host port number that this internal port is mapped to. If not specified, `52773` is assumed as the default.

<a id="GVSCO_connect"></a>

## 6 Connect a Workspace to Your InterSystems Server

Once you have [defined a connection profile](#GVSCO_serverprofile) for your InterSystems® server, you can connect the server to your workspace using the InterSystems ObjectScript extension for Visual Studio Code (VS Code).

The procedures for connecting vary depending on whether you are setting up your workspace for client-side editing or server-side editing. [Compare Client-Side and Server-Side Workflows](#GVSCO_connect_workspaces) helps you decide which workflow and workspace configuration are appropriate for your use case. You can then proceed to the instructions which correspond to your chosen workspace configuration.

Regardless of the workflow you choose, the InterSystems Server Manager provides a common mechanism for authenticating the connection to your InterSystems server. [Sign into a Server](#GVSCO_connect_auth) describes that mechanism.

> [!NOTE]
> You cannot create a connection to an InterSystems IRIS server if the InterSystems IRIS server is not running.

<a id="GVSCO_connect_workspaces"></a>

### 6.1 Compare Client-Side and Server-Side Workflows

All editing in VS Code takes place within a [workspace](#GVSCO_intro_vscodenotes_workspaces). However, the structure and contents of your workspace will vary depending upon whether you intend to perform client-side or server-side edits.

- With *client-side* editing, you create, update or delete source code files in a location other than the InterSystems server where the code is deployed—often, in a folder within the client machine’s local filesystem. To edit existing code on the server, it must first be exported from the server to the client-side location. Edited code is then imported back into a server, where it can be compiled, run, and debugged. InterSystems recommends client-side editing when:
  - You are using a client-side source control or version control solution.
  - You are developing code using one or more local test servers (running within containers, perhaps) with the intention of importing the code into one or more production servers at a later time.
- With *server-side* editing, you edit source code files directly on the InterSystems IRIS server where the code is deployed. Edits made on the server-side can be run and debugged on the server immediately. A server-side editing configuration is recommended if your source code is managed by a server-side source control solution (see [Integrating InterSystems IRIS with Source Control Systems](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ASC) for more information).

> [!NOTE]
> If you are [migrating from InterSystems Studio](#GVSCO_fromstudio), you may prefer to use server-side editing in VS Code, which mirrors Studio’s editing workflow.

> [!IMPORTANT]
> Do not edit code on the client-side and the server-side within the same workspace. Doing so introduces considerable risks: client-side and server-side changes may conflict; client-side edits may not be tracked by server-side source control solutions, or vice versa.

<a id="GVSCO_connect_workspaces_client"></a>

#### 6.1.1 Client-Side: Single-Root, Local or Remote File System Folder

When you edit code on the client-side, you maintain a working copy of your source code files in a location other than the InterSystems server where you are deploying and testing it. Often, this location is a folder within your client machine’s local filesystem (hence the name, “client-side”). However, the ObjectScript extension also supports the use of non-local folders in a client-side editing workspace, making it compatible with remote file system solutions such as [VS Code Remote Development](https://code.visualstudio.com/docs/remote/remote-overview).

With this workflow, it usually makes the most sense to organize (and source control) all files associated with a project within a single client-side directory. Accordingly, a VS Code workspace which is configured for client-side editing usually consists of a single root folder, corresponding to that directory. You define the connection to the InterSystems IRIS server where you are testing the project at the folder level. That way, you can export files from the server to the folder as needed, edit files within the folder using VS Code, and then import the edited code from the folder into the server so that you can compile, run, and debug it.

You can define the settings which determine how the ObjectScript extension connects this single root folder to your server within two files, stored in a `/.vscode/` subfolder:

- `/.vscode/settings.json`, for general settings. If you connect a server using the ObjectScript extension’s [server connection wizard](#GVSCO_clientflow_connect) and this file does not already exist, the extension creates this file for you. Refer to [Editing the `settings.json` File](#GVSCO_clientflow_file) for further details.
- `/.vscode/launch.json`, for debugging configurations. See [Run and Debug Your ObjectScript Code](#GVSCO_debug) for information about how to use this file.

> [!NOTE]
> It is also possible to configure a multi-root workspace for client-side editing. For example: if you are working on multiple projects using multiple development servers, you may wish to configure a single workspace which provides access to all of them simultaneously. To accomplish this, define the connection settings for each individual project folder within that folder’s `/.vscode/` subfolder (as if it was its own, single-root workspace), and then [create a `.code-workspace` file](#GVSCO_serverflow_workspacefile) which collects the folders into a multi-root workspace.

When you open a folder in VS Code (using the **File** > **Open Folder...** menu option, for example), VS Code checks for the existence of a `/.vscode/` subfolder and attempts to initialize settings from any settings files which it finds within it. This means that once you have defined an active connection to an InterSystems server within a local workspace folder’s `/.vscode/settings.json` file, that connection is available whenever that folder is open as part of the current VS Code workspace.

See [Edit Code from a Client File System](#GVSCO_clientflow) to connect a local workspace folder to an InterSystems server and get started with client-side editing.

<a id="GVSCO_connect_workspaces_server"></a>

#### 6.1.2 Server-Side: Multi-Root, Virtual isfs Folders

On the other hand, server-side editing involves enacting changes to code directly on the server. This may be preferable in situations where your source control solution interfaces directly with your server.

An InterSystems server provides access to a set of code documents at a URI which uses either the `isfs://` or `isfs-readonly://` protocol. Leveraging VS Code’s multi-root workspace feature, the InterSystems ObjectScript extension represents this access to server-side documents as a virtual root folder within the workspace. By defining a multi-root workspace with multiple virtual folders, it is possible to access code from different namespaces—and even different servers—simultaneously.

Information about the virtual folder or virtual folders which comprise a given server-side workspace can be saved locally as a file with the `.code-workspace` extension, so that the workspace can be recreated in a latter session (using the **File** > **Open Workspace from File...** menu option, for example). Other workspace settings are also stored within the `.code-workspace` file. See [Editing the Workspace Settings File](#GVSCO_serverflow_workspacefile) for further details.

> [!NOTE]
> It is still possible to define [folder-scoped settings](#GVSCO_vscodenotes_settings) within a multi-root workspace by defining `/.vscode/settings.json` or `/.vscode/launch.json` files within a folder. However, keep in mind that folder-scoped settings will override settings in a workspace-scoped `.code-workspace` file, and conflicts between related settings may lead to unexpected behavior.

If you wish to configure folder-scoped settings for a server-side virtual folder, additional steps are required: see [Configure an InterSystems Server for Folder-Specific Settings](#GVSCO_serverflow_folderspec).

See [Edit Code Directly on an InterSystems Server](#GVSCO_serverflow) to add a virtual folder to your workspace and get started with server-side editing.

<a id="GVSCO_connect_auth"></a>

### 6.2 Sign into a Server

Whether you are editing on the client-side or server-side, the InterSystems Server Manager brokers the process of authenticating and connecting to your InterSystems server using the authentication method that you specified in the server’s connection profile.

You can initiate a connection with an InterSystems server by performing any of the following actions:

- Expand a server entry within the [InterSystems Servers tree view](#GVSCO_ui_cosview_server) to view its available namespaces
- (If no workspace is open:) select the **Choose Server and Namespace** button from VS Code’s **Explorer** view container to add a virtual folder to a new workspace for server-side editing.
- (If no workspace is open:) select **Add Server Namespace to Workspace** from the [InterSystems Projects Explorer](#GVSCO_serverflow_project_explorer) to add a virtual folder to a new workspace for server-side editing.
- (If an open workspace contains a local directory but it is not currently connected to a server:) select **Choose Server and** **Namespace** from the [InterSystems ObjectScript Explorer](#GVSCO_ui_cosview_explorer).
- Use [the Command Palette](#GVSCO_intro_vscodenotes_palette) to invoke any of the commands which are analogous to any of the preceding actions.

If you have specified **Unauthenticated** access or you have specified your InterSystems user account password in plain text, no further action is necessary. The Server Manager connects to the InterSystems server using the specified credentials. (For unauthenticated connections, the Server Manager uses the UnknownUser account, with no password.)

For all other connections, VS Code displays a dialog requesting permission to connect, such as the one illustrated in the following image:

> **Figure 23** — image omitted (see PDF page 33)

(Note that depending on the action which initiated the connection attempt, this dialog may name a different ObjectScript extension pack extension.)

After you select **Allow**, the Server Manager initiates the authentication process that you specified in the server’s connection profile:

- If you specified **OAuth2**, the Server Manager uses the issuer URL that you specified to open the authorization server’s login page in your default web browser. Upon successfully logging in, the authorization server provides an access token that the VS Code extensions can use for subsequent requests to the server. If your authorization server grants the `offline_access` scope, then tokens are refreshed silently when they expire.
- If you specified **Basic**, the Server Manager invokes the authentication provider that it implements, InterSystems Server Credentials. InterSystems Server Credentials then issues a series of prompts, as follows:
  1. First, InterSystems Server Credentials prompts you to provide a username if the connection profile for the server which you are connecting to does not already specify one. Provide the username for a suitably authorized account to continue.
  2. If you have not previously saved the password for the specified user, InterSystems Server Manager prompts you to provide it, as illustrated in the following image:

> **Figure 24** — image omitted (see PDF page 34)

    Type in the user’s password and complete either of the following actions to submit it:

    **–**

    Select the key   button if you wish to store the password securely within your workstation’s operating system keychain. This allows InterSystems Server Credentials to retrieve the password and authenticate your connection to the InterSystems server during subsequent VS Code sessions; it will not be necessary to reenter it.

> [!IMPORTANT]
> This is the recommended method for storing and managing your InterSystems server passwords. While InterSystems Server Manager also supports storing passwords as plaintext within a settings file, this method is insecure.

    - Press **Enter** to authenticate your connection to the InterSystems server for this session without saving your password. InterSystems Server Manager will prompt you to reenter the password the next time you perform an action that requires reauthorization.

Once you have connected to your server, you can complete the process of [adding a virtual folder](#GVSCO_serverflow_addfolder) to your workspace (for server-side editing) or [connecting a namespace to your local workspace folder](#GVSCO_clientflow_connect) (for client-side editing).

<a id="GVSCO_connect_auth_manage"></a>

#### 6.2.1 Manage Signed-In Accounts

> **Figure 25** — image omitted (see PDF page 34)

Select the Accounts   button in the VS Code Activity Bar to manage currently signed-in InterSystems server accounts.

> **Figure 26** — image omitted (see PDF page 35)

For each currently signed-in account, the Accounts menu provides you with the following options:

- Select **Manage Trusted Extensions** to remove an extension from the list of extensions which you have previously allowed to use these account credentials.
- Select **Sign Out** to sign out of this account.

> [!NOTE]
> For server connections which use **Basic** authentication, InterSystems Server Credentials provides you with the option to delete the password for an account each time you sign out. To modify this behavior, change the [`intersystemsServerManager.credentialsProvider.deletePasswordOnSignout` setting](#GVSCO_settings_servermanager).

<a id="GVSCO_clientflow"></a>

## 7 Edit Code from a Client File System

This page describes how to use Visual Studio Code (VS Code) to edit source code files which are stored on a local or remote client file system and then deploy that code on your InterSystems® server. [Compared with server-side editing](#GVSCO_connect_workspaces), client-side editing is preferable in situations where you want to maintain, test, and source control a working copy of your code outside of the production server (or servers) where the code will ultimately be deployed.

The instructions which follow assume the following:

- you have chosen a folder where you intend to store your source code files, and you have opened it as a workspace folder in VS Code.
- (unless you have deployed your server [as a Docker Compose service](#GVSCO_serverprofile_dockercompose)) you have already [defined a connection profile](#GVSCO_serverprofile) for your server using the InterSystems Server Manager extension for VS Code.

[Connect a Server to a Client-Side Workspace](#GVSCO_clientflow_connect) describes how to initialize the connection between a workspace folder and your InterSystems server using the InterSystems ObjectScript extension for VS Code. Once you have established a connection, you can [export](#GVSCO_clientflow_export) one or more source code files from the server and edit them as needed.

By default, the extension synchronizes the code on your server to match any changes that you make to the contents of your client-side workspace folder while VS Code is open. Refer to [Import Edits into the Server](#GVSCO_clientflow_import) for instructions about how to modify this default setting, and how to manually import and compile local files onto your server.

For instructions on how to test and debug your code using the InterSystems ObjectScript Extension Pack for VS Code, refer to the [Develop ObjectScript Unit Tests](#GVSCO_unittest) page and the [Run and Debug Your ObjectScript Code](#GVSCO_debug) page, respectively.

> [!IMPORTANT]
> If you decide to edit the code for your project on the client side, remain consistent. Do not make edits directly on the server as well, as doing so introduces considerable risks: client-side and server-side changes may conflict and result in lost work; server-side edits may not be tracked by your client-side source control solution.

<a id="GVSCO_clientflow_connect"></a>

### 7.1 Connect a Server to a Client-Side Workspace

To establish a connection between a server and a client-side workspace, perform the following steps:

1. Within VS Code, open the folder where you want to store your client-side files.

2.

> **Figure 27** — image omitted (see PDF page 37)

Navigate to the InterSystems view container by selecting the **InterSystems** button   in the Activity Bar.

3. Select the **Choose Server and Namespace** button within the InterSystems ObjectScript **Explorer** view.
4. Use the menu to select a server from the list of existing InterSystems server connection profiles. Type `+` to [add a new server connection profile](#GVSCO_serverprofile_add).
5. Follow the prompts to [sign into a server](#GVSCO_connect_auth) and select a namespace.

Alternatively, you can connect a client-side workspace to a server by invoking the **ObjectScript: Connect Folder to Server** **Namespace** command from the [Command Palette](#GVSCO_intro_vscodenotes_palette) and following the prompts provided.

This procedure creates a [`/.vscode/settings.json` file](#GVSCO_clientflow_file) in your workspace’s root-level folder (if it does not already exist), and appends an `objectscript.conn` object to this settings file for the server and namespace you have selected. The next time you open this workspace, VS Code will attempt to reconnect to the server and namespace using the connection details that are saved in this file. Establishing a connection also adds the server and namespace to the [status bar](#GVSCO_ui_statusbar).

<a id="GVSCO_clientflow_file"></a>

### 7.2 Edit Connection Settings (the settings.json File)

When you [connect a server to a client-side workspace folder](#GVSCO_clientflow_connect) using the ObjectScript extension, the extension creates a `/.vscode/settings.json` file (if it does not already exist) and appends an `objectscript.conn` object to this settings file which describes this connection. In a simple case where a workspace folder is connected to a single InterSystems server, the `settings.json` file may look like this:

```json
{
    "objectscript.conn": {
        "server": "iris",
        "ns": "USER",
        "active": true
    }
}
```

In most cases, it is sufficient to allow the ObjectScript extension to manage connections between your workspace and your InterSystems servers. In some cases, however, further configuration may be necessary. For example, you may wish to specify ObjectScript compilation flags for the server other than the default ones. You can perform many such configurations within the VS Code Settings Editor: select the tab for your workspace folder and then navigate to the **Extension** settings for the **InterSystems ObjectScript** extension.

Alternatively, you can modify the `settings.json` file directly. For example, to specify custom ObjectScript compilation flags, you would add an `objectscript.compileFlags` property as follows:

```json
{
    "objectscript.conn": {
        "server": "iris",
        "ns": "USER",
        "active": true,
    },
    "objectscript.compileFlags": "cuk/compileembedded=1"
}
```

You can find more information about `objectscript.compileFlags` and other available settings on the [Settings Reference](#GVSCO_settings_objectscript) page.

<a id="GVSCO_clientflow_export"></a>

### 7.3 Export Code from the Server

To perform client-side edits to source documents that exist on the server, you must export them to your client-side workspace first. You can accomplish this in any of the following ways:

- [Use the ObjectScript Explorer view](#GVSCO_clientflow_export_explorer) to select individual documents for export.
- [Invoke the **ObjectScript: Export Code from Server...** command](#GVSCO_clientflow_export_command) or the **ObjectScript: Export Project Contents from Server...** command from the Command Palette, and then select the files that you want to export from the menu.
- [Extract the contents of an XML export file](#GVSCO_clientflow_export_xml) into your client-side workspace folder.

By default, these methods place the exported or extracted files into a `/src/` subfolder within your workspace’s root folder. You can change this using the `objectscript.export.folder` setting. Refer to the [InterSystems ObjectScript section](#GVSCO_settings_objectscript) of the [Settings Reference](#GVSCO_settings) for information about this and other settings which configure the behavior of the export command.

> [!NOTE]
> The ObjectScript extension can import documents which encode line endings using either the `LF` or `CRLF` control character sequence. However, when the extension retrieves a document from the server to display it in VS Code or to export it into a client-side workspace, it always uses `LF` line endings.

If you are using a client-side source control system, InterSystems recommends configuring how it handles line endings to accommodate this export behavior.

> [!TIP]
> You can use the [**Open InterSystems Document...** command](#GVSCO_ui_opendoc) to preview documents on the server in read-only mode, before you export them. Once you have exported a document to your client-side workspace, you can also use this command to access it quickly.

<a id="GVSCO_clientflow_export_explorer"></a>

#### 7.3.1 Export from the ObjectScript Explorer View

You can export files by browsing through the contents of the server namespace which is currently connected to your client-side workspace using the [ObjectScript Explorer view](#GVSCO_ui_cosview_explorer), as follows:

1. If you have not already done so, [connect your InterSystems server to a client-side workspace folder](#GVSCO_clientflow_connect).

2.

> **Figure 28** — image omitted (see PDF page 39)

Navigate to the InterSystems view container by selecting the **InterSystems** button   in the Activity Bar.

3. Within the ObjectScript Explorer view, locate and select the document or documents that you want to export from the server.
4. Right-click on your selection and select **Export** from the context menu, as illustrated in the following image:

> **Figure 29** — image omitted (see PDF page 40)

<a id="GVSCO_clientflow_export_command"></a>

#### 7.3.2 Invoke the ObjectScript: Export Code from Server... Command

The **ObjectScript: Export Code from Server...** command provides an interactive utility for exporting one or more files from the server namespace that is currently connected to your client-side workspace.

> [!NOTE]
> The ObjectScript extension also provides the **ObjectScript: Export Project Contents from Server...** command, which provides a similar interface for selecting a [project](#GVSCO_serverflow_project) within the namespace and exporting all the documents associated with that project at once. This is useful if you would like to migrate a project from one namespace to another, or if you would like to continue developing a project on the client side instead of on the server side. However, you should not use this command to edit project files on the client side if you intend to continue server-side development as well; doing so may result in lost work.

You can access the **ObjectScript: Export Code from Server...** utility as follows:

1. If you have not already done so, [connect your InterSystems server to a client-side workspace folder](#GVSCO_clientflow_connect).
2. From any view container, invoke the **ObjectScript: Export Code from Server...** command from the [Command Palette](#GVSCO_intro_vscodenotes_palette). The command displays a menu that lists the documents in the connected namespace which match your `objectscript.export` [settings](#GVSCO_settings_objectscript) (which filter documents by category, name, and other criteria). Initially, all of the listed documents are selected.
3. Using the menu, clear the checkbox for each file that you do not want to export, as illustrated in the following image:

> **Figure 30** — image omitted (see PDF page 41)

  To search for a file by name, enter a search string into the lookup field at the beginning of the menu. To select or deselect all of the files which are currently displayed in the menu, select or clear the checkbox which accompanies the lookup field.

4. Select **OK** or press **Enter** to export the selected documents. Press **Esc** to cancel.

<a id="GVSCO_clientflow_export_xml"></a>

#### 7.3.3 Extract the Contents of an XML Export File

You can also populate your client-side workspace by extracting documents from an XML export file, as follows:

1. [Export an XML file](#GVSCO_xml_export) that contains the desired documents from the InterSystems server that hosts them.
2. If you have not already done so, open the client-side workspace where you would like to extract the documents, and ensure that it is connected to an InterSystems server. The extension requires an active server connection to convert the contents of an XML file.extension uses this server to convert the contents of the XML file; it does not write anything to the server. The server does not need to be the same as the server from which you exported the XML file.
3. Place the XML export file within the connected workspace directory.

4.

> **Figure 31** — image omitted (see PDF page 41)

Navigate to the Explorer view container by selecting the **Explorer** button   in the Activity Bar, and locate the XML export file.

5. Invoke the **Extract Documents from XML File...** command on the XML file in either of the following ways:
  - Select the file in the Explorer, and then invoke **ObjectScript: Extract Documents from XML File...** command from the Command Palette.
  - Right-click on the file in the Explorer, and select **Extract Documents from XML File...** from its context menu.

The command displays a menu which lists all of the documents which are contained within the XML file. Initially, all of the listed documents are selected.

6. Using the menu, clear the checkbox for each file that you do not want to extract, as illustrated in the following image:

> **Figure 32** — image omitted (see PDF page 42)

  To search for a file by name, enter a search string into the lookup field at the beginning of the menu. To select or deselect all of the files which are currently displayed in the menu, select or clear the checkbox which accompanies the lookup field.

7. Select **OK** or press **Enter** to extract the selected documents. Press **Esc** to cancel.

> [!NOTE]
> The command does not overwrite existing files. If a file for a selected document already exists in your workspace folder, the command skips that document and displays an error message. The [ObjectScript output channel](#GVSCO_ui_output) lists the files which it skipped.

<a id="GVSCO_clientflow_import"></a>

### 7.4 Import Edits into the Server

By default, the ObjectScript extension automatically synchronizes your InterSystems server to reflect any changes you make to files within the client-side workspace folder to which it is connected. This includes changes that you make within VS Code itself as well as other changes that you make using other applications while VS Code is open. (For example, if you delete a `.cls` file using your operating system’s file browser or the `rm` shell command while VS Code is open, the extension deletes the corresponding class from the server.)

> [!NOTE]
> You can configure when the extension automatically synchronizes client-side changes to the server by editing the `objectscript.syncLocalChanges` [setting](#GVSCO_settings_objectscript). When set to `"vscodeOnly"`, the extension only synchronizes changes that you make within VS Code. When set to `"none",` the extension does not automatically synchronize any changes. The default value, `"all"`, synchronizes all changes.

You can configure whether or not the extension compiles changes automatically when you save them using the `objectscript.compileOnSave` setting.

When it is necessary to import client-side documents into a connected InterSystems server manually, you can do so in either of the following ways:

- [Use the Explorer view](#GVSCO_clientflow_import_explorer) to select files or folders to import from your client-side workspace.
- Invoke the **ObjectScript: Import Files...** command. This command enables you to import files from any location on your local file system, and it supports a variety of files—including XML export files and legacy routine files. For more information about this command, refer to [Import Documents from an XML File](#GVSCO_xml_import).

<a id="GVSCO_clientflow_import_explorer"></a>

#### 7.4.1 Import from the Explorer View

To import files or folders from your client-side workspace folder using the Explorer view, perform the following steps:

1. If you have not already done so, [connect your workspace to the InterSystems server](#GVSCO_clientflow_connect) to which you would like to import your documents.

2.

> **Figure 33** — image omitted (see PDF page 43)

Navigate to the Explorer view container by selecting the **Explorer** button   in the Activity Bar.

3. Right-click on the file or folder which contains the documents that you want to import.
4. Select one of the following options from the context menu:
  - **Import and Compile** — Imports the code onto the server and then attempts to compile it.
  - **Import Without Compilation** — Imports the code onto the server, but does not attempt to compile it.

> [!TIP]
> By default, when you trigger the import of a file which you have modified, the ObjectScript extension prompts you to confirm that you want to overwrite the version of the file on the server. However, usually when you decide to edit code on the client-side, it is because you intend for the client-side files to act as the source of truth. In such circumstances, this safeguard is unnecessary and potentially risky: if you decline to overwrite the server-side version of a file by mistake, you could accidentally discard your work. To disable this prompting, change the `objectscript.overwriteServerChanges` [setting](#GVSCO_settings_objectscript) to `true`.

<a id="GVSCO_clientflow_abstractdocs"></a>

### 7.5 Work with Other Document Types

In addition to code files such as classes and routines, the InterSystems ObjectScript extension for VS Code also supports client-side editing for other types of documents, including [InterSystems IRIS Business Intelligence folder items](https://docs.intersystems.com/irislatest/csp/docbook/Doc.View.cls?KEY=D2GS_glossary) (`.dfi`), [data lookup table files](https://docs.intersystems.com/irislatest/csp/docbook/Doc.View.cls?KEY=ECONFIG_lookup_tables#ECONFIG_other_lookup_tables) (`.lut`), and user-added file types.

The ObjectScript Explorer makes these documents available for [export](#GVSCO_clientflow_export) within a connected server-namespace’s **Other** directory. By default, the ObjectScript extension exports these documents into the connected client-side workspace folder’s `/src/` subfolder, alongside other file types. If you set the `objectscript.export.addCategory` setting to `true`, the ObjectScript extension exports these documents into subfolders nested within the `/src/` folder: `./src/dfi/` for `.dfi` files, `./src/oth/` for all others. The ObjectScript extension organizes `.dfi` files further when `objectscript.export.atelier` is set to `true`. For more information about this and other export settings, refer to the [InterSystems ObjectScript settings reference](#GVSCO_settings_objectscript).

You can import these documents from your client-side workspace [from the Explorer view](#GVSCO_clientflow_import_explorer) (the **Import Files...** command does not accept these file types). The ObjectScript extension imports `.dfi` files from a workspace folder onto the server using a name which matches the `objectscript.export` settings that you specify. When the extension imports any other supported document type from a workspace folder onto the server, it uses the last part of the file’s path on the client file system as the name of the file on the server. For example, a file with the client-side path `/src/other/testalerts.lut` would be imported onto the server as `testalerts.lut`.

<a id="GVSCO_serverflow"></a>

## 8 Edit Code Directly on an InterSystems Server

This page describes how to configure a Visual Studio Code (VS Code) workspace for editing code directly on an InterSystems® server. (It assumes that you have already [defined a connection profile](#GVSCO_serverprofile) for the target server.) [Compared with client-side editing](#GVSCO_connect_workspaces), server-side editing may be preferable when your source control solution interfaces directly with your server.

To access code directly on an InterSystems server, you must add a virtual folder to a workspace which corresponds to a set of code documents on that server. [Add a Virtual Folder to Your Workspace](#GVSCO_serverflow_addfolder) describes the convenient interfaces that the InterSystems ObjectScript extension for VS Code provides for adding a virtual folder for the full non-system contents of a server’s namespace or for [a filtered subset of those contents](#GVSCO_serverflow_addfolder_custom). You can configure a virtual folder to allow its contents to be edited, or (when desired) to allow read-only access.

[Editing the Workspace File](#GVSCO_serverflow_workspacefile) describes how to further configure a server-side workspace’s virtual folders (as well as other settings) by editing the workspace settings file directly.

In situations where it is necessary to define settings for specific server-side folders independently, [Configure an InterSystems Server to Maintain Folder-Specific Settings](#GVSCO_serverflow_folderspec) outlines the additional server-side configuration required to support this.

If you use projects to organize your code (for example, because you are migrating from InterSystems Studio), [Work with Projects](#GVSCO_serverflow_project) describes how to manage projects and how to add a virtual folder for a project to your workspace.

Once you have configured a virtual folder for your workspace, any edits you make to code within the virtual folder are saved and compiled directly on the server. For instructions on how to test and debug your code using the InterSystems ObjectScript Extension Pack for VS Code, refer to the [Develop ObjectScript Unit Tests](#GVSCO_unittest) page and the [Run and Debug Your ObjectScript Code](#GVSCO_debug) page, respectively.

> [!IMPORTANT]
> If you decide to edit the code for your project on the server side, remain consistent. Do not make edits using client-side copies of source code files as well, as doing so introduces considerable risks: client-side and server-side changes may conflict and result in lost work; client-side edits may not be tracked by your server-side source control solution.

<a id="GVSCO_serverflow_addfolder"></a>

### 8.1 Add a Virtual Folder to Your Workspace

To quickly create a virtual folder in your current workspace which accesses all the user-created classes and routines within a single namespace on your server, perform the following steps:

1.

> **Figure 34** — image omitted (see PDF page 46)

Navigate to the InterSystems view container by selecting the **InterSystems** button   in the Activity Bar.

2. In the InterSystems **Servers** view, expand the server you want to connect to. If necessary, [sign into the server](#GVSCO_connect_auth).
3. Expand your target server’s **Namespaces** directory.
4. **•** To view or edit source code across an entire namespace:
  a. Hover over the target namespace. If the server supports server-side editing, command buttons appear, as illustrated in the following image:

> **Figure 35** — image omitted (see PDF page 46)

  - To view or edit source code for a single project only:
    a. Expand the directory for the namespace which contains the target project.
    b. Expand the **Projects** directory for that namespace.
    c. Hover over the target project. If the server supports server-side editing, command buttons appear, as illustrated in the following image:

> **Figure 36** — image omitted (see PDF page 46)

For more information about projects, see [Work with Projects](#GVSCO_serverflow_project).

5. Select the appropriate command button for your use case:
  - Select the edit (pencil) button to add a virtual `isfs://` folder to your workspace. The `isfs` protocol allows you to make direct edits to the code on the server.
  - Select the view (eye) button to add a virtual `isfs-readonly://` folder to your workspace. The `isfs-readonly` protocol allows you to view code on the server, but prevents you from making any changes to it.
  - Hold the **Alt** or **Option** key while selecting the edit or view button to add a folder that also gives you access to server-side web application files (such as `.csp` files).

For an entire namespace, the virtual folder has a URI with the form `isfs://server:namespace/` or `isfs-readonly://server:namespace`. For a virtual project folder, the URI has the form `isfs://server:namespace/?project=projectName` or `isfs-readonly://server:namespace/?project=projectName`.

> [!NOTE]
> The string `isfs` which appears in the URI for folders configured for server-side editing stands for InterSystems File Service. It is a simple protocol which was created by InterSystems to implement the VS Code [FileSystemProvider API](https://code.visualstudio.com/api/references/vscode-api#FileSystemProvider). This API allows a remote location to be represented as a local one. It works well for making artefacts in an InterSystems IRIS namespace look like local files.

If you require more granular control over the contents of your virtual folder, see [Configure a Custom Virtual Folder](#GVSCO_serverflow_addfolder_custom).

Once you have added a virtual folder, VS Code opens the Explorer view showing the added namespace. In the following image, the workspace includes the Sample and User packages in the `src` folder on the client, and the Sample and User packages in the `USER` namespace on the server, with read-only access:

> **Figure 37** — image omitted (see PDF page 47)

When you add a virtual folder to an empty or unsaved workspace, VS Code stores configuration settings for this virtual folder within a temporary file. You can save these workspace settings for later access in an arbitrarily-named file with a `.code-workspace` extension. You can also configure workspace settings by modifying this `.code-workspace` file directly, as described in [Editing the Workspace File](#GVSCO_serverflow_workspacefile).

> [!IMPORTANT]
> If you are editing your code on the client-side (for example, to use Git for source control), InterSystems strongly recommends that you avoid using `isfs://` to perform server-side editing within the same workspace. Where it is necessary to access server-side code within a workspace which is configured for client-side editing, use `isfs-readonly` (as in the preceding example) to avoid introducing conflicts between server-side and client-side code.

<a id="GVSCO_serverflow_addfolder_custom"></a>

#### 8.1.1 Configure a Custom Virtual Folder

If you want more granular control over how your server-side workspace is organized, you can configure a virtual folder which accesses a *subset* of documents within a server’s namespace, filtered by various criteria. You can add a filtered virtual folder by performing the following steps:

1. From any view container, invoke the **ObjectScript: Add Server Namespace to Workspace** command from the [Command Palette](#GVSCO_intro_vscodenotes_palette).

> [!NOTE]
> If you have one or more client-side folders open in the current workspace, this command only allows you to open read-only (`isfs-readonly://`) virtual folders.

> **Figure 38** — image omitted (see PDF page 47)

  Alternatively, if you do not currently have a workspace open, you can navigate to the Explorer   view and select the **Choose Server and Namespace** button, as shown in the following image:

> **Figure 39** — image omitted (see PDF page 48)

2. Pick the name of an existing server connection profile from the list, or click the `+` (plus) button to [add a new server connection profile](#GVSCO_serverprofile_add).

> **Figure 40** — image omitted (see PDF page 48)

3. If necessary, [sign into the server](#GVSCO_connect_auth).
4. Choose a namespace from the list retrieved from the target server.

> **Figure 41** — image omitted (see PDF page 48)

5. Choose an access mode—editable (`isfs://`) or read-only (`isfs-readonly://`) from the list.

> **Figure 42** — image omitted (see PDF page 49)

6. Choose the category of files to display (code files, web application files, or contents of a server-side project).

> **Figure 43** — image omitted (see PDF page 49)

  - If you choose to show web application files, you have the option to specify which web application you want to display files for:

> **Figure 44** — image omitted (see PDF page 49)

  - If you choose to show the contents of a project, select the project (see [Work with Projects](#GVSCO_serverflow_project) for more information about working with projects):

> **Figure 45** — image omitted (see PDF page 50)

  - If you choose to create your own filter of files to display, select your desired filter options:

> **Figure 46** — image omitted (see PDF page 50)

VS Code adds the virtual folder which you have configured to your current workspace.

<a id="GVSCO_serverflow_open"></a>

### 8.2 Open an InterSystems Document

In general, you can interact with the contents of a workspace’s [virtual folders](#GVSCO_serverflow_addfolder) in the same way that you interact with local workspace folders. This means you can open a server-side InterSystems document for viewing or editing in several ways:

- Browse the contents of a virtual folder in the Explorer view, and select a document to open it.
- Search for and open documents by name using [the **Open InterSystems Document...** command](#GVSCO_ui_opendoc) that the ObjectScript extension implements.
- Use VS Code’s Open (**Ctrl+O**) or Quick Open (**Ctrl+P**) commands. Note, however, that you must [enable the Proposed APIs](https://github.com/intersystems-community/vscode-objectscript#enable-proposed-apis) to use Quick Open with InterSystems documents, and that these commands are subject to [some limitations](#GVSCO_ui_opendoc) which do not apply to the **Open InterSystems Document...** command.

<a id="GVSCO_serverflow_workspacefile"></a>

### 8.3 Edit Workspace Settings (the .code-workspace File)

When you use the ObjectScript extension to add a server-side virtual folder to an empty or unsaved VS Code workspace, the extension stores the configuration details in a temporary file. If you want to save a workspace configuration for later access, you can do so in an arbitrarily-named file with the `.code-workspace` extension.

The `.code-workspace` file is a JSON file which you can edit directly. What follows is a simple example:

```json
{
  "folders": [
    {
      "name": "iris184:USER",
      "uri": "isfs://iris184:user"
    }
  ],
  "settings": {}
}
```

- The `"name"` property provides a name for this server-side folder.
- The `"uri"` property indicates the location of documents on the server. The supplied value has three components:
  - The first component can be either `isfs` or `isfs-readonly`. These values specify that the folder is on an InterSystems IRIS server. `isfs-readonly` specified read-only access.
  - The value following the `/` (forward slash) specifies the name of the server.
  - The value following the `:` (colon) specifies the namespace in lowercase characters.
- The `"settings"` object can contain any other [settings](#GVSCO_settings) you wish to configure for your workspace.

To add more root folders to your workspace, giving you access to code in a different namespace, or on a different server, use the context menu on your existing root folder to invoke the **Add Server Namespace to Workspace...** command. This command is also available in the Command Palette. You can also modify the `.code-workspace` folder directly following the conventions demonstrated in the examples in this section.

The example which follows describes a two-folder workspace in which the second folder gives read-only access to the %SYS namespace:

```json
{
  "folders": [
    {
      "name": "iris184:USER",
      "uri": "isfs://iris184:user"
    },
    {
      "name": "iris184:%SYS (read-only)",
      "uri": "isfs-readonly://iris184:%sys"
    }
  ],
  "settings": {}
}
```

Root folders can be re-sequenced using drag/drop in the Explorer view, or by editing the order their definition objects appear within the `"folders"` array in the JSON.

<a id="GVSCO_serverflow_workspacefile_advanced"></a>

#### 8.3.1 Advanced Workspace Configurations

The following is a more complex example of a `.code-workspace` file:

```json
{
  "folders": [
    {
      "name": "myapp",
      "path": ".",
    },
    {
      "uri": "isfs://myapp",
      "name": "server",
    },
    {
      "uri": "isfs://myapp:user",
      "name": "user",
    },
    {
      "uri": "isfs://myapp:%sys",
      "name": "system",
    },
    {
      "uri": "isfs://user@hostname:port?ns=%SYS",
      "name": "system (alternative syntax)",
    }
  ],
  "settings": {
    "files.exclude": {},
    "objectscript.conn": {
      "active": true,
      "username": "_system",
      "password": "SYS",
      "ns": "MYAPP",
      "port": 52773,
    }
  }
}
```

This example defines a workspace with the following features:

- The workspace contains multiple virtual folders, corresponding to multiple namespaces on the same InterSystems IRIS server.
- The connection settings for the server are defined within the scope of the workspace, in the `"settings"` section. Any other workspace-scoped settings would also be defined in this section.
- The workspace includes a local folder with `"myapp"` defined as the root display name (the `"name"` property). This matches the `"myapp"` query in the `isfs://` URI for one of the virtual folders. This correspondence allows you to maintain specialized folder-scoped settings for the virtual folder in a `/.vscode/settings.json` file in the local folder. See [Configure an InterSystems Server to Maintain Folder-Specific Settings](#GVSCO_serverflow_folderspec) for more information.

> [!IMPORTANT]
> InterSystems strongly discourages users from combining server-side virtual folders and client-side local folders within the same workspace.

<a id="GVSCO_serverflow_workspacefile_webapp"></a>

#### 8.3.2 Web Application (CSP) Files

To edit web application files (also known as CSP files) on a server, configure the URI as follows:

`isfs://server:namespace{csp_application}?csp`

For example, the following URI gives you access to the server-side files of the `/csp/user` application. The `csp` query parameter is mandatory and the suffix on the server name must specify the correct namespace for the web application. For example:

`"uri": "isfs://myserver:user/csp/user?csp"`

Changes you make to files opened from this root folder of your VS Code workspace will be saved onto the server.

> [!NOTE]
> If your VS Code workspace contains a virtual folder for a server namespace and you have [configured folder-specific settings for it](#GVSCO_serverflow_folderspec), any virtual folders that you create for web applications within that namespace inherit the folder-specific settings for the server namespace folder by default. You can override this behavior by configuring folder-specific settings for the web application’s virtual folder as well.

<a id="GVSCO_serverflow_workspacefile_filters"></a>

#### 8.3.3 Other Filter and Display Options

The query string of the `"uri"` property accepts several parameters that control filtering and display of the server-side entities. The examples below access the USER namespace on the server whose definition is named ‘myserver’.

- `isfs://myserver:user/?generated=1` shows generated files in addition to not generated files.
- `isfs://myserver:user/?system=1` shows files from `%` packages and the `INFORMATION.SCHEMA` package, in addition to other files.
- `isfs://myserver:user/?project=prjname` shows only files in project `prjname`. Cannot be combined with any other parameter.
- `isfs://myserver:user/?mapped=0` hides files that are mapped from a non-default database.
- `isfs://myserver:user/?filter=%Z*.mac,%z*.mac` — a comma-delimited list of search options, ignoring type. The default is `*.cls`, `*.inc`, `*.mac`, `*.int`. To see all files, use `*`.
- `isfs://myserver:user/Utils?filter=*.cls` shows only `.cls` files within the `Utils` package and its subpackages.

> [!NOTE]
> As suggested by the preceding example, the wildcard character (`*`) cannot be used in a medial position within a filter string (for example, to filter by both an initial package name string and a file type). In other words, `isfs://myserver:user/?filter=Utils*.cls` would filter for files with the literal name `Utils*.cls`.

The options `generated` and `mapped` can be combined with each other, and with `filter`.

To modify the query parameters or name of an existing workspace folder, run the **Modify Server-Side Workspace Folder...** command from the Command Palette or the Explorer context menu.

<a id="GVSCO_serverflow_folderspec"></a>

### 8.4 Configure an InterSystems Server to Maintain Folder-Specific Settings

Within a VS Code workspace, settings which apply to a single root folder are defined in a `settings.json` file, placed in a `/.vscode/` subfolder. These settings take precedence over settings defined `.code-workspace` for actions within that folder.

If you want to configure folder-specific settings for a server-side virtual folder (including code snippets and debugging configurations), you must configure the InterSystems server to serve a `/.vscode/settings.json` file.

Use the Management Portal for your target InterSystems IRIS server to [create a web application](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GAUTHZ_apps#GAUTHZ_apps_createedit) named `_vscode` by performing the following steps:

1. Navigate to the **Create New Web Application** page (illustrated in the image below) from the Management Portal home page by selecting **System Administration** > **Security** > **Applications** > **Web Applications**, then **Create New Web Application.**

> **Figure 47** — image omitted (see PDF page 54)

2. Enter the following values:
  - **Name**: —enter `/_vscode`
  - **Description** — a brief description
  - **Namespace** — select %SYS
  - **Enable Application** — select
  - **Enable** — select **CSP/ZEN**
  - **Allowed Authentication Methods** — select **Password**
  - **CSP File Settings: Physical Path** — enter a physical path appropriate for your platform and your installation folder
  - **CSP File Settings: Web Settings** — clear the **Auto Compile** option
3. Save the configuration.

If you have an isfs-type workspace root folder that connects to a namespace on this server as a user with the `%DB_IRISSYS:READ` privilege, you can now write and read folder-specific settings. You can review and edit folder-specific settings in the VS Code Settings Editor by selecting the tab which corresponds to the folder, as illustrated in the following image:

> **Figure 48** — image omitted (see PDF page 55)

> [!TIP]
> If you want to define and edit settings for a folder using the VS Code Settings Editor exclusively, simply create a `/.vscode/settings.json` file which consists of an empty JSON object (`{}`) within the folder. This adds a tab in the Settings Editor for the folder; you can make all subsequent edits to the folder’s folder-specific settings there.

To create a folder-specific snippets file by selecting the **Preferences: Configure User Snippets** command:

> **Figure 49** — image omitted (see PDF page 55)

To edit the server-side namespace-specific files for all namespaces directly through VS Code, add an isfs-type root folder with the following URI:

`isfs://servername:%sys/_vscode?csp`

For a single namespace (for example, USER) the URI would be as follows:

`isfs://servername:%sys/_vscode/USER?csp`

<a id="GVSCO_serverflow_project"></a>

### 8.5 Work with Projects

A project is a named set of class definitions, routines, include files, web application files, or other documents within a single namespace on an InterSystems server. A namespace can contain any number of projects, and a document can belong to any number of projects.

Projects are a feature of InterSystems Studio. You do not need to use projects to edit code on the server, but you may want to use them in the following situations:

- You are migrating from Studio and want to continue using an existing project.
- The [filter options](#GVSCO_serverflow_addfolder_custom) for a virtual folder do not provide enough control over which documents the folder contains.
- You want to edit web application (CSP) files and other documents within the same virtual folder.

If you want to edit the contents of a project on the client side instead, you can export them into a client-side workspace folder using the **ObjectScript: Export Project Contents from Server...** command, which functions in the same way as [the **ObjectScript: Export Code from Server...** command](#GVSCO_clientflow_export_command).

<a id="GVSCO_serverflow_project_explorer"></a>

#### 8.5.1 Use the InterSystems Projects Explorer

The InterSystems Projects Explorer provides the most convenient way to manage projects. By default, it appears within the [InterSystems view container](#GVSCO_ui_cosview).

When your workspace contains one or more server-side virtual folders, the Projects Explorer displays a root node for each server namespace (server-namespace) that those folders connect to. Expand a server-namespace node to view the projects it contains; expand a project node to view the documents that the project contains:

> **Figure 50** — image omitted (see PDF page 56)

To view the projects in a namespace that your workspace does not connect to, hover over a server-namespace node and select the **View Projects in Another Namespace...** button (`+`). You can select a namespace on any server for which you have [defined a connection profile](#GVSCO_serverprofile).

If your workspace does not contain any server-side virtual folders, the Projects Explorer instead displays an **Add Server** **Namespace to Workspace** button, which you can use to [add one](#GVSCO_serverflow_addfolder_custom).

<a id="GVSCO_serverflow_project_create"></a>

#### 8.5.2 Create a Project

You can create a project in either of the following ways:

- Right-click a server-namespace node in the Projects Explorer and select **Create Project**.
- Invoke the **ObjectScript: Create Project** command from the [Command Palette](#GVSCO_intro_vscodenotes_palette).

A project name must be unique within its server-namespace. You can also provide an optional description. The description appears when you hover over the project’s node in the Projects Explorer, and below the project’s name when you select a project from a menu.

<a id="GVSCO_serverflow_project_modify"></a>

#### 8.5.3 Modify a Project

You can add items to a project or remove items from it in any of the following ways:

- From the Projects Explorer:
  - To add items, right-click the project node, or one of its document type nodes (such as **Classes** or **Routines**), and select **Add Items to Project...**. If you right-click a document type node, the menu lists only documents of that type.
  - To remove an item, right-click its node and select **Remove from Project**. If you remove a package or directory node, you also remove all of its contents from the project.
  - To remove several items at once, right-click the project node and select **Remove Items from Project...**.
- From a [virtual folder for the project](#GVSCO_serverflow_project_edit) (that is, a root `isfs://` or `isfs-readonly://` folder whose URI includes the `project` query parameter):
  - To add items, right-click the root folder and select **Add Items to Project...**.
  - To remove an item, right-click its node and select **Remove from Project**. If you remove a package or directory node, you also remove all of its contents from the project.
  - To remove several items at once, right-click the root folder and select **Remove Items from Project...**.
- From the [Command Palette](#GVSCO_intro_vscodenotes_palette): invoke the **ObjectScript: Add Items to Project...** or **ObjectScript: Remove Items from Project...** command.

**8.5.3.1 Use the Add Items to Project Menu**

However you invoke it, the **Add Items to Project...** command displays the same menu. The menu lists the items in the namespace which the project does not already contain:

> **Figure 51** — image omitted (see PDF page 57)

The menu includes the following elements:

- Title bar — Select the icons to show or hide system items and generated items, respectively.
- Input box row:
  - Select the checkbox to select all of the items which are currently displayed.
  - Type in the input box to filter the items which are displayed.
  - Select **OK** to add the selected items to the project.
- Item rows:
  - Select an item’s checkbox to select the item. If the item is a package or CSP directory, this also selects all of its contents, even though the checkboxes for those items do not appear selected.
  - The icon before each item’s name represents its type. These icons match the icons in the Projects Explorer and the [ObjectScript Explorer](#GVSCO_ui_cosview_explorer).
  - Each row displays the item’s short name (as it would appear in a file system), followed in less prominent text by its full name, which includes its package or CSP directory.
  - Select the arrow icon for a package or directory to show or hide its contents.

<a id="GVSCO_serverflow_project_delete"></a>

#### 8.5.4 Delete a Project

You can delete a project in either of the following ways:

- Right-click the project’s node in the Projects Explorer and select **Delete Project**.
- Invoke the **ObjectScript: Delete Project** command from the [Command Palette](#GVSCO_intro_vscodenotes_palette).

<a id="GVSCO_serverflow_project_edit"></a>

#### 8.5.5 Add a Virtual Folder for a Project

To view or edit the documents in a project, add a virtual folder for the project to your workspace in any of the following ways:

- Right-click the project’s node in the [Projects Explorer](#GVSCO_serverflow_project_explorer) and select **Add Workspace Folder for Project**.
- In the InterSystems Servers view, expand the namespace’s **Projects** directory and select a command button for the project, as described in [Add a Virtual Folder to Your Workspace](#GVSCO_serverflow_addfolder).
- Invoke the **ObjectScript: Add Server Namespace to Workspace** command and choose to show the contents of a project, as described in [Configure a Custom Virtual Folder](#GVSCO_serverflow_addfolder_custom).
- Add a folder definition which uses the [`project` query parameter](#GVSCO_serverflow_workspacefile_filters) to your [`.code-workspace` file](#GVSCO_serverflow_workspacefile) directly, as in the following example:

  ```json
  {
    "uri": "isfs://myserver:user/?project=prjname",
    "name": "prjname"
  }
  ```

<a id="GVSCO_serverflow_project_notes"></a>

#### 8.5.6 Resolve Project Privilege Errors

If you receive the error `ERROR #5540: SQLCODE: -99 Message: User abc is not privileged for the` `operation` when you expand the Projects Explorer or view a project’s contents in a virtual folder, grant the user (or a SQL role that the user holds) the following SQL privileges. In this example, the user is named `abc`:

```
GRANT SELECT, INSERT, UPDATE, DELETE ON %Studio.Project, %Studio.ProjectItem TO abc
GRANT EXECUTE ON %Studio.Project_ProjectItemsList TO abc
```

<a id="GVSCO_serveractions"></a>

## 9 Configure and Perform Server Actions within VS Code

Once you have connected your Visual Studio Code (VS Code) environment to an InterSystems® server, the InterSystems ObjectScript extension for VS Code provides access to the Server Actions menu, which allows you to execute various operations on the connected server, as described in [Perform a Server Action](#GVSCO_serveractions_perform).

By default, the Server Actions menu includes options to open the server’s Management Portal, access any [InterSystems Studio add-ins](#GVSCO_serveractions_perform_addins) which are available on the server, execute [server-side source control commands](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ASC), and more.

The Server Actions menu is also extensible: [Add Custom Options](#GVSCO_serveractions_addcustom) describes how to configure the ObjectScript extension to execute custom Server Actions.

<a id="GVSCO_serveractions_perform"></a>

### 9.1 Perform a Server Action

Clicking on the server and namespace in the [status bar](#GVSCO_ui_statusbar) opens the menu of Server Actions which you can perform on the server, as illustrated in the following image:

> **Figure 52** — image omitted (see PDF page 60)

Alternatively, you can access this Server Actions menu by opening the Command Palette and selecting the **ObjectScript:** **Server Actions...** command.

<a id="GVSCO_serveractions_perform_addins"></a>

#### 9.1.1 Studio Add-ins

By selecting **Open Studio Add-in** from the Server Actions menu, you can access InterSystems Studio add-in wizards which are available on the server, directly within VS Code. The wizards provide the same options within VS Code as they did within InterSystems Studio. As such, refer to the documentation for [your desired add-in](GSTUDIO.md#GSTUDIO_addin) for further instructions.

<a id="GVSCO_serveractions_perform_sc"></a>

#### 9.1.2 Custom Server-Side Menus (Source Control or Other)

The Server Actions menu options **Server Source Control...** and **Server Command Menu...** allow you access custom menus which you have implemented on your server by defining classes which extend `%Studio.Extension.Base` or `%Studio.SourceControl.Base`.

Refer to [Adding Custom Menus](GSTUDIO.md#GSTUDIO_custmenu) (in the InterSystems Studio documentation) and [Source Control Integration](https://docs.intersystems.com/irislatest/csp/docbook/Doc.View.cls?KEY=ASC#ASC_Hooks_extending_studio) (in the InterSystems IRIS documentation) for instructions on how to configure menus for source code control and other purposes. Entries from menus named %SourceMenu and %SourceContext appear in the **Server Source Control** menu, provided the source control class does not disable the entry. (For example, the source control class may disable checkout if the file is already checked out.)

> [!NOTE]
> If your source control class implements a UserAction() which opens a web page, you may need to modify your implementation so that the user action functions as desired when VS Code displays the web page within an iframe. See [Adapting Web Page User Actions for VS Code](#GVSCO_fromstudio_sourcecontrol_webpageaction) for guidance.

<a id="GVSCO_serveractions_addcustom"></a>

### 9.2 Add Custom Options to the Server Actions Menu

You can add custom entries to the Server Actions menu by modifying the `objectscript.conn.links` configuration object in the [user-level `settings.json`](#GVSCO_vscodenotes_settings) for the ObjectScript extension. This object consists of key-value pairs where the key is the label displayed in the menu and the value is the URI the action opens. The following variables are available for substitution in the URI:

- `${host}` — the hostname of the connected server. For example: `localhost`
- `${port}` — the port of the connected server.
- `${serverURL}` — the full connection string for the server, including the protocol, [<baseURL>](GCGI.md#GCGI_intro_howitworks_url) for your instance, and path prefix. For example: `http://localhost:443/pathPrefix`
- `${ns}` — the namespace that you are connected to. The value is URL encoded. For example: `%25SYS` or `USER`
- `${namespace}` — The raw namespace parameter for the connection. For example, `user`
- `${classname}` — the name of the class which is currently open, or an empty string if the currently opened document is not a class.
- `${classnameEncoded}` — a URL encoded version of `${classname}`.
- `${project}` — the name of the server-side project which is currently open, or an empty string if no project is open.
- `${username}` — the username for the user account you are currently using to connect to the server.

Here is an example of a custom server action configuration:

```
"objectscript.conn": {
    "links": {
        "Portal Explorer": "${serverUrl}/csp/sys/exp/%25CSP.UI.Portal.ClassList.zen?$NAMESPACE=${ns}"
    },
}
```

The preceding server action configuration adds an entry to the Server Actions menu, as illustrated in the following image:

> **Figure 53** — image omitted (see PDF page 61)

<a id="GVSCO_unittest"></a>

## 10 Develop ObjectScript Unit Tests

The InterSystems® ObjectScript extension for Visual Studio Code (VS Code) leverages VS Code’s testing API and the InterSystems [%UnitTest framework](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GUNITTEST_about) to enable you to run and debug methods from [classes which extend %UnitTest.TestCase](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GUNITTEST_create), right within the VS Code interface.

Regardless of whether you are editing on the client-side or the server-side, you can accelerate development for your ObjectScript project by integrating unit test development into your VS Code workflow.

<a id="GVSCO_unittest_prerequisites"></a>

### 10.1 Prerequisites

Running or debugging ObjectScript tests within a VS Code workspace requires the following:

- Visual Studio Code version 1.83.0 or later.
- InterSystems ObjectScript extension for VS Code version 2.12.1 or later.
- An active server connection to an instance of InterSystems IRIS version 2023.3 or later.
  - The value of the ^UnitTestRoot global for the instance must be set to an existing directory within the local filesystem. (This is required so that the extension can [execute unit tests using %UnitTest.Manager methods](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GUNITTEST_execute). The extension does not use the value of ^UnitTestRoot.)

<a id="GVSCO_unittest_setup"></a>

### 10.2 Setup

To run or debug ObjectScript tests within VS Code:

1. Open the workspace that you are developing tests in. Tests can be run from a single- or multi-root workspace, clientor server-side. (See [Connect a Workspace to Your InterSystems Server.](#GVSCO_connect))

> [!NOTE]
> You cannot run unit tests within the `%SYS` namespace of an InterSystems server.

2. Ensure that the [ObjectScript extension setting](#GVSCO_settings_objectscript) `objectscript.unitTest.enabled` is set to `true` for the workspace. (This is the setting’s default value.)
3. For client-side workspace folders: edit the ObjectScript extension setting `objectscript.unitTest.relativeTestRoots` so that it specifies the relative paths within your workspace folder where your test classes are located. See the [User and Workspace Settings](https://code.visualstudio.com/docs/getstarted/settings) section of the VS Code documentation for further guidance with editing settings.
4. If test cases within a test directory require additional resources:
  - For *client-side* workspace folders: configure and populate an autoload subdirectory, as described in [Autoload Client-Side Resources](#GVSCO_unittest_setup_autoload).
  - For *server-side* workspace folders: ensure that all required resources are already loaded on the server.

<a id="GVSCO_unittest_setup_detect"></a>

#### 10.2.1 How the Extension Locates Your Unit Tests

Once you have configured your workspace as described in the preceding steps, the ObjectScript extension locates [classes which extend %UnitTest.TestCase](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GUNITTEST_create) and makes them available for [running and debugging within the VS Code interface](#GVSCO_unittest_run).

- For a client-side workspace, the extension locates applicable test classes within the directories specified by `objectscript.unitTest.relativeTestRoots`.
- For a server-side workspace, the extension locates applicable test classes within all workspace folders which are configured to include them. For example:
  - a server-side workspace folder which includes the contents of a project will display tests if the project includes applicable test classes.
  - a server-side workspace folder which includes the contents of the filter `filter=*.mac` will not display tests even if there are test classes in the namespace.

Within the test directory, the extension ignores test cases which are located in any directory with a name beginning with an underscore character (`_`) except in such cases where the name of the [autoload directory](#GVSCO_unittest_setup_autoload) begins with an underscore. This is consistent with the behavior of the %UnitTest.Manager class’s RunTest() method.

> [!NOTE]
> If you are editing on the client-side and you export a test class from the server using the [ObjectScript Explorer](#GVSCO_ui_cosview_explorer), the extension places that class within a `/src/` folder on the client-side workspace, regardless of where the test is stored on the workspace. This may result in duplicate copies of a class in two client-side locations.

When using a client-side editing workflow, InterSystems recommends editing on the client exclusively, and importing changes from the client onto the server.

<a id="GVSCO_unittest_setup_autoload"></a>

#### 10.2.2 Autoload Client-Side Resources

When you initiate the running or debugging of a test method in a client-side workspace, the ObjectScript extension can automatically load resources which your test methods require from a subdirectory within the test directory. These resources are loaded into a temporary location onto the server before the test case classes; upon conclusion of the running or debugging session, the extension deletes both the test case classes and the autoload resources from the server.

By default, the extension is configured to autoload UDL and XML files from `/_autoload/` if a directory with that name exists. You can modify the name of the autoload directory and control which types of files the extension loads within the [InterSystems ObjectScript extension settings](#GVSCO_settings_objectscript).

<a id="GVSCO_unittest_run"></a>

### 10.3 Run and Debug Your Unit Tests

For a test case class which is open in an editor, you can run a test case by selecting the green play button   which appears in as a margin decoration at the start of the method definition (beside the line number). To run all the test methods for the

class, select the “play all” button   at the beginning of the class definition. These margin decorations are visible in the following image:

> **Figure 54** — image omitted (see PDF page 65)

As shown in the following image, additional options are available by right-clicking one of these play buttons—including the option to debug:

> **Figure 55** — image omitted (see PDF page 66)

See [Run and Debug](#GVSCO_debug) for further guidance on debugging ObjectScript methods within VS Code.

> **Figure 56** — image omitted (see PDF page 66)

You can also run and debug tests within the *Testing Explorer*, which is available by selecting the beaker icon   from the Activity Bar. The Testing Explorer presents all the test methods in your workspace in a tree view, as shown in the following image:

> **Figure 57** — image omitted (see PDF page 66)

In addition to the graphic interfaces, the ObjectScript extension makes a variety of testing-related commands available in the Command Palette. To review a list of these commands, activate the Command Palette and search for “`Test:`”

<a id="GVSCO_unittest_run_results"></a>

#### 10.3.1 View Test Results

After running or debugging a test case, the decoration in the margin of the editor updates to reflect the state of the test result. The editor also allows you to view the output of an individual test inline. Both of these features are visible in the following image:

> **Figure 58** — image omitted (see PDF page 67)

To view test output within the editor in this way, select the **Peek Output** or **Peek Error** option from the context menu for the test’s margin decoration, or navigate to the desired test result from the inline output view for another test using the arrow buttons.

After running or debugging a test case, the Testing Explorer also updates to reflect the state of the test result, as depicted in the following image:

> **Figure 59** — image omitted (see PDF page 67)

You can also view results for all the tests you’ve run in the **Test Results** panel, depicted in the image which follows. A side bar provides a collapsible outline of results for any test runs you have not cleared; selecting a result from the sidebar displays a detailed view of results in the primary section of the panel.

> **Figure 60** — image omitted (see PDF page 68)

You can clear test results by selecting that option from the **Test Result** panel’s menu bar, the editor’s inline test result view, and the Test Explorer sidebar’s menu bar.

<a id="GVSCO_debug"></a>

## 11 Run and Debug Your ObjectScript Code

The InterSystems® ObjectScript Extension for Visual Studio Code (VS Code) provides support for ObjectScript debugging. It takes advantage of the debugging capabilities built into VS Code, so you may find these VS Code documentation resources useful:

- [Debugging Intro Video](https://code.visualstudio.com/docs/introvideos/debugging)
- [Debugging User Guide](https://code.visualstudio.com/docs/editor/debugging)

InterSystems also produced [a short video](https://learning.intersystems.com/course/view.php?id=1795&ssoPass=1) which walks through the steps in this documentation page.

Beginning with version 2026.3, InterSystems IRIS provides [a specific `%Development_Debug` resource](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSA_using_resources_admindev_dev) to secure access to the debugger, independently of other development operations. (Previous versions provided a single `%Development` resource to secure all development operations.) The same resource also secures access to the [InterSystems Lite Terminal](#GVSCO_debug_websocket).

> [!NOTE]
> For InterSystems IRIS® 2024.2 and versions of InterSystems IRIS which were released subsequent to that version,

the VS Code debugger’s [step action buttons](https://code.visualstudio.com/docs/editor/debugging#_debug-actions) can execute a single command at a time. Earlier versions of InterSystems IRIS only support line-level step execution.

By default, the ObjectScript extension executes command-level steps whenever the option is available. You can configure this behavior by modifying the `objectscript.debug.stepGranularity` [setting](#GVSCO_settings_objectscript).

<a id="GVSCO_debug_config"></a>

### 11.1 Create a Debug Configuration

To run and debug an ObjectScript class or routine or attach to a running process, you must define a debug configuration within a workspace’s settings file.

To define a debug configuration, perform the following steps:

1.

> **Figure 61** — image omitted (see PDF page 69)

Select the **Run and Debug** button   in the Activity Bar to navigate to the debugging view container.

2. If no debug configurations are available, you are prompted to define one within a `launch.json` file, as illustrated in the following image:

> **Figure 62** — image omitted (see PDF page 69)

  Select the link to create a `launch.json` file.

3. The link opens a menu of available debug environments, as illustrated in the following image.

> **Figure 63** — image omitted (see PDF page 70)

  Select the *ObjectScript Debug* menu option.

4. Once you have chosen a debug environment, VS Code creates and opens a `launch.json` file which contains the following default content:

  ```json
  {
      "version": "0.2.0",
      "configurations": [
          {
              "type": "objectscript",
              "request": "launch",
              "name": "XDebug"
          }
      ]
  }
  ```

  As needed, edit the defaults for these properties, which are mandatory for all debug configurations:

  - `"type"` — identifies the type of debugger to use. The value, `"objectscript"`, is supplied by the InterSystems ObjectScript extension.
  - `"request"` — identifies the type of action for this launch configuration. Possible values are `"launch"` (to run and debug a class or routine) and `"attach"` (to attach to a running process).
  - `"name"` — an arbitrary name to identify the configuration. This name appears in the **Start Debugging** drop-down list.
5. Provide the additional configuration properties relevant to the `"request"` type:
  - For a `"launch"` configuration, you must supply the `“program”` property, which specifies the routine or ClassMethod to run when launching the debugger, as shown in the following example:

    ```objectscript
    {
      "version": "0.2.0",
      "configurations": [
        {
          "type": "objectscript",
          "request": "launch",
          "name": "ObjectScript Debug HelloWorld",
          "program": "##class(Test.MyClass).HelloWorld()",
        },
        {
          "type": "objectscript",
          "request": "launch",
          "name": "ObjectScript Debug GoodbyeWorld",
          "program": "##class(Test.MyOtherClass).GoodbyeWorld()",
        }
      ]
    }
    ```

> [!NOTE]
> Whereas for some other languages, the debugging environment runs the currently active file by default, the ObjectScript debugging environment requires you to specify the routine or ClassMethod to use.

  - For an `"attach"` configuration, you may supply the following optional attributes:
    - `“processId”` — specifies the ID of process to attach to as a string or number. Defaults to `"${command:PickProcess}"`, which provides a drop-down list of process ID’s to attach to at runtime.
    - `“system”` — specifies whether to allow attaching to system process. Defaults to `false`.

The following example shows multiple valid ObjectScript `“attach”` configurations:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "type": "objectscript",
      "request": "attach",
      "name": "Attach-to-specific-process",
      "processId": 5678
    },
    {
      "type": "objectscript",
      "request": "attach",
      "name": "Select-process-at-runtime",
      "processId": "${command:PickProcess}"
    },
    {
      "type": "objectscript",
      "request": "attach",
      "name": "Select-process-including-system",
      "system": true
    }
  ]
}
```

<a id="GVSCO_debug_start"></a>

### 11.2 Starting a Debugging Session

You can select a debug configuration from the list VS Code provides in the **Run and Debug** field, available in the title bar of the debug view:

> **Figure 64** — image omitted (see PDF page 71)

Selecting the green arrow runs the selected debug configuration.

When you start an ObjectScript `"launch"` debug session, make sure that the file containing the program that you are debugging is open in your editor and is the active tab. VS Code will start a debug session with the server of the file in the active editor (the tab that the user is focused on).

When you start an ObjectScript `“attach”` debug session from a workspace which has multiple active server connections, the ObjectScript extension prompts you to select the server which contains the process that you want to debug. Otherwise, the extension attempts to attach to the specified process using the current active server connection.

The extension uses WebSockets to communicate with the InterSystems server during debugging. If you are experiencing issues when trying to start a debugging session, check that the InterSystems server’s web server allows WebSocket connections. (If you are using IIS on a Windows system, you may need to [enable support for WebSockets manually](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GCGI_private_web#GCGI_pws_manual_winvsc_websock).)

Debugging commands and items on the **Run** menu function much as they do for other languages supported by VS Code. For information on VS Code debugging, see the documentation resources listed at the start of this section.

<a id="GVSCO_debug_rest"></a>

### 11.3 Debug REST Services

The InterSystems ObjectScript Extension provides a [Webview](https://code.visualstudio.com/api/extension-guides/webview)-based graphical user interface that allows you to send a REST request and automatically start debugging the process on the server that handles it. With the InterSystems file that you want to debug open in the active text editor, you can show the GUI using the **Debug REST Service...** command. The command can be accessed in the Command Palette, the editor context menu, or the editor tab context menu. Follow the directions in the GUI to build your REST request and click the **Start Debugging** button to send the request and connect the debugger. Be sure you have a breakpoint set somewhere in the code that handles the request.

<a id="GVSCO_debug_troubleshoot"></a>

### 11.4 Troubleshoot Debugger Issues

If you are experiencing issues using the debugger, please follow these steps before opening an issue on GitHub. Note that the trace global may contain confidential information, so you should review the contents and mask/remove anything that you want to keep private.

1. Open the Terminal for the InterSystems IRIS instance you are connecting to, ensuring you are in the namespace which contains the class or routine you are debugging.
2. Run the command `Kill ^IRIS.Temp.Atelier("debug")`, then `Set ^IRIS.Temp.Atelier("debug")` `= 1`. These commands turn on the Atelier API debug logging feature. If you are on Caché or Ensemble, the global to modify in these commands `^CacheTemp.ISC.Atelier("debug")`.
3. In VS Code, start a debugging session using the configuration that produces the error.
4. When the error appears, copy the contents of the `^IRIS.Temp.Atelier("debug")` global. Include this global in your GitHub issue.
5. After you capture the log, run the command `Kill ^IRIS.Temp.Atelier("debug")`, then `Set` `^IRIS.Temp.Atelier("debug") = 0`. This turns logging off again.

<a id="GVSCO_debug_websocket"></a>

### 11.5 Using the InterSystems Lite Terminal

The InterSystems ObjectScript Extension includes the InterSystems Lite Terminal, a WebSocket-based command-line interface for executing ObjectScript commands on a connected server. The server can be on the same system as VS Code, or a remote system. This feature is only supported when connecting to InterSystems IRIS version 2023.2 or later.

Beginning with version 2026.3, InterSystems IRIS provides [a specific `%Development_Debug` resource](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSA_using_resources_admindev_dev) to secure access to the InterSystems Lite Terminal, independently of other development operations. (Previous versions provided a single `%Development` resource to secure all development operations.) The same resource also secures access to the [debugger](#GVSCO_debug).

The InterSystems Lite Terminal supports the following features:

- VS Code’s [shell integration](https://code.visualstudio.com/docs/terminal/shell-integration) feature so your command history and output will be captured by VS Code and can be accessed by its UI.
- Multi-line editing. An additional editable line will be added when the user presses **Enter** and there are unclosed `{` or `(` in the command input.
- Syntax coloring for command input.
- Syntax checking for entered command input, with detailed error messages reported along with the standard `<SYNTAX>` error.
- Many features of the [standard terminal](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GTER_intro), including:
  - The Read command
  - Interrupts (**Ctrl-C**)
  - Namespace switches
  - [Custom terminal prompts](https://irisdocs.intersystems.com/irislatest/csp/documatic/%25CSP.Documatic.cls?LIBRARY=%25SYS&CLASSNAME=%25SYSTEM.Process#TerminalPrompt) (except code 7)
  - Shells such as SQL (`Do $SYSTEM.SQL.Shell()`) and Python (`Do $SYSTEM.Python.Shell()`)

The InterSystems Lite Terminal does not support [command-line debugging](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GCOS_debug), since the InterSystems ObjectScript Extension contains an interactive debugger. Users are also discouraged from using [routine editing commands](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=RCOS_ZCOMMANDS) since VS Code with the InterSystems ObjectScript Extension Pack provides an excellent ObjectScript editing experience.

Note that the terminal process starts using the **JOB** command, so if you have a [^%ZSTART routine](https://docs.intersystems.com/irislatest/csp/docbook/Doc.View.cls?KEY=GSTU_customize_startstop) enabled the `JOB` subroutine will be called at the start of the process, not `LOGIN` like the standard terminal. Also, the [ZWELCOME routine](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GTER_intro#GTER_zwelcome) will not run before the first command prompt is shown.

To open the InterSystems Lite Terminal:

- Open [the Command Palette](https://code.visualstudio.com/docs/getstarted/userinterface#_command-palette) and execute the **ObjectScript: Launch Lite Terminal**
- Select **InterSystems Lite Terminal** from the Terminal panel’s [Profiles menu](https://code.visualstudio.com/docs/terminal/basics#_terminal-shells).

If your workspace has multiple active server connections, the ObjectScript extension prompts you to select the server for which you want to open an InterSystems Lite Terminal session. If only one server connection is active, the ObjectScript extension opens an InterSystems Lite Terminal session for that server by default.

<a id="GVSCO_debug_websocket_debug"></a>

#### 11.5.1 Troubleshoot InterSystems Lite Terminal Issues

If you are experiencing issues using the InterSystems Lite Terminal, please follow these steps before opening an issue on GitHub. Note that the trace global may contain confidential information, so you should review the contents and mask/remove anything that you want to keep private.

1. If you are using a Microsoft Internet Information Services (IIS) web server to connect, confirm that [the IIS **WebSocket** **Protocol** feature is enabled](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GCGI_private_web#GCGI_pws_manual_winvsc_websock).
2. Open the Terminal for the InterSystems IRIS instance you are connecting to, ensuring you are in the namespace which contains the class or routine you are debugging.
3. Run the command `Kill ^IRIS.Temp.Atelier("terminal")`, then `Set` `^IRIS.Temp.Atelier("terminal") = 1`. These commands turn on the Atelier API debug logging feature.
4. In VS Code, launch the InterSystems Lite Terminal and run the commands that produce the error.
5. When the error appears, copy the contents of the `^IRIS.Temp.Atelier("terminal")` global. Include this global in your GitHub issue.
6. After you capture the log, run the command `Kill ^IRIS.Temp.Atelier("terminal")`, then `Set` `^IRIS.Temp.Atelier("terminal") = 0`. This turns logging off again.

<a id="GVSCO_xml"></a>

## 12 Back Up and Migrate Code Using XML Export Files

Using the InterSystems® ObjectScript Extensions for VS Code, you can export a set of source code documents from an InterSystems server namespace into a single XML file on your local file system. Later, you can import the documents from that file into a namespace on the same server or on a different server. This workflow provides a convenient way to back up a large set of documents spanning multiple packages, or to migrate such a set of documents between InterSystems servers.

You can use these features from any workspace which has a saved, active server connection. This includes client-side workspace folders, which save their connection details in a `/.vscode/settings.json` file, as well as server-side workspaces for which you have saved connection details in a `.code-workspace` file.

> [!NOTE]
> This feature is compatible with the following InterSystems product versions:

- InterSystems IRIS® and InterSystems IRIS for Health: versions 2023.2 and up
- InterSystems Health Connect™: version 2024.1 and up
- Other HealthShare products: version 2024.2 and up

<a id="GVSCO_xml_export"></a>

### 12.1 Export Documents as an XML File

To export multiple source code documents from an InterSystems server namespace into a single XML file on your local file system, perform the following steps:

1. From a workspace which has a saved, active server connection (in either a `/.vscode/settings.json` file or a `.code-workspace` file), open the Command Palette and run the **ObjectScript: Export Documents to XML File...** command.
2. If your workspace consists of multiple folders, use the menu to select the workspace folder that is connected to the server location from which you want to export documents.
3. From the menu, select the checkboxes that correspond to the documents you want to export. You can select entire packages, or expand the menu item for a package to select among the documents it contains:

> **Figure 65** — image omitted (see PDF page 76)

  To search for a file by name, enter a search string into the lookup field at the beginning of the menu. To select or deselect all of the files which are currently displayed in the menu, select or clear the checkbox which accompanies the lookup field.

4. A second menu lists the documents you selected and asks you to confirm the export. Select any item in the list to confirm, or press **Esc** to cancel.
5. Within the **Save As** window, navigate to the file system location where you want to save the XML file and specify a **File name**.
6. Select **Export**.

Functionally, this produces the same result as executing the %SYSTEM.OBJ.Export() method on the target server with the appropriate arguments.

The **Extract Documents from XML File...** command enables you to extract the contents of an XML export file into a local workspace directory. This provides a useful method for exporting several related files simultaneously for client-side editing. For details, refer to [Extract the Contents of an XML Export File](#GVSCO_clientflow_export_xml).

<a id="GVSCO_xml_import"></a>

### 12.2 Import Documents from an XML File

The **ObjectScript: Import Files...** command allows you to import documents into an InterSystems server namespace from one or more files located anywhere in your local file system. The command accepts the following file types: `.cls`, `.mac`, `.int`, `.inc`, `.ro`, `.rtn`, and `.xml`. To import documents from an XML file using the **Import Files...** command, perform the following steps:

> [!IMPORTANT]
> If the target namespace already contains a document with the same name as a document you import, the import operation replaces the existing document on the server.

1. From a workspace which has a saved, active server connection (in either a `/.vscode/settings.json` file or a `.code-workspace` file), open the Command Palette and invoke the **ObjectScript: Import Files...** command.
2. If your workspace has active connections to more than one server namespace, select the connection for the namespace into which you want to import documents.
3. Within the file selection dialog, locate and select the XML export file (or files) from which you want to import documents.
4. Using the menu, confirm the documents you want to import. The menu lists the documents in each file you selected, grouped by file:

> **Figure 66** — image omitted (see PDF page 77)

  To search for a file by name, enter a search string into the lookup field at the beginning of the menu. To select or deselect all of the files which are currently displayed in the menu, select or clear the checkbox which accompanies the lookup field.

5. Select **OK**.
6. Once the documents have been imported, a VS Code notification provides you the option to compile them:

> **Figure 67** — image omitted (see PDF page 77)

  Select **Yes** to compile the documents. Select **No** to decline.

Functionally, this produces the same result as executing the %SYSTEM.OBJ.Import() method on the target server with the appropriate arguments.

Because the **Import Files...** command supports a variety of files, you can also use it to import [client-side edits](#GVSCO_clientflow_import) into a server when automatic synchronization has been disabled.

<a id="GVSCO_lowcode"></a>

## 13 Low-Code Editors

VS Code’s [Custom Editors API](https://code.visualstudio.com/api/extension-guides/custom-editors) provides support for low-code editors. As InterSystems® redevelops its suite of low-code

editors for InterSystems IRIS® Interoperability components, the InterSystems ObjectScript extension for VS Code leverages this API to integrate them into VS Code.

This page lists the low-code editors which are currently supported and describes how to use them in VS Code.

<a id="GVSCO_lowcode_supported"></a>

### 13.1 Supported Editors

The following list contains all InterSystems low-code editors that support integration with VS Code, along with the earliest version of InterSystems IRIS® that contains the support:

- Rule Editor (2023.1)
- DTL Editor (2025.1)
- BPL Editor (2026.1)

<a id="GVSCO_lowcode_open"></a>

### 13.2 Open a Low-Code Editor

To open a low-code editor, perform the following steps:

1. Ensure that your workspace is connected to an Interoperability namespace on a server which includes a supported low-code editor.
2. Open the class which contains the Interoperability component that you want to view or edit.
3. Open the Interoperability component in the appropriate low-code editor using either of the following methods:
  - Select the **Reopen in Low-Code Editor** CodeLens link which adorns the component, as illustrated in the following image:

> **Figure 68** — image omitted (see PDF page 80)

  - Right-click on the text editor tab for a class which contains the component. Then, select the **Reopen Editor With...** option:

> **Figure 69** — image omitted (see PDF page 80)

    Then, select **Low-Code Editor** from the menu of available editors:

> **Figure 70** — image omitted (see PDF page 80)

VS Code replaces the text editor tab with a tab displaying the component in the low-code editor. A low-code [editor tab](https://code.visualstudio.com/docs/getstarted/userinterface#_tabs) will behave the same as a text editor tab. If you have accessed the file which contains the component using a read-only [server-](#GVSCO_serverflow) [side virtual folder](#GVSCO_serverflow_addfolder) (`isfs-readonly://`), then the editor opens in read-only mode.

If VS Code cannot load the low-code editor, the extension will display a modal dialog stating the reason and reopen the class in the default text editor.

<a id="GVSCO_lowcode_how"></a>

### 13.3 How They Work

This section describes how the low-code editors are integrated in VS Code to create a hassle-free editing experience. Note that while low-code editors are supported for both client-side and server-side workflows, an active server connection is required even when working client-side.

- VS Code sends your credentials to the editor so you don’t have to log in again.
- A save, undo, redo or revert action triggered by VS Code (via keyboard shortcuts, for example) will trigger the corresponding action in the editor.
- When the state of the class changes from clean to dirty (or vice versa) in the editor, the underlying text document will be updated accordingly.
- When the class is saved or compiled by the editor, VS Code will pull the changes from the server and update the text document.
- If the `objectscript.compileOnSave` setting is enabled and the class was saved by the editor, the class will also be compiled by the editor.

> [!IMPORTANT]
> Changes which you make in the low-code editor are only synced to the underlying text document when you save them in the editor. To avoid overwriting changes, only open and edit the document in one editor (text or low-code) at a time.

The low-code editors provide support for server-side source control natively. The underlying text document is kept in sync after saves so changes can be stored in client-side source control.

<a id="GVSCO_editproblems"></a>

## 14 Troubleshoot Common Problems Encountered When Editing InterSystems Applications with VS Code

This page provides guidance to help you solve problems which you may encounter while using the [InterSystems® ObjectScript Extension Pack for Visual Studio Code (VS Code)](#GVSCO_intro) to develop InterSystems applications.

<a id="GVSCO_editproblems_connection"></a>

### 14.1 Server Connection Issues

The InterSystems ObjectScript extension for VS Code provides the connection between your InterSystems server and the VS Code environment by communicating with the server’s `/api/atelier` REST API. If you are experiencing difficulty connecting to a server using VS Code, you can discover the cause by examining API activity, as described in the following sections.

<a id="GVSCO_editproblems_connection_check"></a>

#### 14.1.1 Check the Connection from a Web Browser

To determine whether your server’s `/api/atelier` REST API is reachable and accepts your credentials, you can send a request to the API directly from a web browser, as follows:

1. Open a web browser on the machine where you run VS Code.
2. Navigate to the URL for your server’s `/api/atelier/` endpoint, using the connection details which you specified when you configured the server’s [connection profile](#GVSCO_serverprofile_edit). The URL should have the following form:

  ```
  scheme://host:port/pathPrefix/api/atelier/
  ```

  For example: `https://samplehost.com:8080/irisprod/api/atelier/`. If your connection profile does not specify a port number or a path prefix, omit it.

3. When prompted, enter the username and password that VS Code uses to connect to the server.

If the request succeeds, the browser displays a JSON object which contains information about your server, similar to the following:

```json
{
  "status": {
    "errors": [],
    "summary": ""
  },
  "console": [],
  "result": {
    "content": {
      "version": "versionString",
      "id": "instanceGUID",
      "api": 8,
      "features": [
        { "name": "DEEPSEE", "enabled": true },
        { "name": "ENSEMBLE", "enabled": true },
        { "name": "HEALTHSHARE", "enabled": false }
      ],
      "namespaces": ["%SYS", "HOLEFOODS", "USER"]
    }
  }
}
```

The `version` field specifies the product version for the server; the `namespaces` array lists the namespaces which the authenticated user can access.

If the browser cannot reach the URL, or the server rejects your credentials, correct the server’s configuration (see [Prerequisites for Your InterSystems Server](#GVSCO_serverprofile_prereq)) or your saved credentials before you try to connect from VS Code again. If the request succeeds but VS Code still cannot connect, compare the URL that you used with the details specified in the server’s connection profile, and then [log the extension’s REST traffic](#GVSCO_editproblems_connection_log) to investigate further.

<a id="GVSCO_editproblems_connection_log"></a>

#### 14.1.2 Log REST Traffic Between the ObjectScript Extension and Your Server

For debugging purposes, the ObjectScript extension can be configured to log information about all of its REST traffic to the [ObjectScript output channel](#GVSCO_ui_output). This output does not include any confidential identifying information (such as usernames, passwords, or cookies), which means that you can also safely include it as supporting material if you need to [report an issue](#GVSCO_reporting) with the extension.

To log the REST traffic between the extension and your InterSystems servers, perform the following steps:

1. Select the **Output** panel and ensure that it is displaying output from the ObjectScript channel by selecting **ObjectScript** from the drop-down menu.

2.

If necessary, clear the contents of the ObjectScript output channel by selecting the  **Clear Output** button or by right-clicking within the output channel and then selecting **Clear Output** from the context menu.

3. Change the value of the [`objectscript.outputRESTTraffic`](#GVSCO_settings_objectscript) [setting](#GVSCO_vscodenotes_settings) to `true`. When this setting is enabled, the InterSystems ObjectScript extension logs all REST traffic between the extension and your servers to the ObjectScript output channel.
4. Perform the actions to reproduce your problem, and review the logs which appear in the ObjectScript output channel.
5. Change the value of the `objectscript.outputRESTtraffic` setting to `false` to stop logging REST traffic.

<a id="GVSCO_editproblems_nonjson"></a>

### 14.2 HTTP Error Response Body Is Not JSON

When an operation fails, the ObjectScript extension may display an error message which states that the body of the server’s response is not JSON, in the following form:

```
Body of 'status' response to path request is not JSON. Is the web server suppressing detailed errors?
```

This error usually occurs on systems which use Microsoft Internet Information Services (IIS) to serve HTTP requests to the InterSystems server. In such cases, IIS is likely configured to replace the body of an error response from the `/api/atelier` REST API with content that IIS generates.

To resolve this issue, set the value of the `existingResponse` attribute of the `<httpErrors>` element in your IIS configuration to `"passThrough"`. Refer to the [Microsoft IIS documentation](https://learn.microsoft.com/en-us/iis/configuration/system.webserver/httperrors/#configuration) for further details.

<a id="GVSCO_editproblems_routineheader"></a>

### 14.3 Cannot Save Routine: Illegal Header Line, ROUTINE Header Is Required

When you save or update a file to an InterSystems server using the InterSystems ObjectScript extension for VS Code, the extension invokes the InterSystems IRIS® [source code file REST API’s PutDoc method](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSCF_intro). The PutDoc method requires the

first line of a routine file to be a header which identifies the file contents as routine code. For the ObjectScript routine file `testroutine.inc`, this header would take the following form:

```
ROUTINE testroutine [Type=INC]
```

The `Type` keyword can also specify `MAC` or `INT`. If no `Type` is specified, `MAC` is assumed by default.

If you attempt to save or update a routine which does not include the `ROUTINE` header, the save operation fails with the error message `ERROR #5001: Illegal Header Line`.

The ObjectScript extension automatically adds this header when you create a new routine file in VS Code. When you use an editor to view the contents of a routine file which does not include this header, the InterSystems Language Server for VS Code decorates the code with a **ROUTINE header is required** CodeLens link. Select the link and the Language Server extension will add the header for you.

<a id="GVSCO_reporting"></a>

## 15 Report an Issue

> [!IMPORTANT]
> Contact your InterSystems support representative at the Worldwide Response Center (WRC) for assistance with the InterSystems® ObjectScript Extension Pack for Visual Studio Code. If you do not have the option to do so, follow the instructions on this page to reporting issues with the extensions using GitHub

The [InterSystems® ObjectScript Extension Pack for Visual Studio Code](#GVSCO_intro) (VS Code) consists of [three collaborating VS Code extensions](#GVSCO_install_extensions). This modular architecture also means there are three different GitHub repositories where issues can be created. Fortunately, VS Code provides a convenient interface to help with the task. (Note: you must have a GitHub account to report an issue through GitHub.)

To create a GitHub issue from within the VS Code interface, perform the following steps:

1. From the **Help** menu in VS Code select **Report Issue**. Alternatively, open the Command Palette and run the **Help: Report** `Issue...` command.
2. When the dialog appears, use the first drop-down menu to select the category which most closely describes the issue you want to report. The menu provides the following options:
  - **Bug Report**
  - **Feature Request**
  - **Performance Issue**
3. In the second drop-down menu, select **An extension**.
4. The third drop-down menu allows you to specify one of the extensions you have installed. You can type a few characters to find the right entry. For example, `isls` quickly identifies **InterSystems Language Server**.

  Which extension should you choose? Here is a guide:

  - Select **InterSystems Language Server** for issues related to:
    - code coloring
    - Intellisense
  - Select **InterSystems ObjectScript** for issues related to:
    - export, import and compile
    - ObjectScript Explorer (browsing namespace contents)
    - direct server-side editing using isfs:// folders in a workspace
    - integration with server-side source control etc
  - Select **InterSystems Server Manager** for issues related to:
    - InterSystems Server view
    - password management in local keychain
    - definition and selection of entries in `intersystems.servers`

If unsure, select **InterSystems ObjectScript**.

5. Enter a descriptive one-line summary of your issue. Based on the content of your summary, the dialog suggests a list of existing issues which may be duplicates of your issue. If you don’t find an existing issue that covers yours, proceed.
6. Enter details regarding your issue. If VS Code is authenticated to GitHub, the dialog’s button is labelled **Create on** **GitHub**; selecting this button will open the issue on Github and then load it in your browser so that you can edit it. If VS Code is not authenticated to GitHub, the dialog’s button reads **Preview on GitHub**; selecting it launches a browser page where you must complete and submit your report.

  Here are some tips for using the GitHub page:

  - Paste images from your clipboard directly into the report field. For hard-to-describe issues, an animated GIF or a short MP4 provides invaluable help. The **Developer:Toggle Screencast Mode** feature within VS Code can help you create a recording.
  - For server connection issues, [collect logs of the REST traffic](#GVSCO_editproblems_connection_log) between the ObjectScript extension and the server and paste the logs into your report.
  - Link to related issues by prefixing the target number with the `#` character.
  - Remember that whatever you post here is visible to anyone on the Internet. Mask or remove any confidential information. Be polite.

<a id="GVSCO_settings"></a>

## Appendix A: Settings Reference

The extensions in the InterSystems® ObjectScript Extension Pack for Visual Studio Code (VS Code) provide many settings that allow you to configure their behavior. Below you will find a table containing all settings for each extension in the pack, as well as a short description, the type of value they accept, the default value and any other notes that may be useful to you. Please see [this VS Code documentation page](https://code.visualstudio.com/docs/getstarted/settings) for more information about settings and how to change them.

<a id="GVSCO_settings_langserv"></a>

### A.1 InterSystems Language Server

| Setting | Description | Type | Default | Notes |
| --- | --- | --- | --- | --- |
| "intersystems.language-server.completion.showDeprecated" Controls whether boolean false<br>IntelliSense code<br>completion lists<br>include deprecated<br>classes and class<br>members.<br>"intersystems.language-server.completion.showGenerated" Controls whether boolean false<br>IntelliSense code<br>completion lists<br>include generated<br>classes and class<br>members.<br>"intersystems.language-server.diagnostics.classes" Controls whether boolean true<br>error diagnostics<br>are provided when<br>a class that is being<br>referred to doesn’t<br>exist in the<br>database. |  |  |  |  |
| "intersystems.language-server.diagnostics.deprecation" Controls whether boolean true<br>strikethrough<br>warning diagnostics<br>are provided when<br>a class or class<br>member that is<br>being referred to is<br>deprecated.<br>"intersystems.language-server.diagnostics.parameters" Controls whether boolean true<br>warning diagnostics<br>are provided when<br>a class Parameter<br>has an invalid type<br>or the assigned<br>value of the<br>Parameter doesn’t<br>match the declared<br>type.<br>"intersystems.language-server.diagnostics.routines" Controls whether boolean true<br>error diagnostics<br>are provided when<br>a routine or include<br>file that is being<br>referred to doesn’t<br>exist in the<br>database.<br>"intersystems.language-server.diagnostics.sqlReserved" Controls whether boolean true<br>error diagnostics<br>are provided when<br>an SQL reserved<br>keyword is used as<br>the name of a<br>persistent class or<br>one of its<br>properties.<br>"intersystems.language-server.diagnostics.suppressSyntaxErrors" Controls the array [] Each array element<br>languages that must be one of the<br>syntax error following values:<br>diagnosics will be "COS", "SQL",<br>suppressed for. "CLS", "HTML",<br>"PYTHON", "XML",<br>"JAVA",<br>"JAVASCRIPT", or<br>"CSS". |  |  |  |  |
| "intersystems.language-server.diagnostics.undefinedVariables" Controls whether boolean true<br>diagnostics are<br>provided when a<br>local variable may<br>be undefined.<br>"intersystems.language-server.diagnostics.zutil" Controls whether boolean true<br>diagnostics are<br>provided when a<br>deprecated or<br>superseded $ZUTIL<br>function is being<br>called.<br>"intersystems.language-server.formatting.commands.case" Controls the case "upper", "lower", "word"<br>that ObjectScript or "word"<br>commands will be<br>changed to during<br>a document<br>formatting request.<br>"intersystems.language-server.formatting.commands.length" Controls the length "short" or "long" "long"<br>that ObjectScript<br>commands will be<br>changed to during<br>a document<br>formatting request.<br>"intersystems.language-server.formatting.expandClassNames" Controls whether boolean false<br>short class names<br>will be expanded to<br>include a package<br>during a document<br>formatting request.<br>"intersystems.language-server.formatting.system.case" Controls the case "upper", "lower", "upper"<br>that ObjectScript or "word"<br>system functions<br>and variables will<br>be changed to<br>during a document<br>formatting request.<br>"intersystems.language-server.formatting.system.length" Controls the length "short" or "long" "long"<br>that ObjectScript<br>system functions<br>and variables will<br>be changed to<br>during a document<br>formatting request. |  |  |  |  |
| "intersystems.language-server.hover.commands" Controls whether boolean true<br>hover information is<br>provided for<br>ObjectScript<br>commands.<br>"intersystems.language-server.hover.preprocessor" Controls whether boolean true<br>hover information is<br>provided for<br>ObjectScript<br>preprocessor<br>directives.<br>"intersystems.language-server.hover.system" Controls whether boolean true<br>hover information is<br>provided for<br>ObjectScript system<br>functions and<br>variables.<br>"intersystems.language-server.refactor.exceptionVariable" The name of the string "ex"<br>exception variable<br>inserted in a ‘Wrap<br>in Try/Catch’<br>refactor.<br>"intersystems.language-server.signaturehelp.documentation" Controls whether boolean true This setting does<br>documentation for not affect<br>a method is shown documentation for<br>when a macro<br>SignatureHelp is SignatureHelp<br>active. views, which is<br>always shown.<br>"intersystems.language-server.suggestTheme" Controls whether boolean true<br>the extension will<br>suggest that one of<br>the InterSystems<br>default themes be<br>used if neither one<br>is active upon<br>extension<br>activation.<br>"intersystems.language-server.trace.server" Traces the "off", "off" Any trace<br>communication "messages", or information will be<br>between VS Code "verbose" logged to the<br>and the language InterSystems<br>server. Language Server<br>Output channel. |  |  |  |  |

<a id="GVSCO_settings_objectscript"></a>

### A.2 InterSystems ObjectScript

| Setting | Description | Type | Default | Notes |
| --- | --- | --- | --- | --- |
| "objectscript.commentToken" The token string "#;" Supported values<br>characters to be are "#;", "//", or<br>used for single line ";". Note that<br>comments within comments delimited<br>ObjectScript using the "#;"<br>classes, MAC string do not appear<br>routines, and INC in generated INT<br>routines. code. Comments<br>delimited using the<br>other strings do<br>appear in generated<br>INT code.<br>"objectscript.compileFlags" Compilation flags. string "cuk" Common<br>compilation flags<br>are b (compile<br>dependent classes),<br>k (keep generated<br>source code) and u<br>(skip related<br>up-to-date<br>documents). For<br>descriptions of all<br>available flags and<br>qualifiers, click<br>here.<br>"objectscript.compileOnSave" Automatically boolean true<br>compile an<br>InterSystems file<br>when saved in the<br>editor.<br>"objectscript.conn" Configures the object undefined See Connect a<br>active server Workspace to Your<br>connection. InterSystems<br>Server for more<br>details on<br>configuring server<br>connections.<br>"objectscript.conn.ns" InterSystems string undefined<br>server’s namespace<br>to use.<br>"objectscript.conn.active" Should the boolean false<br>connection be<br>active on startup. |  |  |  |  |
| "objectscript.conn.username" The username to string undefined If you have<br>use when configured an<br>connecting to the unauthenticated<br>InterSystems connection to your<br>server. InterSystems<br>server, then this<br>setting must specify<br>UnknownUser.<br>"objectscript.conn.password" When you are using string undefined For security<br>Basic authentication reasons,<br>to connect, the InterSystems<br>password for the recommends that<br>specified you do not specify<br>InterSystems user. your password in a<br>config file.<br>"objectscript.conn.server" InterSystems string undefined Specify only "ns"<br>server’s name in and "active"<br>Server Manager when using this<br>settings from which setting. See the<br>to get connection Server Manager<br>info. README for more<br>details.<br>"objectscript.conn.docker-compose" Configures the object undefined<br>active server port<br>using information<br>from a file which<br>must be named<br>docker-compose.yml<br>in the project’s root<br>directory.<br>"objectscript.conn.docker-compose.service" InterSystems string undefined<br>service’s name in<br>docker-compose.yml.<br>"objectscript.conn.docker-compose.internalPort" InterSystems object undefined<br>service’s internal<br>port in<br>docker-compose.yml.<br>"objectscript.debug.copyToClipboard" Show inline Copy boolean true<br>Invocation CodeLens<br>action for<br>ClassMethods and<br>Routine Labels.<br>"objectscript.debug.debugThisMethod" Show inline Debug boolean true<br>CodeLens action for<br>ClassMethods and<br>Routine Labels. |  |  |  |  |
| "objectscript.debug.stepGranularity" Controls the string "command" Command stepping<br>granularity of the is only supported on<br>VS Code IRIS 2023.1.5,<br>debugger's step 2024.1.1, 2024.2<br>action buttons. and later. For ear-<br>When "command" lier versions, line<br>is specified, the stepping will be<br>step action buttons used regardless of<br>execute a single the value of this<br>command. When setting.<br>"line" is specified,<br>Changing this set-<br>the step action<br>ting while a debug-<br>buttons execute an<br>ging session is<br>entire line.<br>active will not<br>change the behav-<br>ior of the active<br>session.<br>"objectscript.export" Configures the files object undefined<br>that the Export Code<br>from Server<br>command will<br>export from the<br>server to the local<br>workspace folder.<br>"objectscript.export.addCategory" Add a category boolean or object false<br>folder to the<br>beginning of the<br>export path.<br>"objectscript.export.atelier" Export source code boolean true This setting only<br>as Atelier did it, with affects classes,<br>packages as routines, include<br>subfolders. files and DFI files.<br>"objectscript.export.category" Category of source string or object "*"<br>code to export: CLS<br>= classes; RTN =<br>routines; CSP = csp<br>files; OTH = other.<br>Default is * = all.<br>"objectscript.export.exactFilter" SQL filter to limit string "" The filter is applied<br>what to export. to document names<br>using the LIKE<br>predicate (i.e. Name<br>LIKE<br>'exactFilter').<br>If provided,<br>objectscript.export.filter<br>is ignored. |  |  |  |  |
| "objectscript.export.filter" SQL filter to limit string "" The filter is applied<br>what to export. to document names<br>using the LIKE<br>predicate (i.e. Name<br>LIKE<br>'%filter%').<br>"objectscript.export.folder" Folder for exported string "src" This setting is<br>source code within relative to the<br>workspace. workspace folder<br>root.<br>"objectscript.export.generated" Export generated boolean false<br>source code files,<br>such as INTs<br>generated from<br>classes.<br>"objectscript.export.map" Map file names object {} For example, {<br>before export, with \"%(.*)\":<br>regexp pattern as a \" $1\" } to make<br>_<br>key and % classes or<br>replacement as a routines use<br>value. underscore prefix<br>instead.<br>"objectscript.export.mapped" Export source code boolean true<br>files mapped from a<br>non-default<br>database.<br>"objectscript.export.maxConcurrentConnections" Maximum number number 0 0 = unlimited<br>of concurrent export<br>connections.<br>"objectscript.format.commandCase" Case for "upper", "lower", "word" Has no effect if the<br>commands. or "word" InterSystems<br>Language Server<br>extension is<br>installed and<br>enabled.<br>"objectscript.format.functionCase" Case for system "upper", "lower", "word" Has no effect if the<br>functions and or "word" InterSystems<br>system variables. Language Server<br>extension is<br>installed and<br>enabled. |  |  |  |  |
| "objectscript.insertStubContent" Insert stub content boolean true Disabling this<br>whenever a blank behavior may be<br>new class or routine desirable when<br>file is created within using an AI coding<br>a client-side agent to create<br>workspace folder. files, because<br>agents may fail to<br>process the stub<br>content which the<br>extension<br>generates.<br>"objectscript.intCommentToken" The token string "//" Supported values<br>characters to be are "//" or ";".<br>used for single line<br>comments within<br>INT routines.<br>"objectscript.multilineMethodArgs" List method boolean false Only supported on<br>arguments on IRIS 2019.1.2,<br>multiple lines, if the 2020.1.1+,<br>server supports it. 2021.1.0+ and<br>For client-side files, subsequent<br>this setting applies versions. On all<br>only when you other versions, this<br>export code or setting will have no<br>when effect.<br>objectscript.refreshClassesOnSync<br>is enabled.<br>"objectscript.openClassContracted" Automatically boolean false<br>collapse all class<br>member folding<br>ranges when a<br>class is opened for<br>the first time.<br>"objectscript.outputRESTTraffic" Log information boolean false Can be used to<br>about troubleshoot server<br>communication connection issues.<br>between the<br>ObjectScript<br>extension and your<br>InterSystems<br>servers’ /api/atelier<br>REST API<br>endpoints to the<br>ObjectScript output<br>channel. |  |  |  |  |
| "objectscript.overwriteServerChanges" Overwrite a boolean false<br>changed server<br>version without<br>confirmation when<br>importing the local<br>file.<br>"objectscript.projects.webAppFileExtensions" When browsing a string array [] Default extensions:<br>virtual workspace ["csp","csr","ts","js","cs","scs","sas","les","html","json","md","markdown","png","svg","jpeg","jpg","ico","xml","txt"]<br>folder that has a<br>project query<br>parameter, all files<br>with these<br>extensions will be<br>automatically<br>treated as web<br>application files.<br>Extensions added<br>here will be<br>appended to the<br>default list and<br>should NOT include<br>a dot.<br>"objectscript.refreshClassesOnSync" Replace the entire boolean false<br>content of a<br>client-side class<br>upon synchronizing<br>with the server.<br>When false,<br>synchronization<br>only replaces the<br>content of the<br>class’s storage<br>definition.<br>"objectscript.serverSourceControl.disableOtherActionTriggers" Prevent server-side boolean false<br>source control<br>‘other action’<br>triggers from firing.<br>"objectscript.serverSourceControl.respectEditableStatus" Configures boolean false<br>read-only access<br>(isfs-readonly)<br>if the GetStatus()<br>method of your<br>server-side source<br>control class returns<br>an Editable value of<br>false |  |  |  |  |
| "objectscript.showProposedApiPrompt" Controls whether a boolean true<br>prompt to enable<br>VS Code proposed<br>APIs is shown when<br>a server-side<br>workspace folder is<br>opened.<br>"objectscript.syncLocalChanges" Controls the string "all" Supported values<br>sources of file are "all"<br>events (changes, (synchronizes<br>creation, deletion) changes caused by<br>in client-side any client-side<br>workspace folders events which take<br>which trigger place while the<br>automatic parent folder is<br>synchronization open in VS Code),<br>with the server. "vscodeOnly"<br>(only synchronizes<br>changes caused by<br>user actions within<br>VS Code), and<br>"none" (does not<br>automatically<br>synchronize any<br>changes).<br>"objectscript.unitTest.autoload.folder" Customize the string " autoload"<br>_<br>name of the<br>subdirectory used<br>to autoload<br>resources which are<br>required by<br>client-side unit<br>tests.<br>"objectscript.unitTest.autoload.udl" Control whether the boolean true<br>autoload feature for<br>client-side unit tests<br>loads UDL files (.cls,<br>.mac, .int, .inc).<br>"objectscript.unitTest.autoload.xml" Control whether the boolean true<br>autoload feature for<br>client-side unit tests<br>loads XML files.<br>"objectscript.unitTest.enabled" Control whether unit boolean true<br>testing features are<br>available. |  |  |  |  |
| "objectscript.unitTest.relativeTestRoots" Specify paths to string array []<br>where client-side<br>test classes are<br>stored, relative to<br>the workspace’s<br>root directory.<br>"objectscript.unitTest.showOutput" Control whether boolean true<br>console output is<br>shown for unit tests. |  |  |  |  |

<a id="GVSCO_settings_servermanager"></a>

### A.3 InterSystems Server Manager

| Setting | Description | Type | Default | Notes |
| --- | --- | --- | --- | --- |
| "intersystems.servers" InterSystems object undefined See Define and<br>servers that other Manage<br>extensions connect Connection Details<br>to. Each property of for Your<br>this object names a InterSystems<br>server and holds Servers for more<br>nested properties details on<br>specifying how to configuring servers.<br>connect to it.<br>“intersystemsServerManager.credentialsProvider.deletePasswordOnSignout” Determines string "ask" Supported values<br>whether are "always"<br>InterSystems (always delete<br>Server Credentials passwords when<br>deletes the you sign out),<br>password for an "never" (never<br>account when you delete passwords<br>sign out. when you sign out),<br>or "ask" (ask<br>whether to delete<br>the password each<br>time you sign off). |  |  |  |  |

<a id="GVSCO_fromstudio"></a>

## Appendix B: Migrate from Studio

The extensions that make up the [InterSystems® ObjectScript Extension Pack for Visual Studio Code](#GVSCO_install_extensions) (VS Code) contain many useful features that make migrating from InterSystems Studio easy. This page describes some of these features.

<a id="GVSCO_fromstudio_ssedit"></a>

### B.1 Server-Side Editing

You can configure VS Code to edit code directly on a server, the same way that you edit code in Studio.

However, VS Code enhances this workflow with support for more flexible workspaces. Using VS Code’s [multi-root workspace feature](https://code.visualstudio.com/docs/editing/workspaces/multi-root-workspaces), you can [configure virtual folders](#GVSCO_serverflow_addfolder) to access files from multiple namespaces on multiple servers simultaneously. In addition, you can [specify filters for these virtual folders](#GVSCO_serverflow_addfolder_custom) so that they display only the files that you need within each server-namespace.

See [Server-side Editing](#GVSCO_serverflow) for more information on this feature.

<a id="GVSCO_fromstudio_ssedit_workspace"></a>

#### B.1.1 Replicate the Structure of the Studio Workspace Pane

Studio’s **Workspace** window organizes files within a namespace by file type, presenting each type in its own folder. If you want to organize your server-side VS Code workspace in a similar way, you can do so by [defining virtual folders](#GVSCO_serverflow_addfolder) within your workspace which filter your files for each desired file type. You can create virtual folders based on filters [interactively](#GVSCO_serverflow_addfolder_custom) or by [editing the workspace’s `.code-workspace` file directly](#GVSCO_serverflow_workspacefile).

For example, the following `.code-workspace` file defines a server-side workspace which would display the contents of the `iris` server’s `USER` namespace as four folders, matching the four folders in the Studio **Workspace** pane’s **Namespace** tab:

```json
{
  "folders": [
    {
      "name": "iris:USER > Classes",
      "uri": "isfs://iris:user/?filter=*.cls"
    },
    {
      "name": "iris:USER > Routines",
      "uri": "isfs://iris:user/?filter=*.mac,*.int,*.inc"
    },
    {
      "name": "iris:USER > Web",
      "uri": "isfs://iris:user/?csp"
    },
    {
      "name": "iris:USER > Other",
      "uri": "isfs://iris:user/?filter=*.other"
    }
  ],
  "settings": {
    "intersystems.servers": {
      "iris": {
        "webServer": {
          "scheme": "http",
          "host": "localhost",
          "port": 52773,
          "pathPrefix": "/iris"
        },
        "username": "MyUser"
      }
    }
  }
}
```

<a id="GVSCO_fromstudio_sourcecontrol"></a>

### B.2 Server-Side Source Control

VS Code supports server-side source control without requiring any additional configuration. Server-side source control is supported for both server-side and client-side editing. If a source control class is [active](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ASC#ASC_Hooks_activating_sc_class), its hooks fire automatically for document lifecycle events like creation, first edit, save and deletion. You can access the server source contol menu in these locations:

- The source control icon (when a document is open)
- An open document’s context menu
- A node in the context menu for the VS Code [Explorer](https://code.visualstudio.com/docs/getstarted/userinterface#_explorer).
- The [Server Actions](#GVSCO_serveractions) menu.

<a id="GVSCO_fromstudio_sourcecontrol_webpageaction"></a>

#### B.2.1 Adapt Web Page User Actions for VS Code

If your source control class implements a UserAction() which opens a web page, you may need to modify your implementation so that the user action functions as desired when executed from VS Code. (Whereas Studio displayed these web pages as a full browser window, VS Code displays them within an iframe.)

To adapt your user action so that it is compatible with VS Code, you must edit your web page as follows:

- Modify any hyperlinks on the web page so that they post a message to the parent frame using the JavaScript postMessage() method (see [https://developer.mozilla.org/en-US/docs/Web/API/Window/postMessage](https://developer.mozilla.org/en-US/docs/Web/API/Window/postMessage)). The body of this message must be a JSON object with the `"href"` key set to the fully-qualified target URL, as in the following example:

  ```
  if (window.parent) {
    window.parent.postMessage(\{ "href": "https://www.example.com/scHome" },'*');
  }
  ```

> [!NOTE]
> The URL you provide as the value of `"href"` must include the protocol (for example, `https://`). If it does not include the protocol, the hyperlink will not work.

- In such cases wherein the IDE should invoke the AfterUserAction() with an *Answer* value of `1` (yes) when the user closes the web page, the web page must post a message to the parent frame using the JavaScript postMessage() method. The body of this message must be a JSON object with the `"result"` key set to the value `"done"`, as in the following example:

  ```
  if (window.parent) {
    window.parent.postMessage(\{ "result": "done" },'*');
  }
  ```

  If the web page does not send this message, AfterUserAction() will always be invoked with an *Answer* value of `2` (no).

<a id="GVSCO_fromstudio_addins"></a>

### B.3 Add-in Wizards

The ObjectScript extension pack allows you to access any Studio [add-in wizards](GSTUDIO.md#GSTUDIO_addin) which are available on a connected InterSystems server using the [Server Actions](#GVSCO_serveractions) menu, without requiring any additional configuration.

<a id="GVSCO_fromstudio_ssprojects"></a>

### B.4 Server-Side Projects

VS Code supports using existing Studio projects, as well as the creation, modification and deletion of them. See [Work with Projects](#GVSCO_serverflow_project) for more information about this feature and how to use it.

<a id="GVSCO_fromstudio_syntaxcolor"></a>

### B.5 Accurate Syntax Coloring

The [InterSystems Language Server extension](https://marketplace.visualstudio.com/items?itemName=intersystems.language-server) leverages VS Code’s [semantic tokens API](https://code.visualstudio.com/api/language-extensions/semantic-highlight-guide) to provide the same accurate syntax coloring for InterSystems ObjectScript and other embedded languages that Studio users are familiar with. For more information on how to customize the syntax colors for InterSystems tokens, see the [Language Server’s README](https://github.com/intersystems/language-server#syntax-color-customization). InterSystems provides a [command](#GVSCO_fromstudio_importcolors) for Windows users to migrate their existing color customizations from Studio.

<a id="GVSCO_fromstudio_serverdef"></a>

### B.6 Import Server Definitions from Your Windows Registry

The [InterSystems Server Manager extension](https://marketplace.visualstudio.com/items?itemName=intersystems-community.servermanager) provides the [**Import Servers from Windows Registry** command](#GVSCO_serverprofile_import), which will import any Studio server definitions from your Windows registry into VS Code so you can continue using them without having to do the migration yourself.

<a id="GVSCO_fromstudio_snippets"></a>

### B.7 Load Studio Snippets Command

The [InterSystems ObjectScript extension](https://marketplace.visualstudio.com/items?itemName=intersystems-community.vscode-objectscript) provides the **Load Studio Snippets** command, which will load any user defined snippets from Studio into VS Code. It works by reading the locations of Studio user defined snippets files from the Windows registry, converting the snippets contained in those files to VS Code’s JSON format and lastly writing the snippets to a new global snippets file called isc-studio.code-snippets. This command will only convert snippets for ObjectScript, Class Definition Language (UDL) or HTML; all other snippets are ignored.

To invoke the command, [open the Command Palette](https://code.visualstudio.com/docs/getstarted/userinterface#_command-palette), find the **ObjectScript: Load Studio Snippets** menu option, and run it.

After you load your snippets, InterSystems recommends opening the generated file and enhancing the snippets so that they can fully leverage [features available in VS Code](https://code.visualstudio.com/docs/editor/userdefinedsnippets) which Studio does not support, like tabstops and variable substitution.

You can open the snippets file in two ways:

- Upon loading your snippets, select the **Open File** button in the success notification box.

**•**

> **Figure 71** — image omitted (see PDF page 103)

Select the Settings button.   Select the **Configure User Snippets** from the settings menu, and then select the `isc-studio.code-snippets` file from the drop-down menu.

<a id="GVSCO_fromstudio_importcolors"></a>

### B.8 Load Studio Syntax Colors Command

The [InterSystems ObjectScript extension](https://marketplace.visualstudio.com/items?itemName=intersystems-community.vscode-objectscript) provides the **Load Studio Syntax Colors** command, which will load the editor background and syntax foreground colors from Studio into VS Code. It works by reading the color configurations from the Windows registry and storing them in VS Code’s [User Settings](https://code.visualstudio.com/docs/getstarted/settings) as customizations of one of the InterSystems default themes provided by the Language Server extension. The command uses the background color loaded from Studio to determine which default theme it should modify, and will activate the modified theme automatically. This command will not load foreground colors for any syntax tokens that have a custom background color because per-token background colors are not supported in VS Code. This command requires that the [InterSystems Language Server extension](https://marketplace.visualstudio.com/items?itemName=intersystems.language-server) is installed and active.

To invoke the command, [open the Command Palette](https://code.visualstudio.com/docs/getstarted/userinterface#_command-palette), find the **ObjectScript: Load Studio Syntax Colors** option, and run it.

<a id="GVSCO_fromstudio_newfiles"></a>

### B.9 New File Commands

The [InterSystems ObjectScript extension](https://marketplace.visualstudio.com/items?itemName=intersystems-community.vscode-objectscript) provides commands for creating new Interoperability classes. Commands are provided for Business Operation, Business Process, Business Rule, Business Service and Data Transformation classes. These commands are modeled after the wizards in Studio’s [**File** > `New...` > **Production** menu](GSTUDIO.md#GSTUDIO_Commands_File).

In VS Code, these commands are available by navigating to **File** > **New File...**, or by selecting the link on the **Get Started** welcome page.

<a id="GVSCO_fromstudio_shortcuts"></a>

### B.10 Keyboard Shortcuts

In general, VS Code keyboard shortcuts are entirely customizable, [as described in the VS Code documentation](https://code.visualstudio.com/docs/getstarted/keybindings). However, VS Code is pre-configured with a number of shortcuts that match Studio. [Download a cheat sheet here](https://code.visualstudio.com/docs/getstarted/keybindings#_keyboard-shortcuts-reference).

This section provides mapping tables for Studio users to compare Studio shortcuts with the shortcuts which VS Code provides by default.

<a id="GENSYM__1"></a>

**Table II–1: General**

**StudioVS CodeActionVS Code Notes**

| Studio | VS Code | Action | VS Code Notes |
| --- | --- | --- | --- |
| F8 F11 Toggles full screen<br>display of IDE window<br>Ctrl+N Ctrl+N New document<br>Ctrl+O Ctrl+O, Ctrl+P Open document To search for files which<br>begin with the percent<br>character (%) using Quick<br>Open (Ctrl+P), you must<br>precede the file name<br>with a space. To search<br>for files by name using<br>VS Code’s Quick Open<br>menu when you are edit-<br>ing code on the server-<br>side, you must enable the<br>Proposed APIs.<br>Neither Open nor Quick<br>Open supports searching<br>for a file using an alias.<br>For a more streamlined<br>option which supports<br>aliases, InterSystems<br>recommends that you<br>invoke the Open InterSys-<br>tems Document... com-<br>mand, which is available<br>using the Command<br>Palette.<br>Ctrl+Shift+O Open project To open a project,<br>right-click the project in<br>the InterSystems Projects<br>Explorer and select Add<br>Workspace Folder for<br>Project. See Add a Virtual<br>Folder for a Project.<br>Ctrl+S Ctrl+S Save |  |  |  |
| Ctrl+Shift+I Export For client-side editing,<br>use the Export Code from<br>Server command from the<br>Command Palette or<br>export from the<br>ObjectScript Explorer.<br>Alternatively, you can<br>export files from your<br>server as an XML file for<br>backup or migration, as<br>described in Export<br>Documents as an XML<br>File.<br>Ctrl+I Import local For client-side editing,<br>files are imported when<br>saved by default.You<br>can also use the Import<br>and Compile command in<br>the Explorer context<br>menu. To import local<br>files (including XML<br>export files) into a server<br>namespace, use the<br>Import Files... command<br>from the Command<br>Palette, as described in<br>Import Documents from<br>an XML File. |  |  |  |

<a id="GENSYM__2"></a>

**Table II–2: Display**

| Studio | VS Code | Action | VS Code Notes |
| --- | --- | --- | --- |
| Ctrl++ Ctrl+K then Ctrl+J, Ctrl+K Expand, collapse all<br>then Ctrl+0<br>Ctrl+Left Arrow select plus Ctrl+K then Ctrl+], Ctrl+K Expand, collapse all<br>icon then Ctrl+[ block sections<br>Ctrl+Shift+V Ctrl+Shift+V View other documents<br>related to the current<br>document (such as MAC<br>or INT routines)<br>Alt+2 Ctrl+Shift+U Toggle output window<br>display<br>Alt+5 Toggle display of Code VS Code includes no UI<br>Snippets window for code snippets. Refer<br>to the Snippets page in<br>the VS Code<br>documentation for<br>information on creating,<br>installing, and using code<br>snippets. Keep in mind<br>that the ObjectScript<br>extension provides a<br>command to import<br>snippets from Studio.<br>Alt+6 Ctrl+Shift+F Toggle display of Find in<br>Files window<br>Ctrl+Alt+, +Ctrl+Alt+ - Ctrl+ +, Ctrl+ - Increase, decrease font<br>Ctrl+Alt+Space Ctrl+Shift+P and begin Toggle display of<br>typing render whitespace symbols,<br>spaces, new lines, and<br>tabs<br>Ctrl+B Always on Toggle bracket matching<br>Ctrl+Tab Ctrl+Shift+] Next window<br>Ctrl+Shift+Tab Ctrl+Shift+[ Previous window |  |  |  |

<a id="GENSYM__3"></a>

**Table II–3: Navigation**

| Studio | VS Code | Action | VS Code Notes |
| --- | --- | --- | --- |
| Home, End Home, End Go to beginning, end of<br>line<br>Ctrl+Home, Ctrl+End Ctrl+Home, Ctrl+End Go to beginning, end of<br>document<br>Ctrl+ -, Ctrl+Shift+ - Alt+Left Arrow, Alt+Right Go back, forward<br>Arrow<br>PgUp, PgDn PgUp, PgDn Page Up, Down<br>Ctrl+PgUp, Ctrl+PgDn Alt+PgUp, Alt+PgDn Go to top, bottom of page<br>Ctrl+Down Arrow, Ctrl+Up Ctrl+Down Arrow, Ctrl+Up Scroll down, up<br>Arrow Arrow<br>Ctrl+G Ctrl+Shift+O Go to You can use Ctrl+T to find<br>a symbol across files.<br>More information can be<br>found in the VS Code<br>documentation<br>Ctrl+F3, Ctrl+Shift+F3 F8, Shift+F8 Go to next, previous error<br>Alt+F3, Alt+Shift+F3 F8, Shift+F8 Go to next, previous<br>warning<br>Ctrl+] Ctrl+Shift+\ Go to bracket |  |  |  |

<a id="GENSYM__4"></a>

**Table II–4: Editing**

| Studio | VS Code | Action | VS Code Notes |
| --- | --- | --- | --- |
| Ctrl+Delete Delete next word or To reproduce this<br>delete to end of current capability, try an<br>word extension such as Emacs<br>Friendly Keymap<br>Ctrl+Backspace or Delete previous word or To reproduce this<br>Ctrl+Shift+Delete delete to start of current capability, try an<br>word extension such as Emacs<br>Friendly Keymap<br>Ctrl+Shift+L Ctrl+Shift+K Delete line<br>Ctrl+C or Ctrl+Insert Ctrl+C Copy<br>Ctrl+X or Shift+Delete Ctrl+X Cut<br>Ctrl+L Ctrl+X Cut line<br>Ctrl+V or Shift+Insert Ctrl+V Paste<br>Ctrl+A Ctrl+A Select all<br>Ctrl+Z, Ctrl+Y or Ctrl+Z, Ctrl+Shift+Z Undo, redo<br>Ctrl+Shift+Z |  |  |  |
| Ctrl+Space Ctrl+Space Show Studio Assist In VS Code, code<br>popup or trigger code completion suggestions<br>completion appear automatically as<br>you type<br>Ctrl+~ Toggle tab expansion Select Spaces in status<br>bar<br>Ctrl+U, Ctrl+Shift+U Uppercase, lowercase To reproduce this<br>selection capability, try an<br>extension such as<br>change-case<br>Ctrl+Alt+U Titlecase (initial caps) To reproduce this<br>selection capability, try an<br>extension such as<br>change-case<br>Ctrl+( ( Insert open and close To reproduce this<br>parentheses. (Does not capability, try an<br>work on German and extension such as<br>Swiss keyboard layouts) change-case<br>Ctrl+{ { Insert open and close<br>braces<br>Ctrl+= Ctrl+Shift+P and begin Indentation cleanup —<br>typing format cleans up indentation on<br>a selected block of text<br>Ctrl+/, Ctrl+Shift+/ Ctrl+/ Comment, uncomment<br>line or block of text<br>Ctrl+Alt+/, Ctrl+Shift+Alt+/ Ctrl+/ Add, remove comment<br>markers from block of<br>text<br>Ctrl+E In an ObjectScript With the InterSystems<br>document, commands in Language Server<br>a selection are replaced installed, you can<br>with their full names configure its formatter to<br>expand command names<br>and then format some or<br>all of your document<br>Ctrl+Shift+E Compress commands With the InterSystems<br>Language Server<br>installed, you can<br>configure its formatter to<br>contract command<br>names and then format<br>some or all of your<br>document |  |  |  |

<a id="GENSYM__5"></a>

**Table II–5: Find and Replace**

| Studio | VS Code | Action | VS Code Notes |
| --- | --- | --- | --- |
| Ctrl+F, Ctrl+H Ctrl+F, Ctrl+H Find, replace<br>F3, Shift+F3 F3, Shift+F3 Find next, previous<br>Ctrl+Shift+F Ctrl+Shift+F, Ctrl+Shift+H Find, replace in files<br>Ctrl+, (comma) Ctrl+P Search for class<br>Ctrl+Shift+G, Ctrl+Alt+G Alt+Right Arrow, Alt+Left Go to, go back<br>Arrow |  |  |  |

<a id="GENSYM__6"></a>

**Table II–6: Bookmarks**

| Studio | VS Code | Action | VS Code Notes |
| --- | --- | --- | --- |
| Ctrl+F2 Toggle bookmark on To reproduce this<br>current line capability, try a third-party<br>extension<br>F2, Shift+F2 Go to next, previous To reproduce this<br>bookmark capability, try a third-party<br>extension<br>Ctrl+Shift+F2 Clear all bookmarks To reproduce this<br>capability, try a third-party<br>extension |  |  |  |

<a id="GENSYM__7"></a>

**Table II–7: Build and Compile**

| Studio | VS Code | Action | VS Code Notes |
| --- | --- | --- | --- |
| F7 Ctrl+Shift+F7 Rebuilds all documents<br>in project<br>Ctrl+F7 Ctrl+F7 Compile active document<br>Ctrl+Shift+F7 Compile with options Execute the Import and<br>Compile Current File with<br>Specified Flags... from the<br>Command Palette |  |  |  |

<a id="GENSYM__8"></a>

**Table II–8: Debugging**

| Studio | VS Code | Action | VS Code Notes |
| --- | --- | --- | --- |
| Ctrl+Shift+A Debug: attach See Run and Debug for<br>how to debug a running<br>process<br>F9 F9 Debug: toggle breakpoint<br>on current line<br>Ctrl+F5, Shift+F5 F5, Shift+F5 Debug: start, stop<br>Ctrl+Shift+F5 Ctrl+Shift+F5 Debug: restart<br>F11, Shift+F11 F11, Shift+F11 Debug: step into, out<br>F10 F10 Debug: step over |  |  |  |
