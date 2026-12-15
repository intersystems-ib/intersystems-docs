---
id: EHL72
title: Routing HL7 Version 2 Messages in Productions
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 82
source_pdf: PDF/pdfs.zip!pdfs/pdfs/EHL72.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=EHL72"
generated_by: pdf2md.py 1.0.0
---

# Routing HL7 Version 2 Messages in Productions

## Contents

- [1 Introduction to HL7 Version 2](#1-introduction-to-hl7-version-2)
  - [1.1 InterSystems Support for HL7 Version 2](#EHL72_intro_support)
  - [1.2 Overview of HL7 Schemas and Messages](#EHL72_schema_overview)
  - [1.3 An HL7 Version 2 Routing Production](#EHL72_intro_production)
  - [1.4 HL7 Implementation Tools](#EHL72_intro_tools)
- [2 Using the HL7 Schema Structures Page](#2-using-the-hl7-schema-structures-page)
  - [2.1 Viewing a List of Document Types](#EHL72_tools_schema_doctypes)
  - [2.2 Viewing a Message Structure](#EHL72_tools_schema_message_structure)
  - [2.3 Viewing a Segment Structure](#EHL72_tools_schema_segment_structure)
  - [2.4 Viewing a Data Structure](#EHL72_tools_schema_data_structure)
  - [2.5 Viewing a Code Table](#EHL72_tools_schema_code_table)
- [3 Using the Custom Schema Editor](#3-using-the-custom-schema-editor)
  - [3.1 Creating a New Custom Schema](#EHL72_custom_new_schema)
  - [3.2 Defining a New Segment](#EHL72_custom_new_segment)
  - [3.3 Defining a New Message Type and Structure Type](#EHL72_custom_new_type)
  - [3.4 Editing Data Structures and Code Tables](#EHL72_custom_data_struct_code_tables)
- [4 Using the HL7 Message Viewer Page](#4-using-the-hl7-message-viewer-page)
  - [4.1 Selecting Options](#EHL72_tools_document_viewer_options)
  - [4.2 Parsing the Message](#EHL72_tools_viewer_results)
    - [4.2.1 Displaying the Segment Address](#EHL72_tools_viewer_segment_address)
    - [4.2.2 Displaying the Field Address](#EHL72_tools_viewer_field_address)
    - [4.2.3 Batch Messages](#EHL72_tools_batch_messages)
  - [4.3 Testing a Transformation](#EHL72_tools_xform)
  - [4.4 Viewing Batch Messages](#EHL72_tools_viewer_batch_messages)
- [5 Configuring the Production for HL7](#5-configuring-the-production-for-hl7)
  - [5.1 Creating a New HL7 Routing Production](#EHL72_config_build)
  - [5.2 Adding HL7 Business Services](#EHL72_business_service)
    - [5.2.1 Creating an HL7 Business Service](#EHL72_business_service_create)
    - [5.2.2 Integrating and Configuring an HL7 Business Service](#EHL72_business_service_integrate)
  - [5.3 Adding HL7 Routing Processes](#EHL72_routing_process)
    - [5.3.1 Creating an HL7 Routing Process](#EHL72_routing_process_create)
    - [5.3.2 Integrating and Configuring an HL7 Routing Process](#EHL72_routing_process_integrate)
  - [5.4 Adding HL7 Sequence Managers](#EHL72_sequence_manager)
    - [5.4.1 Creating an HL7 Sequence Manager](#EHL72_sequence_manager_create)
    - [5.4.2 Integrating and Configuring an HL7 Sequence Manager](#EHL72_sequence_manager_integrate)
    - [5.4.3 Accessing HL7 Sequence Data Programmatically](#EHL72_sequence_manager_api)
  - [5.5 Adding HL7 Business Operations](#EHL72_business_operation)
    - [5.5.1 Creating an HL7 Business Operation](#EHL72_business_operation_create)
    - [5.5.2 Integrating and Configuring an HL7 Business Operation](#EHL72_business_operation_integrate)
  - [5.6 Email Alerts](#EHL72_alerts)
- [6 Defining Routing Rule Sets for HL7](#6-defining-routing-rule-sets-for-hl7)
- [7 Defining DTL Data Transformations for HL7](#7-defining-dtl-data-transformations-for-hl7)
  - [7.1 Transforming Long Segment Fields](#EHL72_transformation_longsegments)
  - [7.2 Null Mapping Codes](#EHL72_null_mapping)
- [8 Defining HL7 Search Tables](#8-defining-hl7-search-tables)
  - [8.1 Properties That Are Indexed by Default](#EHL72_search_tables_default_properties)
  - [8.2 Examples](#EHL72_search_tables_examples)
- [9 Important HL7 Scenarios](#9-important-hl7-scenarios)
  - [9.1 HL7 Acknowledgment (ACK) Mode](#EHL72_ack_mode)
  - [9.2 HL7 Dual Acknowledgment Sequences](#EHL72_dual_ack)
    - [9.2.1 Dual ACK Sequence for Incoming Messages](#EHL72_dual_ack_in)
    - [9.2.2 Dual ACK Sequence for Outgoing Messages](#EHL72_dual_ack_out)
    - [9.2.3 Configuring a Dual ACK Sequence](#EHL72_dual_ack_configure)
  - [9.3 HL7 Batch Messages](#EHL72_batch_msg)
    - [9.3.1 Supported Batch Formats](#EHL72_batch_msg_formats)
    - [9.3.2 Processing Incoming Batch Documents](#EHL72_batch_msg_incoming)
    - [9.3.3 Sending Batch Messages](#EHL72_batch_msg_sending)
    - [9.3.4 Batch Modes](#EHL72_batch_msg_modes)
    - [9.3.5 Custom Outbound Batch Handling](#EHL72_batch_msg_custom)
- [Appendix A: HL7 Classes](#appendix-a-hl7-classes)
  - [A.1 Details on the HL7 Message Class](#EHL72_tools_msg)
- [Reference for HL7 Settings](#EHL72_reference)
  - [Settings for HL7 Business Services](#EHL72_settings_bs)
  - [Settings for HL7 Routing Processes](#EHL72_settings_bp)
  - [Settings for HL7 Sequence Managers](#EHL72_settings_sequence_manager)
  - [Settings for HL7 Business Operations](#EHL72_settings_bo)
  - [HL7 Escape Sequences](#EHL72_escape_sequences)

<a id="EHL72_intro"></a>

## 1 Introduction to HL7 Version 2

This page introduces how to route HL7 Version 2 messages from one application to another using an InterSystems product as the routing engine.

<a id="EHL72_intro_support"></a>

### 1.1 InterSystems Support for HL7 Version 2

InterSystems products support HL7 Version 2 messages as virtual documents. A *virtual document* is a kind of message that InterSystems products parse only partially. This kind of message has the standard production message header and the standard message properties such as `ID`, `Priority`, and `SessionId`. The data in the message, however, is not available as message properties; instead it is stored directly in an internal-use global, for greater processing speed.

InterSystems provides tools so that you can access values in virtual documents, for use in data transformations, business rules, and searching and filtering messages. For background information, see [Using Virtual Documents in Productions](EEDI.md).

HL7 segment names must be all uppercase.

<a id="EHL72_schema_overview"></a>

### 1.2 Overview of HL7 Schemas and Messages

InterSystems products can process and pass through an HL7 message without using a schema to parse it, but associating a schema with a message allows you to do the following:

- Parse the message and access field values in:
  - Data transformations
  - Routing rules
  - Custom ObjectScript code
- Validate that the message conforms to the schema.

Each HL7 message is identified by a message type, which is specified in the MSH segment MessageType field (MSH:9). Some message types share the same message structure. For example, in HL7 Version 2.3.1, the ADT_A05 message to preadmit a patient has the same structure as the ADT_A01 admit message. The schema specifies that the ADT_A05 message has the structure type ADT_A01.

In order to parse an HL7 message, InterSystems products need two pieces of information:

- Schema category — this is the HL7 version number, such as 2.3.1 or 2.7, or it may be a category for a custom schema defined in your InterSystems product. The production obtains the schema category from the business service **Message** **Schema Category** setting or from the Data Transformation settings. Although the HL7 message includes a schema version number in the MSH segment VersionID field (MSH:12), InterSystems does not use this value because many applications do not set this field consistently.
- Structure type — The production obtains the message type from the MSH:9 field and then checks the schema definition to get the structure type for that message.

  InterSystems uses the MSH:9.3 subfield to qualify the message type in some cases. The MSH:9:3 subfield is used in HL7 messages in two ways: 1) as a modifier to the message type, or 2) to specify the structure type. If MSH:9:3 modifies the message type, typically as a numeric digit, InterSystems products include it as part of the message type. If MSH:9:3 specifies a structure type, such as ADT_A01, InterSystems ignores it in both determining the message type and setting the `Name` property. InterSystems products do not need the MSH:9.3 subfield to determine the structure type because they get the structure type from the schema.

When a business service or Data Transformation creates an `EnsLib.HL7.Message` object to store an HL7 message, it combines the schema category and structure type and stores it in the `DocType` property using this syntax:

*category*`:`*structureType*

For example, valid DocType values for category 2.3.1 include `2.3.1:ACK`, `2.3.1:ADT_A17`, `2.3.1:BAR_P01`, and `2.3.1:PEX_P07`. The message type, which can be different from the structure type is stored in the `Name` property.

If you create an `EnsLib.HL7.Message` object in ObjectScript code, you should set the `DocType` and `Name` properties based on the value in the MSH:9 field.

The HL7 standard allows local extensions, such as trailing Z segments. These segments are not defined in the base schema categories. If you want to access a field in a custom Z segment in a data transformation, routing rule, or ObjectScript, you need to define a custom schema category that specifies the extended message. See [Using the Custom Schema Editor](#EHL72_customhl7schema_editor) for details on defining a custom schema.

You can place custom HL7 schemas under source control. Once source control is enabled, the source control options, such as check out and check in, are available from the main **HL7 Schemas** page, but not on the other pages that you use to work with custom schemas such as the **HL7 Schema Message Type** page. You must check out the entire schema from the HL7 Schemas page before editing the schema using other pages. A Source Control Output window is available from the main **HL7 Schemas** page that captures source control activity from all related HL7 schema pages. For information about setting up source control, see Integrating InterSystems IRIS with Source Control Systems.

<a id="EHL72_intro_production"></a>

### 1.3 An HL7 Version 2 Routing Production

The following figure illustrates the flow of an HL7 Version 2 message through a production that works as an HL7 interface routing engine. It shows elements that are referenced by configuration items, but that are not themselves configuration items. These elements include routing rule sets, data transformations, virtual documents, and schema definitions, all of which you create.

**Outside Production**

**Inside Production**

**Source Applications**

**Target Applications**

> **Diagram:** Adapters · Adapters · Outbound · Inbound · Business · Business · Services · Routing · Operation · Processes · Routing · Rule Sets · Data · Transformations · Schema Definitions

| Vi | rtual |
| --- | --- |
| Doc | uments |

An HL7 Version 2 message flows through a production as follows:

1. An *HL7 business service* receives an incoming message from the specific source application whose messages it is configured to accept.
2. The business service passes the message to a specific *HL7 routing process*. This is a business process that prepares incoming messages from a HL7 business service for delivery outside the production via a specific HL7 business operation.
3. The routing process may validate the message against an expected *HL7 schema definition*. This may be a standard HL7 schema or a custom schema.

  (Not shown) If validation fails, the HL7 routing process passes the message to its configured *bad message handler*. This is an HL7 business operation that disposes of any incoming HL7 messages that fail validation, usually by saving the messages to a file. It may also enter an error in the Event Log or alert an operator.

4. The HL7 routing process applies a *routing rule set* to the message. The routing rule set chooses one or more target business operations and applies any data transformations that may be needed to prepare the message for the target application.
5. In the typical case, some *data transformation* is required to prepare the message for the target. The routing rule set may invoke transformations that are custom coded, but commonly transformations are created using the Data Transformation Language (DTL). DTL can call out to *utility functions* or your own class methods for more complex calculations.
6. When the outgoing message is ready, the routing process passes it to an *HL7 business operation*. The business operation provides the address and framing information required to send HL7 messages to the target application.

  (Not shown) By default, all *HL7 messages* that pass through the production are retained in the production message warehouse for as long as wanted. While in the message warehouse, the contents of HL7 messages are available for tracking and viewing using Management Portal features such as the [HL7 Message Viewer](#EHL72_tools_message_viewer), Message Browser, and Visual Trace, or by issuing an SQL query. You can configure the production to purge old messages automatically or at an administrator’s discretion.

<a id="EHL72_intro_tools"></a>

### 1.4 HL7 Implementation Tools

For information about tools designed to speed up your implementation of HL7 productions and custom schemas, see [HL7 Productivity Tools](EHL7T.md).

<a id="EHL72_tools_schema_structures"></a>

## 2 Using the HL7 Schema Structures Page

The **HL7 Schemas** page enables you to import and view HL7 Version 2 schema specifications. To display this page, select **Interoperability** > **Interoperate** > **HL7 v2.x** > **HL7 v2.x Schema Structures** from the Home page. For general information on using this page, see [Using the Schema Structures Page](EEDI.md#EEDI_tools_schema_structures).

The **HL7 Schemas** page provides an additional tab: Message Types. This tab identifies two message structures as a request/response pair.

For information on creating and editing custom schema categories, see [Using the Custom Schema Editor](#EHL72_customhl7schema_editor).

<a id="EHL72_tools_schema_doctypes"></a>

### 2.1 Viewing a List of Document Types

To list all the document type structures in a category, first select the category and then click the **DocType Structures** tab.

<a id="EHL72_tools_schema_message_structure"></a>

### 2.2 Viewing a Message Structure

To view the internal organization of a message structure, click its name from the **DocType Structures** tab on the **HL7 Schemas** page (select **Interoperability** > **Interoperate** > **HL7 v2.x** > **HL7 v2.x Schema Structures**). The InterSystems product displays the segment structure of the message in the **Structure** section using the following visual cues and naming conventions.

- The segments that comprise the message structure are listed in sequential order from top to bottom.
- Segment names must be all uppercase.
- The three-letter name of each message segment is displayed: MSH, NTE, PID, etc. This name indicates the type of segment that exists at this location in the HL7 message structure. The names of segments that enclose a choice, are repeating, or contain a group of other segments have special characters appended to the name.
- Green dotted lines enclose segments, groups, or fields that are optional.
- Segments that can be repeated have parentheses appended to the segment name. For example, if the PID segment can be repeated, PID( ) appears.
- Segments that enclose a choice of other segments are considered a *union* of segments. These union segments have the word “union” appended to the segment name. Only *one* of the segments contained in the union can appear at this location within the message structure.
- Segments that contain a group of segments have the letters “grp” appended to the segment name. To expand or collapse a group, use the arrow icon next to the group’s name.

Double-clicking a segment name opens up the structure of that segment in a separate window.

To see the message structure in a raw text format, click   .

<a id="EHL72_tools_schema_segment_structure"></a>

### 2.3 Viewing a Segment Structure

To view the structure of a message segment, click on its name in any page similar to the example shown in the [previous section](#EHL72_tools_schema_message_structure). InterSystems products display a table that lists all the fields in that segment. This is the **HL7 Schema Segment** **Structure** page.

For example, if you click the **PR1** segment in the 2.3:ADT_A01 message structure, InterSystems products display the following page.

> **Figure 1** — image omitted (see PDF page 10)

The columns are as follows:

- **Field** — the number to use to access the field within the segment (if you prefer numbers).
- **Description**  — a short description of the field.
- **Property Name** — the name to use to access the field within the segment (if you prefer names).
- **Data Structure** — for more complex field values that use a data structure, you need further syntax details before you can complete the *segment:field* virtual property path. You can get this by clicking on the name in this column
- **Symbol** — indicates the syntax rules for the field. The characters in this column indicate whether you can expect this field to be present, absent, or repeated within the message segment. Possible values are:

| Symbol | Meaning |
| --- | --- |
| ! | (1 only) The field is required; it must occur only once. |
| ? | (0 or 1) The field is optional, but if it occurs, it may occur only once. |
| + | (1 or more) The field may repeat one or more times. |
| * | (0 or more) The field may repeat zero or more times. |
| & | The field may be present, and may repeat, but only under certain<br>conditions. |
| n* | (0 to n) The field repeats a maximum of n times. |

- **Repeat Count** — the maximum number of times the field can repeat (if it repeats, and if there is a maximum).
- **Minimum Length** — the minimum number of characters in the field. Each repeat of the field must contain this number of characters.
- **Maximum Length** — the maximum number of characters in the field. Each repeat of the field may contain this number of characters.
- **Required** — displays R for required, O for optional.
- **Repeating** — displays 1 for true, 0 for false.
- **Code Table** — click on an entry to view the valid codes that may be entered in this field.
- **Alternate Description** — a second, longer description of the field.

You can use this information, particularly the **Property Name** column, to build virtual property paths in the format *segment:field*. The following are examples of virtual property paths involving simple *field* values from the **PR1** segment in the 2.3:ADT_A01 message structure. The () shortcut syntax indicates all available instances of a repeating field, whereas (1) indicates the first instance:

```
PR1grp().PR1:ProcedureType
PR1grp().PR1:ProcedureCode()
PR1grp().PR1:ProcedureCode(1)
PR1grp().PR1:ProcedureCode(x)
PR1grp().PR1:ProcedurePriority
```

<a id="EHL72_tools_schema_data_structure"></a>

### 2.4 Viewing a Data Structure

When you click on a name in the **Data Structure** column, InterSystems displays all the fields in that data structure. This is the **HL7 Data Structure** page. The following columns of the display are most useful:

- The **Component** column lists the numbers you can use to access fields within the segments (if you prefer numbers).
- The **Property Name** column lists the names you can use to access fields within the segments (if you prefer names).
- Click on an entry in the **Data Structure** column (if any) to drill down for detail.
- Click on an entry in the **Code Table** column (if any) to view the valid codes that may be entered in this field.

The following sample page appears when you click the **Data Structure** item called 2.3:XCN in the segment structure page above. The page states that the category 2.3 data structure XCN describes an “Extended Composite ID number and name” and consists of fourteen fields. Of these, some are simple values, some are data structures, and some are codes.

> **Figure 2** — image omitted (see PDF page 12)

Given this information, you can create virtual property paths for the complex PR1grp().PR1:Surgeon field in the message structure 2.3:ADT_A01 as follows:

```
PR1grp().PR1:Surgeon.familyname
PR1grp().PR1:Surgeon.degree
```

<a id="EHL72_tools_schema_code_table"></a>

### 2.5 Viewing a Code Table

When you click on a name in the **Code Table** column, it lists and explains the valid codes for that field. This is the **HL7 Code** **Table** page. The following sample page appears when you click the **Code Table** item called 2.3:200 in the data structure page shown in the [previous section](#EHL72_tools_schema_data_structure).

> **Figure 3** — image omitted (see PDF page 13)

The example above shows that the category 2.3 code table 200 describes a “Name type” that can have the value L, O, M, A, C, or D.

This means that if you have an HL7 message with a `DocType` of 2.3:ADT_A01, it has an optional virtual property with the path PR1grp().PR1:Anesthesiologist.nametype that can contain one of the following values: L, O, M, A, C, or D.

> [!NOTE]
> For details, see [Syntax Guide](EEDI.md#EEDI_syntax).

<a id="EHL72_customhl7schema_editor"></a>

## 3 Using the Custom Schema Editor

The Custom Schema Editor allows you to create a new custom HL7 schema or edit an existing custom HL7 schema. Typically, a custom schema has a base schema, which is a standard schema or another custom schema. When an InterSystems product is using the custom schema to parse a message, if the message type, segment, or other element is not defined in the custom schema, it uses the definition in the base schema. Consequently, you only have to define the elements in the custom schema that are not present in the base schema or require a different definition from the one in the base schema. You cannot edit a standard schema.

The most common reason to define a custom schema is to be able to parse HL7 messages with trailing Z segments. InterSystems products can handle messages with trailing Z segments that are not defined in the schema, but to do any of the following you need to define a custom schema:

- Access field paths in the trailing Z segments in a routing rule, data transformation, or ObjectScript code.
- Validate the trailing Z segments.

If you have a production that is currently using a standard schema and you need to access trailing Z segment field paths in a data transformation or routing rule, you should do the following:

1. Use the Custom Schema Editor in the Management Portal to create a new HL7 schema. Enter a name for the custom schema and specify the base schema. See [Creating a New Custom Schema](#EHL72_custom_new_schema).
2. Define the Z segment that can appear in your message. If your Z segment has similar fields to an existing segment in the base schema, you can copy the definition from the base and then modify it as needed. Otherwise, you can create a new segment. You can add fields, delete fields, or change the order of fields. See [Defining a New Segment](#EHL72_custom_new_segment).
3. For each message type that includes the trailing Z segments, create a message type and structure type in the custom schema that is copied from the underlying schema. Add the Z segment to the end of the structure type. See [Defining a New Message Type and Structure Type](#EHL72_custom_new_type).
4. Modify the business service in your production to use the new custom schema instead of the base schema.
5. Test the production by supplying new messages with the trailing Z segments to the production’s business services. If you view the messages in the message viewer, the Z segments will be shown in blue if they are defined in the schema. Unrecognized segments are shown in black.

Detailed instructions are in the following sections.

<a id="EHL72_custom_new_schema"></a>

### 3.1 Creating a New Custom Schema

To start the Custom Schema Editor from the Management Portal, select **Interoperability** > **Interoperate** > **HL7 v2.x** >**HL7 v2.x** **Schema Structures** from the Home page.

To create a new HL7 schema:

1. Click **New**.

  The system then displays a dialog box with several options.

2. Specify values for the following:
  - **Base Schema** (*required*)—Select the HL7 schema to use as a starting place.
  - **Schema Name** (*required*)—Enter the name for your new schema.
  - **Schema Description**—Enter an optional description.
3. Click **OK**.

Once you have created the custom schema, the Custom Schema Editor presents you with an empty schema, and you can define the message types, structure types, segment structures, data structures, and code tables in it. You have to define only the elements that have different definitions than those in the base schema or that are not defined in the base schema.

The Custom HL7 Schema Editor has the following tabs:

- **Message Types**
- **DocType Structures**
- **Segment Structures**
- **Data Structures**
- **Code Tables**

On each of these tabs, you can copy the elements from an existing base definition by selecting **Copy From Base**. This allows you to create a message type or other element that is an extension of an existing definition without having to reenter the common definitions.

<a id="EHL72_custom_new_segment"></a>

### 3.2 Defining a New Segment

To define a new Z segment, select your new custom schema in the left panel and then select the **Segment Structures** tab. For custom schemas, the **Segment Structures** tab has the **New** and **Copy From Base** buttons and lists the segments that are currently defined in the custom schema. Since the schema doesn’t have any segments defined, the segment structure list is empty. If you are viewing a standard schema, you cannot add new segments and the buttons are not present

> **Figure 4** — image omitted (see PDF page 17)

If you want to define a new segment without copying fields from another segment, click the **New** button and the wizard creates an empty segment. Name the segment and click the **Add Field** button. The wizard creates an empty field and you can fill in the form. For example:

> **Figure 5** — image omitted (see PDF page 17)

If you are creating a segment that is very similar to an existing segment in the base schema, you should choose **Copy From** **Base**, it creates a new segment with the same fields as the specified segment. The Custom Segment Structure Wizard displays the copied fields and has a **New** button after the fields to create a new field. For example, the following segment was copied from the PID segment.

> **Figure 6** — image omitted (see PDF page 17)

Once you have creating the segment either as a new segment or as a copy of a base segment, you can add or update fields as follows:

- Click the **Add Field** button to add a field at the end of the segment.
- Update the form text boxes that define the segment field. You cannot edit the **Property Name** text box. The wizard sets the property name based on the field **Description** value after it removes any spaces or special symbols. The property name is set when you click **OK** to end the wizard.
- Change the order of a field by clicking on the up or down arrows.
- Delete a field from the segment by clicking the red X.

When you have completed entering the fields, click **OK** to save the segment.

You can edit any saved segment in a custom schema by clicking on the segment name and then clicking **Edit**.

Once you have defined your Z segments, you should define the message types and structure types that contain the Z segments.

<a id="EHL72_custom_new_type"></a>

### 3.3 Defining a New Message Type and Structure Type

The Message Type identifies the message and matches the value in the HL7 MSH:9 field. When you define a message type, you specify the sending message structure type, which may be the same as the message type, and the return type. But you specify the segments that can be in the message in the structure type not in the message type. When you create a message type, you can optionally create a structure type at the same time.

To add a Z segment to a message type that is defined in the base schema, copy the message type and structure to the custom schema and then add the trailing Z segment to the structure type. For example, to add the ZPI segment to the ORU_R01 message in a custom schema that has Version 2.5 as the base schema, do the following:

1. Select your custom schema in the left panel, select the **Message Types** tab, and click **Copy From Base**.
2. Select the ORU_R01 message type in the **Message Type to Copy** pull-down. The wizard fills in the new message type name to be the same as the copied message type and sets the **Message Structure** and **Returning Message Type** to match the definition in the base. By checking the box, you automatically create the sending message structure in the custom schema if it is not yet defined. It is created by copying the structure from the base schema. Some versions of the HL7 standard include message type for which two message structures are available. Use the **Alternate Message Structure** to define an additional possible structure for this type.

> **Figure 7** — image omitted (see PDF page 19)

  After you click **OK**, the ORU_R01 message type and the ORU_R01 structure type are defined in the custom schema.

3. Click the **DocType Structures** tab and the ORU_R01 structure type. The custom schema editor displays the graphical representation of the structure type.
4. To begin adding, removing, or modifying segments that are a part of the message structure, click the **Edit** button. The **Edit** button and **Available Segments** section appear only if you are viewing a structure that is a part of a custom schema.

For example, if you are using the Custom Message Structure Wizard to edit a copy of the ORU_R01 structure type, the wizard displays the following:

> **Figure 8** — image omitted (see PDF page 20)

When you are extending a message definition from the base schema, you should use the same segment and structure name as specified in the base schema.

You can drag and drop a segment from the **Available Segments** section to the **Structure** section to put it in the correct position

within the message structure. To focus on adding custom segments, click the Filter button   so that only custom segments appear in the **Available Segments** section.

Once the segments are in the **Structure** section, you can click on the segment to define it as **optional** or **repeating**.

You can also create a group of segments that are optional or repeating as a whole. To create a group:

1. Click on the segment that will be at the top of the group and select **group**. The top level of the group is created, with its name being the same as the segment you selected, but with `grp` appended to it.
2. Click on the top-level group name, and select **optional** or **repeating**. Segments are not saved as a group unless the entire group is identified as optional or repeating.
3. Add segments to the group using drag and drop. A group is not saved if it contains only one segment.

You can also create a set of segments where the structure of the message can contain any one of the segments in the set. To create this set, click on a segment that will be part of the set and select **choice**. The top level of the set is created, with its name being the same as the segment you selected, but with `union` appended to it. You can then drag and drop the other segments that are part of this set; the union is not saved if it contains only one segment.

For more details on the visual cues and naming conventions of the segments in the **Structure** section, see [Viewing a Message Structure](#EHL72_tools_schema_message_structure).

To see the message structure in a raw text format, click   . If you are in edit mode, you can modify the message structure by editing the raw text.

> [!NOTE]
> Once you have defined a message structure in the custom schema, that definition is used for all message types that share the same structure. For example, if you add the ZPI trailing segment to the ORU_R30 structure, the trailing Z segment is allowed in the ORU_R30, ORU_R31, and ORU_R32 message types because they all share the same ORU_R30 structure. It is not necessary to include the message types in the custom schema. The definition from the base schema will use the structure type from the custom schema.

<a id="EHL72_custom_data_struct_code_tables"></a>

### 3.4 Editing Data Structures and Code Tables

Data structures provide a mechanism to specify a field that has a structured value rather than a simple data type, and code tables provide a mechanism to define a set of allowed values for a field. Typically, data structures and code tables are defined by the HL7 standard body and are not defined as custom extensions. The Custom HL7 Schema Editor does allow you to define data structures and code tables in your custom schemas in the rare cases where this is needed. The wizard to edit data structures is very similar to the wizard to edit segments. The wizard to edit code tables allows you to define codes and descriptions for the code table. The codes specify the values that can be used in a field.

<a id="EHL72_tools_message_viewer"></a>

## 4 Using the HL7 Message Viewer Page

InterSystems provides a Message Viewer page for HL7. You can use this page to display, transform, and export HL7 messages (either external files or messages from the production message archives).

To access this page, select **Interoperability** > **Interoperate** > **HL7 v2.x** > **HL7 v2.x Message Viewer**.

<a id="EHL72_tools_document_viewer_options"></a>

### 4.1 Selecting Options

To specify the document to display:

1. For **Document Source**, select **File**, **Message Header ID**, or **Message Body ID**.
2. Specify the document to display:
  - If you selected **File**, use **Browse** to choose a file. For **Document Number in File**, type the number of the document to display.
  - If you selected **Message Header ID** or **Message Body ID**, type the ID of the message header or message body to display.
3. Specify how to parse the document. To do so, select one of the following options for **Document Structure or Schema**:
  - **As received by a business service** — Use the schema as assigned by a business service. If you select this, select a business service from the drop-down list.

    This option enables you to determine the DocType to which a particular business service would assign this document.

  - **Use a specific Schema Category/Version** — Choose a document category from the drop-down list.
  - **Use a specific DocType** — Enter the name of an document structure (<MessageStructure>) in the format *category*`:`*structure*. The parser uses this document structure.
  - **Use content-declared Version:Name** — Use the document structure associated with the document type declared in the document.
  - **Use object's stored DocType** — Use the DocType as declared in the document body object. (This option does not apply to stored documents loaded from a file.)
  - **None** — Do not use any DocType to parse the document. Instead, display the raw segments without transforming any of them into links.

This option enables you to try interpreting documents from a particular data source as different schema category types to determine which DocType is the right one to use when handling documents from that source. There are a variety of reasons why you might need to do this. For example, you might find when you update an external application that it has changed the actual version of the documents it sends, but has neglected to update the type declaration that it sends in these documents. It is also useful in determining which of the built-in categories to use as a schema base, when a document uses a custom document structure.

4. Optionally click **Transform Document?** and specify the transformation details. See [Testing a Transformation](#EHL72_tools_xform).
5. Click **OK**.

<a id="EHL72_tools_viewer_results"></a>

### 4.2 Parsing the Message

The Message Viewer displays the following on the right side of the screen after completing the steps above:

- Summary Report, which contains following basic information about the document:
  - The Data Transformation applied, if applicable
  - The Message ID
  - The DocType
  - The DocType Category
  - The DocType description, if available
  - The number of segments
  - The number of child and parent documents, if applicable
- Message Data, which has one row for each segment in the message structure. Each row contains:
  - Segment number
  - Segment name, such as PID or NTE
  - Field contents and separators, as contained in the message

If the message matches the schema you have selected, segments and elements will appear in blue, as seen below. Clicking on the segments or fields will link to the relevant structure page.

> **Figure 9** — image omitted (see PDF page 24)

<a id="EHL72_tools_viewer_segment_address"></a>

#### 4.2.1 Displaying the Segment Address

To display the segment address, hover the cursor over a segment name in the shaded column. The tooltip displays the following:

- Segment address to use in a virtual property path
- Descriptive name of this segment

> **Figure 10** — image omitted (see PDF page 25)

<a id="EHL72_tools_viewer_field_address"></a>

#### 4.2.2 Displaying the Field Address

To display the field address, hover the cursor over a field within the message structure. The tooltip displays the following:

- The *field* address to use in a [virtual property path](EEDI.md#EEDI_virtual_property_paths) (as a number)
- The *field* address to use in a [virtual property path](EEDI.md#EEDI_virtual_property_paths) (as a name)
- Characters that indicate the syntax rules for this field. The characters can begin with:

| Symbol | Meaning |
| --- | --- |
| ! | (1 only) The field is required; it must occur only once. |
| ? | (0 or 1) The field is optional, but if it occurs, it may occur only once. |
| + | (1 or more) The field may repeat one or more times. |
| * | (0 or more) The field may repeat zero or more times. |
| & | The field may be present, and may repeat, but only under certain conditions. |
| n* | (0 to n) The field repeats a maximum of n times. |
| (m) | m is the maximum number of characters in the field. Each repeat of the field may contain<br>this number of characters. |

> **Figure 11** — image omitted (see PDF page 25)

<a id="EHL72_tools_batch_messages"></a>

#### 4.2.3 Batch Messages

If a field is enclosed with angle brackets (`<,>`) it is a link to a sub-document. Click on it to view that document’s summary report and message data.

Also see [Viewing Batch Messages](#EHL72_tools_viewer_batch_messages).

<a id="EHL72_tools_xform"></a>

### 4.3 Testing a Transformation

To test a transformation:

1. Click **Transform Document?**.
2. For **Choose Data Transformation**, select a data transformation.
3. For **Choose Display Option**, select one of the following:
  - **Transformation Result Only** — Display only the transformed document.
  - **Original Message and Result Together** — Display both the original document and the transformed document.
4. Now do either or both of the following:
  - Click **OK** to display the transformed document.
  - Click **Save Result To File?** to save the transformed document to a file. In this case, also specify a path and filename.

    The default directory is the management directory for the active namespace. For example, if you installed InterSystems IRIS into the directory `C:\MyIRIS` and your current namespace is `MyNamespace`, the file is saved as `C:\MyIRIS\Mgr\MyNamespace\`*filename*

<a id="EHL72_tools_viewer_batch_messages"></a>

### 4.4 Viewing Batch Messages

The **HL7 Document** page handles a message differently if it is a group of HL7 messages in batch format, rather than a single HL7 message. Specifically, it allows you to walk through the batch message structure one level at a time.

The following display is the result of asking to view a batch message that begins with an FHS segment. InterSystems parses the batch message and finds that it has 3 segments: FHS, FTS, and a block of child documents in between. The block contains two child documents; each beginning with BHS and ending with BTS. The message is a two-level batch message.

The Message Viewer assigns the child documents the identifiers <2> and <33>. It displays the top-level parent document, using links (<2> and <33>) to represent the two child documents. The display is as follows:

> **Figure 12** — image omitted (see PDF page 26)

When you click on a child document link in an HL7 batch message display, a new browser window opens to display the child document. The Message Viewer window, with the top-level parent, remains open in the original browser window.

The next display is the result of clicking the child document link <2> in the previous display. This example is a two-level batch message, so the child document <2> has children of its own: child documents <3> through <32>.

This example highlights a useful navigation feature of the Message Viewer. If there are more than 10 child documents in a batch message, the Message Viewer displays links to the first five and last five child documents. Between the lists is a text field, into which you can enter any identifier number between the first and last numbers. After you enter a number, click **Other**. A new browser window opens to display the child document.

> **Figure 13** — image omitted (see PDF page 27)

The next figure is the result of clicking the child document link <6> in the previous figure. Since this is the lowest level of the batch message hierarchy, message <6> shown in the following image is a normal HL7 Version 2 message that begins with an MSH segment.

> **Figure 14** — image omitted (see PDF page 27)

When you are done viewing messages in the batch message hierarchy, you can close all the pop-up browser windows until the top-level parent document remains in the original Message Viewer window. From here, you may return to other Management Portal activities.

<a id="EHL72_config"></a>

## 5 Configuring the Production for HL7

This page describes how to configure a production to include an HL7 routing interface. It also describes how to create a new HL7 routing production, if you do not yet have a production.

This page discusses tasks that you perform on the **Production Configuration** page. Also see [Defining Routing Rule Sets for HL7](#EHL72_ruleset).

<a id="EHL72_config_build"></a>

### 5.1 Creating a New HL7 Routing Production

You can create a new HL7 routing production as follows:

1. In the Management Portal, switch to the appropriate namespace.

  To do so, select the name of the current namespace in the title bar, then click the name of the appropriate namespace in the resulting list.

2. Select **Interoperability** > **List** > **Productions**.
3. Select **New** to invoke the Production Wizard.
4. Enter a **Package Name**, **Production Name**, and **Description**.
5. Choose the **HL7 Messaging** production type and select **OK**.

The starter production has one interface, whose elements are:

- **HL7FileService** — A disabled HL7 file service with default settings
- **MsgRouter** — An HL7 routing process with an empty routing rule set
- **HL7FileOperation** — A disabled HL7 file operation with default settings

When you build an HL7 routing production, you create and configure many such interfaces. You can start by enabling these starter elements, copying them, renaming them, and modifying them to suit your needs. As you build an interface, it frequently happens that while configuring one item you must enter the name of another item that you have not yet created. *A clear naming convention is essential to avoid confusion.* For suggestions, see [Naming Conventions](EGBP.md#EGBP_naming_conventions). For rules, see [Configuration Names](ECONFIG.md#ECONFIG_bushost_names).

In addition to interface elements, the starter production provides several elements that do not route HL7 messages, but that provide supporting functionality for the production:

- **Bad Message Handler** — A built-in destination for messages that fail validation.
- `Ens.Alert` — A routing process with a routing rule set that you can configure to [route alert messages](#EHL72_alerts) to different email business operations depending on the source of the alert (that is, which element is in trouble) and various conditions (such as the time of day) to suit your corporate schedules and procedures.
- **EmailAlert** — Email business operations that can be configured to send a text message (such as an alert) to an email address.

<a id="EHL72_business_service"></a>

### 5.2 Adding HL7 Business Services

For your production to receive HL7 messages from outside your InterSystems product, you must add an HL7 business service to the production configuration. To add HL7 business service to a production, you must create it, integrate it into the production, and configure it as needed. The following subsections provide the details.

<a id="EHL72_business_service_create"></a>

#### 5.2.1 Creating an HL7 Business Service

To add an HL7 business service to a production:

1. Display the production in the **Production Configuration** page of the Management Portal (select **Interoperability** > **Configure** > **Production** from the Home page).
2. In the **Services** column, click the Add button (a plus sign).
3. Click the **HL7 Input** tab.
4. Click one of the following from the **Input type** list:
  - **TCP**
  - **File**
  - **FTP**
  - **HTTP**
  - **SOAP**

This choice selects the host class for your business service.

5. For **HL7 Service Name**, type the name of this business service. The name should be unique among the business services. Do not use periods or spaces.

  The default is the name of the class on which this service is based.

6. For **HL7 Service Target**, select one of the following:
  - **Create New Router** — InterSystems adds a routing process to the production and configures the business service to use that process as a target. You can edit the details later.
  - **None for Now** — No target is specified for this business service.
  - **Choose From List** — In this case, also select an existing business host from the drop-down list.
7. Click **OK**.

In addition to the HL7 business services used here, InterSystems provides two simple business services: `EnsLib.File.PassthroughService` and `EnsLib.FTP.PassthroughService`. You can select either of these if you simply need to pass a file through the production, and do not want to parse or format the file as HL7.

If you want the production to receive data that is not an HL7 message, see [Defining Business Services](EGDV.md#EGDV_busservice). Also see [Connectivity Options](EGIN.md#EGIN_options_connectivity).

<a id="EHL72_business_service_integrate"></a>

#### 5.2.2 Integrating and Configuring an HL7 Business Service

To integrate a new HL7 business service into a production, you must associate it with the routing process or business operation to which it relays messages. Additionally, if you expect the business service to receive nonstandard message structures you will need to create a custom HL7 schema definition to parse and validate these messages. To do this:

1. Complete the instructions for creating any **Target Config Names** or **Message Schema Category** items that your HL7 business service needs. The items might be:
  - An [HL7 routing process](#EHL72_routing_process) (for a routing interface). See the [next section](#EHL72_routing_process).
  - An [HL7 business operation](#EHL72_business_operation) (if your design bypasses a routing process for this interface and simply relays messages from the incoming business service to the outgoing business operation). See [Adding HL7 Business Operations](#EHL72_business_operation).
  - A custom HL7 schema definition, to parse the incoming HL7 messages. For information on creating custom schema categories, see [Creating Custom Schema Categories](EEDI.md#EEDI_customschema).
2. Return to the diagram on the **Production Configuration** page. Select the new HL7 business service. If the **Target Config** **Names** and **Message Schema Category** fields were previously blank, configure them now, and click **Apply**.
3. Configure additional settings of the business service, as needed. For details, see [Settings of an HL7 Business Service](#EHL72_settings_bs).

<a id="EHL72_routing_process"></a>

### 5.3 Adding HL7 Routing Processes

To add an HL7 routing process to a production, you must create it, integrate it into the production, and configure it as needed. The following subsections provide the details.

<a id="EHL72_routing_process_create"></a>

#### 5.3.1 Creating an HL7 Routing Process

To add an HL7 routing process to a production:

1. Display the production in the **Production Configuration** page of the Management Portal (select **Interoperability** > **Configure** > **Production** from the Home page).
2. In the **Processes** column, click the Add button (a plus sign).
3. Click **HL7 Message Router** for the business process option; the router class defaults to `EnsLib.HL7.MsgRouter.RoutingEngine`.
4. For **HL7 Router Name**, type the name of this business process. The name should be unique among the business processes. Do not use periods or spaces.

  The default is the name of the class on which this process is based.

5. For **Routing Rule Name**, do one of the following:
  - Select an existing routing rule from the **Routing Rule Name** drop-down list.
  - Select **Auto-Create Rule** and type a rule name into **Routing Rule Name**. In this case, the wizard creates the routing rule class in the same package as the production.
6. Click **OK**.

<a id="EHL72_routing_process_integrate"></a>

#### 5.3.2 Integrating and Configuring an HL7 Routing Process

To integrate a new HL7 routing process into a production, you must associate it with the business service that receives its incoming messages, and with the routing rule set that determines its actions based on those messages. To do this:

1. Select the [HL7 business service](#EHL72_business_service). In the menu to the right of the screen, click the **Settings** tab and open the **Basic Settings** menu. In the **Target Config Names** field, enter the name of the new HL7 routing process.
2. Create a [routing rule set](#EHL72_ruleset). Select the routing process in the configuration diagram. In the **Business Rule Name** field, enter the full name of the new routing rule set.
3. Configure additional settings of the routing process, as needed. For details, see [Settings for HL7 Routing Processes](#EHL72_settings_bp).

<a id="EHL72_sequence_manager"></a>

### 5.4 Adding HL7 Sequence Managers

HL7 messages can become out of sequence for various reasons, particularly when multiple processors are handling them. In some cases, it is desirable to ensure that HL7 messages are processed in the correct sequence. In such cases, you can add an HL7 sequence manager to the appropriate part of the production.

An HL7 sequence manager is a business process that accepts incoming HL7 messages (possibly from multiple sources), then forwards the messages to a target configuration item in the order specified by the MSH:13 SequenceNumbers field in the messages.

The sequence manager can detect duplicate messages and timing gaps between messages. It also determines when the timing gaps between sequential messages are sufficiently large to indicate a problem. Its level of sensitivity can be adjusted using its configuration settings.

To build an HL7 sequence manager for use in an HL7 message routing production, you must [create and configure it](#EHL72_sequence_manager_create) and then [integrate it](#EHL72_sequence_manager_integrate) into the production. This topic explains each step.

> [!IMPORTANT]
> The HL7 Sequence Manager is a HL7-compatible store-and-forward application and does not support the HL7 Sequence Number Protocol as defined in Chapter 2, section 2.10.1 of the *HL7 Standard*.

<a id="EHL72_sequence_manager_create"></a>

#### 5.4.1 Creating an HL7 Sequence Manager

To add an HL7 sequence manager to a production:

1. Display the production in the **Production Configuration** page of the Management Portal (select **Interoperability** > **Configure** > **Production** from the Home page).
2. In the **Processes** column, click the Add button (a plus sign).
3. Select `EnsLib.HL7.SequenceManager` from the **ProcessClass** list.
4. For **Name**, type the name of this business process. The name should be unique among the business processes. Do not use periods or spaces.

  The default is the name of the class on which this process is based.

5. Click **OK**.

A production can have multiple sequence managers, if needed.

<a id="EHL72_sequence_manager_integrate"></a>

#### 5.4.2 Integrating and Configuring an HL7 Sequence Manager

To integrate a new HL7 sequence manager into a production, you must associate it with the business service that receives its incoming messages, and with the target destination for the messages that it sends, once it has sorted out their proper sequence. To do this:

1. Select the [HL7 business service](#EHL72_business_service). In the **Target Config Names** field, enter the name of the new HL7 sequence manager.
2. Return to configuring the HL7 sequence manager. Provide it with a list of **Output Target Config Names** for successful messages.
3. If you want the sequence manager to check for duplicate messages, set **Enable Duplicated Message Check** to True.

  If you want to save the duplicate messages for troubleshooting purposes, create a [HL7 business operation](#EHL72_business_operation) to receive them. In the **Duplicated Message Target** field enter the name of the new HL7 business operation.

4. If you want the sequence manager to check for out-of-sequence messages, set **Perform Sequence Number Check On** to `Sender` or `Receiver` and configure the details of sequence checking by setting values for **Large Gap Size** and **Message** **Wait Timeout**. Otherwise, set **Perform Sequence Number Check On** to `None`.

  If you want to save the out-of-sequence messages for troubleshooting purposes, create a [HL7 business operation](#EHL72_business_operation) to receive them. In the **Out Of Sequence Message Target** field, enter the name of the new HL7 business operation.

5. If you want the sequence manager to transform messages before sending them outside your InterSystems product, set **Perform Output Transformation On** to `Sender` or `Receiver` and set a value for the **Output Facility Application**. Otherwise, set **Perform Output Transformation On** to `None`.
6. Identify any **Passthrough Message Types** that the sequence manager should simply send to the **Output Target Config** **Names** without checking or transforming them.
7. Configure additional settings of the sequence manager, as needed. For details, see [Settings for HL7 Sequence Managers](#EHL72_settings_sequence_manager).

<a id="EHL72_sequence_manager_api"></a>

#### 5.4.3 Accessing HL7 Sequence Data Programmatically

You can access the runtime data of the Sequence Manager via SQL. To do so, execute a query on the table `EnsLib_HL7.SM.RuntimeData.Thread`. This table provides the following string fields:

**Application**

The name of the sending or receiving application, as taken from the HL7 messages.

**Facility**

The name of the sending or receiving facility, as taken from the HL7 messages.

**Thread**

One of the following strings:

- `main`
- `resend`

**Type**

  One of the following strings:

- `Sender`
- `Receiver`

**NextSequenceNumber**

  Identifies the next number in the sequence for the given facility, application, thread, and type.

A sample SQL query might be as follows:

```sql
SELECT Application,Thread,Type,NextSequenceNumber FROM EnsLib_HL7.SM.RuntimeData.Thread WHERE Facility
 = 'mine'
```

<a id="EHL72_business_operation"></a>

### 5.5 Adding HL7 Business Operations

To send HL7 messages from a production, you must add an HL7 business operation. To add an HL7 business operation to a production, you must create it, integrate it into the production, and configure it as needed. The following subsections provide the details.

<a id="EHL72_business_operation_create"></a>

#### 5.5.1 Creating an HL7 Business Operation

To add an HL7 business operation to a production:

1. Display the production in the **Production Configuration** page of the Management Portal (select **Interoperability** > **Configure** > **Production** from the Home page).
2. In the **Operations** column, click the Add button (a plus sign).
3. Click **HL7 Output**.
4. Click one of the following from the **Output type** list:
  - **TCP**
  - **File**
  - **FTP**
  - **HTTP**
  - **SOAP**

This selection determines the host class for this business operation.

5. For **Operation Name**, type the name of this business operation. The name should be unique among the business operations. Do not use periods or spaces.

  The default is the name of the class on which this operation is based.

6. Click **OK**.

In addition to the HL7 business operations used here, InterSystems provides two simple business operations: `EnsLib.File.PassthroughOperation` and `EnsLib.FTP.PassthroughOperation`. You can select either of these if you simply need to pass a file through the production, and do not want to parse or format the file as HL7.

If you want the production to send data that is not an HL7 message, see [Defining Business Operations](EGDV.md#EGDV_busop). Also see [Connectivity Options](EGIN.md#EGIN_options_connectivity).

<a id="EHL72_business_operation_integrate"></a>

#### 5.5.2 Integrating and Configuring an HL7 Business Operation

To integrate a new HL7 business operation into a production, simply identify it as a target that receives messages. To do this, you must configure the item that sends messages to the HL7 business operation and enter the configured **Name** of the HL7 business operation into the appropriate field:

- For a routing interface, enter the name in the **Target** field of the [routing rule set](#EHL72_ruleset).
- If your design uses a pass-through interface that simply relays messages from the incoming business service to the outgoing business operation, enter the name in the **Target Config Names** field of the [HL7 business service](#EHL72_business_service).
- Configure additional settings of the business operation, as needed. For details, see [Settings for HL7 Routing Operations](#EHL72_settings_bo).

<a id="EHL72_alerts"></a>

### 5.6 Email Alerts

Alerts provide the ability to send notification to a user device while a production is running. The intention is to alert a system administrator or service technician to the presence of a problem. Alerts may be sent via email or other mechanism. For details, see [Configuring Alerts](ECONFIG.md#ECONFIG_alerts).

The starter HL7 routing production provides the following elements to support alerts:

- Ens.Alert — The starter production provides a built-in Ens.Alert element. This Ens.Alert is a routing process with an associated routing rule set called `AlertRule`.

  You can configure `AlertRule` to route alert messages to different business operations depending on the source of the alert message (that is, which element is in trouble) and various conditions (such as time of day).

  To configure `AlertRule`, follow a similar procedure to the one for [HL7 routing rule sets](#EHL72_ruleset), except:

  - For the **Message Class**, choose `Ens.AlertRequest`
  - In the **Target** field, choose or type the configured name of an email business operation.
- EmailAlert — This is an ordinary email operation that can be configured to send a text message (such as the body of an alert) to an email address.

  You can configure any number of destinations that copy these starter operations. At runtime, your `AlertRule` routing rule set determines which destination is appropriate to use.

<a id="EHL72_ruleset"></a>

## 6 Defining Routing Rule Sets for HL7

When creating a routing rule set for an HL7 interface, your goal is to tell the production what to do with the source message based on the segments found within it. Sometimes it matters which segments are found; sometimes it matters which values are found within those segments.

In ordinary rule sets, each rule returns a value to the business process that invoked the rule set. In a routing rule set, a rule usually directs an HL7 message to a destination, possibly transforming the HL7 message before sending it.

When you create rule sets, do not use reserved package names; see [Reserved Package Names](EGDV.md#EGDV_reserved_pkg) in *Developing Productions*.

For information on using the rule editor, see [Working with Rule Sets](EBUS.md#EBUS_rulesets).

1. When you create a new HL7 routing process using the Business Rule Wizard, InterSystems creates a new, empty routing rule set to accompany the new routing process. Its information tables contain the following values:
  - **Package Name** — The package that contains the production class. For example, if you used the wizard to add a routing process to a production called `TestRule.MyTest`, the associated routing rule has a **Package Name** of:

    `TestRule`

  - **Rule Name** — The simple **Routing Rule Name** that you chose in the wizard, such as:

    `MyRule`

    The combination of the **Package Name** and **Rule Name** identify the rule uniquely within the namespace. The full name for any rule definition is the **Package Name** and **Rule Name** connected by a dot (.) as in:

    `TestRule.MyRule`

    This full name, rather than the **Rule Name**, is the correct value to use in the **BusinessRuleName** field when configuring an [HL7 routing process](#EHL72_routing_process). The Business Process Wizard sets this up automatically.

  - **Routing Engine Class** — The default **Router Class** from the wizard; do not change it:

    `EnsLib.HL7.MsgRouter.RoutingEngine`

2. You may also enter additional fields for your own rule reporting purposes:
  - **Report Group** — Value to be used to group rules for reporting
  - **Report Name** — Display value for the rule report group
  - **Short Description** — Optional short description of this Rule Definition.
3. See [Using the Rule Constraint Editor](EBUS.md#EBUS_rules_constraints) for details on entering the constraints of a routing rule.
4. Once you have created a new rule, you may add **Conditions** and **Actions** to it. For details, see [Working with Rule Sets](EBUS.md#EBUS_rulesets). As you add **Conditions** to each rule, remember these tips:
  - **Conditions** evaluate AND operators first, then OR.
  - **Conditions** can refer to properties of the HL7 message object. Within **Conditions**, the special variable `Document` represents the HL7 message object, as in the following examples. For HL7 batch documents, you can use the special variable `Document.Parent` to represent the parent message object.

    ```
    Document.Name
    Document.Parent.DocType
    Document.{PIDgrp.PV1grp.PV1:18}
    Document.{PIDgrp.PID:PatientName.familylastname}
    Document.{ORCgrp(1).OBRuniongrp.OBRunion.OBR:4.3}
    ```

> [!NOTE]
> For compatibility with past releases, the special variables `HL7` and `HL7.Parent` are supported as alternatives to `Document` and `Document.Parent`.

    A dot separates the `Document` variable from the property name. This name may be:

    - Any of the class properties: `DocType`, `TypeCategory`, `BuildMapStatus`, or `Name`.
    - A virtual property, referenced using any of the following conventions:
      - [Curly brackets](EEDI.md#EEDI_curly_bracket)

        `{`*segmentPath*`:`*field*`}`

      - [Square brackets](EEDI.md#EEDI_square_bracket)

        `[`*segmentName*`:`*field*`]`

      - [Round brackets](EEDI.md#EEDI_round_bracket) or parentheses

        `(`*multi-valued-property-path*`)`

      - [Angle brackets](EEDI.md#EEDI_angle_bracket)

        `<`*context*`|`*expression*`>`

Details are available in [Syntax Guide](EEDI.md#EEDI_syntax) section of *Using Virtual Documents in Productions*. However, you do not need to enter properties by typing; you can browse for properties as described in [Working with Rule Sets](EBUS.md#EBUS_rulesets).

5. Complete the instructions in the next several topics for creating any **Source**, **Target**, or **Transform** items that your routing rule set needs. The items might be:
  - An [HL7 business service](#EHL72_business_service), to route messages to the rule
  - A [DTL data transformation](#EHL72_transformation), to transform the message before sending it
  - An [HL7 business operation](#EHL72_business_operation), to route the message to an external application
  - An [HL7 routing process](#EHL72_routing_process) may be either a **Source** or a **Target**

As you create items, return to the Message Routing Rule Editor to add them to the appropriate fields of the rule definition.

6. Return to the diagram on the **Production Configuration** page. Select the corresponding [HL7 routing process](#EHL72_routing_process). In the **BusinessRuleName** field, enter the full name of the new routing rule set.

Note that for Hl7 routing rules, the rule editor provides a [test option](EBUS.md#EBUS_debug_test) where you can paste the raw text of an HL7 message.

<a id="EHL72_transformation"></a>

## 7 Defining DTL Data Transformations for HL7

Each interface may require some number of data transformations. When you create transformations, do not use reserved package names; see [Reserved Package Names](EGDV.md#EGDV_reserved_pkg).

> [!IMPORTANT]
> Do not manually change HL7 escape sequences in the data transformation; InterSystems handles these automatically.

You use the **Data Transformation Builder** page to create data transformations (select **Interoperability** > **Build** > **Data Transformations** from the Home page). For general information on using this page, see [Developing DTL Transformations](EDTL.md).

The following figure shows the **Data Transformation Builder** page:

> **Figure 15** — image omitted (see PDF page 39)

Note the following tips:

- Have [Developing DTL Transformations](EDTL.md) handy.
- Be clear about the value you want for the **create** option of the data transformation class. **create** may have one of the following values:
  - `new` — Create a new object of the target type, before executing the elements within the data transformation. Any source segments that you do not explicitly assign to the target object are ignored. This is the default.
  - `copy` — Create a copy of the source object to use as the target object, before executing the elements within the transform.
  - `existing` — Use an existing object, provided by the caller of the data transformation, as the target object.

To create a target object that is an exact copy of the source, do not use an action like this:

```
<assign property='target' value='source' />
```

Instead use the `create='copy'` attribute in the data transformation class.

- Ensure that the data transformation class identifies the correct [schema category](EGBP.md#EGBP_interface_schema) for:
  - The *sourceDocType* attribute
  - The *targetDocType* attribute

The [schema category](EGBP.md#EGBP_interface_schema) may be the same or different for the source and target objects.

- Ensure that the **Transform** tab specifies the scripting *language* that you want to use for all the expressions and **code** actions within that data transformation. ObjectScript is the default language.
- Use **assign** actions to assign HL7 segments from the source message to the target message by drag and drop operations.

  Possibly, you will want to use a combination of techniques. You can first generate a line of code by dragging, then fine-tune the code by editing the text.

- The data transformation can refer to properties of the HL7 message object, including:
  - The class properties `DocType`, `TypeCategory`, `BuildMapStatus`, and `Name`.
  - Virtual document properties as described in [Curly Bracket {} Syntax](EEDI.md#EEDI_curly_bracket).

Within the data transformation class code, the special variables `source` and `target` represent the respective HL7 message objects, as in the following examples:

`source.Name`

`target.DocType`

`source.{PIDgrp.PV1grp.PV1:18}`

`target.{PIDgrp.PID:PatientName.familylastname}`

`source.{ORCgrp(1).OBRuniongrp.OBRunion.OBR:4.3}`

- Assign any literal string values, or make conditional assignments. See [Syntax Rules](EDTL.md#EDTL_syntax).

> [!NOTE]
> A string literal cannot include XML reserved characters. It also cannot include separator characters used by HL7.

  Also, the HL7 null mapping code `""` requires special handling. The following example tests for the null mapping code in the source message and replaces it with a blank string in the target message:

  ```xml
  <if condition='source.{PV1:7().4}=""""""'>
  <true>
  <assign property='target.{PV1:7().4}' value='""' />
  </true>
  </if>
  ```

  For details, see [Null Mapping Codes](#EHL72_null_mapping).

- For simple calculations, the DTL data transformation can:
  - Invoke ObjectScript utility functions
  - Use ObjectScript expressions in the DTL [code](EDTL.md#EDTL_code) action
  - Invoke the DTL [sql](EDTL.md#EDTL_sql) action

For more complex calculations, you can write your own class methods and invoke them from a [code](EDTL.md#EDTL_code) action, or from the value string in another DTL element.

- Include descriptions of the transformation and each action.
- Compiling the data transformation also saves it.
- To use the DTL data transformation in the production, simply enter its full package and class name in the **Transform** field of a [routing rule set](#EHL72_ruleset).

<a id="EHL72_transformation_longsegments"></a>

### 7.1 Transforming Long Segment Fields

The ObjectScript method used by DTL transformations, `GetValueAt`, truncates HL7 segment fields at 3.6MB. Therefore, when transforming a field that is longer than 3.6MB, you cannot use the left-to-right drag action in the DTL Editor. For example, if an `OBX:5` field exceeds 3.6MB, you cannot use the DTL Editor to drag the source field to the target because it will be truncated. Similarly, custom code should not call `GetValueAt` if you are transforming fields longer than 3.6MB.

> [!NOTE]
> InterSystems IRIS for Health does not impose a specific application-level character limit on an HL7 message when it is received. However, an individual streamlet used to store SDA data cannot exceed 3,000,000 characters.

Do not include very large binary documents, such as radiology images, directly in an HL7 message intended for storage as SDA. Instead, HL7 recommends using the RP (reference pointer) value type. With this value type, OBX-5.1 contains a URL that references a document stored outside InterSystems IRIS for Health.

To transform fields longer than 3.6MB, you need to use a Code action to add custom code to the transformation. This custom code must include one of the following methods in the EnsLib.HL7.Segment class to read the value of the field from the source into a stream: `GetFieldStreamRaw()`, `GetFieldStreamUnescaped()`, or `GetFieldStreamBase64()`

These Get methods take 3 arguments: the stream output argument, the VDoc path of the field, and the `pRemainder` output argument. The `pRemainder` argument will be filled with all fields that come after the one being extracted. For example:

```objectscript
/// Segment:  OBX|1|2|3|4|5|6|7
do source.GetFieldStreamRaw(.stream, "OBX:5", .rem)
/// rem contains: |6|7
```

Once the custom code has the field value in a stream, it must use one of the following methods of EnsLib.HL7.Segment to store the value in the target: `StoreFieldStreamRaw()`, `StoreFieldStreamUnescaped()`, or `StoreFieldStreamBase64()`.

These Store methods accept three arguments: the stream to store in the field, the VDoc path of the field in which to store the stream, and a `pRemainder` argument. If the `pRemainder` argument is not specified, then all target fields after the field being stored are deleted. For example:

```objectscript
/// Before: OBX|1|2|3|4|5|6|7
do target.StoreFieldStreamRaw(stream, "OBX:5")
/// After: OBX|1|2|3|4|<stream>
/// |6|7 are gone because a remainder was not specified.
```

If `pRemainder` is specified, then all fields after the one being stored will be replaced with what is in `pRemainder`.

```objectscript
/// Before: OBX|1|2|3|4|5|6|7
do target.StoreFieldStreamRaw(stream, "OBX:5", "|six|seven")
/// After: OBX|1|2|3|4|<stream>|six|seven
```

> [!IMPORTANT]
> The target segment becomes immutable once a Store method is called, therefore it must be the last change made to the segment.

The following example shows how to extract the field from the source and store it in the target. It assumes that the custom code made edits to the target fields that come after the 3.6MB+ field *before calling the Store method*; this approach is required because the segment becomes immutable after calling the Store method. The sample code does not take the remainder from the source and store that in the target because that would revert edits that were already made to fields that come after the target’s long field. Therefore, you would take the stream field from the source, but the remainder from the target, and store both of those in the target:

```objectscript
/// previous code makes edits to fields that come after OBX:5 in the target
do source.GetFieldStreamRaw(.stream, "OBX:5",.rem)
do target.StoreFieldStreamRaw(stream, "OBX:5", rem)
///Segment is now immutable
```

Doing it this way prevents edits made to target fields that come after OBX:5 from being reverted or deleted.

<a id="EHL72_null_mapping"></a>

### 7.2 Null Mapping Codes

There are HL7 applications that use a *null mapping* convention. According to this convention, the source application can send a field that consists of two consecutive double-quote characters (`""`) to signify *if you have data in this field, delete it* *from your application*.

Many target applications do not expect these instructions and are not designed to respond to them. If this is the case, and the double quotes are saved in the target application as actual patient data, the application users see double-quote characters on their screens. This can be annoying and misleading.

When your source application uses a null mapping convention, your HL7 data transformation can check for null mapping entries in HL7 fields and replace them with empty strings, or otherwise fill in data for the benefit of the target application.

The following <if> statement represents the simplest case. It checks for a null mapping in the source and replaces it with an empty string in the target. The <if> *condition* tests for the null mapping code `""` using a string of 2 quoted quotes. This results in a total of 6 double-quote characters, not including the single quotes that wrap the entire *condition* value. (Count carefully!)

```xml
<if condition='source.{PV1:7().4}=""""""'>
<true>
<assign property='target.{PV1:7().4}' value='""' />
</true>
</if>
```

In the above example, the <assign> *value* indicates a empty string using 2 consecutive double-quote characters, with single quotes wrapping the entire *value*.

The following syntax is equally valid:

```xml
<if condition='source.{PV1:7().4}=&quot;&quot;&quot;&quot;&quot;&quot;'>
<true>
<assign property='target.{PV1:7().4}' value='&quot;&quot;' />
</true>
</if>
```

You can achieve more sophisticated goals for handling null mappings. The following example takes alternative actions based on whether there is actually a value in {PV1:3}. If the field contains a null mapping code the <true> element executes. Otherwise the <false> element executes.

```xml
<if condition='source.{PV1:3}=""""""'>
<true>
<assign property='target.{PV1:3.1}' value='source.{PV1:PatientType}' />
<assign property='target.{PV1:3.2}' value='source.{PV1:PatientType}' />
</true>
<false>
<code><![CDATA[
 // Dr Chart pulls subfields as follows:
 // 1 location, 2 desc, 3 room, 4 bed, 5 wing, 6 floor
]]></code>
<assign property='target.{PV1:3.1}' value='source.{PV1:3.1}' />
<assign property='target.{PV1:3.2}' value='source.{PV1:3.1}' />
<assign property='target.{PV1:3.3}' value='source.{PV1:3.2}'  />
<assign property='target.{PV1:3.4.1}' value='source.{PV1:3.3}'  />
<assign property='target.{PV1:3.5}' value='source.{PV1:3.1}'  />
</false>
</if>
```

<a id="EHL72_search_tables"></a>

## 8 Defining HL7 Search Tables

The HL7 search table class, `EnsLib.HL7.SearchTable`, automatically indexes popular HL7 properties; see the subsection [Properties That Are Indexed by Default](#EHL72_search_tables_default_properties).

If you need more items to search, you can create a subclass. The subclass inherits the `Identifier` property, plus the infrastructure that makes search tables work. For details, see [Defining a Search Table Class](EEDI.md#EEDI_search_tables_defining).

For HL7, InterSystems supports an additional value for `PropType`. You can use `DateTime:HL7` in addition to the types listed in [Using Virtual Documents in Productions](EEDI.md).

When you create search tables, do not use reserved package names; see [Reserved Package Names](EGDV.md#EGDV_reserved_pkg).

<a id="EHL72_search_tables_default_properties"></a>

### 8.1 Properties That Are Indexed by Default

When you choose `EnsLib.HL7.SearchTable` as your search table class, it enables InterSystems to search HL7 messages for the following virtual properties.

| Choose... | To refer to this value... |
| --- | --- |
| MSHTypeName | The message structure name.To create this string, InterSystems concatenates the following<br>values from the HL7 message:<br>• The MSH message header segment<br>Field 9 (message type)<br>Subfield 1 (message type: ADT, ORM, etc)<br>• The literal character<br>_<br>• The MSH message header segment<br>Field 9 (message type)<br>Subfield 2 (trigger event: A01, A12, O01 2, etc)<br>_<br>The result is a message structure name in the format ADT A01, ADT A12, ORM O01 2,<br>_ _ _ _<br>etc. |
| MSHControlID | The unique identifying number for this message. The production retrieves this value from:<br>• The MSH message header segment<br>Field 10 (message control ID)<br>InterSystems interprets this value as a case-sensitive string. |
| PatientID | The patient identifier for this message. This is a field whose location has shifted as the<br>HL7 standard has evolved. For this reason, InterSystems looks for this value in all of the<br>following locations. That way, the patient identifier can be found regardless of which HL7<br>schema category the message conforms to:<br>• The PID patient identifier segment<br>Field 2 (patient external identifier)<br>Subfield 1 (patient identifier)<br>• The PID patient identifier segment<br>Field 3 (patient identifier list), all entries in the list<br>Subfield 1 (patient identifier)<br>• The PID patient identifier segment<br>Field 4 (patient identifier list), all entries in the list<br>Subfield 1 (patient identifier) |
| PatientName | The PID patient identifier segment<br>Field 5 (patient name) |
| PatientAcct | The PID patient identifier segment<br>Field 18 (patient account number)<br>Subfield 1 (ID) |

<a id="EHL72_search_tables_examples"></a>

### 8.2 Examples

The following example consists of one virtual property path that uses {} syntax. This <Item> element refers to the value at Segment 1, Field 10 of the HL7 message:

```xml
<Item DocType=""
      PropName="MSHControlID"
      PropType="String:CaseSensitive"
      StoreNulls="true" >
      {1:10}
</Item>
```

The following more complex <Item> element uses the ObjectScript _ operator to concatenate three strings. From left to right, these are:

- The value within Segment 1, Field 4
- A literal `-` character
- The value within Segment 1, Field 3

```xml
<Item DocType=""
      PropName="SendingFacilApp" >
      {1:4}_"-"_{1:3}
</Item>
```

The following <Item> example uses most of the possible syntax options: concatenation, virtual properties, a literal hyphen character (`-`), and the ObjectScript string function $PIECE:

```objectscript
XData SearchSpec [ XMLNamespace="http://www.intersystems.com/EnsSearchTable" ]
{
<Items>
 <Item DocType="Mater:ORM_O01 "
       PropName="RelationKey" >
 $P(
 {ORCgrp(1).OBRuniongrp.OBRunion.OBR:UniversalServiceID.text},"-",1,2
 )_"-"_{MSH:12}
 </Item>
</Items>}
```

The following sample search table class provides several examples of valid <Item> entries. This class inherits from `EnsLib.HL7.SearchTable`, as is required for HL7 search tables. Comments above each group of <Item> entries describe the purpose of that set of entries. For details about {} or [] syntax, see [Syntax Guide](EEDI.md#EEDI_syntax).

```objectscript
Class Demo.HL7.MsgRouter.SearchTable Extends EnsLib.HL7.SearchTable
{
XData SearchSpec [ XMLNamespace="http://www.intersystems.com/EnsSearchTable" ]
{
  <Items>
   <!-- Items that do not depend on DocType, indexing any HL7 message -->
   <Item DocType="" PropName="SendingFacilApp" >{1:4}_"|"_{1:3}</Item>
   <Item DocType="" PropName="RecvingFacilApp" >{1:6}_"|"_{1:5}</Item>
   <Item DocType="" PropName="MSHDateTime" PropType="DateTime:HL7" >{1:7}</Item>
   <!-- Get fields from named segments found in any HL7 message -->
   <Item DocType="" PropName="PatientName" >[PID:5]</Item>
   <Item DocType="" PropName="InsuranceCo" >[IN1:4]</Item>
   <!-- Get patient name from any HL7 message declared type ADT_A05 -->
   <Item DocType=":ADT_A05" PropName="PatientName" >{3:5}</Item>
   <!-- Get specific field from specific segment when the        -->
   <!-- HL7 message is assigned a specific DocType. Only in this -->
   <!-- case can you use names for segments, instead of numbers. -->
   <Item DocType="Demo.HL7.MsgRouter.Schema:ORM_O01 " PropName="ServiceId" >
     {ORCgrp().OBRuniongrp.OBRunion.OBR:UniversalServiceID.text}
   </Item>
   <Item DocType="2.3.1:ORU_R01 " PropName="ServiceId" >
     {PIDgrpgrp().ORCgrp(1).OBR:UniversalServiceID.text}
   </Item>
  </Items>
}
}
```

<a id="EHL72_scenarios"></a>

## 9 Important HL7 Scenarios

This page describes some key HL7 scenarios that affect your choice of configuration settings.

<a id="EHL72_ack_mode"></a>

### 9.1 HL7 Acknowledgment (ACK) Mode

An HL7 acknowledgment (ACK) message acknowledges that a destination has received an HL7 message. A negative ACK (NACK) message acknowledges that the destination is aware of the transmission but did not capture the message.

The following figure illustrates how a production upholds HL7 message conventions for sending ACK and NACK messages:

| HL7<br>Source<br>Application |  | O |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  | HL7<br>Source<br>Application | Business Services | Business Processes | Business perations | HL7<br>Destination<br>Application |
| Commit<br>ACK | Message<br>ACK |  |  |  | Message<br>ACK |
| Application<br>ACK | Message<br>ACK |  |  |  | Message<br>ACK |
| Message<br>*Commit and<br>Application<br>ACK ACK<br>ACK | Message<br>ACK<br>ACK |  |  |  | Message<br>ACK |

**Commit ACK** — The business service returns an ACK to the source application as soon as it commits the transaction that saves the data received from that source. It sends a NACK if this proves impossible for some reason. The business operation may be set up to interpret an ACK or NACK from the target application, but it does not return those messages to the source.

**Application ACK** — The business service does not send an ACK or NACK to the source application until one returns from the target application by way of the business operation. The business service returns the ACK or NACK that it receives from the business operation.

* *Commit and Application ACK* — The third option only occurs in the rare condition where you set the **Ack Mode** to be MSH-determined and the MSH segment contains a value in both field 15 and 16 that requires an ACK. InterSystems recommends you avoid this condition.

You use these acknowledgment conventions to send one of the three main types of ACK message content:

- Accept — The message arrived, and was accepted.
- Reject — The message arrived, but has been rejected.
- Error — The message did not arrive successfully; try again.

Use the following configuration settings to control ACK processing in a business service:

- [Ack Target Config Names](#EHL72_AckTargetConfigNames)
- [Ack Mode](#EHL72_AckMode)
- [Use ACK Commit Codes](#EHL72_UseACKCommitCodes)
- [Ignore Inbound ACK](#EHL72_IgnoreInboundACK)
- [Add NACK ERR](#EHL72_AddNACKERR)
- [NACK Error Code](#EHL72_NACKErrorCode)

Use the following configuration settings of a business operation to control ACK processing:

- [Reply Code Actions](#EHL72_ReplyCodeActions)
- [Get Reply](#EHL72_GetReply)

<a id="EHL72_dual_ack"></a>

### 9.2 HL7 Dual Acknowledgment Sequences

Some systems require a dual acknowledgment sequence from your InterSystems product: an immediate 1-byte ACK, followed later by the full ACK message. One such system is the dual-channel iSoft iCM application. If your configuration includes a client system such as iCM that requires a dual acknowledgment sequence, you must set up a paired business service and business operation to enable the InterSystems product to provide the expected ACKs.

InterSystems products provide specialized business host classes that you can use to define a dual acknowledgment sequence over TCP and HTTP.

- `EnsLib.HL7.Service.TCPAckInService` is a specialized HL7 business service that receives ACKs on behalf of a paired HL7 TCP business operation. It also depends on this partner to send ACKs on its behalf.
- `EnsLib.HL7.Operation.TCPAckOutOperation` is a specialized HL7 TCP business operation that sends out ACKs on behalf of a paired HL7 TCP business service. It also depends on this partner to collect ACKs on its behalf. Each of these configuration items plays its usual role in addition to the work it does for its partner item.
- An `EnsLib.HL7.Service.HTTPAckInService` and `EnsLib.HL7.Operation.HTTPAckOutOperation` are also available.

<a id="EHL72_dual_ack_in"></a>

#### 9.2.1 Dual ACK Sequence for Incoming Messages

For messages entering the InterSystems product, the dual acknowledgment sequence works as shown in the following figure:

**Outside Production**

**Inside Production**

> **Diagram:** Business · Services · 4 · Message · 8 · ACK · Routing · OutAck · 5 · Processes · Business · Operations

**13**

`Message` `Message`

`1 Byte` `ACK`

**26**

`Client`

`Application`

`ACK`

`Business`

`1 Byte` `Service`

**9**

1. The client application sends a message into the InterSystems product.
2. The inbound ACK business service sends an immediate 1-byte ACK to the client application.
3. The inbound ACK business service sends the message to its routing process.
4. The routing process routes the message to its target via a business operation.
5. The target application returns an ACK message to the business operation.
6. The production relays the ACK to the inbound ACK business service.
7. The business service relays the ACK to its paired business operation.
8. The business operation relays the ACK to the client application.
9. The client application acknowledges the ACK message by returning a 1-byte ACK.

<a id="EHL72_dual_ack_out"></a>

#### 9.2.2 Dual ACK Sequence for Outgoing Messages

For messages leaving InterSystems products, the dual acknowledgment sequence works as shown in the following figure:

> **Diagram:** Outside Production · Inside Production · Business · Services · 1 · 5 · Message · InAck · ACK · Business · ACK · Service · 1 Byte · 9 · 6 · 7 · ACK · Target · Application · 2 · 3 · Message · OutAck · Message · Business · Routing · ACK · Service · 1 Byte · Processes · 8 · 4 · Business · Operations

1. A business service sends a message to its routing process.
2. The routing process routes the message to the outbound ACK business operation.
3. The outbound ACK business operation relays the message to the target application.
4. The target application acknowledges the message by returning a 1–byte ACK.
5. The target application returns an ACK message to the inbound ACK business service.
6. The business service sends an immediate 1–byte ACK to the target application.
7. The business service relays the ACK to its paired business operation.
8. The business operation relays the ACK message back to the business service.
9. The business service receives the ACK to its original message.

<a id="EHL72_dual_ack_configure"></a>

#### 9.2.3 Configuring a Dual ACK Sequence

To configure a routing production to use the dual acknowledgment feature:

1. Add a business service to the production.

  Choose `EnsLib.HL7.Service.TCPAckInService` or `EnsLib.HL7.Service.HTTPAckInService` as the business service class. It is not one of the standard **HL7 Input** options available from the Business Service Wizard, but you can choose it by selecting the **Other** option and identifying the class.

2. Add a business operation to the production.

  Choose `EnsLib.HL7.Operation.TCPAckOutOperation` or `EnsLib.HL7.Service.HTTPAckOutOperation` as the business operation class. It is not one of the standard **HL7 Output** options available from the Business Operation Wizard, but you can choose it by selecting the **Other** option and identifying the class.

3. Configure the following settings for the business service:
  - Set **Immediate Byte ACK** to True. Then, in addition to forwarding a full ACK message according to the **Ack Mode** setting, the business service also returns an immediate 1-byte ACK on its TCP or HTTP connection.
  - For a **Partner Operation**, choose the business operation that you added in Step 2. Whenever you specify a **Partner** **Operation** value, the business service ignores any inbound ACK messages that it receives directly, to avoid creating an ACK feedback loop.

    The business operation must exist and have the underlying class `EnsLib.HL7.Operation.TCPAckOutOperation` or `EnsLib.HL7.Operation.HTTPAckOutOperation`, respectively.

4. Configure the following setting for the business operation:
  - Set the **Partner ACK Timeout** to the number of seconds for the business operation to wait for its partner business service to supply an ACK that corresponds to the normal outbound message that the business operation sent. The default is 600 seconds (10 minutes).

<a id="EHL72_batch_msg"></a>

### 9.3 HL7 Batch Messages

InterSystems products support nested child documents (batch formats) in HL7. Each of the child documents is a virtual document in its own right. This section discusses the details, which are controlled by two settings. It includes the following sections:

- [Supported Batch Formats](#EHL72_batch_msg_formats)
- [Processing Incoming Batch Documents](#EHL72_batch_msg_incoming)
- [Sending Batch Messages](#EHL72_batch_msg_sending)
- [Batch Modes](#EHL72_batch_msg_modes)
- [Custom Outbound Batch Handling](#EHL72_batch_msg_custom)

<a id="EHL72_batch_msg_formats"></a>

#### 9.3.1 Supported Batch Formats

InterSystems products support the following HL7 batch formats:

- BHS MSH ... MSH ... BTS

  InterSystems recognizes BHS as a batch header segment, and BTS as a batch trailer segment. Within this container, InterSystems recognizes each MSH message header segment as the beginning of a child document.

- FHS MSH ... MSH ... FTS

  InterSystems recognizes FHS as a batch header segment, and FTS as a batch trailer segment. Within this container, InterSystems recognizes each MSH message header segment as the beginning of a child document.

- FHS BHS MSH ... MSH ... BTS BHS MSH ... MSH ... BTS FTS

  When FHS and BHS begin the message together, InterSystems recognizes FHS as the first-level parent document and each BHS as the beginning of a child document. BHS then becomes a second-level parent and the contents following each MSH segment become its child documents.

> **Diagram:** BHS · BTS · Parent · Child · MSH · FHS · FTS · Parent · Child · MSH · FHS · FTS · Parent · Child · BHS · BTS · Parent · Child · MSH

<a id="EHL72_batch_msg_incoming"></a>

#### 9.3.2 Processing Incoming Batch Documents

HL7 business services have the [Batch Handling](#EHL72_BatchHandling) configuration setting, which determines how to process incoming batch documents. The options are:

- `Whole Batch` — Do not process child documents individually; accumulate and send the whole batch as one composite document.
- `Single-Session Batch` — Forward all child documents in the batch together in one session; the session includes objects representing the batch headers and trailers. `Single-Session Batch` is the default if no **Batch Handling** value is specified.
- `Multi-Session Batch` — Forward each child document in the batch in its own session, with a unique session ID.
- `Individual` — Forward each child document in the batch in its own session; do not forward objects representing the batch headers and trailers.

In responding to received messages, the default behavior is to send an acknowledgment to the sender as a batch document that contains an ACK message for each child document. This works for most situations. However, HL7 business services also have a property, not exposed as a configuration setting, called NoBatchReply. Its default value is 0 (false), which provides the default behavior. If you edit your business service’s `OnInit()` method to include this statement:

`Set ..NoBatchReply = 1` Then batch replies are inhibited; each individual message gets a separate unwrapped ACK. Alternatively, you could set the value by overriding the definition of the property in a subclass by including the following code:

```objectscript
 Property NoBatchReply As %Boolean [ InitialExpression = 1 ];
```

<a id="EHL72_batch_msg_sending"></a>

#### 9.3.3 Sending Batch Messages

On the outgoing side, HL7 [File](EFIL.md) and [FTP](EFTP.md) business operations have the [Auto Batch Parent Segs](#EHL72_AutoBatchParentSegs) configuration setting. When **Auto Batch Parent Segs** is False (the default) the business operation outputs child documents, but does not output the batch headers and trailers. When **Auto Batch Parent Segs** is True, while outputting a message that has a batch parent, the business operation outputs the batch headers first, then the child documents, then follows up with the batch trailers when triggered by the final batch header message or by a file name change.

<a id="EHL72_batch_msg_modes"></a>

#### 9.3.4 Batch Modes

The combination of **Batch Handling** and **Auto Batch Parent Segs** enables the following modes of operation for HL7 batch documents:

| Batch Handling | Auto Batch<br>Parent Segs | Results |
| --- | --- | --- |
| Whole Batch | (any) | Business service sends only the parent document; all child<br>documents are referenced to it but not sent individually. Operation<br>outputs entire batch at one time when it receives the parent<br>document. |
| Single-Session<br>or<br>Multi-Session | True | Service sends each child document as it receives and parses it,<br>followed by the parent document when all children have been<br>sent. The business operation outputs parent headers when it<br>receives the first child document, then finishes up with trailers<br>when it receives the parent document object. Trailer segments<br>automatically contain the correct child count values. |
| Single-Session<br>or<br>Multi-Session | False | This results in double output: the business operation sends out<br>each child document individually, followed by the parent document<br>containing each child document (again). |
| Individual | False | Business service forwards each child document in the batch in<br>its own session and does not forward objects representing the<br>batch headers and trailers. On the outgoing side, the business<br>operation does the same. |

<a id="EHL72_batch_msg_custom"></a>

#### 9.3.5 Custom Outbound Batch Handling

If you wish to add custom code to your routing process to handle batch documents specially on the output side, you can do so. The following are two possibilities:

- Your routing process code creates new parent and child documents and links them, then sends each child to the business operation. The business operation must have **Auto Batch Parent Segs** set to True. The business operation outputs parent headers when it receives the first child document, then finishes up with trailers when it receives the parent document object. Trailer segments automatically contain the correct child count values.
- Your routing process code creates new parent and child documents and links them, but sends only the parent object via the business operation.

<a id="EHL72_tools_classes"></a>

## Appendix A: HL7 Classes

For reference, this page lists the classes that InterSystems provides to enable you to work with HL7 Version 2 documents.

**business services**

- `EnsLib.HL7.Service.FileService`
- `EnsLib.HL7.Service.FTPService`
- `EnsLib.HL7.Service.HTTPService`
- `EnsLib.HL7.Service.SOAPService`
- `EnsLib.HL7.Service.TCPService`

  Each of these HL7 business service classes uses a different adapter, as indicated by the class name. The HL7 HTTP service can either use the CSP port or a special port.

**business processes**

  `EnsLib.HL7.MsgRouter.RoutingEngine`

  This class is a specialized version of the standard virtual document routing process.

**business operations**

- `EnsLib.HL7.Operation.FileOperation`
- `EnsLib.HL7.Operation.FTPOperation`
- `EnsLib.HL7.Operation.HTTPOperation`
- `EnsLib.HL7.Operation.SOAPOperation`
- `EnsLib.HL7.Operation.TCPOperation`

  Each of these HL7 business operation classes uses a different adapter, as indicated by the class name.

**messages**

  `EnsLib.HL7.Message`

  This is a specialized message class to carry HL7 documents as virtual documents.

**search tables**

  `EnsLib.HL7.SearchTable` This is a specialized search table class for HL7 documents.

You can also create and use subclasses of these classes.

The business host classes include configurable targets. The following diagram shows some of them:

> **Diagram:** Business · Routing Process · Business · Operation · Service · Business Rule Name · setting · Routing Rule Set · Target Config · Names setting · Transformation

> **Figure 16** — image omitted (see PDF page 60)

For information on other configurable targets, see [Reference](#EHL72_reference).

<a id="EHL72_tools_msg"></a>

### A.1 Details on the HL7 Message Class

InterSystems products provide a built-in class for HL7 Version 2 virtual documents. The class is `EnsLib.HL7.Message`. For basic information on virtual document message classes, see [Virtual Document Classes](EEDI.md#EEDI_vpath_vdoc_classes). In addition to the basic properties and methods, `EnsLib.HL7.Message` provides the following properties:

**TypeCategory**

The `TypeCategory` property contains an HL7 category name. Typically, the HL7 business service that receives HL7 data instantiates an HL7 message and assigns a `TypeCategory` value to it. The production combines this `TypeCategory` with the message type declared in the MSH segment of the incoming message data; this combination identifies a <MessageType> within the HL7 schema definition. This <MessageType> has an associated <MessageStructure> that InterSystems uses as the DocType for the HL7 message, if no other `DocType` is assigned.

**Name**

The `Name` property is a read-only string that contains the HL7 message structure name (such as ADT_A08 or ORM_O01) that the external data source has provided in the MSH segment. The `Name` can be useful in determining the HL7 message structure that the clinical application *thinks* that it is sending, although this can differ from the actual message contents.

<a id="EHL72_reference"></a>

## Reference for HL7 Settings

<a id="EHL72_settings_bs"></a>

### Settings for HL7 Business Services

Provides reference information for settings for [HL7 business services](#EHL72_business_service). You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) an HL7 business service to your production.

**Summary**

HL7 business services have the following settings:

| Group | Settings | See |
| --- | --- | --- |
| Basic Settings | Target Config Names | Settings for Business Services |
| Basic Settings | Ack Target Config Names, Message Schema<br>Category | sections in this topic |
| Connection Settings | Framing | section in this topic |
| Additional Settings | Search Table Class | Settings for Business Services |
| Additional Settings | Override Segment Terminator, Local Facility<br>Application, ACK Mode, Use ACK Commit<br>Codes, Ignore Inbound ACK, Add NACK ERR,<br>NACK Error Code, Batch Handling, Default Char<br>Encoding, DocTypeResolution, Save Replies | sections in this topic |

The remaining settings are either common to all business services or are determined by the type of adapter. For information, see:

- [Settings for All Business Services](ECONFIG.md#ECONFIG_settings_busserv)
- [Settings for the File Inbound Adapter](EFIL.md#EFIL_settings_inbound)
- [Settings for the HTTP Inbound Adapter](EHTTP.md#EHTTP_settings_inbound)
- [Settings for the FTP Inbound Adapter](EFTP.md#EFTP_settings_inbound)

  The difference for the special-purpose adapter called `EnsLib.HL7.Adapter.TCPInboundAdapter` is that it has **JobPerConnection** set to False, which is usually appropriate for HL7.

The most important settings for HL7 are as follows:

- [Pool Size](ECONFIG.md#ECONFIG_PoolSize) — The default value of 1 makes it possible to support FIFO (First In, First Out) processing. In many cases, multiple patient demographic updates must be received in order. For example, many applications require receipt of an ADT Registration message before they can process an Order message, an Order message must be received before a Result message, and so on.
- [Category](ECONFIG.md#ECONFIG_Category) — This text label permits configuration items to be sorted in the configuration diagram.
- [Append Timestamp](EFIL.md#EFIL_AppendTimestamp) — (**File** only) Appends a time stamp to filenames in the **Archive Path**.
- [Archive Path](EFIL.md#EFIL_ArchivePath) — (**File** and **FTP** only) Specifies where to archive HL7 messages.
- [Call Interval](EFIL.md#EFIL_CallInterval) — The number of seconds to wait before looking for more input. The default is 5 seconds. The minimum is 0.1 seconds.

<a id="EHL72_AckMode"></a>

**Ack Mode**

Helps to establish the format and conventions for issuing HL7 acknowledgment messages in response to HL7 messages received. For business services, this setting can have one of the values shown in the following table.

| Ack Mode | Meaning |
| --- | --- |
| Never | Do not send back any ACK. |
| Immediate | Return a Commit ACK reply message immediately upon receipt of the inbound message.<br>This is the default if nothing is specified. |
| Application | If message passes validation, wait for the ACK reply message from the target application<br>and return this ACK when it arrives.<br>In the situation where the caller is requesting a response and the production routing<br>engine is not configured to forward back a response from any of its targets, InterSystems<br>creates and returns ACK or NACK objects to return to the caller. If validation fails and<br>the Ack Mode is Application, InterSystems does not contact the target application.<br>Instead, it sends the caller an immediate Validation NACK. |
| MSH-determined | Return ACK reply messages as requested in the MSH header fields 15 and 16. Either<br>field may contain one of the following four control codes:<br>• AL — Always<br>• NE — Never<br>• ER — Error or reject conditions only<br>• SU — Successful completion only<br>MSH 15 (AcceptAcknowledgmentType) controls Commit ACK and MSH 16<br>(ApplicationAcknowledgmentType) controls Application ACK. Depending on how they<br>are set in the incoming message MSH segment, one, both or neither may occur. |
| Byte* | Send back a single ACK-code byte instead of an ACK message, immediately upon<br>receipt of the inbound message. ASCII 6 means OK; ASCII 21 means Error.This option<br>is not available for any of the built-in HL7 business services (TCP, File, HTTP, and so<br>on) but it is available if you write a custom business service that subclasses<br>EnsLib.HL7.Service.Standard without overriding the Ack Mode setting. |

* business operations automatically treat a single byte ASCII 6 as an HL7 ACK with an AA commit code and ASCII 21 as an HL7 ACK with an AE commit code.

For a general discussion of ACK handling, see [HL7 Acknowledgment (ACK) Mode](#EHL72_ack_mode).

<a id="EHL72_AckTargetConfigNames"></a>

**Ack Target Config Names**

(**File** and **FTP** only) Unlike TCP business services, File and FTP business services have no persistent connection on which to send HL7 acknowledgment messages (ACK or NACK). For this reason, the default [Ack Mode](#EHL72_AckMode) for File and FTP business services is `Never`, which is usually appropriate. However, when you do want to send ACKs from a File or FTP business service, use the **Ack Target Config Names** setting to identify a routing process or business operation to receive the ACK messages.

See [Ack Mode](#EHL72_AckMode) for more information. For a general discussion of ACK handling, see [HL7 Acknowledgment (ACK) Mode](#EHL72_ack_mode).

<a id="EHL72_AddNACKERR"></a>

**Add NACK ERR**

If True, when generating NACK messages, append an ERR segment that containing the InterSystems error codes and error text; otherwise do not embed internal error state information in NACK messages.

For a general discussion of ACK handling, see [HL7 Acknowledgment (ACK) Mode](#EHL72_ack_mode).

<a id="EHL72_BatchHandling"></a>

**Batch Handling**

How to treat received message batches. The options are:

- `Whole Batch` — Do not process message documents individually; accumulate and send the whole batch as one composite document.
- `Single-Session Batch` — Forward all messages in the batch together in one session; the session includes objects representing the batch header and trailer segments. This is the default.
- `Multi-Session Batch` — Forward each message in the batch in its own session; each session includes objects representing the batch header and trailer segments.
- `Individual` — Forward each child message in the batch in its own session; do not forward objects representing the batch header and trailer segments.

For more about batch handling, see [HL7 Batch Messages](#EHL72_batch_msg).

<a id="EHL72_DefaultCharEncoding"></a>

**Default Char Encoding**

The character encoding of the inbound HL7 messages. InterSystems automatically translates the characters from this encoding.

Supported encoding values are `UTF-8`, `Latin1`, and any other NLS definitions installed on the InterSystems IRIS server. The value `Native` means to use the default encoding of the InterSystems IRIS server. You can also directly use an InterSystems translation table; to do so, use the value `@`*tablename*, where *tablename* is the name of the table.

By default, if an incoming HL7 message has a non-empty MSH:18 (Character Set) field, InterSystems uses that value rather than the setting. To force InterSystems products to ignore MSH:18 and use this setting instead, place a `!` (exclamation point) character at the beginning of the setting value. For example: `!UTF-8`

The default value depends on the adapter.

For information on character sets and translation tables, see Translation Tables.

<a id="EHL72_DocTypeResolution"></a>

**DocTypeResolution**

Specifies how to resolve a DocType based on the message type from MSH:9. Choose one of the following:

- `Standard` — Combine the effective [Message Schema Category](#EHL72_MessageSchemaCategory) value with a message structure name looked up for the MSH:9 message type value in the corresponding schema category. This is the default.
- `Ignore 9.3` — Like 'Standard' except that if MSH:9 has three or more pieces, ignore the additional ones. The standard behavior is to use piece 3 as part of the type name if it has no sub-pieces because some schemas contain three-part type names.
- `Use 9.3` — Like 'Standard' except that if MSH:9 has three or more pieces, use the additional piece as the literal name of the document structure within the applicable schema category. Use with caution because messages may arrive with MSH:9.3 values for which no structure is present in the chosen schema category.
- `Literal` — Combine the effective [Message Schema Category](#EHL72_MessageSchemaCategory) value with the literal MSH:9 message type value interpreted as the name of a message structure. Use only with custom schemas where every message type has a corresponding structure definition.

<a id="EHL72_override_segment_terminator"></a>

**Override Segment Terminator**

(**FTP** only) Comma-separated list of ASCII control characters to use as segment terminators. The values may be in decimal format or hex format preceded by an x. For example, to specify the line feed character as the segment terminator, enter 10 or x0A. The default value is the carriage return, which has a decimal value of 13 and a hex value of x0D.

<a id="EHL72_Framing"></a>

**Framing**

Controls how the HL7 business service interprets the incoming HL7 message packet. If you are unsure what value to use, accept the default of `Flexible` framing for HL7 business services.

The following table lists the valid values for this setting.

| Framing Type | Inbound /<br>Outbound | Meaning |
| --- | --- | --- |
| Flexible | Inbound | Determine framing style from the content of received data. |
| Flexible! | Inbound | Determine framing style from the content of received data of the first<br>message and require subsequent messages to have that same framing<br>style. |
| None | Both | No framing; each line that begins with the string MSH is the start of a new<br>message. |
| MLLP | Both | Minimal Lower Level Protocol — Frame each HL7 message with an ASCII<br>11 prefix and a suffix that consists of ASCII 28 followed by ASCII 13. |
| MLLP[nn]/[mm] | Both | MLLP using nonstandard ASCII values. Frame each HL7 message with<br>a prefix that consists of the ASCII character value indicated by nn. Also<br>provide a suffix that consists of the ASCII character value indicated by<br>mm, followed by ASCII 13, the carriage return character. |
| AsciiLF | Both | Frame messages with ASCII 10, the line feed character, separating each<br>message from the subsequent one. |
| AsciiCR | Both | Frame messages with an extra ASCII 13, the carriage return character,<br>separating each message from the subsequent one. |
| Ascii[nn] | Both | Frame messages with a suffix separating each message from the<br>subsequent one. This suffix consists of the ASCII character value<br>indicated by nn. |
| Ascii[nn]/[mm] | Both | Frame messages with a prefix character before each message. This<br>prefix consists of the ASCII character value indicated by nn. Also provide<br>a suffix that consists of the ASCII character value indicated by mm, but<br>with no trailing ASCII 13. |
| LLP | Both | (Obsolete) Lower Level Protocol — Frame each HL7 message in a<br>redundant checksum block. |
| MsgEnvelope | Outbound | Use the message Envelope property verbatim if it is present. If the string<br><!--HL72MSG--> is present in the envelope, InterSystems replaces it<br>with the Message content; otherwise the Message follows the envelope<br>text. |
| MLLPMsgEnvelope | Outbound | Same as MsgEnvelope, but with the MLLP prefix and suffix also around<br>the message inside the envelope. |

When the framing type is `MLLP`, InterSystems products automatically detect extra carriage returns (ASCII 13) that occur in the message before the close framing. This indicates to InterSystems that a blank line is *not* being used to separate messages, so it assumes that any blank line is part of the message content and can be safely ignored.

Per the HL7 standard, the segment terminator is the carriage return (CR). However, the carriage return/line feed (CRLF) characters are also accepted.

You can specify multiple characters. For example, if you require nonstandard framing such as `$Char(2)` for message start and `$Char(3,4)` for message end for your HL7 messages, you can use the Ascii[nn]/[mm] framing option as follows:

```
Ascii2/3,4
```

> [!NOTE]
> ASCII values must be given as numeric values when you enter them in **Framing** fields. For example, enter lowercase `x` as `Ascii120`, not as `Ascii'x'`.

<a id="EHL72_IgnoreInboundACK"></a>

**Ignore Inbound ACK**

If True, the business service ignores any inbound ACK messages to avoid creating an ACK feedback loop.

For a general discussion of ACK handling, see [HL7 Acknowledgment (ACK) Mode](#EHL72_ack_mode).

<a id="EHL72_LocalFacilityApplication"></a>

**Local Facility Application**

Colon-separated *LocalFacility*`:`*LocalApplication* code that represents the facility and application that receive HL7 messages via this business service. If this business service creates its own ACK, **Local Facility Application** provides the *SendingFacility*`:`*SendingApplication* codes for the ACK message; otherwise, this setting is ignored.

<a id="EHL72_MessageSchemaCategory"></a>

**Message Schema Category**

Category to apply to incoming message types to produce a complete `DocType` specification. Combines with the document type *Name* (MSH:9) to produce a MessageType specification which InterSystems then uses to look up a MessageStructure / DocType in the MessageTypes section of the given HL7 schema category.

This setting may also contain multiple comma-separated type Names followed by `=` and then a DocTypeCategory or full DocType value to apply to HL7 messages containing that type Name. A trailing asterisk (`*`) at the end of a given partial type Name matches any types beginning with the entry.

DocType property of an HL7 message object

For example: MessageSchemaCategory='2.3.1, ADT_*=2.5, BAR_P10=2.4, ORM_O01_6=2.4:RDE_O01'

Note that a DocType assignment may be needed for Validation or [Search Table Class](EEDI.md#EEDI_SearchTableClass) indexing.

If you have not yet prepared a custom schema definition for the HL7 business service, you may leave this field blank for now. However, do not leave it blank permanently unless you also disable validation for the routing process, or validation errors will automatically occur. See [Validation](#EHL72_Validation).

<a id="EHL72_NACKErrorCode"></a>

**NACK Error Code**

Controls the error code in MSA:1 of the NACK message this service generates when there is an error processing the incoming message. The default is `ContentE`, which is to return code `E` for errors with the message content, and code `R` for system errors InterSystems encounters while attempting to process the message.

This distinction is important because the production expects system errors to be solved so that if the remote client tries again at a later time they may not occur, while message content and validation errors are expected to require correction at the source and not to be worth retrying in the same form. Some client systems may expect or require a different error behavior; therefore, InterSystems products provide four additional behaviors. The following table describes the four options.

| Code | Meaning |
| --- | --- |
| ContentE | Use MSA error code E to report errors in message content and code R to reject due to<br>(retryable) system errors |
| *<br>ContentR | Return R for content errors, E for system errors |
| AllE | Return E for all content and system errors |
| AllR | Return R for all content and system errors |

For a general discussion of ACK handling, see [HL7 Acknowledgment (ACK) Mode](#EHL72_ack_mode).

<a id="EHL72_SaveReplies"></a>

**Save Replies**

Specifies whether to save a copy of reply messages sent back to the remote system. Also optionally specifies whether to index them using the configured search table class, if any. Choose one of the following:

- **None** — Do not save or index any reply messages.
- **NotOKs** — Save only the replies that are not a simple OK ACK message, for example, save error NACKS and query responses.
- **All** — Save a copy of all reply messages sent to the remote system.
- **IndexNotOKs** — Save replies that are not a simple OK ACK message *and* index them using the configured search table. This is the default behavior, unless you have overridden the *IndexReplies*, *SaveOKACKs*, or *IndexACKs* parameters in this class. Note that *IndexReplies*, *SaveOKACKs*, and *IndexACKs* are now deprecated.
- **IndexAll** — Save a copy of all reply messages *and* index them using the configured search table.

<a id="EHL72_UseACKCommitCodes"></a>

**Use ACK Commit Codes**

True or False. If True, when creating an ACK message for HL7 messages version 2.3 or higher, the business service places one of the *enhanced-mode* ACK commit codes in the MSA segment AcknowledgmentCode field.

HL7 business services have a **Use ACK Commit Codes** setting that applies if the **Message Schema Category** is 2.3 or higher. It can be True or False. If True, when creating an ACK message for HL7 messages version 2.3 or higher, the business service places one of the *enhanced-mode* ACK commit codes in the MSA segment AcknowledgmentCode field. This code may be one of the following two-letter sequences:

| Code | Meaning in Original Mode | Meaning in Enhanced Mode |
| --- | --- | --- |
| AA | Application Accept | Application acknowledgment: Accept |
| AE | Application Error | Application acknowledgment: Error |
| AR | Application Reject | Application acknowledgment: Reject |
| CA | — | Accept acknowledgment: Commit Accept |
| CE | — | Accept acknowledgment: Commit Error |
| CR | — | Accept acknowledgment: Commit Reject |

For a general discussion of ACK handling, see [HL7 Acknowledgment (ACK) Mode](#EHL72_ack_mode).

<a id="EHL72_settings_bp"></a>

### Settings for HL7 Routing Processes

Provides reference information for settings of an [HL7 routing process](#EHL72_routing_process). You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) an HL7 routing process to your production.

**Summary**

HL7 routing processes have the following settings:

| Group | Settings | See |
| --- | --- | --- |
| Basic Settings | Business Rule Name | Settings for Routing Processes |
| Basic Settings | Validation | section in this topic |
| Additional Settings | Act On Transform Errors, Act On Validation<br>Errors, Alert On Bad Message, Bad Message<br>Handler, Forward Generated Response To<br>Target, Response From, Response Target Config<br>Names, Response Timeout, Force Sync Send | Settings for Routing Processes |
| Additional Settings | Local Facility Application, Ack Type, NACK Code,<br>Add NACK ERR | sections in this topic |
| Development and<br>Debugging | Rule Logging | Settings for Routing Processes |

The remaining settings are common to all business processes. See [Settings for All Business Processes](ECONFIG.md#ECONFIG_settings_busproc).

<a id="EHL72_AckType_bp"></a>

**Ack Type**

Determines the ACK type (that is, AA or CA) if creating an ACK or NACK reply message locally. `A` is the default code. For further details, see [HL7 Acknowledgment (ACK) Mode](#EHL72_ack_mode).

<a id="EHL72_AddNACKERR_bp"></a><a id="EHL72_LocalFacilityApplication_bp"></a>

**Add NACK ERR**

If True, when generating NACK messages, append an ERR segment that containing the InterSystems error codes and error text; otherwise do not embed internal error state information in NACK messages.

**Local Facility Application**

Colon-separated *LocalFacility*`:`*LocalApplication* code that represents the facility and application that receive HL7 messages via this routing process. If this routing process creates its own ACK or NACK messages, **Local Facility Application** provides the *SendingFacility*`:`*SendingApplication* codes for the messages; otherwise, this setting is ignored.

<a id="EHL72_NACKCode"></a><a id="EHL72_Validation"></a>

**NACK Code**

Determines the NACK code type (that is, AE or AR) if creating a NACK reply message locally to report an error. `E` is the default code. For further details, see [HL7 Acknowledgment (ACK) Mode](#EHL72_ack_mode).

**Validation**

The **Validation** setting of an HL7 Message Router controls how the router validates the incoming message. If the incoming message fails the specified validation, InterSystems reports the failure in the event log, and the HL7 routing process passes the message to its bad message handler only; see the [Bad Message Handler](EEDI.md#EEDI_BadMessageHandler) setting. If the message fails the specified validation but there is no bad message handler, an error is logged but the message is not sent to any target. If the message passes validation, the HL7 routing process sends the message to the targets specified by the routing rules.

Ideally, you can use routing rules and data transformations to ensure each message is acceptable to the target system, and can, consequently, avoid using validation. This ensures that all messages are processed by the appropriate target. If you enable validation, InterSystems applies the validation tests before the routing rules. Any message that fails validation will not be sent to a target based on the routing rules; it will be sent only to the Bad Message Handler. However, there are some environments where HL7 message validation is the preferred way to filter messages. For example, in the following situations, using HL7 validation is a good choice:

- You are developing or debugging an interface and want to determine the kind of message variants that your system needs to handle.
- The target application cannot handle messages that have variances from the specification, and the routing rules and transformations cannot resolve those variances.
- There is a regulatory or other business requirement that the messages conform to the specification.

HL7 validation does add overhead to the routing process. This overhead can be significant and can reduce the maximum load of messages that your production can handle.

The `Validation` property allows you to specify flags that control the following:

- Whether the message has a valid document type.
- Whether the message structure is validated.
- Whether trailing Z segments that are not specified in the schema are validated.
- What specific field validations should be applied.
- Whether the validation stops after reporting the first error or continues to validate the remaining segments and fields in the message.

If you specify an empty string as the `Validation` property value, the message router skips validation and routes all messages. When you create a new HL7 routing process in the Management Portal, the **Validation** setting is initialized to an empty string.

For compatibility with previous releases, setting **Validation** to `1` is treated the same as setting it to `dm-z` and setting **Validation** to `0` is treated the same as setting it to an empty string.

The message validation sequence is as follows:

1. Validate that the message object has a `DocType` property value.
2. Validate the segment order.
3. Validate the fields within segments.

If at any time during this sequence the message fails validation and the -x flag is not specified, the HL7 routing process does not validate the remaining segments of the message.

> [!NOTE]
> A message can pass validation and not conform exactly to the schema definition depending on the **Validation** flags specified.

**Validating the DocType Property**

The business service sets the `DocType` property value based on the **Message Schema Category** defined for the service and the document name specified in the HL7 message MSH:9 field. If the `Validation` property value includes `d`, the message router tests if the `DocType` property has a value. If it does not have a value, the message is a bad message.

The business service does not assign a value to the `DocType` property under any of the following circumstances:

- The **Message Schema Category** is not specified for the business service.
- The document name in the HL7 message is not defined in the specified schema or, for custom schemas, in either the specified schema or the base schema.

**Validating Segment Order**

This section describes how routing engines validate segments.

If the `Validation` property has a value of `dm`, `dmz`, or `dm-z`, the routing process validation either validates the message or declares it bad, by the following tests:

1. If the segments in the message conforms to the message structure specified by the DocType value that the business service assigned to the message, the `m` validation is satisfied. For example, if the message has a DocType value of 2.3.1 and the MSH:9 value in the message is `ORU^R01` the message is verified against the ORU_R01 message structure under the 2.3.1 category. If the message data is missing some required segments, or if it has extra undefined segments, as compared to the 2.3.1 ORU_R01, then it is a bad message. HL7 allows custom local variations to be added to standard messages as trailing Z segments. A trailing Z segment in a message is validated governed by the following rules:
  a. If the schema specifies the trailing Z segment or specifies the “Zxx” wildcard segment, the trailing Z segment passes validation.
  b. If the `-z` flag is specified, the trailing Z segment in the message passes validation.
  c. If the `-z` flag is not specified and the trailing Z segment is not defined in the schema, the trailing Z segment fails validation.
  d. If the schema requires a trailing Z segment and the message does not contain it, then the message fails validation.
2. If the DocType refers to a custom schema, the same rules apply as in test 1, except that the message is verified against the custom definition. Each custom schema has a base category defined (for example `base="2.3.1"`). If a message arrives that is not explicitly defined in the custom schema, the base category is used.

If MSH:9 field can contain a nonstandard value, you must define a custom schema to avoid having messages with this nonstandard value fail validation. For example, if MSH 9 is equal to `ORU^Z22` instead of `ORU^R01` a custom schema is required to specify that the message name ORU^Z22 should be verified against the structure ORU_R01.

For information on creating custom schema categories, see [Creating Custom Schema Categories](EEDI.md#EEDI_customschema).

**Validating Fields**

The `f` flag enables all field validation. If you specify `f`, the message router performs the following field validation:

- Tests that field and component order in the message conform to the schema.
- Tests that required fields, components, and subcomponents are present.
- Test that field sizes in the message conform to the schema.
- Tests that field data values conform to the data type defined in the schema.
- Tests that field data values conforms to the code tables, but allows any value if the code table includes the `...` value or if the code table is empty.

**Specifying Validation Flags**

Each flag can be preceded with the `-` hyphen character to negate the meaning of the flag. For example, the `x` flag specifies that the routing process should stop validation after encountering the first error, and the `-x` flag specifies that the routing process should continue validation until the entire message is validated and all errors detected. Some validation flags are equivalent to specifying a series of flags. For example, the `s` flag is equivalent to specifying the `jpw` flags. You can remove one of the series by specifying a negating flag. For example `s-p` is equivalent to `jw`. To negate a flag, you must enter a hyphen immediately before the flag character. For example, if you want to negate both the `z` and `x` flags, you must specify `-z-x`.

The following table lists the HL7 validation flags and describes how the routing process validates the message when each is specified.

| Flag | Routing Process |
| --- | --- |
| a | Enforces field array repetition limits. |
| b | Interprets ... in a code table to allow any field value to pass validation. |
| c | Performs all component and subcomponent validation. Is equivalent to gijopw. |
| d | Requires that the DocType property be defined. Note that every other flag requires that DocType<br>is defined in order to perform the specified validation. |
| e | Performs every validation. Is equivalent to abdgijlmnoprtuwy. |
| f | Performs all field validation within segments. Is equivalent to abgijlnoprtuwy. |
| g | Enforces data structures within segments. |
| i | Enforces component size restrictions. |
| j | Ensures that required subcomponents are present.These are governed by the optionality setting<br>in the schema. |
| l | Enforces field size restrictions. |
| m | Ensures that all required segments in the schema definition are included in the message and<br>that the message does not contain any misplaced segments that are not allowed by the schema. |
| n | Ensures that the segments contain the correct number of fields. |
| o | Ensures that required components are present. These are governed by the optionality setting<br>in the schema. |
| p | Enforces component-level data structures. |
| r | Ensures that required fields are present. |
| s | Performs all subcomponent-level validation. Is equivalent to jpw. |
| t | Enforces code tables. This flag can be modified by the b and u flags. |
| u | Ignores code tables that do not list any permissible value. Permits any value for these empty<br>code tables. |
| w | Enforces subcomponent size restrictions. |
| x | Stops validating after the first error is encountered.This is the default. -x specifies that the entire<br>message is to be validated and all errors returned in the status. |
| y | Enforces field data types, such as numeric. |
| z | Requires that Z segments be explicitly specified in the schema or specified by the wildcard Zxx<br>in the schema. -z allows trailing Z segments even if they are not specified in the schema. |
| (empty<br>string) | Skips validation and routes all messages. |

<a id="EHL72_settings_sequence_manager"></a>

### Settings for HL7 Sequence Managers

Provides reference information for settings of an [HL7 sequence manager](#EHL72_sequence_manager). You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) an HL7 sequence manager to your production.

**Summary**

HL7 sequence managers have the following settings:

| Group | Settings |
| --- | --- |
| Additional Settings | Enabled Duplicated Message Check, Perform Sequence Number Check On, Perform<br>Output Transformation On, Output Sequence Number Index Field, Output Target Config<br>Names, Message Wait Timeout, Passthrough Message Types, Out Of Sequence<br>Message Notice Type, Out Of Sequence Message Target, Duplicated Message Notice<br>Type, Duplicated Message Target, Output Facility Application, Message Resendable<br>Time Window, Large Gap Size, Bypass Check On Internal Resent |

The remaining settings are common to all business processes. See [Settings for All Business Processes](ECONFIG.md#ECONFIG_settings_busproc).

<a id="EHL72_BypassCheckOnInternalResent"></a>

**Bypass Check On Internal Resent**

If this setting is true, the sequence manager bypasses checks on internal resent messages.

<a id="EHL72_DuplicatedMessageNoticeType"></a><a id="EHL72_DuplicatedMessageTarget"></a>

**Duplicated Message Notice Type**

Specifies the message type for a duplicated message notice. Specify either `WorkflowRequest` or `OriginalMessage`

**Duplicated Message Target**

The configured **Name** of an item within the production, usually a business operation. If specified, this is where the sequence manager sends any duplicate messages that it receives.

<a id="EHL72_EnableDuplicatedMessageCheck"></a>

**Enable Duplicated Message Check**

If True, the sequence manager checks to see if any incoming messages are duplicates of a previously received message. It does this by checking the following three fields in the MSH segment of each message:

- MSH:3 SendingApplication
- MSH:4 SendingFacility
- MSH:10 MessageControlId

A sequence manager can check for duplicate messages *and* messages out of sequence, duplicate messages *or* messages out of sequence, or neither. This makes **Enable Duplicated Message Check** entirely independent of **Perform Sequence Number** **Check On** in that either, one, or both of these settings may be True.

<a id="EHL72_LargeGapSize"></a>

**Large Gap Size**

A number that indicates a significant gap in the sequence of messages; the default is 100.

A *late message* is a message that arrives with a sequence number larger than the previously received message in the sequence, but not exactly sequential. For example, when message 102 arrives after message 101, 102 is not late; it is the next message in sequence. However, when message 110 arrives after message 101, 110 is a late message.

When there is a late message, and the sequence numbering gap between the preceding and subsequent messages is less than the configured **Large Gap Size**, this is a *small gap*. A gap larger than this is a *large gap*.

- For any small gap, the sequence manager waits for **Message Wait Timeout** seconds to see if messages arrive to fill the gap. If the messages arrives within the waiting period, the sequence manager aligns them in their proper sequence. If they do not arrive and the **Message Wait Timeout** expires, the sequence manager stops waiting and sends whatever it has for messages in the current sequence.
- When there is a large gap, the sequence manager does not wait for any period of time. It immediately sends an alert, then sends whatever it has for messages in the current sequence.

<a id="EHL72_MessageResendableTimeWindow"></a>

**Message Resendable Time Window**

Time window during which the sequence manager considers a duplicate message to be a duplicate. The reason for the **Message Resendable Time Window** is that sometimes a duplicate message is not a mistake. Sometimes it is the result of deliberately resending a message sequence.

Suppose a message arrives and the sequence manager detects that it is a duplicate of a previously received message. In this case:

- If it has been more than **Message Resendable Time Window** seconds since the sequence manager first saw this message, it interprets the new arrival as a deliberately resent copy. The sequence manager begins tracking the messages in this resent sequence independently from its tracking of the main sequence of messages.

  Suppose the sequence manager is processing a sequence that includes numbers such as 1001, 1002, 1003, and 1004, but at the same time it begins receiving messages with the sequence numbers 1, 2, and 3. If the older messages with smaller sequence numbers were first received more than **Message Resendable Time Window** seconds ago, the sequence manager interprets them as messages in a resent sequence, rather than as messages out of sequence. It begins tracking the main sequence and the resent sequence simultaneously. While doing so, it keeps the two sequences separate, appropriately ignoring gaps between unrelated sequence numbers such as 2 and 1001.

- If it has been less than **Message Resendable Time Window** seconds since the sequence manager first saw this message, the new arrival is understood to be a true duplicate, and the sequence manager handles it appropriately. See **Enable** **Duplicated Message Check**.

The default **Message Resendable Time Window** is 300 seconds (5 minutes).

<a id="EHL72_MessageWaitTimeout"></a>

**Message Wait Timeout**

For definitions of large gaps, small gaps, and late messages, see the **Large Gap Size** setting.

For any small gap, the sequence manager waits for **Message Wait Timeout** seconds to see if messages will arrive to fill the gap between the preceding message and the late message. If they do not arrive and the **Message Wait Timeout** expires, the sequence manager stops waiting and sends whatever it has for messages in the current sequence.

The default **Message Wait Timeout** is 60.

<a id="EHL72_OutOfSequenceMessageNoticeType"></a><a id="EHL72_OutOfSequenceMessageTarget"></a>

**Out Of Sequence Message Notice Type**

Specifies the message type for an out-of-sequence message notice. Specify either `WorkflowRequest` or `OriginalMessage`

<a id="EHL72_OutputFacilityApplication"></a>

**Out Of Sequence Message Target**

The configured **Name** of an item within the production, usually a business operation. If specified, this is where the sequence manager sends any out-of-sequence message notices.

**Output Facility Application**

Specifies the facility and application to be used in the message transformation when **Perform Output Transformation On** is set to `Sender` or `Receiver`.

The format for the **Output Facility Application** value is:

*Facility*`:`*Application*

<a id="EHL72_OutputSequenceNumberIndexField"></a>

**Output Sequence Number Index Field**

Controls the fields on which the output sequence number is incremented. Specify one of the following values:

- `Sender` — The index fields are MSH:3 SendingApplication and MSH:4 SendingFacility.
- `Receiver` — The index fields are MSH:5 ReceivingApplication and MSH:6 ReceivingFacility.
- `Auto` — The value of this setting is controlled by the **Perform Output Transformation On** setting. If **Perform Output** **Transformation On** is `Receiver`, then **Output Sequence Number Index Field** is `Receiver`. Otherwise, **Output Sequence** **Number Index Field** is `Sender`.

<a id="EHL72_OutputTargetConfigNames"></a>

**Output Target Config Names**

A comma-separated list of configured items within the production. If specified, this list identifies the destinations to which the sequence manager will send any message that passes its tests.

<a id="EHL72_PassthroughMessageTypes"></a>

**Passthrough Message Types**

A comma-separated list of message types that are exempt from duplicate checks, sequence checks, or output transformations. The sequence manager always passes these messages through unchanged. The default list is:

`QBP_Q21,QBP_Q22,RSP_K21,RSP_K22,ACK`

<a id="EHL72_PerformOutputTransformationOn"></a>

**Perform Output Transformation On**

Specifies fields to transform before sending out a message. The output transformation provides new facility, application, and sequence number fields as described in the following list, then sends the message to its configured targets. Possible values for **Perform Output Transformation On** are:

- `Sender` — This is the default. The sequence manager copies *Facility* and *Application* from the **Output Facility Application** setting and assigns a new sequence number. The result is that the following fields are changed in the outgoing message:
  - MSH:3 SendingApplication
  - MSH:4 SendingFacility
  - MSH:13 SequenceNumber
- `Receiver` — The sequence manager copies *Facility* and *Application* from the **Output Facility Application** setting and assigns a new sequence number. The result is that the following fields are changed in the outgoing message:
  - MSH:5 ReceivingApplication
  - MSH:6 ReceivingFacility
  - MSH:13 SequenceNumber
- `None` — The sequence manager does not perform any transformation before sending the message.

<a id="EHL72_PerformSequenceNumberCheckOn"></a>

**Perform Sequence Number Check On**

Specifies the fields to check to see if any of the incoming messages are out of sequence. If so, the sequence manager resequences the messages and sends them to its configured targets.

Possible values are:

- `Sender` — This is the default. The sequence manager checks:
  - MSH:3 SendingApplication
  - MSH:4 SendingFacility
  - MSH:13 SequenceNumber
- `SendingFacility` — The sequence manager checks:
  - MSH:4 SendingFacility
  - MSH:13 SequenceNumber
- `SendingApplication` — The sequence manager checks:
  - MSH:3 SendingApplication
  - MSH:13 SequenceNumber
- `Receiver` — The sequence manager checks:
  - MSH:5 ReceivingApplication
  - MSH:6 ReceivingFacility
  - MSH:13 SequenceNumber
- `ReceivingFacility` — The sequence manager checks:
  - MSH:6 ReceivingFacility
  - MSH:13 SequenceNumber
- `ReceivingApplication` — The sequence manager checks:
  - MSH:5 ReceivingApplication
  - MSH:13 SequenceNumber
- `None` — The sequence manager does not check for messages out of sequence.

A sequence manager can check for duplicate messages *and* messages out of sequence, duplicate messages *or* messages out of sequence, or neither. This makes **Enable Duplicated Message Check** entirely independent of **Perform Sequence Number** **Check On** in that, either one, or both of these settings may be True.

<a id="EHL72_settings_bo"></a>

### Settings for HL7 Business Operations

Provides reference information for settings of an [HL7 business operation](#EHL72_business_operation). You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) an HL7 business operation to your production.

**Summary**

HL7 business operations have the following settings:

| Group | Settings | See |
| --- | --- | --- |
| Basic Settings | File Name | section in this topic |
| Connection Settings | Get Reply, Framing | sections in this topic |
| Additional Settings | Search Table Class | Settings for Business Operations |
| Additional Settings | Auto Batch Parent Segs, Separators, Default<br>Char Encoding, Reply Code Actions, No Fail<br>While Disconnected, Retry Interval | sections in this topic |

The remaining settings are either common to all business operations or are determined by the type of adapter. For information, see:

- [Settings for All Business Operations](ECONFIG.md#ECONFIG_settings_busop)
- [Settings for the File Outbound Adapter](EFIL.md#EFIL_settings_outbound)
- [Settings for the FTP Outbound Adapter](EFTP.md#EFTP_settings_outbound)
- [Settings for the HTTP Outbound Adapter](EHTTP.md#EHTTP_settings_outbound)
- [Settings for the TCP Outbound Adapter](ETCP.md#ETCP_settings_outbound)

  `EnsLib.HL7.Adapter.TCPOutboundAdapter` has the following settings configured appropriately for HL7:

  - **Get Reply** is set to True. This means the adapter will wait to read a reply message from the socket before returning.
  - **Connect Timeout** has its usual default of 5 seconds, but has a maximum limit of 30,000 seconds.
  - **Response Timeout** has a default of 30 instead of its usual 15, and has a maximum limit of 30,000 seconds.

For an HL7 business operation, the most important settings are these:

- [Pool Size](ECONFIG.md#ECONFIG_PoolSize_bp) — The default **Pool Size** value of 1 makes it possible to support FIFO (First In, First Out) processing. FIFO processing is important to ensure correct data in the receiving applications. Multiple patient demographic updates must be received in order; otherwise, obsolete, incorrect data may appear in the receiving application. Also, many applications require receipt of an ADT Registration message before they can process an Order message, an Order message must be received before a Result message, and so on.
- [Failure Timeout](ECONFIG.md#ECONFIG_FailureTimeout) — The number of seconds during which to continue retry attempts. HL7 business operations automatically set this value to -1 for never time out to ensure that no HL7 message is skipped.
- [Category](ECONFIG.md#ECONFIG_Category) — This text label permits configuration items to be sorted in the configuration diagram.
- [Reconnect Retry](ETCP.md#ETCP_ReconnectRetry) — (**TCP** only) Number of retries at which to drop the connection and try reconnecting again. A value of 0 (zero) means never disconnect. The default is 5.
- [Stay Connected](ETCP.md#ETCP_StayConnected) — The default of -1 means to stay permanently connected, even during idle times. Adapters are assumed idle at startup and therefore only auto-connect if they are configured with a `StayConnected` value of -1.

<a id="EHL72_AutoBatchParentSegs"></a>

**Auto Batch Parent Segs**

(**File** and **FTP** only) If True, when writing a message that has a batch parent, output the batch headers first, then child documents, then follow up with the batch trailers when triggered by the final batch header message or by a file name change. If False, omit headers and trailers and output child documents only. The default is False.

For more about batch handling, see [HL7 Batch Messages](#EHL72_batch_msg).

<a id="EHL72_DefaultCharEncoding_bp"></a>

**Default Char Encoding**

The desired character encoding of the outbound HL7 messages. InterSystems automatically translates the characters to this encoding. See [Default Char Encoding](#EHL72_DefaultCharEncoding) for business services.

<a id="EHL72_FileName"></a>

**File Name**

(**File** and **FTP** only) The target file name. The **File Path** adapter setting determines the path for this file; **File Name** determines the name. **File Name** can include time stamp specifiers. If you leave **File Name** blank, the default uses the time stamp specifier `%f_%Q` where:

- `%f` is the name of the data source, in this case the input filename
- `_` is the literal underscore character, which will appear in the output filename
- `%Q` indicates ODBC format date and time

For full details about time stamp conventions, including a variety of codes you can use instead of the default `%f_%Q`, see [Time Stamp Specifications for Filenames](ECONFIG.md#ECONFIG_settings_time_stamp_spec).

<a id="EHL72_Framing_bp"></a>

**Framing**

Controls how the HL7 business operation creates the outgoing HL7 message packet. For a list of framing options, see [Framing](#EHL72_Framing) in [Settings of an HL7 Business Service](#EHL72_settings_bs). If you are unsure what value to use, accept the default of `MLLP` framing for HL7 business operations.

<a id="EHL72_GetReply"></a>

**Get Reply**

(TCP business operations only) If True, the business operation waits to read an ACK or other reply message from the socket before returning. It also applies any defined [Reply Code Actions](#EHL72_ReplyCodeActions).

For a general discussion of ACK handling, see [HL7 Acknowledgment (ACK) Mode](#EHL72_ack_mode).

<a id="EHL72_NoFailWhileDisconnected"></a><a id="EHL72_ReplyCodeActions"></a>

**No Fail While Disconnected**

(**TCP** only) If True, suspend counting seconds toward the **Failure Timeout** while disconnected from the TCP server. This setting does not apply if **Failure Timeout** is –1 or if **Stay Connected** is 0.

**Reply Code Actions**

Allows you to supply a comma-separated list of code-action pairs, specifying which action the business operation takes on receipt of various types of ACK response messages.

> [!IMPORTANT]
> Independent of the value of this setting, the adapter automatically retries in the case of errors such as timeout or failure to connect.

The format of the list is:

*code*`=`*action*`,`*code*`=`*action*`,` ... *code*`=`*action*

Where *code* (starting with a `:`) represents a literal value found in the MSA:1 (Acknowledgment Code) field of the response message, or one of the following special code values:

| Code | Meaning |
| --- | --- |
| :?A | Matches AA or CA values (Accept) |
| :?E | Matches AE or CE values (Error) |
| :?R | Matches AR or CR values (Reject) |
| :<br>_ | Matches replies with an empty MSA:1 field. An empty or whitespace code value is the same as<br>(underscore)<br>_ |
| :* | Matches any MSA:1 value not matched otherwise (default=S) |
| :~ | Matches replies that do not contain an MSA segment |
| :I? | Matches where the reply MSA:2 ControlId does not match the ControlId of the original message |
| :T? | Matches where the reply MSH:9 Type name does not match the schema’s declared reply type<br>for the original message |

You can also use the standard codes described in [Reply Code Actions](ECONFIG.md#ECONFIG_ReplyCodeActions).

The following values for *action* may be used alone or combined to form strings. F is the default *action* if no other is given, except for `:?A` whose default action is C:

| Action | Meaning |
| --- | --- |
| C | Treat the message as Completed OK. |
| W | Log a warning but treat the message as Completed OK. |
| R | Retry the message according to the configured RetryInterval and FailureTimeout; finally Fail<br>unless a different action is also specified |
| S | Suspend the message, log an error, and move on to try the next message |
| D | Disable the Operation, log an error and restore the outbound message to the front of the<br>Operation’s queue |
| F | Fail with an error and move on to try the next message |

*code*`=`*action*`,`*code*`=`*action*`,` ... *code*`=`*action*

The default value for **Reply Code Actions** is:

```
:?R=RF,:?E=S,:~=S,:?A=C,:*=S,:I?=W,:T?=C
```

This default indicates that InterSystems retries messages with acknowledgment codes AR or CR; for those with codes AE or CE, it suspends the current message, logs an error, and moves on to the next message. The default also treats any message with codes AA or CA as *Completed OK* and suspends messages that have a value in field MSA:1 that is not matched by any other listed reply code.

> [!NOTE]
> The default for retry is `?R=RF`. In most cases, this fails immediately after an error, but if the error is "ERROR #5005: Cannot open file", the operation continues to retry until it reaches the FailureTimeout. In many cases this error is caused by a transient problem and retrying fixes the problem, but, in some cases, such as an incorrect directory, the operation fails repeatedly.

For batch ACK messages, the business operation determines the correct **Reply Code Actions** based on the first child ACK found within the batch.

For a general discussion of ACK handling, see [HL7 Acknowledgment (ACK) Mode](#EHL72_ack_mode).

<a id="EHL72_RetryInterval"></a>

**Retry Interval**

Number of seconds to wait between attempts to connect with a destination outside InterSystems products.

<a id="EHL72_Separators"></a>

**Separators**

HL7 separator characters to use in the outgoing message. If you leave this field blank, the default is:

```
|^~\&
```

Although an HL7 message includes a field to specify the separators it uses, the only supported way to modify the separators for an outbound HL7 message is to specify the **Separators** setting.

**Basics**

An HL7 message uses special characters to organize its raw contents. These characters may vary from one clinical application to another. For this reason, the HL7 standard requires that each HL7 message list the five specific characters that it is using as separators at the start of the MSH segment, in order from left to right:

1. Field separator (FS)
2. Component separator (CS)
3. Repetition separator (RS)
4. Escape character (ESC)
5. Subcomponent separator (SS)

A sixth character, the segment terminator character, is not specified in MSH. Unless otherwise specified, the segment terminator is the carriage return (CR) per the HL7 standard. However, the carriage return/line feed (CRLF) characters are also accepted by default.

**Details**

For **Separators**, you must supply a string of characters which InterSystems assigns to HL7 separators in left to right order: FS, CS, RS, ESC, SS as described in the previous list.

Beyond positions 1 through 5 of the **Separators** string, you can supply additional characters to override the default segment terminator character, the carriage return (ASCII 13). After position 5, use `\r` for the carriage return (ASCII 13) and `\n` for the line feed (ASCII 10).

You can use `\x` in positions 1 through 5 if you need to specify segment terminators in positions 6 and higher but want your output messages to use fewer than 5 separators. Separators designated by `\x` in positions 1 through 5 are not used. The purpose of `\x` is simply to extend the length of the list of separators so that position 6 is interpreted correctly as the first segment terminator.

<a id="EHL72_escape_sequences"></a>

### HL7 Escape Sequences

Provides reference information for HL7 escape sequences.

**Details**

When separator characters need to appear within the data contents of an HL7 message, HL7 provides escape sequences to replace the separator characters.

The character most likely to require this feature is the `&` (ampersand) character. It is often used as an HL7 separator. At the same time, `&` is likely to appear in HL7 document data, either within the legal names of employers (`Parker & Sons`) or as shorthand in treatment orders (`XR CHEST PA&LAT`).

Thus, within the HL7 data stream you often see `&` characters replaced by an escape sequence, such as the `\T\` in the following samples:

```
Parker \T\ Sons
XR CHEST PA\T\LAT
```

The following table lists the standard HL7 escape sequences and their meanings. HL7 escape sequences begin and end with the escape character as defined in the MSH segment. HL7 escape sequences are case-sensitive, and they use the specific characters `F R S T E` as well as `.br`, `X0A`, and `X0D` as shown in the table. In the examples shown, the `\` (backslash) is the escape character.

| This character sequence... | If found within HL7 data, indicates... | For example... |
| --- | --- | --- |
| \.br\* | Carriage return |  |
| \F\ | Field separator character | \| |
| \R\ | Repetition separator character | ~ |
| \S\ | Component separator character | ^ |
| \T\ | Subcomponent separator character | & |
| \E\ | Escape character | \ |
| \X0A\ | Line feed |  |
| \X0D\ | Carriage return |  |

* Only used for unescaping.

If you <assign> a literal string to a target field using DTL, and that string needs to include HL7 separator characters, either *as separators* or *as literal characters*, some special handling is required. The procedures are as follows.

Suppose you have a source message in which `^`, `\`, and `&` are separators as listed in the MSH segment:

```
MSH|^~\&
```

Now suppose that, for all ADT_A01 messages that arrive from a certain clinical source, your DTL data transformation needs to assign a literal value to the InsuranceCompanyName field. The correct value has been agreed upon by all concerned parties, including the insurance company, whose name is Pierre DuRhône & Cie. The value is to appear in the HL7 data stream as follows:

```
Pierre DuRho^ne & Cie
```

In this case, you need HL7 escape sequences to replace `^` and `&` within the data, as follows:

```xml
<assign
 property='target.{PIDgrp.IN1grp(1).IN1:InsuranceCompanyName.organizationname}'
 value='"Pierre DuRho\S\ne \T\ Cie"'/>
```

The only other case in which you need to be concerned about separator characters is if you wish to migrate data into or out of an InterSystems HL7 virtual document and you are not using an HL7 to HL7 data transformation. For example, you need to explicitly deal with separator characters if you a transforming from XML to HL7 or if you are not using a transformation at all. The `EnsLib.HL7.Segment` class provides explicit `Escape()` and `Unescape()` methods that you can invoke to accomplish manually what a DTL data transformation does automatically to unescape and escape HL7 messages. A `replace()` method also exists.
