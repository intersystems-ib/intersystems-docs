---
id: HXFHIROVW
title: InterSystems FHIR Overview and Product Architecture
product: IRISForHealth
version: 2026.3
release: Version 2026.2
doc_date: 2026-11-12
pages: 14
source_pdf: PDF/pdfs.zip!pdfs/pdfs/HXFHIROVW.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=HXFHIROVW"
stale_release: true
generated_by: pdf2md.py 1.0.0
---

# InterSystems FHIR Overview and Product Architecture

## Contents

- [1 About FHIR](#1-about-fhir)
  - [1.1 FHIR Resources](#HXFHIROVW_fhir_resources)
  - [1.2 FHIR Adaptations](#HXFHIROVW_fhir_profiling)
  - [1.3 RESTful APIs](#HXFHIROVW_fhir_rest)
  - [1.4 Searching for FHIR Resources](#HXFHIROVW_fhir_search)
- [2 InterSystems FHIR Components](#2-intersystems-fhir-components)
- [3 FHIR Server: An Introduction](#3-fhir-server-an-introduction)
  - [3.1 Product Architecture](#HXFHIROVW_server_arch)
    - [3.1.1 More About the Service](#HXFHIROVW_server_arch_service)
    - [3.1.2 More About the InteractionsStrategy](#HXFHIROVW_server_arch_interactionsStrategy)
    - [3.1.3 More about the Interactions Class](#HXFHIROVW_server_arch_interactions)
  - [3.2 Resource Repository](#HXFHIROVW_storage_json)

<a id="HXFHIROVW_fhir"></a>

## 1 About FHIR

HL7® FHIR®, or Fast Healthcare Interoperability Resources, is a healthcare interoperability standard from HL7 that allows a multitude of systems to exchange healthcare information using agreed upon data models. In FHIR, these data models are simple, straightforward, simultaneously human and computer readable, and, when combined, robust enough to convey complex healthcare information.

The following is a brief introduction to key concepts in FHIR; these concepts are described in detail in the official [FHIR Specification](https://www.hl7.org/fhir/index.html).

<a id="HXFHIROVW_fhir_resources"></a>

### 1.1 FHIR Resources

FHIR is built on the concept of *resources*, which are discrete units of data represented as JSON or XML. For example, all data about a single patient can be encapsulated as a Patient resource, while information about a single doctor's visit can be captured in an Encounter resource. This Encounter resource would usually contain a reference to the Patient resource of the patient who visited the doctor, avoiding the need to include the patient's data in the Encounter resource itself. Because resources can be stored and retrieved individually using RESTful APIs, FHIR requires less bandwidth and computing resources than other interoperability standards. The ability to express a resource as JSON makes exchanging FHIR data even more lightweight.

The base FHIR specification contains a page for every supported resource. For example, the Patient resource in the latest FHIR version is found at [hl7.org/fhir/patient.html](https://www.hl7.org/fhir/patient.html). Core information about a resource, for example what data fields belong in the resource and the data types of those fields, can be found in the Resource Content section of the specification page, which includes a Structure tab that explains each resource field. When starting out with FHIR resources, it is useful to compare a specific example of a resource with this structure (sample resources are available on the Examples tab of each resource page in the specification). A portion of the structure for the Patient resource looks like:

> **Figure 1** — image omitted (see PDF page 6)

For a description of the symbols and icons used on a resource’s **Structure** tab, see [Resource Formats](https://hl7.org/fhir/formats.html#table).

FHIR also uses resources to define elements of the standard itself. This metadata, known as *conformance resources*, defines things like the valid fields of a resource, the search parameters that can be used to retrieve a resource from a FHIR server, and the codes used within a particular healthcare environment.

For a list of resources currently found in the base FHIR specification, see the [Resource Index](https://www.hl7.org/fhir/resourcelist.html).

<a id="HXFHIROVW_fhir_profiling"></a>

### 1.2 FHIR Adaptations

FHIR is intended to be adapted for specific healthcare environments and implementations, and provides straightforward strategies for extending and constraining the FHIR standard for these purposes. It often said that FHIR follows a 80/20 rule; the base FHIR specification contains 80% of what your healthcare environment needs, while custom constraints and extensions provide the remaining 20%. Often, a FHIR server conforms to a standard, published [Implementation Guide](https://www.hl7.org/fhir/implementationguide.html) that represents a complete implementation of FHIR for a specific ecosystem. For example, the US Core Implementation Guide sets the standard for using FHIR in healthcare environments in the United States. Of course, a healthcare environment can extend the base FHIR specification, US Core, or another Implementation Guide to meet its own unique needs.

At the heart of a FHIR adaptation are FHIR *profiles*, which extend or constrain a specific resource. For example, the US Core Implementation Guide contains a unique profile for the Patient resource, another profile for the Observation resource, and so on. At a technical level, each profile is defined by a StructureDefinition conformance resource. According to the FHIR specification, the term "profiling" should be reserved for the act of using these StructureDefinitions to configure resources for a particular implementation.

An adaptation of FHIR can contain more than resource profiles. For example, an Implementation Guide can contain codes and search parameters that are unique to a healthcare environment. Similar to profiles, these assets are defined with conformance resources like ValueSet and SearchParameter.

A coherent collection of profiles and other conformance resources is known as a FHIR *package*. The contents of a package can vary widely; it can contain an entire Implementation Guide or a single custom profile. In InterSystems products, you configure a FHIR server to support a particular healthcare ecosystem by adding a package to a FHIR endpoint.

<a id="HXFHIROVW_fhir_rest"></a>

### 1.3 RESTful APIs

Though FHIR can be used in messaging and document-based frameworks like traditional healthcare interoperability standards, its innovation is the ability to use RESTful API calls to work with healthcare data. Using HTTP verbs like GET and POST, a FHIR client can store, delete, update, and retrieve FHIR resources as needed. These actions that a FHIR client can take on resources are known as *interactions*. For more information about RESTful APIs and supported interactions, see [RESTful API](https://www.hl7.org/fhir/http.html) in the FHIR specification.

FHIR also allows FHIR clients to use *operations* to perform functions on the FHIR server. Because they invoke functions on the server, these operations are more like RPC calls than RESTful ones. For example, the standard `$validate` operation invokes a function on the server that checks whether a resource conforms to a profile. A healthcare environment can implement custom operations to perform a variety of actions at the request of a FHIR client.

<a id="HXFHIROVW_fhir_search"></a>

### 1.4 Searching for FHIR Resources

Search is a very powerful FHIR interaction. Because the healthcare data is stored as individual resources, FHIR clients can use complex queries to retrieve only the data they need without having to parse through unrelated data. These queries are performed with a GET HTTP verb and can leverage search parameters to narrow the results to those resources that meet certain criteria. In its simplest form, a search can retrieve all resources of a certain type without specifying a search parameter. For example, the following RESTful API call would retrieve all Patient resources:

`GET http://myFHIREndpointURL/Patient` You can add search parameters to the API call using the `?` character. For example, a search could use the `name` search parameter to find Patient resources that have a specified value in their name field. The API call to retrieve these Patient resources might be:

`GET http://myFHIREndpointURL/Patient?name=Smith`

Multiple search parameters can be chained together using the `&` character. For example, the following API call can further limit the results by adding the gender of the patient:

`GET http://myFHIREndpointURL/Patient?name=Smith&gender=male`

The FHIR specification contains many other standard search parameters that can be used to perform powerful and complex queries. For details, see [Search](https://www.hl7.org/fhir/search.html) in the FHIR specification. You can find the search parameters for a specific resource on the resource’s page in the specification.

<a id="HXFHIROVW_fhir_components"></a>

## 2 InterSystems FHIR Components

InterSystems products include the following HL7® FHIR® technologies:

**FHIR Server**

A FHIR server is an application that receives and processes FHIR requests while leveraging an architecture that is capable of storing and retrieving FHIR resources from an internal repository. In InterSystems products, the out-of-box solution for a FHIR server uses the [Resource Repository](#HXFHIROVW_storage_json) as its storage.

Depending on your product’s license, you might not be able to install a FHIR server with the Resource Repository. In this case, you should use the FHIR Adapter for Interoperability Productions to receive and process FHIR requests.

When using the FHIR server, requests can be routed through an interoperability production before reaching the server’s internal architecture, but it is not required; FHIR servers that do not use an interoperability production can be significantly faster.

**FHIR Adapter for Interoperability Productions**

When your application must receive and process FHIR requests, but does not need to store or retrieve resources from internal storage, your best option is to use the FHIR Adapter rather than a FHIR server. The FHIR Adapter installs the components needed to handle a FHIR request without installing the internal architecture of a FHIR server. The FHIR Adapter always uses an interoperability production to process requests.

**Transformations**

InterSystems products can be used to transform health care data captured in a non-FHIR standard such as HL7v2 into FHIR using a set of pre-defined transformations that can be invoked from an interoperability production or directly from an ObjectScript application. Transformations that take FHIR as the input and translate it into another interoperability standard are also provided. At the core of these transformations is the ability to convert FHIR to and from SDA, which is the InterSystems clinical data format.

**FHIR Client**

Within InterSystems technology, a FHIR client is an interoperability business host or ObjectScript application that makes requests to a FHIR endpoint, whether it is the endpoint of an external FHIR server or the FHIR server architecture within the same InterSystems product. The FHIR client classes provide straightforward methods for performing FHIR interactions and operations on a FHIR server.

**Amazon HealthLake Adapters**

InterSystems products offer inbound and outbound adapters that allow an interoperability production to retrieve, create, delete and update FHIR resources in an Amazon HealthLake data store.

**FHIRPath**

FHIRPath is a language that allows you to navigate a FHIR resource to evaluate and extract data from its fields using a straightforward syntax. InterSystems products provide a subset of the FHIRPath functions and operations that you can use to evaluate a resource.

**FHIR SQL Builder**

The FHIR SQL Builder, or Builder, allows you to project data stored in a FHIR repository into a relational table that can be queried via InterSystems SQL. After analyzing the contents of a FHIR repository, you can select which resources and fields you would like to project into relational tables.

**FHIR Explorer**

The FHIR Explorer is a powerful web client for building, testing, and running FHIR search queries. This allows you to easily explore your FHIR data, discover capabilities, and ensure the correctness of your queries.

**Bulk FHIR Coordinator**

InterSystems products include a Bulk FHIR Coordinator that mediates the interaction between a client and a FHIR endpoint for HL7® FHIR® bulk data requests. You can enter a set of configurations. Each configuration identifies a FHIR endpoint, and defines the authorization type, file location, and other parameters to be used in the bulk FHIR interaction.

<a id="HXFHIROVW_server_intro"></a>

## 3 FHIR Server: An Introduction

Many implementations can use an out-of-the-box FHIR server that stores and retrieves resources from the InterSystems database using the [Resource Repository](#HXFHIROVW_storage_json). This FHIR server can be [customized](HXFHIRADM.md#HXFHIRADM_server_customize_arch) without using an interoperability production or developing an entirely new back end. The Resource Repository supports a variety HL7® FHIR® [interactions](HXFHIRSTD.md#HXFHIRSTD_interactions) and [operations](HXFHIRSTD.md#HXFHIRSTD_operations).

FHIR requests can be routed through an interoperability production before reaching the server’s infrastructure, but this is not a requirement. FHIR servers that do not use an interoperability production can be significantly faster.

Though less frequent, it is possible to build a FHIR server with an entirely custom backend; this implementation leverages the same internal architecture used by the Resource Repository, but you must develop your own FHIR processing logic.

If your InterSystems product is not licensed to install the FHIR server, you can use the [FHIR Adapter for Interoperability Productions](HXFHIRPROD.md#HXFHIRPROD_fhir_adapter) to receive and process FHIR requests through an interoperability production.

<a id="HXFHIROVW_server_arch"></a>

### 3.1 Product Architecture

FHIR servers using the Resource Repository or a custom backend use the same architecture. Tracing a FHIR request through the FHIR server provides a good overview of the major architectural features of these servers. First, the FHIR request must reach the *Service*, which ensures that the request conforms to the server's FHIR metadata standards and then routes it to the appropriate component to handle the request. The FHIR request can reach this Service in three ways: from a REST handler, through an [interoperability production](HXFHIRPROD.md#HXFHIRPROD_production), or from an ObjectScript [FHIR Client](HXFHIRPROD.md#HXFHIRPROD_production). This Service is unrelated to a business service in an interoperability production.

What the Service does with the request depends on the type of request:

- If the request contains an HTTP method and endpoint that correspond to a [FHIR interaction](https://www.hl7.org/fhir/http.html), the Service forwards it to the method of the *Interactions* class that handles that type of FHIR interaction. For example, requests with a `read` interaction are sent to the `Read()` method of the Interactions class. This Interactions class executes the FHIR interaction, using the *InteractionsStrategy* class to process the interaction according to the overall purpose of the FHIR server.
- For [FHIR operations](https://www.hl7.org/fhir/operations.html), the Service forwards the request to a special class designed to perform operations. FHIR servers using the Resource Repository offer out-of-the-box support for certain FHIR operations.
- If the request contains a [bundle](https://www.hl7.org/fhir/bundle.html) of type `transaction` or `batch`, the Service forwards the request to a special class that unpacks the bundle to perform the individual HTTP operations.

> **Diagram:** REST Client · CSP Endpoint · Interoperability Production · REST Handler · ObjectScript · HS.FHIRServer.Interop.Operation · Server App · HS.FHIRServer.RestHandler · HS.FHIRServer.Interop.Service · DispatchRequest() · DispatchRequest() · DispatchRequest() · FHIR Service · HS.FHIRServer.Service · Transaction Batch/Bundle · FHIR Operation · FHIR Interaction · Subclass of: · Subclass of: · Subclass of: · HS.FHIRServer.API.InteractionsStrategy

`HS.FHIRServer.DefaultBundleProcessor` `HS.FHIRServer.API.Interactions` `HS.FHIRServer.API.OperationHandler`

<a id="HXFHIROVW_server_arch_service"></a>

#### 3.1.1 More About the Service

The Service is a singleton class that allows only one instance of itself to be instantiated for an endpoint. This instantiation occurs when the first FHIR request is sent to the Service by the REST Handler or Business Operation; once instantiated, the Service exists until the process ends. For server applications making FHIR requests programmatically, the app must call `HS.FHIRServer.Service.EnsureInstance()` to retrieve the Service before sending the first request.

In most cases, the Service class (`HS.FHIRServer.Service`) is ready to uphold the endpoint's FHIR standard and route requests without being subclassed. Custom logic that determines how the FHIR server behaves is written into the Interactions and InteractionsStrategy subclasses, not the Service.

The methods that manage the Service, including creating a new Service for an endpoint and deleting a Service, belong to the subclass of `HS.FHIRServer.API.RepoManager`.

<a id="HXFHIROVW_server_arch_interactionsStrategy"></a>

#### 3.1.2 More About the InteractionsStrategy

The InteractionsStrategy class dictates the overall strategy for the FHIR server. It is the FHIR server application's backend, creating and implementing the environment in which the FHIR data is processed. The InteractionsStrategy superclass is `HS.FHIRServer.API.InteractionsStrategy`.

In many cases, the InteractionsStrategy is the "storage strategy" for how the FHIR server stores and retrieves FHIR resources. For example, the Resource Repository is implemented by a subclass of `HS.FHIRServer.API.InteractionsStrategy` that creates the resource and index tables used to store and retrieve the FHIR data. In applications that are not storing FHIR data, the strategy might set up an environment that communicates with an external FHIR server or any other custom logic that works with the server's FHIR data.

An InteractionsStrategy is associated with a subclass of `HS.FHIRServer.API.RepoManager` that manages the Services that use the InteractionsStrategy.

<a id="HXFHIROVW_server_arch_interactions"></a>

#### 3.1.3 More about the Interactions Class

While the InteractionsStrategy class is the backend of the application, it uses the Interactions class to actually execute the FHIR interactions received by the Service. During this process, the Interactions class often calls methods in the InteractionsStrategy class, especially for structures and logic that are common to the entire FHIR server strategy. Because of their interdependent relationship, the Interactions class and InteractionsStrategy class are subclassed together in a unified approach. The Interactions superclass is `HS.FHIRServer.API.Interactions`.

The methods in the Interactions class that are called by the Service when processing a FHIR request can also be called directly from a server-side ObjectScript application. For example, a server-side application could call the `Add()` method of the Interactions class rather than sending a `POST` request to the Service. In bypassing the Service, the server application can bypass any restrictions placed on the FHIR server by the Service's metadata. For example, the server application could populate the FHIR server's storage even though the endpoint is read-only for requests going through the Service.

The Interactions class also keeps track of which specialized classes the Service should use to perform FHIR operations, process bundles, and validate FHIR data. The Service obtains the name of these classes from the Interactions object when it needs to take action.

<a id="HXFHIROVW_storage_json"></a>

### 3.2 Resource Repository

The Resource Repository is the default storage strategy for a FHIR server, allowing you to install a fully functioning FHIR server without further development tasks. It automatically stores FHIR data received by the server as [dynamic objects](HXFHIR.md#HXFHIR_data) that encapsulate the JSON data structures of the FHIR data. To install a FHIR server that uses the Resource Repository, select `HS.FHIRServer.Storage.JsonAdvSQL.InteractionsStrategy` as the Interactions Strategy Class during installation.

> [!NOTE]
> Prior to version 2024.1, the Resource Repository architecture was implemented using classes from the `HS.FHIRServer.Storage.Json` package. These legacy architecture classes are still supported in this version; however, they provide a limited set of features compared to the current classes, described in this documentation.

If you have upgraded an instance with a preexisting Resource Repository to this version from a version prior to 2024.1, see [JSON Legacy SQL Strategy](HXFHIRLegacy.md#HXFHIRLegacy_SQL) for a comparison of supported features and instructions for upgrading your Resource Repository from the legacy classes to the current classes.

- For a list of the FHIR *interactions* that are available for a FHIR server that uses the Resource Repository, see [Supported Interactions](HXFHIRSTD.md#HXFHIRSTD_interactions).
- For a list of the FHIR *operations* that are available for a FHIR server that uses the Resource Repository, see [Supported Operations](HXFHIRSTD.md#HXFHIRSTD_operations).

The Resource Repository consists of the following architectural classes:

| Architectural Component | Resource Repository Class |
| --- | --- |
| Interactions | HS.FHIRServer.Storage.JsonAdvSQL.Interactions |
| InteractionsStrategy | HS.FHIRServer.Storage.JsonAdvSQL.InteractionsStrategy |
| RepoManager | HS.FHIRServer.Storage.JsonAdvSQL.RepoManager |

You can subclass the Resource Repository to customize the FHIR server. For more information, see [Customizing a FHIR Server](HXFHIRADM.md#HXFHIRADM_server_customize_arch).
