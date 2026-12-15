---
id: EACT
title: Routing EDIFACT Documents in Productions
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 26
source_pdf: PDF/pdfs.zip!pdfs/pdfs/EACT.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=EACT"
generated_by: pdf2md.py 1.0.0
---

# Routing EDIFACT Documents in Productions

## Contents

- [1 Introduction to EDIFACT](#1-introduction-to-edifact)
  - [1.1 InterSystems IRIS Support for EDIFACT Documents](#EACT_intro_edifact_as_vdoc)
  - [1.2 See Also](#EACT_intro_seealso)
- [2 Using the EDIFACT Schema Structures Page](#2-using-the-edifact-schema-structures-page)
- [3 Importing SEF Files Programmatically](#3-importing-sef-files-programmatically)
- [4 Using the EDIFACT Document Viewer Page](#4-using-the-edifact-document-viewer-page)
- [5 Configuring the Production (EDIFACT)](#5-configuring-the-production-edifact)
  - [5.1 Adding EDIFACT Business Services](#EACT_business_service)
  - [5.2 Adding EDIFACT Routing Processes](#EACT_routing_process)
  - [5.3 Adding EDIFACT Business Operations](#EACT_business_operation)
  - [5.4 Connecting the EDIFACT Business Hosts](#EACT_config_connecting)
  - [5.5 Configuring the Business Hosts](#EACT_config_key_settings)
  - [5.6 See Also](#EACT_config_seealso)
- [6 Additional Steps (EDIFACT)](#6-additional-steps-edifact)
  - [6.1 Loading EDIFACT Schemas into InterSystems IRIS](#EACT_load_schema)
  - [6.2 Defining Routing Rule Sets for EDIFACT](#EACT_ruleset)
  - [6.3 Defining DTL Data Transformations for EDIFACT](#EACT_data_transformation)
  - [6.4 Defining EDIFACT Search Tables](#EACT_search_tables)
  - [6.5 Handling Repetitions in EDIFACT Documents](#EACT_repetitions)
  - [6.6 See Also](#EACT_dev_seealso)
- [Appendix A: EDIFACT Classes](#appendix-a-edifact-classes)
- [Reference for EDIFACT Settings](#EACT_reference)
  - [Settings for EDIFACT Business Services](#EACT_settings_bs)
  - [Settings for EDIFACT Business Operations](#EACT_settings_bo)

<a id="EACT_intro"></a>

## 1 Introduction to EDIFACT

This page briefly introduces the EDIFACT standard and InterSystems IRIS® data platform support for EDIFACT.

The Electronic Data Interchange For Administration, Commerce, and Transport standard (EDIFACT) is also known as the International Standards Organization (ISO) Standard ISO 9735-6.

United Nations rules for Electronic Data Interchange For Administration, Commerce and Transport comprise a set of internationally agreed standards, directories, and guidelines for the electronic interchange of structured data, and in particular that relate to trade in goods and services between independent, computerized information systems.

<a id="EACT_intro_edifact_as_vdoc"></a>

### 1.1 InterSystems IRIS Support for EDIFACT Documents

InterSystems IRIS supports EDIFACT documents as [virtual documents](EEDI.md#EEDI_intro). A *virtual document* is a kind of message that InterSystems IRIS parses only partially. This kind of message has the standard production message header and the standard message properties such as `ID`, `Priority`, and `SessionId`. The data in the message, however, is not available as message properties; instead it is stored directly in an internal-use global, for greater processing speed.

InterSystems IRIS provides tools so that you can access values in virtual documents, for use in data transformations, business rules, and searching and filtering messages.

<a id="EACT_intro_seealso"></a>

### 1.2 See Also

- [Using Virtual Documents in Productions](EEDI.md)
- [Configuring the Production](#EACT_elements)
- [Additional Steps](#EACT_dev)
- [Reference for EDIFACT Settings](#EACT_reference)

<a id="EACT_tools_schema_structures"></a>

## 2 Using the EDIFACT Schema Structures Page

The **Interoperability** > **Interoperate** > **UN/EDIFACT** > **UN/EDIFACT Schema Structures** page enables you to import and view [EDIFACT](#EACT_intro) schema specifications, for use in your productions.

On this page, you can do the following:

- View the EDIFACT schemas that have been loaded into this namespace. To do so, click **View All Schemas**.
- Import EDIFACT schemas into InterSystems IRIS. To do so, click **Import Schema from File**. Then use **Browse** to choose a file and click **OK**.
- Remove a saved EDIFACT schema. To do so, click **Remove Schema**. Then select a schema category from the **Choose** **Schema Category** drop-down list, and click **OK**.

  The schema is immediately removed.

> [!CAUTION]
> You cannot undo the **Remove** operation.

The table on this page shows the following information:

- In each row, the two columns at far left uniquely identify the schema definition in this row:
  - **Category**—The schema category
  - **Name**—The document structure

Table rows are sorted according to the numbers and characters in the **Category** column.

Each value in the **Name** column is a link. When clicked, this link displays a table that outlines the EDIFACT document structure in this schema definition, showing all of its segments and fields. You can click on any of the links in this display to drill down for more details about any item. InterSystems IRIS extracts these details from the .SETS, .SEGS, .COMS, .ELMS, and .CODES sections of the SEF file that you import to define the structure of this EDIFACT document.

- **Base**—For a custom EDIFACT document structure, this column identifies the standard EDIFACT document structure on which this custom structure is based.
- **Description**—A title that describes the contents of the EDIFACT document. This **Description** is not a string that you enter as a comment or annotation. InterSystems IRIS extracts the text from the .INI section of the SEF file that you import to define the structure of this EDIFACT document.

Also see [Importing EDIFACT Schemas Programmatically](#EACT_tools_import_prog).

For information on creating custom schema categories, see [Creating Custom Schema Categories](EEDI.md#EEDI_customschema).

<a id="EACT_tools_import_prog"></a>

## 3 Importing SEF Files Programmatically

To support working with [EDIFACT](#EACT_intro) in your productions, you can load SEF files programmatically as follows:

1. Start a Terminal session.
2. Change to an interoperability-enabled namespace and issue the following command:

  `Do ##class(EnsLib.EDI.SEF.Compiler).Import(`*filename*`,"EDIFACT")`

  Where *filename* is the full pathname of the SEF file and `“EDIFACT”` is needed to override the class default value for *filetype*.

  This command imports the data from the SEF file and makes it available as a schema definition in InterSystems IRIS.

3. InterSystems IRIS creates a name for the new schema category from the first piece of the first line in the .INI section of the SEF file. For example, in the file `D96A.sef` you might see this:

  ```
  .INI
  D96A,,D 96A,UN,D96A,D96A schema
  ```

  The extracted schema category has the name `D96A`.

  Due to the schema naming convention, if you want to edit a SEF file to customize it, InterSystems suggests you first change the text in the SEF file that provides its category name, so that you can distinguish your version from any other SEF file that you also import into InterSystems IRIS.

4. A SEF file may contain syntax errors. If so, InterSystems IRIS issues an error message and identifies the location of the error in the SEF file.

<a id="EACT_tools_document_viewer"></a>

## 4 Using the EDIFACT Document Viewer Page

The **Interoperability** > **Interoperate** > **UN/EDIFACT** > **UN/EDIFACT Document Viewer** page enables you to display [EDIFACT](#EACT_intro) documents, parsing them in different ways, so that you can determine which DocType to use in your productions. You can also test transformations. The documents can be external files or documents from the production message archives.

For general information on using this page, see [Using the Document Viewer Page](EEDI.md#EEDI_tools_document_viewer).

<a id="EACT_elements"></a>

## 5 Configuring the Production (EDIFACT)

This page describes how to configure a production to include an [EDIFACT](#EACT_intro) routing interface. It discusses tasks that you perform on the **Interoperability** > **Configure** > **Production** page. See also [Additional Steps](#EACT_dev).

<a id="EACT_business_service"></a>

### 5.1 Adding EDIFACT Business Services

Add one EDIFACT business service for each document type that the production will receive. If this document type arrives via multiple communication modes (for example, via FTP in addition to TCP), you will need a business service for each communication mode.

To add an EDIFACT business service to a production, use the Business Service Wizard [as usual](ECONFIG.md#ECONFIG_bushost); see [Configuring Productions](ECONFIG.md). Select one of the following classes from the **Service Class** list:

- `EnsLib.EDI.EDIFACT.Service.FileService`
- `EnsLib.EDI.EDIFACT.Service.FTPService`
- `EnsLib.EDI.EDIFACT.Service.HTTPService`

<a id="EACT_routing_process"></a>

### 5.2 Adding EDIFACT Routing Processes

To add a routing process to a production, use the Business Process Wizard [as usual](ECONFIG.md#ECONFIG_bushost); see [Configuring Productions](ECONFIG.md). Select `EnsLib.MsgRouter.VDocRoutingEngine` from the **Process Class** list.

<a id="EACT_business_operation"></a>

### 5.3 Adding EDIFACT Business Operations

Add an EDIFACT business operation for each output destination.

You might also want to add business operations to handle bad messages (for background, see [Business Processes for Virtual Documents](EEDI.md#EEDI_support_bp)).

To add an EDIFACT business operation to a production, use the Business Operation Wizard [as usual](ECONFIG.md#ECONFIG_bushost); see [Configuring Productions](ECONFIG.md). Select one of the following classes from the **Operation Class** list:

- `EnsLib.EDI.EDIFACT.Operation.FileOperation`
- `EnsLib.EDI.EDIFACT.Operation.FTPOperation`
- `EnsLib.EDI.EDIFACT.Operation.HTTPOperation`

<a id="EACT_config_connecting"></a>

### 5.4 Connecting the EDIFACT Business Hosts

After you add the EDIFACT business hosts, connect these items as follows:

- For each [EDIFACT business service](#EACT_business_service), specify the [Target Config Names](#EACT_TargetConfigNames) setting as the name of the [EDIFACT routing process](#EACT_routing_process).
- Create a [routing rule set](#EACT_ruleset) that contains the desired logic. See the [next article](#EACT_dev).

  For the routing rule set, make sure that the **Target** field is the EDIFACT business operation.

- For the [EDIFACT routing process](#EACT_routing_process), specify the [Business Rule Name](EEDI.md#EEDI_BusinessRuleName) setting. Use the full name of the new routing rule set.

<a id="EACT_config_key_settings"></a>

### 5.5 Configuring the Business Hosts

You should examine all the settings listed in [Reference for Settings](#EACT_reference) and set them as needed.

A couple of key settings for an EDIFACT business service are as follows:

- [Doc Schema Category](#EACT_DocSchemaCategory)—Specifies the schema category to assign to the inbound documents. InterSystems IRIS® requires

  this information for validation and for search table indexing.

- [Search Table Class](#EACT_SearchTableClass)—Specifies the class to use to index virtual properties in the inbound documents.
- For a File or FTP business service, also consider whether you need to configure the [Reply Target Config Names](#EACT_ReplyTargetConfigNames) field.

Also be sure to configure the [Separators](#EACT_Separators) setting.

<a id="EACT_config_seealso"></a>

### 5.6 See Also

- [Introduction to EDIFACT](#EACT_intro)
- [Using Virtual Documents in Productions](EEDI.md)
- [Configuring Productions](ECONFIG.md)
- [Additional Steps](#EACT_dev)
- [Reference for EDIFACT Settings](#EACT_reference)

<a id="EACT_dev"></a>

## 6 Additional Steps (EDIFACT)

This page discusses the additional steps needed to add [EDIFACT](#EACT_intro) routing interfaces to a production. Be sure to perform these tasks in the same namespace that contains your production. When you create rule sets, transformations, and search tables, do not use reserved package names; see [Reserved Package Names](EGDV.md#EGDV_reserved_pkg).

Also see [Overriding the Validation Logic](EEDI.md#EEDI_msgval_override).

<a id="EACT_load_schema"></a>

### 6.1 Loading EDIFACT Schemas into InterSystems IRIS

To load an EDIFACT schema into InterSystems IRIS®, use the [EDIFACT Schema Structures](#EACT_tools_schema_structures) page.

For information on creating custom schema categories, see [Creating Custom Schema Categories](EEDI.md#EEDI_customschema).

<a id="EACT_ruleset"></a>

### 6.2 Defining Routing Rule Sets for EDIFACT

For general information on defining business rules, see [Developing Business Rules](EBUS.md).

When you create a routing rule set for an EDIFACT routing interface:

- On the **general** tab, **Rule Type** should be **Virtual Document Message Routing Rule**. This choice sets the following options:
  - **Rule Assist Class** should be `EnsLib.MsgRouter.VDocRuleAssist`
  - **Context Class** should be `EnsLib.MsgRouter.VDocRouting Engine`
- In the **constraint** for a rule, specify **Message Class** as `EnsLib.EDI.EDIFACT.Document`.

<a id="EACT_data_transformation"></a>

### 6.3 Defining DTL Data Transformations for EDIFACT

Your routing rules might need one or more data transformations.

For general information on defining DTL data transformations, see [Creating a DTL Transformation](EDTL.md#EDTL_xform).

When you create a DTL data transformation for EDIFACT documents:

- On the **Transform** tab, **Source Class** and **Target Class** should both be `EnsLib.EDI.EDIFACT.Document`.
- **Source Doc Type** should match the schema category name assigned by the business service.
- **Target Doc Type** should be the name of the target schema category. This must match a schema category name that you have loaded into InterSystems IRIS.

Use the [EDIFACT Document Viewer Page](#EACT_tools_document_viewer) to test your transformations.

To integrate the DTL data transformation in the production, enter its full package and class name in the **Transform** field of a [routing rule set](#EACT_ruleset).

<a id="EACT_search_tables"></a>

### 6.4 Defining EDIFACT Search Tables

The EDIFACT search table class, `EnsLib.EDI.EDIFACT.SearchTable`, automatically indexes the EDIFACT document ID, which it gives the name `Identifier`.

If you need more items to search, you can create a subclass. The subclass inherits the `Identifier` property, plus the infrastructure that makes search tables work. For details, see [Defining a Search Table Class](EEDI.md#EEDI_search_tables_defining).

Note the following points specific to EDIFACT:

- See the list of EDIFACT separator characters, in the reference for the [Separator](#EACT_Separators) setting.
- In this case, InterSystems IRIS supports an additional value for `PropType`. You can use `DateTime:HL7` in addition to the types listed in [Using Virtual Documents in Productions](EEDI.md).

<a id="EACT_repetitions"></a>

### 6.5 Handling Repetitions in EDIFACT Documents

Some segments in EDIFACT documents can repeat or be used within loops. The repeat and loop structure can be either expressed implicitly or explicitly. InterSystems IRIS can handle either implicit or explicit repeat and loop structures, but the document must either specify all repeats and loops explicitly or all implicitly. When InterSystems IRIS is parsing an EDIFACT document and encounters the first repetition or loop, it determines whether the document is using implicit or explicit repeats. It then parses the remainder of the document using the mechanism found in the first repetition or loop. When it is parsing an EDIFACT document, InterSystems IRIS treats a mixture of explicit and implicit repeat mechanisms as an error.

If an EDIFACT document is using implicit indication of repetition, a segment is represented as a three letter label (such as UNH), followed by the data element separator and data (the data elements and components). No information explicitly indicates which repetition of a segment or a loop a particular segment is in. But if an EDIFACT document is using explicit indication of repetition, a repeating segment is expressed as the three letter label, followed by the component separator and the control numbers, followed by the data element separator. For a segment, ARA, which is a repeating segment, this may look like ARA:1+data. For a segment, DET, which is in Group 2, which is nested in Group 1, this may look like DET:1:1+data. Only those segments which can repeat or which are inside a loop are expressed using these control numbers.

By default, an EDIFACT document retains its implicit or explicit repetition indication when output to a file. You can convert an EDIFACT document with implicit indication to explicit by using the **ConstructExplicitClone** method, and you can convert an EDIFACT document with explicit indication to implicit by using the **ConstructExplicitClone** method.

<a id="EACT_dev_seealso"></a>

### 6.6 See Also

- [Using Virtual Documents in Productions](EEDI.md)
- [Creating Custom Schema Categories](EEDI.md#EEDI_customschema)
- [Developing Business Rules](EBUS.md)
- [Defining a Search Table Class](EEDI.md#EEDI_search_tables_defining)
- [Introduction to EDIFACT](#EACT_intro)
- [Configuring the Production](#EACT_elements)
- [Reference for EDIFACT Settings](#EACT_reference)

<a id="EACT_tools_classes"></a>

## Appendix A: EDIFACT Classes

For reference, this page lists the classes you can use to work with [EDIFACT](#EACT_intro) documents within productions.

| Item | Classes | Notes |
| --- | --- | --- |
| Business<br>services | • EnsLib.EDI.EDIFACT.Service.FileService<br>• EnsLib.EDI.EDIFACT.Service.FTPService<br>• EnsLib.EDI.EDIFACT.Service.HTTPService | Each of these EDIFACT<br>business service classes uses a<br>different adapter, as indicated by<br>the class name. |
| Business<br>processes | EnsLib.MsgRouter.VDocRoutingEngine | This class is the standard virtual<br>document routing process. |
| Business<br>operations | • EnsLib.EDI.EDIFACT.Operation.FileOperation<br>• EnsLib.EDI.EDIFACT.Operation.FTPOperation<br>• EnsLib.EDI.EDIFACT.Operation.HTTPOperation | Each of these EDIFACT<br>business operation classes uses<br>a different adapter, as indicated<br>by the class name. |
| Messages | EnsLib.EDI.EDIFACT.Document | This is a specialized message<br>class to carry EDIFACT<br>documents as virtual document. |
| Search tables | EnsLib.EDI.EDIFACT.SearchTable | This is a specialized search table<br>class for EDIFACT documents. |

You can also create and use subclasses of these classes.

The business host classes include configurable targets. The following diagram shows some of them:

> **Diagram:** Business · Routing Process · Business · Operation · Service · Business Rule Name · setting · Routing Rule Set · Target Config · Names setting · Transformation

> **Figure 1** — image omitted (see PDF page 20)

For information on other configurable targets, see [Reference for EDIFACT Settings](#EACT_reference).

<a id="EACT_reference"></a>

## Reference for EDIFACT Settings

This section provides the reference information for settings for [EDIFACT business services](#EACT_settings_bs) and [EDIFACT business operations](#EACT_settings_bo).

For information on settings for the routing process (`EnsLib.MsgRouter.VDocRoutingEngine`), see [Settings of a Virtual Document Routing Process](EEDI.md#EEDI_settings_bp).

<a id="EACT_settings_bs"></a>

### Settings for EDIFACT Business Services

Provides reference information for settings of [EDIFACT business services](#EACT_settings_bs). You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) an EDIFACT business service to your production.

**Summary**

EDIFACT business services provide the following settings:

| Group | Settings |
| --- | --- |
| Basic Settings | Target Config Names, Doc Schema Category |
| Additional Settings | Reply Target Config Names, Search Table Class, Validation, Reply Mode, Batch<br>Handling, Local Application ID, Tolerate Newlines |

The remaining settings are either common to all business services or are determined by the type of adapter. For information, see:

- [Settings for All Business Services](ECONFIG.md#ECONFIG_settings_busserv)
- [Settings for the File Inbound Adapter](EFIL.md#EFIL_settings_inbound)
- [Settings for the FTP Inbound Adapter](EFTP.md#EFTP_settings_inbound)
- [Settings for the HTTP Inbound Adapter](EHTTP.md#EHTTP_settings_inbound)

<a id="EACT_BatchHandling"></a>

**Batch Handling**

Indicates how to treat received batch Interchange documents the production receives. The options are:

- `Whole Batch`—Do not process child documents individually; accumulate and send the whole batch as one composite document.
- `Single-Session Batch`—Forward each document in the batch as part of a single session, including a final parent document object containing the batch header and trailer segments.
- `Multi-Session Batch`—Forward each document in the batch in its own session, followed by the parent document object containing the batch header and trailer segments.
- `Individual`—Forward each child document in the batch in its own session; do not forward parent batch document objects.

<a id="EACT_DocSchemaCategory"></a>

**Doc Schema Category**

Category to apply to incoming EDIFACT document type names to produce a complete `DocType` specification. Combines with the document type name to produce a `DocType` assignment. This setting may also contain multiple comma-separated type names followed by `=` and a `DocTypeCategory`, or full `DocType` values to apply to documents declared as that type.

A trailing asterisk (*) at the end of a given partial type name matches any types beginning with the partial entry.

For example:

```
D96A,REC*=D04A,REQOTE=D05B
```

Note that a `DocType` assignment may be needed for **Validation** or [Search Table Class](#EACT_SearchTableClass) indexing.

<a id="EACT_LocalApplicationID"></a>

**Local Application ID**

Colon-separated *LocalID*`:`*Qualifier* code that represents the facility and application that receive EDIFACT documents via this business service. These are used to create reply document headers. The `@` (at sign) character represents using the corresponding field from the incoming message. If your ID must contain a literal `@` symbol, escape it with back slash as follows: `\@`. The default value is: `EDIFACTService:ENS`

<a id="EACT_ReplyMode"></a>

**Reply Mode**

Controls response handling and whether or not to send back reply documents immediately upon receipt on an interchange. The **Reply Mode** options are:

- `Never`—Do not send back any immediate reply. This is the default.
- `All`—Generate a reply for every transaction set in an interchange.
- `Errors`—Only generate a reply for transaction sets in which errors are detected.
- `Success`—Only generate a reply for transaction sets that are accepted without errors.

<a id="EACT_ReplyTargetConfigNames"></a>

**Reply Target Config Names**

(File and FTP only) Comma-separated list of configuration items within the production to which the business service should relay any EDIFACT *reply* messages. Usually the list contains one item, but it can be longer. The list can include both business processes and business operations.

Compare to **Target Config Names**.

<a id="EACT_SearchTableClass"></a>

**Search Table Class**

Specifies the class to use to index virtual properties in the inbound documents. The default is `EnsLib.EDI.EDIFACT.SearchTable`. To use a different class, see [Defining EDIFACT Search Tables](#EACT_search_tables).

In either case, be sure that the category given by [Doc Schema Category](#EACT_DocSchemaCategory) includes the `DocType` values (if any) in the search table class.

<a id="EACT_TargetConfigNames"></a>

**Target Config Names**

Comma-separated list of configuration items to which to send EDIFACT documents. The value of this field must be the configured name of one or more of the following items within the production:

- A routing process (for a routing interface)
- A business operation (if your design bypasses a routing process for this interface and simply relays documents from the incoming business service to the outgoing business operation)

Compare to **Reply Target Config Names**.

<a id="EACT_TolerateNewlines"></a><a id="EACT_Validation"></a>

**Tolerate Newlines**

True or False. If True, the business service processes an incoming file without error, even if newline characters have been inserted into the file after (or in place of) segment terminators to enhance readability. If False, these extra newline characters trigger an error in parsing the file. The default is True.

**Validation**

See [Validation](EEDI.md#EEDI_Validation) in [Settings of a Virtual Document Business Service](EEDI.md#EEDI_settings_bs).

Also see the reference for the [Separator](#EACT_Separators) setting.

<a id="EACT_settings_bo"></a>

### Settings for EDIFACT Business Operations

Provides reference information for settings of [EDIFACT business operations](#EACT_settings_bo). You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) an EDIFACT business operation to your production.

**Summary**

EDIFACT business operations provide the following settings:

| Group | Settings |
| --- | --- |
| Basic Settings | File Name |
| Additional Settings | Auto Batch Parent Segs, Separators, Search Table Class, Validation, Reply Code<br>Actions, No Fail While Disconnected |

The remaining settings are either common to all business operations or are determined by the type of adapter. For information, see:

- [Settings for All Business Operations](ECONFIG.md#ECONFIG_settings_busop)
- [Settings for the File Outbound Adapter](EFIL.md#EFIL_settings_outbound)
- [Settings for the FTP Outbound Adapter](EFTP.md#EFTP_settings_outbound)
- [Settings for the HTTP Outbound Adapter](EHTTP.md#EHTTP_settings_outbound)

<a id="EACT_AutoBatchParentSegs"></a>

**Auto Batch Parent Segs**

(File and FTP only) If set to True, when writing a message that has a batch parent, output the batch headers first, and follow up with the batch trailers when triggered by the final batch parent header message or by a file name change. All child messages of a batch parent message are written out unless already written previously while **Auto Batch Parent Segs** = True.

<a id="EACT_FileName"></a>

**File Name**

(File and FTP only) The target file name. The **File Path** adapter setting determines the path for this file; **File Name** determines the name. **File Name** can include time stamp specifiers. If you leave **File Name** blank, the default uses the time stamp specifier `%f_%Q` where:

- `%f` is the name of the data source, in this case the input filename
- `_` is the literal underscore character, which will appear in the output filename
- `%Q` indicates ODBC format date and time

In substituting a value for the format code `%f`, InterSystems IRIS strips out any of the characters `|,?,\,/,:,[,],<,>,&,,,;,NUL,BEL,TAB,CR,LF`, replacing spaces with underscores (`_`), slashes (`/`) with hyphens (`-`), and colons (`:`) with dots (`.`).

See [Time Stamp Specifications for Filenames](ECONFIG.md#ECONFIG_settings_time_stamp_spec).

<a id="EACT_NoFailWhileDisconnected"></a>

**No Fail While Disconnected**

(HTTP only) If set to True, suspend counting seconds toward **Failure Timeout** while disconnected. Does not apply if **Failure** **Timeout** = `-1` or **StayConnected** = `0`.

<a id="EACT_ReplyCodeActions"></a>

**Reply Code Actions**

(HTTP only) Specifies one or more rules that specify what the business host should do on receipt of various reply status conditions, particularly error conditions. Specify a comma-separated list of code-action pairs. See [Reply Code Actions](ECONFIG.md#ECONFIG_ReplyCodeActions).

HTTP adapters provide more additional possible values; see `EnsLib.EDI.EDIFACT.Operation.ReplyStandard`.

The default value is `E=F`, which means to fail or retry, depending on the Retry property of the business host:

- If the Retry property is 0, the F option means that the business host will fail the message with an error and then move on to the next message in its queue.
- If the Retry property is 1, the F option means that the business host will retry the message, subject to the configured RetryInterval and FailureTimeout settings; if the retry fails, the business host will fail the message with an error and then move on to the next message in its queue.

> [!IMPORTANT]
> Independent of the value of this setting, the adapter automatically retries in the case of errors such as timeout or failure to connect.

<a id="EACT_SearchTableClass_bo"></a>

**Search Table Class**

See [Search Table Class](#EACT_SearchTableClass) in [Settings for EDIFACT Business Services](#EACT_settings_bs).

<a id="EACT_Separators"></a>

**Separators**

A string specifying characters to be used as separators for encoding outbound EDIFACT documents.

**Separators** accepts up to seven characters as input and defaults to `:+?*'\r\n`. Each character of input is interpreted from left to right as follows:

| Position | Separator | Default value |
| --- | --- | --- |
| 1 | Component Separator | : (colon) |
| 2 | Data Element Separator | + (plus sign) |
| 3 | Escape Separator | ? (question mark) |
| 4 | Repetition Separator | * (asterisk) |
| 5 | Segment Terminator | ' (apostrophe) |
| 6–7 | appendix to Segment Terminator | \r\n (new line) |

If the **Separators** string is empty, the separator values supplied within each EDIFACT document will be used.

Any characters in positions 6 and 7 will be appended to the *Segment Terminator*. By default `\r\n` occupy these positions where `\r` (ASCII 13) represents a carriage return and `\n` (ASCII 10) represents a line feed. These characters resolve to a new line such that each segment is represented on its own line in output.

> [!NOTE]
> A question mark (`?`) also acts as an escape for characters reserved as separators. InterSystems IRIS will automatically escape any reserved characters in an EDIFACT message that were not previously separators. Conversely, InterSystems IRIS will un-escape any characters that were previously reserved but are no longer. For example, if `^` was the default *Component Separator* in a document and you set `:` to override it then any `:` characters will be escaped as `?:`, any `^` separators will be converted to `:`, and any escaped `?^` characters will be converted to `^`.

<a id="EACT_Validation_bo"></a>

**Validation**

String specifying types of validation to perform; see `EnsLib.EDI.EDIFACT.Validator` for details. Any nonzero string invokes basic validation.
