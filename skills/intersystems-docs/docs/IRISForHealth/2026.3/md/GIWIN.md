---
id: GIWIN
title: Windows Installation Guide
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 34
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GIWIN.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=GIWIN"
generated_by: pdf2md.py 1.0.0
---

# Windows Installation Guide

## Contents

- [1 Windows Installation Overview](#1-windows-installation-overview)
  - [1.1 How to Use This Guide](#GIWIN_overview_howto)
  - [1.2 Deploying for Production Systems](#GIWIN_overview_live)
- [2 Windows Pre-Installation](#2-windows-pre-installation)
  - [2.1 Step 1: Review Supported Platforms](#GIWIN_pre_platforms)
  - [2.2 Step 2: Choose Your Windows User Account](#GIWIN_pre_account)
  - [2.3 Step 3: Install a Web Server](#GIWIN_pre_ws)
  - [2.4 Step 4: Install the VS Code ObjectScript Development Environment](#24-step-4-install-the-vs-code-objectscript-development-environment)
  - [2.5 Step 5: Acquire a Kit](#GIWIN_pre_kit)
  - [2.6 Step 6: Choose Your Installation Strategy](#GIWIN_pre_strategy)
- [3 Windows Attended Installation](#3-windows-attended-installation)
  - [3.1 Step 1: Execute the Installation File](#GIWIN_wizard_exe)
  - [3.2 Step 2: Begin Installation](#GIWIN_wizard_begin)
  - [3.3 Step 3: Name the Instance](#GIWIN_wizard_name)
  - [3.4 Step 4: Choose the Installation Directory](#GIWIN_wizard_installdir)
  - [3.5 Step 5: Choose a Setup Type](#GIWIN_wizard_setup)
- [4 Windows Development Installation](#4-windows-development-installation)
  - [4.1 Development Installation Overview](#GIWIN_dev_overview)
  - [4.2 Step 1: Configure Web Server](#GIWIN_dev_ws)
  - [4.3 Step 2: Install Unicode Support](#GIWIN_dev_uni)
  - [4.4 Step 3: Choose Initial Security](#GIWIN_dev_sec)
  - [4.5 Step 4: Enter Credentials](#GIWIN_dev_creds)
  - [4.6 Step 5: Configure Users](#GIWIN_dev_users)
  - [4.7 Step 6: Review Installation](#GIWIN_dev_review)
  - [4.8 Step 7: Complete Installation](#GIWIN_dev_complete)
- [5 Windows Server Installation](#5-windows-server-installation)
  - [5.1 Server Installation Overview](#GIWIN_server_overview)
  - [5.2 Step 1: Configure Web Server](#GIWIN_server_ws)
  - [5.3 Step 2: Install Unicode Support](#GIWIN_server_uni)
  - [5.4 Step 3: Choose Initial Security](#GIWIN_server_sec)
  - [5.5 Step 4: Enter Credentials](#GIWIN_server_creds)
  - [5.6 Step 5: Configure Users](#GIWIN_server_users)
  - [5.7 Step 6: Review Installation](#GIWIN_server_review)
  - [5.8 Step 7: Complete Installation](#GIWIN_server_complete)
- [6 Windows Client Installation](#6-windows-client-installation)
  - [6.1 Client Installation Overview](#GIWIN_client_overview)
  - [6.2 Step 1: Review Installation](#GIWIN_client_review)
  - [6.3 Step 2: Complete Installation](#GIWIN_client_complete)
- [7 Windows Web Server Installation](#7-windows-web-server-installation)
  - [7.1 Web Server Installation Overview](#GIWIN_ws_overview)
  - [7.2 Step 1: External Web Server Configuration](#GIWIN_ws_config)
  - [7.3 Step 2: Review Installation](#GIWIN_ws_review)
  - [7.4 Step 3: Complete Installation](#GIWIN_ws_complete)
- [8 Windows Custom Installation](#8-windows-custom-installation)
  - [8.1 Custom Installation Overview](#GIWIN_custom_overview)
  - [8.2 Step 1: Select Components](#GIWIN_custom_comps)
  - [8.3 Step 2: Web Server Configuration](#GIWIN_custom_ws)
  - [8.4 Step 3: Install Unicode Support](#GIWIN_custom_uni)
  - [8.5 Step 4: Set Port Numbers](#GIWIN_custom_ports)
  - [8.6 Step 5: Choose Initial Security](#GIWIN_custom_sec)
  - [8.7 Step 6: Enter Credentials](#GIWIN_custom_creds)
  - [8.8 Step 7: Configure Users](#GIWIN_custom_users)
  - [8.9 Step 8: Review Installation](#GIWIN_custom_review)
  - [8.10 Step 9: Complete Installation](#GIWIN_custom_complete)
- [9 Windows Unattended Installation](#9-windows-unattended-installation)
  - [9.1 Unattended Installation Overview](#GIWIN_unattended_overview)
  - [9.2 Step 1: Before Beginning](#GIWIN_unattended_before)
  - [9.3 Step 2: Determine Properties to Specify](#GIWIN_unattended_props)
  - [9.4 Step 3: Determine Features to Install](#GIWIN_unattended_feats)
  - [9.5 Step 4: Create Installation Command](#GIWIN_unattended_command)
  - [9.6 Step 5: Install the Instance](#GIWIN_unattended_install)
- [10 Windows Post-Installation](#10-windows-post-installation)
  - [10.1 Post-Installation Tasks](#GIWIN_post_tasks)

<a id="GIWIN_overview"></a>

## 1 Windows Installation Overview

The Windows Installation Guide provides guidance on installing kit-based deployments on Microsoft Windows.

<a id="GIWIN_overview_howto"></a>

### 1.1 How to Use This Guide

For all installations, you should begin with the [Pre-Installation](#GIWIN_pre) steps. You can then follow the steps for either an [attended](#GIWIN_wizard) or [unattended](#GIWIN_unattended) installation. The attended installation process is different depending on the setup type you choose. After following the steps for attended installations, use the documentation for the setup type you’ve chosen to continue the installation process. After completing the installation, refer to the [Post-Installation](#GIWIN_post) section for additional tasks that should be completed.

This guide breaks steps into sections titled *Default* and *More*. *Default* includes basic information for a given step, details on what actions need to be taken, and recommendations on which options to choose. *More* includes additional details and other options that can be chosen.

In general, the *Default* sections are sufficient for quickly getting started. If you are unsure about a particular step or about which option to select, it is recommended you follow the guidance in the *Default* sections.

<a id="GIWIN_overview_live"></a>

### 1.2 Deploying for Production Systems

Deploying for a live production system is a more involved procedure than deploying for development. In particular, you should carefully consider the resources at your disposal and plan your configuration and deployment accordingly. Before beginning the installation process, you should review the following sections that give detailed guidance on planning and managing your resources:

- [System Resource Planning and Management](ARES.md)
- [Memory and Startup Settings](GSA.md#GSA_config_system_startup)

You can still follow the procedures outlined in this guide, however the procedures outlined in the *Default* sections may not be sufficient for your system. Review each step thoroughly, including the *More* sections, and select the configuration options appropriate for your system.

Additionally, you should consider the following when installing for a production system:

- [Unattended](#GIWIN_unattended) installations are recommended for production systems. This method allows you to easily save your configuration and redeploy with the same settings.
- You should install with “Locked Down” security settings. This allows for the strongest initial security for your deployment. See [Initial InterSystems Security Settings](ROARS.md#ROARS_gsecuring_plan_initial) for more details.
- If you are performing an attended installation, the [custom](#GIWIN_custom) installation is recommended. This allows you to only install the components necessary for your deployment.

<a id="GIWIN_pre"></a>

## 2 Windows Pre-Installation

This page details the pre-installation steps for Windows installations.

Before beginning, make sure you review the [Windows Installation Overview](#GIWIN_overview), including:

- [How to Use This Guide](#GIWIN_overview_howto)
- [Deploying for Production Systems](#GIWIN_overview_live)

<a id="GIWIN_pre_platforms"></a>

### 2.1 Step 1: Review Supported Platforms

*Default:*

- Review InterSystems Supported Platforms before installing to make sure the technologies you intend on using are supported.

<a id="GIWIN_pre_account"></a>

### 2.2 Step 2: Choose Your Windows User Account

*Default:*

- Use a defined Window domain administrator account.
- You can also use the default SYSTEM account, however this is not recommended.

*More:*

- Review details on [Windows User Accounts](GIEWIN.md#GIEWIN_user_accounts).

<a id="GIWIN_pre_ws"></a>

### 2.3 Step 3: Install a Web Server

*Default:*

- [Enable Microsoft Internet Information Services](GCGI.md#GCGI_win_iis_enable) (IIS). Make sure you also enable **HTTP Redirection** and **WebSocket** **Protocol**.

*More:*

- Install another supported web server (you will have to [manually configure this web server](GCGI.md#GCGI_pws_manual)).
- Proceed with Microsoft IIS turned off (you will have to [manually configure a web server](GCGI.md#GCGI_pws_manual)).
- Some installations will fail unless IIS auto-configuration is successful or skipped. To skip auto-configuration, execute the installation file from the command line and specify the `CSPSKIPIISCONFIG=1` flag. See [Installing a Web Server](GIEWIN.md#GIEWIN_ws) for details.

<a id="GIWIN_pre_vscode"></a>

### 2.4 Step 4: Install the VS Code ObjectScript Development Environment

*Default:*

- Install [InterSystems ObjectScript extensions for Visual Studio Code](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=GVSCO_intro).
- This can be done before or after installing.
- The development environment enables you to connect to an instance and develop code in ObjectScript.

<a id="GIWIN_pre_kit"></a>

### 2.5 Step 5: Acquire a Kit

*Default:*

- Acquire an installation kit from the [InterSystems Software Distribution Platform](https://downloads.intersystems.com).

<a id="GIWIN_pre_strategy"></a>

### 2.6 Step 6: Choose Your Installation Strategy

*Default:*

- Perform an [Attended Installation](#GIWIN_wizard) using the Installer Wizard.

*More:*

- Perform an [Unattended Installation](#GIWIN_unattended).
- Use an [Installation Manifest](GIEMISC.md#GIEMISC_manifest).

<a id="GIWIN_wizard"></a>

## 3 Windows Attended Installation

This page details the initial steps for attended installations using the installer wizard.

Make sure you have completed the following before performing the steps on this page:

- [Windows Pre-Installation](#GIWIN_pre)

<a id="GIWIN_wizard_exe"></a>

### 3.1 Step 1: Execute the Installation File

*Default:*

- Double click on your installation file to launch the Installer Wizard.

*More:*

- Launch your installation file from the command line. This allows you to use [command line properties](GIEWIN.md#GIEWIN_clref_properties) to modify the installation. For example, the following would prevent the instance from starting immediately after installation:

  ```
  C:\Users\Public\Downloads\IRIS-<version_number>-win_x64.exe ISCSTARTIRIS=0 ISCSTARTLAUNCHER=0
  ```

- You can change the Installer Wizard’s language by changing the Windows **language for non-Unicode programs** setting.

<a id="GIWIN_wizard_begin"></a>

### 3.2 Step 2: Begin Installation

*Default:*

- Choose **New Instance** and click **OK**.
- Use **Next** to continue to the next dialog box, **Back** to return to the previous dialog box, and **Cancel** to stop the installation.
- Review the terms of the **License Agreement**. Click **I accept the terms in the license agreement** to confirm that you accept the license agreement.

*More:*

- Click on an existing instance to upgrade the instance.

<a id="GIWIN_wizard_name"></a>

### 3.3 Step 3: Name the Instance

*Default:*

- Click **Next** to use the default name.

*More:*

- Give your instance a unique name, using only alphanumeric characters, underscores, and dashes.
- The default name is `IRIS` (or, if other instances exist, `IRIS`*n*, where *n* is the number of instances already installed—the second instance will be `IRIS1`).
- The default name is `IRISHealth` (or, if other instances exist, `IRISHealth`*n*, where *n* is the number of instances already installed—the second instance will be `IRISHealth1`).
- The default name is `HealthConnect` (or, if other instances exist, `HealthConnect`*n*, where *n* is the number of instances already installed—the second instance will be `HealthConnect1`).

<a id="GIWIN_wizard_installdir"></a>

### 3.4 Step 4: Choose the Installation Directory

*Default:*

- Click **Next** to use the default installation directory:

  `C:\InterSystems\`*<name-of-instance>*

*More:*

- Click **Change** to specify a different destination directory. Review [Installation Directory](GIEMISC.md#GIEMISC_defaultdir) for details on where instances can be installed.
- If the specified directory doesn't exist, the Installer Wizard will automatically create it.

<a id="GIWIN_wizard_setup"></a>

### 3.5 Step 5: Choose a Setup Type

*Default:*

- Select the **Development** setup type and click **Next** to continue.
- Continue reading the documentation for a [Development](#GIWIN_dev) setup type.

*More:*

- Choose any setup type. Review [Choosing a Setup Type](GIEMISC.md#GIEMISC_type) for details on the different setup types.
- Continue reading the documentation for the setup type you choose:
  - [Development](#GIWIN_dev)
  - [Server](#GIWIN_server)
  - [Client](#GIWIN_client)
  - [Web Server](#GIWIN_ws)
  - [Custom](#GIWIN_custom)
- If the CSP Gateway is already installed on your system when you install the Web Gateway, the installer automatically upgrades the CSP Gateway to the Web Gateway. For details, see [Preexisting CSP Gateway](GIEMISC.md#GIEMISC_type_csp).

<a id="GIWIN_dev"></a>

## 4 Windows Development Installation

This page details the steps for attended development installations using the installer wizard.

Make sure you have completed the following before performing the steps on this page:

- [Windows Pre-Installation](#GIWIN_pre)
- [Windows Attended Installation](#GIWIN_wizard) (initial steps)

<a id="GIWIN_dev_overview"></a>

### 4.1 Development Installation Overview

*Default:*

- A development installation installs only the components that are required on a development system.

*More:*

- Development installations include the following component groups:
  - InterSystems IRIS Database Engine (including user database, Language Gateways, InterSystems Package Manager, and Server Monitoring Tools)
  - InterSystems IRIS launcher
  - Database drivers
  - InterSystems IRIS Application Development (including language bindings)
  - Web Gateway
- For details on these component groups, see [Choosing a Setup Type](GIEMISC.md#GIEMISC_type).

<a id="GIWIN_dev_ws"></a>

### 4.2 Step 1: Configure Web Server

*Default:*

- Make sure the installer says “Local IIS web server detected” and choose the option **Configure local IIS web server for** **this instance**.
- If the installer says “No local web server found”, choose **Abort the installation**. Review [Installing a Web Server](GIEWIN.md#GIEWIN_ws) and ensure that Microsoft Internet Information Services (IIS) is on, then start the installation process over by [executing the installation file](#GIWIN_wizard_exe).

*More:*

- InterSystems recommends that you use the IIS web server and allow the Installer Wizard to automatically configure it. You should review the [automatic configuration behavior](GCGI.md#GCGI_pws_auto_behavior).
- It is possible to [manually configure your web server](GCGI.md#GCGI_pws_manual) after installation. This requires additional steps after finishing the installation process. If you choose this option, continue the installation process selecting the option to continue without configuring the web server.

<a id="GIWIN_dev_uni"></a>

### 4.3 Step 2: Install Unicode Support

*Default:*

- Select **Unicode**.

*More:*

- See [Character Width Setting](GIEMISC.md#GIEMISC_charwidth) for details on **8–bit** and **Unicode** systems and choosing one for you system.

This step is skipped by the HealthShare installer and Unicode support is chosen automatically. Continue to the next step.

<a id="GIWIN_dev_sec"></a>

### 4.4 Step 3: Choose Initial Security

*Default:*

- Select **Locked Down**.

*More:*

- See [Initial InterSystems Security Settings](ROARS.md#ROARS_gsecuring_plan_initial) for details on the different security settings and choosing one for your system.

<a id="GIWIN_dev_creds"></a>

### 4.5 Step 4: Enter Credentials

*Default:*

- Choose to **Run InterSystems IRIS under default SYSTEM account**.

*More:*

- The SYSTEM account is not always appropriate. See [Windows User Accounts](GIEWIN.md#GIEWIN_user_accounts) for details on which account you should use.
- Specify a defined Username account. The installer will verify that the account exists on the domain and the password is correct.

<a id="GIWIN_dev_users"></a>

### 4.6 Step 5: Configure Users

*Default:*

- Enter a password that will be used by all predefined user accounts.
- After selecting **Next**, enter a password for the CSPSystem account.
- Both passwords must be between 8 and 32 characters (3 and 32 if you chose an initial security setting other than **Locked** **Down**).

*More:*

- Review [Initial InterSystems Security Settings](ROARS.md#ROARS_gsecuring_plan_initial) for details on password criteria.
- Review [Predefined User Accounts](GSA.md#GSA_config_user_accounts_predefined) for details on the predefined accounts that are created during this step.

<a id="GIWIN_dev_review"></a>

### 4.7 Step 6: Review Installation

*Default:*

- Review the installation options you specified.
- (Optional) Select the **License** button to navigate to the directory where your license key is located. If the key is valid it will be activated automatically and the **License Key** setting in **Summary of installation options** will update to say **Valid**.
- Once you have reviewed the installation options and, optionally, added a license key, select **Install**.

*More:*

- If you activate a license key during this step it is automatically copied to *install-dir*`/mgr` during installation and renamed `iris.key`.
- If you *don’t* activate a license key during this step, you can activate one following installation. See [Activating a License Key](GSA.md#GSA_license_update_key), for details.

<a id="GIWIN_dev_complete"></a>

### 4.8 Step 7: Complete Installation

*Default:*

- Once the installation process completes, continue to [Windows Post-Installation](#GIWIN_post).

*More:*

- By default, the instance starts automatically after installation is complete and the launcher icon is added to the system tray area of the Windows tool bar. An **InterSystems IRIS** item is also added to the Windows **Programs** menu.

<a id="GIWIN_server"></a>

## 5 Windows Server Installation

This page details the steps for attended server installations using the installer wizard.

Make sure you have completed the following before performing the steps on this page:

- [Windows Pre-Installation](#GIWIN_pre)
- [Windows Attended Installation](#GIWIN_wizard) (initial steps)

<a id="GIWIN_server_overview"></a>

### 5.1 Server Installation Overview

*Default:*

- A server installation installs only the components that are required on a server system.

*More:*

- Server installations include the following component groups:
  - InterSystems IRIS Database Engine (including user database, Language Gateways, InterSystems Package Manager, and Server Monitoring Tools)
  - InterSystems IRIS launcher
  - Web Gateway
- For details on these component groups, see [Choosing a Setup Type](GIEMISC.md#GIEMISC_type).

<a id="GIWIN_server_ws"></a>

### 5.2 Step 1: Configure Web Server

*Default:*

- Make sure the installer says “Local IIS web server detected” and choose the option **Configure local IIS web server for** **this instance**.
- If the installer says “No local web server found”, choose **Abort the installation**. Review [Installing a Web Server](GIEWIN.md#GIEWIN_ws) and ensure that Microsoft Internet Information Services (IIS) is on, then start the installation process over by [executing the installation file](#GIWIN_wizard_exe).

*More:*

- It is highly recommended that you use the IIS web server and allow the Installer Wizard to automatically configure it. You should review the [automatic configuration behavior](GCGI.md#GCGI_pws_auto_behavior).
- It is possible to [manually configure your web server](GCGI.md#GCGI_pws_manual) after installation. This requires additional steps after finishing the installation process. If you choose this option, continue the installation process selecting the option to continue without configuring the web server.

<a id="GIWIN_server_uni"></a>

### 5.3 Step 2: Install Unicode Support

*Default:*

- Select **Unicode**.

*More:*

- See [Character Width Setting](GIEMISC.md#GIEMISC_charwidth) for details on **8–bit** and **Unicode** systems and choosing one for you system.

This step is skipped by the HealthShare installer and Unicode support is chosen automatically. Continue to the next step.

<a id="GIWIN_server_sec"></a>

### 5.4 Step 3: Choose Initial Security

*Default:*

- Select **Locked Down**.

*More:*

- See [Initial InterSystems Security Settings](ROARS.md#ROARS_gsecuring_plan_initial) for details on the different security settings and choosing one for your system.

<a id="GIWIN_server_creds"></a>

### 5.5 Step 4: Enter Credentials

*Default:*

- Choose to **Run InterSystems IRIS under default SYSTEM account**.

*More:*

- The SYSTEM account is not always appropriate. See [Windows User Accounts](GIEWIN.md#GIEWIN_user_accounts) for details on which account you should use.
- Specify a defined Username account. The installer will verify that the account exists on the domain and the password is correct.

<a id="GIWIN_server_users"></a>

### 5.6 Step 5: Configure Users

*Default:*

- Enter a password that will be used by all predefined user accounts.
- After selecting **Next**, enter a password for the CSPSystem account.
- Both passwords must be between 8 and 32 characters (3 and 32 if you chose an initial security setting other than **Locked** **Down**).

*More:*

- Review [Initial InterSystems Security Settings](ROARS.md#ROARS_gsecuring_plan_initial) for details on password criteria.
- Review [Predefined User Accounts](GSA.md#GSA_config_user_accounts_predefined) for details on the predefined accounts that are created during this step.

<a id="GIWIN_server_review"></a>

### 5.7 Step 6: Review Installation

*Default:*

- Review the installation options you specified.
- (Optional) Select the **License** button to navigate to the directory where your license key is located. If the key is valid it will be activated automatically and the **License Key** setting in **Summary of installation options** will update to say **Valid**.
- Once you have reviewed the installation options and, optionally, added a license key, select **Install**.

*More:*

- If you activate a license key during this step it is automatically copied to *install-dir*`/mgr` during installation and renamed `iris.key`.
- If you *don’t* activate a license key during this step, you can activate one following installation. See [Activating a License Key](GSA.md#GSA_license_update_key), for details.

<a id="GIWIN_server_complete"></a>

### 5.8 Step 7: Complete Installation

*Default:*

- Once the installation process completes, continue to [Windows Post-Installation](#GIWIN_post).

*More:*

- By default, the instance starts automatically after installation is complete and the launcher icon is added to the system tray area of the Windows tool bar. An **InterSystems IRIS** item is also added to the Windows **Programs** menu.

<a id="GIWIN_client"></a>

## 6 Windows Client Installation

This page details the steps for attended client installations using the installer wizard.

Make sure you have completed the following before performing the steps on this page:

- [Windows Pre-Installation](#GIWIN_pre)
- [Windows Attended Installation](#GIWIN_wizard) (initial steps)

<a id="GIWIN_client_overview"></a>

### 6.1 Client Installation Overview

*Default:*

- A client installation installs only the components that are required on a client system.

*More:*

- Client installations include the following component groups:
  - InterSystems IRIS launcher
  - Database drivers
  - InterSystems IRIS Application Development (including language bindings)
- For details on these component groups, see [Choosing a Setup Type](GIEMISC.md#GIEMISC_type).

<a id="GIWIN_client_review"></a>

### 6.2 Step 1: Review Installation

*Default:*

- Review the installation options you specified.
- Once you have reviewed the installation options, select **Install**.

<a id="GIWIN_client_complete"></a>

### 6.3 Step 2: Complete Installation

*Default:*

- Before you can use the client, you must specify the preferred server for this client. See [Define a Remote Server Connection](GSA.md#GSA_connect_remote_define) for details.
- Once the installation process completes, continue to [Windows Post-Installation](#GIWIN_post).

*More:*

- By default, the launcher icon is added to the system tray area of the Windows tool bar. It appears dimmed because there is no InterSystems IRIS server running.

<a id="GIWIN_ws"></a>

## 7 Windows Web Server Installation

This page details the steps for attended web server installations using the installer wizard.

Make sure you have completed the following before performing the steps on this page:

- [Windows Pre-Installation](#GIWIN_pre)
- [Windows Attended Installation](#GIWIN_wizard) (initial steps)

<a id="GIWIN_ws_overview"></a>

### 7.1 Web Server Installation Overview

*Default:*

- A web server installation installs only the components that are required for the Web Gateway.

*More:*

- Web server installations include the following component groups:
  - Web Gateway
- For details on these component groups, see [Choosing a Setup Type](GIEMISC.md#GIEMISC_type).

<a id="GIWIN_ws_config"></a>

### 7.2 Step 1: External Web Server Configuration

*Default:*

- The installer will automatically configure the Microsoft Internet Information Services (IIS) web server. Make sure you installed the web server prior to beginning the installation.

*More:*

- Review details on [automatic configuration behavior](GCGI.md#GCGI_pws_auto_behavior) for IIS web servers.
- If a local web server is *not* detected, you will have to [manually connect your web server](GCGI.md#GCGI_pws_manual) after the installation finishes.
- The Web Gateway configures the following application paths pointing to the server configured for the instance:
  - `/`
  - `/csp`
  - `/`*instance-name* (by default, `/IRIS`)
- You can [change the configurations manually](GCGI.md#GCGI_config_overviews) after installation using the Web Gateway application.

<a id="GIWIN_ws_review"></a>

### 7.3 Step 2: Review Installation

*Default:*

- Review the installation options you specified.
- Once you have reviewed the installation options, select **Install**.

<a id="GIWIN_ws_complete"></a>

### 7.4 Step 3: Complete Installation

*Default:*

- Once the installation process completes, continue to [Windows Post-Installation](#GIWIN_post).

<a id="GIWIN_custom"></a>

## 8 Windows Custom Installation

This page details the steps for attended custom installations using the installer wizard.

Make sure you have completed the following before performing the steps on this page:

- [Windows Pre-Installation](#GIWIN_pre)
- [Windows Attended Installation](#GIWIN_wizard) (initial steps)

<a id="GIWIN_custom_overview"></a>

### 8.1 Custom Installation Overview

*Default:*

- A custom installation allows you to select specific components to install on the system. Some selections require that you install other components.

<a id="GIWIN_custom_comps"></a>

### 8.2 Step 1: Select Components

*Default:*

- Select the components you want to install. Some components include sub-items; to view these, select the **+** icon.
- Clicking on a component displays a short **Feature Description**.
- Use the drop-down next to a component to choose whether or not it should be installed. Selecting the **X** icon corresponding to **This feature will not be available** will prevent that component and any sub-items from being installed.
- Before continuing, review the next step for details on [web server configuration](#GIWIN_custom_ws) for custom installations.

*More:*

- Review the [table of available components](GIEMISC.md#GIEMISC_type_tbl).
- Click **Space** to ensure that there is enough space on the disk for the selected components.

<a id="GIWIN_custom_ws"></a>

### 8.3 Step 2: Web Server Configuration

*Default:*

- If you are including the web gateway components (**Web Server Gateway)**, make sure the **CSP for IIS** sub-item is included and that the Microsoft Internet Information Services (IIS) web server is installed before beginning the installation. The installer will automatically configure the IIS web server for the Web Gateway.

*More:*

- If the **Web Server Gateway** and **CSP for IIS** components are both selected, but an IIS web server is not detected, the installation will fail unless IIS configuration is skipped.
  - To skip IIS configuration, [execute the installation file](#GIWIN_wizard_exe) from the command line and specify `CSPSKIPIISCONFIG=1`. This will skip automatic web server configuration and install the IIS CSP binary files necessary for manual configuration in the `C:\inetpub\CSPGateway\` directory. You will have to [manually configure your web server](GCGI.md#GCGI_pws_manual) after the installation finishes.
- If you only select the **Web Server Gateway** component and do *not* select the **CSP for IIS** component, the installation will be successful, but the IIS CSP binary files will not be installed. This options allows you to [manually configure](GCGI.md#GCGI_pws_manual) a different supported web server.
- If you do not intend on using a web server at any point you can choose to not include either of these components. Without a web server, you will not have access to web applications including the Management Portal.

<a id="GIWIN_custom_uni"></a>

### 8.4 Step 3: Install Unicode Support

*Default:*

- Select **Unicode**.

*More:*

- See [Character Width Setting](GIEMISC.md#GIEMISC_charwidth) for details on **8–bit** and **Unicode** systems and choosing one for you system.

This step is skipped by the HealthShare installer and Unicode support is chosen automatically. Continue to the next step.

<a id="GIWIN_custom_ports"></a>

### 8.5 Step 4: Set Port Numbers

*Default:*

- Use the default SuperServer port number.

*More:*

- The default port number is `1972`. If taken, the default is `51773` or the first available subsequent number.
- See [Port Numbers](GIEMISC.md#GIEMISC_ports) for more details.

<a id="GIWIN_custom_sec"></a>

### 8.6 Step 5: Choose Initial Security

*Default:*

- Select **Locked Down**.

*More:*

- See [Initial InterSystems Security Settings](ROARS.md#ROARS_gsecuring_plan_initial) for details on the different security settings and choosing one for your system.

<a id="GIWIN_custom_creds"></a>

### 8.7 Step 6: Enter Credentials

*Default:*

- Choose to **Run InterSystems IRIS under default SYSTEM account**.

*More:*

- The SYSTEM account is not always appropriate. See [Windows User Accounts](GIEWIN.md#GIEWIN_user_accounts) for details on which account you should use.
- Specify a defined Username account. The installer will verify that the account exists on the domain and the password is correct.

<a id="GIWIN_custom_users"></a>

### 8.8 Step 7: Configure Users

*Default:*

- Enter a password that will be used by all predefined user accounts.
- After selecting **Next**, enter a password for the CSPSystem account.
- Both passwords must be between 8 and 32 characters (3 and 32 if you chose an initial security setting other than **Locked** **Down**).

*More:*

- Review [Initial InterSystems Security Settings](ROARS.md#ROARS_gsecuring_plan_initial) for details on password criteria.
- Review [Predefined User Accounts](GSA.md#GSA_config_user_accounts_predefined) for details on the predefined accounts that are created during this step.

<a id="GIWIN_custom_review"></a>

### 8.9 Step 8: Review Installation

*Default:*

- Review the installation options you specified.
- (Optional) Select the **License** button to navigate to the directory where your license key is located. If the key is valid it will be activated automatically and the **License Key** setting in **Summary of installation options** will update to say **Valid**.
- Once you have reviewed the installation options and, optionally, added a license key, select **Install**.

*More:*

- If you activate a license key during this step it is automatically copied to *install-dir*`/mgr` during installation and renamed `iris.key`.
- If you *don’t* activate a license key during this step, you can activate one following installation. See [Activating a License Key](GSA.md#GSA_license_update_key), for details.

<a id="GIWIN_custom_complete"></a>

### 8.10 Step 9: Complete Installation

*Default:*

- Once the installation process completes, continue to [Windows Post-Installation](#GIWIN_post).

*More:*

- By default, the instance starts automatically after installation is complete and the launcher icon is added to the system tray area of the Windows tool bar. An **InterSystems IRIS** item is also added to the Windows **Programs** menu.

<a id="GIWIN_unattended"></a>

## 9 Windows Unattended Installation

This page details the steps for unattended installations.

Make sure you have completed the following before performing the steps on this page:

- [Windows Pre-Installation](#GIWIN_pre)

<a id="GIWIN_unattended_overview"></a>

### 9.1 Unattended Installation Overview

*Default:*

- An unattended operation does not prompt the user for input; instead, it gets input from properties passed to the installation file on the command line.
- These properties are described in the [Command Line Reference](GIEWIN.md#GIEWIN_clref_properties).
- No messages are displayed during unattended installation, upgrade, reinstallation, or uninstallation.

<a id="GIWIN_unattended_before"></a>

### 9.2 Step 1: Before Beginning

*Default:*

- Before beginning your installation, perform the necessary [pre-installation steps](#GIWIN_pre).
- Determine your strategy for installing an external web server:
  - The easiest option is to [install Microsoft Internet Information Services (IIS)](#GIWIN_pre_ws) before beginning the installation. The installer can auto-configure this web server.
  - If you intend on using a different web server or [manually configuring](GCGI.md#GCGI_pws_manual) the IIS web server, review [Installing a Web Server](GIEWIN.md#GIEWIN_ws) for necessary steps that must be performed prior to the installation.

<a id="GIWIN_unattended_props"></a>

### 9.3 Step 2: Determine Properties to Specify

*Default:*

- You do not need to include any additional properties to perform a basic unattended installation. The installer will use the default options.

*More:*

- Review details on [using command-line properties](GIEWIN.md#GIEWIN_clref_properties).
  - Use the form: `PROPERTYNAME=argument`.
  - Properties must be upper-case.
  - Arguments are not case-sensitive.
  - Each property must be separated by one or more spaces.
- Refer to the [Command-Line Properties Reference](GIEWIN.md#GIEWIN_clref_properties) for the properties available for unattended installations.
- Make a note of any properties you will use for your unattended installation.

<a id="GIWIN_unattended_feats"></a>

### 9.4 Step 3: Determine Features to Install

*Default:*

- The `ADDLOCAL` property is used to determine which features to install.
- If it is left blank, it defaults to `ADDLOCAL=ALL` which installs all features.
- For a basic development environment, there is no need to include this property. All features will be installed.

*More:*

- Review details on specifying [custom-installable features](GIEWIN.md#GIEWIN_clref_features).
  - Use the `ADDLOCAL` property to specify which features to include.
  - Specify the *featurename* of a component group, followed by the *featurename* components within that group separated by a comma. Repeat this for each component group to create a comma-separated list.
- Refer to the [Custom-Installable Features References](GIEWIN.md#GIEWIN_clref_features) for available features.

<a id="GIWIN_unattended_command"></a>

### 9.5 Step 4: Create Installation Command

*Default:*

- Use the following command:

  ```
  <path>\<installer>.exe /instance <instancename> /q{b|n} <properties>
  ```

  where:

  - *<path>* — The path to the installation file.
  - *<installer>*`.exe` — The name of the installation file. If omitted, the default path is `C:\InterSystems\IRIS`*n*, where *n* is `{empty}`, `1`, `2`, ... `127`.
  - *<installer>*`.exe` — The name of the installation file. If omitted, the default path is `C:\InterSystems\HealthConnect`*n*, where *n* is `{empty}`, `1`, `2`, ... `127`.
  - *<installer>*`.exe` — The name of the installation file. If omitted, the default path is `C:\InterSystems\IRISHealth`*n*, where *n* is `{empty}`, `1`, `2`, ... `127`.
  - *<instancename>* — The name for the new instance. If omitted, the default value is `IRIS`*n*, where *n* is `{empty}`, `1`, `2`, ... `127`.
  - *<instancename>* — The name for the new instance. If omitted, the default value is `HealthConnect`*n*, where *n* is `{empty}`, `1`, `2`, ... `127`.
  - *<instancename>* — The name for the new instance. If omitted, the default value is `IRISHealth`*n*, where *n* is `{empty}`, `1`, `2`, ... `127`.
  - **/qb** or **/qn** — Whether to display a progress bar during the installation (**/qb**) or to perform a fully silent installation (**/qn**).
  - *<properties>* — The properties to passing to the installer (see the [Command-Line Properties Reference](GIEWIN.md#GIEWIN_clref_properties)).

*More:*

- Replace `<properties>` with any [properties](#GIWIN_unattended_props) you would like to include in the installation.
- Use the `ADDLOCAL` property to specify which [features](#GIWIN_unattended_feats) you would like to install.

*Examples:*

- Install an instance with the default instance name in an installation directory named `C:\InterSystems\MyIris` on a 64–bit windows system:

  ```
  C:\downloads\IRIS-<version_number>-win_x64.exe /qn INSTALLDIR=C:\InterSystems\MyIris
  ```

- Install an instance with the instance name `IrisA`:

  ```
  C:\downloads\IRIS-<version_number>-win_x64.exe /instance IrisA /qn
  ```

- Install a subset of features using the `ADDLOCAL` property:

  ```
  C:\downloads\IRIS-<version_number>-win_x64.exe /qn ADDLOCAL=cube, server, server_user
  ```

- Install all available components.

  ```
  C:\downloads\<installation_executable.exe> /instance HSHCsilent /qb
  INSTALLDIR="D:\InterSystems\HSHCsilent" IRISUSERPASSWORD="<password>"
  ```

- Installs all available components.

  ```
  C:\downloads\<installation_executable.exe> /instance HSIHsilent /qb
  INSTALLDIR="D:\InterSystems\HSIHsilent" IRISUSERPASSWORD="<password>"
  ```

<a id="GIWIN_unattended_install"></a>

### 9.6 Step 5: Install the Instance

*Default:*

- Execute the command, including any properties, using a command-line interface.
- Once the Installation finishes, proceed to [Windows Post-Installation](#GIWIN_post).

<a id="GIWIN_post"></a>

## 10 Windows Post-Installation

This page details the post-installation tasks for Windows installations.

Make sure you have completed the following before performing the tasks on this page:

- [Windows Pre-Installation](#GIWIN_pre)
- Successfully performed an [attended](#GIWIN_wizard) or [unattended](#GIWIN_unattended) installation.

<a id="GIWIN_post_tasks"></a>

### 10.1 Post-Installation Tasks

**Get Started**

- [Use the Management Portal](GSA.md#GSA_using_portal) to manage your instance.
- Prevent your instance from [starting automatically](GIEWIN.md#GIEWIN_autostart).

**Healthcare Setup**

- [Change the HS_Services password](GIEMISC.md#GIEMISC_healthcare_hsservices).
- [Create a Foundation namespace](AFNS.md).
- After creating a Foundation namespace, [import the SDA3 schema](AFNS_sda3.md) if you are using SDA3 or SDA3 transformations.

**Web Server Setup**

- If you did not configure your web server automatically during the installation process, you will need to [connect it manually](GCGI.md#GCGI_pws_manual).
- In order for your web server to implement any configuration changes, you should restart your web server after the installation finishes.

**Advanced Setup**

- If you plan to connect remotely to other instances, follow the procedure described in [Define a Remote Server Connection](GSA.md#GSA_connect_remote_define).
- If you will be performing memory intensive activities, [allocate system memory](GSA.md#GSA_config_system_startup) accordingly.
- Review details on how InterSystems products [interact with third-party software](GSA.md#GSA_thirdparty).
- Migrate data from a different database to your newly installed instance.

**Special Considerations**

- If you are running multiple instances, review [Configuring Multiple InterSystems IRIS Instances](GIEMISC.md#GIEMISC_multiple).
- [Change the language](GIEMISC.md#GIEMISC_changelang).
- Verify the Windows [write-cache buffer](GIEWIN.md#GIEWIN_writecache) is correctly enabled.
