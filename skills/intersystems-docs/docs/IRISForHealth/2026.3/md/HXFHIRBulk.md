---
id: HXFHIRBulk
title: InterSystems Bulk FHIR Coordinator
product: IRISForHealth
version: 2026.3
release: Version 2026.2
doc_date: 2026-11-12
pages: 42
source_pdf: PDF/pdfs.zip!pdfs/pdfs/HXFHIRBulk.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=HXFHIRBulk"
stale_release: true
generated_by: pdf2md.py 1.0.0
---

# InterSystems Bulk FHIR Coordinator

## Contents

- [1 Introduction to the Bulk FHIR Coordinator](#1-introduction-to-the-bulk-fhir-coordinator)
- [2 The Bulk FHIR Coordinator Home Page](#2-the-bulk-fhir-coordinator-home-page)
- [3 Creating or Editing a Bulk FHIR Configuration](#3-creating-or-editing-a-bulk-fhir-configuration)
  - [3.1 Field Help for Bulk FHIR Coordinator Configuration](#HXFHIRBulk_config_fieldhelp)
    - [3.1.1 The Client Authentication Tile](#HXFHIRBulk_config_fieldhelp_client_auth)
    - [3.1.2 The Bulk FHIR Coordinator OAuth Configuration Tile](#HXFHIRBulk_config_fieldhelp_oauth)
    - [3.1.3 The Bulk FHIR Coordinator Configuration Tile](#HXFHIRBulk_config_fieldhelp_bulk)
    - [3.1.4 FHIR Server Adapter Configuration](#HXFHIRBulk_config_fieldhelp_server_adapter)
    - [3.1.5 Bulk FHIR Storage Configuration](#HXFHIRBulk_config_fieldhelp_storage)
  - [3.2 Configuring the BFC for Direct Ingestion of Exported Resources](#32-configuring-the-bfc-for-direct-ingestion-of-exported-resources)
  - [3.3 Configuring OAuth Clients for the Bulk FHIR Coordinator](#33-configuring-oauth-clients-for-the-bulk-fhir-coordinator)
- [4 Importing a Bulk FHIR Configuration using JSON](#4-importing-a-bulk-fhir-configuration-using-json)
  - [4.1 Sample JSON for the Configuration Settings Page](#HXFHIRBulk_config_json_config_settings)
  - [4.2 Sample JSON for the Authorization Types Page](#HXFHIRBulk_config_json_auth_types)
    - [4.2.1 Basic Auth Adapter](#HXFHIRBulk_config_json_auth_types_basic)
    - [4.2.2 OAuth Adapter](#HXFHIRBulk_config_json_auth_types_oauth)
  - [4.3 Sample JSON for the Fetch Page](#HXFHIRBulk_config_json_fetch)
    - [4.3.1 ODS Fetch Adapter](#HXFHIRBulk_config_json_fetch_ods)
    - [4.3.2 Pure FHIR Fetch Adapter](#HXFHIRBulk_config_json_fetch_pure_fhir)
    - [4.3.3 Fetch Authorization Settings](#HXFHIRBulk_config_json_fetch_auth)
  - [4.4 Sample JSON for the Storage Location Page](#HXFHIRBulk_config_json_storage)
- [5 Performing an Export from the Bulk FHIR Home Page](#5-performing-an-export-from-the-bulk-fhir-home-page)
  - [5.1 Accessing the Export Page](#HXFHIRBulk_export_access)
  - [5.2 Initiating an Export Request](#HXFHIRBulk_export_initiate)
  - [5.3 Downloading the ndjson for a Completed Export](#HXFHIRBulk_export_download)
  - [5.4 Viewing the Export Logs](#HXFHIRBulk_export_logs)
- [6 Performing a Bulk FHIR Export from a REST Client](#6-performing-a-bulk-fhir-export-from-a-rest-client)
  - [6.1 Initiating an Export Request from a REST Client](#HXFHIRBulk_export_rest_initiate)
  - [6.2 Checking the Status of an Export from a REST Client](#HXFHIRBulk_export_rest_status)
  - [6.3 Downloading the ndjson for a Completed Export](#HXFHIRBulk_export_rest_download)
  - [6.4 Cancelling an Export](#HXFHIRBulk_export_rest_delete)
- [7 Bulk FHIR Roles and Resources](#7-bulk-fhir-roles-and-resources)
  - [7.1 Bulk FHIR Roles](#HXFHIRBulk_roles_roles)
  - [7.2 Bulk FHIR Resources and Privileges](#HXFHIRBulk_roles_resources)
- [8 Creating an OAuth 2.0 Server for the Bulk FHIR Coordinator](#8-creating-an-oauth-20-server-for-the-bulk-fhir-coordinator)
- [9 Bulk FHIR Setup Checklist](#9-bulk-fhir-setup-checklist)
  - [9.1 FHIR Resource Server Setup Checklist](#HXFHIRBulk_checklist_resource)
  - [9.2 Bulk FHIR Coordinator Setup Checklist](#HXFHIRBulk_checklist_BFC)
    - [9.2.1 Create SSL/TLS Configurations](#HXFHIRBulk_checklist_BFC_ssl)
    - [9.2.2 Create Interoperability Credentials](#HXFHIRBulk_checklist_BFC_credentials)
    - [9.2.3 Set Up OAuth](#HXFHIRBulk_checklist_BFC_oauth)
    - [9.2.4 Set Up Users](#HXFHIRBulk_checklist_users)
    - [9.2.5 Set Up Storage Locations](#HXFHIRBulk_checklist_BFC_storage)
  - [9.3 REST Client Setup Checklist](#HXFHIRBulk_checklist_REST)

<a id="HXFHIRBulk_intro"></a>

## 1 Introduction to the Bulk FHIR Coordinator

While a typical HL7® FHIR® interaction seeks specific information about a particular patient, a [FHIR bulk data](https://hl7.org/fhir/uv/bulkdata/STU1.0.1/) interaction extracts large quantities of data across patients from a FHIR resource server. Typical uses for bulk FHIR include identifying study cohorts, population health, or transferring data from one EHR to another.

In order to simplify the FHIR bulk data interaction for clients and to not overwhelm a FHIR server with bulk data requests, the InterSystems *Bulk FHIR Coordinator*(BFC) mediates the interaction between a *bulk data client* and a *FHIR resource* *server endpoint* for bulk data requests. The Bulk FHIR Coordinator can facilitate bulk FHIR export for FHIR resource servers that *do not natively support the bulk data interaction*.

When the Bulk FHIR Coordinator requests and receives FHIR resources from a FHIR endpoint on behalf of a client, it is called an *export*.

The diagram below illustrates how the Bulk FHIR Coordinator mediates the interaction between a client and FHIR endpoints.

> **Diagram:** IRIS for · UCR · Health · FHIR · FHIR · Endpoint · Endpoint · FHIR · FHIR · FHIR · FHIR · Requests · Responses · Requests · Responses · Export Request: · Patient · Group · FHIR · Bulk · Requests · System · Bulk FHIR · Other · Data · FHIR · Coordinator · Endpoint · Client · Response: · FHIR · Responses · Status · File Endpoint · Exported · Output File Request · File · ndjson · Server · Endpoint · FHIR resources as ndjson

You can interact with the Bulk FHIR Coordinator either by using the BFC *home page* or through a bulk data *REST client*:

- On the BFC [home page](#HXFHIRBulk_config_page), you can enter a set of configurations. Each bulk FHIR configuration identifies a FHIR resource server endpoint, and defines the authorization type, file location, and other parameters to be used in the bulk data interaction. The FHIR endpoint may be InterSystems IRIS for Health, InterSystems Health Connect, HealthShare Unified Care Record, or *any other system* that supports returning all resources and, for patient and group exports, supports the Patient/$everything operation.

  From the home page you can also initiate exports, view export status, download exported files, and view the export logs.

- Using a REST client you can perform each of the requests described in the [FHIR Bulk Data Export specification](https://hl7.org/fhir/uv/bulkdata/STU1.0.1/export/index.html). Each bulk FHIR configuration provides two endpoints:
  - *bulk FHIR endpoint* — supports export, status, and delete requests
  - *file storage endpoint* — supports file download requests

<a id="HXFHIRBulk_config_page"></a>

## 2 The Bulk FHIR Coordinator Home Page

To work with bulk FHIR configurations, navigate to **Home** > **Health** > *foundationNamespace* > **Bulk FHIR Coordinator**:

To work with bulk FHIR configurations, click on the icon for **Bulk FHIR Coordinator** in the left hand navigation area:

> **Figure 1** — image omitted (see PDF page 7)

Each configuration has a name and a unique endpoint.

You can use the **Active** toggle to control whether a configuration is active or inactive; inactive configurations cannot be used to create exports, and will not respond to any requests for exports from any clients.

Use the icons on the **Configurations** > **List** page to perform the following actions:

| Icon | Action | Notes |
| --- | --- | --- |
| New Allows you to create a new configuration either by opening the Edit page or by<br>Configuration importing a JSON file.<br>View Exports Opens the Export view page for the configuration where you can view<br>in-progress and completed bulk FHIR exports or request a new export.<br>Copy Opens the Edit page with an identical configuration, except that the Name and<br>Endpoint have copy appended. Step through the configuration pages using<br>_<br>the Next button and make any necessary adjustments. Click Configure on the<br>Review page to save the new configuration.<br>Edit Opens the Edit page for the configuration. Step through the configuration pages<br>using the Next button and make any necessary adjustments. Click Configure on<br>the Review page to save the changes.<br>Download Creates a JSON-formatted record of your configuration. The name of the file<br>is the same as the name of your configuration, with any special characters<br>replaced by an underscore. To import a JSON-formatted configuration, click<br>the New Configuration button, select Import JSON, and then locate the file using<br>the browse control.<br>Delete Enter the endpoint URL as indicated in the text box to confirm and then click<br>the Delete button. |  |  |

> [!NOTE]
> Which actions appear for each configuration depend on the user’s [roles](#HXFHIRBulk_roles).

<a id="HXFHIRBulk_config"></a>

## 3 Creating or Editing a Bulk FHIR Configuration

The purpose of a bulk FHIR configuration is to enable communication and interactions between the Bulk FHIR Coordinator (BFC) and other involved entities:

1. The client application seeking access to the BFC must be authenticated.
2. The BFC must be configured and authenticated to access the FHIR server, to request and receive data.
3. The BFC must store its output in a known FHIR export storage location.

> [!NOTE]
> In most cases, output takes the form of ndjson files stored in a specified directory; however, you can configure the system to ingest output resources directly into a target FHIR repository. When you choose direct ingestion, you can optionally check the integrity of the output resources and store those that fail the check as ndjson files in a special directory. See “Bulk FHIR Storage Configuration” in [Field Help for Bulk FHIR Coordinator Configuration](#HXFHIRBulk_config_fieldhelp).

> **Diagram:** Client · Application · 1 · Bulk FHIR · Coordinator · 2 · 3 · FHIR Export · FHIR  Server · Storage

The BFC configuration interface is designed to reflect this workflow. The graphic above shows the relationships between the four main entities involved in Bulk FHIR actions, and a Bulk FHIR configuration provides the information necessary for these four entities to communicate with one another.

To create or edit a bulk FHIR configuration:

1. Log in to InterSystems IRIS for Health as a user with administrative privileges.
2. Navigate to **Home** > **Health** > *FoundationNamespace* > **Bulk FHIR Coordinator**
3. To access the configuration editor, do one of the following:
  - To create a new configuration, click **+ New Configuration**. You can choose either **Create from scratch** or **Use a** **template**. If you opt to use a template, choose a template from the **Template** dropdown. When the configuration editor opens, many fields will be completed for you in advance.
  - To edit an existing configuration, locate the desired configuration in the list, and click the pencil icon in the **Actions** column in its row.

The configuration editor opens, displaying tiles representing parts of the bulk FHIR workflow. Clicking the pencil icon in one of these tiles opens a form where you can configure the fields relevant to that part of the workflow.

If you are creating a new configuration, enter a name in the **Bulk FHIR Coordinator Configuration Name** field.

4. One at a time, click on the pencil icon in each tile; fill out the forms using [the field help below](#HXFHIRBulk_config_fieldhelp) for guidance.
5. When you are satisfied with your changes, click **Submit** to save.

<a id="HXFHIRBulk_config_fieldhelp"></a>

### 3.1 Field Help for Bulk FHIR Coordinator Configuration

- [Client Authentication Tile](#HXFHIRBulk_config_fieldhelp_client_auth)
- [Bulk FHIR Coordinator OAuth Configuration Tile](#HXFHIRBulk_config_fieldhelp_oauth)
- [Bulk FHIR Coordinator Configuration Tile](#HXFHIRBulk_config_fieldhelp_bulk)
- [FHIR Server Adapter Configuration](#HXFHIRBulk_config_fieldhelp_server_adapter)
- [Bulk FHIR Storage Configuration](#HXFHIRBulk_config_fieldhelp_storage)

<a id="HXFHIRBulk_config_fieldhelp_client_auth"></a>

#### 3.1.1 The Client Authentication Tile

Specify the mode of authenticating the client to the Bulk FHIR Coordinator:

**Auth Adapter**

This field is required. This defines the type of authentication used to identify a *bulk data client* to the *Bulk FHIR* *Coordinator*. Select either **Basic Authentication** or **OAuth 2.0**. InterSystems IRIS for Health includes a [utility](#HXFHIRBulk_oauth) that will configure an OAuth 2.0 server for you if you do not already have one.

For the **Basic Authentication** adapter, no additional settings are required. If you choose **OAuth 2.0**, the [**Bulk FHIR** **Coordinator OAuth Configuration**](#HXFHIRBulk_config_fieldhelp_oauth) tile appears.

<a id="HXFHIRBulk_config_fieldhelp_oauth"></a>

#### 3.1.2 The Bulk FHIR Coordinator OAuth Configuration Tile

Provide the information needed to authenticate the client to the Bulk FHIR Coordinator using OAuth2.0:

**Request Token Validation Client**

When using an OAuth 2.0 adapter, this field is required. This is a dropdown list showing all OAuth clients configured in the system, grouped by the issuer URL. From the dropdown list, choose the client that will validate request tokens for the Bulk FHIR Coordinator *as an OAuth resource server.*

When a REST client presents a token to the Bulk FHIR Coordinator endpoint, this client validates the token with the OAuth server.

If the desired client does not appear in the dropdown list, you have the following options to define a new client:

- If your OAuth server supports dynamic client registration, you can click **Auto-configure New Client**, which enables creation and registration of a new client. Fill out the **Auto-configure New Client** dialog and click **Save**.
- If your OAuth server does not support dynamic client registration, then you must click **Manually Configure** **New Client**. This launches the **Security Configuration** UI in a new browser tab. When you finish creating the new client, return to the Bulk FHIR tab in your browser, and the new client will appear in the dropdown list.

**Introspect**

  If checked, the **Introspect** checkbox configures the BFC to validate each token with the OAuth server. Check this checkbox only if the OAuth server has an introspection endpoint.

**Clients**

  A table listing OAuth clients approved for performing bulk FHIR exports from this BFC endpoint.

  To add a new authorized client to the table, click **Add Entry** and fill out the **Add Entry** form, then click **Save**. To edit an existing client, click the pencil-shaped edit icon in the Actions column of the desired client and fill out the **Edit Entry** form.

- **Authorized Client Name** is the **Application Name** in the OAuth client configuration.
- **Authentication Method** must be either `client_secret_post` or `private_key_jwt`.

> [!NOTE]
> If the client configurations you enter do not already exist, they will be created when you save this bulk FHIR configuration, as long as your OAuth server supports dynamic client registration.

  Alternatively, you can create these clients manually.

  Alternatively, if you are using the cloud version of InterSystems FHIR you can [create these clients manually](#HXFHIRBulk_oauth_client_config_cloud).

  See [Configuring OAuth Clients for the Bulk FHIR Coordinator](#HXFHIRBulk_config_fieldhelp_oauthclients) for more details about client setup.

<a id="HXFHIRBulk_oauth_client_config_cloud"></a>

**3.1.2.1 Configuring OAuth Clients for the Bulk FHIR Coordinator**

If you are using the cloud version of InterSystems FHIR, when you create a configuration for the Bulk FHIR Coordinator (BFC), the **Configure FHIR Server OAuth** form asks you to specify a **Client Name**. The BFC Coordinator then automatically creates and registers an OAuth client with that name.

If you wish to modify that OAuth client, you can do so on the [OAuth Clients](HXFHIRADM.md#HXFHIRADM_server_auth_oauth_clientconfig) page.

<a id="HXFHIRBulk_config_fieldhelp_bulk"></a>

#### 3.1.3 The Bulk FHIR Coordinator Configuration Tile

Set up the access path to the Bulk FHIR Coordinator and its behavior:

**Endpoint URL**

Enter the URL for this bulk FHIR endpoint. This value is required and must be unique among configurations. It should be a relative value, for example `/bulkFHIR/r4a`. When you save this configuration, a web app will be created using this URL that will serve as the REST endpoint.

**Auto Start**

Check this box if export jobs should start as soon as a request is received. Uncheck if initiating an export requires manual approval before starting. Checked by default.

**Authorized Users**

Optionally you can add a list of non-administrative users who are permitted to perform exports using this configuration. To add a user to this table, click **Add Entry** and fill out the **Add Entry** form. To edit an existing user, click the pencil-shaped edit icon in the **Actions** column of that user.

A user who holds *only* the [%HS_BFC_Exporter](#HXFHIRBulk_roles_exporter) role must be listed as an authorized user in order to perform exports.

> [!NOTE]
> A user who holds only the [%HS_BFC_Exporter](#HXFHIRBulk_roles_exporter) role will not be able to access Bulk FHIR Coordinator home page UI unless they are either provided a direct link to the page, or their startup namespace is configured to be the BFC foundation namespace.

<a id="HXFHIRBulk_config_fieldhelp_server_adapter"></a>

#### 3.1.4 FHIR Server Adapter Configuration

Specify the authentication type that the BFC will use to authenticate itself to the FHIR server:

- [Fetch Adapter Field](#HXFHIRBulk_config_fieldhelp_fetch_adapter)
- [Client Auth Adapter Field](#HXFHIRBulk_config_fieldhelp_auth)
- [Adapter Configuration Section](#HXFHIRBulk_config_fieldhelp_adapter)

<a id="HXFHIRBulk_config_fieldhelp_fetch_adapter"></a>

**3.1.4.1 Fetch Adapter Field**

This field is required. Specifies the type of fetch adapter. The type of fetch adapter you choose determines what sort of interactions your BFC configuration will perform.

This dropdown contains the following options, in addition to any custom fetch adapters you may have created:

**Bulk Access FHIR Endpoint**

This type of adapter connects to any FHIR server that supports the `$export` operation. It uses the `HS.BulkFHIR.Fetch.BulkFHIR.Adapter` class.

**HealthShare UCR ODS**

This type of adapter is specific to United Care Record. System export is not supported for this type of adapter.

If you select this option:

- Group exports must use cohorts defined in the UCR registry. The cohort ID is used to fetch all relevant patients.
- Patient exports from ODS must use the multi-patient FHIR endpoint provided by UCR. This endpoint must be enabled. For details see [The Operational Data Store Production](HEREF.md#HEREF_ods_fhir_interact_search_pop).

**Custom FHIR Endpoint**

  This type of adapter connects to an InterSystems FHIR server or any FHIR server that does not support the Bulk FHIR `$export` operation but does support `$everything`. It uses the `HS.BulkFHIR.Fetch.PureFHIR.Adapter` class.

**Other Custom Options**

  You can also create a custom fetch adapter by coding a subclass of `HS.BulkFHIR.Fetch.BulkFHIR.Adapter` or `HS.BulkFHIR.Fetch.PureFHIR.Adapter`. If you do so, any subclasses you create will appear in this dropdown list as separate choices.

Choosing from this dropdown reveals additional fields:

- The [**Authorization Settings**](#HXFHIRBulk_config_fieldhelp_auth) section with the [**Authorization Type**](#HXFHIRBulk_config_fieldhelp_auth_authtype) field.
- The [**Adapter Configuration**](#HXFHIRBulk_config_fieldhelp_adapter) section, where the fields depend upon the option chosen.
- The **Paginate resource export** field, which appears when you choose **Custom FHIR Endpoint**, imposes pagination on the resource export. Enable only if the target FHIR server’s `$everything` operation supports the `_count` query parameter.

<a id="HXFHIRBulk_config_fieldhelp_auth"></a><a id="HXFHIRBulk_config_fieldhelp_auth_authtype"></a>

**3.1.4.2 The Client Auth Adapter Field**

**Authorization Type**

  This defines the type of authorization used between the BFC and the FHIR endpoint when performing an export as well as what method you will use for authentication. Select **OAuth 2.0**, **Basic Authentication**, **SMART Backend** **Services**, or **X-API Key Credential**. Subsequent **Authorization Settings** fields will be determined by what you choose from this dropdown.

**TLS Configuration**

  Always present. From the dropdown list, choose the InterSystems IRIS SSL/TLS client configuration that describes how to communicate with the FHIR endpoint when using HTTPS.

**Credential**

  Visible when you choose **Basic Authentication** in the **Authorization Type** field. From the dropdown list, choose the HTTP credential used to authenticate the FHIR server to the BFC. If the desired credential does not appear in the list, click **Create New Credential** and fill out the **Create New Credential** form, then click **Save**.

> [!NOTE]
> You can set up credentials in the Management Portal at **Interoperability —> Configure —> Credentials.**

**API Credential ID**

  Visible when you choose **X-API Key Authentication** in the **Authorization Type** field. From the dropdown list, choose the X-API Key credential used to authenticate the FHIR server to the BFC. If the desired credential does not appear in the list, click **Create New Credential** and fill out the **Create New Credential** form, then click **Save**.

> [!NOTE]
> You can set up credentials in the Management Portal at **Interoperability —> Configure —> Credentials.**

**Audience Property**

  Visible only when you choose **OAuth 2.0** in the **Client** dropdown.

  Enter a property name of up to 50 characters in length. The resource server URI will be sent along with the access token request under this property name. If empty, the audience will not be sent along with the token request, in which case the OAuth Server must have a default audience configured for the client.

**Private JWT Authentication Client**

  Visible only when you choose **SMART Backend Services**. Select an existing OAuth client for SMART Backend Service authentication (Private Key JWK) from this dropdown, or create a new one using the **Auto-Configure New** **Client** button or the **Manually Configure New Client** button.

When you choose **OAuth 2.0** in the **Authorization Type** field, the following fields appear, allowing you to provide the information needed to authenticate the BFC to the FHIR server using OAuth 2.0, and to specify the type of access to request from the FHIR server on behalf of the client:

**Client**

This is a dropdown list showing all OAuth clients configured in the system, grouped by the issuer URL. From the dropdown, choose the OAuth client configuration that the BFC will use to authenticate with the FHIR endpoint’s OAuth server when performing an export.

This client configuration will be created automatically when you save this BFC configuration if the FHIR Endpoint’s OAuth server supports discovery and dynamic client registration.

If the desired client does not appear in the dropdown list, you have the following options to define a new client:

- If your OAuth server supports dynamic client registration, you can click **Auto-configure New Client**, which enables creation and registration of a new client. Fill out the **Auto-configure New Client** dialog as follows, then click **Save**:
  - In the **Issuer URL** field, provide a URL for the Issuer.
  - Specify a **Client Name**.
  - Under **Grant Type** select the button for either **Client Credentials** or **Password**.
  - Under **Authentication Type**, select the button for either **Form Encoded Body** or **Private Key JWT ($export**

**spec compliant)**

- If your OAuth server does not support dynamic client registration, then you must click **Manually Configure** **New Client**. This launches the **Security Configuration** UI in a new browser tab. When you finish creating the new client, return to the Bulk FHIR tab in your browser, and the new client will appear in the dropdown list.

  Alternatively, you may create this client configuration manually at **Home**>**System Administration**>**Security**>**OAuth** `2.0`>**Client**>*FHIRServerIssuerEndpoint*>**Client Configurations**.

  Alternatively, if you are using the cloud version of InterSystems FHIR you may create this client configuration manually at **Home**>**System Administration**>**Security**>**OAuth 2.0**>**Client**>*FHIRServerIssuerEndpoint*>**Client Configurations**.

**Grant Type**

  OAuth grant type to use when obtaining an access token from the FHIR endpoint’s OAuth server.

  Choose the radio button for the desired grant type:

- `password` — Resource Owner Password Credentials
- `client_credentials` — Client Credentials

**Fetch Token Scopes**

  A table listing the OAuth scopes to specify when obtaining an access token from the FHIR endpoint’s OAuth server. This applies only when the original request to the BFC did not use an access token. For example, `system\*.read` allows everything.

  To add a scope to the table, click **Add Entry** and fill out the form, then click **Save**. To edit an existing scope, click the pencil-shaped edit icon in the **Actions** column for the desired scope, fill out the form, then click **Save**.

> [!IMPORTANT]
> If **Authorization Type** is `OAuth`, any patient or group export requires a minimum of the `system\patient.read` scope in order to support the `Patient/$everything` operation that is used in the fetch to return both the patient compartment and related resources outside of the patient compartment such as Practitioner. Even if the `_type` parameter filters out Patient resources, the operation still requires the `system\Patient.read` scope, along with scopes for all other resources being retrieved.

**Fetch Token Credential**

  From the dropdown list, choose the interoperability credential to use to authenticate with the FHIR endpoint’s OAuth server if a grant type requires basic authentication credentials. If needed you can add credentials to this dropdown. If the desired credential is not in the list, click **Create New Credential**, fill out the form, then click **Save**.

<a id="HXFHIRBulk_config_fieldhelp_adapter"></a>

**3.1.4.3 The Adapter Configuration Section**

Provide information needed to access and query the FHIR server.

**FHIR Server Endpoint URL**

The full URL of the FHIR endpoint. For example, `https://example.org/fhir/r4`. This field is required.

**Resource Types**

In this multi-select dropdown list, check the boxes for the list of FHIR resource types that should be included by default in an export operation for this configuration. This list can be overridden by a client using the `_type` query parameter in the bulk data request. If this field is left blank, all resource types are included by default.

> [!NOTE]
> Resource types appear in this list only after you have populated the **FHIR Server Endpoint URL** field with a valid endpoint.

**Export Type**

Select which type of exports are allowed:

- *Patient* — the set of FHIR resources pertaining to all patients.
- *Group* — the set of FHIR resources pertaining to all members of the specified Group resource. With the **HealthShare UCR ODS** fetch adapter, a Group resource is understood to be a Unified Care Record cohort.
- *System* — all FHIR resources, whether or not they are associated with a patient. This supports use cases like backing up a server, or exporting terminology data by restricting the resources returned using the `_type` parameter.

> [!NOTE]
> System export is not supported with the **HealthShare UCR ODS** fetch adapter.

**Max Requests Per Second**

  Visible only when you choose **HealthShare UCR ODS** or **Custom FHIR Endpoint** from the **Fetch Adapter** field.

  Maximum number of HTTP(S) requests to make to the FHIR server endpoint each second. This number will be shared across all active export operations for the configuration, and may be used to limit the load imposed by the BFC on the FHIR endpoint. The default value is 10 requests per second.

**HTTP Timeout**

  Timeout value in seconds for each HTTP(S) request to the FHIR endpoint when fetching data. If your export is for a very large population and the endpoint has a large page size, you may wish to extend this timeout if you get timeout errors while fetching. The default value is 180 seconds.

**Worker Jobs**

  The number of background workers assigned to do the processing.

**Registry Webservice Credential ID**

  This field appears only when the value selected in **Fetch Adapter** is **HealthShare UCR ODS**, and it is required in that case.

  From the dropdown list, choose the interoperability credential to use when calling the Hub web service at the Unified Care Record Registry.

  This credential should match the *Username Token Profile* setting in the UCR service registry entry for the Hub web service. You can identify this service registry entry as it will refer to *baseURL*`/services/HS.Hub.HSWS.WebServices.cls`. The service registry entry is typically named HSREGISTRY. A typical value of the *Username Token Profile* setting in the HSREGISTRY service registry entry is `HS_Services`.

  The username and password in the credential will be used when invoking the Hub web service at runtime.

  If the desired credential is not in the list, click **Create New Credential**, fill out the form, then click **Save**.

**Registry Web Service Endpoint URL**

  This field appears only when the value selected in **Fetch Adapter** is **HealthShare UCR ODS**, and it is required in that case.

  The Hub web service URL at the Unified Care Record Registry. Typically:

  ```
  https://UCRHost:Port/csp/healthshare/registryNamespace/services/HS.Hub.HSWS.WebServices.cls
  ```

**Fetch Count**

  Visible only when you choose **HealthShare UCR ODS** from the **Fetch Adapter** field.

  The value of the *_count* parameter to add to search and `$everything` requests. Setting this value over the default for the FHIR Server can speed up performance by reducing paging.

> [!NOTE]
> FHIR Servers may have a limit lower than the selected value for how many results will be returned per page and some FHIR Servers may not support *_count* for all request types.

**Working Directory**

  Directory where temporary files are stored before they are passed to the storage file adapter.

**Flush Interval (mins)**

  The flush interval in minutes. When the interval is reached, the open ndjson file in the export is saved and a new ndjson file is started. Defaults to 60 minutes.

<a id="HXFHIRBulk_config_fieldhelp_storage"></a>

#### 3.1.5 Bulk FHIR Storage Configuration

Specify the location of the downloaded content, how long it is retained, and how to access it.

**Storage Adapter**

Choosing a storage adapter from this list reveals additional fields, grouped in the **Adapter Configuration** section. To enable direct ingestion of exported resources directly into the target FHIR repository, choose **FHIR Repository**.

**File URL**

Relative URL path for the web application that serves bulk export files (for example, `/file` or `/bulkfhir/file`). Different configurations in the same namespace may use the same URL.

This URL varies depending on your web server configuration: if you employ a single web server for multiple InterSystems IRIS for Health instances, include the instance prefix.

**Directory**

Visible only when you choose **Output File Server** in the **Storage Adapter** field.

Storage location for ndjson files that contain the exported FHIR resources. If not specified, defaults to *installDir*`/mgr/Temp/BulkFHIR/`*namespace*`/`. This directory will contain numbered subdirectories for each session. Each session subdirectory will contain resource group directories and files. Distinct directories must be used between namespaces due to the potential for collisions in session identifiers.

**Failed Files Directory**

Visible only when you choose **FHIR Repository** in the **Storage Adapter** field.

The storage location of ndjson files, which defaults to the instance `mgr/Temp/BulkFHIR/$namespace/failed/` and will contain session directories. To avoid collisons in session identifiers, distinct directories must be used between namespaces. Files that fail integrity checks will be stored here as `session_error_resourctype.ndjson`, and only one per resource type.

**Maximum File Size**

Visible only when you choose **Output File Server** in the **Storage Adapter** field.

The maximum size of each ndjson file in MB. When this limit is reached, the open ndjson file in the export is saved and a new file is started. Defaults to 1000 MB.

**Ingesting FHIR Server Endpoint**

Visible only when you choose **FHIR Repository** in the **Storage Adapter** field. From the dropdown list, choose the FHIR repository into which bulk data will be ingested.

If the desired FHIR repository is not in the list, you can [configure a new FHIR server](HXFHIRINS.md#HXFHIRINS_server_install_new).

**Expire After (mins)**

The time in minutes after which stored ndjson files expire. Defaults to 1440 minutes (one day). Any ndjson files that have expired are deleted by the `Bulk FHIR expiration task` that runs hourly by default.

**Integrity Check**

This field appears only when you choose **FHIR Repository** from the **Storage Adapter** field on the **Bulk FHIR Storage** **Configuration**  tile.

Check this box to perform integrity tests on exported resources. Resources that pass the tests will be ingested directly into the destination database. Resources that fail will be stored as ndjson files in the Failed Files directory.

Integrity checking ensures that any references in any object actually exist on the server or in the inbound set. For example, if integrity checking is in use and a resource contains an Encounter reference like `Encounter.subject.reference='urn:uuid:<patient_ID>'`, a Patient must exist with that patient ID or the referenced Encounter would be dropped along with all other items that reference the Encounter.

<a id="HXFHIRBulk_config_fieldhelp_ingest"></a>

### 3.2 Configuring the BFC for Direct Ingestion of Exported Resources

You can set up the Bulk FHIR Coordinator to integrate exported resources directly into the destination database rather than store them as ndjson files. This eliminates the need for the client to gather and integrate these resources. Optionally, the BFC can perform integrity checks on the resources. In this case, resources that pass the tests are automatically ingested, while those that fail are placed in the Failed Resources directory as ndjson files. The client can then integrate these resources in the usual way, at the discretion of the user.

To configure the BFC for direct ingestion of exported resources, set these fields on the **Bulk FHIR Storage Configuration** tile:

- From the dropdown in the **Storage Adapter** field, choose **FHIR Repository**.
- Optionally, to instruct the BFC to execute integrity tests on the exported resources, check the **Integrity Check** checkbox.
- The **Failed Files Directory** field specifies where files that fail the integrity check will be stored. It defaults to `mgr/Temp/BulkFHIR/$namespace/failed/`. If desired, you can choose a different directory.

> [!IMPORTANT]
> Since the FHIR standard does not require logical IDs to be globally unique, the Bulk FHIR Coordinator maps upstream logical IDs to a locally unique logical ID within the FHIR server. This is a safety mechanism, designed to prevent overwriting of data in the target FHIR repository: We cannot guarantee that IDs from one system will not conflict with IDs from another system that may have been used previously, so the BFC generates new IDs to prevent conflicts.

  The original logical ID is stored in the resource.meta.tag collection, in the following format:

  `{"system":value_of_config_registry_entry, "code":original_resource_ID}`

  For example: `{"system":"urn:uuid:1234567a-b8cc-90d1-ee23-4567890f12g3","code":"456"}`

  Users can query the resource table, looking for the tag code value of the original ID.

<a id="HXFHIRBulk_config_fieldhelp_oauthclients"></a>

### 3.3 Configuring OAuth Clients for the Bulk FHIR Coordinator

Your OAuth server should have a set of *OAuth client descriptions* defined that match the *OAuth client configurations* in **Home** > **System Administration** > **Security** > **OAuth 2.0** > **Client** > *issuerEndpoint*> **Client Configurations**.

Each OAuth client configuration has an **Application Name** (indicated on the **General** tab).

> **Figure 2** — image omitted (see PDF page 19)

Each OAuth client configuration also has a **Client ID** and **Client Secret** (indicated on the **Client Credentials** tab).

> **Figure 3** — image omitted (see PDF page 19)

When a bulk data REST client sends a request to the BFC endpoint, the access token that it presents includes a `client_id` and `client_secret`. The access token’s `client_id` is validated against the **Client ID**s of the OAuth client configurations listed in the **Clients** field of the BFC configuration, and the `client_secret` in the access token is validated against the **Client Secret** in the OAuth client configuration.

<a id="HXFHIRBulk_config_json"></a>

## 4 Importing a Bulk FHIR Configuration using JSON

To import a configuration, click the **New Configuration** button, select **Import JSON**, and then locate the file using the browse control.

Specifics of the JSON specification for bulk FHIR configuration are shown pretty-printed below by section:

- A simple property that you wish to leave blank may simply be excluded.
- Square brackets in the JSON indicate that a comma-separated list of values may be entered.
- Text colors in the JSON fragments indicate:
  - Green text indicates that a string value in quotes is expected.
  - Red text indicates that a numeric value is expected.
  - Orange text indicates that a boolean value of `true` or `false` is expected.

Sample JSON is shown below for the following pages:

- [Configuration Settings page](#HXFHIRBulk_config_json_config_settings)
- [Authorization Types Page](#HXFHIRBulk_config_json_auth_types)
- [Fetch page](#HXFHIRBulk_config_json_fetch)
- [Storage Location page](#HXFHIRBulk_config_json_storage)

<a id="HXFHIRBulk_config_json_config_settings"></a>

### 4.1 Sample JSON for the Configuration Settings Page

> **Figure 4** — image omitted (see PDF page 21)

<a id="HXFHIRBulk_config_json_auth_types"></a>

### 4.2 Sample JSON for the Authorization Types Page

- [Basic auth adapter sample JSON](#HXFHIRBulk_config_json_auth_types_basic)
- [OAuth adapter sample JSON](#HXFHIRBulk_config_json_auth_types_oauth)

<a id="HXFHIRBulk_config_json_auth_types_basic"></a>

#### 4.2.1 Basic Auth Adapter

<a id="HXFHIRBulk_config_json_auth_types_oauth"></a>

#### 4.2.2 OAuth Adapter

> **Figure 5** — image omitted (see PDF page 22)

<a id="HXFHIRBulk_config_json_fetch"></a>

### 4.3 Sample JSON for the Fetch Page

- [ODS fetch adapter sample JSON](#HXFHIRBulk_config_json_fetch_ods)
- [Pure FHIR Fetch adapter sample JSON](#HXFHIRBulk_config_json_fetch_pure_fhir)
- [Fetch Authorization Settings](#HXFHIRBulk_config_json_fetch_auth)

<a id="HXFHIRBulk_config_json_fetch_ods"></a>

#### 4.3.1 ODS Fetch Adapter

> **Figure 6** — image omitted (see PDF page 22)

See [Fetch Authorization Settings](#HXFHIRBulk_config_json_fetch_auth) for the closing portion of the property `"fetch_config": {`

<a id="HXFHIRBulk_config_json_fetch_pure_fhir"></a>

#### 4.3.2 Pure FHIR Fetch Adapter

> **Figure 7** — image omitted (see PDF page 22)

See [Fetch Authorization Settings](#HXFHIRBulk_config_json_fetch_auth) for the closing portion of the property `"fetch_config": {`

<a id="HXFHIRBulk_config_json_fetch_auth"></a>

#### 4.3.3 Fetch Authorization Settings

- [HTTP fetch authorization sample JSON](#HXFHIRBulk_config_json_fetch_auth_http)
- [X-API fetch authorization sample JSON](#HXFHIRBulk_config_json_fetch_auth_xapi)
- [OAuth fetch authorization sample JSON](#HXFHIRBulk_config_json_fetch_auth_oauth)

<a id="HXFHIRBulk_config_json_fetch_auth_http"></a>

**4.3.3.1 HTTP Fetch Authorization**

The JSON fragment below is the closing portion of the property `"fetch_config": {`

<a id="HXFHIRBulk_config_json_fetch_auth_xapi"></a>

**4.3.3.2 X-API Fetch Authorization**

The JSON fragment below is the closing portion of the property `"fetch_config": {`

<a id="HXFHIRBulk_config_json_fetch_auth_oauth"></a>

**4.3.3.3 OAuth Fetch Authorization**

The JSON fragment below is the closing portion of the property `"fetch_config": {`

> **Figure 8** — image omitted (see PDF page 23)

<a id="HXFHIRBulk_config_json_storage"></a>

### 4.4 Sample JSON for the Storage Location Page

> **Figure 9** — image omitted (see PDF page 23)

<a id="HXFHIRBulk_export"></a>

## 5 Performing an Export from the Bulk FHIR Home Page

When the Bulk FHIR Coordinator requests a set of FHIR resources from a FHIR endpoint on behalf of a client it is called an *export*.

This section describes how to:

- [Access the Export page](#HXFHIRBulk_export_access)
- [Initiate an export and check on its status](#HXFHIRBulk_export_initiate)
- [Download the ndjson for a completed export](#HXFHIRBulk_export_download)
- [View the export logs](#HXFHIRBulk_export_logs)

<a id="HXFHIRBulk_export_access"></a>

### 5.1 Accessing the Export Page

To initiate or inspect a bulk FHIR export:

1. Log in to InterSystems IRIS for Health as a user with [appropriate privileges](#HXFHIRBulk_roles).
2. Navigate to **Home** > **Health** > *foundationNamespace* > **Bulk FHIR Coordinator**.
3. Navigate to the **Exports** page either by:
  - Clicking the **Exports** link to open the **Exports** > **List** page to view all exports.
  - Clicking   to open the **Exports** > **View** page to view the exports for a particular configuration.

> **Figure 10** — image omitted (see PDF page 26)

On the **Exports** page, you can view the status of exports that are in progress, scheduled, and completed. You can also take the following actions:

| Icon | Action | Notes |
| --- | --- | --- |
| New Export Initiate a new export.<br>Request<br>Pause Pause an export that is in progress or scheduled.<br>Resume Resume an export that was previously paused.<br>Cancel Cancel an export that is in progress.<br>View Logs View the logs for an export that is in progress or that is completed. Opens the<br>Logs > List page where you can filter and view the export logs.<br>Copy Create a new export using the information from a completed export.<br>Download Opens the Exports > Exported Files page where you can search for and download<br>the ndjson files for specific resources by type, and also download export errors.<br>Delete Delete a scheduled export. |  |  |

> [!NOTE]
> Which actions appear depend on the user’s [roles](#HXFHIRBulk_roles).

<a id="HXFHIRBulk_export_initiate"></a>

### 5.2 Initiating an Export Request

You can initiate an immediate export or schedule an export to run weekly or daily.

1. From the **Exports** [page](#HXFHIRBulk_export), click **New Export Request** to initiate an export.
2. Select a BFC **Configuration** from the drop down list.
3. Click **Next**.
4. Select the type of **Export** from among the available choices which may include **System**, **Group**, and **Patient**.
5. If you selected a group export, enter the **Group ID**.

  For Unified Care Record ODS, the group ID would be a cohort name.

6. Optionally enter a date in the **Since** field in the format YYYY-MM-DD, or select a date using the date chooser. You may also enter a time by clicking **Add Time** and then entering a time.
7. Decide whether to run the export immediately or to set it for daily or weekly execution by choosing a frequency one of the **Schedule Frequency** radio buttons.
  - If you wish to run the export immediately, choose **No Schedule**.
  - If you wish to run the export weekly, choose **Weekly**, then choose a day and time for execution. For example, you could run an export every Thursday at 2:13 PM.
  - If you wish to run the export every day, choose **Daily** and then specify a time for execution. For example, you could run an export every day at 2:13 PM.
8. Completed exports will appear as a row in the **In Progress** table on the **Exports** [page](#HXFHIRBulk_export). You may Pause/Resume or Cancel the export when it is in progress. You may also [view the logs](#HXFHIRBulk_export_logs) to determine how the export is progressing.

<a id="HXFHIRBulk_export_download"></a>

### 5.3 Downloading the ndjson for a Completed Export

Once the requested resources have been extracted, you can download them from the configured destination directory for inclusion in your target database or for other use and processing.

> [!NOTE]
> When using the **FHIR Repository** storage adapter, users do not need to manually download the ndjson exports. All successfully exported resources will be stored within the chosen FHIR server. If integrity checking is in use, resources that failed direct ingestion to the FHIR repository are stored in the directory configured in the **Failed** **Files Directory** field. Users can download the failed exports from that directory.

1. From the **Exports** [page](#HXFHIRBulk_export), in the **Completed Exports** pane, optionally enter a filter value and click **Apply** to filter the list of completed exports.
2. In the desired row of the **Completed Exports** table, click   to view a list of available files for that export. The exported files are segregated by resource type.

> [!NOTE]
> Binary files such as X-Rays and other imaging files associated with a Patient resource can be referenced using DocumentReference resources.

3. To pare down the list of files, optionally enter a **Search** term.
4. To download an ndjson file click  .

<a id="HXFHIRBulk_export_logs"></a>

### 5.4 Viewing the Export Logs

The export logs provide detailed information for various event types in several different components of the bulk FHIR workflow:

| Component | Event Type | Details |
| --- | --- | --- |
| BFC session action actions: created, start, pause, resume, complete, failure (reason,<br>_<br>stack)<br>BFC flush reasons: size, interval, finalize session<br>_<br>fetch rest request path, rate limit time, http response time, http status (reason,<br>_ _ _ _ _ _<br>stack)<br>storage flush reasons: size, interval, finalize session<br>_<br>storage file access client, file<br>_ |  |  |

To view the exports logs for a session

1. From the **Exports** [page](#HXFHIRBulk_export), click   in the row for an **In Progress** or **Completed** session. Alternatively, click **Logs** to view the logs for all sessions.
2. Optionally enter filter values and click **Apply** to pare down the list of logs.
3. Click   to view a particular log file.

<a id="HXFHIRBulk_export_rest"></a>

## 6 Performing a Bulk FHIR Export from a REST Client

When the Bulk FHIR Coordinator requests a set of FHIR resources from a FHIR endpoint on behalf of a client it is called an *export*.

This section describes how to:

- [Initiate a REST export](#HXFHIRBulk_export_rest_initiate)
- [Check the status of an export that is in progress](#HXFHIRBulk_export_rest_status)
- [Download the ndjson for a completed export](#HXFHIRBulk_export_rest_download)
- [Cancelling an export](#HXFHIRBulk_export_rest_delete)

> [!NOTE]
> In some cases—for example, if a proxy server is employed—the public-facing URL to which a REST client directs its Bulk FHIR requests may differ from the URL at which the BFC is hosted.

  In such cases, the BFC’s rest handler determines the client-visible base URL from the content of a request object’s FORWARDED or X-FORWARDED HTTP headers. This logic is implemented by the GetBaseURL() class method of the `HS.FHIRServer.Util.BaseURL` class. The BFC constructs download links for exports using the GetURLforLink() class method of the `HS.BulkFHIR.Util.BaseURL` class. This method assumes that download links can use the same client-visible base URL as the URL at which status and `$export` requests are received.

  If you must construct client-visible URLs according to different logic in either of these contexts, define a custom `GetBaseURL()` or `GetURLforLink()` class method in the `HS.Local.BulkFHIR.Util.BaseURL` class. Methods defined in this class will override the originals.

<a id="HXFHIRBulk_export_rest_initiate"></a>

### 6.1 Initiating an Export Request from a REST Client

To initiate a bulk FHIR export from a REST client, send a GET or POST request to your BFC endpoint indicating the desired operation, for example:

- System — `[GET|POST] https://`*bfcEndpoint*`/$export`
- Patient — `[GET|POST] https://`*bfcEndpoint*`/Patient/$export`
- Group — `[GET|POST] https://`*bfcEndpoint*`/Group/`*groupID*`/$export`

Typically, you would use `GET` for simpler requests, where it is reasonable to include all desired parameters in the query URL.

For more complex queries in which the parameters would be too cumbersome or impossible to enter in the URL, you can use `POST` and include some or all of the parameters in the JSON body. Parameters in the URL will supersede conflicting parameters in the json body.

> [!IMPORTANT]
> If you include an `Accept` header, set it to `application/fhir+json`. If you do not include this header, the default is `application/fhir+json`.

If this BFC configuration uses the OAuth **Auth Adapter**, obtain an access token by specifying:

- The OAuth server’s access token endpoint:

  ```
  issuerEndpoint/token
  ```

  and audience if required:

  ```
  ?aud=https://bfcEndpoint
  ```

- The client id and client secret for one of the OAuth **Clients** listed on the **Bulk FHIR Coordinator OAuth Configuration** tile in  [your BFC configuration](#HXFHIRBulk_config).
- A grant type that is supported by the OAuth client. (In InterSystems IRIS, this would be one of the **Required Grant** **Types** selected on the **General** tab of your OAuth client configuration.)
- A scope, where the minimum required scope is `system/Patient.rs`. A scope of `system/*.rs` allows everything.

An example patient export using OAuth is shown below:

> **Figure 11** — image omitted (see PDF page 30)

The following optional parameters are supported with `$export`:

`_outputFormat`

The BFC exports Newline Delimited JSON (ndjson) files.

The value `application/fhir+ndjson` and the abbreviated values `application/ndjson` and `ndjson` are accepted.

`_since`

Resources will be included in the response if their state has changed after the indicated time in “FHIR Instant” format:

YYYY-MM-DDThh:mm:ss.sss+zz:zz

`_type`

Comma-delimited list of FHIR resource types to include in the export. Defaults to all resource types supported by the fetch adapter as configured in [your BFC configuration](#HXFHIRBulk_config).

<a id="HXFHIRBulk_export_rest_status"></a>

### 6.2 Checking the Status of an Export from a REST Client

The response header to your initial GET request will include a CONTENT-LOCATION key that indicates a URL of the form:

```
bfcEndpoint/status/sessionNumber
```

Periodically send GET requests to the CONTENT-LOCATION URL to obtain the status of your bulk FHIR export session.

The following status responses may be returned:

**202 Accepted**

- The BFC is processing the export.
- The response header will include an X-PROGESS key with the value `in-progress`.

**200 OK**

- The export is complete, and files are ready for download.
- The response header will include an EXPIRES key indicating how long the ndjson files will be kept on the BFC file server.
- The response body will contain file URLs for ndjson files stored on the BFC file server. For each resource type returned, there will be one or more files:

> **Figure 12** — image omitted (see PDF page 31)

**404 File Not Found**

- The export you are trying to work with does not exist in the server. This could happen, for example, if you try to delete an export that has already been deleted.

**500 Internal Server Error**

- An error occurred on the BFC.

<a id="HXFHIRBulk_export_rest_download"></a>

### 6.3 Downloading the ndjson for a Completed Export

Once you receive a `Status: 200 OK` in the response header, your files are ready to download from the BFC file server. To retrieve the files, send a GET request to each file URL.

> [!NOTE]
> When using the **FHIR Repository** storage adapter, users do not need to manually download the ndjson exports. All successfully exported resources will be stored within the chosen FHIR server. If integrity checking is in use, resources that failed direct ingestion to the FHIR repository are stored in the directory configured in the **Failed** **Files Directory** field. Users can download the failed exports from that directory.

If this BFC configuration uses the OAuth **Auth Adapter**, obtain a new access token by specifying:

- The **Grant Type** identified on the **Fetch** tab of your BFC configuration.
- The OAuth server’s access token endpoint:

  ```
  issuerEndpoint/token
  ```

  and audience if required:

  ```
  ?aud=https://bfcFileEndpoint
  ```

- The client id and client secret for one of the OAuth **Clients** listed on the **Bulk FHIR Coordinator OAuth Configuration** tile in [your BFC configuration](#HXFHIRBulk_config).
- A scope, typically `user/*.rs` for file download.

An example is shown below:

> **Figure 13** — image omitted (see PDF page 32)

<a id="HXFHIRBulk_export_rest_delete"></a>

### 6.4 Cancelling an Export

To cancel an export that is in progress, send a DELETE request to the [CONTENT-LOCATION URL](#HXFHIRBulk_export_rest_status). The BFC will return an HTTP status code of “202 Accepted” if the delete is successful. Other status codes indicate an error.

You can also delete a completed export. Doing so cleans up stored ndjson files and marks the export as deleted.

In both cases, the export is still noted in the log, as is its cancellation. If you make a status inquiry about the export, the response will indicate that it existed but was deleted or canceled.

Attempting to delete an export that has already been deleted will result in a 404 error, and the `OperationOutcome` resource in the content body will indicate deletion.

<a id="HXFHIRBulk_roles"></a>

## 7 Bulk FHIR Roles and Resources

The Bulk FHIR Coordinator employs role-based access:

- [Bulk FHIR roles](#HXFHIRBulk_roles_roles)
- [Bulk FHIR resources and privileges](#HXFHIRBulk_roles_resources)

<a id="HXFHIRBulk_roles_roles"></a>

### 7.1 Bulk FHIR Roles

<a id="HXFHIRBulk_roles_exporter"></a>

The Bulk FHIR Coordinator offers the following user roles:

**%HS_BFC_Exporter**

The %HS_BFC_Exporter role has the following permissions:

- View and perform Patient or Group exports on configurations where the user is listed as an authorized user.
- Pause, stop, resume, or cancel those exports, and view and download logs for those exports.

  A user with *only* this role cannot access the Bulk FHIR Coordinator home page through the Management Portal menu. If you assign this role to a user, either make the BFC foundation namespace the user’s startup namespace, or provide the user a direct link to the BFC home page in the portal.

<a id="HXFHIRBulk_roles_export_manage"></a>

  When combined with the [%HS_BFC_Export_Manage](#HXFHIRBulk_roles_export_manage) role, this user can initiate Patient or Group exports on *all* configurations, and view and download logs for exports that the user initiates. They can also access the home page in the portal.

**%HS_BFC_Export_Manage**

  The %HS_BFC_Export_Manage role has the following permissions:

<a id="HXFHIRBulk_roles_administrator"></a>

- View all configurations and all exports.
- Cannot create configurations, initiate exports, or view export logs.

  Can be combined with [%HS_BFC_Exporter](#HXFHIRBulk_roles_exporter) to expand privileges.

**%HS_BFC_Administrator**

  The %HS_BFC_Administrator role has the following permissions:

- View, create, edit, copy, and delete all configurations.
- Perform *system* exports on any configuration that supports them.
- View, pause, stop, resume, cancel, and view or download logs for *all* exports.
- Download exports that the user initiates.

  When combined with [%HS_BFC_Download_Manage](#HXFHIRBulk_roles_download_manage), can download files from all exports.

<a id="HXFHIRBulk_roles_download_manage"></a>

**%HS_BFC_Download_Manage**

  The %HS_BFC_Download_Manage role has the following permissions:

- Download files from all exports.

  Use to expand the privileges of [%HS_BFC_Administrator](#HXFHIRBulk_roles_administrator).

Navigate to **Home** > **Security** > **Roles** to view the resources and privileges associated with these roles.

<a id="HXFHIRBulk_roles_resources"></a>

### 7.2 Bulk FHIR Resources and Privileges

Actions within the Bulk FHIR Coordinator are associated with the following privileges:

| Resource | Privileges |
| --- | --- |
| %HS BFC Configuration • W — create, edit or delete configurations<br>_ _<br>• R — view configurations<br>%HS BFC Download Manage • U — download files created by exports which were started by any<br>_ _ _<br>user<br>%HS BFC Export Download • U — download files created by exports which were started by the<br>_ _ _<br>current user only<br>%HS BFC Export Group • U — start a group export<br>_ _ _<br>%HS BFC Export Log • R — view logs for exports which were started by the current user<br>_ _ _<br>%HS BFC Export Manage • U — view, pause, stop, and resume exports in progress which were<br>_ _ _<br>started by any user<br>%HS BFC Export Patient • U — start a patient export<br>_ _ _<br>%HS BFC Export Status • R — view exports started by the current user<br>_ _ _<br>• W — pause or cancel exports started by the current user<br>%HS BFC Export System • U — start a system export<br>_ _ _<br>%HS BFC Log Manage • U — view logs for exports which were started by any user<br>_ _ _ |  |

You can also find a description of these resources and privileges by navigating to **Home** > **Security** > **Resources**.

<a id="HXFHIRBulk_oauth"></a>

## 8 Creating an OAuth 2.0 Server for the Bulk FHIR Coordinator

If you wish to use OAuth 2.0 for authentication between bulk FHIR REST clients and the Bulk FHIR Coordinator and you do not already have an OAuth 2.0 server, InterSystems IRIS for Health includes a utility that will create an OAuth 2.0 server on your local instance specifically to support [SMART Backend Services Authorization](https://build.fhir.org/ig/HL7/bulk-data/authorization.html) for Bulk FHIR Coordinator endpoints. This OAuth server is configured to support dynamic client registration.

Several prerequisites must be met before you can successfully run this utility:

1. Your web server is configured for SSL/TLS.
2. You have created an SSL/TLS configuration for your instance.
3. In the **Configure Secure Communication** dialog in the Installer Wizard, you have created and activated a secure communication configuration.
4. After configuring secure communications in the Installer Wizard, you have configured and activated a Foundation namespace where you will create your bulk FHIR configurations.

The OAuth 2.0 server utility consists of two methods in the class `HS.BulkFHIR.OAuth2Installer`. Call these methods from your Foundation namespace.

**SetupOAuthServer()**

Configures an IRIS OAuth 2.0 authorization server in the local IRIS instance for bulk FHIR *and* creates a service registry entry that points to the OAuth server issuer endpoint. This method depends on class parameters `OAuthSSLConfigName` and `OAuthIssuerServiceName` for the values of those two items.

Arguments:

- `pForceDelete`

  0 = abort and return fail if an existing OAuth server is found (default)

  1 = delete existing OAuth server and its clients before re-creating

- `pVerbose`

  0 = do not display method outcome text

  1 = display method outcome text (default)

**SetupServiceEntry()**

  Creates a service registry entry in the current namespace that points to the issuer endpoint for the OAuth server in the current IRIS instance. This method depends on class parameters `OAuthSSLConfigName` and `OAuthIssuerServiceName` for the values of those two items.

  This method is only necessary if your OAuth server is already set up as desired and the you want to create a bulk FHIR configuration in a second Foundation namespace.

  Arguments:

- `pVerbose`:

  0 = do not display method outcome text

  1 = display method outcome text (default)

> [!NOTE]
> Setup of the OAuth 2.0 client configuration can be done automatically, when you create and save your [bulk FHIR configuration](#HXFHIRBulk_config).

<a id="HXFHIRBulk_checklist"></a>

## 9 Bulk FHIR Setup Checklist

Configuring bulk FHIR interactions requires a lot of moving parts in different locations. The checklist below serves as away to insure that all of the required configuration has occurred so that your bulk FHIR interactions succeed:

- [FHIR Resource Server Setup Checklist](#HXFHIRBulk_checklist_resource)
- [Bulk FHIR Coordinator Setup Checklist](#HXFHIRBulk_checklist_BFC)
- [REST Client Setup Checklist](#HXFHIRBulk_checklist_REST)

<a id="HXFHIRBulk_checklist_resource"></a>

### 9.1 FHIR Resource Server Setup Checklist

- For each FHIR resource server, obtain the endpoint URL.
- Obtain the SSL/TLS configuration information.
- If using the OAuth fetch adapter, obtain the FHIR endpoint’s OAuth server endpoint URL. Determine the accepted grant types.
- If using the ODS fetch adapter, obtain the Unified Care Record Registry web service endpoint and SSL/TLS configuration information.
- If the FHIR endpoint imposes a limit on the number of resources that can be returned in a given search, consider increasing this limit in order to prevent search errors. For InterSystems IRIS for Health, when a FHIR server is created, the [Max Search Results](HXFHIRINS.md#HXFHIRINS_server_install_configure) setting defaults to 1000. To increase this number, go to **Home** > **Health** > **FHIR Configuration** > **Server Configuration** > *endpoint* > **Configuration** > **Max Search Results**. The recommended value depends on the contents of the FHIR server, but a value of 3000 should suffice.

<a id="HXFHIRBulk_checklist_BFC"></a>

### 9.2 Bulk FHIR Coordinator Setup Checklist

Before creating your BFC configurations, make sure that the prerequisites are in place:

- [Create SSL/TLS Configurations](#HXFHIRBulk_checklist_BFC_ssl)
- [Create Interoperability Credentials](#HXFHIRBulk_checklist_BFC_credentials)
- [Set Up OAuth](#HXFHIRBulk_checklist_BFC_oauth)
- [Set Up Users](#HXFHIRBulk_checklist_users)
- [Set Up Storage Locations](#HXFHIRBulk_checklist_BFC_storage)

<a id="HXFHIRBulk_checklist_BFC_ssl"></a>

#### 9.2.1 Create SSL/TLS Configurations

- Create an SSL/TLS configuration for communicating with each FHIR Resource Server and OAuth server.
- If using the ODS fetch adapter, create an SSL/TLS configuration for communicating with Unified Care Record Registry web service.

<a id="HXFHIRBulk_checklist_BFC_credentials"></a>

#### 9.2.2 Create Interoperability Credentials

- If using the HTTP fetch adapter, create a credential to authenticate with the FHIR endpoint.
- If using the X-API Key fetch adapter, create a credential to authenticate with the FHIR endpoint where the password in the credential is the API key.
- If using the OAuth fetch adapter, and the FHIR endpoint’s grant type requires basic authentication credentials, create a credential for the fetch token.

<a id="HXFHIRBulk_checklist_BFC_oauth"></a>

#### 9.2.3 Set Up OAuth

If you use OAuth 2.0 as your BFC auth adapter or your FHIR endpoint requires OAuth 2.0 for fetch, you will have to properly set up OAuth, which may include creating an OAuth server for the BFC, server descriptions for FHIR endpoints that require OAuth, and various client configurations.

**Create or Identify an OAuth Server**

If you use OAuth as your BFC **Auth Adapter**, you will need to provide the URL of the OAuth server for the Bulk FHIR Coordinator that supports [SMART Backend Services Authorization](https://build.fhir.org/ig/HL7/bulk-data/authorization.html). If you do not already have an OAuth server, you can use an InterSystems IRIS for Health [utility](#HXFHIRBulk_oauth) to create one.

**Create an OAuth Client for the BFC as an OAuth Resource Server**

If you use OAuth as your BFC **Auth Adapter**, you will need an OAuth client configuration for the BFC as an *OAuth* *resource server* against your OAuth server issuer endpoint. Note the **Application Name**.

This OAuth client configuration will be created automatically when you save your BFC configuration if your OAuth server supports dynamic client registration.

**Create OAuth Clients for Exports**

If you use OAuth as your BFC **Auth Adapter**, you will need OAuth client configurations against your OAuth server issuer endpoint for use by bulk FHIR REST clients. Note the **Application Name** and **Client ID** of each client.

These OAuth client configurations will be created automatically when you save your BFC configuration if they are listed in the **Clients** field and your OAuth server supports dynamic client registration. Alternatively, they may be created manually.

**Create Server Descriptions and OAuth Clients for FHIR Endpoints**

For each FHIR endpoint with an **Authorization Type** of OAuth, create a server description on the BFC instance by using discovery against the FHIR endpoint’s OAuth server. Create an OAuth client configuration for the BFC against each FHIR endpoint’s OAuth server issuer endpoint using dynamic client registration or by manually entering the client ID and client secret.

Both the server description and the BFC client configuration for the FHIR endpoint’s OAuth server will be created automatically when you save your BFC configuration if the FHIR endpoint’s OAuth server supports discovery and dynamic client registration.

<a id="HXFHIRBulk_checklist_users"></a>

#### 9.2.4 Set Up Users

- Create an administrative user with the [%HS_BFC_Administrator role](#HXFHIRBulk_roles_administrator).

<a id="HXFHIRBulk_checklist_BFC_storage"></a>

#### 9.2.5 Set Up Storage Locations

- Identify a temporary working directory for your exports.
- Identify a storage directory with sufficient space for the ndjson files that will be produced by the exports.
- When you save your BFC configuration, a CSP app will be created using the file URL you provide.

<a id="HXFHIRBulk_checklist_REST"></a>

### 9.3 REST Client Setup Checklist

- As described [above](#HXFHIRBulk_checklist_BFC_oauth), use dynamic client registration against the BFC endpoint URL to create an OAuth client configuration for the REST client to use.
- When you initiate or check the status of a bulk FHIR export from a [REST client using OAuth](#HXFHIRBulk_export_rest_initiate), present an access token with:
  - The **Grant Type** identified on the **Fetch** tab of your BFC configuration.
  - The OAuth server’s access token endpoint (*issuerEndpoint*`/token`) and audience if required (`?aud=https://`*bfcEndpoint*).
  - The client id and client secret for one of the OAuth **Clients** listed on the **Authorization Types** tab of your BFC configuration.
  - A scope, where the minimum required scope is `system/Patient.read`. A scope of `system/*.read` allows everything.
- When you download ndjson files from the BFC file server with a [REST client using OAuth](#HXFHIRBulk_export_rest_download), present an access token with:
  - The **Grant Type** identified on the **Fetch** tab of your BFC configuration.
  - The OAuth server’s access token endpoint (*issuerEndpoint*`/token`) and audience if required (`?aud=https://`*bfcFileEndpoint*).
  - The client id and client secret for one of the OAuth **Clients** listed on the **Authorization Types** tab of your BFC configuration.
  - A scope, typically `user/*.read` for file download.
