---
id: HXFHIRINS
title: Installing and Configuring a FHIR Server
product: IRISForHealth
version: 2026.3
release: Version 2026.2
doc_date: 2026-11-12
pages: 34
source_pdf: PDF/pdfs.zip!pdfs/pdfs/HXFHIRINS.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=HXFHIRINS"
stale_release: true
generated_by: pdf2md.py 1.0.0
---

# Installing and Configuring a FHIR Server

## Contents

- [1 Deploying InterSystems FHIR Server in the Cloud](#1-deploying-intersystems-fhir-server-in-the-cloud)
  - [1.1 Log in to the Cloud Services Portal](#HXFHIRINS_FAS_portal)
  - [1.2 Sign Up for FHIR Server](#HXFHIRINS_FAS_setup_account)
  - [1.3 Create a FHIR Server Deployment](#HXFHIRINS_FAS_setup_deployment)
  - [1.4 User Roles For InterSystems FHIR Server](#HXFHIRINS_FAS_connectusers)
- [2 Installing a New FHIR Server](#2-installing-a-new-fhir-server)
  - [2.1 Namespace Requirements For Installing A New FHIR Server](#21-namespace-requirements-for-installing-a-new-fhir-server)
  - [2.2 Installing a New FHIR Server from FHIR Server Management](#22-installing-a-new-fhir-server-from-fhir-server-management)
  - [2.3 Installing a New FHIR Server Programmatically](#HXFHIRINS_server_install_program)
    - [2.3.1 Programmatic FHIR Server Installation Example](#HXFHIRINS_server_install_program_example)
  - [2.4 Installing a FHIR Server Using Command Line Options](#HXFHIRINS_server_install_new_cli)
- [3 Configuring an Existing FHIR Server](#3-configuring-an-existing-fhir-server)
  - [3.1 Configuring a FHIR Server from FHIR Server Management](#31-configuring-a-fhir-server-from-fhir-server-management)
    - [3.1.1 Basic FHIR Server Configuration Options](#HXFHIRINS_server_install_configure_basic)
    - [3.1.2 Advanced FHIR Server Configuration Options](#HXFHIRINS_server_install_configure_advanced)
  - [3.2 Configuring a FHIR Server Programmatically](#HXFHIRINS_server_install_program_configure)
  - [3.3 Configuring a FHIR Server Using Command Line Options](#33-configuring-a-fhir-server-using-command-line-options)
- [4 Resetting a FHIR Server](#4-resetting-a-fhir-server)
- [5 Deleting a FHIR Endpoint](#5-deleting-a-fhir-endpoint)
- [6 Configuring the Profile Validation Server](#6-configuring-the-profile-validation-server)

<a id="HXFHIRINS_FAS_intro"></a>

## 1 Deploying InterSystems FHIR Server in the Cloud

The InterSystems® FHIR Server provides high-performance FHIR storage, searching, and analytics capabilities for health care applications. Whether you’re creating clinical patient apps with SMART on FHIR or developing back-end services handling bulk data, you can bring them to market faster using the InterSystems FHIR Server, with absolute confidence in the availability, speed, and reliability of your data store.

This page describes administrative and setup tasks that enable you to use the InterSystems FHIR Server.

For end-user and developer oriented documentation, see Using InterSystems FHIR.

<a id="HXFHIRINS_FAS_portal"></a>

### 1.1 Log in to the Cloud Services Portal

The InterSystems Cloud Services Portal allows you to manage FHIR Server and any additional InterSystems cloud services.

If you have an account in the [Cloud Services Portal](https://portal.live.isccloud.io/account/login), log in to the portal.

If you do not have an account, sign up for one, as follows:

1. In your browser, go to the [Cloud Services Portal create new account page](https://portal.live.isccloud.io/account/signup).
2. On the **Create a New Account** page, enter the requested information, and click **Create Account**.
3. Type the verification code sent to the email account you provided, and click **Submit**.
4. On the login screen, log in with your username and password.

  If multi-factor authentication (MFA) is required to access your account, you will be asked to enable MFA. For more information, see Set Up Multi-Factor Authentication (MFA).

After you log in to your new account, you are taken to the **Cloud Services** page.

<a id="HXFHIRINS_FAS_setup_account"></a>

### 1.2 Sign Up for FHIR Server

You can create a FHIR Server subscription from the **Cloud Services** page of the Cloud Services Portal.

To subscribe to FHIR Server:

1. In Cloud Services Portal, on the main menu, click **Cloud Services**.

  The **Cloud Services** page shows you any active subscriptions you have to InterSystems cloud services and allows you to sign up for additional services.

2. On the **FHIR as a Service** card, click **Subscribe**.
3. On the **Subscribe** page, read the pricing information and subscription options, and then **Subscribe** using the method of your choice.

  If you subscribe to FHIR Server with InterSystems, we will bill you directly. If you subscribe with your current cloud provider, billing and subscription management are handled through your account with that cloud provider.

You can also subscribe to FHIR Server and other InterSystems cloud services directly from the [AWS Marketplace](https://aws.amazon.com/marketplace/search/results/?searchTerms=intersystems).

<a id="HXFHIRINS_FAS_setup_deployment"></a>

### 1.3 Create a FHIR Server Deployment

Once you have signed up for FHIR Server, you are ready to deploy it in the cloud. If you are a subscriber, you can create multiple deployments, for example, development, test, and live.

> [!NOTE]
> If you have just subscribed to FHIR Server in the AWS Marketplace, you may need to wait a few minutes for the subscription to be finalized. You can check to see if this has occurred by checking the **Cloud Services** page in the Cloud Services Portal and seeing if FHIR Server is listed under **Active Subscriptions**.

1. In the Cloud Services Portal, on the main menu, click **Deployments**.
2. On the **Deployments** page, click **Create New Deployment**.
3. On the **Create InterSystems Deployment** page, in the **Deployment Options** section:
  a. Under **InterSystems FHIR Cloud Services**, select **InterSystems FHIR Server**.
  b. Under **Deployment Size**, select a size.

    A description of the typical use case is listed for each size.

  c. Optionally, select the **Highly Available (HA) Configuration** to deploy a mirrored backup server automatically to minimize or eliminate downtime to FHIR Server.

> [!NOTE]
> Selecting this option will result in a higher cost to your subscription. This feature cannot be enabled or disabled after the deployment is created.

    This feature is not available with deployments having a size of Nano or Extra Small.

  d. Click **Continue**.
4. In the **Cloud Options** section:
  a. Under **Cloud Provider**, select a provider.
  b. Under **Region**, select a region.
  c. Click **Continue**.
5. In the **Deployment Name** section:
  a. Type a name for your deployment. This cannot be changed once created.
  b. Click **Continue**.
6. In the **Review** section:
  a. Review the summary information.
  b. Click **Create**.

It takes a few minutes to deploy FHIR Server. When the deployment has completed, the status under the deployment name changes to COMPETE.

Click the card for the deployment to go to the **Overview** page for your new deployment.

The Deployment ID uniquely identifies your deployment. If a deployment has a status where you cannot access the deployment’s **Overview** page (for example, CREATING or UPDATING), its card on the **Deployments** page will display the Deployment ID.

Other actions are available by clicking the action menu at the top right of the card, such as setting the Service Level for the deployment or deleting the deployment. For more information, see Deployments page.

<a id="HXFHIRINS_FAS_connectusers"></a>

### 1.4 User Roles For InterSystems FHIR Server

If you are using the cloud version of InterSystems FHIR, you will need to create users on the Connect Users page, and assign each user one of the following roles:

**Administrator**

Grants access to the FHIR management UI pages. Most FHIR Server-related tasks require the **Administrator** role.

**SQLAnalyst**

Grants xDBC access, used for [querying tables created in the FHIR SQL Builder](HXFHIRFSB.md#HXFHIRFSB_xdbc).

<a id="HXFHIRINS_server_install_new"></a>

## 2 Installing a New FHIR Server

> [!IMPORTANT]
> Before you install a FHIR server, consider whether you want to customize it now or in the future. In many cases, a FHIR server using the Resource Repository cannot be customized unless you subclass the InteractionsStrategy *before* you create the endpoint.

For example, modifying how bundles are processed or post-processing search results requires that you subclass the Resource Repository. For information about preparing for these customizations *before* installing the FHIR server, see [Pre-Installation Subclassing](HXFHIRADM.md#HXFHIRADM_server_customize_arch_functionality_implement).

In a HealthShare ODS, always use the `HS.ODS.FHIR.Storage.InteractionsStrategy`. Customizing the InteractionsStrategy is not supported with the ODS.

To install a new FHIR server:

- [Use the FHIR Server Management page](#HXFHIRINS_server_install_new_portal)
- [Use the OAuth FHIR Client Quickstart menu](HXFHIRADM.md#HXFHIRADM_server_auth_oauth)
- [Install a FHIR server programmatically using an ObjectScript API](#HXFHIRINS_server_install_program)
- [Install a FHIR server using the FHIR Server Management REST API](index.md)
- [Install a FHIR server using the command-line interface](#HXFHIRINS_server_install_new_cli)

> [!NOTE]
> If you plan to mirror your FHIR server, see Configuring Mirroring for Healthcare Products for special instructions.

In all cases, consult the [namespace requirements](#HXFHIRINS_server_install_new_prereqs) for a FHIR server before you begin.

<a id="HXFHIRINS_server_install_new_prereqs"></a>

### 2.1 Namespace Requirements For Installing A New FHIR Server

Before you install a new FHIR server, confirm that you have satisfied the following namespace requirements:

- To install a FHIR server, you must have a health care interoperability-enabled namespace:
  - In IRIS for Health and Health Connect, this means that you must have a Foundation namespace. If you do not already have one, follow the procedure to create and activate a Foundation namespace before you begin. When creating your Foundation namespace, if you plan to mirror the database that includes your FHIR server, see Configuring Mirroring for Healthcare Products for special instructions.
  - In a HealthShare context, the ODS namespace is enabled for health care interoperability.
- The user that installs or configures a FHIR server must have the `%HSAdmin_InstallationManagement` resource and the `%HS_DB_{NAMESPACE}` role assigned for the namespace.

> [!NOTE]
> You can install more than one FHIR server in a particular namespace.

<a id="HXFHIRINS_server_install_new_portal"></a>

### 2.2 Installing a New FHIR Server from FHIR Server Management

The **FHIR Server Management** page allows you to install a new FHIR server. A FHIR server must be first be installed, only then can it be [configured](#HXFHIRINS_server_install_configure).

To install a new FHIR server:

1. Confirm that you have met the [namespace requirements](#HXFHIRINS_server_install_new_prereqs).
2. Open the **FHIR Server Management** page.

  Either of the following paths in the Management Portal will take you to the page:

  - Navigate to **Home** > **Health** (or **Home** > **HealthShare**) and click **FHIR** in the banner.
  - Navigate to **Home** > **Health** > *healthNamespace* > **FHIR Server Management**.

    Where *healthNamespace* is your [healthcare-enabled namespace](#HXFHIRINS_server_install_new_prereqs).

<a id="HXFHIRINS_server_install_new_namespace"></a>

3. Click the **+ Add new server** tile.
4. Fill out the basic configuration pane as follows:

**Namespace**

  Select the name of your [healthcare-enabled namespace](#HXFHIRINS_server_install_new_prereqs) from the dropdown.

<a id="HXFHIRINS_server_install_new_version"></a>

**Name**

  Enter a name for your new FHIR server. **Name** is a required field when configuring a FHIR server on the **FHIR** **Server Management** page.

**FHIR Version**

  Select a core FHIR package from the **FHIR Version** dropdown.

  Each package corresponds to a version of the HL7® FHIR® standard. So, for example, to configure a FHIR endpoint that supports FHIR R5, select the `hl7.fhir.r5.core@5.0.0` package.

  Choosing the core FHIR package automatically populates the **URL** field with an appropriate endpoint.

> [!NOTE]
> For a FHIR server installed in a HealthShare FHIR Gateway or ODS namespace, select only STU3 or R4. The SDA-to-FHIR transformation set for R5 is not complete enough to achieve consistent results on the breadth of data stored in Unified Care Record.

**URL**

  An endpoint **URL** is automatically generated when you choose a [FHIR version](#HXFHIRINS_server_install_new_version). You can edit the endpoint’s URL if desired, but ensure that it begins with a forward-slash (`/`).

  The following URL prefixes are not permitted in this URL: /api, /csp, /cloud, /isc, /ui. If one of these restricted prefixes is present in the URL, an error will be displayed in the UI.

**Custom Packages**

  From the dropdown, select any custom packages that you want your endpoint to support.

  - For more information about packages in the HealthShare ODS, see [Profiles and FHIR Adaptations](HESUP.md#HESUP_ods_fhir_profiling).
  - For more information about packages in IRIS for Health and Health Connect, see [Profiles and FHIR Adaptations](HXFHIRADM.md#HXFHIRADM_server_customize).
  - In particular, for information about managing packages programmatically, see [Package APIs](HXFHIRADM.md#HXFHIRADM_server_customize_profile_api).
5. Select a **Data Organization Strategy** and a database architecture.

  Expand the **Advanced Configuration** pane of the dialog and configure the following settings:

> [!NOTE]
> [Additional configuration options](#HXFHIRINS_server_install_configure) become available in the **Advanced Configuration** pane once you complete the FHIR server installation procedure.

<a id="HXFHIRINS_server_install_new_strategy"></a>

**Data Organization Strategy**

  Select an [interaction strategy](HXFHIROVW.md#HXFHIROVW_server_arch_interactionsStrategy) from the dropdown.

  If you created a custom interaction strategy, it should appear in the dropdown for you to select.

  - For IRIS for Health and Health Connect, the default interaction strategy is [HS.FHIRServer.Storage.JsonAdvSQL.InteractionsStrategy](HXFHIROVW.md#HXFHIROVW_storage_json), which stores FHIR data as JSON in dynamic objects.
  - In a HealthShare ODS, always select `HS.ODS.FHIR.Storage.InteractionsStrategy`.

<a id="HXFHIRINS_server_install_new_structval"></a>

  - In a HealthShare FHIR Gateway, always select `HS.FHIRGateway.Storage.InteractionsStrategy`.
  - For InterSystems Payer Services, always select `HS.FHIRGateway.Storage.InteractionsStrategy`.

**Run Structural Validation**

    Structural validation helps ensure the integrity of the FHIR data on your server. However, the validation process can increase processing time, and in circumstances where you can be confident of structural validity, you can save time by limiting the circumstances under which structural validation occurs.

    Choose one of the following options from the **Run Structural Validation** dropdown list:

  - **Always** — This is the default option. The structural validation process validates every Resource before ingestion into the FHIR data repository.
  - **Based on HTTP header** — If the client is authenticated as an InterSystems IRIS user, to skip structural validation, they must have Use permissions on the `%HS_FHIR_SkipValidation` resource, or an access token must be present with one of the following:
    - a claim in the jwt: `"iscfhir_skipvalidation": true`
    - a scope: `scope: [ "iscfhir_skipvalidation system/*.*" ]`

      Otherwise validation will be performed regardless of the client's request to skip.

  - **Never** — Structural validation never runs.

    Choosing any option other than **Always** results in the following warning:

    `Disabling structural validation may result in malformed FHIR data being ingested by the FHIR Server. Only disable structural validation if alternative` `controls are in place to ensure the structural integrity of your FHIR data.`

**Use Namespace default database**

    Each FHIR server has a *resource* database and a *resource history* database. The default location for each of these databases is in a subfolder of the `/mgr/` folder of your installation. If you select this checkbox, you can enter a custom location for each database in the **Resource Database Location** and **Resource History Database** **Location** fields.

<a id="HXFHIRINS_server_install_new_database"></a>

**Resource Database/Resource History Database**

    If you did not select the default location for the FHIR server’s databases, edit the locations indicated in the **Resource Database Location** and **Resource History Database Location** fields. The resource history database contains previous versions of a resource; because these are not accessed as frequently, you could put this database on a slower, less expensive disk.

6. Select your **Interaction Strategy Settings**.

  Which options appear under **Interaction Strategy Settings** in the **Advanced Configuration** pane depend upon which interaction strategy you selected under [Data Organization Strategy](#HXFHIRINS_server_install_new_strategy). The list below describes the options available across all interaction strategies. You may see only a subset of these options in your FHIR server.

  Select values for the options that appear in the dialog, which may include:

**SMART on FHIR Capabilities**

  Specify the server’s SMART on FHIR capabilities by entering them as a comma-delimited list into this field. This list does not control the functionality of the endpoint; rather, it specifies the capabilities that are returned in the JSON document when a client appends `/.well-known/smart-configuration` to the endpoint’s URL. For example:

  ```
  launch-ehr, context-ehr-patient, permission-patient, client-public,
  client-confidential-symmetric
  ```

  For more details about SMART on FHIR capabilities retrieved with Well-Known URIs, see [FHIR Authorization Endpoint and Capabilities Discovery using Well-Known Uniform Resource Identifiers (URIs)](https://build.fhir.org/ig/HL7/smart-app-launch/conformance.html#using-well-known).

**Silence search parameter indexing errors**

  Select this option to prevent search parameter indexing errors from aborting FHIR resource save.

> [!CAUTION]
> Enable this setting only when strictly necessary.

  **Prematurely limit the number of resources...with _max_results**

  Select this option to make FHIR search queries more efficient by adding a SQL operation `TOP N` where `N` is the value of the `_maxresults` [search result parameter](HXFHIRSTD.md#HXFHIRSTD_search_results).

> [!CAUTION]
> Use this setting only if you do not have `PostProcessSearch()` logic, since post processing filters could remove some or all of the hits from the results set, leading the query to return a number of hits fewer than `_maxresults`.

  Refer to the hovertext for the field on the **FHIR Server Management** page for additional discussion of the trade-offs in selecting this option.

**Disable FHIR Audit**

  Select this option to disable FHIR auditing for this endpoint.

**Create Provenance Resources**

  In a HealthShare ODS, select this option to create [Provenance](HESUP.md#HESUP_ods_fhir_provenance) resources for each new record in the ODS.

**Patient Search Strategy**

  In a HealthShare ODS, determines the type of search that is performed when the FHIR endpoint is queried. There are two options:

**MPI-delegated patient search**

  This is the default. With the `MPI-delegated patient search` option, query results are exactly the same as if a user were searching in the Clinical Viewer, IHE PDQ, or any other HealthShare application. However, this causes the FHIR Patient search to behave in some non-standard ways — for example, with the MPI-delegated search, you cannot search a Patient resource by the `name` parameter. However, you can perform this search with the `Standard FHIR patient search` option, which supports all the supported searches on Patient resources as described by the [FHIR standard](https://www.hl7.org/fhir/us/core/CapabilityStatement-us-core-server.html#resource-details).

  For detailed information on what is supported when searching using the `MPI-delegated patient search` option, see [Search Interaction](HEREF.md#HEREF_ods_rest_services_interactions) in the ODS documentation.

**Standard FHIR patient search**

  The search performed with the `Standard FHIR patient search` is conformant to the FHIR standard, but only searches against the Patient resources already stored in the FHIR Gateway. This search also won’t enforce the same policies or return exactly the same results as the MPI. For example, HealthShare’s MPI can be configured to require a minimum number of demographics in order to search. This restriction does not exist with the `Standard FHIR patient search`.

  Searches performed using the `Standard FHIR patient search` option behave as described in [Search Interaction](HEREF.md#HEREF_ods_rest_services_interactions) in the ODS documentation with the following exception:

  - when a search on a Patient resource is being performed, the search behaves as documented in the IRIS for Health [FHIR server search interaction documentation](https://docs.intersystems.com/irisforhealthlatest/csp/docbook/DocBook.UI.Page.cls?KEY=HXFHIRSTD_interactions#HXFHIRSTD_search) (which is not part of the UCR documentation set).

**Create InterSystems Placeholder Extensions**

    In a HealthShare ODS, select this option to create FHIR extensions for SDA properties that do not have a corresponding field in the target FHIR schema. The URL prefix for the extensions will be `http://intersystems.com/fhir/extn/sda3/lib`.

**Functional List Configuration**

> [!NOTE]
> The Functional List Configuration field displays only for FHIR endpoints that use or extend the `HS.FHIRServer.Storage.JsonAdvSQL.InteractionsStrategy` [data organization strategy](#HXFHIRINS_server_install_new_strategy).

    Comma-delimited string of configurations for [functional lists](HXFHIRSTD.md#HXFHIRSTD_operation_functional_lists). Each list element is a colon-delimited string of three items:

  - `functional list name` — the names available in the default interactions strategy are:
    - `$current-problems`
    - `$current-medications`
    - `$current-allergies`
    - `$current-drug-allergies`
  - `list subject search parameter` — can be `patient`, `subject`, or `source`
  - `list subject resource type` — for example, `Patient`

    The default value is:

    ```
    $current-problems:patient:Patient,
    $current-medications:patient:Patient,
    $current-allergies:patient:Patient,
    $current-drug-allergies:patient:Patient
    ```

7. Click **Create** to create the server and its associated endpoint. To start over instead, click **Cancel**.

It takes several minutes to create a FHIR server. When the configuration is complete, [additional configuration options](#HXFHIRINS_server_install_configure) relating to authorization and requests become available.

As part of creating a new FHIR endpoint, an external server named `FHIR_Validation_Server` is created to perform back-end functions related to [profile validation](#HXFHIRINS_server_install_validation).

> [!IMPORTANT]
> If you expect to post Bundles containing 10,000 or more entries, you should increase the value of the Web Gateway Server Response Timeout parameter to avoid server timeouts interrupting your data loads.

<a id="HXFHIRINS_server_install_program"></a>

### 2.3 Installing a New FHIR Server Programmatically

An application can install a FHIR server programmatically using an ObjectScript API that requires two methods to be called in succession. After you have installed you FHIR server, you can then [configure](#HXFHIRINS_server_install_program_configure) it.

> [!NOTE]
> You can also install a FHIR server programmatically using the [FHIR Server Management REST API](index.md).

To install a FHIR server programmatically using the ObjectScript API:

1. Confirm that you have met the [namespace requirements](#HXFHIRINS_server_install_new_prereqs).
2. Prepare the Foundation namespace by calling the following method of HS.FHIRServer.Installer:

**InstallNamespace()**

  *Prepares* an existing foundation namespace for the FHIR server by installing elements that make the namespace FHIR-enabled.

> [!NOTE]
> This method *does not* create a new Foundation namespace.

  If you call the method without an argument, the installer assumes that the active namespace is a foundation namespace and prepares it for the FHIR server.

3. Change to your FHIR-enabled namespace.
4. Install the FHIR Service into the current, FHIR-enabled namespace by calling the following method of HS.FHIRServer.Installer:

**InstallInstance()**

  Installs an instance of a FHIR Service into the current namespace.

  This method requires the following arguments:

  - Unique URL of the FHIR endpoint. Be sure the URL begins with a slash (`/`).
  - Classname of the FHIR server’s [InteractionsStrategy](HXFHIROVW.md#HXFHIROVW_server_arch_interactionsStrategy).
  - List of FHIR packages, for example, the package for an Implementation Guide like [US Core](https://www.hl7.org/fhir/us/core/).

    The `pPackageList` parameter of `InstallInstance()` accepts a list of FHIR packages that have been loaded into the system. Often, a package corresponds to a specific [Implementation Guide](https://www.hl7.org/fhir/implementationguide.html), but can also be the core metadata for a version of FHIR. By passing a list of packages to `InstallInstance`, you can configure an endpoint to support one or more packages. For more about packages, see [Profiles and FHIR Adaptations.](HXFHIRADM.md#HXFHIRADM_server_customize)

    To obtain a list of the packages that can be passed into the `pPackageList` parameter, use the `GetAllPackages()` method in `HS.FHIRMeta.Storage.Package`. For example, the following code displays the identifiers of the available packages

    ```objectscript
     set packages = ##class(HS.FHIRMeta.Storage.Package).GetAllPackages()
     for i=1:1:packages.Count()
       { write packages.GetAt(i).id,! }
    ```

    The result might look like:

    ```
    hl7.fhir.r5.core@5.0.0
    hl7.fhir.r4.core@4.0.1
    hl7.fhir.us.core@3.1.0
    hl7.fhir.r3.core@3.0.2
    ```

    Pass in the appropriate package identifiers as arguments to the `pPackageList` parameter of `InstallInstance()` using `$lb`. For example:

    ```objectscript
     Do ##class(HS.FHIRServer.Installer).InstallInstance(
                myURL,
                strategyClass,
                $lb("hl7.fhir.r5.core@5.0.0"))
    ```

    For details about the APIs used to create FHIR packages, see [Package APIs](HXFHIRADM.md#HXFHIRADM_server_customize_profile_api).

    There are also optional parameters that can be passed to the method. For complete details on these optional parameters, see `InstallInstance()` in the class reference.

<a id="HXFHIRINS_server_install_program_example"></a>

#### 2.3.1 Programmatic FHIR Server Installation Example

The following ObjectScript code example creates a Foundation namespace called “FHIRNamespace” and then installs a FHIR server that supports one package and uses the default storage strategy ([Resource Repository](HXFHIROVW.md#HXFHIROVW_storage_json)).

```objectscript
 Set appKey = "/myfhirserver/fhir/r5"
 Set strategyClass = "HS.FHIRServer.Storage.JsonAdvSQL.InteractionsStrategy"
 Set metadataPackages = $lb("hl7.fhir.r5.core@5.0.0")
 //Install a Foundation namespace and change to it
 Do ##class(HS.Util.Installer.Foundation).Install("FHIRNamespace")
 Set $namespace = "FHIRNamespace"
 // Install the elements that are required for a FHIR-enabled namespace
 Do ##class(HS.FHIRServer.Installer).InstallNamespace()
 // Install an instance of a FHIR Service into the current namespace
 Do ##class(HS.FHIRServer.Installer).InstallInstance(appKey, strategyClass, metadataPackages)
```

<a id="HXFHIRINS_server_install_new_cli"></a>

### 2.4 Installing a FHIR Server Using Command Line Options

You can use a command line interface to install a new FHIR server. A FHIR server must be first be installed, only then can it be [configured](#HXFHIRINS_server_install_cli).

To install a new FHIR server using the command line interface:

1. Confirm that you have met the [namespace requirements](#HXFHIRINS_server_install_new_prereqs).
2. Open the InterSystems Terminal and change to your foundation namespace.
3. Run the following command:

  ```objectscript
   do ##class(HS.FHIRServer.ConsoleSetup).Setup()
  ```

4. Choose **Create FHIRServer Endpoint** and then answer the questions as described in the following steps.
5. **Choose the Storage Strategy**

  `Json` is the [Resource Repository](HXFHIROVW.md#HXFHIROVW_storage_json).

6. **Choose the FHIR version for this endpoint**

  Select the version of the core FHIR specification that your endpoint supports.

7. **Enter any package numbers**

  Packages that have been imported are listed as possibilities. The endpoint can support multiple packages; to specify more than one package, separate the numbers by commas. You can add additional packages later, but you might need to run additional steps if you wait. Use the `Upload a FHIR Metadata Package` option to add a package to the list.

8. **Do you want to create the default repository endpoint?**

  Press `Enter` if you want to accept the default URL of the endpoint. If you want your endpoint to have a different URL, specify `N`, and enter the URL (be sure the URL begins with a slash).

9. **Enter the OAuth Client Name for this Endpoint**

  If you are using OAuth 2.0 to secure the endpoint, enter the `Client Name` of the FHIR server. (From the point of view of an OAuth 2.0 authentication server, the FHIR server is a *client* whose type is a *resource server*.) For more information, see [Using OAuth 2.0 with a FHIR Server](HXFHIRADM.md#HXFHIRADM_server_auth_oauth).

10. **Do you want to create separate database files for your FHIR data?**

If you specify `yes`, FHIR data for the endpoint is stored separately from the FHIR data of other endpoints in the same namespace. If you specify `no`, all FHIR data is stored in the namespace’s database files, even if you have multiple endpoints. If you are creating separate database files, you can accept the default locations or specify alternate locations. The Versions Database contains previous versions of a resource; because these are not accessed as frequently, you could put the Versions Database on a slower, less expensive disk.

Console Setup also includes additional options to [configure an existing FHIR server using the command line](#HXFHIRINS_server_install_cli).

<a id="HXFHIRINS_server_install_configure"></a>

## 3 Configuring an Existing FHIR Server

To configure an existing FHIR server, you can:

- [Use the FHIR Server Management page](#HXFHIRINS_server_install_configure_portal)
- [Use the OAuth FHIR Client Quickstart menu](HXFHIRADM.md#HXFHIRADM_server_auth_oauth)
- [Use an ObjectScript API](#HXFHIRINS_server_install_program_configure)
- [Use the FHIR Server Management REST API](index.md)
- [Use the command-line interface](#HXFHIRINS_server_install_cli)

<a id="HXFHIRINS_server_install_configure_portal"></a>

### 3.1 Configuring a FHIR Server from FHIR Server Management

You can edit the configuration settings of an existing FHIR server using the **FHIR Server Management** page.

To edit the configuration settings of an existing FHIR server:

1. Open the **FHIR Server Management** page.

  Either of the following paths in the Management Portal will take you to the page:

  - Navigate to **Home** > **Health** (or **Home** > **HealthShare** ) and click **FHIR** in the banner.
  - Navigate to **Home** > **Health** > *FHIRServerNamespace* > **FHIR Server Management**.
2. Click the menu icon in the tile for the desired server.
3. Select **Edit**.

  The various configuration options are described in [Basic Configuration Options](#HXFHIRINS_server_install_configure_basic) and [Advanced Configuration Options](#HXFHIRINS_server_install_configure_advanced), below.

4. When you have finished modifying the configuration, click **Save** to save your changes. To start over instead, click **Cancel**.

> [!NOTE]
> If you expect to post Bundles containing 10,000 or more entries, increase the value of the Web Gateway’s Server Response Timeout parameter to prevent a timeout from interrupting your data loads.

<a id="HXFHIRINS_server_install_configure_basic"></a>

#### 3.1.1 Basic FHIR Server Configuration Options

You can modify the basic FHIR server configuration options using the following descriptions as a guide:

**Namespace**

You cannot modify the [namespace](#HXFHIRINS_server_install_new_namespace) of an installed FHIR server.

**Name**

Optionally change the server name in the **Name** field. **Name** is a required field when configuring a FHIR server using the **FHIR Server Management** page.

**FHIR Version**

You cannot modify the [FHIR version](#HXFHIRINS_server_install_new_version) of an installed FHIR server.

**URL**

Optionally edit the endpoint **URL**. Ensure that the URL begins with a slash (`/`).

**Custom Packages**

- If there are custom packages associated with the FHIR version of this server, you may select one from the **Custom Packages** dropdown.
- If this dropdown is not present, there are no custom packages associated with this FHIR version.

  For more information about packages, see [Profiles and FHIR Adaptations](HXFHIRADM.md#HXFHIRADM_server_customize).

  In particular, for information about managing packages programmatically, see [Package APIs](HXFHIRADM.md#HXFHIRADM_server_customize_profile_api).

> [!NOTE]
> Enabling a custom package automatically triggers the system to re-index search tables when you save your changes.

<a id="HXFHIRINS_server_install_configure_advanced"></a>

#### 3.1.2 Advanced FHIR Server Configuration Options

The **Advanced Configuration** pane of the dialog has four sections, as shown in the image below:

> **Figure 1** — image omitted (see PDF page 20)

Expand a section to edit the settings. Use the following descriptions as a guide.

- [FHIR Server Service Configuration](#HXFHIRINS_server_install_configure_advanced_service)
- [FHIR Server Authorization Settings](#HXFHIRINS_server_install_configure_advanced_auth)
- [FHIR Server Request Settings](#HXFHIRINS_server_install_configure_advanced_request)
- [Interactions Strategy Settings](#HXFHIRINS_server_install_configure_advanced_strategy)

<a id="HXFHIRINS_server_install_configure_advanced_service"></a>

**3.1.2.1 FHIR Server Service Configuration**

**Data Organization Strategy**

  You cannot edit the [data organization strategy](#HXFHIRINS_server_install_new_strategy) for an existing FHIR server. To use a different strategy, [create a new server](#HXFHIRINS_server_install_new).

**Run Structural Validation**

  Choose when to run [structural validation](#HXFHIRINS_server_install_new_structval), which helps ensure the integrity of the FHIR data on your server. However, the validation process can increase processing time, and in circumstances where you can be confident of structural validity, you can save time by limiting the circumstances under which structural validation occurs.

**Resource Database/Resource History Database**

  You cannot edit the [database locations](#HXFHIRINS_server_install_new_database) from the **FHIR Server Management** page once the databases contain resources.

**Service Config Name**

  The name of the service configuration.

  To route FHIR requests through an interoperability production before they reach the FHIR server, select the package and name of the business service that will receive the requests. Unless the business service has a custom name, this entry is `HS.FHIRServer.Interop.Service`.

> [!NOTE]
> For a business service to appear in this dropdown, it must extend the `HS.FHIRServer.Interop.Service` class, and it must be included in an interoperability production in this namespace.

  For more details, see

  - [Interoperability Productions](HXFHIRPROD.md#HXFHIRPROD_production)
  - Adding Business Hosts

<a id="HXFHIRINS_server_install_configure_advanced_auth"></a>

**3.1.2.2 FHIR Server Authorization Settings**

**OAuth Client Name**

    The FHIR server is an OAuth *resource server*. From the point of view of the OAuth 2.0 *authorization server*, it is a client for validating the token. Specify the application (client) name for the FHIR server resource server to use when contacting the OAuth 2.0 authorization server. Select the desired OAuth client name from the dropdown list. For more information about OAuth 2.0 support, see [Using OAuth 2.0 with a FHIR Server](HXFHIRADM.md#HXFHIRADM_server_auth_oauth) under FHIR Security.

**Required Resource**

    To configure the FHIR server such that a FHIR client requires a particular security resource in order to send a request, select that security resource from the dropdown.

    To add a security resource for your FHIR client, see [Adding Authorization Requirements](HXFHIRADM.md#HXFHIRADM_server_auth_basic_add).

**Filter Search Results According to SMART-on-FHIR scopes**

Checking this checkbox enables search to be filtered based on SMART-on-FHIR scopes. This means that if a search query’s results set would include items that are not permitted based on the scopes indicated by the query’s access token, the returned results will omit unpermitted items — returning only resources that are permitted by the SMART-on-FHIR scopes.

If search filtering is disabled (that is, if this checkbox is unchecked), no results would be returned if any included resources are not permitted; instead the query response would be a 403 Forbidden error.

**Audiences**

This table lists valid audience parameters for access tokens. Issued tokens with audience parameters matching any of these can be authorized. Only one match is required. If an audience is deleted from this list, issued tokens relying on that audience for authorization become unauthorized.

To add an audience to the list, click **New**. To edit an audience, click the pencil icon in its row. To delete an audience from the list, click the trash can icon in its row.

The default or calculated audience parameter cannot be edited or deleted.

<a id="HXFHIRINS_server_install_configure_advanced_request"></a>

**3.1.2.3 FHIR Server Request Settings**

**Default Search Page Size**

Search result page size to use when a search does not contain a `_count` parameter.

**Max Search Page Size**

Maximum search result page size to prevent an excessive user-specified page size.

**Max Search Results**

Maximum number of resources that can be selected by a search before the server responds to the query with an error. This number only includes resources selected by the actual search; it does not include resources included using an `_include` search parameter. This value does not affect the size of pages returned by a search. Overly broad searches that select large numbers of resources take a lot of system resources to fulfill, and are probably more broad than the client actually needs.

**Default Prefer Handling**

Specifies what happens by default when a search request contains an unknown parameter:

- To ignore an unknown parameter in a search request and return a bundle in which the OperationOutcome resource identifies the issue, specify `lenient`.
- To reject a search request with an unknown parameter and return an error, specify `strict`.

  A FHIR search request that includes the “[prefer header](https://www.hl7.org/fhir/search.html#errors)” overrides this default.

**Max Conditional Deletes**

  Maximum allowable number of resources to delete using conditional delete. If the conditional delete search finds more than this number of resources, then the conditional delete as a whole is rejected with an HTTP 412 “Precondition Failed” error.

**FHIR Session Timeout**

  Maximum number of seconds between requests to the service before any session data is considered stale.

<a id="HXFHIRINS_server_install_configure_advanced_strategy"></a>

**3.1.2.4 Interactions Strategy Settings**

> [!NOTE]
> Which options appear under **Interactions Strategy Settings** depend upon which [**Data Organization Strategy**](#HXFHIRINS_server_install_new_strategy) you selected when you installed your FHIR server. The list below describes the options available across all interaction strategies. You may see only a subset of these options in your FHIR server.

**SMART on FHIR Capabilities**

  Specify the server’s SMART on FHIR capabilities by entering them as a comma-delimited list into this field. This list does not control the functionality of the endpoint; rather, it specifies the capabilities that are returned in the JSON document when a client appends `/.well-known/smart-configuration` to the endpoint’s URL. For example:

  ```
  launch-ehr, context-ehr-patient, permission-patient, client-public, client-confidential-symmetric
  ```

  For more details about SMART on FHIR capabilities retrieved with Well-Known URIs, see [FHIR Authorization Endpoint and Capabilities Discovery using Well-Known Uniform Resource Identifiers (URIs)](https://build.fhir.org/ig/HL7/smart-app-launch/conformance.html#using-well-known).

**Silence search parameter indexing errors**

  Select this option to prevent search parameter indexing errors from aborting FHIR resource save.

> [!CAUTION]
> Enable this setting only when necessary.

**Prematurely limit the number of resources...with _max_results**

Select this option to make FHIR search queries more efficient by adding a SQL operation `TOP N` where `N` is the value of the `_maxresults` [search result parameter](HXFHIRSTD.md#HXFHIRSTD_search_results).

> [!CAUTION]
> Use this setting only if you do not have `PostProcessSearch()` logic, since post processing filters could remove some or all of the hits from the results set, leading the query to return a number of hits fewer than `_maxresults`.

Refer to the hovertext for the field in the management portal for additional discussion of the tradeoffs in selecting this option.

**Choose a Pagination Strategy**

Choose **cached** (the default) or **legacy** to configure where in the results set the query response places Resources included due to the use of _include or _revinclude.

- **cached** — By default, paging complies with the [FHIR specification](https://www.hl7.org/fhir/search.html#_revinclude), placing _include and _revinclude Resources on the same page as the match Resources that caused them to be included. _count or default page size applies only to the match Resources, not _include or _revinclude Resources. For example, if _count = 5, each page can have up to 5 match Resources followed by all of the _include and _revinclude Resources that accompany those 5.
- **legacy** — Legacy paging places all _include and _revinclude Resources at the end of the results set, with _count Resources per page throughout the results set.

**Disable FHIR Audit**

  Select this option to disable FHIR auditing for this endpoint.

**Create Provenance Resources**

  In a HealthShare ODS, select this option to create [Provenance](HESUP.md#HESUP_ods_fhir_provenance) resources for each new record in the ODS.

**Patient Search Strategy**

  In a HealthShare ODS, determines the type of search that is performed when the FHIR endpoint is queried. There are two options:

**MPI-delegated patient search**

  This is the default. With the `MPI-delegated patient search` option, query results are exactly the same as if a user were searching in the Clinical Viewer, IHE PDQ, or any other HealthShare application. However, this causes the FHIR Patient search to behave in some non-standard ways — for example, with the MPI-delegated search, you cannot search a Patient resource by the `name` parameter. However, you can perform this search with the `Standard FHIR patient search` option, which supports all the supported searches on Patient resources as described by the [FHIR standard](https://www.hl7.org/fhir/us/core/CapabilityStatement-us-core-server.html#resource-details).

  For detailed information on what is supported when searching using the `MPI-delegated patient search` option, see [Search Interaction](HEREF.md#HEREF_ods_rest_services_interactions) in the ODS documentation.

**Standard FHIR patient search**

  The search performed with the `Standard FHIR patient search` is conformant to the FHIR standard, but only searches against the Patient resources already stored in the FHIR Gateway. This search also won’t enforce the same policies or return exactly the same results as the MPI. For example, HealthShare’s MPI can be configured to require a minimum number of demographics in order to search. This restriction does not exist with the `Standard FHIR patient search`.

  Searches performed using the `Standard FHIR patient search` option behave as described in [Search Interaction](HEREF.md#HEREF_ods_rest_services_interactions) in the ODS documentation with the following exception:

  - when a search on a Patient resource is being performed, the search behaves as documented in the IRIS for Health [FHIR server search interaction documentation](https://docs.intersystems.com/irisforhealthlatest/csp/docbook/DocBook.UI.Page.cls?KEY=HXFHIRSTD_interactions#HXFHIRSTD_search) (which is not part of the UCR documentation set).

**Create InterSystems Placeholder Extensions**

    In a HealthShare ODS, select this option to create FHIR extensions for SDA properties that do not have a corresponding field in the target FHIR schema. The URL prefix for the extensions will be `http://intersystems.com/fhir/extn/sda3/lib`.

**Functional List Configuration**

> [!NOTE]
> The Functional List Configuration field displays only for FHIR endpoints that use or extend the `HS.FHIRServer.Storage.JsonAdvSQL.InteractionsStrategy` [Data Organization Strategy](#HXFHIRINS_server_install_new_strategy).

    Comma-delimited string of configurations for [functional lists](HXFHIRSTD.md#HXFHIRSTD_operation_functional_lists). Each list element is a colon-delimited string of three items:

- `functional list name` — the names available in the default interactions strategy are:
  - `$current-problems`
  - `$current-medications`
  - `$current-allergies`
  - `$current-drug-allergies`
- `list subject search parameter` — can be `patient`, `subject`, or `source`
- `list subject resource type` — for example, `Patient`

  The default value is:

  ```
  $current-problems:patient:Patient,
  $current-medications:patient:Patient,
  $current-allergies:patient:Patient,
  $current-drug-allergies:patient:Patient
  ```

<a id="HXFHIRINS_server_install_program_configure"></a>

### 3.2 Configuring a FHIR Server Programmatically

> [!NOTE]
> You can also configure a FHIR server programmatically using the [FHIR Server Management REST API](index.md).

Once you have installed a FHIR server, you can configure it programmatically using the UpdateInstance() method of `HS.FHIRServer.Installer`. This method accepts several arguments that configure the server, including one that accepts the server’s `HS.FHIRServer.API.ConfigData` object, which contains most of the server’s configuration options.

In addition to the options defined with the **ConfigData** object, a few of the server’s settings (`serviceConfigName`, `OAuthClient` name, and `enabled`) are specified using a dedicated parameter of the `UpdateInstance()` method (as shown in the example below). For a list of these configuration options, see the class reference description for UpdateInstance().

The following code configures an existing FHIR server using the `UpdateInstance()` method.

```objectscript
 Set appKey = "/fhirendpoint/r5"
 //Get and modify FHIR server's configuration object
 Set strategy = ##class(HS.FHIRServer.API.InteractionsStrategy).GetStrategyForEndpoint(appKey)
 Set configData = strategy.GetServiceConfigData()
 Set configData.DefaultPreferHandling = "strict"
 Set configData.DebugMode = 1
 //stringify configData before updating FHIR Server
 Set jsonConfigData = configData.AsJSONString()
 // Define additional settings
 Set enabled = 1
 Set serviceConfigName = "HS.InteropPackage.myBusinessService"
 Set oAuthClient = "OAuthClientName"
 // Update FHIR Server
 Do ##class(HS.FHIRServer.Installer).UpdateInstance(appKey, jsonConfigData, enabled, serviceConfigName,
 oAuthClient)
```

> [!NOTE]
> Like all InterSystems IRIS APIs that act on code in a repository, HS.FHIRServer.Installer.UpdateInstance() locks the repository to prevent simultaneous configuration activities and holds the lock until configuration is complete. Before performing configuration tasks on your FHIR server using methods other than InterSystems IRIS APIs, execute the `Lock()` method of the `HS.FHIRServer.Repo` class to lock the repository explicitly, as follows: `##class(HS.FHIRServer.Repo).Lock()`. If you completely override an InterSystems IRIS method, remember to use the `Lock()` method to prevent conflicts.

<a id="HXFHIRINS_server_install_cli"></a>

### 3.3 Configuring a FHIR Server Using Command Line Options

You can use a command line configure an existing FHIR server.

To configure an existing FHIR server using the command line interface:

1. Open the InterSystems Terminal and change to your foundation namespace.
2. Run the following command:

  ```objectscript
   do ##class(HS.FHIRServer.ConsoleSetup).Setup()
  ```

3. Choose an option and then answer the questions as described in the sections below.

> [!NOTE]
> The **Create FHIRServer Endpoint** option is described in the [installation chapter](#HXFHIRINS_server_install_new_cli).

The following sections describe the command line configuration options for an existing FHIR server:

**Add a profile package to an endpoint**

Adds a FHIR package to an existing endpoint so it can support the package’s profiles, search parameters, and other conformance resources. The FHIR package (an NPM-like package) that contains the conformance resources must be uploaded before you can use this option. You can use the `Upload a FHIR Metadata Package` option to import the FHIR package. Some common packages, for example the US Core Implementation Guide, are already available.

Note that enabling a package triggers the system to re-index search tables.

**Display a FHIRServer Endpoint Configuration**

Displays the current configuration options of the FHIR server. To modify these configuration options, use the `Configure a FHIRServer Endpoint` option.

**Configure a FHIRServer Endpoint**

Allows you to configure the FHIR server endpoint by providing values for each configuration option. For a description of each configuration item, see [Configuring a FHIR Server](#HXFHIRINS_server_install_configure).

**Decommission a FHIRServer Endpoint**

Deletes a FHIR server endpoint, but retains the FHIR data that has been collected by the endpoint. The SQL tables containing the FHIR data are retained. If you want to delete the endpoint *and* all of the FHIR data, use the `Delete` `a FHIRServer Endpoint` option.

**Delete a FHIRServer Endpoint**

Deletes a FHIR server endpoint *and* deletes the endpoint’s FHIR data. If you want to delete the endpoint, but retain the FHIR data that has been collected by the endpoint, use the `Decommission a FHIRServer Endpoint` option.

**Update the CapabilityStatement Resource**

Updates the Capability Statement of the FHIR server. For more details, see [Modifying the Capability Statement](HXFHIRADM.md#HXFHIRADM_server_customize_arch_capability).

**Index new SearchParameters for an Endpoint**

When you add new search parameters to an *existing* endpoint using a published or custom package, FHIR clients can use the new parameter to retrieve resources added to the repository *after* you applied the package. However, resources that existed *before* you added the new search parameter will not be returned until you re-index the endpoint. If an endpoint has collected a large volume of FHIR data, this option can take a long time to run as it re-processes all existing resources.

**Upload a FHIR metadata package**

Used to import a FHIR package of JSON files that define conformance resources. You must use this option before the package can be applied to an endpoint. For information about preparing a custom FHIR package for uploading, see [Creating a Custom Package](HXFHIRADM.md#HXFHIRADM_server_customize_packages_custom).

**Delete a FHIR metadata package**

Deletes a package from the list of available packages that can be applied to an endpoint. This does not delete the FHIR package’s JSON files from your local system. You cannot delete packages that have been applied to an endpoint.

<a id="HXFHIRINS_server_install_reset"></a>

## 4 Resetting a FHIR Server

You can reset a FHIR server. This deletes all data from the server but leaves the server itself intact.

> [!NOTE]
> You can also reset a FHIR server using the [FHIR Server Management REST API](index.md).

Follow these steps to reset a FHIR server:

1. Open the **FHIR Server Management** page.

  Either of the following paths in the Management Portal will take you to the page:

  - Navigate to **Home** > **Health** (or **Home** > **HealthShare**) and click **FHIR** in the banner.
  - Navigate to **Home** > **Health** > *FHIRServerNamespace* > **FHIR Server Management**.
2. In the tile for the server associated with the desired endpoint, open the menu and choose **Reset**.
3. In the **Reset FHIR Data** dialog that appears, click **Execute**.

<a id="HXFHIRINS_server_install_delete"></a>

## 5 Deleting a FHIR Endpoint

You can use the **FHIR Server Management** page either to delete both the FHIR server endpoint and the associated the FHIR data, or to just decommission the endpoint and retain the FHIR data.

> [!NOTE]
> **•** You can [decommission a FHIR endpoint programmatically](#HXFHIRINS_server_install_program_configure) by calling the DecommissionInstance() method

of `HS.FHIRServer.Installer`.

- You can [uninstall a FHIR endpoint programmatically](#HXFHIRINS_server_install_program_configure) by calling the UninstallInstance() method of `HS.FHIRServer.Installer`.
- You can also delete or decommission a FHIR endpoint using the [FHIR Server Management REST API](index.md).
- If you prefer, you can use a [command-line interface](#HXFHIRINS_server_install_cli) to delete or decommission a FHIR server.

To delete or decommission a FHIR endpoint:

1. Open the **FHIR Server Management** page.

  Either of the following paths in the Management Portal will take you to the page:

  - Navigate to **Home** > **Health** (or **Home** > **HealthShare**) and click **FHIR** in the banner.
  - Navigate to **Home** > **Health** > *FHIRServerNamespace* > **FHIR Server Management**.
2. In the tile for the server associated with the desired endpoint, open the menu and choose **Delete**.
3. Decide whether to remove all data along with the endpoint, and select the corresponding radio button. The deletion options are:
  - **Remove all data from the repository, delete the endpoint and FHIR server.**
  - **Decommission FHIR endpoint, don’t remove data.**
4. Click **Execute**.

<a id="HXFHIRINS_server_install_validation"></a>

## 6 Configuring the Profile Validation Server

When you [create a FHIR endpoint](#HXFHIRINS_server_install_new), an external server named `FHIR_Validation_Server` is created to perform back-end functions related to profile validation.

This server requires a Java 11 development kit. If your *JAVA_HOME* environment variable does not point to a Java 11 directory, you can use the Management Portal as follows:

1. If necessary, install a supported Java 11 JDK. Make a note of the directory where it has been installed.
2. In the Management Portal, navigate to **System Administration** > **Configuration** > **Connectivity** > **External Language** **Servers**.
3. If the `FHIR_Validation_Server` is running, click **Stop**.
4. Enter edit mode by clicking **FHIR_Validation_Server**.
5. On the **Edit External Language Server** page, in the **Java Home Directory** field, enter the path to your Java 11 directory.
6. Click **Save**.
7. Restart the `FHIR_Validation_Server` by clicking **Start**.
8. To ensure good performance when you execute validation operations related to previously-imported profiles (including those that are automatically imported), in the Terminal application, [switch to your FHIR-enabled namespace](GTER.md#GTER_starting) and execute the following command:

  ```objectscript
  do ##class(HS.FHIRServer.Installer).InitializeProfileValidator()
  ```

> [!NOTE]
> Do not set the *JAVA_HOME* environment variable directly to enable the `FHIR_Validation_Server`; doing so could affect other applications and processes that may rely on the previous value of *JAVA_HOME*.
