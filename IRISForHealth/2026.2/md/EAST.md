---
id: EAST
title: Routing ASTM Documents in Productions
product: IRISForHealth
version: 2026.2
release: Version 2026.2
doc_date: 2026-09-09
pages: 26
source_pdf: PDF/pdfs.zip!pdfs/pdfs/EAST.pdf
source_url: "https://docs.intersystems.com/irisforhealth20262/csp/docbook/DocBook.UI.Page.cls?KEY=EAST"
generated_by: pdf2md.py 1.0.0
---

# Routing ASTM Documents in Productions

## Contents

- [1 Introduction to ASTM](#1-introduction-to-astm)
  - [1.1 Introduction to ASTM](#EAST_intro_astm)
  - [1.2 InterSystems Support for ASTM Documents](#EAST_intro_astm_as_vdoc)
  - [1.3 ASTM Communication Details](#EAST_intro_communication_details)
  - [1.4 Connecting to a Device Using ASTM Over TCP](#EAST_config_sample)
  - [1.5 Testing an ASTM Interface Without a Device](#EAST_config_example)
- [2 Using the ASTM Schema Structures Page](#2-using-the-astm-schema-structures-page)
- [3 Using the ASTM Document Viewer Page](#3-using-the-astm-document-viewer-page)
- [4 Configuring the Production for ASTM](#4-configuring-the-production-for-astm)
  - [4.1 Adding ASTM Business Services](#EAST_business_service)
    - [4.1.1 Business Service Variation (EOTOPTIONAL)](#EAST_eotoptional)
  - [4.2 Adding ASTM Business Processes](#EAST_routing_process)
  - [4.3 Adding ASTM Business Operations](#EAST_business_operation)
  - [4.4 Connecting the ASTM Business Hosts](#EAST_config_connecting)
  - [4.5 Configuring the Business Hosts](#EAST_config_key_settings)
- [5 Additional Steps for ASTM](#5-additional-steps-for-astm)
  - [5.1 Loading ASTM Schemas into InterSystems Products](#EAST_load_schema)
  - [5.2 Defining Routing Rule Sets for ASTM](#EAST_ruleset)
  - [5.3 Defining DTL Data Transformations for ASTM](#EAST_transformation)
  - [5.4 Defining ASTM Search Tables](#EAST_search_tables)
- [Appendix A: ASTM Classes](#appendix-a-astm-classes)
- [Reference for ASTM Settings](#EAST_reference)
  - [Settings for ASTM Business Services](#EAST_settings_bs)
  - [Settings for ASTM Business Operations](#EAST_settings_bo)
  - [ASTM Escape Sequences](#EAST_escape_sequences)

<a id="EAST_intro"></a>

## 1 Introduction to ASTM

This page introduces ASTM and InterSystems support for ASTM.

<a id="EAST_intro_astm"></a>

### 1.1 Introduction to ASTM

The American Society for Testing and Materials (ASTM) established standards for transferring information between clinical instruments and computer systems. Specification ASTM E1394–97 covers the two-way digital transmission of remote requests and results between clinical instruments and computer systems. It specifies the conventions for structuring the content of the document and for representing the data elements contained within those structures. It does not specify conventions for low-level communications protocols and data transfer requirements. A separate specification, ASTM E1381–02 details a standard for low-level data transfer communications. The InterSystems ASTM package supports both of these standards. For further details, see the web site [`http://www.astm.org/`](https://www.astm.org/).

ASTM has since transferred the responsibility for maintaining these standards to the Clinical and Laboratory Standards Institute (CLSI). You can find more information on these standards at the web site [`http://www.clsi.org`](https://www.clsi.org). InterSystems healthcare products support the following listed standards from both organizations.

The originating standards from ASTM:

- *ASTM E1381-02 Standard Specification for Low-Level Protocol to Transfer Messages Between Clinical Laboratory* *Instruments and Computer Systems (Withdrawn 2002)*
- *ASTM E1394-97 Standard Specification for Transferring Information Between Clinical Instruments and Computer* *Systems (Withdrawn 2002)*

The successor standards from CLSI:

- *LIS01-A2 Specification for Low-Level Protocol to Transfer Messages Between Clinical Laboratory Instruments and* *Computer Systems;Approved Standard - Second Edition*
- *LIS02-A2 Specification for Transferring Information Between Clinical Instruments and Computer Systems; Approved* *Standard- Second Edition*

> [!NOTE]
> For simplicity, in this documentation, *ASTM* refers to all forms of the supported standards.

<a id="EAST_intro_astm_as_vdoc"></a>

### 1.2 InterSystems Support for ASTM Documents

InterSystems healthcare products support ASTM documents as virtual documents. A *virtual document* is a kind of message that InterSystems products parse only partially. This kind of message has the standard production message header and the standard message properties such as `ID`, `Priority`, and `SessionId`. The data in the message, however, is not available as message properties; instead it is stored directly in an internal-use global, for greater processing speed.

InterSystems provides tools so that you can access values in virtual documents, for use in data transformations, business rules, and searching and filtering messages. For background information, see [Using Virtual Documents in Productions](EEDI.md).

<a id="EAST_intro_communication_details"></a>

### 1.3 ASTM Communication Details

ASTM uses half-duplex, asynchronous communication, similar to a citizen’s band radio. Only one party can communicate over the line at a time, but either party can initiate communication over that line. As an exchange begins, if there is contention, the parties negotiate to decide which should send data first. Generally the laboratory device goes first. A device that uses ASTM uses a single TCP socket to communicate with a business service. This single TCP socket is used for communication in both directions between InterSystems products and the device.

For all of these reasons, an ASTM business service must be able to do both of the following:

- Receive transmissions (and send their associated replies) over TCP
- Initiate transmissions (and receive their associated replies) over TCP

This is a departure from the architectural role of a business service, which is *only* to receive documents and return the associated replies. The typical production architecture prohibits a business service from initiating transmissions outside InterSystems products. Replies to received documents are fine, but there is no provision for a business service to initiate an exchange with an entity outside InterSystems products.

To adapt this restriction to ASTM conventions, InterSystems products provide a special-purpose business operation for use with ASTM business services. This business operation identifies the incoming ASTM business service as its *partner* *service*. Whenever any member of the production needs to initiate communication to the external device, it invokes this business operation, which sends the transmission out via its partner service. This preserves the production conventions for internal messaging (a business service may send messages to a business process or business operation only) while leaving room for ASTM conventions (there is only one TCP socket available on the device, and at the other end of this TCP connection is a business service).

The following sections describe how these conventions for business services and business operations work in two situations. Both are useful as you work with ASTM and InterSystems products:

- [Connecting to a Device Using ASTM Over TCP](#EAST_config_sample)
- [Testing an ASTM Interface Without a Device](#EAST_config_example)

<a id="EAST_config_sample"></a>

### 1.4 Connecting to a Device Using ASTM Over TCP

InterSystems products can communicate via TCP with a device that uses the ASTM protocol in scenarios like the following (all of which can occur in the same production):

- Scenario 1: Receiving and replying to an incoming transmission. This scenario requires a business service and a business process.

  An incoming document arrives from the device and enters a production via a **TCPServiceTwoWay** business service. The business service forwards the document to its configured business process, **WorkAndRouteProcess**. As in other business productions, the business process may invoke routing rules, data transformations, business operations, or other business processes. Eventually, as a result of this work a response comes to the business process. **WorkAndRouteProcess** relays this response to the **TCPServiceTwoWay** business service, which in turn relays it to the device.

  It is possible to set up the production so that the business service does not wait for the response to return from the business process as shown in this scenario. Instead, the request from **TCPServiceTwoWay** to **WorkAndRouteProcess** could be asynchronous and both configuration items could be free to do other work while the activities triggered by **WorkAndRouteProcess** take place. When a reply is finally ready as a result of these activities, **WorkAndRouteProcess** could initiate communication as described in scenario 3 to return the response document to the device.

- Scenario 2: Archiving the received documents as external files. This scenario requires a business service and a business operation.

  InterSystems products automatically archive all incoming and outgoing message data, but sometimes, especially for testing purposes, it can useful to capture the documents as external files, outside InterSystems products. A **TCPServiceTwoWay** business service could send incoming documents to the **FileOperationArchive** business operation over a simple pass-through interface. The **FileOperationArchive** would then store the documents as files in its configured directory on the local system. This scenario could easily coexist with either or both of the other scenarios described in this list.

- Scenario 3: Sending an outgoing transmission to the device and receiving a reply. This scenario requires a business service, a business process, and a business operation.

  Depending on the conventions expected by the device, it might be important for the InterSystems product, rather than the device, to initiate a connection and send the device data before the device can formulate a transmission. Suppose the logic for initiating the message begins at a business process, **WorkAndRouteProcess**. This configuration item sends an internal production message to the TCP business operation, **TCPOperationInitiate**, which uses its partner service, **TCPServiceTwoWay**, to send the payload document from this message to the device. If there is a reply from the device, it arrives via **TCPServiceTwoWay**, which directs the reply appropriately. One possibility is that the reply might trigger further activities by the **WorkAndRouteProcess**, but the details are up to the developer.

<a id="EAST_config_example"></a>

### 1.5 Testing an ASTM Interface Without a Device

You can test ASTM interfaces without having a device connected. You would need to save some of the ASTM documents that you expect to flow to and from your device as text files. Then you can use them to test throughput as follows:

- To simulate a document arriving from the device (and to test a TCP business service), you can use a file business service and a TCP business operation.

  This business service should look for a text file in its configured inbound directory and forward that to the TCP business operation. Then the TCP business operation can send the message to the TCP business service.

- To simulate processing the document, you can use a business service (**TCPServiceListen**) to receive the incoming ASTM document. This configuration item should send the document to a business process (**GenerateReplyProcess**). Because this test is a simulation, the business process can be an ordinary BPL business process that uses simple statements to generate a generic ASTM reply document. The business process then returns that response to the business service.
- To simulate a reply to the device, you can use a business service (**TCPServiceListen**) to send replies to a business operation (**TCPServiceConnect**, representing the device). Because this is a test and we want to see the results clearly, **TCPServiceConnect** forwards the reply to a file business operation for output to a text file in its configured outbound directory.

<a id="EAST_tools_schema_structures"></a>

## 2 Using the ASTM Schema Structures Page

The **Interoperability** > **Interoperate** > **ASTM** > **ASTM Schema Structures** page enables you to import and view [ASTM](#EAST_intro) schema specifications, for use in productions.

For general information on using this page, see [Using the Schema Structures Page](EEDI.md#EEDI_tools_schema_structures).

For information on creating custom schema categories, see [Creating Custom Schema Categories](EEDI.md#EEDI_customschema).

<a id="EAST_tools_document_viewer"></a>

## 3 Using the ASTM Document Viewer Page

The **Interoperability** > **Interoperate** > **ASTM** > **ASTM Document Viewer** page enables you to display [ASTM](#EAST_intro) documents, parsing them in different ways, so that you can determine which DocType to use in your productions. You can also test transformations. The documents can be external files or documents from the production message archives.

For general information on using this page, see [Using the Document Viewer Page](EEDI.md#EEDI_tools_document_viewer).

<a id="EAST_config"></a>

## 4 Configuring the Production for ASTM

This page describes how to configure a production to include an ASTM routing interface using the **Interoperability** > **Configure** > **Production** page.

<a id="EAST_business_service"></a>

### 4.1 Adding ASTM Business Services

Add one ASTM business service for each document type that the production will receive. If this document type arrives via multiple communication modes (for example, via FTP in addition to files), you will need a business service for each communication mode.

To add an ASTM business service to a production, use the Business Service Wizard [as usual](ECONFIG.md#ECONFIG_bushost); see [Configuring Productions](ECONFIG.md). Select one of the following classes from the **Service Class** list:

- `EnsLib.EDI.ASTM.Service.FileService`
- `EnsLib.EDI.ASTM.Service.TCPService`

<a id="EAST_eotoptional"></a>

#### 4.1.1 Business Service Variation (EOTOPTIONAL)

InterSystems products also support a mode in which they receive consecutive ASTM E1394 messages not separated by ENQ/EOT control characters but just run together on the wire over a TCP connection. To enable this mode, create a subclass of one of the preceding business service classes, and add the following to your subclass:

```objectscript
Parameter EOTOPTIONAL = 1;
```

Then use this subclass in your production.

<a id="EAST_routing_process"></a>

### 4.2 Adding ASTM Business Processes

The example [ASTM device interface](#EAST_config_sample) uses a business process called **WorkAndRouteProcess**. A business process like this one inherits from `EnsLib.MsgRouter.VDocRoutingEngine`, just like the business processes that you would use for documents in the X12 format. For instructions to create one, see [Adding an X12 Business Process](EX12.md#EX12_business_process). Instructions for the routing rules and data transformations that might be required to support such a business process are also available in the same topic.

The [ASTM testing interface](#EAST_config_example) uses a BPL business process called **GenerateReplyProcess** as its business process. The purpose of this business process is to generate an appropriate ASTM reply document, without actually connecting with a device. The source code for the sample BPL business process is as follows:

```objectscript
Class Test.ASTM.GenerateReplyProcess Extends Ens.BusinessProcessBPL
{
/// BPL Definition
XData BPL [ XMLNamespace = "http://www.intersystems.com/bpl" ]
{
<process language='objectscript'
         request='Ens.Request' response='Ens.Response'
         height='2000' width='2000' >
  <sequence xend='550' yend='300' >
    <assign name='CreateResponse' property='response'
            value='..%Process.NewResponse(request)' action='set'
            xpos='550' ypos='200' />
  </sequence>
</process>
}
Method NewResponse(pDocIn As EnsLib.EDI.ASTM.Document)
       As EnsLib.EDI.ASTM.Document
{
 Do {
  Set tDocOut=pDocIn.NewReplyDocument(,,.tSC)  Quit:$$$ISERR(tSC)
  #; Create correct number of blank segment objects in the output document
  For i=1:1:4 {
   Set tSC=tDocOut.SetSegmentAt(##class(EnsLib.EDI.ASTM.Segment).%New(),i)
   Quit:$$$ISERR(tSC)
  } Quit:$$$ISERR(tSC)
 Set tSC=tDocOut.SetValueAt("H|\^&|||",1)
 Set tSC=tDocOut.SetValueAt("P|1|315186|SH3F040230||ARNOUTS^A||19261201|W|",2)
 Set tSC=tDocOut.SetValueAt("O|1|0058224303||^^^BH05|R||||||A||||||||||||||Q",3)
 Set tSC=tDocOut.SetValueAt("L|1|F",4)
 } While 0
 If $$$ISERR(tSC) $$$LOGSTATUS(tSC)  Quit $$$NULLOREF
 Quit tDocOut
}
}
```

<a id="EAST_business_operation"></a>

### 4.3 Adding ASTM Business Operations

Add an ASTM business operation for each output destination. You might also want to add a business operation to handle bad messages.

To add an ASTM business operation to a production, use the Business Operation Wizard [as usual](ECONFIG.md#ECONFIG_bushost); see [Configuring Productions](ECONFIG.md). Select one of the following classes from the **Operation Class** list:

- `EnsLib.EDI.ASTM.Operation.FileOperation`
- `EnsLib.EDI.ASTM.Operation.FTPOperation`
- `EnsLib.EDI.ASTM.Operation.TCPOperation`

<a id="EAST_config_connecting"></a>

### 4.4 Connecting the ASTM Business Hosts

After you add the ASTM business hosts, connect these items as follows:

- For each [ASTM business service](#EAST_business_service), specify the [Target Config Names](EEDI.md#EEDI_TargetConfigNames) setting as the name of the [ASTM business process](#EAST_routing_process).
- Create a [routing rule set](#EAST_ruleset) that contains the desired logic. See [Additional Steps](#EAST_addl).

  For the routing rule set, make sure that the **Target** field is the [ASTM business operation](#EAST_business_operation).

- For the [ASTM business process](#EAST_routing_process), specify the **Business Rule Name** setting. Use the full name of the new routing rule set.

<a id="EAST_config_key_settings"></a>

### 4.5 Configuring the Business Hosts

You should examine all the settings listed in [Reference for Settings](#EAST_reference) and set them as needed.

A couple of key settings for an ASTM business service are as follows:

- [Doc Schema Category](EEDI.md#EEDI_DocSchemaCategory) — Specifies the schema category to assign to the inbound documents. InterSystems products require this information for validation and for search table indexing.
- [Search Table Class](EEDI.md#EEDI_SearchTableClass) — Specifies the class to use to index virtual properties in the inbound documents.
- For a File business service, also consider whether you need to configure the [Reply Target Config Names](#EAST_ReplyTargetConfigNames) setting.
- (Optional) For a TCP business service, prepare the business service to initiate outgoing transmissions:

  Configure [Out Separators](#EAST_OutSeparators) and [Response Timeout](#EAST_ResponseTimeout).

When ASTM is the protocol, a business operation needs a partner business service before it can initiate an outbound transmission to the device. The basic integration tasks are as follows:

- (For the TCP business operation) Configure the [Separators](#EAST_Separators) settings.
- (For a partner TCP business service) Configure the **Partner Service** setting. Specify this is as the configuration name of the TCP business operation that sends documents to the device.

<a id="EAST_addl"></a>

## 5 Additional Steps for ASTM

This topic discusses the additional steps needed to add [ASTM](#EAST_intro) routing interfaces to a production.

Be sure to perform these tasks in the same namespace that contains your production. When you create rule sets, transformations, and search tables, do not use reserved package names; see [Reserved Package Names](EGDV.md#EGDV_reserved_pkg).

<a id="EAST_load_schema"></a>

### 5.1 Loading ASTM Schemas into InterSystems Products

To load an ASTM schema into InterSystems products, use the [ASTM Schema Structures](#EAST_tools_schema_structures) page.

For information on creating custom schema categories, see [Creating Custom Schema Categories](EEDI.md#EEDI_customschema).

<a id="EAST_ruleset"></a>

### 5.2 Defining Routing Rule Sets for ASTM

Depending on the business process that you create, you may need to create a routing rule set.

For general information on defining business rules, see [Developing Business Rules](EBUS.md).

When you create a routing rule set for an ASTM routing interface:

- On the **general** tab, **Rule Type** should be **Virtual Document Message Routing Rule**. This choice sets the following options:
  - **Rule Assist Class** should be `EnsLib.MsgRouter.VDocRuleAssist`
  - **Context Class** should be `EnsLib.MsgRouter.VDocRouting Engine`
- In the **constraint** for a rule, specify **Message Class** as `EnsLib.EDI.ASTM.Document`.

<a id="EAST_transformation"></a>

### 5.3 Defining DTL Data Transformations for ASTM

Your routing rules might need one or more data transformations.

For general information on defining DTL data transformations, see [Developing DTL Transformations](EDTL.md).

When you create a DTL data transformation for ASTM documents:

- On the **Transform** tab, **Source Class** and **Target Class** should both be `EnsLib.EDI.ASTM.Document`.
- **Source Doc Type** should match the schema category name assigned by the business service.
- **Target Doc Type** should be the name of the target schema category. This must match a schema category name that you have loaded into the InterSystems product.

Use the [ASTM Document Viewer Page](#EAST_tools_document_viewer) to test your transformations.

To integrate the DTL data transformation in the production, enter its full package and class name in the **Transform** field of a [routing rule set](#EAST_ruleset).

<a id="EAST_search_tables"></a>

### 5.4 Defining ASTM Search Tables

The ASTM search table class, `EnsLib.EDI.ASTM.SearchTable`, automatically indexes the ASTM document ID, which it gives the name `Identifier`.

If you need more items to search, you can create a subclass. The subclass inherits the `Identifier` property, plus the infrastructure that makes search tables work. For details, see [Defining a Search Table Class](EEDI.md#EEDI_search_tables_defining).

For ASTM, InterSystems products support an additional value for `PropType`. You can use `DateTime:HL7` in addition to the types listed in [Using Virtual Documents in Productions](EEDI.md).

<a id="EAST_tools_classes"></a>

## Appendix A: ASTM Classes

For reference, this page lists the classes you can use to work with [ASTM](#EAST_intro) documents in productions.

| Item | Classes | Notes |
| --- | --- | --- |
| Business<br>services | • EnsLib.EDI.ASTM.Service.FileService<br>• EnsLib.EDI.ASTM.Service.TCPService | Each of these ASTM business<br>service classes uses a different<br>adapter, as indicated by the class<br>name. |
| Business<br>processes |  | InterSystems provides a couple of<br>sample business processes. |
| Business<br>operations | • EnsLib.EDI.ASTM.Operation.FileOperation<br>• EnsLib.EDI.ASTM.Operation.FTPOperation<br>• EnsLib.EDI.ASTM.Operation.TCPOperation | Each of these ASTM business<br>operation classes uses a different<br>adapter, as indicated by the class<br>name. |
| Message class | EnsLib.EDI.ASTM.Document | This is a specialized message class<br>to carry ASTM documents as virtual<br>documents. |
| Search tables | EnsLib.EDI.ASTM.SearchTable | This is a specialized search table<br>class for ASTM documents. |

You can also create and use subclasses of these classes.

The business host classes include configurable targets. The following diagram shows some of these configurable targets:

> **Diagram:** Business · Routing Process · Business · Operation · Service · Business Rule Name · setting · Routing Rule Set · Target Config · Names setting · Transformation

> **Figure 1** — image omitted (see PDF page 20)

For information on other configurable targets, see [Reference for ASTM Settings](#EAST_reference).

<a id="EAST_reference"></a>

## Reference for ASTM Settings

<a id="EAST_settings_bs"></a>

### Settings for ASTM Business Services

Provides reference information for settings for [ASTM business services](#EAST_business_service). You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) an applicable business host to your production.

**Summary**

ASTM business services provide the following settings:

| Group | Settings | See |
| --- | --- | --- |
| Basic Settings | Target Config Names, Doc Schema Category | Settings for Business Services |
| Additional Settings | Search Table Class | Settings for Business Services |
| Additional Settings | Reply Target Config Names, Response Timeout,<br>Out Separators, Local Application ID, Reply<br>Mode, Get Reply | sections in this topic |

The remaining settings are either common to all business services or are determined by the type of adapter. For information, see:

- [Settings for All Business Services](ECONFIG.md#ECONFIG_settings_busserv)
- [Settings for the File Inbound Adapter](EFIL.md#EFIL_settings_inbound)
- [Settings for the FTP Inbound Adapter](EFTP.md#EFTP_settings_inbound)

  The `EnsLib.EDI.ASTM.Adapter.TCPAdapter` adapter also provides the [Out Separators](#EAST_OutSeparators) and [Response Timeout](#EAST_ResponseTimeout) settings that an InterSystems product needs when it sends outgoing messages. `EnsLib.EDI.ASTM.Adapter.TCPAdapter` also has the following adapter properties configured appropriately for ASTM by default:

  - **Port** has a default of 10001.
  - **Terminators** is set to the line feed character (ASCII 10). This property is not configurable in the Management Portal.

<a id="EAST_getreply"></a>

**Get Reply**

(TCP Only) Typically the external ASTM system provides an ACK reply to the ASTM TCP service and operation. If the external ASTM system does not provide an ACK reply, clear the **Get Reply** check box on the ASTM TCP business service. The ASTM TCP business operation uses the setting of its **Partner Service** business service.

The default value is true.

<a id="EAST_LocalApplicationID"></a>

**Local Application ID**

Colon-separated *LocalID*`:`*Qualifier* code that represents the facility and application that receive ASTM documents via this business service. These are used to create reply document headers. The `@` (at sign) character represents using the corresponding field from the incoming document. If your ID must contain a literal `@` symbol, escape it with backslash: `\@`

The default value is:

`ASTMService:ENS`

<a id="EAST_OutSeparators"></a>

**Out Separators**

(TCP only) When configuring an ASTM business service, you have the option of specifying **Out Separators** for outgoing ASTM documents. The fact that an ASTM business *service* can initiate communication from within an InterSystems product is an architectural variation that is necessary to support ASTM communication conventions.

For details, see [Separator](#EAST_Separators) in [Settings for ASTM Business Operations](#EAST_settings_bo), which discusses a similar setting called **Separators**.

If you do not specify a value for **Out Separators**, the business service uses a default that consists of the four-character string `Flex`. InterSystems products do not use the `Flex` characters as separators but interprets this value as follows:

- If the outgoing document is a reply to a previously received inbound document, copy the separators from the inbound document.
- If the outgoing document initiates communication from within an InterSystems product, use the native separators of the outbound message (do not change separators to transmit the message).

Although an ASTM document includes fields to specify the separators it uses, the only supported way to modify the separators for an outbound ASTM virtual document is to specify the **Out Separators** setting.

<a id="EAST_ReplyMode"></a>

**Reply Mode**

An ASTM routing interface is a two-way interface; the business service can send outbound documents on it using its partnered business operation. However if your target configuration item wishes to return an immediate response, you can enable this by configuring a **Reply Mode** value of `Application`. Specify one of the following values:

- `Never` — Do not send back any reply. This is the default.
- `Application` — Wait for a response from the target configuration item and relay the response back when it arrives.

<a id="EAST_ReplyTargetConfigNames"></a>

**Reply Target Config Names**

(**File** only) Allows you to specify a comma-separated list of configuration items within the production to which the business service should relay any ASTM *reply* documents that it receives. Usually the list contains one item, but it can be longer. The list can include business processes or business operations, or a combination of both.

Compare to [Target Config Names](EEDI.md#EEDI_TargetConfigNames).

<a id="EAST_ResponseTimeout"></a>

**Response Timeout**

(TCP only) Number of seconds to wait for a response to begin arriving back from the remote system after sending a request. Setting the timeout to `-1` means wait forever.

If the response does not arrive in the **Response Timeout** value for the request, the ASTM adapter generates and logs an `<Ens>ErrTCPReadTimeoutExpired` error, then returns to listening for new inbound messages and waiting for new outbound messages.

<a id="EAST_settings_bo"></a>

### Settings for ASTM Business Operations

Provides reference information for settings for [ASTM business operations](#EAST_business_operation). You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) an applicable business host to your production.

**Summary**

ASTM business operations provide the following settings:

| Group | Settings | See |
| --- | --- | --- |
| Basic Settings | File Name | section in this topic |
| Additional Settings | Search Table Class | Settings for Business Operations |
| Additional Settings | Partner Service, Separators | sections in this topic |

The remaining settings are common to all business operations. See [Settings for All Business Operations](ECONFIG.md#ECONFIG_settings_busop).

<a id="EAST_FileName"></a>

**File Name**

(**File** only) The target file name. The **File Path** adapter setting determines the path for this file; **File Name** determines the name. **File Name** can include time stamp specifiers. If you leave this setting blank, the default uses the time stamp specifier `%f_%Q` where:

- `%f` is the name of the data source, in this case the input filename
- `_` is the literal underscore character, which will appear in the output filename
- `%Q` indicates ODBC format date and time

In substituting a value for the format code `%f`, InterSystems strips out any of the characters |,?,\,/,:,[,],<,>,&,,,;,NUL,BEL,TAB,CR,LF, replacing spaces with underscores (_) and slashes (/) with hyphens (-). When the output file is being saved on an OpenVMS system, InterSystems replaces colons with hyphens (-). Otherwise, colons (:) become dots (.).

For details, see [Time Stamp Specifications for Filenames](ECONFIG.md#ECONFIG_settings_time_stamp_spec).

<a id="EAST_PartnerService"></a>

**Partner Service**

(**TCP** only) The configured **Name** of the TCP business service that is paired with this business operation to send ASTM documents out over the TCP socket. For details, see the overview of ASTM interfaces in [InterSystems Support for ASTM](#EAST_intro).

The **Production Configuration** page does not display the connection to this business operation.

<a id="EAST_Separators"></a>

**Separators**

A string of four characters which InterSystems assigns to ASTM separators in left to right order: FS, RS, CS, ESC.

An ASTM message uses special characters to organize its raw contents. These characters may vary from one clinical application to another. There are four characters, as follows:

1. Field separator (FS)
2. Repetition separator (RS)
3. Component separator (CS)
4. Escape character (ESC)

The specific character that plays each role may vary from one clinical application to another.

When configuring an ASTM business service, you have the option of specifying a set of **Out Separators** for outgoing ASTM documents. The fact that an ASTM business *service* can initiate communication from within an InterSystems product is an architectural variation that is necessary to support ASTM communication conventions. For details about these conventions, see [Introduction](#EAST_intro)

There is a similar setting called [Out Separators](#EAST_OutSeparators) for ASTM business services. Although an ASTM document includes a field to specify the separators it uses, the only supported way to modify the separators for an ASTM virtual document is to specify the applicable setting.

For either setting, you must supply a string of four characters which InterSystems assigns to ASTM separators in left to right order: FS, RS, CS, ESC, as described in the previous list.

If you do not specify a value for **Separators**, the default is:

`|\^&`

<a id="EAST_escape_sequences"></a>

### ASTM Escape Sequences

Provides reference information for ASTM escape sequences.

**Details**

When separator characters need to appear within the data contents of an ASTM message, ASTM provides escape sequences to replace the separator characters.

Thus, within the ASTM data stream you might see certain characters replaced by an escape sequence, such as `&E&` replacing `&` in the following samples:

```
Parker &E& Sons
XR CHEST PA&E&LAT
```

The following table lists the four standard ASTM escape sequences and their meanings. ASTM escape sequences begin and end with the defined escape character, as described in [Separators](#EAST_Separators). ASTM escape sequences are case-sensitive, and they use the specific characters F S R or E as shown in the table. In the examples shown, the `&` (ampersand) is the escape character.

| This character sequence... | If found within ASTM data, indicates... | For example... |
| --- | --- | --- |
| &.br&* | Carriage return |  |
| &F& | Field separator character | \| |
| &S& | Component separator character | \ |
| &R& | Repetition separator character | ^ |
| &E& | Escape character | & |
| &X0A& | Line feed |  |
| &X0D& | Carriage return |  |

* Only used for unescaping.
