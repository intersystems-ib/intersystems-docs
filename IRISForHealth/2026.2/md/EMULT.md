---
id: EMULT
title: Monitoring Multiple Productions
product: IRISForHealth
version: 2026.2
release: Version 2026.2
doc_date: 2026-09-09
pages: 24
source_pdf: PDF/pdfs.zip!pdfs/pdfs/EMULT.pdf
source_url: "https://docs.intersystems.com/irisforhealth20262/csp/docbook/DocBook.UI.Page.cls?KEY=EMULT"
generated_by: pdf2md.py 1.0.0
---

# Monitoring Multiple Productions

## Contents

- [1 Options for Monitoring Multiple Productions](#1-options-for-monitoring-multiple-productions)
  - [1.1 Background](#EMULT_intro_why)
  - [1.2 Production System Monitor](#EMULT_intro_prodsysmon)
  - [1.3 Enterprise Monitor](#EMULT_intro_entmon)
  - [1.4 Enterprise Message Viewer](#EMULT_intro_emv)
  - [1.5 Enterprise Message Bank](#EMULT_intro_bank)
  - [1.6 Comparison of Options](#EMULT_intro_compare)
- [2 Production System Monitor](#2-production-system-monitor)
  - [2.1 General Notes](#EMULT_system_notes)
  - [2.2 Accessing the Production System Monitor](#EMULT_system_accessing)
  - [2.3 Production Throughput](#EMULT_system_throughput)
  - [2.4 Production Jobs](#EMULT_system_jobs)
  - [2.5 System Time](#EMULT_system_system_time)
  - [2.6 System Usage](#EMULT_system_system_usage)
  - [2.7 Production Queues](#EMULT_system_ensemble_queues)
  - [2.8 Errors and Alerts](#EMULT_system_errors_and_alerts)
  - [2.9 Licensing](#EMULT_system_licensing)
  - [2.10 Task Manager](#EMULT_system_task_manager)
  - [2.11 See Also](#EMULT_system_seealso)
- [3 Creating Client Configurations](#3-creating-client-configurations)
  - [3.1 Introduction](#EMULT_configclients_intro)
  - [3.2 Creating a Client Configuration](#EMULT_configclients_config)
  - [3.3 See Also](#EMULT_configclients_seealso)
- [4 Setting Up the Enterprise Monitor](#4-setting-up-the-enterprise-monitor)
  - [4.1 Basic Setup](#EMULT_configentmon_def)
  - [4.2 Configuring Enterprise Monitor Roles](#EMULT_configentmon_roles)
  - [4.3 Troubleshooting](#EMULT_configentmon_troubleshooting)
  - [4.4 See Also](#EMULT_configentmon_seealso)
- [5 Using the Enterprise Monitor](#5-using-the-enterprise-monitor)
  - [5.1 General Notes](#EMULT_enterprise_notes)
  - [5.2 Accessing the Enterprise Monitor](#EMULT_enterprise_accessing)
  - [5.3 Using the Enterprise Monitor](#EMULT_enterprise_using)
  - [5.4 See Also](#EMULT_enterprise_seealso)
- [6 Setting Up the Enterprise Message Viewer](#6-setting-up-the-enterprise-message-viewer)
  - [6.1 Basic Setup](#EMULT_setupemv_basic)
  - [6.2 See Also](#EMULT_setupemv_seealso)
- [7 Using the Enterprise Message Viewer](#7-using-the-enterprise-message-viewer)
  - [7.1 Accessing the Enterprise Message Viewer](#EMULT_emv_accessing)
  - [7.2 Specifying a Query](#EMULT_emv_query)
  - [7.3 Working with the Search Results](#EMULT_emv_search)
  - [7.4 See Also](#EMULT_emv_seealso)

<a id="EMULT_intro"></a>

## 1 Options for Monitoring Multiple Productions

This page provides an overview of ways to monitor multiple productions.

<a id="EMULT_intro_why"></a>

### 1.1 Background

In some cases, an overall business process spans multiple productions. Although a namespace can have only a single production, you can have multiple productions in combination as follows:

- Multiple namespaces running on a single instance of InterSystems IRIS®, each with its own production.
- Multiple instances of InterSystems IRIS running on a single system.
- Multiple systems, each running an instance of InterSystems IRIS.

> [!NOTE]
> InterSystems recommends that you use different namespace names for each production, even if they are running on separate InterSystems IRIS instances or on separate systems.

In such cases, it is useful to be able to monitor multiple productions side by side and see messages from multiple productions.

<a id="EMULT_intro_prodsysmon"></a>

### 1.2 Production System Monitor

The [Production System Monitor](#EMULT_system) provides a high-level view of the state of your system, across all namespaces on a single instance.

<a id="EMULT_intro_entmon"></a>

### 1.3 Enterprise Monitor

The [Enterprise Monitor](#EMULT_enterprise) displays the overall status of multiple running productions. The monitored productions can be running in different namespaces on the same InterSystems IRIS instance, running on multiple InterSystems IRIS instances on the same system, running on multiple systems, or running on any combination of these.

<a id="EMULT_intro_emv"></a>

### 1.4 Enterprise Message Viewer

The [Enterprise Message Viewer](#EMULT_emv) allows you to search for and view messages from multiple productions, without the need to store the messages centrally. It sends the search query to each production, and the productions return the messages that match the query to the Enterprise Message Viewer.

<a id="EMULT_intro_bank"></a>

### 1.5 Enterprise Message Bank

The [Enterprise Message Bank](EBANK.md#EBANK_intro) allows you to store messages from one or more productions in a central repository, where they can be stored, analyzed, and processed in other ways.

The Message Bank also stores Event Log and search table entries from the participating productions.

The Message Bank can require substantial resources. However, having messages retained centrally in the Message Bank means that you may be able to purge them in the originating productions.

<a id="EMULT_intro_compare"></a>

### 1.6 Comparison of Options

| Option | Productions | Setup | Notes |
| --- | --- | --- | --- |
| Production Only within the same None Shows high-level information<br>Monitor instance (not messages)<br>Enterprise Can be on the same Requires setup on the Shows high-level information<br>Monitor instance or elsewhere Enterprise Monitor system (not messages); includes<br>option to define roles so<br>users of this monitor can see<br>only part of the data<br>Enterprise Can be on the same Requires setup on the Shows only basic<br>Message instance or elsewhere Enterprise Message Viewer information about messages.<br>Viewer system Does not provide a resend<br>option.<br>Enterprise Can be on the same Requires setup on the Shows complete messages.<br>Message Bank instance or elsewhere Enterprise Message Bank Provides resend option.<br>and on the Message Bank Also contains Event Log<br>client systems items and search table<br>entries from client systems.<br>More resource-intensive<br>than other options. |  |  |  |

When considering the Enterprise Message Viewer and the Enterprise Message Bank options, note these differences:

- The Enterprise Message Bank contains an independent copy of each message, and the Enterprise Message Bank has retention policies that are independent of the policies on the systems running the business productions. Consequently, even if the original message is purged, the copy can still be available on the Enterprise Message Bank.
- The Enterprise Message Viewer displays basic information about the message as well as the values in columns specified in the query. You cannot view the complete message or resend a message from the Enterprise Message Viewer. In order to access the message, you can follow a link in the Enterprise Message Viewer and open a Message viewer on the InterSystems IRIS instance running the production.

  In contrast, the Enterprise Message Bank provides access to the complete message. It is possible to resend a message directly from the Enterprise Message Bank. You cannot resend a message from the Enterprise Message Viewer but can resend a message after following the link to the system running the production.

<a id="EMULT_system"></a>

## 2 Production System Monitor

This page describes how to use the Production System Monitor, which provides a high-level view of the state of your system, across all namespaces, on a single instance.

<a id="EMULT_system_notes"></a>

### 2.1 General Notes

For information on starting and stopping productions, see [Managing Productions](EGMG.md). Note that for a live, deployed production, InterSystems recommends that you use the [auto-start](EGMG.md#EGMG_autostart) option.

If a production is Suspended or Troubled, see [Correcting Production Problem States](EMONITOR.md#EMONITOR_production_problem_states).

<a id="EMULT_system_accessing"></a>

### 2.2 Accessing the Production System Monitor

To access the Production System Monitor:

1. Log in to the Management Portal for the system you want to examine.
2. Select **Interoperability** > **Monitor** > **System Monitor**.

<a id="EMULT_system_throughput"></a>

### 2.3 Production Throughput

The **Production Throughput** table provides information about the throughput of productions in all namespaces. The table lists the following values:

- **Productions Running**—Number of productions that are currently running.
- **Productions Suspended or Troubled**—Number of productions that are currently suspended or troubled.

  If a production is Suspended or Troubled, see [Correcting Production Problem States](EMONITOR.md#EMONITOR_production_problem_states).

- **Incoming Messages in Last 30 Seconds**—Number of messages received by business services in the last 30 seconds.
- **Last Incoming Message**—Date and time of last message received by any business service.
- **Outgoing Messages in Last 30 Seconds**—Number of messages processed by business operations in the last 30 seconds.
- **Last Outgoing Message**—Date and time of last message processed by any business operation.

<a id="EMULT_system_jobs"></a>

### 2.4 Production Jobs

The **Production Jobs** table provides information about the jobs associated with the currently running productions in all namespaces. The table lists the following values:

- **Total System Processes**—Number of system processes that are currently active, including processes that are not specifically associated with productions.

  If you click **Total System Processes** and then click the link at the bottom of the page, InterSystems IRIS® data platform displays the **System Operation** > **Processes** page. For information, see Controlling InterSystems IRIS Processes.

- **Active Production Jobs**—Number of production jobs that are currently active.
- **Visiting Production Jobs**—Number of jobs outside of production that are currently invoking InterSystems IRIS code.
- **Most Active Processes**—Displays a table of the processes that have the highest number of recently executed commands, across all namespaces, including processes that are not specifically associated with productions. **PID** is the process ID, and **Commands** is the number of recently executed commands.

Also see [Diagnosing Problems with Jobs](EMONITOR.md#EMONITOR_production_jobs_diagnosing).

<a id="EMULT_system_system_time"></a>

### 2.5 System Time

The **System Time** table provides the same information as in the **System Time** table of the **System Operation** > **System** **Dashboard** page. See Monitoring System Dashboard Indicators.

If you click a row in this table and then click the link at the bottom of the page, InterSystems IRIS displays the **System** **Operation** > **System Dashboard** page.

<a id="EMULT_system_system_usage"></a>

### 2.6 System Usage

The **System Usage** table provides a subset of the information in the **System Usage** table of the **System Operation** > **System** **Dashboard** page. See Monitoring System Dashboard Indicators.

If you select a row in this table and then click the link at the bottom of the page, InterSystems IRIS displays one of the following pages, as appropriate for the row you selected:

- **System Operation** > **Databases**
- **System Operation** > **Journals**
- **System Operation** > **Locks**

<a id="EMULT_system_ensemble_queues"></a>

### 2.7 Production Queues

The **Production Queues** table provides information about production queues in all namespaces. The table lists the following values:

- **Active Queues**—Count of currently active production queues.
- **Most Active Queues**—Displays a table of the queues that have the largest number of unprocessed messages. In this table, **Messages** is the count of messages in the given queue.

Also see [Diagnosing Problems with Queues](EMONITOR.md#EMONITOR_production_queues_diagnosing).

<a id="EMULT_system_errors_and_alerts"></a>

### 2.8 Errors and Alerts

The **Errors and Alerts** table provides information about errors and alerts. The table lists the following values:

- **Serious System Alerts**—Number of serious system-level alerts that have been raised.
- **Production Alerts**—Number of serious Production alerts that have been raised.
- **Production Errors**—Number of application errors that have been logged.

For information on configuring a production to send alerts, see [Configuring Alerts](ECONFIG.md#ECONFIG_alerts).

<a id="EMULT_system_licensing"></a>

### 2.9 Licensing

The **Licensing** table provides the same information that is shown in the **Licensing** table of the **System Operation** > **System** **Dashboard** page. See Monitoring System Dashboard Indicators.

If you select a row in this table and then click the link at the bottom of the page, InterSystems IRIS displays the **System** **Operation** > **License Usage** page **Summary**.

<a id="EMULT_system_task_manager"></a>

### 2.10 Task Manager

The **Task Manager** table provides the same information that is shown in the **Task Manager** table of the **System Operation** > **System Dashboard** page. See Monitoring System Dashboard Indicators.

If you select a row in this table and then click the link at the bottom of the page, InterSystems IRIS displays the **System** **Operation** > **Task Manager** > **Upcoming Tasks** page.

<a id="EMULT_system_seealso"></a>

### 2.11 See Also

- [Options for Monitoring Multiple Productions](#EMULT_intro)

<a id="EMULT_configclients"></a>

## 3 Creating Client Configurations

On systems with the [Enterprise Monitor](#EMULT_configentmon), [Enterprise Message Viewer](#EMULT_setupemv), and the [Enterprise Message Bank](EBANK.md#EBANK_intro), you must create client configurations that describe how to access [the client productions](#EMULT_configclients_config) that you are monitoring or whose messages you are viewing.

<a id="EMULT_configclients_intro"></a>

### 3.1 Introduction

The Enterprise Monitor, Enterprise Message Viewer, and the Enterprise Message Bank all communicate with client productions. To make this possible, the same namespace must define a configuration for each client.

Client productions are called *Enterprise Systems*.

<a id="EMULT_configclients_config"></a>

### 3.2 Creating a Client Configuration

To create a client configuration:

1. Log in to the Management Portal on the instance that is running the Enterprise Message Bank, Enterprise Message Viewer, or Enterprise Monitor.
2. Switch to the namespace that needs access to the client systems. The client configurations are available only within the namespace where you define them.
3. For each production that you need to access, create production credentials that have an InterSystems IRIS® username

  and password for a user that has sufficient privileges to access the production.

  For information, see [Defining Credentials](ECONFIG.md#ECONFIG_reusable_credentials).

4. For each production that you need to access, if needed, create a TLS configuration to connect to this client production.

  For information, see InterSystems TLS Guide.

5. Click **Interoperability** > **Configure** >  **Enterprise Systems**. InterSystems IRIS then displays the list of client configurations that are currently defined within this namespace.

> **Figure 1** — image omitted (see PDF page 14)

6. Click **New Connection**.

  The page then displays an editing area.

7. Enter the following information:
  - **Name**—A convenient short name for this client production. You must specify a value if you want to resend messages to this production.
  - **Web IP Address**—The server IP address *and* the web server port used by InterSystems IRIS on that server (separated by a colon). For example: `enserver1:80`
  - **Namespace**—Namespace in which the client production is running.
  - **Queue Threshold**—The threshold for queues for the Enterprise Monitor.
  - **Service Web Application Path**—The name of the default web application for the given namespace, followed by a slash (`/`), as defined on the client system. Leave blank to use the default `/csp/namespace/`, which is the usual web application name for IRIS installations. For IRIS for Health, Health Connect, or HealthShare instances, the usual web application name is instead `/csp/healthshare/namespace/services/`.

    If you are not certain what to use, an administrator of the target system can check the web application name.

  - **SOAP Credentials**—Credentials to use for accessing the system. Select the production credentials created previously.
  - **SSL Configuration**—TLS configuration to use for viewing messages with the Enterprise Message Viewer or for resending messages from the Enterprise Message Bank.
8. Click **Save**.
9. To edit or delete an existing entry, select **edit** or **delete**.

> [!NOTE]
> If you are using the Enterprise Message Bank, when the Message Bank receives a message from a new namespace, it creates an entry for that system. You can edit this entry to add a name, the SOAP credentials, and the TLS configuration so that you can resend messages to this system.

<a id="EMULT_configclients_seealso"></a>

### 3.3 See Also

- [Options for Monitoring Multiple Productions](#EMULT_intro)
- [Setting Up the Enterprise Monitor](#EMULT_configentmon)
- [Setting Up the Enterprise Message Viewer](#EMULT_setupemv)
- [Setting Up the Enterprise Message Bank](EBANK.md#EBANK_setup)

<a id="EMULT_configentmon"></a>

## 4 Setting Up the Enterprise Monitor

This page describes how to set up the [Enterprise Monitor](#EMULT_intro).

<a id="EMULT_configentmon_def"></a>

### 4.1 Basic Setup

In the namespace where you want to define the Enterprise Monitor:

1. Create [client configurations](#EMULT_configclients) to enable connections to each production that you are monitoring.
2. Create a production where the production class is `Ens.Enterprise.Production` or a subclass of that class. You can create the production in an IDE or create it using the Management Portal and then edit it in an IDE as follows:
  a. In an IDE, open the class that defines the production.
  b. Replace the class `Ens.Production` with `Ens.Enterprise.Production`. For example, if the class definition is

    `Class EMon.EntMonitorProd Extends Ens.Production`

    Edit it so that the class extends `Ens.Enterprise.Production` so that it appears as:

    `Class EMon.EntMonitorProd Extends Ens.Enterprise.Production`

  c. Compile the class.
3. Add the `Ens.Enterprise.MonitorService` business service to the production and enable it.

  Do not use the similarly named `Ens.MonitorService`.

4. Start the production.
5. Optionally, define [Enterprise Monitor Roles](#EMULT_configentmon_roles) so that users of the Enterprise Monitor are able to see only specific configuration items.
6. Verify that the Enterprise Monitor is working:
  a. In the namespace where you defined the production, click **Interoperability** > **Monitor** > **Enterprise Monitor**.
  b. If you do not see a green bar for each client production, see [Troubleshooting](#EMULT_configentmon_troubleshooting).

<a id="EMULT_configentmon_roles"></a>

### 4.2 Configuring Enterprise Monitor Roles

You can limit the production components that are visible in the Enterprise Monitor based on the roles of the current user and the categories specified in the production configuration for the component. When a user displays the Enterprise Monitor, it checks if the user has any roles specified in the Enterprise Monitor Roles. If none of the roles match, the Enterprise Monitor displays information about all the components in the productions. If one or more of the roles match, the Enterprise Monitor displays information about components that have one of the specified categories.

To add new roles or edit an existing role, select **Enterprise Monitor Roles** on the Enterprise Monitor. The following illustrates the Enterprise Monitor Roles page:

> **Figure 2** — image omitted (see PDF page 16)

To add a new role, select **New Role**. To edit or delete a role, select **edit** or **delete**. When you enter the role and category, the form does not list the existing roles or categories. You must know these and enter them as text. Once you have entered a category, it is available as a check box when you add or edit a role.

<a id="EMULT_configentmon_troubleshooting"></a>

### 4.3 Troubleshooting

If the Enterprise Monitor is not working, this troubleshooting list may help you resolve the problem:

- If the Enterprise Monitor displays a message with “No Message Bank or Enterprise Production is running in this namespace”, then ensure that the Enterprise Monitor production is running.

  The specific message is as follows:

  ```
  Not currently collecting monitor data from configured client systems - No Message Bank or Enterprise
   Production is running in this namespace (EMONITOR) on machine testmachine6070:
  ```

- If the Enterprise Monitor displays a message with “Not currently collecting monitor data from configured client systems,” that indicates that the Enterprise Monitor production is not based on the correct superclass. This production must be based on the `Ens.Enterprise.Production` class. To fix this problem, edit the production in an IDE and change the class that it extends. Then compile the class and stop and restart the production.

  The specific message is as follows:

  ```
  Not currently collecting monitor data from configured client systems - No Message Bank or Enterprise
   Production is running in this namespace (EMONITOR) on machine testmachine6070:
  ```

- If the Enterprise Monitor does not display an error message but the clients are not being polled and the data is not being updated:

  Ensure that the Enterprise Monitor production contains the `Ens.Enterprise.MonitorService` business service and that it is enabled.

- If you observe an error where a non-functioning login screen appears in the Enterprise Monitor instead of an embedded graph, change your configuration to use https rather than http. In addition, set the web application’s **Session Cookie** **Label** setting to **None**. You can access your web application’s settings from **System Administration** > **Security** > **Applications** > **Web Applications**.
- If the Enterprise Monitor is unable to access a specific client production, double check the connection details for that client.

<a id="EMULT_configentmon_seealso"></a>

### 4.4 See Also

- [Options for Monitoring Multiple Productions](#EMULT_intro)
- [Using the Enterprise Monitor](#EMULT_enterprise)

<a id="EMULT_enterprise"></a>

## 5 Using the Enterprise Monitor

This page describes how to access and use the Enterprise Monitor, which displays the overall status of multiple running productions.

<a id="EMULT_enterprise_notes"></a>

### 5.1 General Notes

You must have the following permissions to use the Enterprise Monitor:

- Use access to `%Ens_Dashboard`
- Use access to `%Ens_Portal`, or use access to the resource required to run the web application that corresponds to the namespace associated with the Enterprise Monitor
- Read access to the database that corresponds to the production associated with the Enterprise Monitor

For more information, see [Controlling Access to Management Portal Functions](EGMG.md#EGMG_security).

<a id="EMULT_enterprise_accessing"></a>

### 5.2 Accessing the Enterprise Monitor

To access the Enterprise Monitor:

1. Log on to the Management Portal for the instance that is running the Enterprise Monitor.
2. Switch to the namespace in which the Enterprise Monitor is defined.
3. Click **Interoperability** > **Monitor** > **Enterprise Monitor**. Note that this menu item is only visible in a namespace that has [client configurations](#EMULT_configclients).

<a id="EMULT_enterprise_using"></a>

### 5.3 Using the Enterprise Monitor

The Enterprise Monitor displays a line for each monitored system. For example, the following Enterprise Monitor is monitoring four systems:

> **Figure 3** — image omitted (see PDF page 20)

The Enterprise Monitor displays the following information for each system:

- Bar graph—Indicates the status of the configuration items of the production. The green, red, and yellow indicate the percentage of the items in each state. Green indicates the items that are active and running correctly; yellow indicates the items that are inactive; and red indicates the items that have encountered an error. If you hover over the bar graph, the pop-up text displays the number of items in each state.
- **Client Name**—Name defined by the applicable [client configuration](#EMULT_configclients).
- **Queued**—Specifies the total number of messages currently waiting in queues. If you have set the queue threshold and the number of messages exceeds the threshold, the number is displayed in red. If the number exceeds 85% of the threshold, it is displayed in yellow. If the number is below 85% of the threshold, it is displayed in green. If no threshold is specified, the queue number is displayed in black.
- **Status**—Indicates the status of the productions: running, stopped, suspended, or troubled.
- **Production Name**—Displays the production name. If you click on this link, the Enterprise Monitor opens the Production Configuration page on this system.
- **System Management Portal**—Displays the system name and namespace of the system. If you click on this link, the Enterprise Monitor opens the InterSystems IRIS management portal on the system.
- **Start Time**—Displays the date and time that the InterSystems IRIS instance was started if it is currently running.
- **UpdateReason**—Specifies the reason that the production configuration was last updated.
- **WebIPAddress**—Specifies the system name and port number.
- **Namespace**—Specifies the namespace of the system.

If you click on an item in the Enterprise Monitor that is not a link, the Enterprise Monitor displays the production monitor for that system. For information on the Production Monitor, see [Monitoring a Production](EMONITOR.md#EMONITOR_production).

For information on starting and stopping productions, see [Managing Productions](EGMG.md). Note that for a live, deployed production, InterSystems recommends that you use the [auto-start](EGMG.md#EGMG_autostart) option.

If a production is Suspended or Troubled, see [Correcting Production Problem States](EMONITOR.md#EMONITOR_production_problem_states).

<a id="EMULT_enterprise_seealso"></a>

### 5.4 See Also

- [Options for Monitoring Multiple Productions](#EMULT_intro)
- [Setting Up the Enterprise Monitor](#EMULT_configentmon)

<a id="EMULT_setupemv"></a>

## 6 Setting Up the Enterprise Message Viewer

This page describes how to set up the [Enterprise Message Viewer](#EMULT_intro).

<a id="EMULT_setupemv_basic"></a>

### 6.1 Basic Setup

In the namespace where you want to define the Enterprise Message viewer:

1. Create [client configurations](#EMULT_configclients) to enable connections to each production whose messages you want to view.
2. Optionally create a production where the production class is `Ens.Enterprise.Production` or a subclass of that class. You can create the production in an IDE or create it using the Management Portal and then edit it in an IDE as follows:
  a. In an IDE, open the class that defines the production.
  b. Replace the class `Ens.Production` with `Ens.Enterprise.Production`. For example, if the class definition is

    `Class EMon.EntMonitorProd Extends Ens.Production`

    Edit it so that the class extends `Ens.Enterprise.Production` so that it appears as:

    `Class EMon.EntMonitorProd Extends Ens.Enterprise.Production`

  c. Compile the class.
3. If you created a production in the previous step, also add the `Ens.Enterprise.MonitorService` business service to the production and enable it.

  Do not use the similarly named `Ens.MonitorService`.

  Steps 2 and 3 enable the Enterprise Message viewer to have correct links for the Message Viewer.

4. Define all classes that you will be using in search criteria. These classes are the ones that define the body parts and search tables in the production messages.
5. Start the production.

<a id="EMULT_setupemv_seealso"></a>

### 6.2 See Also

- [Options for Monitoring Multiple Productions](#EMULT_intro)
- [Creating Client Configurations](#EMULT_configclients)
- [Using the Enterprise Message Viewer](#EMULT_emv)

<a id="EMULT_emv"></a>

## 7 Using the Enterprise Message Viewer

This page describes how to use the Enterprise Message Viewer, which allows you to search for and view messages from multiple productions, without the need to store the messages centrally.

<a id="EMULT_emv_accessing"></a>

### 7.1 Accessing the Enterprise Message Viewer

To access the Enterprise Message Viewer:

1. Log on to the Management Portal for the instance that is running the Enterprise Message Viewer.
2. Switch to the namespace in which the Message Viewer is defined.
3. Click **Interoperability** > **View** > **Enterprise Messages**.

Alternatively, click **Interoperability** > **Configure** > **Enterprise Systems** and then click the **Enterprise Message Viewer** link.

<a id="EMULT_emv_query"></a>

### 7.2 Specifying a Query

To specify a query in the Enterprise Message Search, you can enter any of the following:

- **Sort Order**—Specifies whether the messages should be stored newest or oldest first.
- **Page Size** and number—Specifies the number of messages to display on a page and the page to display.
- **Time Format**—Specifies whether the time or time and date are displayed.
- **Basic Criteria**—Provides the basic selection criteria.
  - **Status**—Specifies whether all messages are to be selected or only messages with the specified status, such as suspended messages.
  - **Type**—Specifies whether session start messages, request messages, response messages, or all messages are to be selected.
  - **Start Time** and **End Time**—Specifies the range of date-times of the messages to be selected.
  - **Start ID** and **End ID**—Specifies the range of message IDs that are to be selected. Since each system numbers messages independently, these criteria are typically only useful when you are searching for messages from a single system.
  - **Source**—Specifies the name of the production component that originates the message. Typically, this is a business service or business process. By default, messages from all sources are included in the selection.
  - **Target**—Specifies the name of the production component that is the target of the message. Typically, this is a business process or business operation. By default, messages to all targets are included in the selection.
  - **Maximum Rows**—Specifies the maximum number of messages that each system should return to the Enterprise Message Viewer.
  - **Query Timeout**—Specifies the number of seconds to wait for the systems to respond to the query. A value of zero specifies that there is no timeout period. The query timeout can be specified to 1/100th of a second precision.
- **Enterprise Clients**—Specifies which systems should be queried. Check the box for each system that you want to query. The systems listed are the ones specified in [Creating Client Configurations](#EMULT_configclients).
- **Extended Criteria**—Allows you to specify queries, which can be combined with the AND and OR operators. The query form specifies:
  - **Enable Criterion**—Specifies whether this element of the query is active.
  - **Criterion Type**—Specifies whether this element of the query is on the **HeaderField**, **BodyProperty**, **SearchTableField**, **VDocSegmentField**, **VDocPropertyPath**, or an **OR** operation combining the previous element of the query with the next element of the query.
  - **Class**—Is dependent on the criteria type and the types defined on the Enterprise Message Viewer system. Note that you do not have access to classes defined on the systems running the productions that are not also defined on the Enterprise Message Viewer system.
  - **Conditions**—Specify one or more conditions of the query. The fields of the conditions form are determined by the criterion type.
  - **Display Values**—Specify one or more fields to display in the results but that are not part of the selection criteria.
- **Saved Searches**—Allows you to save the current search or retrieve a saved search.

<a id="EMULT_emv_search"></a>

### 7.3 Working with the Search Results

The Enterprise Message Viewer displays a page of the search results. You can page through the results with the **Next** and **Previous** buttons. You can examine the information about the message that was included in the search results or you can click the system name in the first column, which is a link to the Message Viewer on the system that runs the business production. You may be prompted for username and password to log onto the system. The link opens the Message Viewer on the system but does not select the individual message that you were examining on the Enterprise Message Viewer. You can use the message ID to search for the message.

<a id="EMULT_emv_seealso"></a>

### 7.4 See Also

- [Options for Monitoring Multiple Productions](#EMULT_intro)
- [Setting Up the Enterprise Message Viewer](#EMULT_setupemv)
