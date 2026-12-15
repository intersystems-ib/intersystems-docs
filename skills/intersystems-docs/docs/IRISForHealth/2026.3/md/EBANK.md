---
id: EBANK
title: Enterprise Message Bank
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 18
source_pdf: PDF/pdfs.zip!pdfs/pdfs/EBANK.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=EBANK"
generated_by: pdf2md.py 1.0.0
---

# Enterprise Message Bank

## Contents

- [1 Introduction to the Enterprise Message Bank](#1-introduction-to-the-enterprise-message-bank)
  - [1.1 Comparison to Enterprise Message Viewer](#EBANK_intro_compare)
- [2 Setting Up the Enterprise Message Bank](#2-setting-up-the-enterprise-message-bank)
  - [2.1 Basic Setup](#EBANK_setup_basic)
  - [2.2 Configuring the Message Bank TCP Service](#EBANK_setup_config)
  - [2.3 Adding a Message Bank Helper Class](#EBANK_setup_helper)
  - [2.4 Notes about the Message Bank](#EBANK_setup_notes)
  - [2.5 See Also](#EBANK_setup_seealso)
- [3 Configuring the Message Bank Clients](#3-configuring-the-message-bank-clients)
  - [3.1 Enabling Access to %CSP.Monitor. Classes](#EBANK_clientsetup_enablemon)
  - [3.2 Configuring a Client Production to Send Messages](#EBANK_clientsetup_config)
    - [3.2.1 Configuring Settings for a Message Bank Business Operation](#EBANK_clientsetup_config_settings)
    - [3.2.2 Details for the Archive Items Setting](#EBANK_clientsetup_archiveitems)
  - [3.3 Configuring the Message Bank Link on a Client System](#33-configuring-the-message-bank-link-on-a-client-system)
  - [3.4 See Also](#EBANK_clientsetup_seealso)
- [4 Using the Enterprise Message Bank](#4-using-the-enterprise-message-bank)
  - [4.1 Accessing the Enterprise Message Bank](#EBANK_using_access)
    - [4.1.1 On the Message Bank Server](#EBANK_using_access_on_server)
    - [4.1.2 On a Client System](#EBANK_using_access_on_client)
  - [4.2 Message Bank Pages](#EBANK_using_pages)
  - [4.3 Resending Messages to the Message Bank](#EBANK_using_progsend)
  - [4.4 See Also](#EBANK_using_seealso)

<a id="EBANK_intro"></a>

## 1 Introduction to the Enterprise Message Bank

The Enterprise Message Bank allows you to store messages from one or more productions in a central repository, where they can be stored, analyzed, and processed in other ways.

The Message Bank also stores Event Log and search table entries from the participating productions.

The Message Bank can require substantial resources. However, having messages retained centrally in the Message Bank means that you may be able to purge them in the originating productions.

<a id="EBANK_intro_compare"></a>

### 1.1 Comparison to Enterprise Message Viewer

The [Enterprise Message Viewer](EMULT.md#EMULT_setupemv) is similar in some ways to the Enterprise Message Bank. When considering which to use, note these differences:

- The Enterprise Message Bank contains an independent copy of each message, and the Enterprise Message Bank has retention policies that are independent of the policies on the systems running the business productions. Consequently, even if the original message is purged, the copy can still be available on the Enterprise Message Bank.
- The Enterprise Message Viewer displays basic information about the message as well as the values in columns specified in the query. You cannot view the complete message or resend a message from the Enterprise Message Viewer. In order to access the message, you can follow a link in the Enterprise Message Viewer and open a Message viewer on the InterSystems IRIS instance running the production.

  In contrast, the Enterprise Message Bank provides access to the complete message. It is possible to resend a message directly from the Enterprise Message Bank. You cannot resend a message from the Enterprise Message Viewer but can resend a message after following the link to the system running the production.

<a id="EBANK_setup"></a>

## 2 Setting Up the Enterprise Message Bank

This page describes how to define and configure the Enterprise Message Bank.

<a id="EBANK_setup_basic"></a>

### 2.1 Basic Setup

In the namespace where you want to define the Enterprise Message Bank:

1. Create [client configurations](EMULT.md#EMULT_configclients) to enable connections to each production whose messages and event log entries you want to archive.
2. Create a production where the production class is `Ens.Enterprise.MsgBank.Production` or a subclass of that class. You can create the production in an IDE or create it using the Management Portal and then edit it in an IDE as follows:
  a. Open the class that defines the production.
  b. Replace the class `Ens.Production` with `Ens.Enterprise.MsgBank.Production`. For example, suppose that the class definition is:

    ```objectscript
    Class EMon.MsgBank Extends Ens.Production
    ```

    In this example, edit it to be as follows:

    ```objectscript
    Class EMon.MsgBank Extends Ens.Enterprise.MsgBank.Production
    ```

  c. Compile the class.
3. Add the `Ens.Enterprise.MsgBank.TCPService` business service to the production and enable it. See [Configuring the Message Bank TCP Service](#EBANK_setup_config).
4. Add the `Ens.Enterprise.MonitorService` business service to the production and enable it.

  Do not use the similarly named `Ens.MonitorService`.

5. Optionally [add a message bank helper class](#EBANK_setup_helper) to implement the search capability in the Message Bank.
6. Start the production.
7. Configure the [Message Bank clients](#EBANK_clientsetup) so that they will send messages.

<a id="EBANK_setup_config"></a>

### 2.2 Configuring the Message Bank TCP Service

After defining the Enterprise Message Bank production, you may need to perform additional configuration, described here.

Specifically, the `Ens.Enterprise.MsgBank.TCPService` component on the Message Bank server helps process the incoming messages from the Message Bank client productions. If you have [created client configurations](EMULT.md#EMULT_configclients), the TCPService uses the information that you defined to associate the incoming message with the enterprise system. If you do not identify the enterprise systems, the monitor service identifies the incoming message based on the elements of the message.

There are two cases where there may be conflicting information to identify the enterprise system sending the message:

- If the enterprise system has multiple IP addresses and the system restarts it may be sending messages from a different IP address. To instruct the Message Bank to recognize that these messages are coming from the same enterprise system as the earlier messages, select the **Ignore Client IP Changes** check box on the `Ens.Enterprise.MsgBank.TCPService`.
- Although it is not a recommended configuration, it is possible to terminate an enterprise system and restart a new one with the exact same configuration and name but resetting the message IDs. Since the message IDs are not related to the ones in the messages sent by the previous enterprise system, the Message Bank should treat it as a new enterprise system. In this case you should clear the **Ignore Client IP Changes** check box on the `Ens.Enterprise.MsgBank.TCPService`.

The **Ignore Client IP Changes** check box does not affect how the Message Bank treats enterprise systems that are part of an InterSystems IRIS mirror set (see Mirroring Architecture and Planning).

<a id="EBANK_setup_helper"></a>

### 2.3 Adding a Message Bank Helper Class

The Message Bank data is not stored in the typical `Ens.MessageHeader` class, but is instead based on `Ens.Enterprise.MsgBank.MessageHeader`, which does not have any additional indices associated with it. Consequently, by default, the message bodies cannot be searched.

To make the message bodies searchable, add a helper class. To do so:

1. Create a subclass of `Ens.Enterprise.MsgBank.BankHelperClass` and implement its `OnBankMsg()` method. See the class reference for details on the method.

  The `OnBankMsg()` method specifies any custom processing to perform when inbound messages include a message body.

  In your implementation of this method, you should decide whether to handle messages in process (and possibly reduce the input capacity), or whether the method should asynchronously forward the messages to a secondary process to balance the work more effectively.

2. In the Message Bank production, select the `Ens.Enterprise.MsgBank.TCPService` business service and specify the **Bank** **Helper Class** setting. For the value, use the name of your helper class.

<a id="EBANK_setup_notes"></a>

### 2.4 Notes about the Message Bank

Note the following important characteristics of the Message Bank:

- The Message Bank has no synchronization dependencies for message body classes with the contributing productions; therefore, it receives a serialized form of each message. For virtual document message bodies it reparses the serialized document into an object, and receives and stores the search table entries from the contributing production as well.

  To enable searching by custom schema properties in the Message Bank, make sure to place the custom schema definition in the Message Bank production namespace.

- For uniqueness, the Message Bank production prepends the numeric identifier of client productions to the message IDs.
- The Message Bank page also serves as a portal for viewing the state of multiple client productions and for invoking a resend service on them. For these extra features to work, the Message Bank needs to know the web addresses of the client productions. For details, see [Configuring the Message Bank TCP Service](#EBANK_setup_config).
- The Message Bank mechanisms do not delete the messages from the originating production; you should handle that function with a separate purge process.
- It is possible to replay messages from the Message Bank back into the originating production or another client production. See [Using the Enterprise Message Bank](#EBANK_using).

<a id="EBANK_setup_seealso"></a>

### 2.5 See Also

- [Configuring the Message Bank Clients](#EBANK_clientsetup)
- [Using the Enterprise Message Bank](#EBANK_using)

<a id="EBANK_clientsetup"></a>

## 3 Configuring the Message Bank Clients

This page describes how to configure the client systems that send messages to the [Enterprise Message Bank](#EBANK_setup).

<a id="EBANK_clientsetup_enablemon"></a>

### 3.1 Enabling Access to %CSP.Monitor. Classes

The Enterprise Message Bank requires access to classes in the `%CSP.Monitor.` package on the client systems. On each client system, in the ObjectScript shell, go to the `%SYS` namespace and enter the following command:

```objectscript
 Set ^SYS("Security","CSP","AllowPrefix","<monitor URL>","%CSP.Monitor.") = 1
```

For *<monitor URL>*, The name of the default web application for the given namespace, followed by a slash (`/`), as defined on the client system. Leave blank to use the default `/csp/namespace/`, which is the usual web application name for IRIS installations. For IRIS for Health, Health Connect, or HealthShare instances, the usual web application name is instead `/csp/healthshare/namespace/services/`.

If you are not certain what to use, an administrator of the target system can check the web application name.

Be sure to include the trailing period in `%CSP.Monitor.`

<a id="EBANK_clientsetup_config"></a>

### 3.2 Configuring a Client Production to Send Messages

You must configure each desired client production to send messages to the Message Bank. For each client production, perform the following configuration steps:

1. Add the specialized message bank operation (`Ens.Enterprise.MsgBankOperation`) to the production and configure it as needed.

> [!NOTE]
> For this business host, **Operation Name** must be the Message Bank operation class name. Either leave this blank to use the default class name or enter `Ens.Enterprise.MsgBankOperation`.

  See the following subsection for details on the [settings](#EBANK_clientsetup_config_settings).

2. [Configure the link](#EBANK_clientsetup_link) to the Message Bank.

  Or navigate to the **Interoperability** > **View** >  **Enterprise Message Bank** page. The first time you enter the **Enterprise** **Message Bank** page, InterSystems IRIS prompts you for information to define the link. This information is the same as described earlier.

Now the production is configured to send messages to the Message Bank.

> [!IMPORTANT]
> Although the Enterprise Message Bank can receive messages without having the sending production listed as an enterprise system, it cannot resend messages without access to the credentials. [Creating Client Configurations](EMULT.md#EMULT_configclients) has instructions on enabling access to productions, so that messages can be resent.

<a id="EBANK_clientsetup_config_settings"></a>

#### 3.2.1 Configuring Settings for a Message Bank Business Operation

Configure the following settings specifically for the Message Bank:

**Enable Archiving**

Set to True. This starts messages queuing from all business hosts in the client production. Note that this queueing continues even if you disable the operation and while it is not able to connect to the Message Bank. The operation forwards any queued messages to the Message Bank server whenever it is enabled.

If set to False, the operation does not queue any messages for the Message Bank.

**IP Address**

IP address of the Message Bank production. Note that this does not include the web server port number.

**Port**

TCP port number used by the Message Bank production input service (9192 is the default).

Optionally configure the following additional settings:

**Archive Items**

Controls which messages to send to the Message Bank. The default behavior is to archive everything except scheduler messages as shown by the value:

```
*[*],-Ens.ScheduleService[*],-Ens.ScheduleHandler[*]
```

See the [following subsection](#EBANK_clientsetup_archiveitems).

**Event Log Interval**

How frequently should we check for conforming Event Log events that may need to be forwarded to the Message Bank server. 0 means check only when messages are being forwarded.

**Force Keepalives**

If set to True, send empty event submissions periodically if no conforming events need to be submitted.

**MyForceIPAddr**

IP address to report to the Message Bank server. If you do not specify a value, the business operation queries the local system and reports the local IP address.

You may choose to specify an IP address for several reasons:

- The client machine is a member of a cluster with a common cluster IP address. If you specify the cluster IP address, the Message Bank server responds to the cluster rather than to the client machine.
- The client machine is multi-homed and associated with more than one local IP address. In this situation, you can specify which local IP address the business operation reports to the Message Bank server. Doing so prevents the Message Bank server from generating multiple **Node Id** values for the client machine.

  You can modify the `MyForceIPAddr` setting only from the ObjectScript shell by defining the `MyForceIPAddr` node of the `^Ens.MsgBank` global, for example:

  ```objectscript
  set ^Ens.MsgBank("MyForceIPAddr") = "192.0.2.23"
  ```

  Specifying the `MyForceIPAddr` setting may prevent the Message Bank server from automatically recognizing that a client has been upgraded or otherwise modified. Additionally, the setting may prevent the Message Bank from generating new **Node Id** values for client machines that report the same **Node Id** value. If multiple client machines contribute messages under the same **Node Id**, message ID collisions in the Message Bank repository may occur.

For information on other settings, see the following:

- [Settings in All Productions](ECONFIG.md#ECONFIG_settings).
- [Reference for TCP Adapter Settings](ETCP.md#ETCP_reference). (The `Ens.Enterprise.MsgBankOperation` class uses a TCP adapter and thus inherits settings from it.)

<a id="EBANK_clientsetup_archiveitems"></a>

#### 3.2.2 Details for the Archive Items Setting

The **Archive Items** setting controls which messages the production sends to the Message Bank. It is a comma-separated list of configuration names of items whose messages are to be archived to the Message Bank server.

Archive log events for each item using the following colon-separated syntax:

```
item[evtype1:evtype2:Trace_cat]
```

Within the event type brackets, you can use the following characters in your selection list:

| Pattern<br>character | Placement | Resulting action |
| --- | --- | --- |
| * |  | include all event types |
| - | at the front of an item | exclude the type from archiving entirely |
| ! | at the end of an item | exclude message bodies from archiving |
| $ | at the end of an item | exclude search table entries from archiving |
| - | at the end of an item | exclude message headers from archiving |
| _ | for events of type Trace | optionally used to select a particular category of trace event.<br>Event type Trace without a suffix means Trace events of all<br>categories. |

For example:

- `*[*]`—Archive everything
- `*$[*],Ens.Alert![-*]`—Archive all events, headers, and bodies but not SearchTable entries; but do not archive bodies or events from item `Ens.Alert`.

> [!NOTE]
> InterSystems IRIS only archives trace events if it has logged them. You can use these settings only to restrict which *logged* events get archived, not to archive any events that you did not configure to be logged.

<a id="EBANK_clientsetup_link"></a>

### 3.3 Configuring the Message Bank Link on a Client System

You can configure each applicable client system to include a convenient link to the Message Bank, for easier access. This link does not affect the flow of messages.

To configure this link on a client system:

1. Display the **Interoperability** > **Configure** >  **Message Bank Link** page for the applicable namespace.
2. On this page, provide the following information so the InterSystems IRIS® can connect to the Message Bank (if

  defined):

  - **Web Server IP Address**—Specify the IP address of the machine on which the Message Bank is running.
  - **Web Server Port Number**—Specify the port number used by the web server that is configured for use with InterSystems IRIS on that machine.
  - **Instance Prefix**—Specify the path for the instance of InterSystems IRIS on the web server. Typically, this is not needed on development systems using the private web server. However, this is required if you are using InterSystems Health Connect as the target Message Bank. Also, if you are using a different web server, potentially with other instances of InterSystems IRIS using the same web server, you must specify this prefix so that the Message Bank can construct URLs that connect with the correct InterSystems IRIS instance through the web server.
  - **Message Bank Production Namespace**—Specify the InterSystems IRIS namespace in which the Message Bank production is running.

    If the Message Bank system is running IRIS for Health, Health Connect, or HealthShare, instead use `healthshare/`*namespace*

  - **Use SSL To Connect To The Message Bank Web Server**—Select this to use TLS to connect to the Message Bank.

<a id="EBANK_clientsetup_seealso"></a>

### 3.4 See Also

- [Setting Up the Enterprise Message Bank](#EBANK_setup)
- [Using the Enterprise Message Bank](#EBANK_using)

<a id="EBANK_using"></a>

## 4 Using the Enterprise Message Bank

This page describes how to access and use the Enterprise Message Bank, which is an optional remote archiving facility where you can collect messages, Event Log items, and search table entries from multiple client productions.

<a id="EBANK_using_access"></a>

### 4.1 Accessing the Enterprise Message Bank

<a id="EBANK_using_access_on_server"></a>

#### 4.1.1 On the Message Bank Server

To access the Message Bank pages while on the Message Bank server:

1. Select **Interoperability** > **Configure** > **Enterprise Systems**.
2. Select either **Message Bank Viewer** or **Message Bank Event Log**.

This opens the [Message Bank pages](#EBANK_using_pages) on this server.

<a id="EBANK_using_access_on_client"></a>

#### 4.1.2 On a Client System

To access the Message Bank pages while on a [configured client](#EBANK_clientsetup):

1. Click **Interoperability** > **Configure** > **Message Bank Link**.

  If the client has not yet been configured, the portal instead displays a page where you can specify the details needed to generate this link.

This opens the [Message Bank pages](#EBANK_using_pages) on the Message Bank server.

<a id="EBANK_using_pages"></a>

### 4.2 Message Bank Pages

- The Message Bank Viewer page is similar to the **Message Viewer** page. For general information, see [Viewing Messages](EMONITOR.md#EMONITOR_message) and [Managing Messages](EMONITOR.md#EMONITOR_message_manage).

  On this page, when you [resend](EMONITOR.md#EMONITOR_message_resend) messages, optionally select a value for **Target Client**. By default, the message is sent to its original client, but you *can* send it to a different client.

  To improve efficiency, you can restrict the search to a single client by using the **Message Bank Client** filter. This allows InterSystems IRIS® to optimize searches with filters using message create times by using the system ID index.

- The Message Bank Event Log page is similar to the **Event Log** page. For general information, see [Viewing the Event Log](EMONITOR.md#EMONITOR_event_log).

<a id="EBANK_using_progsend"></a>

### 4.3 Resending Messages to the Message Bank

Via the class `Ens.Enterprise.MsgBank.ClientUtils`, you can resend messages to the Message Bank from a client system. This class includes the following methods:

**QueueForBanking()**

```objectscript
classmethod QueueForBanking(Output headersQueued As %Integer,
                            resultSet As %SQL.StatementResult,
                            startId,
                            endId As %String = "",
                            bankedFilter As %Integer = $$$MsgBankFilterAll,
                            bankOverrideFlags As %Integer = 0,
                            iterationLimit As %Integer = 100000,
                            msgBankOperation As %String = $$$MsgBankOperation) as %Status
```

Sends message headers, optional message bodies, and optional search table entries to a Message Bank. The parameters are as follows:

- *headersQueued*—Returned as output, indicates the number of header-based requests sent in this call.

  A header-based request is any message header or a header and body with optional search table.

- *resultSet*—Optional instance of `%SQL.StatementResult` that includes the column `ID`, which is the ID of message headers to be resent to the Message Bank.
- *startId*—Required if not specifying *resultSet*. This argument specifies the ID of the first message header to resend to the Message Bank.
- *endId*—Optional. This argument specifies the ID of the last message header to resend to the Message Bank. The default is an empty string, which is interpreted as *startId*.
- *bankedFilter*—Optional. This argument enables you to filter the set of messages to resend by whether they were previously sent to the Message Bank. Specify 1 to resend only messages that were previously sent to the Message Bank. Specify 2 to send only messages that were not previously sent to the Message Bank. Specify 3 (the default) to send all messages (no filtering).
- *bankOverrideFlags*—Optional. This argument enables you to filter the set of kinds of entries to resend to the Message Bank. Specify an integer that is the sum of the following settings, as needed:
  - 1 — Resend headers. Note that you must use at least this option.
  - 2 — Resend bodies.
  - 4 — Resend search table entries, if they exist.

    For example, to send headers, bodies, and search table entries, specify this argument as 7 (that is, 1+2+4). Similarly, to send headers and search table entries, but not bodies, specify this argument as 5 (that is, 1+4).

- *iterationLimit*—Optional. This argument limits the number of sequential headers that are examined. Defaults to 100,000.
- *msgBankOperation*—Optional. This argument specifies the name of the banking operation. Defaults to `Ens.Enterprise.MsgBankOperation`.

  To use this method, the caller must have the privilege `%Ens_MsgBank_QueueForBanking:USE`.

**QueueForBankingAsync()**

  ```objectscript
  classmethod QueueForBankingAsync(Output queueToken As %String,
                                   startId As %String = "",
                                   endId As %String = "",
                                   bankedFilter As %Integer = $$$MsgBankFilterAll,
                                   bankOverrideFlags As %Integer = 0,
                                   iterationLimit As %Integer = 100000,
                                   msgBankOperation As %String = $$$MsgBankOperation) as %Status
  ```

  Asynchronous version of the `QueueForBanking()` method; this uses the Work Queue Manager.

  The *queueToken* argument, returned as output, is a secure token that you can use to subsequently attach the work queue to another process. See Detaching and Attaching a Work Queue.

  Other arguments are the same as for `QueueForBanking()`, except that *startId* is required. This method does not support the *resultSet* argument.

<a id="EBANK_using_seealso"></a>

### 4.4 See Also

- [Setting Up the Enterprise Message Bank](#EBANK_setup)
- [Configuring the Message Bank Clients](#EBANK_clientsetup)
- [Viewing Messages](EMONITOR.md#EMONITOR_message)
- [Managing Messages](EMONITOR.md#EMONITOR_message_manage)
- [Viewing the Event Log](EMONITOR.md#EMONITOR_event_log)
