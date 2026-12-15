---
id: AFNS
title: Foundation Namespaces
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 10
source_pdf: PDF/pdfs.zip!pdfs/pdfs/AFNS.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=AFNS"
generated_by: pdf2md.py 1.0.0
---

# Foundation Namespaces

## Contents

- [1 Creating a Foundation Namespace Using the Installer Wizard](#1-creating-a-foundation-namespace-using-the-installer-wizard)
  - [1.1 Step 1: Set the Network Host Name](#AFNS_create_wizard_hostname)
  - [1.2 Step 2: Set Up Secure Communication](#AFNS_create_wizard_secure)
  - [1.3 Step 3: Create and Activate a Foundation Namespace](#AFNS_create_wizard_namespace)
- [2 Creating a Foundation Namespace Via API](#AFNS_create_API)
- [3 Converting a Non-Foundation Namespace to a Foundation Namespace](#3-converting-a-non-foundation-namespace-to-a-foundation-namespace)
- [4 Import the SDA3 Schema](#AFNS_sda3)

Every interoperability-enabled production needs a special interoperability-enabled namespace called a *foundation namespace*. You can create foundation namespaces using the Installer Wizard or by executing API calls.

If you are not certain whether your namespace is a Foundation namespace, you can look at the namespace table in the Installer Wizard. If your namespace is listed in the table, it is a Foundation namespace; otherwise, it is not. Alternately, you can check the `HS_Util_Installer.ConfigItem` table, or the `HS.Util.Installer.ConfigItem` class.

<a id="AFNS_create_wizard"></a>

## 1 Creating a Foundation Namespace Using the Installer Wizard

The Installer Wizard allows you to create a Foundation namespace and production that contains all of the mappings and libraries needed for health care interoperability. If you need to modify a Foundation namespace, for example to modify the routine database, you can use the [Namespaces](GSA.md#GSA_config_namespace_dbmap) page (**System Administration** > **Configuration** > **System Configuration** > **Namespaces**) after you have created and activated your Foundation namespace in the Installer Wizard.

In order to create a secure and portable configuration for your InterSystems IRIS for Health Foundation namespace and production, use the Installer Wizard to:

1. [Step 1: Set the Network Host Name](#AFNS_create_wizard_hostname)
2. [Step 2: Set up Secure Communication](#AFNS_create_wizard_secure)
3. [Step 3: Create and Activate a Foundation Namespace](#AFNS_create_wizard_namespace)

Once you have done so, if you are using SDA3 or SDA3 transformations [import the SDA3 schema](#AFNS_sda3).

> [!NOTE]
> When you select the **Start All** button on pages accessed through the **Health** menu, only *Foundation* productions are started. If you open a different production in a Foundation namespace, that production will not be started.

The business host `Ens.Activity.Operation.Local` that is automatically added to a Foundation production is used for activity monitoring, and can be removed if you do not need this functionality.

<a id="AFNS_create_wizard_hostname"></a>

### 1.1 Step 1: Set the Network Host Name

InterSystems IRIS for Health uses the *Network_Host_Name* during configuration to generate URLs that address the various system components on a particular instance. The *Network_Host_Name* defaults to the machine’s host name if you do not explicitly set it in the **Network Host Name** page in the Installer Wizard.

> [!IMPORTANT]
> Always set the *Network_Host_Name* before you begin configuring InterSystems IRIS for Health.

Because the URLs based on the *Network_Host_Name* become embedded in your productions, InterSystems strongly recommends that you use a hostname that is resolved by your DNS as the value for *Network_Host_Name* rather than a machine IP address or a fully-qualified domain name that might be longer than the maximum of 50 characters. Using a DNS hostname provides the flexibility to redirect resources at the network level, making it much easier to later clone a system for testing, move a system to a new server, or restore a backup on another machine.

In a mirrored InterSystems IRIS for Health installation, the *Network_Host_Name* should be set to the [mirror VIP](GHA.md#GHA_mirror_set_healthcare_vip) (or DNS entry for the mirror VIP).

To set the *Network_Host_Name*:

1. In the Management Portal, click **Health** in the left-hand navigation area, then click **Installer Wizard** in the banner at the top of the page.
2. Click **Configure Network Host Name**.
3. In the **Network Host Name** field, replace the machine’s host name with a host name resolved by your DNS that refers to the machine. For a mirrored system, use the DNS entry of the [mirror VIP](GHA.md#GHA_mirror_set_healthcare_vip). The maximum length for this string is 50 characters.
4. Click **Save**.

<a id="AFNS_create_wizard_secure"></a>

### 1.2 Step 2: Set Up Secure Communication

Live InterSystems IRIS for Health systems should always use secure communication.

> [!NOTE]
> If you set up secure communication before you create a Foundation namespace and production, then your Foundation production will automatically use the secure communication settings when you activate it.

Follow the instructions below to securely configure your Foundation namespace and production:

1. If you have not already done so, [set the Network Host Name](#AFNS_create_wizard_hostname).
2. Configure your web server(s) to enable SSL/TLS. See the documentation for the web server you are using. Make a note of each *SSL/TLS hostname* and *port*.
3. Create an InterSystems IRIS *SSL/TLS Configuration* as a client for your InterSystems IRIS for Health instance:

  Follow the instructions in “[Create or Edit a TLS Configuration](GSA.md#GSA_config_tls_configs_createedit)” in the *TLS Guide* to create an SSL/TLS Configuration. Note the **Configuration Name**.

  When you create or edit endpoints in the service registry, you can specify which SSL/TLS configuration to use. You can also specify the SSL/TLS Configuration directly in each production web client in the `SSLConfig` property.

4. The fields in this step provide the information used when configuring service registry settings, the OAuth server, and other internal components. Configure secure communication in the Installer Wizard:
  a. In the Management Portal, click **Health** in the left-hand navigation area, then click **Installer Wizard** in the banner at the top of the page.
  b. Click **Configure Secure Communication**.
  c. The **Server HostName** field displays the value you entered in the **Configure Network Host Name** dialog. This is typically a “short name” that is resolved by your DNS rather than a fully-qualified domain name.
  d. In the **Secure Port** field, enter the SSL port number for your secure web server.
  e. Optionally enter a **Web Server Prefix**. If you are configuring a single web server to serve multiple HealthShare instances, enter the instance name to which you want to connect in the **Web Server Prefix** field, just as you would enter it in the **CSP Server Instance** field if you were [defining a remote server connection](GSA.md#GSA_connect_remote_define_optserver).
  f. Confirm that the value in the **Secure Root Endpoint** field is correct.
  g. Select the **These Settings are Active** checkbox.

> [!IMPORTANT]
> If you do not select **These Settings are Active**, then your secure communication settings will *not* be used when you create your Foundation namespace and production in the Installer Wizard.

  h. Select an **SSL/TLS Configuration** from the dropdown. Selecting an SSL/TLS Configuration allows the Installer Wizard to correctly construct your service registry entries to use secure communication. Do not use the default value of `HS.Secure.Demo` in a production system.
  i. Click **Save**.

<a id="AFNS_create_wizard_namespace"></a>

### 1.3 Step 3: Create and Activate a Foundation Namespace

> [!IMPORTANT]
> Before you create a Foundation namespace and production for a live system, [set up secure communication](#AFNS_create_wizard_secure), so that your Foundation production automatically uses secure communication settings. Failure to do so may result in security vulnerabilities.

To install and activate a Foundation production using the Installer Wizard:

1. In the Management Portal, click **Health** in the left-hand navigation area, then click **Installer Wizard** in the banner at the top of the page.
2. Click **Configure Foundation**.
3. For **Local Name**, enter the name that will identify the Foundation production. This name will become the namespace that contains the class definitions for the production. The maximum length for this string is 50 characters. The local name is referred to below as *<LOCAL_NAME>*.
4. The Network Name is the network-wide, unique name for the Foundation production. It defaults to *Network_Host_Name:<LOCAL_NAME>*.

> [!NOTE]
> *Network_Host_Name* defaults to the machine’s host name if you do not explicitly set it in the **Configure** **Network Host Name** option in the Installer Wizard. *Network_Host_Name* should always be set in the Installer Wizard before you begin configuring your instance.

  A DNS entry is a better choice of *Network_Host_Name*, as it provides more flexibility. In a mirror, it is important that *Network_Host_Name* be set to [the VIP](GHA.md#GHA_mirror_set_healthcare_vip) (or DNS entry) of your mirror before you use the Installer Wizard to configure your productions.

5. For **Description**, enter an optional short description.
6. For **Production**, enter the package and class name that you will use for this production in the form *Package.Class*. The default is *<LOCAL_NAME>*`PKG.FoundationProduction`. For example, “HSFOUNDATIONPKG.FoundationProduction”. Adding `PKG` to *<LOCAL_NAME>* makes it easy to differentiate between namespace and code package names, and prevents naming collisions.
7. For **Template**, choose `Generic Production`.
8. The default location for the production database, `IRIS.DAT`, is *installDir*`/mgr/`*localName*. To specify a location for the database other than the default, enter the alternate location in the **Alternate Database Location** field. If you specify an absolute location, then that location will be created if it does not exist. Your database will be in *alternateDatabaseLocation*`/`*localName*. If you specify a relative location then the database will be created in *installDir*`/mgr/hslib/`*alternateDatabaseLocation*`/`*localName*.
9. Click **Save**. This production is now displayed in the list of configurations.

10. In the row for the production you just created, click **Activate**. A window pops up, asking if you want to proceed. It is

at this step that your Foundation production is created.

11. Click **Start** to start the activation process.

> [!NOTE]
> If you close the dialog box before it displays a message that indicates completion, you will not see any error messages that may occur in the creation of your production.

The result of the activation process is a new namespace that contains a Foundation production and other related classes. If you used the default values, the namespace for this production will be *<LOCAL_NAME>*, and the production name will be *<LOCAL_NAME>*`PKG.FoundationProduction`. So, for example, if you enter `HSFOUNDATION` in the **Local Name** field, you will create an `HSFOUNDATION` namespace that contains a `FoundationProduction` in the `HSFOUNDATIONPKG` package.

<a id="AFNS_create_API"></a>

## 2 Creating a Foundation Namespace Via API

If you prefer to create a namespace via API rather than the Installer Wizard, you can do so using the following command:

`Do ##class(HS.Util.Installer.Foundation).Install("FoundationNamespace")`

For configuration details, see `HS.Util.Installer.Foundation`.

<a id="AFNS_convert"></a>

## 3 Converting a Non-Foundation Namespace to a Foundation Namespace

If you have a non-Foundation namespace and you want to use IRIS for Health or Health Connect interoperability functionality within that namespace, you must convert that namespace to a Foundation namespace. You can do so in the following ways:

- You can use the Installer Wizard, by picking the name of the namespace to be converted. In a mirrored environment, it is sufficient to convert the namespace on the primary member.
- You can execute the **Install** method of the `HS.Util.Installer.Foundation` class, as follows:

  `Do ##class(HS.Util.Installer.Foundation).Install("<namespace_name>")`

<a id="AFNS_sda3"></a>

## 4 Import the SDA3 Schema

If you are using SDA3 or SDA3 transformations, you must import the SDA3 schema. To do so:

1. Open the Management Portal.
2. Navigate to **Health** > *myFoundationNamespace* > **Schema Documentation**, where *myFoundationNamespace* is the name of your Foundation namespace.
3. Click the **Import SDA3 Schema** button.
