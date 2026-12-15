---
id: EDICOM
title: Routing DICOM Documents in Productions
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 26
source_pdf: PDF/pdfs.zip!pdfs/pdfs/EDICOM.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=EDICOM"
generated_by: pdf2md.py 1.0.0
---

# Routing DICOM Documents in Productions

## Contents

- [1 Introduction to DICOM](#1-introduction-to-dicom)
  - [1.1 InterSystems Support for DICOM](#EDICOM_intro_support)
- [2 Creating DICOM Associations](#2-creating-dicom-associations)
  - [2.1 Introduction to DICOM Associations](#EDICOM_associations_intro)
  - [2.2 Importing DICOM Associations](#EDICOM_associations_import)
    - [2.2.1 Import Association Example](#EDICOM_associations_import_example)
  - [2.3 Creating DICOM Associations](#EDICOM_associations_create)
    - [2.3.1 Transfer Syntax Considerations](#EDICOM_associations_create_syntax_considerations)
  - [2.4 Maintaining DICOM Associations](#EDICOM_associations_maintain)
    - [2.4.1 Creating and Editing DICOM Associations](#EDICOM_associations_maintain_edit)
    - [2.4.2 Viewing Abstract Syntax](#EDICOM_associations_view_syntax)
    - [2.4.3 Viewing the DICOM Data Dictionary](#EDICOM_associations_dictionary)
  - [2.5 Testing DICOM Associations](#EDICOM_associations_test)
- [3 Tasks for DICOM Productions](#3-tasks-for-dicom-productions)
  - [3.1 Adding a DICOM Duplex Business Service](#EDICOM_task_service_add)
  - [3.2 Adding a DICOM File Business Service](#EDICOM_task_file_service_add)
  - [3.3 Creating a DICOM Business Process](#EDICOM_task_process_create)
    - [3.3.1 Developing a DICOM Business Process Class](#EDICOM_task_process_class)
    - [3.3.2 Adding a DICOM Business Process](#EDICOM_task_process_add)
    - [3.3.3 Integrating a DICOM Business Process](#EDICOM_task_process_integrate)
  - [3.4 Adding a DICOM Duplex Business Operation](#EDICOM_task_operation_add)
  - [3.5 Configuring a DICOM Duplex Business Host](#EDICOM_task_duplex_host_configure)
  - [3.6 Setting the DICOM User ID Class and Version](#EDICOM_task_set_version)
  - [3.7 Configuring a DICOM Production to Control the Storage Location](#37-configuring-a-dicom-production-to-control-the-storage-location)
- [Appendix A: DICOM Transfer Syntax](#appendix-a-dicom-transfer-syntax)
- [DICOM Glossary of Terms](#EDICOM_glossary_of_terms)

<a id="EDICOM_intro"></a>

## 1 Introduction to DICOM

Digital Imaging and Communications in Medicine (DICOM) is a global information technology standard used in most hospitals worldwide. It is designed to ensure the interoperability of systems used to produce, store, display, process, send, retrieve, query, or print medical images and derived structured documents as well as to manage related workflow.

The DICOM standard is a product of the DICOM Standards Committee and its many international working groups. It is managed by the Medical Imaging & Technology Alliance, a division of the National Electrical Manufacturers Association (NEMA). For more information visit the organization’s web site at [https://www.dicomstandard.org/](https://dicom.nema.org/).

<a id="EDICOM_intro_support"></a>

### 1.1 InterSystems Support for DICOM

InterSystems supports DICOM documents as virtual documents. A *virtual document* is a kind of message that InterSystems IRIS® for Health and InterSystems Health Connect™ parses only partially. This kind of message has the standard production message header and the standard message properties such as `ID`, `Priority`, and `SessionId`. The data in the message, however, is not available as message properties; instead it is stored directly in an internal-use global, for greater processing speed. For background information, see [Using Virtual Documents in Productions](EEDI.md).

InterSystems products provides specialized classes for use with DICOM communications. You can use these classes to add the following elements to a production:

| Element | Options |
| --- | --- |
| Business services | InterSystems provides a couple of business service classes for DICOM, each with<br>a specialized adapter. |
| Business operations | InterSystems provides one business operation class for DICOM, with a specialized<br>adapter. |
| Message class | InterSystems provides a specialized message class for carrying DICOM documents<br>as virtual documents. DICOM messages differ from other production messages in<br>that the DICOM adapter is bidirectional and operates asynchronously. |

InterSystems provides a bidirectional DICOM adapter to allow your production to send and receive DICOM messages and route them to and from devices that understand the DICOM protocol. InterSystems also provides a maintenance facility for defining the mechanism (DICOM associations) critical to communicating with DICOM devices; see [Creating DICOM Associations](#EDICOM_associations).

The InterSystems implementation includes the ability to receive a message containing a DICOM-tagged image over TCP transport, to dissect that document and retrieve the tagged data items, and then to send that message to a DICOM recipient, again via TCP.

A DICOM message is a well defined entity which includes a metadata command set as well as the physical data set (which may or may not contain image data). To handle this type of messaging, InterSystems includes a specialized business host that has characteristics of both a business service and a business operation; it can send and receive messages in both directions.

The DICOM adapter is a gateway into the InterSystems production, allowing DICOM data to be on an equal footing with HL7 and other supported standard data formats. You can route and edit messages using `Get()`, `Set()`, and `GetNext()` methods on values positionally in a message or by name. You can use ObjectScript in a business process to route messages. You can route, modify, and build DICOM messages using classes. There are, however, some significant differences with DICOM messages because of the following limitations:

- InterSystems does not support a graphical detail editor like the one for HL7.
- InterSystems IRIS for Health and InterSystems Health Connect are *not* DICOM viewers; it contains no means of seeing images.
- The bidirectional nature of DICOM means you cannot write business processes using BPL; you must create a custom business process using ObjectScript.

> [!IMPORTANT]
> Actual DICOM data is not stored in an InterSystems database, but is stored as an external file stream to reduce journaling overhead and prevent inflating the database with many large files.

The DICOM adapter uses TCP to talk to modalities and systems (a [PACS](#EDICOM_got_pacs), for example), but InterSystems products can also open DICOM format files and treat them as DICOM messages using the `EnsLib.DICOM.File` class. InterSystems provides a file service in a demonstration production expressly for that purpose. The file service does not require an association because there is no communication with an originating entity via the DICOM protocol.

<a id="EDICOM_associations"></a>

## 2 Creating DICOM Associations

This page describes how to create DICOM associations, which are required before the production can process DICOM input or output.

<a id="EDICOM_associations_intro"></a>

### 2.1 Introduction to DICOM Associations

Before you can develop a production that processes DICOM input or output, you require access to the information contained in the manufacturer’s conformance statement for each DICOM device ([*modality*](#EDICOM_got_modality)). You use this information to create [DICOM associations](#EDICOM_associations) that the production uses to facilitate communication with a DICOM modality. A DICOM [*association*](#EDICOM_got_association) is the metadata that describes the characteristics of the conversation of such communication.

The unique and most important aspect of productions interfacing with DICOM modalities is creating and testing associations. Before you can create these associations you require the information contained in the *Conformance Statement* from the manufacturer of the modality. A manufacturer claiming that their equipment or software conforms to the DICOM standard must be able to provide a conformance statement that describes exactly how that device or software conforms to the standard.

An association defines the characteristics of a conversation between modalities. To create an association, use the following information from the Conformance Statement:

- *Information objects recognized by this implementation* — In DICOM terms, Application Entity (AE) definitions supported by the modality. Application entities define the end points of an association. One DICOM device can have many AEs.
- *Service classes this implementation supports* — [Service Object Pair](#EDICOM_got_sop) (SOP) classes (or [abstract syntax](#EDICOM_got_abstract_syntax)) with their accompanying binary transfer syntax. The list of [SOP classes](#EDICOM_got_sop_class) supported is one of the key aspects of the conformance statement. This list describes which service classes and information objects the application provides and accepts.
- *Presentation contexts* — Consist of the different options for transfer syntax for each abstract syntax. A DICOM conformance statement lists both presentation contexts that an application proposes during negotiation and those that it accepts.

During negotiation of the association, the production picks one transfer syntax to use. The order in which they are listed is important. The transfer syntaxes at the front of the list are given preference over the transfer syntaxes at the end of the list. You achieve better performance if you know the exact syntax, which is important for compressed images. The production does not convert from one syntax to another.

The conformance statement describes how an activity handles associations (that is, whether the activity initiates associations and accepts multiple associations) for each activity in the model. Some devices, such as the archives in a picture archiving and communication system (PACS), must support multiple associations for acceptable performance. Otherwise, only a single activity (for example, DICOM storage) could be handled at any given time.

The association information you enter is namespace-specific. You must create and run your production in the same namespace where you define and maintain these associations.

See `EnsLib.DICOM.Util.AssociationContext` in the Class Reference for more information.

<a id="EDICOM_associations_import"></a>

### 2.2 Importing DICOM Associations

You can add associations to your interoperability-enabled namespace by importing acceptable and proposed presentation contexts from a file containing SOP / transfer syntax pairs by executing the `ImportAssociation()` method of `EnsLib.DICOM.Util.AssociationContext`.

The `ImportAssociation()` method has the following signature:

```
classmethod ImportAssociation(pFileName As %String,
                              pCallingAET As %String,
                              pCalledAET As %String,
                              pOverWriteExisting As %Boolean = 0)
```

The `ImportAssociation()` method has the following arguments:

**pFileName**

The name of a file containing a list of presentation contexts in the form of SOP class UID/transfer syntax UID. The method creates an association between the calling application entity title ([AET](#EDICOM_got_aet)) and the called AET with a presentation context for each pair in the file.

List the SOP classes (abstract syntaxes) one per line. Specify the transfer syntax by appending it to the line using a `\` as the delimiter. If you do not specify any transfer syntaxes, then the import adds the default DICOM transfer syntax (`Implicit VR - Little Endian`). Use the numeric representation (UID) in the import file.

**pCallingAET**

Identifies the Application Entity (AE) that contains the requestor of the service; it is based on the source DICOM Application Name. The calling Application Entity Title (AET) is usually the Service Class User (SCU).

**pCalledAET**

Identifies the Application Entity that contains the intended acceptor of the service. It is based on the destination DICOM Application Name. The called Application Entity Title is usually the Service Class Provider (SCP).

**pOverWriteExisting**

If an association between the same AET peers exists in the namespace, this argument controls what happens. If True (1), overwrite the association. If False (0), display an error stating the association exists.

See [DICOM Transfer Syntax](#EDICOM_transfer_syntax) for detailed information. For DICOM abstract syntax, use the Management Portal. Select **Interoperability** > **Interoperate** > **DICOM** > **DICOM Abstract Syntax**, and then click **Go**.

<a id="EDICOM_associations_import_example"></a>

#### 2.2.1 Import Association Example

For example, you can add an association to a work list modality using the information from the following sample *Presentation Context Table* taken from a conformance statement.

> **Figure 1** — image omitted (see PDF page 9)

Create a file for the association containing a line for each abstract syntax / transfer syntax combination. Use the UIDs for each item. For example, the contents of text file, `MyAssociations.txt`:

```
1.2.840.10008.1.1
1.2.840.10008.5.1.4.31\1.2.840.10008.1.2
1.2.840.10008.5.1.4.31\1.2.840.10008.1.2.1
1.2.840.10008.5.1.4.31\1.2.840.10008.1.2.2
```

If the only acceptable transfer syntax for a SOP class is the default `Implicit VR - Little Endian` (UID: 1.2.840.10008.1.2), you do not have to include the transfer syntax for that SOP class, as seen in line 1 of the file.

Once you create a file of abstract / transfer syntax pairs, you invoke the following method in the namespace where you are developing your production. For example:

```objectscript
 set $namespace = "mynamespace"
 Do ##class(EnsLib.DICOM.Util.AssociationContext).ImportAssociation
           ("c:\InterSystems\DICOM\MyAssociations.txt",
            "ENS-SCU",
            "MWL-SCP",
             0)
```

You can view the resulting association information in the Management Portal, as follows:

1. Click **Interoperability** > **Interoperate** > **DICOM** > **DICOM Settings**.

  The system displays a table that list the association information. Each row displays a **Calling AET** item and the associated **Called AET** item.

2. For more information on the association, select a row for the association and then click **Edit**.

  The system then displays the **Association** and **Presentation Context** tabs.

<a id="EDICOM_associations_create"></a>

### 2.3 Creating DICOM Associations

You can also create a superset of associations between the calling and called AET for every known SOP class and a provided list of transfer syntaxes by executing the `CreateAssociation()` method of `EnsLib.DICOM.Util.AssociationContext`.

The `CreateAssociation()` method has the following signature:

```
classmethod CreateAssociation(pCallingAET As %String,
                              pCalledAET As %String,
                              pTransferSyntaxes As %List)
```

The `CreateAssociation()` method has the following arguments:

**pCallingAET**

Identifies the Application Entity (AE) that contains the requestor of the service; it is based on the source DICOM application name. The calling Application Entity Title (AET) is usually the Service Class User (SCU).

**pCalledAET**

Identifies the Application Entity that contains the intended acceptor of the service. It is based on the destination DICOM application name. The calling Application Entity Title is usually the Service Class Provider (SCP).

**pTransferSyntaxes**

A list of transfer syntaxes to pair with every known SOP class to create the presentation context for the association.

(The default list contains the required default `Implicit VR Little Endian` transfer syntax.)

This method creates an association context instance for the specified calling and called AET that supports *all* known SOPs.

> [!NOTE]
> This association simply defines all SOP classes that are known in the data dictionary. There is a small performance penalty for this and it may be preferable for you to define just the SOP classes you need either using the Management Portal as described in the next section or by using the `ImportAssociation()` method described in the previous section. A handshake may take longer between the modality and the production if you include unnecessary classes in the association.

For example, a DICOM productions that generates default associations that include all known SOP classes could use the following code.

```objectscript
#; We will be accepting Storage and Query requests from JD-SCU
  Do ##class(EnsLib.DICOM.Util.AssociationContext).CreateAssociation
            ("JD-SCU","ENS-SCP",$ListBuild($$$IMPLICITVRLETRANSFERSYNTAX))
#; We will be sending storage requests to the JD-SCP
  Do ##class(EnsLib.DICOM.Util.AssociationContext).CreateAssociation
            ("ENS-SCU","JD-SCP",$ListBuild($$$IMPLICITVRLETRANSFERSYNTAX))
```

<a id="EDICOM_associations_create_syntax_considerations"></a>

#### 2.3.1 Transfer Syntax Considerations

Sometimes explicit works better because in many cases, it preserves original type names and provides additional backward compatibility.

Because explicit and implicit value representation (VR) encoding cannot be mixed, the decision regarding which technique to use must be made at the very beginning of any data transfer; DICOM applications negotiate and agree on encoding types before they exchange any data.

<a id="EDICOM_associations_maintain"></a>

### 2.4 Maintaining DICOM Associations

To maintain your associations, use the **Interoperability** > **Interoperate** > **DICOM** > **DICOM Settings** page of the Management Portal.

This page lists any existing associations for the selected namespace and provides the following functions:

- **Create, edit, or delete associations** — InterSystems provides a form to enter or edit association information. You can also delete any existing association from the list. See [Creating and Editing DICOM Associations](#EDICOM_associations_maintain_edit).
- **View Abstract Syntax** — InterSystems provides a list of DICOM abstract syntaxes that includes all known SOP class information from the DICOM standard. See [Viewing Abstract Syntax](#EDICOM_associations_view_syntax).
- **View Dictionary** — InterSystems provides a DICOM data dictionary that includes all known data element information from the DICOM standard. See [Viewing DICOM Data Dictionary](#EDICOM_associations_dictionary).

<a id="EDICOM_associations_maintain_edit"></a>

#### 2.4.1 Creating and Editing DICOM Associations

The **Interoperability** > **Interoperate** > **DICOM** > **DICOM Settings** page lists all associations defined in the selected namespace. From this list you can **Edit** or **Delete** an existing association or you can choose to **Create a New Association**. To delete an association, click **Delete** in the appropriate row and click OK to confirm.

This page has two tabs:

- The **Association** tab enables you to create or edit associations. Enter or edit the following information on this tab:
  - **Calling AET** — Identifies the Application Entity (AE) that contains the requestor of the service; it is based on the source DICOM application name. The calling AET is usually the Service Class User (SCU).
  - **Called AET** — Identifies the Application Entity (AE) that contains the acceptor of the service; it is based on the destination DICOM application name. The called AET is usually the Service Class Provider (SCP).
  - **Name** — Optional name of the association up to 64 characters long.
  - **Description** — Optional description of the association up to 254 characters long.

Click **Save** to update or create the association. If a required field is missing, its required description appears in red. Click **Close** to discard your updates and return to the list of existing associations on the **DICOM Settings** page.

The calling and called application entity titles together create a unique ID for the association. Once you save the association, you cannot modify these fields; you can delete the association and then add a new one.

- The **Presentation Context** tab enables you to maintain the related presentation context for an association. You can perform the following actions on this tab:
  - **Return** — Click to go back to the list of associations on the **Interoperability** > **Interoperate** > **DICOM** > **DICOM Settings** page.
  - **Add** — Click to add an abstract syntax entry to the list and maintain the list of acceptable or proposed transfer syntax combinations. See [Adding Presentation Context](#EDICOM_associations_maintain_edit_prescontext).
  - **Delete** — Highlight an abstract syntax and click **Delete**. To delete only a specific transfer syntax, click **Edit** and remove it from the selected list.
  - **Edit** — Click to add or remove transfer syntax for the selected abstract syntax.

Once you have entered all the pertinent information for the association to a DICOM source, you can use the association information in the configuration of your production.

<a id="EDICOM_associations_maintain_edit_prescontext"></a>

**2.4.1.1 Adding Presentation Context**

Each network transfer involving DICOM-specific messages begins with establishing an association handshake, when the two connecting applications exchange information about each other. This information is called the *presentation context*. The presentation context is the set of DICOM network services used over an association, as negotiated between application entities; it includes *abstract syntaxes* and *transfer syntaxes*. the production uses the `EnsLib.DICOM.Util.PresentationContext` class to represent this information. If the two applications can match their contexts, they can connect and start SCU-SCP processing.

To add a presentation context entry:

1. Click **Add** on the **Presentation Context** tab.
2. Click an abstract syntax supported by the DICOM device. The tab lists the UID and SOP class name for all known abstract syntax in the DICOM standard. You can only select one **Abstract Syntax** from the list at a time for which to add transfer syntax.
3. Once you select an abstract syntax, use the **>** arrow to move the types valid for your device from the **Available Transfer** **Syntax** list to the **Selected Transfer Syntax** list.
4. When you are finished selecting the appropriate transfer syntax for the abstract syntax, click **Save** to add the new context to the tree. Click Cancel to ignore your edits and return to the existing presentation context tree.

For example, the common SOP Verification class (1.2.840.10008.1.1) appears as an abstract syntax in many conformance statements. A conformance statement usually lists the acceptable presentation context combinations when the modality acts as a provider (SCP) and the proposed presentation context combinations when it acts as a user (SCU). From the previous example Presentation Context Table this class accepts the Implicit VR Little Endian transfer syntax (1.2.840.10008.1.2).

[DICOM Transfer Syntax](#EDICOM_transfer_syntax) lists the information displayed on this page.

<a id="EDICOM_associations_view_syntax"></a>

#### 2.4.2 Viewing Abstract Syntax

The **Interoperability** > **Interoperate** > **DICOM** > **DICOM Abstract Syntax** page displays a table of SOP classes and their unique identifiers from the DICOM PS 3.6 standard. The term *abstract syntax* is used in part because it is defined in one of the international standards that DICOM references.

To use the **Filter** feature on the **View Abstract Syntax** page, enter a partial string and hit the **Tab** key to reload the table with the filter applied. The search is not case-sensitive and the filter returns results if your entry matches data in any column.

<a id="EDICOM_associations_dictionary"></a>

#### 2.4.3 Viewing the DICOM Data Dictionary

The DICOM data dictionary represents the centralized registry which defines the collection of all DICOM data elements available to represent information, along with elements used for media encoding and a list of uniquely identified items that DICOM assigns. The **Interoperability** > **Interoperate** > **DICOM** > **DICOM Dictionary** page displays a table of elements from the DICOM PS 3.6 standard.

To use the **Filter** feature on the **View Dictionary** page, enter a partial string and press the **Tab** key to reload the table with the filter applied. The search is not case-sensitive and the filter returns results if your entry matches data in any column.

The following table describes the page display.

| Column name | Description |
| --- | --- |
| Tag | A unique identifier for an element of information composed of an ordered pair of numbers<br>(a group number followed by an element number), which is used to identify attributes and<br>corresponding data elements. |
| Name | Name of the DICOM data dictionary element. |
| VR | Value representation — specifies the data type and format of the value(s) contained in the<br>value field of a data element. (For example, the type of integer or string.) |
| VM | Value multiplicity — specifies the number of values that can be encoded in the value field<br>of that data element. |
| (Code) | Displays a link if the item has code defined. When you click Code, a dialog box displays a<br>list of values valid for this element with the corresponding internal numeric code.You may<br>also filter this table by entering a partial string in the Filter. |

The information is intended for reference only. The production does not enforce the use of these enumerated values as variations may appear in the field. You may use these reference tables when trying to decide what value to put in a particular field. The definitive reference is always the official NEMA DICOM PS 3.6 standard.

<a id="EDICOM_associations_test"></a>

### 2.5 Testing DICOM Associations

Once you define your associations, you can test them in a production using the following procedure:

1. Obtain a TCP trace of a working modality before you configure the production.
2. Start either of the demonstration productions.
3. Add a business service.
4. Send an echo message.
5. Debug the connection.

The following is a sample log from a third-party DICOM testing tool showing the establishment of an association, a request and response of an ECHO message and a release of the association connection.

`test: #5:ENS-SCP << A-ASSOCIATE-RQ PDU` `test: #5:ENS-SCP >> A-ASSOCIATE-AC PDU` `test: #5:ENS-SCP << C-ECHO-RQ Verification SOP Class` `test: #5:ENS-SCP >> C-ECHO-RSP Verification SOP Class, status #0000H[Success]` `test: #5:ENS-SCP << A-RELEASE-RQ PDU` `test: #5:ENS-SCP >> A-RELEASE-RP PDU` `test: #5:ENS-SCP closing socket`

<a id="EDICOM_tasks"></a>

## 3 Tasks for DICOM Productions

This page describes how to perform typical production configuration specifically for a DICOM production:

<a id="EDICOM_task_service_add"></a>

### 3.1 Adding a DICOM Duplex Business Service

InterSystems provides a built-in duplex business host that accepts DICOM documents from external sources over TCP connections.

To add a DICOM duplex business service to a production:

1. Display the production in the **Interoperability** > **Configure** > **Production** page of the Management Portal.
2. In the **Services** column, click the Add button (a plus sign).
3. In the dialog box, select the `EnsLib.DICOM.Service.TCP` class from the **Service Class** list.
4. For **Service Name**, type the name of this business service. The name should be unique among the business services. Do not use periods or spaces.

  The default is the name of the class on which this service is based.

5. Click **OK**.

<a id="EDICOM_task_file_service_add"></a>

### 3.2 Adding a DICOM File Business Service

InterSystems provides a built-in file business service that accepts DICOM documents from external files.

To add a DICOM file business service to a production:

1. Display the production in the **Production Configuration** page of the Management Portal.
2. In the **Services** column, click the Add button (a plus sign).
3. In the dialog box, select the `EnsLib.DICOM.Service.File` class from the **Service Class** list.
4. For **Service Name**, type the name of this business service. The name should be unique among the business services. Do not use periods or spaces.

  The default is the name of the class on which this service is based.

5. Click **OK**.
6. Optionally enable the **UseStorageLocation** setting of the new business host (`EnsLib.DICOM.Service.File`).

  When a `EnsLib.DICOM.Service.File` reads a file, it creates a stream that it stores in the stream directory for the namespace (for example, `mgr/name/stream`). If **UseStorageLocation** is enabled, these streams will be stored in the [StorageLocation](#EDICOM_task_storage_location), which is where the rest of the DICOM data is stored.

<a id="EDICOM_task_process_create"></a>

### 3.3 Creating a DICOM Business Process

To build a DICOM business process for use in a DICOM production, you must develop a custom business process class that performs the appropriate logic, create a business process that uses your custom class, configure it, and integrate it into the production. This topic explains each step:

- [Developing a DICOM Business Process Class](#EDICOM_task_process_class)
- [Adding a DICOM Business Process](#EDICOM_task_process_add)
- [Integrating a DICOM Business Process](#EDICOM_task_process_integrate)

<a id="EDICOM_task_process_class"></a>

#### 3.3.1 Developing a DICOM Business Process Class

The bidirectional nature of DICOM means you cannot write business processes using BPL; you must create a custom business process using ObjectScript.

When you create your custom class, extend `EnsLib.DICOM.Process` which is the superclass for all user-defined DICOM business processes. See its entry in the *Class Reference* for detailed information. For information on creating a class, see [Developing Custom Business Processes](EGDV.md#EGDV_busproc_custom).

Because of the duplex nature of DICOM communication, the business process must keep track of what is happening outside of the process. You can accomplish this using a context variable for the *state* of the process and model your code after a event driven finite state machine.

**3.3.1.1 About Sessions**

The base class for DICOM business processes includes a `StopPrivateSession` method that can be called to ensure that each message gets its own session. For example, the `OnMessage` method of a business process could include the following code:

```objectscript
#; Send the reply back to the service ( don't want a response )
Set tSC=..SendRequestAsync(..ServiceDuplexName,tOutput,0)
f $$$ISERR(tSC) Quit
#; Stop the private session to ensure each message gets its own session
Set tSC=..StopPrivateSession(..ServiceDuplexName)
If $$$ISERR(tSC) Quit
```

However this approach can cause an asynch timing issue if the business service in the production receives a new document before it processes the request to stop the private session. If this scenario is possible, and each DICOM incoming message requires its own private session, the solution is to place the `StopPrivateSession()` call in a custom business service rather than the business process. For example, you could subclass `EnsLib.DICOM.Service.TCP` and override the `SendDocument` method with the following code:

```objectscript
Method SendDocument(pRequest As EnsLib.DICOM.Document, Output pResponse As %Library.Persistent) As
%Status
{
Set tSC = ##super(pRequest)
If $$$ISOK(tSC)
{ If ..%InPrivateSession Set tSC=..StopPrivateSession() }
Quit tSC
}
```

When deciding whether to stop a private session, it is important to consider whether a single request can have multiple replies. For example, if there is a request that expects multiple replies that can come in fast and cause an issue, then it makes sense to wait until everything has been processed before stopping the session. If, on the other hand, there is a simple 1-to- 1 operation like a single C-STORE and its response, then it is appropriate to have each request/response in a separate private session.

<a id="EDICOM_task_process_add"></a>

#### 3.3.2 Adding a DICOM Business Process

To add a DICOM business process to a production:

1. Display the production in the **Production Configuration** page of the Management Portal.
2. In the **Processes** column, click the Add button (a plus sign).
3. In the dialog box, select your custom class from the **Process Class** list.
4. For **Process Name**, type the name of this business process. The name should be unique among the business processes. Do not use periods or spaces.

  The default is the name of the class on which this process is based.

5. Click **OK**.

<a id="EDICOM_task_process_integrate"></a>

#### 3.3.3 Integrating a DICOM Business Process

To integrate a new DICOM business process into a production, you must associate it with the business service that receives its incoming documents, and with the routing rule set that determines its actions based on those documents. To do this:

Select the DICOM business service in the configuration diagram. In the **Duplex Target Config Names** field enter the configured **Name** of the DICOM business process.

<a id="EDICOM_task_operation_add"></a>

### 3.4 Adding a DICOM Duplex Business Operation

InterSystems provides built-in duplex business host that accepts DICOM document messages from external sources over TCP connections.

To add a DICOM business operation to a production:

1. Display the production in the **Production Configuration** page of the Management Portal.
2. In the **Operations** column, click the Add button (a plus sign).
3. In the dialog box, select the `EnsLib.DICOM.Operation.TCP` class from the **Operation Class** list.
4. For **Operation Name**, type the name of this business operation. The name should be unique among the business operations. Do not use periods or spaces.

  The default is the name of the class on which this operation is based.

5. Click **OK**.

<a id="EDICOM_task_duplex_host_configure"></a>

### 3.5 Configuring a DICOM Duplex Business Host

To configure a business host, click it in the diagram on the **Production Configuration** page, edit details on the **Settings** tab, and click **Apply**.

For a DICOM business host, you can configure the following settings:

**Duplex Target Config Names**

Specify the configuration item within the production to which the business host sends any DICOM documents that it receives.

**LocalAET**

The called Application Entity Title (AET) that the remote DICOM peer uses to communicate with the production. This corresponds to the **Called AET** you use when defining an association in an interoperability-enabled namespace. For DICOM business services, you can set this property and the `RemoteAET` property to the `*` wildcard. If both of these properties are set to the `*` wildcard, the business service bypasses the usual checks on AET names, instead does a direct lookup on association contexts defined within the database. If the association context is defined then the connection is opened and the association is negotiated as usual, if not then the connection is rejected.

**RemoteAET**

The calling Application Entity Title(s) of a remote DICOM peer.

When the adapter is in the role of Service Class Provider (SCP, server) it contains a comma-delimited list of *names* of the DICOM peers which are allowed to connect. A *name* can either be a literal string or a pattern/substitution specification of the form:

`?`*Pattern*`/`*Substitution*

For the pattern/substitution form, the production matches the calling AET against the pattern. If there is a match then it uses the substitution for association validation. For example, the following setting value:

`?1"B".E/JD-SCU`

Indicates that the pattern must match exactly one letter `B` followed by any number of any other character(s), so this entry matches any calling AET that starts with `B` and substitutes `JD-SCU`. To accept *any* AET use `?.E` for a pattern.

When the adapter is in the role of Service Class User (SCU, client), it must contain the AET of the DICOM peer to which the prodcution is connecting or be set to the `*` wildcard (see description of `LocalAET` property).

**TraceVerbosity**

Flag value for how much debug information to provide:

```
0 - No information
1 - Terse debug information
2 - Verbose debug information
```

**ARTIM**

The association request/reject/release timeout (in seconds). Adjust the value upwards if you find that a peer takes a long time to respond to association requests.

**TXTIM**

The data transfer timeout (in seconds). Adjust the value upwards if you find that a peer takes a long time to respond during data transfer.

**Job Per Connection**

True or False — Indicates whether or not to spawn a new process to handle each incoming TCP connection. A value of True allows simultaneous handling of multiple connections.

**IP Port**

IP port of the DICOM peer.

**IP Address**

IP address to connect to the DICOM peer. This property is null if it is in listening mode.

**OS Accept Connection Queue Size**

If in Listening mode, how many incoming connections should the OS hold open on our behalf until they can be processed. Set to 0 if only one connection at a time is expected; the operating system will refuse additional connection attempts. Set to a large number if many clients can connect rapidly (1000 is the maximum).

**Local Interface**

In a multi-homed system, specify which network interface the TCP connection should go through. An empty value means to use any interface. To be able to bind to IPv6 interfaces you may need to enable IPv6 in your instance. This is done in the System Management Portal under **System Administration** > **Configuration** > **Additional Settings** > **Startup**, by editing the IPv6 setting.

**SSL Configuration**

The name of an existing SSL/TLS configuration to use to authenticate this connection. Choose a client SSL/TLS configuration, because the adapter initiates the communication.

To create and manage SSL/TLS configurations, use the Management Portal. See Create or Edit a TLS Configuration. The first field on the **Edit SSL/TLS Configuration** form is **Configuration Name**. Use this string as the value for the **SSLConfig** setting.

The remaining settings are either common to all business hosts or are determined by the type of adapter. See

- [Settings in All Productions](ECONFIG.md#ECONFIG_settings)
- [File Adapter Settings](EFIL.md#EFIL_reference)
- [TCP Adapter Settings](ETCP.md#ETCP_reference)

<a id="EDICOM_task_set_version"></a>

### 3.6 Setting the DICOM User ID Class and Version

The InterSystems DICOM implementation is identified by two items of information: the UIC and the VER. You can configure your own UIC or VER by setting the *^Ens.Config("DICOM","UIC")* node and the *^Ens.Config("DICOM","VER")* node respectively.

<a id="EDICOM_task_storage_location"></a>

### 3.7 Configuring a DICOM Production to Control the Storage Location

Since the DICOM data is not stored in an InterSystems database, but is instead stored as an external file stream, you must configure DICOM productions to specify the location to use for these external files. You do this by defining a property named StorageLocation in your production. The DICOM business services, processes, and operations depend on the presence of this property˙. If the property specifies a directory, it is used as the storage location for the DICOM data. If the property has an empty string value, then the instance uses its default temporary directory to store the DICOM data.

> [!IMPORTANT]
> If you add a DICOM component to a production, you must ensure that the StorageLocation property is defined in the production. If the StorageLocation property is not present, then the DICOM components can encounter an error when attempting to create DICOM data. We recommend that you specify a directory to use for DICOM data and not specify an empty string, which uses the default temporary directory. Restarting the InterSystems instance may delete data from the default temporary directory.

Also, by default, when a `EnsLib.DICOM.Service.File` reads a file, it creates a stream that it stores in the stream directory for the namespace (for example `mgr/name/stream`). To instead store these streams in the StorageLocation, enable the **UseStorageLocation** setting of the `EnsLib.DICOM.Service.File`.

The `StorageLocation` property is defined in the production definition. To add this property to a new production, follow this procedure:

1. Edit the production class in an IDE.
2. Insert the following lines in the production class definition after the XDATA that defines the production settings:

  ```objectscript
    Parameter SETTINGS = "ShutdownTimeout,UpdateTimeout,StorageLocation";
    /// This is the storage location for the DICOM streams to be stored
    Property StorageLocation As %String [ InitialExpression = "directory-location" ];
  ```

  Replace directory-location with the directory where DICOM data is to be stored on the system, such as c:\InterSystems\DICOM.

3. Compile the production class.
4. Open the production in the Management Portal. The **StorageLocation** property appears in the **Additional Settings** section. Set the value of **StorageLocation** as needed (or keep the value specified by the InitialExpression as shown previously).

> [!NOTE]
> The EnsLib DICOM components check for the storage location with the following call:

  ```objectscript
    Set tStorageLocation=..GetProductionSettingValue("StorageLocation",.tSC)
  ```

<a id="EDICOM_transfer_syntax"></a>

## Appendix A: DICOM Transfer Syntax

The following table shows the available Transfer Syntax values and their corresponding unique identifiers for DICOM standard 3.6.

| Name | UID |
| --- | --- |
| Implicit VR - Little Endian | 1.2.840.10008.1.2 |
| Explicit VR - Little Endian | 1.2.840.10008.1.2.1 |
| Deflated Explicit VR - Little Endian | 1.2.840.10008.1.2.1.99 |
| Explicit VR - Big Endian | 1.2.840.10008.1.2.2 |
| MPEG2 Main Profile/Main Level | 1.2.840.10008.1.2.4.100 |
| MPEG2 Main Profile/High Level | 1.2.840.10008.1.2.4.101 |
| MPEG-4 AVC/H.264 High Profile/Level 4.1 | 1.2.840.10008.1.2.4.102 |
| MPEG-4 AVC/H.264 BD-compatible High Profile / Level 4.1 | 1.2.840.10008.1.2.4.103 |
| MPEG-4 AVC/H.264 High Profile / Level 4.2 For 2D Video | 1.2.840.10008.1.2.4.104 |
| MPEG-4 AVC/H.264 High Profile / Level 4.2 For 3D Video | 1.2.840.10008.1.2.4.105 |
| MPEG-4 AVC/H.264 Stereo High Profile / Level 4.2 | 1.2.840.10008.1.2.4.106 |
| HEVC/H.265 Main Profile / Level 5.1 | 1.2.840.10008.1.2.4.107 |
| HEVC/H.265 Main 10 Profile / Level 5.1 | 1.2.840.10008.1.2.4.108 |
| JPEG Baseline (Process 1) | 1.2.840.10008.1.2.4.50 |
| JPEG Extended (Process 2 & 4) | 1.2.840.10008.1.2.4.51 |
| JPEG Extended (Process 3 & 5) | 1.2.840.10008.1.2.4.52 |
| JPEG Spectral Selection, Non-Hierarchical (Process 6 & 8) | 1.2.840.10008.1.2.4.53 |
| JPEG Spectral Selection, Non-Hierarchical (Process 7 & 9) | 1.2.840.10008.1.2.4.54 |
| JPEG Full Progression, Non-Hierarchical (Process 10 & 12) | 1.2.840.10008.1.2.4.55 |
| JPEG Full Progression, Non-Hierarchical (Process 11 & 13) | 1.2.840.10008.1.2.4.56 |
| JPEG Lossless, Non-Hierarchical (Process 14) | 1.2.840.10008.1.2.4.57 |
| JPEG Lossless, Non-Hierarchical (Process 15) | 1.2.840.10008.1.2.4.58 |
| JPEG Extended, Hierarchical (Process 16 & 18) | 1.2.840.10008.1.2.4.59 |
| JPEG Extended, Hierarchical (Process 17 & 19) | 1.2.840.10008.1.2.4.60 |
| JPEG Spectral Selection, Hierarchical (Process 20 & 22) | 1.2.840.10008.1.2.4.61 |
| JPEG Spectral Selection, Hierarchical (Process 21 & 23) | 1.2.840.10008.1.2.4.62 |
| JPEG Full Progression, Hierarchical (Process 24 & 26) | 1.2.840.10008.1.2.4.63 |
| JPEG Full Progression, Hierarchical (Process 25 & 27) | 1.2.840.10008.1.2.4.64 |
| JPEG Lossless, Hierarchical (Process 28) | 1.2.840.10008.1.2.4.65 |
| JPEG Lossless, Hierarchical (Process 29) | 1.2.840.10008.1.2.4.66 |
| JPEG Lossless, Non-Hierarchical, First-Order Prediction (Process 14<br>[Selection Value 1]) | 1.2.840.10008.1.2.4.70 |
| JPEG-LS Lossless | 1.2.840.10008.1.2.4.80 |
| JPEG-LS Near Lossless | 1.2.840.10008.1.2.4.81 |
| JPEG 2000 Lossless | 1.2.840.10008.1.2.4.90 |
| JPEG 2000 Either | 1.2.840.10008.1.2.4.91 |
| JPEG 2000 Lossless Multi-Component | 1.2.840.10008.1.2.4.92 |
| JPEG 2000 Either Multi-Component | 1.2.840.10008.1.2.4.93 |
| JPIP Referenced | 1.2.840.10008.1.2.4.94 |
| JPIP Referenced Deflate | 1.2.840.10008.1.2.4.95 |
| RLE Lossless | 1.2.840.10008.1.2.5 |
| RFC 2557 MIME Encapsulation | 1.2.840.10008.1.2.6.1 |
| XML Encoding | 1.2.840.10008.1.2.6.2 |
| Papyrus 3 Implicit VR Little Endian | 1.2.840.10008.1.20 |

<a id="EDICOM_glossary_of_terms"></a>

## DICOM Glossary of Terms

<a id="EDICOM_got_abstract_syntax"></a>

**abstract syntax**

Describes the services that DICOM applications can render to each other; they encode SOPs supported on the communicating AEs.

Generally equivalent to a **SOP class**, the specification used to define the information to exchange in a message; does not represent a specific instance of the data object, but rather a class of similar data objects that have the same properties. Examples: MR image storage, CT image storage, MWL.

**application entity (AE)**

Uniquely identifies a DICOM device or program. Typically labeled with numbers and uppercase characters only.

An end point of a DICOM information exchange, including the DICOM network or media interface software; that is, the software that sends or receives DICOM information objects or messages. A single device may have multiple

<a id="EDICOM_got_aet"></a>

application entities.

**application entity title (AET)**

<a id="EDICOM_got_association"></a>

The externally known name of an *application entity*, used to identify a DICOM application to other DICOM applications on the network.

**association**

A network communication channel set up between *application entities*; the DICOM network data exchange between SCU and SCP peers. Each network transfer begins with an association establishment — a DICOM handshake.

DICOM association rules define the low-level protocols for DICOM network connectivity to ensure that two communicating DICOM applications (AEs) are compatible and transfer data in a well-defined format and order.

**called AE title**

This parameter identifies the application entity that shall contain the intended acceptor of the A-ASSOCIATE service. It is based on the destination DICOM application name. The called AE title may or may not be the same as the receiver address present in DICOM messages exchanged over the association. Note: It is the responsibility of the UL User that received the A-ASSOCIATE-RQ to verify whether the Called AE Title is its (or one of its) DICOM Application Name(s).

**calling AE title**

This parameter identifies the Application Entity (AE) that shall contain the requestor of the A-ASSOCIATE service. It is based on the Source DICOM Application Name. The relationship between DICOM Application Names and AE titles is specified in Annex C. The Calling AE title may or may not be the same as the Initiator Address present in DICOM Messages exchanged over the association. Note: It is the responsibility of the UL User that received the A-ASSOCIATE-RQ to verify whether the Calling AE Title is one of its known remote DICOM Application Names.

**data dictionary element**

A unit of information as defined by a single entry in the data dictionary. An encoded Information Object Definition (IOD) Attribute that is composed of, at a minimum, three fields: a Data Element Tag, a Value Length, and a Value Field. For some specific Transfer Syntaxes, a Data Element also contains a VR Field where the Value Representation of that Data Element is specified explicitly.

<a id="EDICOM_got_modality"></a>

**modality**

A device that communicates using the DICOM standard.

<a id="EDICOM_got_pacs"></a>

**picture archiving and communication system (PACS)**

A system that acquires, transmits, stores, retrieves, and displays digital images and related patient information from a variety of imaging sources and communicates the information over a network.

**presentation context**

Set of DICOM network services used over an *association*, as negotiated between *application entities*; includes *abstract syntaxes* and *transfer syntaxes*.

Each network transfer begins with an association establishment (DICOM handshake), when the two connecting applications exchange information about each other. This information is called the presentation context; if the two applications can match their contexts, they can connect and start SCU-SCP processing.

**radiology information system (RIS)**

System used by radiology departments to store, manipulate, and distribute patient radiological data and imagery. The system generally comprises of patient tracking and scheduling, result reporting, and image tracking capabilities.

**service class provider (SCP)**

Role of an *application entity* that provides a DICOM network service; typically, a server that performs operations requested by another *application entity* (*Service Class User*). Examples: Picture Archiving and Communication System (image storage SCP, and image query/retrieve SCP), Radiology Information System (modality worklist SCP).

**service class user (SCU)**

<a id="EDICOM_got_sop"></a>

Role of an *application entity* that uses a DICOM network service; typically, a client. Examples: imaging modality (image storage SCU, and modality worklist SCU), imaging workstation (image query/retrieve SCU).

**service-object pair (SOP)**

<a id="EDICOM_got_sop_class"></a>

The pairing of compatible DICOM data and commands.

services and objects. IODs define DICOM data and DIMSE services define DICOM commands

**service-object pair (SOP) class**

The specification of the network or media transfer (service) of a particular type of data (object); the fundamental unit of DICOM interoperability specification. Examples: verification, CT image storage, print job.

**service object pair (SOP) instance**

An information object; a specific occurrence of information exchanged in a *SOP Class*. Example: a specific x-ray image.

**transfer syntax (standard and private)**

Encoding used for exchange of DICOM information objects and messages. Allows application entities to unambiguously negotiate the encoding techniques they are able to support (for example, data element structure, byte ordering, compression), thereby allowing these application entities to communicate.

See [DICOM Transfer Syntax](#EDICOM_transfer_syntax) for a table of standard values. Manufacturers may also define private transfer syntax values for use among their own devices.

**unique identifier (UID)**

A globally unique dotted decimal string of characters that identifies a wide variety of items. Identifies object instances.

DICOM networking uses UIDs to encode various transactions types. Examples: SOP class and transfer syntax values.

**value multiplicity (VM)**

Specifies the number of values that can be encoded in the value field of that data element.

**value representation (VR)**

Format type of an individual DICOM data element, such as text, an integer, a person’s name, or a code. DICOM information objects can be transmitted with either explicit identification of the type of each data element (Explicit VR), or without explicit identification (Implicit VR). With Implicit VR, the receiving application must use a DICOM data dictionary to look up the format of each data element.
