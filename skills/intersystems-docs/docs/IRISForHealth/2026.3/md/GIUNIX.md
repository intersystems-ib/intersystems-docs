---
id: GIUNIX
title: UNIX®, Linux, and macOS Installation
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 40
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GIUNIX.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=GIUNIX"
generated_by: pdf2md.py 1.0.0
---

# UNIX®, Linux, and macOS Installation

## Contents

- [1 UNIX®, Linux, and macOS Installation Overview](#1-unix-linux-and-macos-installation-overview)
  - [1.1 How to Use This Guide](#GIUNIX_overview_howto)
  - [1.2 Deploying for Production Systems](#GIUNIX_overview_live)
- [2 UNIX®, Linux, and macOS Pre-Installation](#2-unix-linux-and-macos-pre-installation)
  - [2.1 Step 1: Review Supported Platforms](#GIUNIX_pre_supported_platforms)
  - [2.2 Step 2: Review Platform Specific Notes](#GIUNIX_pre_platform_specific)
  - [2.3 Step 3: Install a Web Server](#GIUNIX_pre_ws)
  - [2.4 Step 4: Configure Large and Huge Pages (AIX® and Linux)](#24-step-4-configure-large-and-huge-pages-aix-and-linux)
  - [2.5 Step 5: Maximum User Processes Recommendations](#GIUNIX_pre_maxusr)
  - [2.6 Step 6: Determine Owners and Groups](#GIUNIX_pre_owners_groups)
  - [2.7 Step 7: Set Swappiness (Linux)](#GIUNIX_pre_swappiness)
  - [2.8 Step 8: Install the VS Code ObjectScript Development Environment (Linux and macOS)](#28-step-8-install-the-vs-code-objectscript-development-environment-linux-and-macos)
  - [2.9 Step 9: Acquire a Kit](#GIUNIX_pre_kit)
  - [2.10 Step 10: Uncompress the Installation Kit](#GIUNIX_pre_uncompress)
  - [2.11 Step 11: Install the Required Dependencies](#GIUNIX_pre_dependencies)
  - [2.12 Step 12: Choose Your Installation Strategy](#GIUNIX_pre_strategy)
- [3 UNIX®, Linux, and macOS Attended Installation](#3-unix-linux-and-macos-attended-installation)
  - [3.1 Step 1: Run sudo irisinstall](#GIUNIX_install_irisinstall)
  - [3.2 Step 2: System Type](#GIUNIX_install_system_type)
  - [3.3 Step 4: Begin Installation](#GIUNIX_install_begin)
  - [3.4 Step 5: Choose Installation Type](#GIUNIX_install_type)
- [4 UNIX®, Linux, and macOS Development Installation](#4-unix-linux-and-macos-development-installation)
  - [4.1 Development Installation Overview](#GIUNIX_dev_overview)
  - [4.2 Step 1: Choose Security Settings](#GIUNIX_dev_sec)
  - [4.3 Step 2: Define Instance Owner](#GIUNIX_dev_owner)
  - [4.4 Step 3: Determine Group to Start or Stop the Instance](#GIUNIX_dev_group)
  - [4.5 Step 4: Install Unicode Support](#GIUNIX_dev_unicode)
  - [4.6 Step 5: Configure Web Server](#GIUNIX_dev_ws)
  - [4.7 Step 6: Activate License Key](#GIUNIX_dev_key)
  - [4.8 Step 7: Review Installation](#GIUNIX_dev_review)
- [5 UNIX®, Linux, and macOS Server Installation](#5-unix-linux-and-macos-server-installation)
  - [5.1 Server Installation Overview](#GIUNIX_server_overview)
  - [5.2 Step 1: Choose Security Settings](#GIUNIX_server_sec)
  - [5.3 Step 2: Define Instance Owner](#GIUNIX_server_owner)
  - [5.4 Step 3: Determine Group to Start or Stop the Instance](#GIUNIX_server_group)
  - [5.5 Step 4: Configure Additional Security Options](#GIUNIX_server_add_sec)
  - [5.6 Step 5: Install Unicode Support](#GIUNIX_server_unicode)
  - [5.7 Step 6: Configure Web Server](#GIUNIX_server_ws)
  - [5.8 Step 7: Activate License Key](#GIUNIX_server_key)
  - [5.9 Step 8: Review Installation](#GIUNIX_server_review)
- [6 UNIX®, Linux, and macOS Custom Installation](#6-unix-linux-and-macos-custom-installation)
  - [6.1 Custom Installation Overview](#GIUNIX_custom_overview)
  - [6.2 Step 1: Choose Security Settings](#GIUNIX_custom_sec)
  - [6.3 Step 2: Define Instance Owner](#GIUNIX_custom_owner)
  - [6.4 Step 3: Determine Group to Start or Stop the Instance](#GIUNIX_custom_group)
  - [6.5 Step 4: Configure Additional Security Options](#GIUNIX_custom_add_sec)
  - [6.6 Step 5: Install Unicode Support](#GIUNIX_custom_unicode)
  - [6.7 Step 6: Configure Web Server](#GIUNIX_custom_ws)
  - [6.8 Step 7: Activate License Key](#GIUNIX_custom_key)
  - [6.9 Step 8: Install InterSystems Package Manager](#GIUNIX_custom_ipm)
  - [6.10 Step 9: Review Installation](#GIUNIX_custom_review)
- [7 UNIX®, Linux, and macOS Client-only Installation](#7-unix-linux-and-macos-client-only-installation)
  - [7.1 Client-only Installation Overview](#GIUNIX_client_overview)
  - [7.2 Step 1: Log in](#GIUNIX_client_login)
  - [7.3 Step 2: Run irisinstall_client](#GIUNIX_client_irisinstall_client)
  - [7.4 Step 3: System Type](#GIUNIX_client_type)
  - [7.5 Step 4: Specify Installation Directory](#GIUNIX_client_installdir)
  - [7.6 Step 5: Complete Installation](#GIUNIX_client_complete)
- [8 UNIX®, Linux, and macOS Unattended Installation](#8-unix-linux-and-macos-unattended-installation)
  - [8.1 Unattended Installation Overview](#GIUNIX_unattended_overview)
  - [8.2 Step 1: Before Beginning](#GIUNIX_unattended_before)
  - [8.3 Step 2: Determine Parameters to Specify](#GIUNIX_unattended_parameters)
  - [8.4 Step 3: Unattended Installation Packages](#GIUNIX_unattended_packages)
  - [8.5 Step 4: Create Installation Command](#GIUNIX_unattended_command)
  - [8.6 Step 6: Execute Command](#GIUNIX_unattended_execute)
- [9 UNIX®, Linux, and macOS Post-Installation](#9-unix-linux-and-macos-post-installation)
  - [9.1 Post-Installation Tasks](#GIUNIX_post_tasks)

<a id="GIUNIX_overview"></a>

## 1 UNIX®, Linux, and macOS Installation Overview

The UNIX®, Linux, and macOS Installation Guide provides guidance on installing kit-based deployments on UNIX®, Linux, and macOS.

<a id="GIUNIX_overview_howto"></a>

### 1.1 How to Use This Guide

For all installations, you should begin with the [Pre-Installation](#GIUNIX_pre) steps. You can then follow the steps for either an [attended](#GIUNIX_install) or [unattended](#GIUNIX_unattended) installation. The attended installation process is different depending on the setup type you choose. After following the steps for attended installations, use the documentation for the setup type you’ve chosen to continue the installation process. After completing the installation, refer to the [Post-Installation](#GIUNIX_post) section for additional tasks that should be completed.

This guide breaks steps into sections titled *Default* and *More*. *Default* includes basic information for a given step, details on what actions need to be taken, and recommendations on which options to choose. *More* includes additional details and other options that can be chosen.

In general, the *Default* sections are sufficient for quickly getting started. If you are unsure about a particular step or about which option to select you can follow the guidance in the *Default* sections.

<a id="GIUNIX_overview_live"></a>

### 1.2 Deploying for Production Systems

Deploying for a live production system is a more involved procedure than deploying for development. In particular, you should carefully consider the resources at your disposal and plan your configuration and deployment accordingly. Before beginning the installation process, you should review the following sections that give detailed guidance on planning and managing your resources:

- [System Resource Planning and Management](ARES.md)
- [Memory and Startup Settings](GSA.md#GSA_config_system_startup)

You can still follow the procedures outlined in this guide, however the procedures outlined in the *Default* sections may not be sufficient for your system. Review each step thoroughly, including the *More* sections, and select the configuration options appropriate for your system.

Additionally, you should consider the following when installing for a production system:

- [Unattended](#GIUNIX_unattended) installations or the use of [configuration merge](GCMF.md) are recommended for production systems. These methods allow you to easily save your configuration and redeploy with the same settings.
- [Large or huge pages](#GIUNIX_pre_large_huge) are highly recommended for production systems or any systems that will be performing memory intensive processes.
- Properly configuring the number of [*maximum user processes*](#GIUNIX_pre_maxusr) is critical for production and other resource intensive systems.
- Setting the [swappiness](#GIUNIX_pre_swappiness) values of your system to a high enough value can help increase performance.
- You should install with “Locked Down” security settings. This allows for the strongest initial security for your deployment. See [Initial InterSystems Security Settings](ROARS.md#ROARS_gsecuring_plan_initial) for more details.
- If you are performing an attended installation, the [custom](#GIUNIX_custom) installation is recommended. This allows you to only install the components necessary for your deployment.

<a id="GIUNIX_pre"></a>

## 2 UNIX®, Linux, and macOS Pre-Installation

This page details the pre-installation steps for UNIX®, Linux, and macOS installations.

Before beginning, make sure you review the [UNIX®, Linux, and macOS Installation Overview](#GIUNIX_overview), including:

- [How to Use This Guide](#GIUNIX_overview_howto)
- [Deploying for Production Systems](#GIUNIX_overview_live)

<a id="GIUNIX_pre_supported_platforms"></a>

### 2.1 Step 1: Review Supported Platforms

*Default:*

- Review InterSystems Supported Platforms before installing to make sure the technologies you intend on using are supported.
- Review Supported File Systems for details on optimal file systems and mount options for journaling.

<a id="GIUNIX_pre_platform_specific"></a>

### 2.2 Step 2: Review Platform Specific Notes

*Default:*

- Review specific details for your platform:
  - [AIX®](GIEUNIX.md#GIEUNIX_aix)
  - [Red Hat Linux](GIEUNIX.md#GIEUNIX_redhat)
  - [SUSE Linux](GIEUNIX.md#GIEUNIX_suse)
  - [Ubuntu](GIEUNIX.md#GIEUNIX_ubuntu)

<a id="GIUNIX_pre_ws"></a>

### 2.3 Step 3: Install a Web Server

*Default:*

- Install the [Apache httpd web server](GCGI.md#GCGI_ux_apache). This web server supports auto-configuration during the installation process.

*More:*

- Install another supported web server (you will have to [manually configure this web server](GCGI.md#GCGI_pws_manual)).
- Proceed without a web server (you will have to [manually configure a web server](GCGI.md#GCGI_pws_manual) in order to access web applications, including the Management Portal).
- If you are performing an [unattended installation](#GIUNIX_unattended) and are not auto-configuring the Apache web server, make sure that you set the parameter `ISC_PACKAGE_WEB_CONFIGURE="N"`.

> [!IMPORTANT]
> InterSystems recommends using the Apache httpd web server because it can be automatically configured during the installation process. Make sure it is installed and running before beginning the installation process. In most cases, it is not necessary to manually configure the Apache web server.

<a id="GIUNIX_pre_large_huge"></a>

### 2.4 Step 4: Configure Large and Huge Pages (AIX® and Linux)

*Default:*

- Huge or large pages are recommended for all systems where performance is a priority. See [Configuring Huge Pages and Large Pages](ARES_memory_plan_pages.md) for details.

<a id="GIUNIX_pre_maxusr"></a>

### 2.5 Step 5: Maximum User Processes Recommendations

*Default:*

- This step is primarily recommended for production systems or those that are expected to perform memory intensive processes.
- Ensure that the *maximum user processes* is set high enough to allow all processes for a given user, as well as other default processes, to run on the system.

<a id="GIUNIX_pre_owners_groups"></a>

### 2.6 Step 6: Determine Owners and Groups

*Default:*

- Determine or create the user account that you will identify as the *owner of the instance*.
- Determine or create the group you will identify as *group allowed to start and stop the instance*.

*More:*

- If your operating systems contains the **useradd** and **groupadd** utilities (or **mkgroup** and **mkuser** on AIX®), you can instead create accounts for the *effective user for InterSystems IRIS superserver* and the *effective group for InterSystems* *IRIS processes* during the installation.
- If your operating system uses Network Information Services (NIS) or another form of network-based user/group database, it may be best to create the effective user and effective group in your network database prior to installing. For details, see [Owners and Groups](GIEUNIX.md#GIEUNIX_owners_groups).
- Review [Owners and Groups](GIEUNIX.md#GIEUNIX_owners_groups).
- Review [UNIX® User and Group Identifications](GSA.md#GSA_using_unix_users).

> [!IMPORTANT]
> The installer must set user, group, and other permissions on files that it installs. To accomplish this, the installer sets **umask** to `022` for the installation process - do *not* modify the **umask** until the installation is complete.

<a id="GIUNIX_pre_swappiness"></a>

### 2.7 Step 7: Set Swappiness (Linux)

*Default:*

- This step is primarily recommended for production systems or those that are expected to perform memory intensive processes.
- For systems with *less* than 64GB of RAM: a swappiness of *5* is recommended.
- For systems with 64GB of RAM *or more*: a swappiness of *1* is recommended.
- The swappiness value determines how frequently your system will swap memory pages between the physical RAM and swap space.

<a id="GIUNIX_pre_vscode"></a>

### 2.8 Step 8: Install the VS Code ObjectScript Development Environment (Linux and macOS)

*Default:*

- Install [InterSystems ObjectScript extensions for Visual Studio Code](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=GVSCO_intro).
- This can be done before or after installing.
- The development environment enables you to connect to an instance and develop code in ObjectScript.

<a id="GIUNIX_pre_kit"></a>

### 2.9 Step 9: Acquire a Kit

*Default:*

- Acquire an installation kit from the [InterSystems Software Distribution Platform](https://downloads.intersystems.com).

<a id="GIUNIX_pre_uncompress"></a>

### 2.10 Step 10: Uncompress the Installation Kit

*Default:*

- If your installation kit is in the form of a `.tar` file, for example `iris-2019.3.0.710.0–lnxrhx64.tar.gz`, you should uncompress the file into a temporary directory to avoid permissions issues. See the example provided below.

*More:*

- The installation files uncompress into a directory with the same name as the `.tar` file, for example `/tmp/iriskit/iris-2019.3.0.710.0–lnxrhx64`.
- Because legacy **tar** commands may fail silently if they encounter long pathnames, InterSystems recommends that you use **GNU tar** to untar this file. To determine if your **tar** command is a GNU **tar**, run **tar --version**.

*Example:*

```
# mkdir /tmp/iriskit
# chmod og+rx /tmp/iriskit
# umask 022
# gunzip -c /download/iris-<version_number>-lnxrhx64.tar.gz | ( cd /tmp/iriskit ; tar xf - )
```

> [!IMPORTANT]
> Do not uncompress the file into or run the installation from the `/home` directory, or any of its subdirectories. Additionally, the pathname of the temporary directory cannot contain spaces.

Do not install the instance into the same directory you used to uncompress the installation kit.

<a id="GIUNIX_pre_dependencies"></a>

### 2.11 Step 11: Install the Required Dependencies

*Default:*

- Run the requirements checker using the following command:

  ```
  /<install-files-dir>/irisinstall --prechecker
  ```

> [!NOTE]
> You must have the permissions necessary to run the command to execute the requirements checker:

  AIX®: **lslpp**

  Red Hat Linux and SUSE: **rpm**

  Ubuntu: **dpkg**

- Install any missing dependencies and ensure the user performing the installation can access all necessary dependencies.

*More:*

- If you try to install an instance with missing dependencies, the installation will fail with an error in `messages.log` like the following: `Error: OS Package Requirements Check Failed`.
- The requirements checker always runs during instance startup. The startup fails if the requirements are not met.

<a id="GIUNIX_pre_strategy"></a>

### 2.12 Step 12: Choose Your Installation Strategy

*Default:*

- [Use **irisinstall**](#GIUNIX_install) to run a Development, Server, or Custom installation.

*More:*

- Use [**irisinstall_client**](#GIUNIX_client) to run a client-only installation.
- Use [configuration merge](GCMF.md)
- Use an [Installation Manifest](GIEMISC.md#GIEMISC_manifest).
- Perform an [Unattended Installation](#GIUNIX_unattended).
- Add [Unix® Installation Packages](GIEUNIX.md#GIEUNIX_unixdist) to an InterSystems IRIS Distribution.

<a id="GIUNIX_install"></a>

## 3 UNIX®, Linux, and macOS Attended Installation

This page details the initial steps for attended installations on UNIX®, Linux, and macOS.

Make sure you have completed the following before performing the steps on this page:

- [UNIX®, Linux, and macOS Pre-Installation](#GIUNIX_pre)

<a id="GIUNIX_install_irisinstall"></a>

### 3.1 Step 1: Run sudo irisinstall

*Default:*

- Start the installation by running the **irisinstall** script, located at the top level of the installation files:

  ```
  # sudo /<install-files-dir>/irisinstall
  ```

- `<install-files-dir>` is the location of the installation kit, typically the directory to which you extracted the kit.
- If **sudo** is unavailable, you can perform a non-standard, limited installation as a nonroot user. See [Installing as a Nonroot User](GIEUNIX.md#GIEUNIX_nonroot) before continuing.

> [!IMPORTANT]
> Installing as a nonroot user is non-standard and has significant limitations. Only use a nonroot installation if **sudo** is unavailable, and review [Installing as a Nonroot User](GIEUNIX.md#GIEUNIX_nonroot) carefully before proceeding.

<a id="GIUNIX_install_system_type"></a>

### 3.2 Step 2: System Type

*Default:*

- The installation script will attempt to automatically detect your system type and validate against the installation type on the distribution media.
- If your system supports more than one type (for example, 32–bit and 64–bit) or if the install script cannot identify your system type, you are prompted with additional questions.
- You may be asked for the “platform name” in the format of the string at the end of the installer kit name.

*More:*

- If your system type does not match that on the distribution media, the installation stops.
- Contact the [InterSystems Worldwide Response Center (WRC)](https://www.intersystems.com/support-learning/support/) for help in obtaining the correct distribution.

<a id="GIUNIX_install_begin"></a>

### 3.3 Step 4: Begin Installation

*Default:*

- The script displays a list of any existing instances on the host.
- At the **Enter instance name:** prompt, enter an instance name.
- Use only alphanumeric characters, underscores, and dashes.
- If an instance with this name already exists, the program asks if you wish to upgrade it.

> [!NOTE]
> If you select an existing instance that is of the same version as the installation kit, the installation is considered an upgrade, and you can use the `Custom` selection, described in the following step, to modify the installed client components and certain settings.

  The registry directory, `/usr/local/etc/irissys`, is always created along with the installation directory.

- If no such instance exists, it asks if you wish to create it, then asks you to specify the installation directory.
- If the directory you specify does not exist, it asks if you want to create it. The default answer to each of these questions is `Yes`.

*More:*

- Review [Installation Directory](GIEMISC.md#GIEMISC_defaultdir) for important information about choosing an installation directory.

<a id="GIUNIX_install_type"></a>

### 3.4 Step 5: Choose Installation Type

*Default:*

- Select the Development type from the choices:

  ```sql
  Select installation type.
      1) Development - Install IRIS server and all language bindings
      2) Server only - Install IRIS server
      3) Custom - Choose components to install
  Setup type <1>?
  ```

- Continue reading the documentation for a [Development](#GIUNIX_dev) setup type.

*More:*

- Choose any setup type. Review [Choosing a Setup Type](GIEMISC.md#GIEMISC_type) for details on the different setup types.
- Continue reading the documentation for the setup type you choose:
  - [Development](#GIUNIX_dev)
  - [Server](#GIUNIX_server)
  - [Custom](#GIUNIX_custom)
- If the CSP Gateway is already installed on your system when you install the Web Gateway, the installer automatically upgrades the CSP Gateway to the Web Gateway. For details, see [Preexisting CSP Gateway](GIEMISC.md#GIEMISC_type_csp).

<a id="GIUNIX_dev"></a>

## 4 UNIX®, Linux, and macOS Development Installation

This page details the steps for attended development installations on UNIX®, Linux, and macOS.

Make sure you have completed the following before performing the steps on this page:

- [UNIX®, Linux, and macOS Pre-Installation](#GIUNIX_pre)
- [UNIX®, Linux, and macOS Attended Installation](GIWIN.md#GIWIN_wizard) (initial steps)

<a id="GIUNIX_dev_overview"></a>

### 4.1 Development Installation Overview

*Default:*

- A development installation installs only the components that are required on a development system.
- The installation script, **irisinstall**, does the following:
  - Installs the system manager databases.
  - Starts the instance in installation mode.
  - Installs the system manager globals and routines.
  - Shuts down the instance and restarts using the default configuration file (`iris.cpf`). Upgrade installations restart using their updated configuration files.

*More:*

- Standard installation consists of a set of modular package scripts. The scripts conditionally prompt for information based on input to previous steps, your system environment, and whether or not you are upgrading an existing instance.
- The first stage of the installation stores all gathered information about the install in a parameter file.
- You then confirm the specifics of the installation before the actual install takes place.
- The final phase performs the operations that are contingent upon a successful install, such as instance startup.
- Development installations include the following component groups:
  - InterSystems IRIS Database Engine (including Language Gateways, and Server Monitoring Tools)
  - InterSystems IRIS launcher
  - Database drivers
  - InterSystems IRIS Application Development (including language bindings)
  - Web Gateway
- For details on these component groups, see [Choosing a Setup Type](GIEMISC.md#GIEMISC_type).

> [!IMPORTANT]
> If the profile of the user executing **irisinstall** has a value set for the *CDPATH* variable, the installation fails.

<a id="GIUNIX_dev_sec"></a>

### 4.2 Step 1: Choose Security Settings

*Default:*

- Input (`1`) to choose `Locked Down` security settings in response to the following prompt:

  ```
  How restrictive do you want the initial Security settings to be?
  "Locked Down" is the most secure, "Minimal" is the least restrictive.
    1) Locked Down
    2) Normal
    3) Minimal
  Initial Security settings <1>?
  ```

*More:*

- If you choose `Minimal`, you can skip the next step; the installer sets the owner of the instance as `root`.
- There are additional security settings that you can choose only through a custom install. See [Custom Installation](#GIUNIX_custom) for details.
- See [Initial InterSystems Security Settings](ROARS.md#ROARS_gsecuring_plan_initial) for details on the different security settings and choosing one for your system.

<a id="GIUNIX_dev_owner"></a>

### 4.3 Step 2: Define Instance Owner

*Default:*

- If you selected Normal or Locked Down in the previous step, you are prompted for additional information:
  - Instance owner — Enter the username of the account under which to run processes. See [Determining Owners and Groups](GIEUNIX.md#GIEUNIX_owners_groups) for information about this account. Once your instance is installed, you cannot change the owner of the instance.
  - Password for the instance owner — Enter the password for username you entered at the previous prompt, and enter it again to confirm it. A privileged user account is created for this user with the %All role.

    This password is used not only for the privileged user account, but also for the _SYSTEM, Admin, and SuperUser predefined user accounts. For more details on these predefined users, see [Predefined User Accounts](GSA.md#GSA_config_user_accounts_predefined).

  - Password for the CSPSystem predefined user.

*More:*

- The passwords must meet the criteria described in the [Initial User Security Settings](ROARS.md#ROARS_gsecuring_plan_initial_users) table. Passwords entered during this procedure cannot include space, tab, or backslash characters; the installer reject such passwords.

<a id="GIUNIX_dev_group"></a>

### 4.4 Step 3: Determine Group to Start or Stop the Instance

*Default:*

- You are prompted which group should be allowed to start and stop the instance.
- Only one group can have these privileges, and it must be a valid group on the machine.
- Enter the name or group ID number of an existing group; the installer verifies that the group exists before proceeding.
- See [Determining Owners and Groups](GIEUNIX.md#GIEUNIX_owners_groups) for more information.

<a id="GIUNIX_dev_unicode"></a>

### 4.5 Step 4: Install Unicode Support

*Default:*

- Indicate whether to install with [8-bit or Unicode character support](GIEMISC.md#GIEMISC_charwidth).
- On upgrade, you can convert from 8-bit to Unicode, but not the reverse.

This step is skipped by the HealthShare installer and Unicode support is chosen automatically. Continue to the next step.

<a id="GIUNIX_dev_ws"></a>

### 4.6 Step 5: Configure Web Server

*Default:*

- If a local web server is detected, you will be asked if you would like to use the web server to connect to your installation.
- Enter `y`. This will allow the web server to be [connected automatically](GCGI.md#GCGI_pws_auto).

  If you enter `n`, the web server will not be connected automatically and you will have to [configure it manually](GCGI.md#GCGI_pws_manual) after the installation finishes.

*More:*

- If a web server is not detected, you will be asked if you would like to abort. If you choose to continue the installation, you will have to configure your web server manually after the installation finishes.

> [!IMPORTANT]
> InterSystems recommends using the Apache httpd web server because it can be automatically configured during the installation process. Make sure it is installed and running before beginning the installation process. In most cases, it is not necessary to manually configure the Apache web server.

<a id="GIUNIX_dev_key"></a>

### 4.7 Step 6: Activate License Key

*Default:*

- If the script does not detect an `iris.key` file in the `mgr` directory of an existing instance when upgrading, you are prompted for a license key file.
- If you specify a valid key, the license is automatically activated and the license key copied to the instance’s `mgr` directory during installation and no further activation procedure is required.
- If you do not specify a license key, you can activate a license key following installation. See [Activating a License Key](GSA.md#GSA_license_update_key) for information about licenses, license keys and activation.
- On macOS, you may receive a prompt regarding network connections for **irisdb**. If so, select **Allow**.

<a id="GIUNIX_dev_review"></a>

### 4.8 Step 7: Review Installation

*Default:*

- Review your installation options and press enter to proceed with the installation. File copying does not begin until you answer `Yes`.
- When the installation completes, you are directed to the appropriate URL for the Management Portal to manage your system. See [Using the Management Portal](GSA.md#GSA_using_portal) for more information.
- Continue to [Post-Installation Tasks](#GIUNIX_post).

<a id="GIUNIX_server"></a>

## 5 UNIX®, Linux, and macOS Server Installation

This page details the steps for attended server installations on UNIX®, Linux, and macOS.

Make sure you have completed the following before performing the steps on this page:

- [UNIX®, Linux, and macOS Pre-Installation](#GIUNIX_pre)
- [UNIX®, Linux, and macOS Attended Installation](GIWIN.md#GIWIN_wizard) (initial steps)

<a id="GIUNIX_server_overview"></a>

### 5.1 Server Installation Overview

*Default:*

- A server installation installs only the components that are required on a server system.
- The installation script, **irisinstall**, does the following:
  - Installs the system manager databases.
  - Starts the instance in installation mode.
  - Installs the system manager globals and routines.
  - Shuts down the instance and restarts using the default configuration file (`iris.cpf`). Upgrade installations restart using their updated configuration files.

*More:*

- Standard installation consists of a set of modular package scripts. The scripts conditionally prompt for information based on input to previous steps, your system environment, and whether or not you are upgrading an existing instance.
- The first stage of the installation stores all gathered information about the install in a parameter file.
- You then confirm the specifics of the installation before the actual install takes place.
- The final phase performs the operations that are contingent upon a successful install, such as instance startup.
- Server installations include the following component groups:
  - InterSystems IRIS Database Engine (including Language Gateways, and Server Monitoring Tools)
  - InterSystems IRIS launcher
  - Web Gateway
- For details on these component groups, see [Choosing a Setup Type](GIEMISC.md#GIEMISC_type).

<a id="GIUNIX_server_sec"></a>

### 5.2 Step 1: Choose Security Settings

*Default:*

- Input (`1`) to choose `Locked Down` security settings in response to the following prompt:

  ```
  How restrictive do you want the initial Security settings to be?
  "Locked Down" is the most secure, "Minimal" is the least restrictive.
    1) Locked Down
    2) Normal
    3) Minimal
  Initial Security settings <1>?
  ```

*More:*

- If you choose `Minimal`, you can skip the next step; the installer sets the owner of the instance as `root`.
- There are additional security settings that you can choose only through a custom install. See [Custom Installation](#GIUNIX_custom) for details.
- See [Initial InterSystems Security Settings](ROARS.md#ROARS_gsecuring_plan_initial) for details on the different security settings and choosing one for your system.

<a id="GIUNIX_server_owner"></a>

### 5.3 Step 2: Define Instance Owner

*Default:*

- If you selected Normal or Locked Down in the previous step, you are prompted for additional information:
  - Instance owner — Enter the username of the account under which to run processes. See [Determining Owners and Groups](GIEUNIX.md#GIEUNIX_owners_groups) for information about this account. Once the instance is installed, you cannot change the owner of the instance.
  - Password for the instance owner — Enter the password for the username you entered at the previous prompt, and enter it again to confirm it. A privileged user account is created for this user with the %All role.

    This password is used not only for the privileged user account, but also for the _SYSTEM, Admin, and SuperUser predefined user accounts. For more details on these predefined users, see [Predefined User Accounts](GSA.md#GSA_config_user_accounts_predefined).

  - Password for the CSPSystem predefined user.

*More:*

- The passwords must meet the criteria described in the [Initial User Security Settings](ROARS.md#ROARS_gsecuring_plan_initial_users) table. Passwords entered during this procedure cannot include space, tab, or backslash characters; the installer reject such passwords.

<a id="GIUNIX_server_group"></a>

### 5.4 Step 3: Determine Group to Start or Stop the Instance

*Default:*

- You are prompted which group should be allowed to start and stop the instance.
- Only one group can have these privileges, and it must be a valid group on the machine.
- Enter the name or group ID number of an existing group; The installer verifies that the group exists before proceeding.
- See [Determining Owners and Groups](GIEUNIX.md#GIEUNIX_owners_groups) for more information.

<a id="GIUNIX_server_add_sec"></a>

### 5.5 Step 4: Configure Additional Security Options

*Default:*

- If you chose `Normal` or `Locked Down` for your initial security settings, you are asked if you want to configure additional security options.
- Input `N` to continue with the installation using the defaults for the initial security settings you chose.

*More:*

- If you choose `Y`, you are prompted to configure additional settings:
  - *Effective group for InterSystems IRIS* — InterSystems IRIS internal effective group ID, which also has all privileges to all files and executables in the installation. For maximum security, no actual users should belong to this group. (Defaults to `irisusr`.)
  - *Effective user for the InterSystems IRIS superserver* — Effective user ID for processes started by the superserver and Job servers. Again, for maximum security, no actual users should have this user ID. (Defaults to `irisusr`.)
- See [Determining Owners and Groups](GIEUNIX.md#GIEUNIX_owners_groups) for additional information.

<a id="GIUNIX_server_unicode"></a>

### 5.6 Step 5: Install Unicode Support

*Default:*

- Indicate whether to install with [8-bit or Unicode character support](GIEMISC.md#GIEMISC_charwidth).
- On upgrade, you can convert from 8-bit to Unicode, but not the reverse.

This step is skipped by the HealthShare installer and Unicode support is chosen automatically. Continue to the next step.

<a id="GIUNIX_server_ws"></a>

### 5.7 Step 6: Configure Web Server

*Default:*

- If a local web server is detected, you will be asked if you would like to use the web server to connect to your installation.
- Input `y`. The web server will be [connected automatically](GCGI.md#GCGI_pws_auto).
- Input `1` to specify the Apache **WebServer type**.
- Enter the location of the Apache configuration file. The default path is `/etc/httpd/conf/httpd.conf`.
- Specify an **Apache httpd port number**. The default is 80 (8080 on macOS). Upgrade installs do not offer this choice; they keep the port numbers of the original instance.

> [!IMPORTANT]
> Specifying a custom web server port number during installation only modifies the [WebServerPort](RACS.md#RACS_WebServerPort) CPF parameter. This should be the port number that your web server is configured to listen over. The default web server port number is 80 (8080 on macOS). Unless, you’ve configured your web server to listen over a different port number, you shouldn’t change this setting from the default.

- Specify a **SuperServer port number**. This is 1972 by default (or, if `1972` is taken, this is `51733` or the first available subsequent number). The port number cannot be greater than `65535`.

*More:*

- If a web server is not detected, you will be asked if you would like to abort. If you choose to continue the installation, you will have to [configure your web server manually](GCGI.md#GCGI_pws_manual) after the installation finishes.
- If you choose not to connect a detected web server or set **WebServer type** to `None`, you will have to [configure your web server manually](GCGI.md#GCGI_pws_manual) after the installation finishes.

> [!IMPORTANT]
> InterSystems recommends using the Apache httpd web server because it can be automatically configured during the installation process. Make sure it is installed and running before beginning the installation process. In most cases, it is not necessary to manually configure the Apache web server.

<a id="GIUNIX_server_key"></a>

### 5.8 Step 7: Activate License Key

*Default:*

- If the script does not detect an `iris.key` file in the `mgr` directory of an existing instance when upgrading, you are prompted for a license key file.
- If you specify a valid key, the license is automatically activated and the license key copied to the instance’s `mgr` directory during installation and no further activation procedure is required.
- If you do not specify a license key, you can activate a license key following installation. See [Activating a License Key](GSA.md#GSA_license_update_key) for information about licenses, license keys and activation.
- On macOS, you may receive a prompt regarding network connections for **irisdb**. If so, select **Allow**.

<a id="GIUNIX_server_review"></a>

### 5.9 Step 8: Review Installation

*Default:*

- Review your installation options and press enter to proceed with the installation. File copying does not begin until you answer `Yes`.
- When the installation completes, you are directed to the appropriate URL for the Management Portal to manage your system. See [Using the Management Portal](GSA.md#GSA_using_portal) for more information.
- Continue to [Post-Installation Tasks](#GIUNIX_post).

<a id="GIUNIX_custom"></a>

## 6 UNIX®, Linux, and macOS Custom Installation

This page details the steps for attended custom installations on UNIX®, Linux, and macOS.

Make sure you have completed the following before performing the steps on this page:

- [UNIX®, Linux, and macOS Pre-Installation](#GIUNIX_pre)
- [UNIX®, Linux, and macOS Attended Installation](GIWIN.md#GIWIN_wizard) (initial steps)

<a id="GIUNIX_custom_overview"></a>

### 6.1 Custom Installation Overview

*Default:*

- A custom installation allows you to select specific components to install on the system. Some selections require that you install other components.
- If you choose a custom installation, you must answer additional questions throughout the installation procedure about installing several individual components. The defaults appear in brackets before the question mark (`?`); press **Enter** to accept the default.
- The installation script, **irisinstall**, does the following:
  - Installs the system manager databases.
  - Starts the instance in installation mode.
  - Installs the system manager globals and routines.
  - Shuts down the instance and restarts using the default configuration file (`iris.cpf`). Upgrade installations restart using their updated configuration files.

*More:*

- Standard installation consists of a set of modular package scripts. The scripts conditionally prompt for information based on input to previous steps, your system environment, and whether or not you are upgrading an existing instance.
- The first stage of the installation stores all gathered information about the install in a parameter file.
- You then confirm the specifics of the installation before the actual install takes place.
- The final phase performs the operations that are contingent upon a successful install, such as instance startup.

<a id="GIUNIX_custom_sec"></a>

### 6.2 Step 1: Choose Security Settings

*Default:*

- Input (`1`) to choose `Locked Down` security settings in response to the following prompt:

  ```
  How restrictive do you want the initial Security settings to be?
  "Locked Down" is the most secure, "Minimal" is the least restrictive.
    1) Locked Down
    2) Normal
    3) Minimal
  Initial Security settings <1>?
  ```

*More:*

- If you choose `Minimal`, you can skip the next step; the installer sets the owner of the instance as `root`.
- There are additional security settings that you can choose only through a custom install. See [Configure Additional Security Options](#GIUNIX_custom_add_sec) for details.
- See [Initial InterSystems Security Settings](ROARS.md#ROARS_gsecuring_plan_initial) for details on the different security settings and choosing one for your system.

<a id="GIUNIX_custom_owner"></a>

### 6.3 Step 2: Define Instance Owner

*Default:*

- If you selected Normal or Locked Down in the previous step, you are prompted for additional information:
  - Instance owner — Enter the username of the account under which to run processes. See [Determining Owners and Groups](GIEUNIX.md#GIEUNIX_owners_groups) for information about this account. Once the instance is installed, you cannot change the owner of the instance.
  - Password for the instance owner — Enter the password for the username you entered at the previous prompt, and enter it again to confirm it. A privileged user account is created for this user with the %All role.

    This password is used not only for the privileged user account, but also for the _SYSTEM, Admin, and SuperUser predefined user accounts. For more details on these predefined users, see [Predefined User Accounts](GSA.md#GSA_config_user_accounts_predefined).

  - Password for the CSPSystem predefined user.

*More:*

- The passwords must meet the criteria described in the [Initial User Security Settings](ROARS.md#ROARS_gsecuring_plan_initial_users) table. Passwords entered during this procedure cannot include space, tab, or backslash characters; the installer reject such passwords.

<a id="GIUNIX_custom_group"></a>

### 6.4 Step 3: Determine Group to Start or Stop the Instance

*Default:*

- You are prompted which group should be allowed to start and stop the instance.
- Only one group can have these privileges, and it must be a valid group on the machine.
- Enter the name or group ID number of an existing group; the installer verifies that the group exists before proceeding.
- See [Determining Owners and Groups](GIEUNIX.md#GIEUNIX_owners_groups) for more information.

<a id="GIUNIX_custom_add_sec"></a>

### 6.5 Step 4: Configure Additional Security Options

*Default:*

- If you chose `Normal` or `Locked Down` for your initial security settings, you are asked if you want to configure additional security options.
- Input `N` to continue with the installation using the defaults for the initial security settings you chose.

*More:*

- If you choose `Y`, you are prompted to configure additional settings:
  - *Effective group for InterSystems IRIS* — InterSystems IRIS internal effective group ID, which also has all privileges to all files and executables in the installation. For maximum security, no actual users should belong to this group. (Defaults to `irisusr`.)
  - *Effective user for the InterSystems IRIS superserver* — Effective user ID for processes started by the superserver and Job servers. Again, for maximum security, no actual users should have this user ID. (Defaults to `irisusr`.)
- See [Determining Owners and Groups](GIEUNIX.md#GIEUNIX_owners_groups) for additional information.

<a id="GIUNIX_custom_unicode"></a>

### 6.6 Step 5: Install Unicode Support

*Default:*

- Indicate whether to install with [8-bit or Unicode character support](GIEMISC.md#GIEMISC_charwidth).
- On upgrade, you can convert from 8-bit to Unicode, but not the reverse.

This step is skipped by the HealthShare installer and Unicode support is chosen automatically. Continue to the next step.

<a id="GIUNIX_custom_ws"></a>

### 6.7 Step 6: Configure Web Server

*Default:*

- If a local web server is detected, you will be asked if you would like to use the web server to connect to your installation.
- Input `y`. The web server will be [connected automatically](GCGI.md#GCGI_pws_auto).
- Input `1` to specify the Apache **WebServer type**.
- Enter the location of the Apache configuration file. The default path is `/etc/httpd/conf/httpd.conf`.
- Specify an **Apache httpd port number**. The default is 80 (8080 on macOS). Upgrade installs do not offer this choice; they keep the port numbers of the original instance.

> [!IMPORTANT]
> Specifying a custom web server port number during installation only modifies the [WebServerPort](RACS.md#RACS_WebServerPort) CPF parameter. This should be the port number that your web server is configured to listen over. The default web server port number is 80 (8080 on macOS). Unless, you’ve configured your web server to listen over a different port number, you shouldn’t change this setting from the default.

- Specify a **SuperServer port number**. This is 1972 by default (or, if `1972` is taken, this is `51733` or the first available subsequent number). The port number cannot be greater than `65535`.

*More:*

- If a web server is not detected, you will be asked if you would like to abort. If you choose to continue the installation, you will have to [configure your web server manually](GCGI.md#GCGI_pws_manual) after the installation finishes.
- If you choose not to connect a detected web server or set **WebServer type** to `None`, you will have to [configure your web server manually](GCGI.md#GCGI_pws_manual) after the installation finishes.

> [!IMPORTANT]
> InterSystems recommends using the Apache httpd web server because it can be automatically configured during the installation process. Make sure it is installed and running before beginning the installation process. In most cases, it is not necessary to manually configure the Apache web server.

<a id="GIUNIX_custom_key"></a>

### 6.8 Step 7: Activate License Key

*Default:*

- If the script does not detect an `iris.key` file in the `mgr` directory of an existing instance when upgrading, you are prompted for a license key file.
- If you specify a valid key, the license is automatically activated and the license key copied to the instance’s `mgr` directory during installation and no further activation procedure is required.
- If you do not specify a license key, you can activate a license key following installation. See [Activating a License Key](GSA.md#GSA_license_update_key) for information about licenses, license keys and activation.
- On macOS, you may receive a prompt regarding network connections for **irisdb**. If so, select **Allow**.

<a id="GIUNIX_custom_ipm"></a>

### 6.9 Step 8: Install InterSystems Package Manager

*Default:*

- Indicate whether to install [InterSystems Package Manager](AIPM.md) as part of your installation.
- Selecting `Y` installs the `zpm.xml` file with your instance which allows for [easy installation](AIPM_gettingstarted.md) of IPM.

<a id="GIUNIX_custom_review"></a>

### 6.10 Step 9: Review Installation

*Default:*

- Review your installation options and press enter to proceed with the installation. File copying does not begin until you answer `Yes`.
- When the installation completes, you are directed to the appropriate URL for the Management Portal to manage your system. See [Using the Management Portal](GSA.md#GSA_using_portal) for more information.
- Continue to [Post-Installation Tasks](#GIUNIX_post).

<a id="GIUNIX_client"></a>

## 7 UNIX®, Linux, and macOS Client-only Installation

This page details the steps for attended client-only installations on UNIX®, Linux, and macOS.

Make sure you have completed the following before performing the steps on this page:

- [UNIX®, Linux, and macOS Pre-Installation](#GIUNIX_pre)
- [UNIX®, Linux, and macOS Attended Installation](GIWIN.md#GIWIN_wizard) (initial steps)

<a id="GIUNIX_client_overview"></a>

### 7.1 Client-only Installation Overview

*Default:*

- A client installation installs only the components that are required on a client system.

*More:*

- Client installations include the following component groups:
  - InterSystems IRIS launcher
  - Database drivers
  - InterSystems IRIS Application Development (including language bindings)
- For details on these component groups, see [Choosing a Setup Type](GIEMISC.md#GIEMISC_type).

<a id="GIUNIX_client_login"></a>

### 7.2 Step 1: Log in

*Default:*

- Log in as any user. You do not need to install as `root`.
- The files from this install have the user and group permissions of the installing user.

<a id="GIUNIX_client_irisinstall_client"></a>

### 7.3 Step 2: Run irisinstall_client

*Default:*

- Start the installation by running the **irisinstall_client** script, located at the top level of the installation files:

  ```
  # /<install-files-dir>/irisinstall_client
  ```

- `<install-files-dir>` is the location of the installation kit, typically the directory to which you extracted the kit.

<a id="GIUNIX_client_type"></a>

### 7.4 Step 3: System Type

*Default:*

- The installation script will attempt to automatically detect your system type and validate against the installation type on the distribution media.
- If your system supports more than one type (for example, 32–bit and 64–bit) or if the install script cannot identify your system type, you are prompted with additional questions.
- You may be asked for the “platform name” in the format of the string at the end of the installer kit name.

*More:*

- If your system type does not match that on the distribution media, the installation stops.
- Contact the [InterSystems Worldwide Response Center (WRC)](https://www.intersystems.com/support-learning/support/) for help in obtaining the correct distribution.

<a id="GIUNIX_client_installdir"></a>

### 7.5 Step 4: Specify Installation Directory

*Default:*

- At the **Enter a destination directory for client components** prompt, specify the installation directory.
- If the directory you specify does not exist, it asks if you want to create it. The default answer is `Yes`.

*More:*

- Review [Installation Directory](GIEMISC.md#GIEMISC_defaultdir) for more important information about choosing an installation directory.
- The registry directory, `/usr/local/etc/irissys`, is always created along with the installation directory.

<a id="GIUNIX_client_complete"></a>

### 7.6 Step 5: Complete Installation

*Default:*

- After specifying the directory, the installation proceeds automatically. You should see **Installation completed successfully**.
- Continue to [Post-Installation Tasks](#GIUNIX_post).

<a id="GIUNIX_unattended"></a>

## 8 UNIX®, Linux, and macOS Unattended Installation

This page details the steps for unattended installations on UNIX®, Linux, and macOS.

Make sure you have completed the following before performing the steps on this page:

- [UNIX®, Linux, and macOS Pre-Installation](#GIUNIX_pre)

<a id="GIUNIX_unattended_overview"></a>

### 8.1 Unattended Installation Overview

*Default:*

- You can perform unattended installation on your systems using the `irisinstall_silent` script.
- An unattended installation gets configuration specifications from the configuration parameters and the packages specified on the `irisinstall_silent` command line.
- Each specified package represents a component; the installation scripts for each component are contained in the `packages` directory below the directory containing the `irisinstall_silent` script.
- The general format for the `irisinstall_silent` command line is to precede the command itself by setting environment variables to define the installation parameters. See the example for details.

*Example:*

```
sudo ISC_PACKAGE_INSTANCENAME="<instancename>"
 ISC_PACKAGE_INSTALLDIR="<installdir>"
 ISC_PACKAGE_UNICODE="Y"|"N"
 ISC_PACKAGE_INITIAL_SECURITY="Normal"|"Locked Down"
 ISC_PACKAGE_MGRUSER="<instanceowner>"
 ISC_PACKAGE_MGRGROUP="<group>"
 ISC_PACKAGE_USER_PASSWORD="<pwd>"
 ISC_PACKAGE_CSPSYSTEM_PASSWORD="<pwd>"
 ISC_PACKAGE_IRISUSER="<user>"
 ISC_PACKAGE_IRISGROUP="<group>"
 ISC_PACKAGE_CLIENT_COMPONENTS="<component1> <component2> ..."
 ISC_PACKAGE_STARTIRIS="Y"|"N"
 ./irisinstall_silent [<pkg> ...]
```

<a id="GIUNIX_unattended_before"></a>

### 8.2 Step 1: Before Beginning

*Default:*

- Before beginning your installation, perform the necessary [pre-installation steps](#GIUNIX_pre).
- Determine your strategy for installing an external web server:
  - The easiest option is to install the [Apache httpd web server](GCGI.md#GCGI_ux_apache) before beginning the installation. The installer can auto-configure this web server.
  - If you intend on using a different web server or [manually configuring](GCGI.md#GCGI_pws_manual) the IIS web server, review [Installing a Web Server](GIEUNIX.md#GIEUNIX_ws) for necessary steps that must be performed prior to the installation.

<a id="GIUNIX_unattended_parameters"></a>

### 8.3 Step 2: Determine Parameters to Specify

*Default:*

- Include the required unattended installation parameters:
  - `ISC_PACKAGE_INSTANCENAME`=“*<instancename>*”
  - `ISC_PACKAGE_INSTALLDIR`=“*<install-dir>*” (New instances only)
  - `ISC_PACKAGE_USER_PASSWORD`=“*<password>*” (Required for installations with `Normal` or `Locked Down` security levels)
- For details on these required parameters see [Unattended Installation Parameters](GIEUNIX.md#GIEUNIX_unattended_parameters).
- The installation uses the default for any parameter that is not included. The installation fails if a required parameter is not included.

*More:*

- Include any other parameters. See [Unattended Installation Parameters](GIEUNIX.md#GIEUNIX_unattended_parameters) for details.

<a id="GIUNIX_unattended_packages"></a>

### 8.4 Step 3: Unattended Installation Packages

*Default:*

- Do not include a package name or include the `standard_install` package.

*More:*

- The installation scripts for each component are contained in the `packages` directory below the directory containing the `irisinstall_silent` script.
- Each package is in its own directory, and each package directory contains a `manifest.isc` file defining prerequisite packages for the package in that directory.
- The `standard_install` package is the starting point for a server install in which all packages are installed.
- You can include one or more of these packages in your installation.
- You can also define a custom package for your installation. See [Unattended Installation Packages](GIEUNIX.md#GIEUNIX_unattended_packages) for details.
- For details on more complex custom installation packages, see [Adding UNIX® Installation Packages to a Distribution](GIEUNIX.md#GIEUNIX_unixdist).

<a id="GIUNIX_unattended_command"></a>

### 8.5 Step 4: Create Installation Command

*Default:*

- Create an installation command using the following format:

  ```
  sudo ISC_PACKAGE_INSTANCENAME="<instance-name>" ISC_PACKAGE_INSTALLDIR=<install-dir> [PARAMETERS]
   ./irisinstall_silent [PACKAGES]
  ```

- Include any [additional parameters](GIEUNIX.md#GIEUNIX_unattended_parameters) separated by spaces.
- Include any [specific packages](GIEUNIX.md#GIEUNIX_unattended_packages) separated by spaces.
- If **sudo** is unavailable, you can perform a non-standard, limited installation as a nonroot user. See [Installing as a Nonroot User](GIEUNIX.md#GIEUNIX_nonroot) before continuing.

*Examples:*

- In this example, all packages are installed with minimal security:

  ```
  sudo ISC_PACKAGE_INSTANCENAME="MyIris" ISC_PACKAGE_INSTALLDIR="/opt/MyIris1" ./irisinstall_silent
  ```

  If the `MyIris` instance already exists, it is upgraded; otherwise, it is installed in the `/opt/MyIris1` directory.

- In this example, the installation is aborted and an error is thrown if the instance named `MyIris` does not already exist:

  ```
  sudo ISC_PACKAGE_INSTANCENAME="MyIris" ./irisinstall_silent
  ```

- In this example, only the `database_server` and `odbc` packages and the `odbc` client binding are installed with minimal security:

  ```
  sudo ISC_PACKAGE_INSTANCENAME="MyIris" ISC_PACKAGE_INSTALLDIR="/opt/MyIris2"
  ISC_PACKAGE_CLIENT_COMPONENTS="odbc" ./irisinstall_silent database_server odbc
  ```

- Installs in “normal” security mode with Superserver port 59992.

  ```
  sudo ISC_PACKAGE_INSTANCENAME="<instancename>"
   ISC_PACKAGE_INSTALLDIR="<installdir>"
   ISC_PACKAGE_USER_PASSWORD="<password>"
   ISC_PACKAGE_SUPERSERVER_PORT="59992"
   ISC_PACKAGE_INITIAL_SECURITY="Normal"
   ./irisinstall_silent [<pkg> ...]
  ```

- Installs all modules; specifies the user and group who own the instance; configures the Web Gateway to work with an existing instance of Apache on the same host (installs Web Gateway libraries in `/opt/gateway` and adds Web Gateway configuration information to `httpd.conf`). Note that this configuration is appropriate only for a development instance, not for a production installation.

  ```
  sudo ISC_PACKAGE_INSTANCENAME="<instancename>"
   ISC_PACKAGE_INSTALLDIR="<installdir>"
   ISC_PACKAGE_USER_PASSWORD="<password>"
   ISC_PACKAGE_INITIAL_SECURITY="Normal"
   ISC_PACKAGE_MGRUSER="admin1"
   ISC_PACKAGE_MGRGROUP="admin"
   ISC_PACKAGE_WEB_CONFIGURE="Y"
   ISC_PACKAGE_WEB_SERVERTYPE="Apache"
   ./irisinstall_silent [<pkg> ...]
  ```

<a id="GIUNIX_unattended_execute"></a>

### 8.6 Step 6: Execute Command

*Default:*

- Execute the command you created in the above steps.
- Proceed to [Post-Installation](#GIUNIX_post).

<a id="GIUNIX_post"></a>

## 9 UNIX®, Linux, and macOS Post-Installation

This page details the post-installation steps for installations on UNIX®, Linux, and macOS.

- [UNIX®, Linux, and macOS Pre-Installation.](#GIUNIX_pre)
- Successfully performed an [attended](#GIUNIX_install) or [unattended](#GIUNIX_unattended) installation.

<a id="GIUNIX_post_tasks"></a>

### 9.1 Post-Installation Tasks

**Get Started**

- [Start the instance](GIEUNIX.md#GIEUNIX_start).
- [Install a development environment](GIEUNIX.md#GIEUNIX_develop).

**Healthcare Setup**

- [Change the HS_Services password](GIEMISC.md#GIEMISC_healthcare_hsservices).
- [Create a Foundation namespace](AFNS.md).
- After creating a Foundation namespace, [import the SDA3 schema](AFNS_sda3.md) if you are using SDA3 or SDA3 transformations.

**Web Server Setup**

- If you did not configure your web server automatically during the installation process, you will need to [connect it manually](GCGI.md#GCGI_pws_manual).
- If your web server is using a port number other than 80, you will need to change the CPF [WebServerPort](RACS.md#RACS_WebServerPort) and [WebServerURLPrefix](RACS.md#RACS_WebServerURLPrefix) parameters to your web server’s port number in order to connect with your IDE.
- In order for your web server to implement any configuration changes, you should restart your web server after the installation finishes.

**Advanced Setup**

- If you will be performing memory intensive activities, [allocate system memory](GSA.md#GSA_config_system_startup) accordingly.
- Review details on how your instance [interacts with third-party software](GSA.md#GSA_thirdparty).
- Migrate data from a different database to your newly installed instance.

**Special Considerations**

- If you are running multiple instances, review [Configuring Multiple Instances](GIEMISC.md#GIEMISC_multiple).
- [Change the language](GIEMISC.md#GIEMISC_changelang).
- If your system requires a large number of processes or telnet logins, review [Adjustments for Large Number of Concurrent Processes on macOS](GIEUNIX.md#GIEUNIX_mac_large).
