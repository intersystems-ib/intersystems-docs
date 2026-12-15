---
id: HXFHIRADM
title: Administering a FHIR Server
product: IRISForHealth
version: 2026.3
release: Version 2026.2
doc_date: 2026-11-12
pages: 34
source_pdf: PDF/pdfs.zip!pdfs/pdfs/HXFHIRADM.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=HXFHIRADM"
stale_release: true
generated_by: pdf2md.py 1.0.0
---

# Administering a FHIR Server

## Contents

- [1 FHIR Profiles and Adaptations](#1-fhir-profiles-and-adaptations)
  - [1.1 Working with FHIR Packages](#HXFHIRADM_server_customize_packages)
    - [1.1.1 Creating Custom Packages](#HXFHIRADM_server_customize_packages_custom)
    - [1.1.2 Applying Packages to an Endpoint](#HXFHIRADM_server_customize_packages_apply)
    - [1.1.3 Package APIs](#HXFHIRADM_server_customize_profile_api)
  - [1.2 Custom Search Parameters](#HXFHIRADM_server_customize_searchParam)
  - [1.3 Extensions](#HXFHIRADM_server_customize_extensions)
- [2 FHIR Server Security](#2-fhir-server-security)
  - [2.1 Using Basic Authentication with a FHIR server](#HXFHIRADM_server_auth_basic)
    - [2.1.1 Adding Authorization Requirements](#HXFHIRADM_server_auth_basic_add)
  - [2.2 Using OAuth 2.0 with a FHIR Server](#HXFHIRADM_server_auth_oauth)
    - [2.2.1 Connecting a Server to an OAuth Server](#HXFHIRADM_server_auth_oauth_clientconfig)
    - [2.2.2 Creating and Editing Credentials](#HXFHIRADM_server_auth_oauth_credentials)
    - [2.2.3 Access Token Scopes and FHIR](#HXFHIRADM_server_auth_oauth_scopes)
    - [2.2.4 Configuring an OAuth Server for FHIR](#HXFHIRADM_server_auth_oauth_customize)
    - [2.2.5 Setting Up SMART on FHIR](#HXFHIRADM_server_auth_oauth_smart)
- [3 FHIR Server Auditing](#3-fhir-server-auditing)
- [4 FHIR Server Debugging](#4-fhir-server-debugging)
  - [4.1 Debugging the FHIR Server](#HXFHIRADM_server_debug)
  - [4.2 FHIR Server Logging](#HXFHIRADM_server_debug_log)
    - [4.2.1 Internal FHIR Server Logging](#HXFHIRADM_server_debug_log_internal)
    - [4.2.2 HTTP Request Logging](#HXFHIRADM_server_debug_log_http)
    - [4.2.3 FHIR Test Utility](#HXFHIRADM_server_debug_testUtility)
- [5 FHIR Server Maintenance](#5-fhir-server-maintenance)
  - [5.1 Enabling or Disabling a FHIR Server Endpoint](#HXFHIRADM_server_maintain_disable)
  - [5.2 Optimizing FHIR Server Search Performance](#HXFHIRADM_server_maintain_searchopt)
- [6 Customizing a FHIR Server](#6-customizing-a-fhir-server)
  - [6.1 Pre-Installation Subclassing](#HXFHIRADM_server_customize_arch_functionality_implement)
    - [6.1.1 Subclass Parameters](#HXFHIRADM_server_customize_arch_functionality_implement_params)
  - [6.2 Activating Custom Code](#HXFHIRADM_server_customize_activate)
  - [6.3 Customizing the Resource Repository](#HXFHIRADM_server_customize_arch_repo)
    - [6.3.1 Post-Processing Results](#HXFHIRADM_server_customize_arch_repo_results)
    - [6.3.2 Assigning Custom IDs to Resources](#HXFHIRADM_server_customize_arch_repo_ids)
  - [6.4 Modifying the Capability Statement](#HXFHIRADM_server_customize_arch_capability)
    - [6.4.1 Manually Updating Capability Statement](#HXFHIRADM_server_customize_arch_capability_retrieve)
    - [6.4.2 Overriding Capability Statement Methods](#HXFHIRADM_server_customize_arch_capability_override)

<a id="HXFHIRADM_server_customize"></a>

## 1 FHIR Profiles and Adaptations

The HL7® FHIR® standard is intended to be adapted for specific healthcare environments and implementations. At the core of these adaptations are FHIR *profiles*, which define the allowable fields of a specific resource. These profiles extend or constrain the resource definitions that are found in the base FHIR specification. Profiles and other FHIR artifacts are achieved through *conformance resources*; for example, profiles are defined by StructureDefinition resources, search parameters are defined by SearchParameter resources, codes are defined by ValueSet and CodeSystems resources, and so on.

In most cases, a complete, robust FHIR adaptation is defined by an *Implementation Guide*, which is a coherent collection of conformance resources that includes documentation explaining the adaptation-specific profiles and other artifacts. Most commonly, these Implementation Guides are distributed as NPM-like packages that are downloadable from distribution sites. In InterSystems products, you control what a FHIR server supports by adding a FHIR *package* of conformance resources to an endpoint, even when the package does not contain an entire Implementation Guide.

An InterSystems FHIR endpoint can support multiple FHIR packages. For example, a FHIR endpoint can support the package of the US Core Implementation Guide while simultaneously supporting a unique Patient profile or search parameter from a custom package. This allows FHIR clients to search and use resources that conform to all of the supported packages.

In adherence to the FHIR specification, an InterSystems FHIR server does not automatically verify whether a resource that it receives from a FHIR client conforms to a supported profile. The FHIR client asserts that a resource conforms to one or more profiles using the `meta` element of the resource, but the FHIR server does not check whether that assertion is true. A FHIR client can use the `_profile` search parameter to retrieve resources that claim to conform to a profile.

Because FHIR servers support variations of the core FHIR specification, it is important that FHIR clients be able to determine exactly what is acceptable and possible with the FHIR server. To meet this need, every FHIR server must provide a Capability Statement that identifies the APIs, FHIR operations, search parameters, and resources that it supports. FHIR clients can retrieve this Capability Statement with a call to `GET [EndpointBaseURL]/metadata`.

<a id="HXFHIRADM_server_customize_packages"></a>

### 1.1 Working with FHIR Packages

Within InterSystems products, a FHIR package is a collection of conformance resources, like StructureDefinitions and SearchParameters. In this way, packages contain the profiles for a healthcare environment. A package can contain the standard conformance resources for a version of FHIR or it can extend or constrain a version of FHIR for a specific purpose. These packages are distributed and imported as NPM packages of JSON files. The contents of a package can vary widely; it can be used to distribute a national Implementation Guide (for example, US Core) or be limited to a Patient profile that is unique to a health network. In some cases, you might need to configure an endpoint using a standard, published package that can be downloaded from a distribution site. In other cases, you might develop your own package that contains custom profiles and search parameters.

> [!NOTE]
> Because commonly-downloaded packages are often bigger, the webserver maximum file size must be set with an eye toward what packages will be downloaded. The minimum recommended size is 100 MB, but you might need a larger maximum. For example, the uncompressed FHIR R5 core packages can total over 90 MB and common packages such as US Core 6.1.0, R4 terminology, or FHIR extensions R4 typically range from 10 to 100 MBs.

If you need to work with packages programmatically, see [Package APIs](#HXFHIRADM_server_customize_profile_api).

<a id="HXFHIRADM_server_customize_packages_custom"></a>

#### 1.1.1 Creating Custom Packages

You can use a custom package to configure your FHIR endpoint to support a custom profile or search parameter. For example, to add a custom search parameter, define a SearchParameter resource in a JSON file on your local machine. Then, create a file called package.json in the same directory. At a minimum, this file must include the name, version, and dependencies of the package. For example, the package.json file might look like:

```json
{
  "name":"myorg.implementation.r5",
  "version":"0.0.1",
  "dependencies": {
    "hl7.fhir.r5.core":"5.0.0"
  }
}
```

Once you have JSON files with conformance resource definitions and a package.json file in a directory, you are ready to import the new package.

<a id="HXFHIRADM_server_customize_packages_apply"></a>

#### 1.1.2 Applying Packages to an Endpoint

When you [create a new FHIR endpoint](HXFHIRINS.md#HXFHIRINS_server_install_new), you can select a set of packages that the endpoint will support. Only those packages that have been imported are available when creating the endpoint; InterSystems products come with a few published packages already imported.

You can also apply new packages to an *existing* endpoint. To add a package to an existing endpoint:

1. In the Management Portal, navigate to **Home** > **Health** > *[MyFHIRNamespace]* > **FHIR Server Management**.
2. In the tile for the desired endpoint, open the menu and choose **Edit**.
3. If this namespace contains packages appropriate for the selected server, the **Custom Packages** dropdown is displayed. For example, if only packages dependent on FHIR R4 are available, this dropdown does not appear on a server configured for FHIR R3 or R5.

  In the **Custom Packages** dropdown, select the desired packages. If you do not see a desired package in the list, make sure you have imported it.

> [!NOTE]
> Adding one or more packages to the set of custom packages that are enabled for an endpoint triggers the system to re-index search tables when you save your changes.

4. Select **Save**.

<a id="HXFHIRADM_server_customize_profile_api"></a>

#### 1.1.3 Package APIs

If your implementation needs to work with packages directly without using the user interface, you can leverage the following API methods.

**Importing Packages**

The InterSystems FHIR server uses packages to determine which FHIR profiles and other assets it supports. While InterSystems products come with pre-loaded packages that correspond to base FHIR versions and popular Implementation Guides, you can also import new packages by specifying a directory that contains the JSON files that define conformance resources like StructureDefinition and ValueSet. For more information about FHIR packages, see [Working with Packages](#HXFHIRADM_server_customize_packages).

The API for importing a new package so it can be added to an endpoint is `HS.FHIRMeta.Load.NpmLoader.importPackages()`. For example, the following code would import a custom package:

```objectscript
do
##class(HS.FHIRMeta.Load.NpmLoader).importPackages($lb("C:\fhir-packages\node_modules\myorg.fhir.myPackage\"))
```

<a id="HXFHIRADM_server_customize_profile_api_list"></a>

**Listing Available Packages**

To obtain a list of the packages that have been imported into the namespace, use the `HS.FHIRMeta.Storage.Package.GetAllPackages()` method. For example, the following code displays the identifiers of the available packages:

```objectscript
 set packages = ##class(HS.FHIRMeta.Storage.Package).GetAllPackages()
 for i=1:1:packages.Count()
   { write packages.GetAt(i).id,! }
```

**Specifying a Package when Creating an Endpoint**

The `pPackageList` parameter of the `InstallInstance()` method allows you to specify the packages you want applied to a new endpoint. For more details, see [installing a FHIR server programmatically](HXFHIRINS.md#HXFHIRINS_server_install_program).

**Adding Packages to an Existing Endpoint**

If you need to add a package to an existing endpoint, you can leverage the `HS.FHIRServer.Installer.AddPackagesToInstance()` method. Note that enabling a custom package on an existing endpoint triggers the system to re-index search tables.

**Uninstalling a Package**

You can use `HS.FHIRMeta.Load.NpmLoader.UninstallPackage()` to remove a package from the FHIR server’s namespace if it is not a dependency of another package and has not been applied to an existing endpoint. Uninstalling a package does not delete the local JSON files that were used to import the package. You can determine the id of the package you want to uninstall by [Listing Available Packages](#HXFHIRADM_server_customize_profile_api_list). As an example, the call to uninstall a package might look like:

```objectscript
 do ##class(HS.FHIRMeta.Load.NpmLoader).UninstallPackage("myorg.r5@1.0.0")
```

<a id="HXFHIRADM_server_customize_searchParam"></a>

### 1.2 Custom Search Parameters

Adding a custom search parameter to an endpoint consists of creating a custom package with the SearchParameter resource and applying it to the endpoint. To complete the process:

- Use a text editor or third-party tool to create a SearchParameter JSON file.
- Put the JSON file and a `package.json` file into a file directory so it can be imported as a custom package. For details, see [Creating Custom Packages](#HXFHIRADM_server_customize_packages_custom).
- Import the package.
- [Apply the package](#HXFHIRADM_server_customize_packages_apply) to your endpoint.
- If you applied the package to an existing endpoint, the system will also re-index the endpoint.

<a id="HXFHIRADM_server_customize_extensions"></a>

### 1.3 Extensions

The FHIR server accepts a resource with extensions as long as it is well-formed according to the syntax for extensions defined by the base FHIR specification. In adherence to the FHIR specification, the FHIR server does not automatically verify whether those extensions are valid or conform to the profile specified in the resource’s `meta` field.

For information about adding custom search parameters for an extension, see [Custom Search Parameters](#HXFHIRADM_server_customize_searchParam).

<a id="HXFHIRADM_server_auth"></a>

## 2 FHIR Server Security

You can control which clients can make requests to the FHIR server and the interactions they can perform using the following:

- [InterSystems security strategies](#HXFHIRADM_server_auth_basic)
- [OAuth 2.0](#HXFHIRADM_server_auth_oauth)

<a id="HXFHIRADM_server_auth_basic"></a>

### 2.1 Using Basic Authentication with a FHIR server

By default, the FHIR server enforces basic authentication in which any user with credentials to an InterSystems product can access the FHIR server by including those credentials in the header of the REST call. In this security strategy, the user’s authorization within the InterSystems product is not a factor; any authenticated user can perform CRUD interactions on the FHIR server.

<a id="HXFHIRADM_server_auth_basic_add"></a>

#### 2.1.1 Adding Authorization Requirements

By adding authorization requirements to basic authentication, you can restrict server access to InterSystems users who are authorized to work with a specific security resource (which is unrelated to an HL7® FHIR® resource). In InterSystems security terms, only *users* who belong to *roles* that have *privileges* to the security *resource* are authorized to perform interactions on the server. Users with a Write privilege to the required security resource can perform create, delete, update, and conditional update interactions on the FHIR server. Users with a Read privilege to the security resource can perform all interactions except the ones that require write access.

> [!NOTE]
> FHIR transactions are recursive. If a transaction request contains both read and write interactions, a user must hold Write privileges.

The following is a basic overview of how to create a security resource, assign privileges to the security resource for a role, and assign users to the role. For a detailed description of InterSystems authorization, see the Authorization Guide; for an introduction to security, see About InterSystems Security.

1. To create the security resource that controls whether users are authorized to perform interactions on the server, open the Management Portal and navigate to **Home** > **System Administration** > **Security** > **Resources**. Setting the **Public** **Permission** to Read allows all authenticated users to perform Read interactions on the server. For more information, see Create or Edit a Resource.
2. To create a role that will have privileges to the security resource, navigate to **Home** > **System Administration** > **Security** > **Roles**. Most commonly, there will be two roles, one for users who should have Read access and another for users who should have Write access. For more information, see Create Roles.
3. To grant privileges to a role:
  a. Click **Add** in the **Privileges** section of the role’s **General** tab.
  b. Select the security resource that will control server authorization, and click **OK**.
  c. Click **Edit** next to the new Privilege.
  d. Select the permissions you want the role to have for the security resource.

For more information, see Give New Privileges to a Role.

4. Now that you have a role that has permissions to the security resource, select the **Members** tab and add the users that you want to have those permissions. For more information, see Assign Users or Roles to the Current Role.

**2.1.1.1 Configuring a FHIR Server to Require a Security Resource**

Once you have created or chosen the security resource that will control a user’s ability to perform FHIR interactions, configure the server to require this security resource in one of the following ways:

**Adding a Security Resource to a FHIR Server Using the Management Portal**

Navigate to the [FHIR Server Management page](HXFHIRINS.md#HXFHIRINS_server_install_configure), and under [FHIR Server Authorization Settings](HXFHIRINS.md#HXFHIRINS_server_install_configure_advanced_auth), select a security resource. The management portal only allows you to add a security resource to an existing FHIR server.

**Adding a Security Resource to a FHIR Server Using the REST API**

In the [FHIR Config REST API](index.md), set the value of *endpoint.service_config_data.required_resource* to identify the chosen security resource:

- using the **POST /endpoint** method when creating a *new* FHIR server.
- using the **PUT /endpoint** method when adding a security resource to an *existing* FHIR server.

**Adding a Security Resource to a FHIR Server Programmatically**

In the terminal or using a custom method, in the namespace of an existing FHIR server:

```objectscript
 set config = ##class(HS.FHIRServer.ServiceAdmin).GetInstanceConfigData(serviceId)
 set config.Resource = "my_resource"
 do ##class(HS.FHIRServer.ServiceAdmin).SetInstanceConfigData(serviceId,config)
```

Where *my_resource* indicates the chosen security resource, and *serviceID* identifies the desired endpoint.

**Adding a Security Resource to a FHIR Server Using the Command Line Interface**

```objectscript
 do ##class(HS.FHIRServer.ConsoleSetup).Setup()
```

Using option 4 **Configure a FHIRServer Endpoint** set the value of *RequiredResource* to identify the chosen security resource.

<a id="HXFHIRADM_server_auth_oauth"></a>

### 2.2 Using OAuth 2.0 with a FHIR Server

You can set up your FHIR server as an *OAuth 2.0 resource server*. This allows the FHIR server to reject a client FHIR request unless the client presents a valid access token that it obtained from an OAuth 2.0 *authorization server*. A FHIR request’s access token is checked twice, once by the REST handler and again when it reaches the FHIR server’s internal Service. Because the access token is enforced when the request reaches the REST handler, the token has already been validated when it enters an interoperability production (if the FHIR server has been configured to use a production).

The REST handler and the Service use the same class to validate the token, which is the class specified by the `OAuth2TokenHandlerClass` parameter of the server’s Interactions class.

The FHIR server’s default `OAuth2TokenHandlerClass` is `HS.FHIRServer.Util.OAuth2Token`. This default token handling class enforces access as described in [Access Token Scopes](#HXFHIRADM_server_auth_oauth_scopes) to ensure SMART on FHIR compatibility.

> [!IMPORTANT]
> If you are using an InterSystems IRIS for Health OAuth 2.0 authorization server (InterSystems OAuth server) to issue authorization tokens for your FHIR server, configure your OAuth 2.0 server to use or extend the classes in the `HS.HC.OAuth2.Server` package, as described in [Configuring an OAuth Server for FHIR](#HXFHIRADM_server_auth_oauth_customize). Doing so ensures that the OAuth server behaves as expected by the FHIR server’s default token handing class.

If your InterSystems OAuth server is on the same instance as your FHIR server, you can invoke the ConfigureInternalOAuthClients() method of the `HS.HC.OAuth2.Client.Installer` class to quickly set up client configurations.

From the point of view of an OAuth authorization server, a FHIR resource server is a *client*. You can use the **OAuth FHIR** **Client Quickstart** in the Management Portal to connect your FHIR *resource serve*r to any OAuth 2.0 *authorization server*, as follows:

Prerequisites:

- If you have not already done so, you must configure the Network Host Name before executing these steps.
- If you wish to use an internal OAuth server, you must first set up secure communication. For details, see Setting Up Secure Communication for a Foundation Production.

Instructions:

1. In the Management Portal, navigate to **Home** > **Health** > **FHIR** (or **Home** > **Health** > *foundationNamespace* > **FHIR Server** **Management**).
2. Click **OAuth FHIR Client Quickstart** in the left-hand navigation bar.
3. Choose whether to use an existing FHIR server or to create a new one, by clicking the tile that matches your choice, then click **Next**.
4. Identify the desired FHIR server by doing one of the following:
  - If you chose to create a new FHIR server, complete the **Create New FHIR Server** form. For field help, see [Installing a FHIR Server](HXFHIRINS.md#HXFHIRINS_server_install_new). Then click **Next**.
  - If you chose to use an existing FHIR server, choose the desired **Namespace** and FHIR server **URL** from the dropdowns in the **Use an Existing FHIR Server** form, then click **Next**.
5. Connect your selected FHIR server to an OAuth server by clicking the tile that matches your choice, then click **Next**.

> [!NOTE]
> To use an internal OAuth server you must have previously set up secure communication.

6. **Note:** This step is needed only if you chose an external OAuth Server.

  Enter the issuer endpoint, then click **Test**. The system now tests to see whether the issuer endpoint is discoverable. This verifies the identity of the issuer endpoint as an OAuth 2.0 server. When the test has succeeded and the **Next** button appears, click **Next**.

7. Review the selections you have made. To confirm your selections, click **Confirm**.
8. Upon success, your OAuth server is associated with your FHIR resource server, and a list of configurations is displayed. If something goes wrong, you will instead see a list of the errors that occurred. You can use the **Back** button and edit configuration choices to eliminate errors.

<a id="HXFHIRADM_server_auth_oauth_clientconfig"></a>

#### 2.2.1 Connecting a Server to an OAuth Server

You can use the **OAuth Clients** configuration interface to interoperate with any type of server that is protected by an OAuth server. This interface allows an administrator to configure an OAuth client to be used by a FHIR resource server (handling requests and validating scopes), or as an authenticated client wishing to authorize with an OAuth server (e.g. for making requests exernally to any OAuth-protected resource server. This is the Bulk FHIR use case).

1. To use the **OAuth Clients** configuration interface, in the Management Portal, navigate to **Health->***[your foundation* *namespace]***->FHIR Server Management->Security Configuration->OAuth Clients**.

  To use the **OAuth Clients** configuration interface in the cloud, launch your service and click the **Security Configuration** menu in the left-hand menu, then choose **OAuth Clients**.

2. In the **OAuth Clients** table, click the pencil-shaped **Edit** icon in the row for the client you wish to edit.
3. Make your edits in the edit window, then click **Save**.

  To revert to the previous state, eliminating your changes instead, click **Reset**. To cancel and close the editor, click **Cancel**.

<a id="HXFHIRADM_server_auth_oauth_credentials"></a>

#### 2.2.2 Creating and Editing Credentials

If you are using the cloud version of InterSystems FHIR and your production uses **HTTP Credential ID** or **X-API Key Credential** to authenticate between the OAuth server and a FHIR service such as Bulk FHIR, you will need appropriate credentials. You can set these up as follows:

1. In the FHIR service, choose the **Security Configuration** icon from the left-hand menu, then choose **Credentials**.
2. From the drop-down menu, choose the namespace in which you wish to manage credentials.

> [!NOTE]
> If you do not see your desired namespace in the list, you may require additional permissions. You must have read permission for the database associated with a namespace to see that namespace in the list.

3. To create a new set of credentials, click **New**, and specify **Name**, **Username**, and **Password**.
4. To save the new credentials, click **Save**. To cancel, click **Cancel**.

The process to edit an existing set of credentials is similar, but instead of clicking **New**, you will click the **Edit** icon associated with the credentials you wish to modify.

> [!NOTE]
> When editing a set of credentials, you cannot edit the **Name** field. If this field is incorrect, you can delete the credentials by clicking the associated **Delete** icon, then create new credentials with the correct name.

<a id="HXFHIRADM_server_auth_oauth_scopes"></a>

#### 2.2.3 Access Token Scopes and FHIR

> [!NOTE]
> Although `read`/`write` syntax is supported, permissions are best specified using SMART on FHIR v2-style syntax. See [the HL7 specification](https://hl7.org/fhir/smart-app-launch/scopes-and-launch-context.html#scopes-for-requesting-fhir-resources) for details.

This section explains how the FHIR server enforces the scopes of an OAuth 2.0 access token that is passed along with a request.

If your FHIR server needs to interpret scopes differently, you need to [customize the FHIR server](#HXFHIRADM_server_customize_arch) and override the `OAuth2TokenHandlerClass` parameter to specify your custom token handling class.

Access tokens can have the following scopes:

- *Patient resource* scopes (`patient`) limit authorization to resources related to the patient specified in the patient context claim. They are likely to be used, for example, when a patient is looking at their data through a web portal.
- *User resource* scopes (`user`) allow access to view or manipulate FHIR resource types that the particular user is authorized to access. This kind of authorization is subject to any implementation-specific authorization processing (for example, consent).
- *System* scopes (`system`) represent external systems. They are used to facilitate system-to-system interactions such as bulk data extracts.

> [!NOTE]
> When a FHIR interaction is authorized by `patient` or `user` resource scopes, it should be subject to any additional implementation-specific processing (such as consent) that may be in use. This type of additional processing is not expected for interactions authorized by `system` scopes.

**Fine-grained Scopes**

  You can restrict authorization to a resource type so that it grants access only to a subset of resources of that type. For example, rather than authorizing access to all Observation resources, you can authorize access only to Observation resources that belong to the laboratory category. To do so, add a query string suffix to a scope, starting with a question mark (?) and followed by a fhir query string. For example:

  `patient/Observation.rs?category=http://terminology.hl7.org/CodeSystem/observation-category|laboratory`

  This example uses the Observation resource type `category` parameter.

> [!NOTE]
> You can mix fine-grained scopes with resource-level scopes.

  General syntax to create a fine-grained scope is:

  `<scope_type>/<resource>.<permission>?<fhir_query_string>`

  - `<scope_type>` – the type of scope in use; possible values are `patient`, `user`, and `system`.
  - `<resource>` – the main resource type. For example `patient/Observation`. You can use an asterisk character (*****) as a wildcard value.
  - `<permission>` – SMART-on-FHIR style “cruds” permissions to be granted. For example, `.rs` grants read and search permissions. For details about SMART-on-FHIR “cruds” permissions, see [Scopes for requesting FHIR Resources](https://hl7.org/fhir/smart-app-launch/scopes-and-launch-context.html#scopes-for-requesting-fhir-resources) in the HL7 FHIR specification. You can use an asterisk character (*****) as a wildcard value.
  - `<fhir_query_string>` – the fhir query string detailing the subset of resources for the specified resource type. For example, `category=http://terminology.hl7.org/CodeSystem/observation-category|laboratory` limits access to laboratory observations.

    *Interactions Support*

  - Fine-grained scopes are supported for `read`, `create`, `update`, `search`, and `delete` interactions.
  - Fine-grained scopes are not supported for `history` and `vread`.
  - See the [interaction tables in the HL7 FHIR specification](https://hl7.org/fhir/http.html) for details about interactions.

    *Incompatible Search Parameters* The following search parameters are valid for general FHIR searches, but are incompatible with fine-grained scopes. These search parameters are considered invalid, and will cause the entire FHIR request to be rejected with a 401 Unauthorized status:

  - `_include` and `_revinclude`
  - `_summary=count`
  - `_count=0`
  - `_maxresults`
  - `_type` unless the resource type on the scope is the wildcard (`*`).

    The following search parameters will be silently ignored:

  - `_sort`
  - `_count` for values other than `0`
  - `_summary` for values other than `count`
  - `_total`
  - `_elements`

> [!NOTE]
> The `$find` and `$update-functional` operations honor fine-grained scopes only on the List resource type.

    See [the SMART App Launch Implementation Guide](https://hl7.org/fhir/smart-app-launch/scopes-and-launch-context.html#finer-grained-resource-constraints-using-search-parameters) for the full specification of SMART-on-FHIR fine-grained scopes.

**Basic Processing**

    The access token that accompanies a request must include at least one scope (system, patient resource, or user resource), or else the request is rejected with an HTTP 403 error. If multiple scopes are present, the union of the scopes is evaluated. For example, if both user resource and patient resource scopes are present, all scopes are potentially evaluated, until any of them authorizes the current FHIR interaction, or until none of them does.

**Patient Resource Scope / Patient Context Value**

    If an access token includes a patient resource scope, it must also include a patient context value (also known as “launch context”) that is the Patient resource ID. This patient context value provides access to the specified Patient and its related resources. In most cases, the patient resource scope must provide explicit access to a related resource. For example, if the patient context value is `1234`, and the patient resource scope is `patient/Observation.cruds`, the FHIR server can grant access to an Observation that references the Patient with the id `1234`. In this case, `patient/Observation.cruds` (or another scope granting access to Observations) is required. As an exception to this requirement, a FHIR client can access a resource that is shared among multiple Patients without obtaining a patient resource scope that is specific to that resource. For example, if the scope is `patient/Patient.rs`, then a client can access an Organization referenced by the Patient without having a scope `patient/Organization.rs`.

    To obtain the patient context value from the access token, the FHIR server examines the `patient` property of the access token.

**Search**

    The FHIR server handles search requests accompanied by a valid access toke in the following manner:

  - If [filtered searching is enabled](HXFHIRINS.md#HXFHIRINS_server_install_configure_advanced_auth), only permitted resources are returned. The generated SQL queries will only select those resources your scopes allow.
  - If filtered searching is disabled, the FHIR query will be generated without considering the scopes. If all resources in the results set are permitted by the scope and context, the response includes the full results set. If any resources are not permitted, the response is a 403 Forbidden error.
    - If a query uses both fine-grained scopes and chaining, the search will not be performed; instead, the response will be a 403 Forbidden error.
    - The search resource type must be allowed by the patient scopes.
    - If the search resource type is *not* Patient, reference search parameter values must indicate a Patient resource that is *in the patient context*.</para>
    - If `_include` and <literal>_revinclude</literal> parameters are present they must indicate only pulling in resources that are allowed by the scopes
    - For a Patient search, any <literal>_id</literal> value must match the patient context value.

`$everything`

If [filtered searching is enabled](HXFHIRINS.md#HXFHIRINS_server_install_configure_advanced_auth), only those search results that are permitted by the scope and context are provided; results that are not permitted are omitted from the provided results set.

If filtered searching is disabled, requests for the Patient or Encounter `$everything` operation must include an access token that has read access to all of the resources that might be returned by the request. If a resource is encountered in the compartment that is not covered by the scope, then the entire request is rejected with an HTTP 403 Forbidden error.

The practical application of this requirement is:

- If a `_type` operation query parameter is specified, then the scope must include read access to all of the resource types requested.
- If no types are specified and the access token is using a patient resource scope, it should have a `patient/*.rs` or `patient/*.cruds` scope in order to return any resource encountered in the compartment.
- If no types are specified and the access token is using a user resource scope, it should have a `user/*.rs` or `user/*.cruds` scope in order to return any resource encountered in the compartment.

`$lastn`

The `$lastn` operation is specific to the Observation resource type. It supports `_include` and `_revinclude`.

When [filtered searching is enabled](HXFHIRINS.md#HXFHIRINS_server_install_configure_advanced_auth), only those search results that are permitted by the scope and context are provided; results that are not permitted are omitted from the provided results set. When filtered searching is disabled, if the results set includes any resources that are not permitted, the response will be a 403 Forbidden error.

<a id="HXFHIRADM_server_auth_oauth_customize"></a>

#### 2.2.4 Configuring an OAuth Server for FHIR

You can configure the InterSystems IRIS for Health OAuth 2.0 authorization server (InterSystems OAuth server) by defining custom classes which implement its behavior. If you are using an InterSystems OAuth server to issue tokens for a FHIR server, InterSystems provides the following implementation classes, which extend the default classes in the %OAuth.Server package to implement compatibility with the FHIR server’s default token handling class:

Function Class Name

Authenticate Class `HS.HC.OAuth2.Server.Authenticate`

Validate User Class `HS.HC.OAuth2.Server.Validate`

Session Maintenance Class `HS.HC.OAuth2.Server.Session`

Generate Token Class `HS.HC.OAuth2.Server.Generate` *

Revoke Token Class `HS.HC.OAuth2.Server.Revoke`

* Extends `%OAuth2.Server.JWT`.

To quickly set up an InterSystems OAuth server on your instance which uses these classes, you can issue the following Terminal command:

```objectscript
 do ##class(HS.HC.OAuth2.Server.Installer).ConfigureInternalOAuthServer()
```

The normal token request process includes the Patient and Encounter contexts in the access token when those contexts are requested. To determine the presence or absence of a particular context in an access token, you can use either the `GetIntrospection()` method of the `%SYS.OAuth2.AccessToken` class or the `ValidateJWT()` method of the `%SYS.OAuth2.Validation` class.

If you want to further customize the behavior of the InterSystems OAuth server for use with your FHIR server, implement classes which extend these `HS.HC.OAuth2.Server` classes.

<a id="HXFHIRADM_server_auth_oauth_smart"></a>

#### 2.2.5 Setting Up SMART on FHIR

You can set up your FHIR server to be compatible with SMART on FHIR client applications.

**Prerequisite**

You must have an OAuth server that is configured to issue tokens as described in [the SMART on FHIR specification](https://docs.smarthealthit.org/).

For information about how to configure an InterSystems IRIS for Health OAuth 2.0 server, see Using InterSystems IRIS as an OAuth 2.0 Authorization Server. Ensure that the OAuth 2.0 server is using or extending the classes listed in [Configuring the OAuth Server](#HXFHIRADM_server_auth_oauth_customize).

For information about how the FHIR server enforces access token scopes, see [Access Token Scopes](#HXFHIRADM_server_auth_oauth_scopes).

1. Configure a FHIR server, following the instructions in [Installing and Configuring a FHIR Server](HXFHIRINS.md#HXFHIRINS_server_install_new).
2. Create a *client definition* that registers your FHIR server as a *resource server* to your OAuth 2.0 server, as described in [OAuth 2.0 Authentication](#HXFHIRADM_server_auth_oauth). Be sure to specify the following for your FHIR server’s client configuration:

  **Application name** Enter the local name of the client application.

  **Client name** Enter the global name to be used for dynamic

  registration.

  **Description** Enter a description of the server.

  **Enabled** Check this box.

  **Client Type** Check the **Resource server** radio button.

  **SSL/TLS configuration** From this dropdown, select the same SSL option

  you selected previously.

  **Authentication Type** Choose the **basic** radio button.

  In the cloud version, create a *client definition* that registers your FHIR server as a *resource server* to your OAuth 2.0 server as described in [Configuring OAuth Clients for the Bulk FHIR Coordinator](HXFHIRBulk.md#HXFHIRBulk_oauth_client_config_cloud). Be sure to specify the following for your FHIR server’s client configuration:

  **Issuer Endpoint** Choose the issuer endpoint from the dropdown.

  **Client Application Name** Enter the local name of the client application.

  **Client name** Enter the global name to be used for dynamic

  registration.

  **Description** Enter a description of the server.

  **Enabled** Check this box.

  **Client Type** Check the **Resource server** radio button.

  **TLS configuration** From this dropdown, select the same SSL option

  you selected previously.

  **Auth Type** Choose the **basic** radio button.

  When you finish filling out the form, save your configuration options by clicking **Dynamic Registration and Save**.

3. Configure the FHIR server to use the name in the OAuth 2.0 client registration, as follows:
  a. Navigate to **Home** > **Health > FHIR**.

    If you are using the cloud version, open your FHIR server service.

  b. In the tile representing your FHIR server, open the menu and choose **Edit**.
  c. Under **FHIR Server Authorization Settings**, in the **OAuth Client Name** dropdown, choose the `Client name` that you assigned the FHIR resource server in the step above.
  d. Click **Save**.

<a id="HXFHIRADM_server_audit"></a>

## 3 FHIR Server Auditing

The following FHIR-related events, which occur when accessing a FHIR endpoint with an OAuth token, can be logged in the audit log:

**Login**

Generated from any valid requests against the FHIR Server.

- Event Type

  `%Login`

- Description

  `FHIRServer <endpoint> login`

- Event Data

  `<HTTP METHOD>:<REQUEST URL>` `Token: {<bearer token>}`

  The `Token` block is optional, included only if available.

  Audit logging for Login events is disabled by default.

**Login Failure**

  Generated from any unauthenticated requests against the FHIR Server (returning 401 status).

- Event Type

  `%Login`

- Description

  `FHIRServer <endpoint> login failure`

- Event Data

  `<HTTP METHOD>:<REQUEST URL>` `Failure Reason: <failure reason>` `Token: {<bearer token>}`

  The `Token` block is optional, included only if available.

  Audit logging for Login Failure events is enabled by default.

**Access Denied**

  Generated from any unauthorized requests against the FHIR Server (returning 403 status).

- Event Type

  `%Security`

- Description

  `FHIRServer <endpoint> access denied`

- Event Data

  `<HTTP Method>:<REQUEST URL>` `Failure Reason: <failure reason>` `Token: {<bearer token>}`

  The `Token` block is optional, included only if available.

  Audit logging for Access Denied events is enabled by default.

> [!NOTE]
> You change the enablement status of audit logging events at **System > Security Management > System Audit Events**. For full details of InterSystems IRIS audit logging, see Auditing.

<a id="HXFHIRADM_server_debugMaintain"></a>

## 4 FHIR Server Debugging

InterSystems provides a debug mode and logging to help debug a FHIR server during development

<a id="HXFHIRADM_server_debug"></a>

### 4.1 Debugging the FHIR Server

Putting the FHIR server in debug mode helps solve problems during development and can temporarily eliminate the need to authenticate HL7® FHIR® requests. You can configure the following debugging parameters:

- **New Service Instance** — Instantiates a new Service object for every FHIR request. Set this option when making changes to your custom [architecture classes](HXFHIROVW.md#HXFHIROVW_server_arch), such as your Interactions and InteractionsStrategy subclasses.
- **Include Tracebacks** — When a FHIR request incurs an Internal Server Error, the FHIR server includes a stack trace in the returned OperationOutcome resource.

To configure the debugging parameters in a Terminal, follow these steps:

1. In a Terminal, in your Foundation namespace, execute the following command:

  ```objectscript
   do ##class(HS.FHIRServer.ConsoleSetup).Setup()
  ```

2. Choose option 6: **Configure a FHIRServer Endpoint**.

<a id="GENSYM__1"></a>

3. When prompted, specify the desired endpoint.
4. In the **Edit CSP Application Configuration** section, you can accept the defaults.
5. In the **Edit FHIRService Configuration** section, set a value for `DebugMode`, according to the table below:

**Table 4–1: DebugMode Values**

  *Value* *New Service Instance* *Include Tracebacks*

  `0` Disabled Disabled

  `1` Disabled Enabled

  `2` Enabled Disabled

  `3` Enabled Enabled

> [!NOTE]
> If you prefer, you can configure the debugging parameters using the [PUT /endpoints/{serviceid} API](https://docs.intersystems.com/irisforhealth20253/csp/docbook/fhir-config-rest-api/index.html#/Endpoints/UpdateEndpoint). In the query body, inside the `service_config_data` block, set the value of `debug_mode`, using the values in the *DebugMode Values* table:

  `{` `...` `"service_config_data":{` `...` `"debug_mode":<value>` `}` `...` `}`

<a id="HXFHIRADM_server_debug_log"></a>

### 4.2 FHIR Server Logging

The FHIR server provides two types of logging:

- [Internal FHIR Server Logging](#HXFHIRADM_server_debug_log_internal) — Provides information about how the FHIR server architecture is processing FHIR requests, including which class methods are being called.
- [HTTP Request Logging](#HXFHIRADM_server_debug_log_http) — Provides information about the HTTP requests coming from REST clients to the FHIR server.

<a id="HXFHIRADM_server_debug_log_internal"></a>

#### 4.2.1 Internal FHIR Server Logging

The FHIR server provides basic logging information about how the architecture is processing the FHIR requests being received by the server, including which class methods are being called, SQL-related messages, and how `_include` searches are being handled. To enable this type of logging:

1. Open the InterSystems Terminal.
2. Navigate to the FHIR server’s namespace. For example, enter:

  ```objectscript
   set $namespace = "FHIRNamespace"
  ```

3. Create a global, `^FSLogChannel`, that specifies what type of logging information should be stored. The syntax for creating the global is:

  ```objectscript
   set ^FSLogChannel(channelType) = 1
  ```

  Where *channelType* is one of the following:

  - `Msg` — Logs status messages.
  - `SQL` — Logs SQL-related information.
  - `_include` — Logs information related to searches that use the `_include` and `_revinclude` parameters.
  - `all` — Logs all three types of information.

For example, to enable logging for all types of information, enter:

```objectscript
 set ^FSLogChannel("all") = 1
```

> [!NOTE]
> To switch to a new type of logging information (for example, from `Msg` to `SQL`), kill the existing `^FSLogChannel` global before setting it again with the new *channelType*.

**4.2.1.1 Viewing the Log**

Once logging for the FHIR server architecture is enabled, the log entries are stored in the `^FSLOG` global. To use the Management Portal to view the log, navigate to **System Explorer** > **Globals** and view the `FSLOG` global (not `FSLogChannel)`. Make sure you are in the FHIR server’s namespace.

Each node of the global is structured like:

`CurrentMethod^CurrentClass|LogType|LogMessage`

For example, a log entry in a node of the `^FSLOG` global might be:

`"runQuery^HS.FHIRServer.Storage.JsonAdvSQL.Interactions|SQL|Parameters: (2)"`

**4.2.1.2 Disabling Logging**

To disable logging for the FHIR server architecture, simply kill the `^FSLogChannel` global or set it to `0`. For example, you can enter the following in the Terminal:

```objectscript
 kill ^FSLogChannel
```

<a id="HXFHIRADM_server_debug_log_http"></a>

#### 4.2.2 HTTP Request Logging

When HTTP request logging is enabled, the REST handler that is receiving requests from FHIR clients writes information about each HTTP request to the `ISCLOG` global. To enable this type of logging:

1. Open the InterSystems Terminal.
2. From any namespace, enter the following commands to configure the global `^%ISCLOG` to start logging HTTP requests:

  ```objectscript
   set ^%ISCLOG=5
   set ^%ISCLOG("Category","HSFHIR")=5
   set ^%ISCLOG("Category","HSFHIRServer")=5
  ```

  Note that the global you use to configure logging (`^%ISCLOG`) has a different name than the global to which the logging information is written (`^ISCLOG`).

**4.2.2.1 Viewing the Log**

Once logging for HTTP requests is enabled, the log entries are stored in the `^ISCLOG` global, which is located in the `%SYS` namespace.

To use the Management Portal to view the log, navigate to **System Explorer** > **Globals** and view the `ISCLOG` global (not `%ISCLOG)`. Make sure you are in the `%SYS` namespace.

**4.2.2.2 Disabling Logging**

To disable HTTP request logging, open the Terminal and enter the following command:

```objectscript
 set ^%ISCLOG=1
```

This turns off logging except for exceptional events such as errors. For a detailed description of ^%ISCLOG, see Enabling and Disabling Logging.

<a id="HXFHIRADM_server_debug_testUtility"></a>

#### 4.2.3 FHIR Test Utility

The FHIR Test Utility that appears in the Management Portal (**Health** > **FHIR Test Utility**) does not work with the current FHIR architecture. It still works with the legacy FHIR technology.

<a id="HXFHIRADM_server_maintain"></a>

## 5 FHIR Server Maintenance

<a id="HXFHIRADM_server_maintain_disable"></a>

### 5.1 Enabling or Disabling a FHIR Server Endpoint

While maintaining a FHIR server that is in production, it may become necessary to stop processing HL7® FHIR® requests to the endpoint, and then re-enable the request processing for the endpoint when the maintenance is complete.

> [!NOTE]
> Sometimes when you seek to modify the FHIR server, you may find the repository locked. This is normal: All InterSystems IRIS API methods lock the repository, and the repository can also be locked explicitly using the `##class(HS.FHIRServer.Repo).Lock()` method. If the repository is locked, you will have to wait until the other agent releases it.

To stop or restart an endpoint:

1. In the Management Portal, navigate to **Home** > **Health** > *foundationNamespace* > **FHIR Server Management**.
2. In the tile for the desired FHIR server, click the menu icon.
3. To stop processing for an endpoint and reject requests, select **Disable**.
4. To make the FHIR server’s endpoint available for processing requests, select **Enable**.

<a id="HXFHIRADM_server_maintain_searchopt"></a>

### 5.2 Optimizing FHIR Server Search Performance

For a FHIR server that uses or extends the Resource Repository, you can optimize the performance of [search interaction](HXFHIRSTD.md#HXFHIRSTD_search) responses by running the Tune Table utility on the SQL search tables generated for that endpoint. By default, the names of these tables begin with `HSFHIR`. You can also set custom selectivity values for these tables manually.

When you install a new FHIR server that uses or extends the Resource Repository, a set of default selectivity values are assigned to searchable elements based on the element’s data type. These default selectivity values allow the server to select more efficient query plans when it retrieves resources in response to a search request. Selecting prospective results by beginning with the most selective query parameter minimizes the number of resources each subsequent selection operation must evaluate.

For example, consider the following search request:

`GET [base]/Patient?family=halifax&gender=male` Probably, the Resource Repository contains fewer patients with the family name Halifax than patients who are male. Therefore, it is probably most efficient to find the Patients with the family name Halifax first, because then the operation to find males will only have to search through the small subset of patients named Halifax.

If you have upgraded to this version from a version prior to 2023.1 and you are using a preexisting FHIR server, you can set these default selectivity values for your search operations using the SetDefaultSearchTableSelectivities() method. Invoke this method in the Terminal, providing the relative path for your FHIR endpoint, as in the following example:

```text
do
##class(HS.FHIRServer.Storage.SearchTableBuilder).SetDefaultSearchTableSelectivities("/csp/healthshare/hsods/fhir/r5")
```

However, for most preexisting FHIR servers, selectivity values generated by Tune Table are more useful than the default selectivity values set by this method.

> [!IMPORTANT]
> The SetDefaultSearchTableSelectivities() method overwrites all existing optimizations made manually or using the Tune Table utility.

<a id="HXFHIRADM_server_customize_arch"></a>

## 6 Customizing a FHIR Server

When using a FHIR server, there are two strategies for customizing the behavior of the FHIR server. Like legacy HL7®

FHIR® technology, you can use logic in [interoperability productions](HXFHIRPROD.md#HXFHIRPROD_production) to modify the server’s behavior. However, you also have the option of customizing the architecture of the FHIR server to implement custom functionality. This option is important because a FHIR server that does not use an interoperability production can be significantly faster than one that does.

When customizing the server architecture, you are most commonly extending the [Resource Repository](HXFHIROVW.md#HXFHIROVW_storage_json), only customizing those parts of the server that are unique to your environment. In more rare cases, you may need to write an entirely custom backend for the FHIR server; the FHIR server’s architecture gives you the flexibility to do this. Regardless of whether you are extending the Resource Repository or writing a custom backend, the process of customizing the FHIR server starts with [pre-installation subclassing](#HXFHIRADM_server_customize_arch_functionality_implement).

Some behavior of the FHIR server is controlled through configuration options that do not require customization of the architecture. For details about these options, see [Configuring a FHIR Server](HXFHIRINS.md#HXFHIRINS_server_install_configure).

As you customize your FHIR server, you can update the server’s Capability Statement. For details, see [Modifying the Capability Statement](#HXFHIRADM_server_customize_arch_capability).

<a id="HXFHIRADM_server_customize_arch_functionality_implement"></a>

### 6.1 Pre-Installation Subclassing

Customizing a FHIR server begins with using an IDE to subclass the [architecture](HXFHIROVW.md#HXFHIROVW_server_arch) and define a few parameters. Because the InteractionsStrategy is specified during installation, this step must occur *before* the server’s endpoint is created by the installation process.

Most commonly, your FHIR server is extending the architecture of the Resource Repository. In these cases, open an IDE and subclass:

- `HS.FHIRServer.Storage.JsonAdvSQL.Interactions`
- `HS.FHIRServer.Storage.JsonAdvSQL.InteractionsStrategy`
- `HS.FHIRServer.Storage.JsonAdvSQL.RepoManager`

If you are writing an entirely custom backend for your FHIR server instead of using the Resource Repository, subclass the architecture superclasses: `HS.FHIRServer.API.Interactions`, `HS.FHIRServer.API.InteractionsStrategy`, and `HS.FHIRServer.API.RepoManager`.

<a id="HXFHIRADM_server_customize_arch_functionality_implement_params"></a>

#### 6.1.1 Subclass Parameters

After using an IDE to create your Interactions, InteractionsStrategy and RepoManager subclasses, you must modify the following parameters of the InteractionsStrategy and RepoManager.

| Superclass | Subclass Parameters |
| --- | --- |
| HS.FHIRServer.API.InteractionsStrategy | • StrategyKey — Specifies a unique identifier for<br>the InteractionsStrategy.<br>• InteractionsClass — Specifies the name of<br>your Interactions subclass. |
| HS.FHIRServer.API.RepoManager | • StrategyClass — Specifies the name of your<br>InteractionsStrategy subclass.<br>• StrategyKey — Specifies a unique identifier for<br>the InteractionsStrategy. Must match the<br>StrategyKey parameter in the InteractionsStrat-<br>egy subclass. |

Once you have compiled your subclasses, you are ready to install the FHIR server. Simply specify the name of your InteractionsStrategy subclass during installation.

<a id="HXFHIRADM_server_customize_activate"></a>

### 6.2 Activating Custom Code

When making changes to your custom Interactions or InteractionsStrategy code during development, use the **New Server** **Instance** debugging option to activate your new code when the next FHIR request is made. For details, see [Debugging the FHIR Server](#HXFHIRADM_server_debug) .

<a id="HXFHIRADM_server_customize_arch_repo"></a>

### 6.3 Customizing the Resource Repository

Once you have subclassed the FHIR server architecture of the Resource Repository, you are ready to customize the server. Most commonly, your customizations involve overriding methods and parameters in the subclass of `HS.FHIRServer.Storage.JsonAdvSQL.Interactions`. The following is an introduction to the most common customizations that you can make to a FHIR server that uses the Resource Repository.

<a id="GENSYM__2"></a>

**Table 6–1: Customization Quick Start**

| Goal | Action in subclass of<br>HS.FHIRServer.Storage.JsonAdvSQL.Interactions |
| --- | --- |
| Customize a specific FHIR interaction | Override the method that corresponds to the<br>interaction |
| Preprocess all requests | Override OnBeforeRequest to implement logic that<br>is transparent to the user. This overridden method<br>should include a call to the super class, for example:<br>Do ##super(pFHIRService, pFHIRRequest,<br>pTimeout).<br>If you want FHIR clients to be aware that a request<br>is being handled differently, create a custom FHIR<br>operation. |
| Post-process all requests | Override OnAfterRequest to implement logic that is<br>transparent to the user. This overridden method<br>should include a call to the super class, for example:<br>Do ##super(pFHIRService, pFHIRRequest,<br>.pFHIRResponse).<br>If you want FHIR clients to be aware that a request<br>is being handled differently, create a custom FHIR<br>operation. |
| Post-process results of a Read interaction | Override PostProcessRead. (Example) |
| Post-process results of a Search interaction | Override PostProcessSearch (Example) |
| Add custom FHIR operation | Override the OperationHandlerClass parameter<br>to specify the name of your subclass of<br>HS.FHIRServer.Storage.BuiltInOperations.<br>See Custom FHIR Operations. |
| Customize how bundles are processed | Override the BatchHandlerClass parameter to<br>specify the name of your custom class. The default<br>handler class is<br>HS.FHIRServer.Storage.Json.BundleProcessor. |
| Customize how OAuth tokens are processed | Override the OAuth2TokenHandlerClass parameter<br>to specify the name of your custom class.The default<br>handler class is HS.FHIRServer.Util.OAuth2Token. |

The following code samples demonstrate a few customizations that you could make to a FHIR server that uses the Resource Repository.

<a id="HXFHIRADM_server_customize_arch_repo_results"></a>

#### 6.3.1 Post-Processing Results

It is common to want to manipulate the results of a Read interaction or Search interaction. For example, you might want to modify data in a Patient that is returned by a Read interaction or remove certain resources from the results of a search. In the following example, results are modified based on Consent rules; the sample code assumes you have written a separate class to handle the Consent processing. The roles extracted from the request are InterSystems security roles.

```objectscript
Class MyCustom.FHIR.Interactions Extends HS.FHIRServer.Storage.JsonAdvSQL.Interactions
{
Property RequestingUser As %String [ Private, Transient ];
Property RequestingUserRoles As %String [ Private, Transient ];
Method OnBeforeRequest(pFHIRService As HS.FHIRServer.API.Service,
                       pFHIRRequest As HS.FHIRServer.API.Data.Request,
                       pTimeout As %Integer)
{
  //Extract the user and roles for this request
  //so consent can be evaluated.
  set ..RequestingUser = pFHIRRequest.Username
  set ..RequestingUserRoles = pFHIRRequest.Roles
}
Method OnAfterRequest(pFHIRService As HS.FHIRServer.API.Service,
                      pFHIRRequest As HS.FHIRServer.API.Data.Request,
                      pFHIRResponse As HS.FHIRServer.API.Data.Response)
{
  //Clear the user and roles between requests.
  set ..RequestingUser = ""
  set ..RequestingUserRoles = ""
}
Method PostProcessRead(pResourceObject As %DynamicObject) As %Boolean
{
  //Evaluate consent based on the resource and user/roles.
  //Returning 0 indicates this resource shouldn't be displayed - a 404 Not Found
  //will be returned to the user.
  if '##class(MyCustom.Consent).Consented(pResourceObject,
                                          ..RequestingUser,
                                          ..RequestingUserRoles) {
    return 0
  }
  //Modify (anonymize) the resource being returned to the client if they don't have
  //permission to see the full record.
  if (pResourceObject.resourceType = "Patient") &&
  ##class(MyCustom.Consent).Anonymize(..RequestingUser, ..RequestingUserRoles) {
    do pResourceObject.%Remove("name")
  }
  return 1
}
Method PostProcessSearch(pRS As HS.FHIRServer.Util.SearchResult,
                         pResourceType As %String) As %Status
{
  //Iterate through each resource in the search set and evaluate
  //consent based on the resource and user/roles.
  //Each row marked as deleted and saved will be excluded from the Bundle.
  do pRS.%SetIterator(0)
  while(pRS.%Next()) {
   set resourceObject = ..Read(pRS.ResourceType, pRS.ResourceId, pRS.VersionId)
   if '##class(MyCustom.Consent).Consented(resourceObject, ..RequestingUser,
                                           ..RequestingUserRoles)
   {
     do pRS.MarkAsDeleted()
     do pRS.%SaveRow()
   }
  }
  do pRS.%SetIterator(0)
  quit $$$OK
}
}
```

> [!TIP]
> When customizing a FHIR server, it can be useful to determine if a resource is a shared resource. Shared resources do not contain Patient information; in FHIR terms, these resource types are not in the Patient compartment. You can use the `IsSharedResourceType()` method to determine if a resource is shared. For example, your custom Interactions class could include the following conditional statement:

```objectscript
Class MyCustom.FHIR.Interactions Extends HS.FHIRServer.Storage.JsonAdvSQL.Interactions
Method OnBeforeRequest(pFHIRService As HS.FHIRServer.API.Service,
                       pFHIRRequest As HS.FHIRServer.API.Data.Request,
                       pFHIRResponse As HS.FHIRServer.API.Data.Response)
{
  If pFHIRService.Schema.IsSharedResourceType(pFHIRRequest.Type) {
    //Do x,y,z
}
```

<a id="HXFHIRADM_server_customize_arch_repo_ids"></a>

#### 6.3.2 Assigning Custom IDs to Resources

It is possible to customize a Resource Repository server to assign each resource a custom id when performing Create interactions. The following example assigns a random UUID to the resource when it is stored in the Resource Repository.

```objectscript
Class MyCustom.FHIR.Interactions Extends HS.FHIRServer.Storage.JsonAdvSQL.Interactions
{
Method Add(pResourceObj As %DynamicObject, pResourceIdToAssign As %String = "",
           pHttpMethod = "POST") As %String
{
  //Assign a random UUID for each new resource's ID, except for when processing an
  //Update as Create (when a user uses the PUT method and explicitly defines the ID).
  if pHttpMethod '= "PUT" {
    set pResourceIdToAssign = $zconvert($system.Util.CreateGUID(), "L")
  }
  return ##super(pResourceObj, pResourceIdToAssign, pHttpMethod)
}
}
```

<a id="HXFHIRADM_server_customize_arch_capability"></a>

### 6.4 Modifying the Capability Statement

The FHIR server’s [Capability Statement](https://www.hl7.org/fhir/capabilitystatement.html) is client-facing metadata that documents how the server behaves; FHIR clients can retrieve the Capability Statement to determine what the server expects and how it will process FHIR requests. As you customize your FHIR server, you may want to update the Capability Statement so FHIR clients have an accurate description of what the server supports. You have two options for updating the Capability Statement:

- Retrieve the existing Capability Statement, edit its JSON, and then post it back to the server. Though straightforward, there is a limitation to this approach: the Capability Statement is automatically regenerated by certain actions, for example adding a new search parameter, so you might have to restore your customized Capability Statement after taking one of these actions. For details, see [Manually Updating Capability Statement](#HXFHIRADM_server_customize_arch_capability_retrieve).
- Modify the InteractionsStrategy subclass by overriding the methods that generate the Capability Statement. This gives you greater control over the Capability Statement and will not cause problems when it is regenerated. For details, see [Overriding Capability Statement Methods](#HXFHIRADM_server_customize_arch_capability_override).

<a id="HXFHIRADM_server_customize_arch_capability_retrieve"></a>

#### 6.4.1 Manually Updating Capability Statement

You can retrieve the FHIR server’s Capability Statement with a REST client or programmatically, edit it with a text editor or third-party tool, and then update the server with the new version. Be aware that you may need to repeat this procedure after certain actions, for example, adding a new search parameter. Therefore, you may want to store a copy of the revised Capability Statement rather than recreating it when needed.

In the following examples, assume the IP address of the InterSystems server is `172.16.144.98`, the superserver port is `52782`, and the base URL of the endpoint is `/fhirapp/r4`.

- To retrieve the Capability Statement with a REST client, send a `GET` request to `base-url/metadata`. For example:

  `GET http://172.16.144.98:52782/fhirapp/r4/metadata`

- To retrieve the Capability Statement programmatically and save it as a JSON file, enter:

  ```objectscript
   set strategy = ##class(HS.FHIRServer.API.InteractionsStrategy).GetStrategyForEndpoint("/fhirapp/r4")
   set interactions = strategy.NewInteractionsInstance()
   set capabilityStatement = interactions.LoadMetadata()
   do capabilityStatement.%ToJSON("c:\localdata\MyCapabilityStatement.json")
  ```

Once you have modified the Capability Statement, submit the revised version to the server programmatically from the InterSystems Terminal. In the following example, `/fhirapp/r4` is the endpoint’s base URL and `MyCapabilityStatment.json` is the revised version. The `{}.%FromJSONFile` method takes a JSON file and puts it into a dynamic object.

```objectscript
  set strategy = ##class(HS.FHIRServer.API.InteractionsStrategy).GetStrategyForEndpoint("/fhirapp/r4")
  set interactions = strategy.NewInteractionsInstance()
  set newCapabilityStatement = {}.%FromJSONFile("c:\localdata\MyCapabilityStatement.json")
  do interactions.SetMetadata(newCapabilityStatement)
```

<a id="HXFHIRADM_server_customize_arch_capability_override"></a>

#### 6.4.2 Overriding Capability Statement Methods

Because the Capability Statement is regenerated automatically when changing certain FHIR server behavior, you might want to override the methods used to generate the server’s Capability Statement rather than manually updating it. This requires development tasks in an IDE, but gives you more control of the generation process. These tasks assume you have [extended the Resource Repository](#HXFHIRADM_server_customize_arch_functionality_implement) by subclassing `HS.FHIRServer.Storage.JsonAdvSQL.InteractionsStrategy`. The method you need to override in this subclass depends on whether you want to edit basic metadata like the server’s publisher or modify the descriptions of the server’s functionality.

If you just want to change the server’s basic metadata in the Capability Statement, for example, the server’s name, you can modify the JSON template from which the Capability Statement is generated. This JSON template is located in the `GetCapabilityTemplate()` method of the endpoint’s InteractionsStrategy class. To change the server’s metadata strings:

1. Create a `GetCapabilityTemplate()` method in your subclass of `HS.FHIRServer.Storage.JsonAdvSQL.InteractionsStrategy` to override the method.
2. Copy the contents of `HS.FHIRServer.Storage.JsonAdvSQL.InteractionsStrategy.GetCapabilityTemplate()` into your subclass’ `GetCapabilityTemplate()` method.
3. Edit the metadata strings and compile your subclass.
4. Use the Console Setup utility to update the Capability Statement. For details, see [Command Line Options](HXFHIRINS.md#HXFHIRINS_server_install_cli).

If you want to change the substance of the Capability Statement, for example, what interactions are supported for a resource, you need to override the InteractionsStrategy’s `GetMetadataResource()` method. It is strongly recommend that your overriding method call `##super` to invoke `HS.FHIRServer.Storage.JsonAdvSQL.InteractionsStrategy.GetMetadataResource()`, and then post-process the Capability Statement that is returned by the method. You modify the returned Capability Statement as a dynamic object. For example, your subclass might look like:

```objectscript
Class Pkg.MyInteractionsStrategy Extends HS.FHIRServer.Storage.JsonAdvSQL.InteractionsStrategy
{
  Method GetMetadataResource()
   {
    set MyCapabilityStatement = ##super()
    // manipulate MyCapabilityStatement as a DynamicObject
    return MyCapabilityStatement
   }
}
```

Once you have overridden the method that generates the Capability Statement, be sure to update the Capability Statement using the Console Setup. For details, see [Command Line Options](HXFHIRINS.md#HXFHIRINS_server_install_cli).
