---
id: GISR
title: InterSystems Reports
product: Components
version: current
release: ""
doc_date: 2026-12-16
pages: 18
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GISR.pdf
source_url: "https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=GISR"
generated_by: pdf2md.py 1.0.0
---

# InterSystems Reports

## Contents

- [1 Introduction to InterSystems Reports](#1-introduction-to-intersystems-reports)
- [2 InterSystems Reports Designer](#2-intersystems-reports-designer)
  - [2.1 Designer Installation](#GISR_install_designer)
  - [2.2 Update the InterSystems Reports Designer License](#GISR_designer_license)
- [3 InterSystems Reports Server with InterSystems IRIS](#3-intersystems-reports-server-with-intersystems-iris)
  - [3.1 Set Up the InterSystems Reports Server](#GISR_server_setup)
    - [3.1.1 From an Installation Kit](#GISR_server_setup_install)
    - [3.1.2 As a Container](#GISR_server_setup_container)
    - [3.1.3 Upgrade the InterSystems Reports Server](#GISR_server_setup_upgrade)
    - [3.1.4 Update the InterSystems Reports Server License](#GISR_server_setup_license)
  - [3.2 Using the Management Portal](#GISR_useportal)
  - [3.3 Enabling Linked User Accounts](#GISR_linkeduseraccounts)

<a id="GISR_intro"></a>

## 1 Introduction to InterSystems Reports

InterSystems Reports is powered by Logi Report (formerly named JReport®), a product of insightsoftware® (formerly

Logi Analytics®). InterSystems Reports is supported by InterSystems IRIS® and InterSystems IRIS® for Health. It provides a robust modern reporting solution that includes:

- Embedded operational reporting which can be customized by both report developers and end users.
- Pixel-perfect formatting that lets you develop highly specific form grids or other special layout elements for invoices, documents, and forms.
- Banded layouts that provide structure for aggregated and detailed data.
- Exact positioning of headers, footers, aggregations, detailed data, images, and sub-reports.
- A variety of page report types.
- Large-scale dynamic report scheduling and distribution including export to PDF, XLS, HTML, XML, and other file formats, printing, and archiving for regulatory compliance.

InterSystems Reports consists of:

- A report designer, which provides Design and Preview Tabs that enable report developers to create and preview reports with live data.
- A report server which provides end users browser-based access to run, schedule, filter, and modify reports.

The basic workflow for InterSystems Reports has the following steps:

- The report developer uses InterSystems Reports designer to define and format the report. Data from InterSystems IRIS is available while developing the report.
- Once the report developer has completed the report they test it with InterSystems IRIS data and publish the report to the InterSystems Reports server.
- Once reports have been published to the server, business users log in to the server via a browser.
- From the server, users can:
  - Run, filter and modify reports.
  - Export to a variety of formats.
  - Schedule reports to be distributed via email or FTP.

The following illustration summarizes the process of report development. Report developers use the InterSystems Reports designer to define reports for end users. All source data from the InterSystems IRIS data platform are available to the report developer. Report system data, configuration of the report server and the report definitions, are also stored in InterSystems IRIS. The configuration does not have to be stored in the same InterSystems IRIS instance used as a report data source. When a report is complete, it is tested and published to the InterSystems Reports server.

> **Figure 1** — image omitted (see PDF page 6)

The next illustration shows use of published reports by a business user.

> **Figure 2** — image omitted (see PDF page 6)

The Reports Server and published reports can be embedded into an InterSystems application or solution.

> **Figure 3** — image omitted (see PDF page 6)

All configuration and management data for InterSystems Reports is stored in InterSystems IRIS if you use the setup scripting provided in the deployment kit.

[Logi Analytics documentation](https://docs-report.zendesk.com/hc/en-us/sections/35481859531277) provides detailed information on installing and using InterSystems Reports.

If you have questions about using InterSystems Reports, contact the [Worldwide Response Center](https://www.intersystems.com/support-learning/support/) (WRC).

<a id="GISR_designer"></a>

## 2 InterSystems Reports Designer

<a id="GISR_install_designer"></a>

### 2.1 Designer Installation

Use the following steps to install the InterSystems Reports designer.

1. Make sure the machine where you are installing InterSystems Reports Designer meets the Logi’s minimum [System Requirements](https://docs-report.zendesk.com/hc/en-us/articles/12480279409933-System-Requirements). Make sure a JDK supported by both Logi and InterSystems is installed somewhere on machine running the designer. See [Supported Java Technologies](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ISP_TECHNOLOGIES#ISP_ejb) for information on JDK supported by InterSystems IRIS, and [System Requirements](https://docs-report.zendesk.com/hc/en-us/articles/12480279409933-System-Requirements) for JDK supported by Logi. Make a note of the path to the JDK. You need this information when you select a JDK later in the installation.
2. Download the InterSystems Reports Designer installation kit from WRC Distributions page, using the information you received when you purchased InterSystems Reports.
3. Click the downloaded file, and follow the steps through the Install Wizard. If you are installing on a Windows machine, and see a message *Windows protected your PC*, click *More Info*, then *Run Anyway*. When prompted to enter User ID and License Key, provide the values you received when you purchased InterSystems Reports.

  Accept defaults for the Installation Set, unless you want to put the designer in a different path.

  To select the JDK, click **Browse** and browse to the path you noted in a previous step. Select the folder one level above `bin`.

  Click **install**.

4. Create your first catalog. A catalog is a group of related reports and their components. Each catalog is stored in its own folder on disk.
  a. Log on to the InterSystems Reports designer. If you see the Start page, click the **X** in the upper right corner to dismiss it. Click **File** > **New Catalog**.
  b. Enter a name and a new folder for your catalog. Each catalog should be in its own unique folder. Best practice is to give the folder the same name as the catalog.

    For Example:

    - **Name**: `WRCAnalytics.cat`
    - **Directory**: `C:\LogiReport\Designer\Demo\MyReports\WRCAnalytics`

Click **yes** to create the catalog.

5. Configure the JDBC connection.

  After creating a new catalog, the Catalog Manager should be open. Right-click **Data Source 1** and select **New JDBC** **Connection**, then **InterSystems IRIS**. Enter fields as follows:

  - Driver — Accept the default.
  - Server — Enter the DNS or IP of your InterSystems IRIS server.
  - Port — Enter the superserver port number.
  - Namespace — Enter the Namespace where the data is located.
  - User, Password — Enter a generic or system user that has access to the data.

Click the **Test Connection** button to confirm that the connection is functional. Click **OK**, then **Save Catalog**.

After you complete these steps, InterSystems Reports Designer is installed and ready to create reports. Useful data sources include Queries, Imported SQL, and Stored Procedures. You can consult the Tutorial included with the InterSystems Reports designer product and documented in: [Report Tutorial v25 Overview](https://docs-report.zendesk.com/hc/en-us/articles/12491477567757-Part-I-Report-Overview). Courses are also available from InterSystems Learning Services. Search the following web page for “InterSystems Reports”: [https://learning.intersystems.com/totara/coursecatalog/courses.php](https://learning.intersystems.com/totara/coursecatalog/courses.php).

<a id="GISR_designer_license"></a>

### 2.2 Update the InterSystems Reports Designer License

If you need to update the license for the InterSystems Reports Designer after the initial installation, Logi Analytics’ documentation provides instructions for doing so [using the command line](https://docs-report.zendesk.com/hc/en-us/articles/12480278822285-Updating-the-Designer-License-Key).

<a id="GISR_server"></a>

## 3 InterSystems Reports Server with InterSystems IRIS

The InterSystems Reports Server (powered by insightsoftware’s Report Server) collects data from the InterSystems IRIS®

or InterSystems IRIS® for Health instance where you store your data and presents it to the user endpoint in a format which you specify using the InterSystems Reports Designer. The InterSystems Reports Server keeps track of how your Reports Server is configured using a *system database*, which is maintained by an InterSystems IRIS or InterSystems IRIS for Health instance as well.

These three entities—the InterSystems Reports Server, the InterSystems IRIS data source, and the InterSystems IRIS system database instance—do not need to run on the same machine, as long as they can communicate with each other. InterSystems recommends that you configure a unique instance of InterSystems Reports Server for each data source. It is possible for the same instance of InterSystems IRIS to act as both the data source and the system database.

<a id="GISR_server_setup"></a>

### 3.1 Set Up the InterSystems Reports Server

InterSystems Reports Server can be deployed on-premises [from an installation kit](#GISR_server_setup_install) or [as a container](#GISR_server_setup_container).

If you want to upgrade your version of the InterSystems Reports Server, it is not necessary to perform the full deployment procedures as described below; refer to [Upgrade InterSystems Reports Server](#GISR_server_setup_upgrade) for instructions on the upgrade process.

<a id="GISR_server_setup_install"></a>

#### 3.1.1 From an Installation Kit

The procedure for setting up the InterSystems Reports server involves deploying the InterSystems Reports Server (supplied by Logi Analytics) and configuring an existing InterSystems IRIS instance to maintain the server’s system database.

Use the following steps to install and set up the latest version of the InterSystems Reports Server:

1. Make sure the machine where you are installing InterSystems Reports Server meets [Logi Report Server’s minimum system requirements](https://docs-report.zendesk.com/hc/en-us/articles/35498438376077-Report-Server-System-Requirements-Report-Server-v25). The machine which runs InterSystems Reports Server must use a version of the JDK that is supported by both InterSystems IRIS (see [Supported Java Technologies](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ISP_TECHNOLOGIES#ISP_ejb)) and Logi Report Server. Make a note of the path to the JDK. You will need this information when you select a JDK later in the installation.

> [!NOTE]
> Beginning with version 2024.1, JDK 11 is required to install InterSystems Reports Server.

2. Make sure that the instance of InterSystems IRIS which you have installed to maintain your server’s system database is reachable from the machine where you are installing InterSystems Reports Server. Make a note of the hostname or IP address for this instance, as well as the superserver port (you can find this in the About section of the [Management Portal](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GSA_using_portal)).
3. Download and unzip the InterSystems Reports Server installation kit from the WRC Distributions page, using the information you received when you purchased InterSystems Reports. On a Unix or macOS system, you can unzip the kit file using the command line by navigating to the directory where you downloaded the kit file and issuing the following command, replacing `<kitFilename>` with the filename:

  ```
  tar -xf <kitFilename>
  ```

  The kit should include the following files:

  - `intersystems-jdbc-<jdbcVersionNumber>.jar`
  - `intersystems-reports-<reportsVersionNumber>.jar`
  - `readme.txt`
  - `server.exe` (for Windows) or `server.bin` (for Unix/macOS)
  - `version.txt`

Where *<jdbcVersionNumber>* and *<reportsVersionNumber>* are version numbers for the components packaged within each `.jar` file.

4. From the command line, navigate to the directory containing the kit files.
5. For Unix and macOS systems, you must manually add execute permissions for both `.jar` files as well as the `server.bin` file before running the installer script. (On Windows, the necessary permissions should be added automatically.) To do so, issue the following command for each of the three files, replacing `<filename>` with the name of the file:

  ```
  chmod u+x <filename>
  ```

6. Run the installer script by executing the command appropriate to your operating system, as follows:

  ```bat
  java -cp .;./* com.intersystems.reports.Installer
  ```

**Unix or macOS**

  ```
  java -cp .:./* com.intersystems.reports.Installer
  ```

> [!NOTE]
> While InterSystems recommends that you use the installer script to install InterSystems Reports Server on Windows systems (as described in the preceding instructions), you can also install the application using the kit’s `server.exe` installation wizard in situations where using the script is not possible. However, the wizard configures InterSystems Reports Server to use the built-in system database which Logi Report Server uses by default, instead of your system database instance; you must manually configure InterSystems Reports Server to use a database on your system database instance after the wizard finishes. The following Developer Community article summarizes this procedure: [https://community.intersystems.com/post/intersystems-reportshow-store-server-system-databases-iris](https://community.intersystems.com/post/intersystems-reports-how-store-server-system-databases-iris)

  Although the wizard prompts you for the same information as the script does, the order of the prompts in the wizard differs from the order of the prompts in the script. The instructions which follow reflect the script’s order.

7. The installer script prompts you for the following information:
  a. The hostname or IP address for your InterSystems IRIS instance.
  b. The superserver port of your InterSystems IRIS instance.
  c. The InterSystems IRIS namespace to be used by this InterSystems Reports Server. Note each InterSystems Reports Server requires a separate namespace. If the given namespace does not exist, the script will create it.
  d. The unique name to assign to this InterSystems Reports Server (Logi Report Server Name).

> [!IMPORTANT]
> This server name must consist exclusively of alphanumeric characters; if the server name includes non-alphanumeric characters, the installer may fail to generate the InterSystems security roles necessary to authorize linked user access to the InterSystems Reports Server (as described in [Enabling Linked User Accounts](#GISR_linkeduseraccounts).)

  e. The computer hosting this InterSystems Reports Server (Logi Report Server Host).

    Note that InterSystems IRIS will use this address to access this Reports Server, so ensure it is reachable from the machine hosting the InterSystems IRIS instance. If the system database instance of InterSystems IRIS and the InterSystems Reports Server are being hosted on the same machine, do not use `localhost`. Instead, use 127.0.0.1 (the IP address) or the machine’s hostname

  f. The port the InterSystems Reports Server will use. This port must be available and between 1 and 65535.
  g. Enable Single Sign-On — controls whether InterSystems IRIS will be able to use single sign-on to access this InterSystems Reports Server from the Management Portal.
  h. System User — the pre-existing InterSystems IRIS user account which the installer should use to create or modify the namespace, server, and user for the InterSystems Reports Server. This user should have the appropriate privileges to make the necessary changes—for simplicity, provide a user with the `%All` role. The System User is not used after the installation process ends.
  i. Password for the System User specified in the last step.
  j. InterSystems IRIS user — the user that the InterSystems Reports Server will use to connect with the instance (Report User). If this user does not exist, the script will create it.
  k. Password for the Report User specified in the last step.

> [!NOTE]
> For versions of InterSystems Reports Server prior to 25.3, the password for the Report User could not include an equal sign character (`=`). Beginning with version 25.3, passwords containing this character are supported.

  l. The license user from the user/key pair you received when you purchased InterSystems Reports.

m. The license key from the user/key pair you received when you purchased InterSystems Reports.

> [!NOTE]
> The Terminal does not display input when you enter the license key. If your installation fails, confirm that you entered the license key correctly and try again, or try [installing using a manual configuration file](#GISR_server_setup_install_alt).

    If you need to update the license for the InterSystems Reports Server at any point after the initial installation, you can do so by following the [instructions provided in the Logi Report documentation](https://docs-report.zendesk.com/hc/en-us/articles/28891479066893-Updating-the-Server-License).

  n. The absolute path on this computer where you want to install the InterSystems Reports Server.
  o. The JDK path.

After you enter this information, the installer sets up the Reports Server and then uses a JDBC connection to connect to InterSystems IRIS and set up the report namespace and report user.

You should then see messages like the following:

```
================================================================================
                      InterSystems Reports Installation
================================================================================
Loaded configuration from C:\iscreports-sample\config.properties
Performing IRIS setup...
Waiting for JDBC connection to setup users and namespaces (as necessary)...
Successfully connected to jdbc:IRIS://127.0.0.1:1972/%SYS.
Successfully saved Report Server definition "reportserver"
Using pre-existing report namespace "REPORTS".
Created report user "REPORT".
Successfully connected to jdbc:IRIS://127.0.0.1:1972/REPORTS.
Granted %DB_OBJECT_DEFINITION to REPORT
Installing Logi Report Server (this may take a few minutes)...
Configuring single sign on from IRIS to Logi Report server...
================================================================================
              InterSystems Reports Installation was successful.
================================================================================
```

<a id="GISR_server_setup_install_alt"></a>

**3.1.1.1 Alternative: Perform Manual Configuration and Installation**

Instead of installing as described [above](#GISR_server_setup_install), you can edit a configuration file and use that in the installation. The steps are as follows:

1. Follow steps 1–3 of the [basic installation procedure](#GISR_server_setup_install), making sure of prerequisites and obtaining the kit.
2. Within the same directory as the rest of the installation kit, create a `config.properties` file with the relevant information. The following sample demonstrates the fields that need to be populated:

  ```
  IRIS.Host=127.0.0.1
  IRIS.SSPort=1972
  IRIS.ReportNamespace=REPORTS
  LOGI.ServerName=reportserver
  LOGI.Host=127.0.0.1
  LOGI.Port=8888
  LOGI.EnableSSO=true
  IRIS.SystemUser=_system
  IRIS.SystemPassword=SYS
  IRIS.ReportUser=REPORT
  IRIS.ReportPassword=SYS
  LOGI.LicenseUser=Intersystems
  LOGI.LicenseKey=999999999999999999999999999999999999999999999999
  LOGI.InstallPath=C:\LogiReport\Server
  LOGI.JdkPath=C:\Program Files\Java\jdk-16.0.2
  ```

  Note:

  - *IRIS.Host* is the name of the server where the InterSystems IRIS instance is installed.
  - *IRIS.SSPort* is the superserver port for the InterSystems IRIS instance (you can find this in the About section of IRIS Management Portal).
  - *LOGI.InstallPath* is the path where the InterSystems Reports Server will be installed in your machine
  - *LOGI.JdkPath* is the path to the JDK on your machine (To find this for Windows, type `echo %JAVA_HOME%` at a command prompt. To find this for Unix, type `which java` or `whereis java`.)

> [!IMPORTANT]
> As noted in the preceding section:

    - The value of `LOGI.ServerName` must contain only alphanumeric characters.
    - The value of `IRIS.SystemPassword` cannot include an equal sign character (`=`) if you are using a version of InterSystems Reports prior to 25.3.
3. Open a command window and change directory to the location where your InterSystems Reports installation kit is located.
4. Execute the command appropriate to your operating system, as follows:

  ```bat
  java -cp .;./* com.intersystems.reports.Installer --load config.properties
  ```

**Unix or macOS**

  ```
  java -cp .:./* com.intersystems.reports.Installer --load config.properties
  ```

<a id="GISR_server_setup_container"></a>

#### 3.1.2 As a Container

If you want to run your server from a [Docker](https://docs.docker.com/) container, use the Report Server container image that Logi Analytics provides through the Docker Hub: [https://hub.docker.com/r/logianalytics/logireport-server](https://hub.docker.com/r/logianalytics/logireport-server).

Logi Analytics provides the following instructions for deploying the Report Server container:

- Using and Upgrading Report Server on Docker: [https://docs-report.zendesk.com/hc/en-us/articles/28891673170573- Using-and-Upgrading-Report-Server-on-Docker](https://docs-report.zendesk.com/hc/en-us/articles/28891673170573-Using-and-Upgrading-Report-Server-on-Docker)
- Environment Variable Configuration for Docker: [https://docs-report.zendesk.com/hc/en-us/articles/44404893997709- Environment-Variable-Configuration-for-Docker](https://docs-report.zendesk.com/hc/en-us/articles/44404893997709-Environment-Variable-Configuration-for-Docker)

> [!IMPORTANT]
> The system database solution which this container image uses by default is sufficient for testing and evaluation purposes only. (see [https://docs-report.zendesk.com/hc/en-us/articles/28891532935565-ConfiguringServer-Databases-for-Server-Metadata](https://docs-report.zendesk.com/hc/en-us/articles/28891532935565-Configuring-Server-Databases-for-Server-Metadata)).

  For any other use case, InterSystems strongly recommends that you configure the container to use an InterSystems IRIS or InterSystems IRIS for Health instance to maintain the server’s system database. Read the following Developer Community article for a demonstration of how to do so: [https://community.intersystems.com/post/running-intersystems-reports-containers](https://community.intersystems.com/post/running-intersystems-reports-containers)

<a id="GISR_server_setup_upgrade"></a>

#### 3.1.3 Upgrade the InterSystems Reports Server

You can upgrade to the latest version of the InterSystems Reports Server by performing the following steps:

1. Download and unzip the installation kit for the latest version of the InterSystems Reports Server from the WRC Distributions page, using the information you received when you purchased InterSystems Reports. On a Unix or macOS system, you can unzip the kit file using the command line by navigating to the directory where you downloaded the kit file and issuing the following command, replacing `<kitFilename>` with the filename:

  ```
  tar -xf <kitFilename>
  ```

  The kit should include an executable file named `server.exe` (for Windows systems) or `server.bin` (for Unix and macOS systems).

2. Run the `server.exe` or `server.bin` file to launch the installer. Because this installer must overwrite some existing InterSystems Reports Server files, you must run the installer from a user account that holds the same permissions on the relevant files and directories as the user account which was used during the initial InterSystems Reports Server installation.
3. Respond to the prompts in the installer according to your system configuration, selecting **Next** as needed to advance to the next step. Note the following:
  a. You must provide your license user ID and license key again.
  b. When the installer gives you the option to **Install** or **Upgrade** the server, select **Upgrade**.
  c. When the installer gives you the option to **Upgrade** or **Overwrite**, select **Upgrade**.

<a id="GISR_server_setup_license"></a>

#### 3.1.4 Update the InterSystems Reports Server License

If you need to update the license for the InterSystems Reports Server at any point after the initial installation, Logi Analytics’ documentation provides instructions for doing so [using the Server Console](https://docs-report.zendesk.com/hc/en-us/articles/28891479066893-Updating-the-Server-License).

<a id="GISR_useportal"></a>

### 3.2 Using the Management Portal

You can use the **Management Portal** to create, view, and edit InterSystems IRIS Reports server configurations. The installation process creates a report server, which is listed on the **InterSystems Reports** page on the **Management Portal**. To find this page, select **System Administration** > **Configuration** > **InterSystems Reports**. The following screen shot shows the page with the initial report server. The server name listed here is the one you supplied to the install script as **Logi Report Server** **Name**.

> **Figure 4** — image omitted (see PDF page 16)

Selecting the **New Report Server** button opens the form shown below, which you can use to configure a new report server by entering the **Name**, **Host**, and **Port**, and using the **SSO Enabled** check box to determine whether single sign-on is enabled.

> **Figure 5** — image omitted (see PDF page 16)

Selecting a server in the list and using the **Edit** button opens the same form initialized with values from the selected server. You can modify the server configuration, or use the **Delete** button to remove it entirely. Selecting the **SSO Enabled** check box enables the Linked User Accounts feature, see [Enabling Linked User Accounts](#GISR_linkeduseraccounts).

> **Figure 6** — image omitted (see PDF page 17)

If Linked User Accounts has been enabled, you can access the Reports Server from the **Management Portal**. Select **System** **Administration** > **Configuration** > **InterSystems Reports** to navigate to the InterSystems Reports page, which lists existing Reports Servers. Select **Configure**.

> **Figure 7** — image omitted (see PDF page 17)

This action opens the **InterSystems Reports Configuration** page:

> **Figure 8** — image omitted (see PDF page 17)

Clicking on **Select** opens Logi Report, logged in as TestUser.

<a id="GISR_linkeduseraccounts"></a>

### 3.3 Enabling Linked User Accounts

> [!NOTE]
> InterSystems Reports does not support the use of the linked user account feature with the following versions of InterSystems IRIS data platform: 2022.3, 2023.1, 2023.2.

Linked user accounts is a feature that enables you to access the Reports Server directly from the InterSystems IRIS **Management Portal** without entering an additional Logi username and password. This functionality is achieved by linking a user account on the InterSystems IRIS server with a Logi user account. This linkage is made by assigning a role to the InterSystems IRIS user. The name of this role must follow a specific naming convention.

- The first part of the name is the name you supplied as the **Logi Report Server Name** during server installation.
- The second half of the name is the name of a Logi user.
- The two halves of the name are separated by an underscore character (_).

For example, if the **Logi Report Server Name** is IRISP284 and there is a Logi user named TestUser, a role having the following name can link an InterSystems IRIS user to TestUser on Logi Report:

**IRISP284_TestUser**

Logi users named **admin** and **guest** exist on Logi Report systems by default. When you enable linked user accounts on an InterSystems IRIS report server, that action creates roles to link InterSystems IRIS users to these Logi accounts. These roles are:

- *LogiServerConfigName*_admin
- *LogiServerConfigName*_guest

When the linked user accounts feature is disabled, these roles are not edited or deleted, but do not appear in the configure page. You can create additional roles for linking user accounts as you would create any other InterSystems IRIS roles, being careful to follow the naming convention.

Given a Logi server configuration name **IRISP284**, the following screen shot shows the default roles create by the installation script, and an additional role for Logi user TestUser created through the **Management Portal**.

> **Figure 9** — image omitted (see PDF page 18)

The ability of users to configure report servers is influenced by the privileges assigned to them. Users with %Admin_Secure have access to report server operations that indirectly manipulate roles, while users without that privilege do not. When creating a new report server, users without %Admin_Secure are unable to toggle linked user accounts. The form is presented to such users with the **SSO Enabled** check box disabled. If a new report server is created with **SSO Enabled** selected, the default roles are created automatically.

If these roles already exist, they are not overwritten or updated upon creation of the report server. The **admin** and **guest** roles, whether generated manually or automatically, and other roles of the form "<ReportServer.Name>_role" are updated automatically when you change the name of the report server. These roles are also deleted upon deletion of the report server.
