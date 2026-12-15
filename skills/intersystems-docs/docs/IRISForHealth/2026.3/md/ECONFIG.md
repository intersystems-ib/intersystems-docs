---
id: ECONFIG
title: Configuring Productions
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 74
source_pdf: PDF/pdfs.zip!pdfs/pdfs/ECONFIG.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=ECONFIG"
generated_by: pdf2md.py 1.0.0
---

# Configuring Productions

## Contents

- [1 Introduction to Configuration Tasks](#1-introduction-to-configuration-tasks)
  - [1.1 Background for System Administrators](#ECONFIG_intro_sysadmin)
  - [1.2 Introduction to Settings](#ECONFIG_intro_settings)
  - [1.3 Possible Configuration Tasks](#ECONFIG_intro_tasks)
  - [1.4 See Also](#ECONFIG_intro_seealso)
- [2 Introduction to the Production Configuration Page](#2-introduction-to-the-production-configuration-page)
  - [2.1 Displaying the Production Configuration Page](#ECONFIG_intro_ui)
  - [2.2 The Update Button](#ECONFIG_production_update_button)
  - [2.3 Filtering and Sorting the Display](#ECONFIG_production_display)
  - [2.4 Hiding or Showing the Settings Pane](#ECONFIG_production_display_hiding_settings)
  - [2.5 Accessing Management Options](#ECONFIG_intro_mgmt)
  - [2.6 See Also](#ECONFIG_configpage_seealso)
- [3 Creating a Production](#3-creating-a-production)
  - [3.1 Creating a Production](#ECONFIG_production_create)
  - [3.2 Opening a Production](#ECONFIG_production_open)
  - [3.3 Exporting a Production](#ECONFIG_production_export)
  - [3.4 Generating Production Documentation](#ECONFIG_production_documentation)
  - [3.5 Deleting a Production](#ECONFIG_production_delete)
  - [3.6 See Also](#ECONFIG_production_seealso)
- [4 Adding Business Hosts](#4-adding-business-hosts)
  - [4.1 Introduction](#ECONFIG_bushost_intro)
  - [4.2 Configuration Names](#ECONFIG_bushost_names)
  - [4.3 Adding a Business Host to a Production](#ECONFIG_bushost_adding)
  - [4.4 Adding a Business Service](#ECONFIG_bushost_adding_busserv)
  - [4.5 Adding a Business Process](#ECONFIG_bushost_adding_busproc)
  - [4.6 Adding a Business Operation](#ECONFIG_bushost_adding_busop)
  - [4.7 See Also](#ECONFIG_bushost_adding_seealso)
- [5 Modifying Business Hosts](#5-modifying-business-hosts)
  - [5.1 Selecting a Business Host](#ECONFIG_bushost_selecting)
  - [5.2 Enabling or Disabling a Business Host](#ECONFIG_bushost_enabling)
  - [5.3 Copying a Business Host](#ECONFIG_bushost_copy)
  - [5.4 Deleting a Business Host](#ECONFIG_bushost_delete)
  - [5.5 Viewing Connections](#ECONFIG_bushost_connections)
- [6 Configuring Settings](#6-configuring-settings)
  - [6.1 Configuring Settings](#ECONFIG_settings_config_intro)
  - [6.2 Saving a Setting as a System Default](#ECONFIG_settings_config_saveas_default)
  - [6.3 Color Coding](#ECONFIG_settings_config_color_coding)
  - [6.4 Getting Help for Settings](#ECONFIG_settings_config_help)
  - [6.5 See Also](#65-see-also)
- [7 Configuring Alerts](#7-configuring-alerts)
  - [7.1 About Alerts](#ECONFIG_alerts_overvew)
  - [7.2 Configuring an Alert Processor](#ECONFIG_alerts_alerttarget)
  - [7.3 Configuring Alerts on Errors](#ECONFIG_alerts_system_error)
  - [7.4 Configuring Alerts on Queue Buildups](#ECONFIG_alerts_system_queue)
  - [7.5 Other System Alerts](#ECONFIG_alerts_system_other)
  - [7.6 See Also](#ECONFIG_alerts_seealso)
- [8 Defining Reusable Items for Use in Settings](#8-defining-reusable-items-for-use-in-settings)
  - [8.1 Defining Business Partners](#ECONFIG_reusable_partners)
  - [8.2 Defining Credentials](#ECONFIG_reusable_credentials)
  - [8.3 Defining Schedule Specifications](#ECONFIG_reusable_schedule)
    - [8.3.1 Schedule Specifications](#ECONFIG_schedule_specifications)
    - [8.3.2 Examples](#ECONFIG_settings_sched_strings_ex)
    - [8.3.3 Scheduling and Daylight Saving Time](#ECONFIG_settings_sched_strings_dst)
    - [8.3.4 Intended Use and Limitations](#ECONFIG_settings_sched_strings_limits)
  - [8.4 See Also](#ECONFIG_reusable_seealso)
- [9 Defining Data Lookup Tables](#9-defining-data-lookup-tables)
  - [9.1 Editing a Lookup Table](#ECONFIG_other_lookup_tables)
  - [9.2 Lookup Table File Format](#ECONFIG_lookup_file_format)
  - [9.3 Importing Flat Files as Data Lookup Tables](#ECONFIG_other_lookup_tables_from_flat_file)
  - [9.4 See Also](#ECONFIG_lookup_seealso)
- [10 Defining System Default Settings](#10-defining-system-default-settings)
  - [10.1 Introduction to System Default Settings](#ECONFIG_other_default_settings_purpose)
  - [10.2 Settings That Can Act As System Overrides](#ECONFIG_other_default_settings_override)
  - [10.3 Displaying the System Default Settings](#ECONFIG_other_default_settings_accessing)
  - [10.4 Creating or Editing a System Default Setting](#ECONFIG_other_default_settings_editing)
  - [10.5 Using System Default Settings](#ECONFIG_other_default_settings_using)
  - [10.6 Using the Legacy System Default Settings Page](#ECONFIG_other_default_settings_legacyui)
  - [10.7 See Also](#ECONFIG_other_default_settings_seealso)
- [11 Defining Configuration Settings](#11-defining-configuration-settings)
  - [11.1 Configuring Settings in the Portal](#ECONFIG_sysconfig_displaying)
  - [11.2 Configuring Source Control Settings](#ECONFIG_other_source_control)
    - [11.2.1 Portal Pages Affected by Source Control](#ECONFIG_other_source_control_pages)
  - [11.3 See Also](#ECONFIG_sysconfi_seealso)
- [12 Configuring a Mirror Virtual IP as the Network Interface](#12-configuring-a-mirror-virtual-ip-as-the-network-interface)
- [Settings in All Productions](#ECONFIG_settings)
  - [Settings in All Productions](#ECONFIG_settings_prod)
  - [Settings in All Business Services](#ECONFIG_settings_busserv)
  - [Settings in All Business Processes](#ECONFIG_settings_busproc)
  - [Settings in All Business Operations](#ECONFIG_settings_busop)
  - [Pool Size and Actor Pool Size](#ECONFIG_PoolSize)
  - [Maintaining First-In First-Out (FIFO) Processing](#ECONFIG_maintfifo)
  - [Supersessions](#ECONFIG_supersessions)
  - [Time Stamp Specifications for Filenames](#ECONFIG_settings_time_stamp_spec)

<a id="ECONFIG_intro"></a>

## 1 Introduction to Configuration Tasks

Both developers and system administrators configure productions at various times. This page provides some background and an overview of the configuration tasks.

<a id="ECONFIG_intro_sysadmin"></a>

### 1.1 Background for System Administrators

A *production* is a specialized package of software and documentation that integrates multiple, potentially disparate software systems. A production includes elements that communicate with these external systems, as well as elements that perform processing that is internal to the production.

A production consists of a number of *business hosts* that communicate with each other (and with external systems). There are three distinct types of business host:

- A *business service* receives input from outside the production.
- A *business process* is responsible for communication and logic that is entirely within the production.
- A *business operation* usually sends output from the production. Business operations can also be used for communication and logic within a given production.

Within a production, all communication is carried out by means of request and response messages between the business hosts.

InterSystems IRIS® data platform permits only one production to be running in a given namespace at any given time.

A running production continues to run even when you close the Management Portal.

For additional background, see [Core Concepts](EMONITOR.md#EMONITOR_concepts).

<a id="ECONFIG_intro_settings"></a>

### 1.2 Introduction to Settings

A major part of configuration is the task of modifying settings. This section provides an introduction.

*Settings* are configurable values that control the behavior of a production. You can modify these while a production is running and the changes take effect immediately. Settings can affect a production in many ways. For example, a setting can specify:

- The TCP port on which a business service should listen
- How frequently to check for new input.
- The external data source name (DSN) to use.
- The TLS configuration to use when connecting to an external entity.
- How long to stay connected.
- And so on.

You can specify settings separately for the production and for each business host.

Some settings, such as **Actor Pool Size**, **Pool Size** and **Reply Code Actions**, should be decided as part of the production design and usually should not be changed later. Other settings are dependent on the environment, such as TCP/IP addresses or file paths. It is appropriate to modify these settings if the environment changes.

<a id="ECONFIG_intro_tasks"></a>

### 1.3 Possible Configuration Tasks

While you are creating a production, you will need to perform the following tasks:

- [Creating the production](#ECONFIG_production) as a starting place.
- [Adding business hosts](#ECONFIG_bushost_adding) to the production.
- Configuring settings of the [production](#ECONFIG_production) and of its [business hosts](#ECONFIG_bushost).

You might also perform some or all of the following tasks:

- [Defining reusable items for use in settings](#ECONFIG_reusable): business partners, credentials, and schedule specifications.
- Defining other options: [data lookup tables](#ECONFIG_other_lookup_tables), [system defaults](#ECONFIG_other_default_settings), and [source control settings](#ECONFIG_other_source_control).
- Creating dashboards to display business metrics.

If you are a system administrator, see [Creating and Configuring a Production](#ECONFIG_production), [Configuring Business Hosts](#ECONFIG_bushost), and [Defining Reusable Items for Use in Settings](#ECONFIG_reusable).

<a id="ECONFIG_intro_seealso"></a>

### 1.4 See Also

- [Introduction to the Production Configuration Page](#ECONFIG_configpage)

<a id="ECONFIG_configpage"></a>

## 2 Introduction to the Production Configuration Page

To create and configure interoperability [productions](#ECONFIG_intro), you use the Production Configuration page, introduced here.

> [!NOTE]
> For information on the legacy Production Configuration page, see [Introduction to the Legacy Production Configuration Page](ECONFIGOLD.md#ECONFIGOLD_configpage).

<a id="ECONFIG_intro_ui"></a>

### 2.1 Displaying the Production Configuration Page

To display the Production Configuration page:

1. Log in to the Management Portal.
2. Switch to the namespace you want to work in.

  If you are not already in an interoperability-enabled namespace, choose your working namespace from the available interoperability-enabled namespaces.

3. Click **Interoperability** > **Configure** > **Production**.
4. Click **Try the new UI**.

Within this new integrated application, the left upper area has buttons that enable you to open the new Production Configuration editor, the Rule Editor, and the Data Transformation Editor, as stacked panels in the same window. Below the buttons, the left area contains the following collapsible groups, to enable you to select items to view or work on:

- **Productions**, which lists all the productions in the current namespace. Only one can be selected at a time.
- **Production Items**, which lists all the business hosts in the currently selected production. This group includes additional subgroups: **Inbound Hosts** (for business services), **Process Hosts** (for business processes), and **Outbound Hosts** (for business operations).

  To search for production items by name, type a name or part of a name into the **Filter Items** box to filter these lists.

- **Rule Sets**, which lists all the rule sets in the current namespace.

  When you select a rule set, the application displays it within the [Rule Editor](EBUS.md#EBUS_editor).

- **Data Transformations**, which lists all the data transformations in the current namespace (both DTL transformations and custom transformations).

  When you select a DTL transformation, the application displays it within the [DTL Editor](EDTL.md#EDTL_editorintro). (Custom data transformations must be edited in an IDE.)

- **Business Process**, which lists all the business processes in the current namespace (both BPL business processes and custom business processes).

  When you select a BPL business process, the application displays it within the [BPL Editor](EBPL.md#EBPL_editorintro). (Custom business processes must be edited in an IDE.)

The new Production Configuration page provides major new features, including the following:

- Split panel view: While looking at a production, you can open other screens in a separate split panel.
- Enhanced filtering: The search box at the top of the Production Configuration page enables you to search across all items listed in the left area.
- Expandable routers: Routers can be expanded to view rules, transformations and connections inline.
- Reworked host connections: Direct and indirect connections are now rendered when a business host is selected, allowing you to see the full path a message can take.

<a id="ECONFIG_production_update_button"></a>

### 2.2 The Update Button

While you are developing new code and configuring the production, it sometimes happens that when you start the Management Portal, InterSystems IRIS detects a discrepancy between the production as defined in the code, and the status of the running production. Examples would be if:

- A specific business host experienced an error and has died (the most likely cause).
- You changed a configuration parameter for a business host in a running production, such that the host now needs to be restarted.
- You enabled or disabled an item in a production, and this action requires the production to be stopped and restarted.
- A production typically opens a Terminal window, but this window was closed by a user action while the production was still running.

When such discrepancies occur, the **Update** button appears on the **Production Configuration** page. If you click the button, InterSystems IRIS updates the production to resolve the discrepancy. If you prefer for the system to attempt to resolve the discrepancy automatically, you can add a business service based on the `Ens.ProductionMonitorService` class to the production. For more information, see [Using the Production Monitor Service](EMONITOR.md#EMONITOR_production_monitor_service).

<a id="ECONFIG_production_display"></a>

### 2.3 Filtering and Sorting the Display

To filter the business hosts in the production diagram, type a string into the filter box above the diagram:

> **Figure 1** — image omitted (see PDF page 8)

As you do so, the page displays a drop-down list of items that have names or categories matching the text you entered.

Another option is to click the Filter button at the right side of the filter box. This displays the following options

> **Figure 2** — image omitted (see PDF page 9)

<a id="ECONFIG_production_display_hiding_settings"></a>

### 2.4 Hiding or Showing the Settings Pane

Click the Settings icon on the right to hide or show the production or business host settings on the right side of the page.

<a id="ECONFIG_intro_mgmt"></a>

### 2.5 Accessing Management Options

The Settings window includes links that provide easy access to management options.

These management tabs are as follows:

- **Queue > Go to Queues**—Click to view a list of the queues related to this production or business host.
- **Log > Go to Event Log**—Click to view an abbreviated list of Event Log entries for this production or business host.
- **Messages > Go to Message Viewer**—Click to display the Message Viewer to see messages processed by this production or business host.
- **Jobs > Go to Jobs**—Click to view jobs related to this production or business host.

Each of these links opens in a new browser tab with more information; see [Managing Productions](EGMG.md).

<a id="ECONFIG_configpage_seealso"></a>

### 2.6 See Also

- [Introduction to Configuration Tasks](#ECONFIG_intro)
- [Creating a Production](#ECONFIG_production)
- [Managing Productions](EGMG.md)
- [Monitoring Productions](EMONITOR.md)

<a id="ECONFIG_production"></a>

## 3 Creating a Production

This page describes how to create, open, export, generate documentation for, and delete [productions](#ECONFIG_intro).

> [!NOTE]
> If a production is Suspended or Troubled, see [Correcting Production Problem States](EMONITOR.md#EMONITOR_production_problem_states).

For information on creating and opening productions in the legacy UI, see [Creating a Production (Legacy UI)](ECONFIGOLD.md#ECONFIGOLD_production).

<a id="ECONFIG_production_create"></a>

### 3.1 Creating a Production

To create a production:

1. [Display](#ECONFIG_intro_ui) the **Production Configuration** page.

2.

From the Add item   menu, click **Production**.

The system displays a dialog box.

3. Enter a **Package Name**, **Production Name**, and **Description**.
4. For **Production Type**, choose **Generic** or **HL7**.
5. Click **Create**.
6. Now you can [add business hosts](#ECONFIG_bushost) and [configure them](#ECONFIG_settings).

<a id="ECONFIG_production_open"></a>

### 3.2 Opening a Production

To open a production:

1. [Display](#ECONFIG_intro_ui) the **Production Configuration** page.
2. In the **Productions** list on the left, click the production you want to open.

<a id="ECONFIG_production_export"></a>

### 3.3 Exporting a Production

To export a production:

1. Select **Interoperability** > **List** > **Productions**.
2. Click the row for the production to export.
3. Click **Export**.
4. Select items to export.
5. Click **Export**.
6. Select whether you want to export the production to the server or to your local machine via the browser’s downloading capability.
7. If you are exporting to the server, enter a path and name of the export file. If you are downloading to your local machine via the browser, enter the name of the export file.
8. Click **OK**.

See [Deploying a Production](EGDV.md#EGDV_deploying) for details on exporting and deploying a production.

<a id="ECONFIG_production_documentation"></a>

### 3.4 Generating Production Documentation

To generate production documentation:

1. Select **Interoperability** > **List** > **Productions**.
2. Click the row for the production to export.
3. Click **Document**.

  This displays a dialog box.

4. Now you can do the following:
  - Click **View HTML** to display the online documentation you previously generated (if applicable).
  - Click **Generate HTML** to create new documentation for this production in HTML form.
  - Click **Generate PDF** to create new documentation for this production in PDF form.
  - Click **Cancel** to cancel the operation.

It may take a considerable amount of time to generate documentation for a large production; therefore, you may not want to generate new documentation if you have not made changes to the configuration of your production.

You can also generate documentation using the following methods in the `Ens.Config.Production` class:

- `CreateDocumentHTML()`—creates new documentation in HTML format.

  For example, to create documentation for Demo.Loan.FindRateProduction in HTML format:

  ```objectscript
   Set
  status=##class(Ens.Config.Production).CreateDocumentHTML("Demo.Loan.FindRateProduction",1,.URL,.ErrLog)
  ```

- `RemoveDocumentHTML()`—removes existing HTML-format documentation from the current namespace.
- `CreateDocumentPDF()`—creates new documentation as a PDF file.

  For example, to create documentation for Demo.Loan.FindRateProduction in PDF format, you can use the method in a statement similar to the following:

  ```objectscript
   Set
  status=##class(Ens.Config.Production).CreateDocumentPDF("Demo.Loan.FindRateProduction",1,"C:\Temp\Rate.pdf",.Log)
  ```

  The PDF format requires that you have a PDF renderer installed. It also requires Java.

<a id="ECONFIG_production_delete"></a>

### 3.5 Deleting a Production

To delete a production:

1. Navigate to the **Interoperability** > **List** > **Productions** page.
2. Click the production that you want to delete.
3. Click **Delete**.
4. Click **OK**.

<a id="ECONFIG_production_seealso"></a>

### 3.6 See Also

- [Introduction to the Production Configuration Page](#ECONFIG_configpage)
- [Adding Business Hosts](#ECONFIG_bushost_adding)
- [Modifying Business Hosts](#ECONFIG_bushostedit)
- [Configuring Settings](#ECONFIG_config_settings)
- [Configuring Alerts](#ECONFIG_alerts)
- [Deploying a Production](EGDV.md#EGDV_deploying)

<a id="ECONFIG_bushost"></a>

## 4 Adding Business Hosts

This topic describes how to add business hosts to a [production](#ECONFIG_intro).

For information on performing these tasks in the legacy UI, see [Modifying Business Hosts (Legacy UI)](ECONFIGOLD.md#ECONFIGOLD_bushost).

<a id="ECONFIG_bushost_intro"></a>

### 4.1 Introduction

A business host is any business service, business process, or business operation within a production. These are also referred to generically as *configuration items*.

A configuration item is always associated with a specific production. It may resemble or duplicate items in other productions. Each production is an entirely closed universe that does not use configuration items from other productions.

<a id="ECONFIG_bushost_names"></a>

### 4.2 Configuration Names

By default, the *name* of a configuration item is the name of its underlying host class. However, you can assign a different name, to describe the purpose of the item, for example.

For example, if you have a business service class that communicates with a specific type of server, and you use it to communicate with the same *type* of server in different enterprise *locations*, you must configure the business service with different settings to communicate with each enterprise location, even though the type of server is the same. Each different configuration of the business service must have a different name.

The following rules govern configuration names:

- The name must consist of at least one character.
- The name can contain letters, numbers, and any printable character except for the following:

  `| ; , : [ < > \ / & "`

- Neither the first nor the last character can be any of the following: `! $ .`
- The first character cannot be `_`
- The name (if is it one character long) cannot be `*`

> [!IMPORTANT]
> You cannot change the name of an existing configuration item. If you require a name change, you can [copy](#ECONFIG_bushost_copy) the item and [delete](#ECONFIG_bushost_delete) the original item.

<a id="ECONFIG_bushost_adding"></a>

### 4.3 Adding a Business Host to a Production

To add a business host to a production:

1. Identify (or create and compile) the appropriate business host class.
2. Display the [Production Configuration page](#ECONFIG_configpage) and open the production that you want to modify.

3.

From the Add item   menu, select one of the following:

- **Inbound Host** creates a new [business service](#ECONFIG_bushost_adding_busserv).
- **Process Host** creates a new [business process](#ECONFIG_bushost_adding_busproc).
- **Outbound Host** creates a new [business operation](#ECONFIG_bushost_adding_busop).
4. Continue as described in the following sections.

This process does not generate any new classes. It updates the production class.

<a id="ECONFIG_bushost_adding_busserv"></a>

### 4.4 Adding a Business Service

To add a business service to a production:

1. [Add a business host](#ECONFIG_bushost_adding), choosing the **Inbound Host** option.
2. For **Inbound Type** option, choose one of the following:
  - **General**—Use this to create a business service other than the following types.
  - **HL7**—Use this to create a business service for working with HL7 messages.
  - **X12**—Use this to create a business service for working with X12 messages.
  - **Business Metric**—Use this to create a business service for working with business metrics.
3. Then choose one of the following:
  - (General) **Inbound Class**—Choose an existing class.
  - (HL7) **Input Type**—Choose **TCP**, **File**, **FTP**, **HTTP**, or **SOAP**, depending on the form of input data.
  - (X12) **Input Type**—Choose **TCP**, **File**, **FTP**, or **SOAP**, depending on the form of input data.
4. **Name**—Specify a name; see [Configuration Names](#ECONFIG_bushost_names).
5. (HL7 and X12) Specify values for settings as provided in these reference sections:
  - [Settings for the TCP Inbound Adapter](ETCP.md#ETCP_settings_inbound)
  - [Settings for the File Inbound Adapter](EFIL.md#EFIL_settings_inbound)
  - [Settings for the FTP Inbound Adapter](EFTP.md#EFTP_settings_inbound)
  - [Settings for the HTTP Inbound Adapter](EHTTP.md#EHTTP_settings_inbound)
  - [Settings for the SOAP Inbound Adapter](ESOAP.md#ESOAP_settings_inbound)
6. (Business Metric) **Metric Class**—Select the business metric class to use.
7. (Business Metric) **Call Interval**—Specify how often the business metric will recalculate the values of its properties. The **Call Interval** is in seconds, starting from a minimum of 0.1 seconds. The default is 5 seconds.
8. **Display Category**—Specify a category name for use in sorting and organizing items within the production. Category names are case-sensitive, and space characters are allowed. To place an item in multiple categories, list them in the **Display Category** field separated by commas (with no spaces around these commas).
9. **Comment**—Specify an optional text description.

10. **Enable Now**—Optionally select this to immediately enable the item.

11. Click **Create**.

Also see [Settings in All Business Services](#ECONFIG_settings_busserv).

<a id="ECONFIG_bushost_adding_busproc"></a>

### 4.5 Adding a Business Process

To add a business process to a production:

1. [Add a business host](#ECONFIG_bushost_adding), choosing the **Process Host** option.
2. For **Process Type** option, choose one of the following:
  - **General**—Use this to create a business process other than the following types.
  - **HL7**—Use this to create a business process for working with HL7 messages.
  - **X12**—Use this to create a business process for working with X12 messages.
  - **Component**—Use this to create a business process as a component.
3. (General or Component) **Process Class**—Choose a base class from the list of valid business process classes. If the class you need does not appear on this list, create and compile the class and then return here to choose it.
4. **Name**—Specify a name; see [Configuration Names](#ECONFIG_bushost_names).
5. (HL7 or X12) Specify the following details:
  - **Auto-Create Rule**—Select this check box to create a rule definition name based on the business process class name. When this option is selected, you can use the **Rule or Package Name** field to specify a package name that will be added to the name of the rule created for the new router. If you do not specify a **New Rule Package** value, the production’s package is used. In most cases, the **Rule or Package Name** field is ignored if the **Routing Process** **Name** field begins with a package name. However, if the package specified by the **Routing Process Name** field is the system package name `Ens` or `Enslib`, a rule that is auto-created will have a different package name added to the beginning of the rule name. This additional package is determined by the contents of the **New Rule Package** field. If the package of the production or routing process is used instead of a specified value, the generated rule class name ends with 'RoutingRule'.
6. **Display Category**—Specify a category name for use in sorting and organizing items within the production. Category names are case-sensitive, and space characters are allowed. To place an item in multiple categories, list them in the **Display Category** field separated by commas (with no spaces around these commas).
7. **Comment**—Specify an optional text description.
8. **Enable Now**—Optionally select this to immediately enable the item.
9. Click **Create**.

Also see [Settings in All Business Processes](#ECONFIG_settings_busproc).

<a id="ECONFIG_bushost_adding_busop"></a>

### 4.6 Adding a Business Operation

To add a business operation to a production:

1. [Add a business host](#ECONFIG_bushost_adding), choosing the **Outbound Host** option.
2. For **Outbound Type** option, choose one of the following:
  - **General**—Use this to create a business operation other than the following types.
  - **HL7**—Use this to create a business operation for working with HL7 messages.
  - **X12**—Use this to create a business operation for working with X12 messages.
  - **Workflow**—Use this to create a business service for managing workflow.
3. Then choose one of the following:
  - (General or Workflow) **Outbound Class**—Choose an existing class.
  - (HL7) **Outbound Type**—Choose **TCP**, **File**, **FTP**, **HTTP**, or **SOAP**, depending on the form of input data.
  - (X12) **Outbound Type**—Choose **TCP**, **File**, **FTP**, or **SOAP**, depending on the form of input data.
4. **Name**—Specify a name; see [Configuration Names](#ECONFIG_bushost_names).
5. (HL7 and X12) Specify values for settings as provided in these reference sections:
  - [Settings for the TCP Outbound Adapter](ETCP.md#ETCP_settings_outbound)
  - [Settings for the File Outbound Adapter](EFIL.md#EFIL_settings_outbound)
  - [Settings for the FTP Outbound Adapter](EFTP.md#EFTP_settings_outbound)
  - [Settings for the HTTP Outbound Adapter](EHTTP.md#EHTTP_settings_outbound)
  - [Settings for the SOAP Outbound Adapter](ESOAP.md#ESOAP_settings_outbound)
6. **Display Category**—Specify a category name for use in sorting and organizing items within the production. Category names are case-sensitive, and space characters are allowed. To place an item in multiple categories, list them in the **Display Category** field separated by commas (with no spaces around these commas).
7. **Comment**—Specify an optional text description.
8. **Enable Now**—Optionally select this to immediately enable the item.
9. Click **Create**.

Also see [Settings in All Business Operations](#ECONFIG_settings_busop).

<a id="ECONFIG_bushost_adding_seealso"></a>

### 4.7 See Also

- [Introduction to the Production Configuration Page](#ECONFIG_configpage)
- [Creating a Production](#ECONFIG_production)
- [Modifying Business Hosts](#ECONFIG_bushostedit)
- [Configuring Settings](#ECONFIG_config_settings)
- [Configuring Alerts](#ECONFIG_alerts)
- [Deploying a Production](EGDV.md#EGDV_deploying)

<a id="ECONFIG_bushostedit"></a>

## 5 Modifying Business Hosts

This page describes how to modify business hosts.

For information on performing these tasks in the legacy UI, see [Modifying Business Hosts (Legacy UI)](ECONFIGOLD.md#ECONFIGOLD_bushostedit).

<a id="ECONFIG_bushost_selecting"></a>

### 5.1 Selecting a Business Host

To select a business host, click it within the production diagram.

If there are a large number of business hosts, you can do the following to find the business host and select it:

1. Expand the **Production Items** folder on the left.
2. Optionally type the name of the host (or part of the name) into the filter box and then press **Return**.
3. Click the name of the item in this area.

  This selects the item within the production diagram.

<a id="ECONFIG_bushost_enabling"></a>

### 5.2 Enabling or Disabling a Business Host

To enable or disable a business host:

1. [Select](#ECONFIG_bushost_selecting) the business host.

2.

From the Host Actions   menu, select **Enable** or **Disable**, as applicable.

Equivalently, select or clear the **Enabled** checkbox in the **Basic Settings** group. Then click **Save**.

<a id="ECONFIG_bushost_copy"></a>

### 5.3 Copying a Business Host

To create a copy of a business host within a given production:

1. [Select](#ECONFIG_bushost_selecting) the business host.

2.

From the Host Actions   menu, select **Duplicate**.

A dialog box prompts you to enter a configuration name.

3. Enter a unique name and click **Save**.

When first created, the copy has the same host class and settings as the original; only the name is different. Generally your next step is to configure the copy to make it unique. For example:

- If you have an incoming TCP *business service* that receives messages from a client application, and you want to receive messages from a similar application on a different application server, you can copy the first TCP service and configure the copy with the other server address.
- If you have a *business process* for one message routing interface, and you want a similar one but with alterations for another interface, you can copy the first routing process and configure the copy to route messages between different sets of business services and business operations.
- If you have an outgoing email *business operation* that alerts a user, but you want to alert another user at different times of day, you can copy the first outgoing email operation and configure the copy with the other email address.

The copy has no relationship to the original item; you can configure, enable, and disable each item independently.

> [!NOTE]
> The **Copy** command works only within the same production. You cannot copy a business host from one production to another.

<a id="ECONFIG_bushost_delete"></a>

### 5.4 Deleting a Business Host

To delete a business host:

1. [Select](#ECONFIG_bushost_selecting) the business host.

2.

From the Host Actions   menu, select **Delete**.

3. Click **OK** to confirm the deletion.

This action does not delete the business host class on which the business host is based.

<a id="ECONFIG_bushost_connections"></a>

### 5.5 Viewing Connections

When you [select](#ECONFIG_bushost_selecting) a business host, the production diagram displays lines that show the business hosts from which it receives messages (if any) and the business hosts to which it sends messages (if any). The following figure shows an example:

> **Figure 3** — image omitted (see PDF page 22)

To display only the business hosts that are connected to the currently selected business host, click Show Connected Hosts

Only  .

<a id="ECONFIG_config_settings"></a>

## 6 Configuring Settings

This topic describes how to configure settings for [productions](#ECONFIG_intro) and their business hosts.

For information on performing these tasks in the legacy UI, see [Configuring Settings (Legacy UI)](ECONFIGOLD.md#ECONFIGOLD_config_settings).

<a id="ECONFIG_settings_config_intro"></a>

### 6.1 Configuring Settings

To configure settings for a business host:

1. Display the [Production Configuration page](#ECONFIG_configpage) and open the production.
2. Click the business host.
3. Expand the Settings pane on the right.
4. Expand the **Properties** group.
5. Within that group, expand and collapse the groups as needed to see the settings.

  Note that this user interface displays setting names [differently](#ECONFIG_settings_config_color_coding), based on where the setting value comes from. Some are specified by the definitions of the classes, some are [system defaults](#ECONFIG_other_default_settings), and some are set specifically within this production.

6. Change values as needed. If a gear icon is displayed to the right of the setting, you have two options for changing the value:
  - Type or select a new value and click **Save**. This option is always available.
  - Click the gear icon to the right of the setting and select **Restore Class Reference**. This restores the value of this setting to the value given in the definition of the class on which this business host is based.

InterSystems IRIS® validates the values for settings. If you provide a string value for a setting that requires a numeric value, InterSystems IRIS does not apply that value.

Similarly, to configure settings for the production, first click the production name in the **Productions** list on the left. This step returns the focus to the production. Then continue as described in the previous steps.

In all cases, the changes are immediately saved and take effect immediately.

<a id="ECONFIG_settings_config_saveas_default"></a>

### 6.2 Saving a Setting as a System Default

If a gear icon is displayed to the right of a setting name, you can save the current setting value as the system default. To do so:

1. Click the gear icon to the right of the setting.
2. Select **Create Configuration Default** or **Update as New Default**.

  The system shows **Update as New Default** instead of **Create Configuration Default**, when there is already a default.

  This displays the **Default Settings** pane, which will open at the bottom of the page.

3. Make edits as described in [Defining System Default Settings](#ECONFIG_other_default_settings) and click **Save**.

  When you define a system default this way, the initial definition is completely specific to the item from which you started. In general, a system default is most useful if it applies to multiple business hosts or multiple productions. This means that you typically have to modify the initial definition to include wildcards so that it can apply to (for example) any business host using the same underlying class.

This change also updates the production so that now it is using the system default value for the setting. This changes how the setting is [displayed](#ECONFIG_settings_config_color_coding).

<a id="ECONFIG_settings_config_color_coding"></a>

### 6.3 Color Coding

The configuration page displays settings differently, based on how the setting values are specified:

| How Setting Name Is Displayed | Source of Setting Value |
| --- | --- |
| Black with no dots | Setting value comes from the production definition—the value you enter<br>and apply in the configuration page. |
| Green with three dots | Setting value comes from the class definition; it is the default value for<br>the property as defined in the class. |
| Blue with two dots | Setting value comes from the system defaults table. |

<a id="ECONFIG_settings_config_help"></a><a id="ECONFIG_config_settings_seealso"></a>

### 6.4 Getting Help for Settings

This page provides context-sensitive help. Click the setting name to display the help text in a separate pop-up window.

### 6.5 See Also

- [Modifying Business Hosts](#ECONFIG_bushostedit)
- [Defining System Default Settings](#ECONFIG_other_default_settings)
- [Understanding the Color Coding for Settings](#ECONFIG_settings_config_color_coding)
- [Settings in All Productions](#ECONFIG_settings)

<a id="ECONFIG_alerts"></a>

## 7 Configuring Alerts

This topic describes how to configure a [production](#ECONFIG_intro) to alert users about important events, such as events that require user intervention.

<a id="ECONFIG_alerts_overvew"></a>

### 7.1 About Alerts

An *alert* sends notifications to applicable users while a production is running, in the event that an alert event occurs. The intention is to alert a system administrator or service technician to the presence of a problem. Alerts may be delivered via email or other mechanism.

The alert mechanism works as follows:

- As part of the development process:
  - Within business host classes for the production, the developers include code that generates alerts when applicable.

    For information, see [Generating Alerts](EGDV.md#EGDV_prog_alerts_defining).

  - The developers define an additional business host class called an *alert processor* (also called an *alert target*). The alert processor contains the logic to contact each user in the most appropriate way.

    The developers might also develop business operations for the alert processor to call.

    For information, see [Defining Alert Processors](EGDV.md#EGDV_alerts).

- You configure the production to include the alert processor, along with any business services that it requires. For details, see the [next section](#ECONFIG_alerts_alerttarget).

All alerts *also* write messages to the [Event Log](EMONITOR.md#EMONITOR_event_log), with the type Alert.

<a id="ECONFIG_alerts_alerttarget"></a>

### 7.2 Configuring an Alert Processor

Each time any alert is sent, the alert text is added to the Event Log. This mechanism might be too passive for the most urgent messages. If you want the production to also actively seek the user, you must define and configure a business host that has the ability to contact a user device. This business host is known as an *alert processor* or an *alert target*.

To add the alert processor to the production:

1. Add the business host class to the production. This class is a business operation or business process class, depending on its implementation.
2. For the configuration name, specify `Ens.Alert`
3. If the alert processor has settings such as email addresses and telephone numbers, configure those.
4. Add any business services that the alert processor calls.

> [!NOTE]
> Any production can include no more than one alert processor.

<a id="ECONFIG_alerts_system_error"></a>

### 7.3 Configuring Alerts on Errors

A production can send alerts automatically whenever a business host encounters an error condition. The [Alert On Error](#ECONFIG_AlertOnError) setting controls this behavior. If [Alert On Error](#ECONFIG_AlertOnError) is True, then whenever the business host encounters an error, InterSystems IRIS triggers an alert.

Note that business hosts provide an optional grace period that enables the business host to retry before triggering the alert. Depending on the kind of business host, this grace period is specified by the setting [Alert Grace Period](#ECONFIG_AlertGracePeriod) or [Alert Retry Grace Period](#ECONFIG_AlertRetryGracePeriod).

<a id="ECONFIG_alerts_system_queue"></a>

### 7.4 Configuring Alerts on Queue Buildups

A production can send alerts when a business host’s queue has too many messages or has messages that have waited too long. To enable these alerts, specify the following settings with nonzero values:

- [Queue Count Alert](#ECONFIG_QueueCountAlert)—When the number of items in the queue exceeds this threshold, an alert is triggered. This alert has the prefix `QueueCountAlert:` (not localized). This alert is useful in situations where large queues are building up.
- [Queue Wait Alert](#ECONFIG_QueueWaitAlert)—Length of time that a message can wait in the queue or be the active message before an alert is triggered. This alert has the prefix `QueueWaitAlert:` (not localized). This alert is useful in situations where a queue is not processing messages.

<a id="ECONFIG_alerts_system_other"></a>

### 7.5 Other System Alerts

A production generates alerts on other occasions, including the following:

- When a job is marked as dead.

  This alert is prefixed with the non-localized text: `DeadJobAlert:` for simplified routing and handling.

- When a business host is marked as inactive, according to its [Inactivity Timeout](#ECONFIG_InactivityTimeout) setting.
- When a business operation suspends its current message.

<a id="ECONFIG_alerts_seealso"></a>

### 7.6 See Also

- [Generating Alerts](EGDV.md#EGDV_prog_alerts_defining)
- [Defining Alert Processors](EGDV.md#EGDV_alerts)
- [Event Log](EMONITOR.md#EMONITOR_event_log)

<a id="ECONFIG_reusable"></a>

## 8 Defining Reusable Items for Use in Settings

This topic describes how to define certain reusable items for use as values of [settings](#ECONFIG_config_settings) in a [production](#ECONFIG_intro).

You might also need to define TLS configurations. For information, see InterSystems TLS Guide.

Also see [Defining System Default Settings](#ECONFIG_other_default_settings).

<a id="ECONFIG_reusable_partners"></a>

### 8.1 Defining Business Partners

InterSystems IRIS® data platform provides a way to add additional information to a production to help with the management of a production. A business partner profile is information about an organization or application connected to your InterSystems IRIS system. For each business partner, you can provide information such as the partner name, notes, primary and alternative contacts, and contact details. Defining a profile has no effect on the behavior or running of the production. It simply gives you a means to store more information.

For example, suppose your production talks to ABC Hospital and XYZ Hospital. You can enter profiles for both of these along with contact information. When you configure items that talk to these organizations, you can specify the defined **Partner Name** for each business host.

The **Interoperability** > **Configure** > **Business Partners** page allows you to view and edit profiles to store information about your business partners for use in your productions.

The page lists any Business Partner Profiles you have already defined and allows you to enter a new profile or edit an existing one in the right pane of the page.

Enter the required unique **Partner Name** and optional **Description** and then the following information for a **Primary Contact** and **Alternate Contact**:

- **Name**
- **Title**
- **Email address**
- **Phone Number**
- **Mobile Phone Number**
- **Notes**

Click **Save** to store this information in the current namespace. When you are configuring productions, this names appears in the **Business Partner** configuration setting list, which you can choose to use in your production enabling you to categorize business host items in your production by business partner.

To delete a specific business partner profile, select it from the list so it appears in the right pane and then click **Remove**.

<a id="ECONFIG_reusable_credentials"></a>

### 8.2 Defining Credentials

Some remote systems require a username and password to log in to that system. A username-password pair is a login credential. InterSystems IRIS permits you to store login credentials in a centralized, secure table for use by productions; these are known as *production credentials*. Only users with appropriate access to the Management Portal can view and edit this table.

The **Interoperability** > **Configure** > **Credentials** page displays the Credentials table for the current namespace.

Each entry in the Credentials table has an **ID** which you use as the value of the **Credentials** setting when configuring business services or business operations for the production. Adding an entry to the Credentials table for a production consists of assigning an **ID** to a username-password pair. You can also store an informational business partner name with the credential.

The **Credentials** page displays a list of defined credentials associated with the current namespace. Each row in the table has the following columns:

- **ID**—Unique string that identifies this username-password pair; the name you use in the **Credentials** setting when configuring a business service or business operation to establish a remote connection.
- **User name**—Username with which to log on to the remote system.
- **Password**—Password corresponding to the logon username.
- **Business Partner** (*Optional*)—Name of the [business partner](#ECONFIG_reusable_partners) profile associated with this item.

  When editing, you can choose a profile from the list and view its details by clicking the magnifying glass. You can also create or edit a profile by clicking the **Business Partners Configuration Page** link.

When you select a Credential row, the right pane displays the current settings. If you do not select a row, the right pane shows empty fields for you to create a new credential. Enter values in the fields as outlined in the table description. You have the choice of two actions to perform in the **Credentials Viewer**:

- Click **Save** to store the updated or new values as a credential and display it in the table.

  If you choose to edit a row and change the ID, when you click **Save**, you must verify that you want to rename the credential.

- Click **Remove** to delete the selected credential.

> [!CAUTION]
> You cannot undo the **Remove** operation.

<a id="ECONFIG_reusable_schedule"></a>

### 8.3 Defining Schedule Specifications

The default scheduling for business hosts is for them to run whenever the production is running. However, a finer control is possible. Not only can you enable and disable business hosts, but the **Interoperability** > **Configure** > **Production** page also provides a **Schedule** setting for each business host. This is an optional command string that schedules the item to be stopped and started at specific times and on specific days of the week, month, or year. When it is time to start, if the item is enabled, the scheduler starts it; when it is time to stop, if the item is running, the scheduler stops it.

The **Interoperability** > **Configure** > **Schedule Specs** page aids you in creating a string to use in this configuration setting. Once you create a schedule string and give it a name, you can use this string as a value for the [Schedule](#ECONFIG_Schedule) configuration setting.

<a id="ECONFIG_schedule_specifications"></a>

#### 8.3.1 Schedule Specifications

The **Schedule** string is a comma-separated list of event specifications. Each event specification has the following format:

*action*`:`*YYYY*`-`*MM*`-`*DD*`T`*hh*`:`*mm*`:`*ss*

Where each item in the event specification, from left to right, has the described values:

| Item | Possible Values |
| --- | --- |
| action | START or STOP indicates the desired action |
| : | Required separator |
| YYYY-MM-DD | Either:<br>• YYYY is the year as 4 numerals<br>• MM is the month as 2 numerals<br>• DD is the day of the month as 2 numerals<br>• Any of these fields may be the single character * (asterisk) indicating all years,<br>all months, or all days<br>Or:<br>• YYYY is the word WEEK<br>• MM is the specific occurrence of the day of the week (indicated by DD) in the<br>month (01 = first occurrence of the specific day of the week in the month, 02 =<br>second occurrence in the month, etc.)<br>• DD is a specific day of the week (00 = Sunday, 01 = Monday, etc.)<br>• MM may be * for all occurrences and DD may be * for all days<br>Once a field is specified as *, all fields to the left of it are also assumed to be *.Thus,<br>if the DD value is *, the MM value is treated as * even if it has a specific numeric<br>value. Similarly, if MM is *, YYYY is treated as *. |
| T | Required separator |
| hh:mm:ss | Hour, minute, and second |
| , | Use the comma separator only if there is another event specification after the current<br>one. Do not use it at the end of the Schedule string. |

If you set a schedule specification to be deployable, then the specification can be included when you export the production. When you are exporting the production, select **Deployable Settings** and select the `Ens.Util.Schedule` setting.

See `Ens.ScheduleHandler` for more information.

The following sections provide [examples](#ECONFIG_settings_sched_strings_ex), details on [Daylight Saving Time](#ECONFIG_settings_sched_strings_dst) considerations, and the [intended use and limitations](#ECONFIG_settings_sched_strings_limits) of the setting.

<a id="ECONFIG_settings_sched_strings_ex"></a>

#### 8.3.2 Examples

If your schedule contains recurring events, the **Schedule** setting requires both START and STOP actions. If your schedule setting is an absolute one time event, then you need only use the appropriate single START or STOP action. In most cases, **Schedule** strings should contain both a START and a STOP action.

Some examples of **Schedule** strings follow:

- Start the business host every day at 8 a.m. and stop it every day at 5 p.m.

  ```
  START:*-*-*T08:00:00,STOP:*-*-*T17:00:00
  ```

- Stop every year on January 2 at 7 a.m. and start again on January 3 at 7 a.m.

  ```
  STOP:*-01–02T07:00:00,START:*-01-03T07:00:00
  ```

- Start every month on the second day of the month at 8 a.m. and stop every month on the tenth day of the month at 8:30 p.m.

  ```
  START:*-*-02T08:00:00,STOP:*-*-10T20:30:00
  ```

- Stop every Sunday at 10 a.m. and start every Monday at 8:30 a.m.

  ```
  STOP:WEEK-*-00T10:00:00,START:WEEK-*-01T08:30:00
  ```

- Start every third Tuesday at 9 a.m. and stop every third Friday at 4 p.m.

  ```
  START:WEEK-03-02T09:00:00,STOP:WEEK-03-05T16:00:00
  ```

- Stop on December 31, 2010 just before midnight.

  ```
  STOP:2010-12-31T23:59:59
  ```

- Start on January 3, 2011 at 6:45 a.m.

  ```
  START:2011-01-03T06:45:00
  ```

- The following two strings are equivalent: Start every day at 2 a.m.

  ```
  START:*-*-*T02:00:00
  START:WEEK-*-*T02:00:00
  ```

<a id="ECONFIG_settings_sched_strings_dst"></a>

#### 8.3.3 Scheduling and Daylight Saving Time

When daylight saving time (DST) begins, clocks skip an hour that day, usually from 2:00 a.m. to 3:00 a.m. Any item you have scheduled that falls into that nonexisting hour takes place at the beginning (which is also the end) of that hour. For example, on the day DST begins, an event scheduled to take place at 2:15 a.m. takes place at 2:00 a.m. (which is also 3:00 a.m.).

When DST ends, an hour of the day repeats, usually from 1:00 a.m. to 2:00 a.m. Any item you have scheduled that falls in that repeated hour takes place only once. Whether the event takes place on the first occurrence of the scheduled time or the second occurrence in the repeated hour depends on the operating system, but it only takes place once. For example, on a Windows system on the day DST ends, an event scheduled to take place at 1:15 a.m. takes place at the second occurrence of 1:15 a.m.

<a id="ECONFIG_settings_sched_strings_limits"></a>

#### 8.3.4 Intended Use and Limitations

The **Schedule** setting starts and stops production business hosts according to a schedule; it is not a task scheduler. The schedule string defines a square wave in time declaring during what time intervals the item *should* be running, in between which it should be not be running. InterSystems IRIS cannot prevent scheduled transitions from being interrupted or superseded by other production events.

The scheduler wakes up periodically (it sets its own alarm clock for when any scheduled item next expects a transition) and attempts to start or stop any items that are not currently in the expected state according to their schedule strings. It runs the `UpdateProduction()` method of the `Ens.ScheduleHandler` class and checks what event it needs to schedule next.

There are two general classes of things that can prevent transitions from taking place as the schedule string indicates:

- The scheduler might be unable to cause the intended state change; that is, the `UpdateProduction()` method fails to affect the relevant items.

  For example, an item could be in a Read timeout or some other busy state that lasts longer than the Update timeout. Another example is a business host the scheduler starts cannot be stopped by the scheduler if the item is in the middle of a synchronous call. The business host must wait for a response to the call before the scheduler stops it.

- The scheduler might not be able to wake up at the intended time. Examples of conditions that could cause this: the CPU is busy, a queue builds up of the alarm clock messages for the scheduler, the scheduler is itself disabled or crashed, the production is down, etc. The scheduler is not guaranteed to wake up during any particular interval, and when it does wake up it only looks at the intended state for the current moment, not at any history of when it *should have* woken up.

Use of the schedule setting is not intended or designed as an event signaling device. It is intended to accommodate planned outages and scheduled intervals of activity or inactivity. If you have events that you must trigger at a particular time or as soon as possible thereafter, InterSystems IRIS provides better alternatives:

- You can configure your business service to use an inbound adapter with the implemented `OnTask()` method where you call the business service. InterSystems IRIS provides classes for many types of inbound adapters. See `Ens.InboundAdapter` and the books in the Application Development: Using Adapters and Gateways in Productions set for details.
- If you do not want to use an adapter, you can call the business service programmatically and schedule it to run using the **System Operations** > **Task Manager** page in the Management Portal. This gives you finer control in situations such as the system being down at 1:00 a.m.

  The recommended approach is to configure the business service with **Pool Size** = 0 and then use the Task Manager to launch a task that calls `CreateBusinessService()` on it and invokes `ProcessInput()` on the resulting service instance object. The advantage of calling a business service this way is that you call it at the time you want and it runs only once. If InterSystems IRIS happens to be down at that time, your task can register an error. See the following sections for details:

  - Using the Task Manager
  - [Invoking a Business Service Directly](EGDV.md#EGDV_busservice_invoke)

<a id="ECONFIG_reusable_seealso"></a>

### 8.4 See Also

- [Defining System Default Settings](#ECONFIG_other_default_settings)

<a id="ECONFIG_lookup_tables"></a>

## 9 Defining Data Lookup Tables

This page describes how to define data lookup tables to support the `Lookup()` and `Exists()` utility functions.

<a id="ECONFIG_other_lookup_tables"></a>

### 9.1 Editing a Lookup Table

The Lookup Tables portal page allows you to create and configure data tables to support the `Lookup()` and `Exists()` utility functions. The `Lookup()` utility function is provided so that you can easily perform a table lookup from a business rule or DTL data transformation. To avoid possible complications when exporting a lookup table, it is recommended that you avoid using special characters when naming the lookup table. As an exception, it is safe to use periods (`.`) in the name.

The `Lookup()` function works only after you have created a lookup table and have populated it with data. You can do this selecting **Interoperability**, **Configure**, and **Data Lookup Tables**. If you click **Open**, a dialog box lists the lookup tables that are defined in the namespace. Select a lookup table and InterSystems IRIS® displays the following form:

> **Figure 4** — image omitted (see PDF page 39)

To edit entries in a lookup table, you can:

- Delete an entry by selecting the red X icon. The entry is deleted when you save the table. Until you have saved the table, you can restore the entry by selecting the green + icon that is displayed to the left of the entry.
- Update an entry by entering the same key as the entry and a new value in the form on the right and then selecting **Apply**. After you update the value, the original value is displayed in the **Original Value** column until you save the lookup table. Selecting an existing entry populates the form on the right with the entry’s current values.
- Add a new entry by entering a new key and its value in the form on the right and selecting **Apply**.
- Undo the previous action by selecting the curved arrow in the menu bar.

> [!NOTE]
> Selecting an entry has only one effect: initializing the values in the form on the right. Selecting **Apply** acts on the entry specified in the **Key** field not on the selected entry. If the key field matches an existing entry, that entry is updated. If the key field does not match an existing entry, then a new entry is added. Selecting the green + icon on the menu bar or selecting **Discard** clears the form but does not have any other effect.

You can take an action by selecting one of the following buttons:

- **New**—Displays a form so that you can name the lookup table and then displays the empty table. Add entries to the table by entering in key and value pairs and selecting **Apply** for each pair. You must select **Save** to make the lookup table permanent.
- **Open**—Displays the lookup tables defined in the current namespace and allows you to select one.
- **Save**—Saves the current lookup table with any edits that you have applied. Clears the **Original Value** column and removes deleted records.
- **Save As**—Saves the current table entries to a new table. Specify the new table name and select **OK**. Clears the **Original** **Value** column and removes deleted records.
- **Delete**—Deletes the current table. If you have made any edits to the table since opening it, InterSystems IRIS asks if you want to leave the page. To delete the table, select **Leave Page**. If you select **Stay on Page**, InterSystems IRIS treats the current table as if it were a new table.
- There are two ways to import lookup tables: **Import Legacy** and **Import** . An important difference between them is that when you are importing a lookup table with the same name as an existing lookup table, **Import Legacy** merges the existing table with the data from the file and **Import**  replaces the existing lookup table with the data from the file.
  - **Import Legacy**—Imports the lookup tables defined in the file. If an imported lookup table has the same name as an existing table, the values are merged. If a key is defined in the file, it overwrites any existing value of that key in the lookup table.
  - **Import**—Adds new lookup tables that are defined in an XML file. If any of the new tables have the same name as an existing table, the new table replaces the old one. Select **Browse** to specify an XML file, then select **Open**. The form displays the LookUp Table (LUT) document or documents defined in the file. You can select all of the lookup tables or some of the lookup tables listed, then select **Import** to import the lookup table(s). The **Import** button can only import the new file format (see following note).

> [!NOTE]
> There are two lookup table file formats: a new format and the legacy format. The new format contains additional XML Document tags. **Import Legacy** can handle both the new and the legacy format, but **Import** can only handle the new format. The new format is generated by the **Export** portal button. The old format is exported by the `Ens.Util.LookupTable.%Export()` method. See [Lookup Table File Format](#ECONFIG_lookup_file_format) for a description of the lookup table file formats.

- **Export**—Exports the current table to an XML file. Although you can specify the name of the file, the lookup table exported has the same name as the current lookup table and does not use the file name. You can export only using the current XML format; you cannot export the legacy XML format with this release.

  If you used special characters when naming the lookup table, you may encounter issues when exporting the table. As a workaround, you can export the entire `^Ens.LookupTable` global rather than an individual table. For details, see Exporting Globals. Alternatively, if you have the `%Development_Export:USE` privilege, you can export the global subscript that corresponds to the name of a lookup table. For example, to export the lookup table `My/Lookup/Table`, call:

  ```objectscript
   set st = $SYSTEM.OBJ.Export("Ens.LookupTable(""My.Lookup.Table"").GBL","filename.xml")
  ```

> [!CAUTION]
> You cannot undo the **Delete**, **Import**, or **Import Legacy** operation.

> [!NOTE]
> If there is an existing lookup table with the same name, the **Import** button has a different behavior from the **Import** **Legacy** button. The **Import** button completely replaces the contents of the existing lookup table. In contrast, the **Import Legacy** button merges the new values with the existing values.

For information on working with lookup tables in programs, see [Programmatically Working with Lookup Tables](EGDV.md#EGDV_adv_lookuptables).

<a id="ECONFIG_lookup_file_format"></a>

### 9.2 Lookup Table File Format

There are two XML formats that describe lookup tables: the new format and the legacy format.

The new Lookup Table XML format consists of one or more XML Document elements, for example:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Export
  ts="2014-10-21 11:52:51">
  <Document name="AlertTable.LUT">
  <lookupTable>
      <entry table="AlertTable" key="BadMessageHandler">temp_1@company.test</entry>
      <entry table="AlertTable" key="Extra_Observations">temp_5@company.test</entry>
      <entry table="AlertTable" key="MsgRouter">temp_3@home.test</entry>
      <entry table="AlertTable" key="Priority_FileOperation">temp_5@home.test</entry>
      <entry table="AlertTable" key="Regular_FileOperation">temp_4@company.test</entry>
    </lookupTable>
  </Document>
</Export>
```

The XML elements have the following syntax:

- Each `Document` element must has a `name` attribute that specifies the lookup table name and has a file type .LUT.
- Each `Document` element contains one `lookupTable` element.
- Each `lookupTable` element contains a list of `entry` elements.
- Each `entry` element has a `table` attribute that specifies the same table name as specified in the `Document` name, specifies a `key` attribute, and specifies the value of the entry as text.

The legacy format exported by the `Ens.Util.LookupTable.%Export()` method does not have the `Document` element. It consists of just a single `lookupTable` element and the `entry` elements that it contains. It can contain entries for multiple lookup tables by specifying different names in the `table` element.

<a id="ECONFIG_other_lookup_tables_from_flat_file"></a>

### 9.3 Importing Flat Files as Data Lookup Tables

You can import a flat file as a data lookup table, if the file is as follows:

- It can include a header row.
- It must include three values, separated by spaces, commas, tabs, or another delimiter.
- From left to right, the three values must correspond to the **Value** column of a lookup table, the **Key** value of a lookup table, and the desired name of the lookup table.

To import such a file as a lookup table, use the Data Import Wizard, as described in Importing Data from a Text File. For the schema name, use **Ens_Util**. For the table name, use **LookupTable**.

<a id="ECONFIG_lookup_seealso"></a>

### 9.4 See Also

- [Utility Functions for Use in Productions](EBUS.md#EBUS_utility_functions)
- [Programmatically Working with Lookup Tables](EGDV.md#EGDV_adv_lookuptables)

<a id="ECONFIG_other_default_settings"></a>

## 10 Defining System Default Settings

This page discusses system default settings for [productions](#ECONFIG_intro) and how to define them.

> [!TIP]
> When configuring settings within a production, you can [save](#ECONFIG_settings_config_saveas_default) the currently displayed value as a system default; this can be the fastest way to start defining defaults.

<a id="ECONFIG_other_default_settings_purpose"></a>

### 10.1 Introduction to System Default Settings

The purpose of *system default settings* is to simplify the process of copying a production definition from one environment to another. In any production, the values of some settings are determined as part of the production design; these settings should usually be the same in all environments. Other settings, however, must be adjusted to the environment; these settings include file paths, port numbers, and so on.

System default settings should specify only the values that are specific to the environment where InterSystems IRIS® data platform is installed. In contrast, the production definition should specify the values for settings that should be the same in all environments. System default settings are stored in the [*system defaults table*](#ECONFIG_other_default_settings_accessing), which is independent of any production.

System default settings are specific to the namespace in which they are defined. They can be applied to all productions, business hosts, and business host classes or a subset of these. InterSystems IRIS uses the most specific match for that setting name. For example, you could create a system default setting for all business hosts within a single production or for a single business host in all productions. You can define a system default for setting A (value A1) for all productions and also define a system default for setting A for a single business host (value A2). If you do so, A1 is the default everywhere except for that business host (which uses the default A2).

There is also a special kind of system default setting, namely a *system override*. These are possible for a [specific group of settings by name](#ECONFIG_other_default_settings_override). If these settings have values within the [system defaults table](#ECONFIG_other_default_settings_accessing), those values take precedence over the value specified within the production definition. InterSystems IRIS uses the most specific match for that setting name within the system defaults table.

Overall, to find the value for a setting, InterSystems IRIS checks as follows:

1. It checks whether this specific setting [can be a system override](#ECONFIG_other_default_settings_override). If so, *and* if the [system defaults table](#ECONFIG_other_default_settings_accessing) contains a value (even an empty string) for the setting, InterSystems IRIS uses that value and stops further checking.
2. Otherwise, it checks whether the production definition provides a value (even an empty string). If so, InterSystems IRIS uses the value provided by the most specific match for that setting and stops further checking.
3. Otherwise, it checks whether the [system defaults table](#ECONFIG_other_default_settings_accessing) provides a value (even an empty string). If so, InterSystems IRIS uses the value provided by the most specific match for that setting and stops further checking.
4. Finally, if it hasn’t found a value elsewhere, it uses the value of the setting as specified in the applicable class definition, *if* there is a default.

The Production Configuration page [displays settings differently](#ECONFIG_settings_config_color_coding) to indicate how the values are set.

<a id="ECONFIG_other_default_settings_override"></a>

### 10.2 Settings That Can Act As System Overrides

For productions, the settings that can act as system overrides are as follows:

- **ActorPoolSize**
- **TestingEnabled**

For business hosts, the settings that can act as system overrides are as follows:

- **Enabled**
- **PoolSize**

If you define values for these settings within the [system defaults table](#ECONFIG_other_default_settings_accessing), those values take precedence and cannot be modified within a production. Additionally, any productions in the given namespace are automatically updated to use the override values.

<a id="ECONFIG_other_default_settings_accessing"></a>

### 10.3 Displaying the System Default Settings

To display the system default settings for the current namespace, display the [Production Configuration page](#ECONFIG_configpage) and then click **Default Settings** in the toolbar. As with other production tools, you can choose where to display the new pane.

In the **Default Settings** pane, you can do the following:

- Create a new system default setting. To do so, click **Create Setting**. Then see [creating or editing a system default setting](#ECONFIG_other_default_settings_editing_anchor).
- Edit an existing setting. To do so, select the setting and make edits on the right. Then see [creating or editing a system default setting](#ECONFIG_other_default_settings_editing_anchor).
- Delete a setting. To do so, select the setting and click the Delete icon.

> [!NOTE]
> Security privileges may restrict you from creating, editing, or deleting some of the system default settings. See [Security for System Default Settings](EGMG.md#EGMG_security_resources_ensrestricted).

<a id="ECONFIG_other_default_settings_editing"></a>

### 10.4 Creating or Editing a System Default Setting

For each system default setting, you must specify the following information, some of which can be wildcard characters:

- **Production**—Optionally specifies the production to which this default applies. If set to `*`, this default applies to all productions in the namespace.
- **Host**—Optionally specifies the business host to which this default applies. If set to `*`, this default applies to all hosts in the production or in all productions.
- **Class**—Optionally specifies the class of the business host to which this default applies. If set to `*`, this default applies to all hosts in the production or in all productions.
- **Setting**—Specifies the name of the property that defines the setting. Note that property names do not include spaces. In most cases, the property name is similar to the setting name, with the spaces removed. For example, the setting **Log** **Trace Events** is based on a property called `LogTraceEvents`.

> [!TIP]
> You can see the property name for a setting within the popup window that displays descriptive text for that setting.

- **Value**—Specifies the value to assign to the property. If this field is blank; it sets the default to an empty string.
- **Description**—Optionally specifies a description of the default.
- **Deployable**—If set, the setting can be deployed to another production. For more information about deployment, see [Deploying a Production](EGDV.md#EGDV_deploying).

While you can use an asterisk (*) in the **Production**, **Item Name**, and **Host Class Name** fields to apply a setting to all the productions in a namespace, you cannot use other wildcard input such as `EnsLib*`. Additionally, you can specify only one value in each of these fields.

> [!NOTE]
> Your security privileges determine which system default settings appear in the tree. For information about these security privileges, see [Security for System Default Settings](EGMG.md#EGMG_security_resources_ensrestricted).

When you are finished, click **Save**. The **Cancel** button discards any changes and returns to the list of settings without creating or updating a setting.

<a id="ECONFIG_other_default_settings_using"></a>

### 10.5 Using System Default Settings

When using a wizard to create the business service or operation, use the **Default applies if no value** check box to specify that you want to use system default settings when available. This option is selected by default.

Without the **Default applies if no value** option, the business host is created with blank values, not the system defaults.

<a id="ECONFIG_other_default_settings_legacyui"></a>

### 10.6 Using the Legacy System Default Settings Page

To access the legacy System Default Settings page, select **Interoperability** > **Configure** > **System Default Settings**. This page displays the system defaults table for the current namespace. The options are very similar to those described here.

<a id="ECONFIG_other_default_settings_seealso"></a>

### 10.7 See Also

- [Saving a Setting as a System Default](#ECONFIG_settings_config_saveas_default)
- [Security for System Default Settings](EGMG.md#EGMG_security_resources_ensrestricted)
- [Deploying a Production](EGDV.md#EGDV_deploying)
- [Color Coding for Settings](#ECONFIG_settings_config_color_coding)
- [Defining Configuration Settings](#ECONFIG_sysconfig) (which are more general settings)

<a id="ECONFIG_sysconfig"></a>

## 11 Defining Configuration Settings

This page describes a small number of settings that apply either to the entire instance or to an entire namespace.

<a id="ECONFIG_sysconfig_displaying"></a>

### 11.1 Configuring Settings in the Portal

The Management Portal lets you configure some of these settings, as follows:

1. Select **Interoperability** > **Manage**  > **Configuration**  > **Interoperability Settings**.
2. If you want to set a namespace-specific setting, change to that namespace.
3. For the setting you want to change, select or clear the check box as needed.
4. Click **Apply**.

The namespace-specific settings are as follows:

- **Exclude Production Configuration Page from Source Control**—If this setting is selected, then the page **Interoperability** > **Configure** > **Production** does not provide [source control](#ECONFIG_other_source_control) options, even if the namespace otherwise is under source control.
- **Disable Inactivity Timeout for Interoperability Pages**—If this setting is selected, then the pages within the **Interoperability** menu will not time out due to inactivity.
- **Enable Journalling of deleted data values when purging**—If this setting is selected, then InterSystems IRIS does not write the old values to the journal file, when purging data; in this case, the journal file contains only the new values, and it is not possible to roll back the changes. If this setting is cleared, then the journal file includes both the new and the old values, as usual.
- **Keep asynchronous messages in Ens.Queue when Production stopped**—If this setting is selected, then when a production is stopped, any asynchronous messages on the *^Ens.Queue* global queue are left in that queue, which enables a quicker restart for the production.

  If this setting is cleared, then when a production is stopped, any asynchronous messages on the *^Ens.Queue* global queue are moved to the *^Ens.Suspended* queue. When the production is restarted, they are moved back. For productions with many messages in the queue, this can slow down the process of stopping and restarting a production.

There is also a setting that applies to all namespaces:

- **Permit Enabling Automatic Refresh of Management Portal Pages**—If this setting is selected, the Management Portal pages are automatically refreshed (so that they display any new information available from the server).

<a id="ECONFIG_other_source_control"></a>

### 11.2 Configuring Source Control Settings

You can configure source control settings for each interoperability-enabled namespace. For information on this, see Integrating InterSystems IRIS with Source Control Systems. In addition, there is a flag to indicate whether the source control system requires a project context to be supplied to work correctly. The flag is activated as follows:

```objectscript
 Set ^%SYS("Ensemble","SourceControl", $namespace, "ProjectContext") = 1
```

Also, existing user templates used as dialog windows in your IDE must include the `Ens_SourceControl.js` in `/csp/broker/ensemble/` (which can be referenced by the path `ensemble/Ens_SourceControl.js`) to manage your browser-based interactions. This inclusion is required for any web pages. Depending on the context required by your source control hooks, you may need to add some extra data to certain returns.

<a id="ECONFIG_other_source_control_pages"></a>

#### 11.2.1 Portal Pages Affected by Source Control

When source control is in use, source control buttons appear on the following pages:

- **Interoperability** > **Configure** > **Production**

> [!NOTE]
> If a production is under source control and you do not have it checked out for update, you cannot modify the production definition. You can temporarily **Stop**, **Start**, and **Restart** business hosts by using the buttons on the **Action** tab. These buttons temporarily stop or start the host but do not modify the production definition. A business host can only be temporarily stopped if it has a pool size greater than 1 or in the case of Business Processes and Business Operations are invoked Queue and not InProc.

  However, you can exclude this page from source control; see [Configuring Settings in the Portal](#ECONFIG_sysconfig).

- **Interoperability** > **Configure** > **Business Partners**
- **Interoperability** > **Configure** > **Schedule Specs**
- **Interoperability** > **Configure** > **Data Lookup Tables**
- **Interoperability** > **Build** > **Business Processes**
- **Interoperability** > **Build** > **Data Transformations**
- **Interoperability** > **Build** > **Business Rules**
- **Interoperability** > **Build** > **Record Maps**
- **Interoperability** > **Build** > **Complex Record Mapper**
- **Interoperability** > **Manage** > **Workflow** > **Roles**
- **Interoperability** > **Manage** > **Workflow** > **Users**

<a id="ECONFIG_sysconfi_seealso"></a>

### 11.3 See Also

- [Defining System Default Settings](#ECONFIG_other_default_settings)
- [Settings Applicable to Data Purges](EGMG.md#EGMG_purge_settings)
- Integrating InterSystems IRIS with Source Control Systems

<a id="ECONFIG_other_vip"></a>

## 12 Configuring a Mirror Virtual IP as the Network Interface

If you set up a mirror virtual IP (VIP) in your environment, you can optionally specify the VIP as the destination for connections from some production components. Specifically, you can use the VIP for outgoing connections when the production component has a **Local Interface** setting. For example, TCP adapters have a [**Local Interface**](ETCP.md#ETCP_LocalInterface) setting, which you can set to the VIP.

<a id="ECONFIG_settings"></a>

## Settings in All Productions

This section provides reference information on settings that are present in all [productions](#ECONFIG_intro) and all [business hosts](#ECONFIG_bushost_adding).

<a id="ECONFIG_settings_prod"></a>

### Settings in All Productions

Provides reference information for settings that are available in all [productions](#ECONFIG_intro).

**Summary**

All productions have the following settings:

| Group | Settings |
| --- | --- |
| Informational Settings | Description |
| Basic Settings | Actor Pool Size |
| Additional Settings | Shutdown Timeout, Update Timeout |
| Development and Debugging | Testing Enabled, Log General Trace Events |

<a id="ECONFIG_ActorPoolSize"></a>

**Actor Pool Size**

Number of system jobs available in a public pool of jobs for use by business processes that have no private pool of jobs. Allow enough for requests to keep moving through the message queues, but no more.

For a full discussion of appropriate pool sizes for different types of production, see [Pool Size and Actor Pool Size](#ECONFIG_PoolSize).

<a id="ECONFIG_Description_prod"></a><a id="ECONFIG_LogGeneralTraceEvents"></a>

**Description**

Comments that describe the production.

**Log General Trace Events**

Trace messages are informational text messages that InterSystems IRIS can deliver to the Terminal window and, optionally, to the Event Log. Trace messages are unrelated to Visual Trace, which provides a graphical view of production message objects as they travel through a production.

By default, the **Log General Trace Events** check box is clear. When selected, it enables logging of all trace messages issued by production elements that are *not* business hosts. Logging means that InterSystems IRIS automatically stores copies of these trace messages in the Event Log.

Each business host has its own **Log Trace Events** setting, which controls logging of trace messages from that business host. There is no overlap or interaction between these settings. **Log General Trace Events** does not override or provide a default value for **Log Trace Events**.

<a id="ECONFIG_ShutdownTimeout"></a><a id="ECONFIG_TestingEnabled"></a>

**Shutdown Timeout**

How long in seconds to wait while attempting to shut down a production before forcing the shutdown. The value must be between `0` and `3600` (or one hour). The default value is `120`.

<a id="ECONFIG_UpdateTimeout"></a>

**Testing Enabled**

Select this check box to enable use of the **Testing Service** pages to test this production. Clear this check box to disable the testing service.

**Update Timeout**

How long in seconds to wait while attempting to update the configuration for a production that is busy, before abandoning the update. This setting also controls how long to wait when [deploying](EGDV.md#EGDV_deploy_production) this production.

The value must be between `0` and `3600` (or one hour). The default value is `10`.

<a id="ECONFIG_settings_busserv"></a>

### Settings in All Business Services

Provides reference information for settings that are available in most or all business services. You can [configure](#ECONFIG_config_settings) these settings after you have [added](#ECONFIG_bushost) a business service to your production.

**Summary**

All business services have the following settings:

| Group | Settings |
| --- | --- |
| Informational Settings | Comment, Category, Class Name, Description, Adapter Class Name,<br>Adapter Description, Business Partner |
| Basic Settings | Enabled |
| Additional Settings | Schedule, Pool Size, Throttle Delay, GenerateSuperSessionID |
| Alerting Control | Alert Grace Period, Alert On Error, Inactivity Timeout |
| Development and Debugging | Foreground, Log Trace Events, Archive IO |

<a id="ECONFIG_AdapterClassName"></a>

**Adapter Class Name**

*Common to business services and business operations.* The class name for the inbound adapter associated with this business host, if any. This field is read-only and is determined by the business host class definition.

<a id="ECONFIG_AdapterDescription"></a>

**Adapter Description**

*Common to business services and business operations*. Comments that describe the adapter class. This field is read-only and displays the first line of the class annotation in the code.

<a id="ECONFIG_AlertGracePeriod"></a>

**Alert Grace Period**

Specifies an optional grace period during which errors relating to external connections do not trigger alerts (even if **Alert** **On Error** is True). If the error condition still exists after the grace period, the business service triggers an alert; otherwise no alert is triggered.

[Business processes](#ECONFIG_settings_busproc) and operations have a similar setting.

<a id="ECONFIG_AlertOnError"></a>

**Alert On Error**

*Common to all business hosts.* When this setting is set to True, as soon as the business host encounters any type of error condition it automatically triggers an alert. This includes errors in which a business host cannot be initialized; in this case, `Ens.Monitor` sends the alert instead of the business host. A condition in which a job cannot be started is also treated as an error and triggers an alert.

An alert always writes a message to the Event Log and typically also sends direct notification to a user. For details, see [Configuring Alerts](#ECONFIG_alerts).

<a id="ECONFIG_ArchiveIO"></a><a id="ECONFIG_BusinessPartner"></a>

**Archive IO**

*Common to business services and operations.* If True, the adapter associated with this business service or operation logs in the I/O archive each input and output communication it shares with the external system.

**Business Partner**

*Common to all business hosts.* Specifies an optional business partner applicable to this business host. Select a [business host profile](#ECONFIG_reusable_partners), if available.

A business partner profile is information about an organization or application connected to your InterSystems IRIS system. For each business partner, you can provide information such as the partner name, notes, primary and alternative contacts, and contact details. Defining a profile has no effect on the behavior or running of the production. It simply gives you a means to store more information.

For example, suppose your production talks to ABC Hospital and XYZ Hospital. You can enter profiles for both of these along with contact information. When you configure items that communicate with these organizations, you can specify the defined business partner for each business host.

For information on defining these profiles, see [Configuring Business Partners](#ECONFIG_reusable_partners).

<a id="ECONFIG_Category"></a>

**Category**

*Common to all business hosts.*An optional text label that you can use to visually group business hosts within the production diagram. Category names are case-sensitive and can contain space characters.

The **Category** drop-down list contains all the categories that are used in the current production. Specify this setting as follows:

- To specify one category, either type the category name or select it from the **Category** drop-down list. If you type a category name and it does not yet exist, InterSystems IRIS creates it.
- To specify multiple categories, select the check box for each desired category from the **Category** drop-down list. Or type a comma-separated list of categories.

To delete a category, remove that category selection from all business hosts that use it. If the **Category** drop-down list still displays the category, that means that the category is still in use. In this case, filter the display to show only business hosts that use that category. Then for each of the business hosts that you see, edit the **Category** to remove the category.

<a id="ECONFIG_ClassName"></a><a id="ECONFIG_Comment"></a>

**Class Name**

*Common to all business hosts.* The business host class name. This field is read-only.

<a id="ECONFIG_Description"></a>

**Comment**

*Common to all business hosts.* An optional text description.

<a id="ECONFIG_Enabled"></a>

**Description**

*Common to all business hosts.* Comments that describe the business host class. This field is read-only and displays the first line of the class annotation in the code.

**Enabled**

*Common to all business hosts.* Enables the business host, so that it processes messages whenever the production runs. You can also double-click a business host in the diagram to toggle between enabling and disabling it.

When the **Enabled** check box is clear, the business host is still present in the configuration, and its queue continues to accept messages, but none of these messages are processed until the business host is enabled again.

This setting is useful, for example, if there is a communications breakdown on the external side. For example, if an email server goes down, or something similar happens, you can disable the associated business service until throughput is restored.

The **Enabled** check box is a setting stored in the production class definition. If the production is read-only due to being managed by source control, you cannot change this setting unless you have checked the production out of source control. If the production is in source control, you can manage the item using the **Stop**, **Start**, and **Restart** buttons on the **Action** tab without checking the production out of source control. The action of these buttons does not change the production class.

<a id="ECONFIG_Foreground"></a>

**Foreground**

*Common to business services and operations.* By default, this check box is clear. Select it for debugging or diagnostic purposes only. Jobs in operational systems almost never run in the foreground. When you select the **Foreground** check box, any system jobs used by the business service run in a Terminal window at the front of the console display. This allows InterSystems IRIS to display debugging or trace messages in that window. See [Testing and Debugging Productions](EGDV.md#EGDV_testing).

<a id="ECONFIG_GenerateSuperSessionID"></a>

**Generate SuperSession ID**

This setting controls whether the message will have a SuperSessionID, which can be used to identify messages that cross from one production to another. For details, see [Supersessions](#ECONFIG_supersessions).

<a id="ECONFIG_InactivityTimeout"></a>

**Inactivity Timeout**

*Common to all business hosts.* A business host has an *Inactive* status after it has not received any messages within the number of seconds specified by the **Inactivity Timeout** field. The production Monitor Service periodically reviews the status of business services and business operations within the production, and marks the item as *Inactive* if it has not done anything within the **Inactivity Timeout** period.

The default value is 0 (zero). If this setting is 0, the business host will never be marked *Inactive*, no matter how long it stands idle.

<a id="ECONFIG_LogTraceEvents"></a>

**Log Trace Events**

*Common to all business hosts.* Trace messages are informational text messages that InterSystems IRIS can deliver to the Terminal window (if you select the **Foreground** check box) and, optionally, to the Event Log. Trace messages are unrelated to Visual Trace, which provides a graphical view of production message objects as they travel through a production.

By default, the **Log Trace Events** check box is clear. When selected, it enables logging of all trace messages issued by this business host. Logging means that InterSystems IRIS writes the trace messages to the console Terminal window (if your job is running in the foreground) and it also stores copies of these messages in the Event Log.

<a id="ECONFIG_PoolSize_bs"></a>

**Pool Size**

*Common to all business hosts.* Specifies how many system jobs to allocate to run this business host.

Notes specific to business services:

- For business services, the default is 1.
- You must use a value of 0 if the business service is being invoked via the `Ens.Director` method `CreateBusinessService()`; this is called an *adapterless* business service.
- You may use a value greater than 1 with File or FTP inbound adapters if you want multiple jobs competing to pull files from the same input directory, or if you have a TCP Service configured with an exclamation point (`!`) to make it initiate the connection.

For a full discussion of appropriate pool sizes, see [Pool Size and Actor Pool Size](#ECONFIG_PoolSize).

<a id="ECONFIG_Schedule"></a>

**Schedule**

*Common to all business hosts.* An optional command string that schedules stop and start times for the business host. The string is a comma-separated list of event specifications, each of which has the following format:

*action*`:`*YYYY*`-`*MM*`-`*DD*`T`*hh*`:`*mm*`:`*ss*

Where *action* is either `START` or `STOP` to indicate the desired event. Type a schedule string or select an existing schedule specification.

For details on the schedule string, see [Configuring Schedule Specifications](#ECONFIG_reusable_schedule).

<a id="ECONFIG_ThrottleDelay"></a>

**Throttle Delay**

*Common to business services and business operations.* Specifies a period of forced idleness before processing the next message, in milliseconds. The default is 0.

For a business service, the delay occurs before each call to the adapter's `OnTask()` method. For a business operation, the delay occurs before each attempt to dequeue a new message.

This setting does not apply to SOAP services in CSP mode and other services invoked externally via `CreateBusinessService()`. It applies on a per-job basis so that operations with [Pool Size](#ECONFIG_PoolSize) greater than 1 and services with JobPerConnection as true can still generate multiple messages within the interval.

<a id="ECONFIG_settings_busproc"></a>

### Settings in All Business Processes

Provides reference information for settings that are available in most or all business processes. You can [configure](#ECONFIG_config_settings) these settings after you have [added](#ECONFIG_bushost) a business process to your production.

**Summary**

All business processes have the following settings:

| Group | Settings | Notes |
| --- | --- | --- |
| Informational Settings | Comment, Category, Class Name, Description,<br>Business Partner | See these settings for<br>business services |
| Basic Settings | Enabled | See this setting for<br>business services |
| FIFO Message Grouping | Group Calculation, Group Completion Hosts | See Maintaining First-In<br>First-Out (FIFO)<br>Processing |
| Additional Settings | Schedule, | See this setting for<br>business services |
| Additional Settings | Pool Size, Reply Code Actions |  |
| Alerting Control | Alert Retry Grace Period, Queue Count Alert, Queue<br>Wait Alert |  |
| Alerting Control | Alert On Error, Inactivity Timeout | See these settings for<br>business services |
| Development and<br>Debugging | Log Trace Events | See this setting for<br>business services |

**Alert Retry Grace Period**

*Common to business processes and operations.* Specifies an optional grace period during which errors relating to external connections do not trigger alerts (even if **Alert On Error** is True).

This grace period starts only after the first occurrence of an error.

If the error condition still exists after the alert period expires, the business operation triggers an alert; otherwise no alert is triggered.

Note that depending on how long it takes the adapter or business operation to return errors, the business host may avoid triggering an alert even when the **Failure Timeout** expires. For instance, suppose the **Retry Interval** is 5 seconds, **Failure** **Timeout** is 15 seconds, and **Alert Retry Grace Period** is 14 seconds. If it takes the adapter or business operation more than 1 second to return the error, then the **Alert Retry Grace Period** goes beyond the **Failure Timeout** and the alert may not be triggered, depending on how long the adapter/operation takes to return after retrying.

[Business services](#ECONFIG_settings_busserv) have a similar setting.

<a id="ECONFIG_PoolSize_bp"></a>

**Pool Size**

*Common to all business hosts.* Specifies how many system jobs to allocate to run this business host.

Notes specific to business processes:

- A business process shows no pool size if its private pool size is 0 (zero), meaning that it gets its jobs from the public actor pool shared by all business processes in the production.
- Larger numbers are not necessarily helpful; see [Pool Size and Actor Pool Size](#ECONFIG_PoolSize).

> [!IMPORTANT]
> When you disable a business process, it must have a **Pool Size** = 1 or greater if you want all instances of only this business process to stop. If the business process has a **Pool Size** = 0, the action disables all business processes that share the actor pool. See [Pool Size and Actor Pool Size](#ECONFIG_PoolSize).

<a id="ECONFIG_QueueCountAlert"></a>

**Queue Count Alert**

*Common to business processes and operations.* Specifies an alert threshold for the number of items in the queue of this business host. An alert is triggered when this threshold is exceeded.

InterSystems IRIS sends an alert when the number of items in a business host’s queue reaches the threshold set by this setting for that business host. This alert has the prefix `QueueCountAlert:` (not localized). This alert is to detect large queues that are building up.

The service that checks the queue count runs every five seconds, so the granularity of the checking is somewhat limited, but should still provide timely warnings about processing and flow problems.

To disable this alert, specify this setting as 0.

For information on alerts, see [Configuring Alerts](#ECONFIG_alerts).

<a id="ECONFIG_QueueWaitAlert"></a>

**Queue Wait Alert**

*Common to business processes and operations.* Specifies the length of time that a message can wait in the business host’s queue or be the active message before an alert is triggered.

This alert has the prefix `QueueWaitAlert:` (not localized). This alert is useful to detect whether a queue is processing messages.

To disable this alert, specify this setting as 0.

The service that checks the wait periods runs every five seconds, so the granularity of the checking is somewhat limited, but should still provide timely warnings about processing and flow problems.

If a Queue Wait alert has been triggered, then the clearing of the known delay happens when the queue delay time for the item at the head of the queue is less than 80% of the Queue Wait Alert time setting. This is to prevent false re-alerting as a queue is drained. It is possible to change the default 80% with the API: `Do` `##class(Ens.MonitorService).setQWTPct(0.9)`

For information on alerts, see [Configuring Alerts](#ECONFIG_alerts).

<a id="ECONFIG_ReplyCodeActions"></a>

**Reply Code Actions**

*Common to business processes and business operations.* Specifies one or more rules that specify what the business host should do on receipt of various reply status conditions, particularly error conditions. Specify a comma-separated list of code-action pairs.

> [!IMPORTANT]
> Independent of the value of this setting, the adapter automatically retries in the case of errors such as timeout or failure to connect.

The format of the list is:

*code*`=`*actions*`,`(*code*,*code*)`=`*actions*`,` ... *code*`=`*action*

The following table lists the types of reply status condition identified by *code*.

| Code | Meaning |
| --- | --- |
| E | Error status returned from message handler. |
| E#statuscode | Error status returned from message handler has status code equal to statuscode. |
| E*text | Error status returned from message handler contains text string text. |
| X | There is no reply message object at all. |

The following values for *action* may be used alone or combined to form strings.

| Action | Meaning |
| --- | --- |
| C | Treat the document as Completed OK. |
| W | Log a warning but treat the document as Completed OK. |
| R | Retry the message according to the configured Retry Interval and Failure Timeout settings; finally Fail,<br>unless a different action is also specified. Note that the final status of the message is Completed.<br>(This means that if you need the final status of the message to indicate an error, you should combine<br>this action code with the F action code.) |
| S | Suspend the message, log an error, and move on to try the next message. |
| D | Disable the business process or operation, log an error, and restore the outbound message to the<br>front of the business host queue.<br>When you choose the disable action for a business process, you must configure the business with<br>a Pool Size = 1 or greater if you want all instances of only this business process to stop. If the business<br>process has a Pool Size = 0, the disable action disables all business processes that share the actor<br>pool. See Pool Size and Actor Pool Size. |
| F | Fail or retry, depending on the Retry property of the business host (which is not exposed as a setting,<br>but which may be set programmatically):<br>• If the Retry property is 0, the F option means that the business host will fail the message with<br>an error and then move on to the next message in its queue.<br>• If the Retry property is 1, the F option means that the business host will retry the message,<br>subject to the configured RetryInterval and FailureTimeout settings; if the retry fails, the business<br>host will fail the message with an error and then move on to the next message in its queue. |

For example:

```
E#6301=R,E*ErrGeneral=R,E=F
```

The default value for the **Reply Code Actions** string is `E=F`

All codes where the *actions* consists of only `W` (log a Warning) are evaluated and warnings generated if they trigger. Other codes are evaluated in left-to-right order, executing the first one that triggers that has a non-warning *actions* value. For example if the reply code action has the value `E=RD`, the business process or operation first retries to send the message until **Failure Timeout** setting and then, if the failure continues, it disables the business process or operation.

<a id="ECONFIG_settings_busop"></a>

### Settings in All Business Operations

Provides reference information for settings that are available in all business operations. You can [configure](#ECONFIG_config_settings) these settings after you have [added](#ECONFIG_bushost) a business operation to your production.

**Summary**

All business operations have the following settings:

| Group | Settings | Notes |
| --- | --- | --- |
| Informational Settings | Comment, Category, Class Name, Description,<br>Adapter Class Name, Adapter Description, Business<br>Partner | See these settings for<br>business services |
| Basic Settings | Enabled |  |
| FIFO Message Grouping | Group Calculation, Group Completion Hosts | See Maintaining First-In<br>First-Out (FIFO)<br>Processing |
| Additional Settings | Schedule, Pool Size | See these settings for<br>business services |
| Additional Settings | Reply Code Actions | See this setting for<br>business processes |
| Additional Settings | Retry Interval, Failure Timeout |  |
| Additional Settings | SendSuperSession |  |
| Additional Settings | Throttle Delay | See this setting for<br>business services |
| Alerting Control | Alert Retry Grace Period |  |
| Alerting Control | Queue Count Alert, Queue Wait Alert | See these settings for<br>business processes |
| Alerting Control | Alert On Error, Inactivity Timeout | See these settings for<br>business services |
| Development and<br>Debugging | Foreground, Log Trace Events, Archive IO | See these settings for<br>business services |

<a id="ECONFIG_AlertRetryGracePeriod"></a>

**Alert Retry Grace Period**

*Common to business processes and operations.* Specifies an optional grace period during which errors relating to external connections do not trigger alerts (even if **Alert On Error** is True).

If the error condition still exists after the alert period expires, the business operation triggers an alert; otherwise no alert is triggered.

[Business services](#ECONFIG_settings_busserv) have a similar setting.

<a id="ECONFIG_FailureTimeout"></a>

**Failure Timeout**

Total number of seconds to keep trying to connect with a destination outside InterSystems IRIS. After this number of seconds has elapsed, the business operation discards the message data and returns an error code. To ensure that no message is ever skipped, enter a **Failure Timeout** value of –1, which means never time out. Use a setting of –1 when complete data delivery is critical, for example in healthcare applications.

<a id="ECONFIG_RetryInterval"></a>

**Retry Interval**

Number of seconds to wait between attempts to connect with a destination outside InterSystems IRIS.

<a id="ECONFIG_sendsupersession"></a>

**SendSuperSession**

Controls whether to include the **SuperSessionID** property in the outgoing message; except for HTTP and SOAP, custom coding is also needed. For details, see [Supersessions](#ECONFIG_supersessions).

<a id="ECONFIG_PoolSize"></a>

### Pool Size and Actor Pool Size

Provides conceptual and reference information for the **Pool Size** and **Actor Pool Size** settings.

**Introduction**

The choice of **Actor Pool Size** for the production, and **Pool Size** for each business host, determines how many jobs are available to perform which types of work for the production. These numbers are an essential part of the production design and are unlikely to need adjustment once the production is deployed live.

You can use pool size to force first-in first-out (FIFO) processing, but another option is also available; see [Maintaining FIFO Processing](#ECONFIG_maintfifo).

**Pool Size**

Each business service, business process, or business operation can have its own, private pool of allocated jobs. You can configure the size of this pool, the **Pool Size** setting, in the Management Portal. InterSystems recommends setting **Pool Size** equal to the number of CPU cores. If the business hosts spend a significant amount of time waiting or idling, a higher value can improve performance. However, a **Pool Size** higher than the number of CPU cores causes problems when there is a sudden peak in the workload: the operating system then allocates memory for each process, swap activity escalates, and often the OOM killer intervenes, terminating processes, including InterSystems IRIS itself.

**Pool Size as Zero**

InterSystems IRIS uses a **Pool Size** of 0 for an *adapterless* business service. This is a business service that is invoked directly from outside InterSystems IRIS, rather than receiving its requests in the usual way, via an inbound adapter. An adapterless business service may be invoked via InterSystems IRIS language bindings, CSP pages, SOAP, or a routine invoked from the operating system level. For details, see [Invoking a Business Service Directly](EGDV.md#EGDV_busservice_invoke).

If you set a business operation to run *in process* as opposed to queued, InterSystems IRIS does not create a background job or message queue for the business operation. Instead, whenever a request is sent to this business operation, the production instantiates the business operation *within the caller’s job*, and invokes its methods within that job, as well. Consequently, no job pool is necessary, and you must set the business operation **Pool Size** to 0.

For all other types of business service or business operations, if you set the **Pool Size** to 0, the business host does not run.

**Actor Pool Size**

Unlike other types of business host, a *business process* has the option of sharing jobs from a public pool; this pool is called the *actor pool* or `Ens.Actor`. You can configure the **Actor Pool Size** for the production. Actors in the production-wide actor pool have no affiliation with or knowledge of a specific business process. Any business process that has a private **Pool Size** of 0 can use jobs from the public actor pool.

The choice as to whether or not a business process should use its own private pool or the public pool depends on the needs of the production. Any nonzero value for a private **Pool Size** ensures that the business process only uses jobs from its private pool. If you want any business process to use jobs from the actor pool, its private **Pool Size** *must* be 0. The default production configuration allows 1 job in the private pool for each business host, and 2 jobs in the production-wide actor pool. This means that if you want business processes to share the actor pool it does not happen automatically; you must set their individual **Pool Size** settings to 0.

When you disable a business process, the result depends on the private **Pool Size** configuration setting:

- **Business process Pool Size > 0:**

  The business process only uses jobs from its private pool; you can disable just this process by clearing the **Enabled** check box on the configuration page of the business process.

- **Business process Pool Size = 0:** You cannot disable a business process with a pool size of 0 because it would stop all business processes using the shared actor pool. If you want to disable a business process, first set the pool size > 0 so it uses its own dedicated queue. If you do want to stop all business processes using the shared actor pool, set the **Actor Pool Size** to 0 in the production settings tab.

**Effect of Changing Pool Size for a Business Process**

When a business host has a **Pool Size** of 1 or more, the queue for that business host is named the same as the business host. If you modify **Pool Size** for a business process, setting it to 0, the business process now uses the shared queue `Ens.Actor`; this can be confusing if you are accustomed to looking at the queue.

**Considerations and Trade-offs**

Except in cases where you use a pool size of 1 to force [FIFO processing](#ECONFIG_maintfifo), private pools of a size 1 or greater can be useful for fast-running business processes in a production that also includes slow-running business processes. A fast-running business process can have a private pool to ensure that its requests never get stuck in the public actor queue behind accumulated requests for the slow-running business processes.

If every business process in your production has a private pool, then the **Actor Pool Size** for the production can be 0. On the other hand, if your production includes many business processes that use the public actor pool, you can raise the **Actor** **Pool Size** for the production from the default of 2 to prevent bottlenecks when many business processes are running. InterSystems recommends that, as a maximum, you set the **Actor Pool Size** equal to the number of CPUs in your InterSystems IRIS server machine. You could set the number higher, but at any one time there are only as many jobs available as there are CPUs.

**See Also**

- [Maintaining First-In First-Out (FIFO) Processing](#ECONFIG_maintfifo)

<a id="ECONFIG_maintfifo"></a>

### Maintaining First-In First-Out (FIFO) Processing

Describes options for maintaining first-in first-out (FIFO) processing of messages.

**Introduction**

In some scenarios, it is necessary to preserve FIFO processing of messages. The prime example is healthcare applications. Suppose a patient enters a hospital and requires care. System A sends out an admit event, followed by a treatment order, but System B receives the order first. System B cannot process the order without an admit, so upon receiving the order, it produces an error. This may delay patient care or require the information system to execute complex logic to associate admit with the order after the admit finally arrives at System B.

There are two general approaches to preserve FIFO processing in a production, both described on this page:

- Force overall FIFO processing by [preventing parallel activities](#ECONFIG_PoolSize_fifo).
- Programmatically [define groups of messages](#ECONFIG_maintfifo_groups) that require FIFO processing.

<a id="ECONFIG_PoolSize_fifo"></a>

**Forcing Overall FIFO by Preventing Parallel Activity**

In this approach for maintaining FIFO order, you simply limit each business host to use at most one job at any time.

If all the business hosts in the production have only one job available, only one message can be processed at a time by each host. This gives each message from a given source only one possible path through the production, so each message is guaranteed to arrive at its configured destination in the same order in which it was sent. (In contrast, with a business host that has multiple jobs, a message from a particular source could *skip over* other messages from the same source by using a faster, parallel job to arrive at its destination sooner.)

In this approach, you set the **Pool Size** setting to 1 for every business service, business process, and business operation, and you set the **Actor Pool Size** for the production to 0. Also, to guarantee FIFO for a BPL business process, in addition to setting its **Pool Size** to `1`, do one of the following:

- Make calls using a <code> SendRequestSync() call

  *OR*

- Do not make calls from conditional branches of your business process logic *and* only make calls to elements that are themselves FIFO.

<a id="ECONFIG_maintfifo_groups"></a>

**Defining FIFO Groups**

In this approach for maintaining FIFO order, you identify and use data within the messages to place the messages into groups. For example, you might use the MRN of a patient, available in specific locations in the messages. This approach requires more work than overall FIFO but permits parallel activity (such as processing different patient messages at the same time). In this case, do the following:

1. Gather information:
  - Identify the field or fields that you can use to group messages. Determine how you will use these fields to create a unique identifier for the FIFO group.
  - Determine if the processing of one group is dependent in any way on the completion of another group.
  - Considering the path that the messages will take through the production, identify the business host (called the *starting host*) where the FIFO group is first needed. For example, many business services may generate production messages in a single-threaded fashion, sending these production messages to a business process for routing. We can use this business process as the starting host, and define FIFO groups for the inbound messages that come to this business host.
  - Also identify the business host or hosts where FIFO processing is no longer required for this group (the *completion* *host*). The completion host or hosts can release messages from their FIFO group; internally this removes identifiers from the message that force them to be grouped.
2. Create a DTL transformation whose purpose is to compute the FIFO group identifier. For this DTL, the source object will be the request type (as available at the business host where you will define the FIFO groups). The target must be of type `Ens.Queue.FIFOMessageGroup.Data`. In this DTL, set the following properties of the target:
  - `Identifier`—Required. This is the string that identifies the message group.

    If it is not possible to determine a group, use the special value `$$$EnsFMGSingleThreadIdentifier`, which evaluates to `"_SingleThreadOverride"`. This value enables this message to be processed but disables parallel processing while the message is being processed. That is, no additional messages will be taken from the queue until this message has been processed.

    Internally if the production encounters an error when using this DTL for a message, the system will use this special value for the message, for the same reason.

  - `Dependencies`—Optional. This is a comma-separated list of other possible message groups that this group must wait on, if those groups are in the queue.
  - `CompletionHosts`—Optional. This is a comma-separated list of hosts responsible for releasing the hold on the particular message group identifier. The first matching host will be the one to release this hold (enabling multiple messages in this group to be processed at the same time). This is used as an alternative to the host setting (see below).

In this DTL, use `new` for the target. Also, for this DTL, *aux* is not defined.

3. Add this DTL to the production.
4. Configure the starting host (identified above) by specifying values in **FIFO Message Grouping** as follows:
  - **Group Calculation** (FMGCalculation)—Specify the name of the DTL you created previously.
  - **Group Completion Hosts** (FMGCompletionHosts)—Optionally specify a comma-separated list of the completion hosts.

**Maintaining FIFO Groups in Custom Code**

Rather than use a DTL transformation as described above, you can define FIFO groups in custom code. Instead of specify values for the `Identifier`, `Dependencies`, and `CompletionHosts` properties of the target, use syntax like the following, which uses macros defined for this purpose:

```objectscript
 Set $$$EnsThisFIFOMessageGroup = identifier
 Set $$$EnsThisFIFOMessageGroupDependencies = dependencies
 Set $$$EnsThisFMGCompletionHosts = completionhosts
```

Where *identifier* is the FIFO group identifier, *dependencies* is a comma-separated list of other message groups (if needed), and *completionhosts* is a comma-separated list of completion hosts (if needed).

If needed, you can use `SetFIFOMessageGroupData()` function.

Also, `Ens.Queue.FIFOMessageGroup` provides class methods to release a hold by one or more message headers in the queue. These methods can be also invoked as SQL procedures.

**ReleaseHoldForHeaderId()**

```objectscript
ClassMethod ReleaseHoldForHeaderId(pMsgHeaderId As
%String, pSignalQueue As %Boolean=1) as %Status
```

Clears the hold on the FIFO group associated with the given message header.

**ReleaseHoldForAll()**

```objectscript
ClassMethod ReleaseHoldForAll(pQueueName As
%String, pOnlyCompletedSessions As %Boolean=1) as %Status
```

Given a message queue, loops through all message headers in the queue that are marked as being active in the FIFO group pipeline and clears them.

The default is to clear only headers that belong to sessions that are considered Complete. If *pOnlyCompletedSessions* is 0, then all message headers are cleared.

<a id="ECONFIG_supersessions"></a>

### Supersessions

Describes how to configure supersessions and provides reference information on the **Generate SuperSession ID** and **SendSuperSession** settings.

**Introduction**

In a production, any session is unique to the production. In some cases, a production sends messages to other productions. In such cases, it can be useful to define a *supersession* that connects the activities across the productions. To do so, you use the **Generate SuperSession ID** and **SendSuperSession** settings.

When supersessions are defined, the supersession ID is displayed as **SuperSession** property of the message header within the message traces.

> [!NOTE]
> The Visual Trace displays only one production at a time. To see supersessions, use the [Enterprise Message Viewer](EMULT.md#EMULT_emv) and search for a specific supersession.

**Configuring Productions to Use Supersessions**

Supersessions are relevant when multiple productions communicate with each other, so generally you perform this configuration within multiple productions.

Setting up supersessions is easiest when the productions communicate via HTTP (which includes SOAP), because there is a default system that relies on a private InterSystems HTTP header. In such cases, to configure a production to use supersessions:

- Enable the **Generate SuperSession ID** setting in all applicable business services (all business services that generate activity that will result in messages being sent to another production).
- Enable the **SendSuperSession** setting in all applicable business operations (all business operations that send messages to the other productions).

Wherever the communications between productions do not use HTTP, however, additional work is needed. Specifically:

- Define a convention to represent the supersession ID in the messages that pass between productions.
- For a business operation, add custom code as following:
  1. Call the `IncludeSuperSession()` of the business operation. This method returns 1 if the **SendSuperSession** setting is enabled and if the `%SuperSession` property of the business operation has been set.
  2. When generating the outbound message, use the `%SuperSession` property as the supersession ID in that message.

If **SendSuperSession** is 1, the business operation will automatically use the `%SuperSession` property in headers for response messages within the production; no custom code is needed.

Also, if you want to customize the supersession identifiers, implement the `OnGenerateSuperSession()` callback in the business services. See `Ens.Host`, from which this callback is inherited. This method receives the message header, `Ens.MessageHeader`, as input and should return the supersession ID. The business service will then automatically use your custom value as the supersession identifier.

**Supersession Processing Details**

If you have to write custom code to implement supersessions, it is helpful to understand the overall flow in more detail. If **Generate SuperSession ID** is enabled for a business service, then on receiving input:

1. As an initial step, if the business service uses an adapter that uses HTTP, it looks for the `VND.InterSystems.Ensemble.SuperSession` HTTP header. If this header is not null, the business service uses its value to set its own `%SuperSession` property.

  For other business services, there is no equivalent step.

2. After any initial processing, if the `%SuperSession` property of the business service is null, the business service calls the `OnGenerateSuperSession()` callback. If that method returns a value, the business service uses that value to set its own `%SuperSession` property.
3. The business service sets the **SuperSession** value in all message headers, including the response to the caller.

Similarly, if `SendSuperSession` is enabled for a business operation, then on receiving input:

1. The business operation checks the received message header for a non-null value of the **SuperSession** property.
2. If **SuperSession** is not null, the business operation uses that value to set its own `%SuperSession` property, where it can be used by adapter methods.
3. If the associated adapter uses HTTP, it automatically retrieves the `%SuperSession` property of the business operation and uses that value in the outgoing HTTP header, specifically `VND.InterSystems.Ensemble.SuperSession`

  It also uses the same value as the **SuperSession** property in its response headers

<a id="ECONFIG_settings_time_stamp_spec"></a>

### Time Stamp Specifications for Filenames

Provides reference information for time stamp specifications for filenames.

**Details**

While configuring business operations and business services that transmit data to and from files, you can often specify input and output filenames in a string that includes date and time format codes, such as `%Y%m%d%H%M%s_%f.txt`. At runtime, the format codes within this string resolve dynamically based on the current date and time.

InterSystems IRIS ® data platform supports the following rules for composing a *time stamp specification string*:

- The string may contain literal characters and any of the format codes listed in the following table.
- Characters that are not part of a format code appear in the resulting time stamp unchanged.
- All format codes are optional.
- Each format code consists of a % character, an optional # character, and a conversion character.
- InterSystems IRIS converts the time to a specific time zone or locale if the %K or %L format codes appear at the beginning of the string.

| Symbol | Meaning Within a Filename Specification |
| --- | --- |
| %a | Locale’s abbreviated weekday name (Sun, Mon, ..., Sat) |
| %A | Locale’s full weekday name (Sunday, Monday, ..., Saturday) |
| %b | Locale’s abbreviated month name (Jan, Feb, ..., Dec) |
| %B | Locale’s full month name (January, February, ..., December) |
| %c | InterSystems IRIS date and time representation as provided by the local machine, except that<br>in forming the time stamp, InterSystems IRIS replaces certain characters in the usual date and<br>time format. It replaces spaces with underscores ( ), slashes (/) with hyphens (-), and colons (:)<br>_<br>with dots (.).<br>The result is something like:<br>MM-DD-YY hh.mm.ss<br>_<br>The %c specifier can have parameters. %c(dformat,tformat,precision) formats the date and time<br>according to your specifications, where:<br>• dformat is a number indicating date format.<br>• tformat is a number indicating time format.<br>• precision is the number of decimal places used to represent subseconds.<br>See $ZDATETIME for a list of all possible dformat and tformat values. |
| %d | Two digits indicating the day of the month (01-31) |
| %#d | Day of the month without leading zeros (1-31) |
| %D | Date; equivalent to %m/%d/%y |
| %#D | Date; equivalent to %#m/%#d/%y |
| %f | Name indicating the source of the data. The source is usually the input filename (for File and<br>FTP) or a concatenation of the IP address and port number (for data that arrived via TCP).<br>In substituting a value for the format code %f, InterSystems IRIS strips out any of the characters<br>\|,?,\,/,:,[,],<,>,&,,,;,NUL,BEL,TAB,CR,LF, replacing spaces with underscores ( ), slashes (/) with<br>_<br>hyphens (-), and colons (:) with dots (.). |
| %#f | Only use the part of the input filename up to but not including the last period. For example:<br>• With Input filename “Summary.docx”, %#f is replaced with “Summary”.<br>• With input filename “MyData.txt.dat”, %#f is replaced with “MyData.txt”. |
| %$f | Only use the part of the input file name from the last period to the end of the filename (the file<br>extension). For example, if the input filename is “MyData.txt.dat”, %$f is replaced with “.dat”. |
| %F | As for %f, but with all alphabetic characters converted to uppercase. |
| %#F | As for %#f, but with all alphabetic characters converted to uppercase. |
| %$F | As for %$f, but with all alphabetic characters converted to uppercase. |
| %h | Locale’s abbreviated month name. Equivalent to %b. |
| %H | Two digits indicating the hour in 24-hour format (00-23) |
| %#H | Hour in 24-hour format without leading zeros (0-23) |
| %I | Two digits indicating the hour in 12–hour format (01-12) |
| %#I | Hour in 12–hour format without leading zeros (1-12) |
| %j | Three digits indicating the day of the year as a number (001-366) |
| %#j | Day of the year as a number without leading zeros (1-366) |
| %K(n) | Use the %K(n) format code only at the beginning of the time stamp specification string. %K(n)<br>produces no output, but specifies a base time zone to convert to before formatting the time stamp.<br>n is the time zone, and can be one of the following (case-insensitive):<br>• Server—(Default) Time on the server where the executing code resides.<br>• UTC— Universal Time Coordinated (UTC)<br>• [+]n—Number of hours after (east of) UTC time. n may have a fractional value expressed as<br>a decimal; for example, 4.5<br>• -n—Number of hours before (west of) UTC time (n may be fractional)<br>• [+]hhmm—Hours and minutes after (east of) UTC time, in the ISO 8601:2000 standard format<br>• -hhmm—Hours and minutes after (west of) UTC time in ISO format |
| %m | Two digits indicating the month number (01-12) |
| %#m | Month number without leading zeros (1-12) |
| %M | Two digits indicating minutes (00-59) |
| %#M | Minutes without leading zeros (0–59) |
| %N | Three digits indicating the number of milliseconds (000-999) |
| %p | Locale’s a.m. or p.m. indicator for a 12-hour clock (lowercase, with dots) |
| %#p | Locale’s am or pm indicator for 12-hour clock (lowercase, without dots) |
| %P | Locale’s A.M. or P.M. indicator for a 12-hour clock (uppercase, with dots) |
| %#P | Locale’s AM or PM indicator for a 12-hour clock (uppercase, without dots) |
| %q or<br>%q() | HL7 format date and time; equivalent to %Y%m%d%H%M%S or %q(0) |
| %q(0) | HL7 format date and time; equivalent to %Y%m%d%H%M%S or %q |
| %q(1) | ODBC format date and time; equivalent to %Y-%m-%d %H:%M:%S.%N |
| %q(2) | ISO 8601:2000 standard date format; equivalent to %Y-%m-%d |
| %q(3) | InterSystems IRIS $HOROLOG format |
| %q(4) | InterSystems IRIS $ZTIMESTAMP format |
| %q(5) | Creates a GUID |
| %Q | ODBC format date and time; equivalent to %Y-%m-%d %H:%M:%S.%N or %c(3,,3) or %q(1) |
| %Q(n) | Equivalent to %q(n) |
| %r | Time with seconds in 12-hour format using a.m. or p.m. notation; equivalent to %I:%M:%S %p |
| %#r | Time with seconds in 12-hour format using am or pm notation without whitespace or dots;<br>equivalent to %I:%M:%S%#p |
| %R | Time in 24-hour notation; equivalent to %H:%M |
| %S | Two digits indicating seconds (00-60) (60 for leap seconds) |
| %t | Produces a <tab> character |
| %T | Time with seconds in 24-hour notation; equivalent to %H:%M:%S |
| %u | Day of the week as a number (1-7). Monday=1, Tuesday=2, ..., Sunday=7. |
| %#u | Equivalent to %u |
| %U | Two digits (00–53) indicating the current week within a week-based year convention that does<br>not conform to the ISO 8601:2000 standard.<br>The rules are as follows:<br>• The week numbers are 00-53<br>• Sunday is the first day in each week.<br>• The first Sunday of January is the first day of week 1<br>• Days in the new year before the first Sunday are in week 0. |
| %#U | Number indicating the current week within a week-based year that follows the rules described<br>for %U, except the output does not include leading zeros (0-53). |
| %w | Day of the week (Sunday=0, Monday=1, ..., Saturday=6) |
| %#w | Equivalent to %w |
| %W | Two digits (00–53) indicating the current week within a week-based year convention that does<br>not conform to the ISO 8601:2000 standard.<br>The rules are as follows:<br>• The week numbers are 00-53<br>• Monday is the first day in each week<br>• The first Monday of January is the first day of week 1<br>• Days in the new year before the first Monday are in week 0.<br>%W is equivalent to %U(1). |
| %#W | Number indicating the current week within a week-based year that follows the rules described<br>for %W, except the output does not include leading zeros (0-53). %#W is equivalent to %#U(1). |
| %y | Two digits indicating the year within a century (00-99). For example, the year 1983 produces the<br>number 83 in the time stamp; 2019 produces 19. |
| %Y | Four digits indicating the year (0000-9999) |
| %z | Time zone as an offset from Universal Time Coordinated (UTC) in the ISO 8601:2000 standard<br>format (+hhmm or -hhmm). For example, -0430 means 4 hours 30 minutes behind UTC (west<br>of Greenwich). If InterSystems IRIS cannot determine the time zone, it ignores the %z code in<br>the time stamp specification string. |
| %#z | Time zone as an offset from Universal Time Coordinated (UTC) in hours with leading +/- and<br>without leading zeros. Trailing decimals may appear. For example, -4.5 means 4 hours 30<br>minutes behind UTC (that is, west of Greenwich). If InterSystems IRIS cannot determine the time<br>zone, it ignores the %#z code in the time stamp. |
| %+(nn) | Inserts a counter and tests for filename uniqueness on a local file (not FTP) where nn is a string<br>of alphanumerics and other characters.The alphanumeric characters in the string are incremented<br>from the right-most character. Nonalphanumeric characters are included unchanged in the output<br>file specification. Numeric characters are incremented from 0 to 9 and alphabetic characters are<br>incremented from a to z or from A to Z.<br>For example, if the filename string specification is “%f %+(1)” and the input file is “NewFile.txt”,<br>_<br>then InterSystems IRIS first checks if “NewFile.txt 1” exists. If it exists, it checks “NewFile.txt 2”<br>_ _<br>through “NewFile.txt 9” and then “NewFile.txt 10” and so on. It creates the file with the first file-<br>_ _<br>name that doesn’t yet exist.<br>If the filename string is “%f %+(a.1), it first increments the 1 digit and then, after reaching 9, it<br>_<br>increments the a; first testing the strings “NewFile.txt a.1” through “NewFile.txt a.9” and then<br>_ _<br>“NewFile.txt b.0” through “NewFile.txt b.9” and then “NewFile.txt c.0” and so on. After it reaches<br>_ _ _<br>“NewFile.txt z.9”, it prepends an 1 to the string. In this case, it tests “NewFile.txt 1a.0” next.<br>_ _<br>Typically, the counter is used in conjunction with a timestamp to reduce the possibility that file-<br>names are duplicates even if they are created with the same timestamp. Combining a timestamp<br>with a counter makes it extremely unlikely that filename collisions will occur.<br>You can use the %+ counter specification only once within a filename specification.<br>The counter format can be modified by inserting any of the following symbols between the percent<br>sign and the plus sign:<br>• Dollar sign ($)—Allows the counter to be used for remote FTP filenames. Always increment<br>a static counter and use the resulting value. For local files, the uniqueness check is then<br>made.<br>• Exclamation point (!)—Only append the counter if the filename without the counter would<br>not be unique.<br>• Number sign (#)—Omit leading zeroes and omit leading a’s if they are not required to make<br>a unique filename.<br>If the dollar sign ($) is not specified, the counter always restarts from the initial value specified<br>in nn. If used with a timestamp, the counter is typically incremented a small number of times<br>before a new timestamp value ensures uniqueness. If you are using the counter without a<br>timestamp and expect it to be incremented many times, you should specify the dollar sign to<br>avoid continually rechecking the filenames that you have already created.<br>Consider the format “%#F %Q %+(a0)%$f”. If the input filename is “NewFile.txt” and three files<br>_ _<br>are created with the same timestamp, these files are named:<br>• NEWFILE 2014-09-12 16.43.15.895 a0.txt<br>_ _ _<br>• NEWFILE 2014-09-12 16.43.15.895 a1.txt<br>_ _ _<br>• NEWFILE 2014-09-12 16.43.15.895 a2.txt<br>_ _ _ |
| %% | Literal % percent sign |
| %( | Literal ( left parenthesis |
| %<br>_ | Reserved token (do not use). This sequence passes through unchanged. |

The previous table describes all the format codes that you can use when specifying time stamps for use with an inbound or outbound file adapter. These codes conform to POSIX, IEEE, and ISO standards for time format codes. The following table lists the time stamp format codes that do not conform to these standards, or that conform to other standards.

| Symbol | Unique Meaning Within a Filename Specification |
| --- | --- |
| %# | ®<br>InterSystems IRIS supports (and extends) certain Microsoft extended semantics, such as the<br>%# prefix. |
| %c | This indicates the InterSystems IRIS time stamp provided by the local machine. |
| %E | InterSystems IRIS does not support the %E code. |
| %F | InterSystems IRIS supports %F as an uppercase replacement string, not an ISO format date.<br>InterSystems IRIS supports the ISO format date as %q(2) or %Q(2). |
| %K(n) | The user defines the time zone by providing the %K(n) code at the beginning of the file<br>specification string.The %K(n) code produces no output, but specifies a base time zone to convert<br>to before formatting the time stamp. |
| %L(n) | The user defines the locale by providing the %L(n) code at the beginning of the file specification<br>string. The %L(n) code produces no output, but specifies a base locale to use with<br>locale-dependent format codes. |
| %O | InterSystems IRIS does not support the %O code. |
| %P | InterSystems IRIS defines this code as uppercase AM or PM. |
| %q,%Q | InterSystems IRIS defines some of these codes according to standards other than POSIX, IEEE,<br>or ISO, such as HL7 or ODBC. |
| %( | InterSystems IRIS defines this code as a literal ( character. |
