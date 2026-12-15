---
id: HXFHIR
title: Using the InterSystems FHIR Server
product: IRISForHealth
version: 2026.3
release: Version 2026.2
doc_date: 2026-11-12
pages: 36
source_pdf: PDF/pdfs.zip!pdfs/pdfs/HXFHIR.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=HXFHIR"
stale_release: true
generated_by: pdf2md.py 1.0.0
---

# Using the InterSystems FHIR Server

## Contents

- [1 FHIR Clients](#1-fhir-clients)
  - [1.1 Invoking Interactions and Operations](#HXFHIR_client_interactions)
    - [1.1.1 Calling an Interaction Method](#HXFHIR_client_interactions_call)
    - [1.1.2 Including Custom Headers](#HXFHIR_client_interactions_header)
  - [1.2 Customizing Requests and Responses](#HXFHIR_client_request)
  - [1.3 Requests without FHIR Client Class](#HXFHIR_client_custom)
- [2 FHIR Requests, Responses, and Payloads](#2-fhir-requests-responses-and-payloads)
  - [2.1 Non-Production FHIR Server Requests and Responses](#HXFHIR_requestresponse_server)
    - [2.1.1 Accessing FHIR Payloads](#HXFHIR_data_payloads_default)
  - [2.2 Retrieving FHIR Resources Using an ObjectScript Application](#22-retrieving-fhir-resources-using-an-objectscript-application)
    - [2.2.1 Setting the Client-Visible URL](#HXFHIR_requestresponse_objectscript_baseurl)
- [3 Working with FHIR Data](#3-working-with-fhir-data)
  - [3.1 FHIR Data and Dynamic Objects](#HXFHIR_data_structure)
  - [3.2 FHIR Object Classes](#HXFHIR_data_classes)
    - [3.2.1 Features of the FHIR Object Classes](#HXFHIR_data_classes_features)
    - [3.2.2 Methods for Use with FHIR Objects](#HXFHIR_data_classes_methods)
    - [3.2.3 Practical Hints for the FHIR Object Model](#HXFHIR_data_classes_best_practices)
  - [3.3 Data Load Utility](#HXFHIR_server_requests_bulk)
    - [3.3.1 Loading Bundles Using the Management Portal](#HXFHIR_server_requests_bulk_gui)
- [4 FHIRPath](#4-fhirpath)
  - [4.1 Workflow](#HXFHIR_fhirpath_workflow)
    - [4.1.1 Instantiate HS.FHIRPath.API](#HXFHIR_fhirpath_workflow_instantiate)
    - [4.1.2 Parse the FHIRPath Expression](#HXFHIR_fhirpath_workflow_parse)
    - [4.1.3 Evaluate the Resource](#HXFHIR_fhirpath_workflow_evaluate)
    - [4.1.4 Work with the Results](#HXFHIR_fhirpath_workflow_results)
    - [4.1.5 Workflow Example: evaluate() Method](#HXFHIR_fhirpath_workflow_example_evaluate)
    - [4.1.6 Workflow Example: evaluateArray() Method](#HXFHIR_fhirpath_workflow_example_evaluateArray)
    - [4.1.7 Workflow Example: evaluateToJson() Method](#HXFHIR_fhirpath_workflow_example_json)
  - [4.2 Functions](#HXFHIR_fhirpath_functions)
  - [4.3 Operations](#HXFHIR_fhirpath_operations)
  - [4.4 Improving Performance](#HXFHIR_fhirpath_cache)
- [5 Custom FHIR Operations](#5-custom-fhir-operations)
  - [5.1 Writing Methods for Custom Operations](#HXFHIR_server_customize_operation_method)
  - [5.2 Adding the Operation to Capability Statement](#HXFHIR_server_customize_operation_capabilityStatement)
- [6 Bypassing the InterSystems FHIR Client](#6-bypassing-the-intersystems-fhir-client)
  - [6.1 Bypassing the Service](#HXFHIR_server_requestProgram_interactions)
  - [6.2 Direct Calls to DispatchRequest](#HXFHIR_client_custom_dispatchrequest)
    - [6.2.1 GET Resources](#HXFHIR_server_requestProgram_get)
    - [6.2.2 POST Resources](#HXFHIR_server_requestProgram_post)
  - [6.3 Handling FHIR Data as XML](#HXFHIR_server_requestsProgram_xml)
  - [6.4 Handling FHIR Data as a Stream](#HXFHIR_server_requestsProgram_stream)
  - [6.5 Validating FHIR Resources](#HXFHIR_data_validate)

<a id="HXFHIR_client"></a>

## 1 FHIR Clients

> [!IMPORTANT]
> If you are using the cloud version of InterSystems FHIR, this is prerelease documentation. The features described are subject to change and may not yet be available for use.

InterSystems products come with standard FHIR client classes that your application can use to send an HL7® FHIR® request to a FHIR REST endpoint:

- A request to a FHIR endpoint may be made over HTTP or it may be a request to a local InterSystems FHIR server.
- Your application may be either a standalone ObjectScript application, or it may be an interoperability production.

There are three FHIR client classes to choose from, but because they all extend the same HS.FHIRServer.RestClient.Base base class, your application will use the same methods to make requests in each one. The calling pattern is to:

1. First instantiate the client class.
2. Then set the request and response formats.
3. Finally, call the method that corresponds to the desired [HL7 FHIR interaction](https://www.hl7.org/fhir/http.html) or [HL7 FHIR operation](https://www.hl7.org/fhir/operations.html).

The three FHIR client classes are:

**HS.FHIRServer.RestClient.HTTP**

Sends a FHIR request over HTTP to a FHIR endpoint. When instantiating the class, the URL of the FHIR server’s endpoint is identified by an entry in the [Service Registry](HXREG.md#HXREG_ch_service_registry).

**HS.FHIRServer.RestClient.FHIRService**

Sends a FHIR request to the Service of an InterSystems FHIR server in the same namespace. When instantiating the class, the InterSystems FHIR server is identified by the server’s endpoint (for example, `/fhirapp/fhir/r4`)

**HS.FHIRServer.RestClient.Interop**

Uses an interoperability production to send a FHIR request over HTTP to a FHIR endpoint. It has two variations:

- Send out a FHIR payload that has been formulated within a custom business host or retrieve FHIR data from within a business host.
- Route a FHIR request from a standalone ObjectScript application through an interoperability production before being sent over HTTP.

  For details about this interoperability FHIR client, see [Interoperability FHIR Client](HXFHIRPROD.md#HXFHIRPROD_production_client).

- [Invoking Interactions and Operations](#HXFHIR_client_interactions)
- [Customizing Requests and Responses](#HXFHIR_client_request)
- [Requests without FHIR Client Class](#HXFHIR_client_custom)

<a id="HXFHIR_client_interactions"></a>

### 1.1 Invoking Interactions and Operations

Within the RESTful architecture of the FHIR specification, a FHIR client works with resources on the server through *interactions* and *operations*.

An interaction is when the FHIR client executes a CRUD process and the server only executes that process in response. For example, adding a new medication to a Patient resource is an interaction.

An operation is more complex, perhaps involving multiple interactions, or triggering additional processes. An example of an operation: $emancipate code that finds a specified underage Patient in the server, then performs all the actions required to reflect emancipation from parents (such as the ability to make personal medical decisions without parental sign-off) on records associated with that Patient resource.

The FHIR client provides separate methods for each supported type of [interaction](HXFHIRSTD.md#HXFHIRSTD_interactions), but there is a single method to invoke any of the supported [operations](HXFHIRSTD.md#HXFHIRSTD_operations).

- For details on invoking interactions, see [Calling an Interaction Method](#HXFHIR_client_interactions_call) below.
- For details on invoking an operation, see the **Operation( ) method of** `HS.FHIRServer.RestClient.Base`.
- For details on including custom headers in your FHIR request, see [Including Custom Headers](#HXFHIR_client_interactions_header).

<a id="HXFHIR_client_interactions_call"></a>

#### 1.1.1 Calling an Interaction Method

If your FHIR client is writing to the server with interactions like `update`, it must use the `SetRequestFormat()` method to specify the format of the payload being written to the server. Possible formats are `JSON`, `XML`, `Form`, `XPatch`, and `JPatch`. Similarly, your FHIR client can specify the preferred format of the resources returned by the FHIR server using the `SetResponseFormat`. Possible formats are `JSON` and `XML`.

Unless the request and response formats change for individual interactions, your application can set them once and have them applied to all interaction methods. For example, a standalone FHIR client sending requests to a FHIR server over HTTP might set the request and response formats immediately after instantiating the client.

```objectscript
 Set clientObj = ##class(HS.FHIRServer.RestClient.HTTP).CreateInstance("MyFHIR.HTTP.Service")
 Do clientObj.SetRequestFormat("JSON")
 Do clientObj.SetResponseFormat("JSON")
```

Once the FHIR client class has been instantiated and the request and response formats set, the application can call methods that correspond to the FHIR interactions they want to perform on the server. To explore the FHIR interaction methods, including signatures, that are available to a FHIR client, refer to HS.FHIRServer.RestClient.Base in the Class Reference. Note that FHIR interactions that allow conditional actions have two different methods. For example, your application can call `Update()` or `ConditionalUpdate()` depending on whether the `update` interaction is conditional.

The data type of the payload that is passed as an argument is determined by the type of FHIR client that has been instantiated.

- For clients accessing a FHIR server over HTTP, the payload argument can be a string or stream.
- For clients accessing an InterSystems FHIR server in the local namespace, the payload argument can be a string, stream, or dynamic object.

The following is an example of instantiating a FHIR client and performing a `read` interaction on the external FHIR server:

```objectscript
 Set clientObj = ##class(HS.FHIRServer.RestClient.HTTP).CreateInstance("MyFHIR.HTTP.Service")
 Do clientObj.SetResponseFormat("JSON")
 Set clientResponseObj = clientObj.Read("GET", "Patient", "123")
```

<a id="HXFHIR_client_interactions_header"></a>

#### 1.1.2 Including Custom Headers

If your FHIR request requires custom header information, for example to pass in an API key, use the `SetOtherRequestHeaders()` method. This method takes as an input a multidimensional array by reference, where each custom header has a subscript in the array. To populate an array with a custom header, provide a *header name* and a *header* *value*:

```objectscript
 Set otherHeaders("X-API-Key") = "123"
 Do clientObj.SetOtherRequestHeaders(.otherHeaders)
```

To clear the “other headers” collection for the Rest `clientObj` instance, use the `ClearOtherRequestHeaders()` API method. This method takes no arguments:

```objectscript
  Do clientObj.ClearOtherRequestHeaders()
```

<a id="HXFHIR_client_request"></a>

### 1.2 Customizing Requests and Responses

Internally, each interaction method calls three overridable methods that can be customized to modify how a request is sent or to manipulate the response received by the request. These three methods, `MakeRequest()`, `InvokeRequest()`, and `MakeClientResponseFromResponse()` are implemented by each type of FHIR client, not in the base class. Refer to the comments in the FHIR client class for more information (HS.FHIRServer.RestClient.HTTP, HS.FHIRServer.RestClient.FHIRService, or HS.FHIRServer.RestClient.Interop).

<a id="HXFHIR_client_custom"></a>

### 1.3 Requests without FHIR Client Class

Though using a FHIR client class is recommended when making requests to an internal FHIR server from an ObjectScript application, it is possible to write custom classes that perform CRUD operations on the server without these standard client methods. For example, you can write a custom class to interact with the FHIR server without going through the Service, thereby bypassing restrictions on the interactions that are allowed. You can also make direct calls to the Service with the `DispatchRequest()` method. For more information about these special cases, see [ObjectScript Applications](#HXFHIR_server_applications).

<a id="HXFHIR_requestresponse"></a>

## 2 FHIR Requests, Responses, and Payloads

> [!IMPORTANT]
> If you are using the cloud version of InterSystems FHIR, this is prerelease documentation. The features described are subject to change and may not yet be available for use.

> [!NOTE]
> This topic discusses the requests and responses used by FHIR servers *when a production is not in use*.

- For information about requests and responses when a production is in use, see [FHIR Production Requests and Responses](HXFHIRPROD.md#HXFHIRPROD_server_production_message).
- For information about requests and responses used by the InterSystems FHIR client, see [FHIR Clients](#HXFHIR_client).

<a id="HXFHIR_requestresponse_server"></a>

### 2.1 Non-Production FHIR Server Requests and Responses

For a FHIR server that does not use an interoperability production:

- The message class that the server architecture uses to pass HL7® FHIR® requests is HS.FHIRServer.API.Data.Request.
- The message class that the server architecture uses to pass responses from the server to the FHIR client where the request originated is HS.FHIRServer.API.Data.Response.

<a id="HXFHIR_data_payloads_default"></a>

#### 2.1.1 Accessing FHIR Payloads

By default, when a FHIR request is received by the REST handler, it stores the FHIR payload in the `Json` property of a Request object (`HS.FHIRServer.API.Data.Request`), which automatically puts the JSON structure into a dynamic object. FHIR requests that contain XML are converted to JSON before being represented as a dynamic object in the `Json` property. Responses from the FHIR server (`HS.FHIRServer.API.Data.Response`) also contain a `Json` property for FHIR data.

Working with FHIR data begins by getting access to the `Json` property of the request or response. Once you have the FHIR payload, you can manipulate it as a dynamic object. For examples, see [FHIR Data](#HXFHIR_data).

<a id="HXFHIR_requestresponse_objectscript"></a>

### 2.2 Retrieving FHIR Resources Using an ObjectScript Application

If an ObjectScript application needs to retrieve resources from the Resource Repository, it can build a non-production request object (`HS.FHIRServer.API.Data.Request`) before dispatching it to the endpoint’s Service. If the application is retrieving data, it is returned as the non-production response object (`HS.FHIRServer.API.Data.Response`). For more details, see [Direct Calls to DispatchRequest](#HXFHIR_client_custom_dispatchrequest).

<a id="HXFHIR_requestresponse_objectscript_baseurl"></a>

#### 2.2.1 Setting the Client-Visible URL

In some cases—notably, when requests are forwarded to a FHIR endpoint through a proxy—the URL at which the FHIR server received a request may differ from the URL which was originally requested by a REST client.

In such cases, the FHIR Server’s rest handler determines the client-visible base URL from the content of a request object’s FORWARDED or X-FORWARDED HTTP headers. This logic is implemented by the GetBaseURL() class method of the `HS.FHIRServer.Util.BaseURL` class.

If your FHIR server must construct the client-visible URL according to a different logic, simply define a custom `GetBaseURL()` in the `HS.Local.FHIRServer.Util.BaseURL` class. A method defined in this class will override the original.

<a id="HXFHIR_data"></a>

## 3 Working with FHIR Data

> [!IMPORTANT]
> If you are using the cloud version of InterSystems FHIR, this is prerelease documentation. The features described are subject to change and may not yet be available for use.

Within the FHIR server architecture, HL7® FHIR® data is represented in dynamic objects, so working with the data is a combination of knowing how to manipulate dynamic objects and how FHIR resources are represented in JSON. Consult the [FHIR specification](https://www.hl7.org/fhir/) for details about JSON representations of FHIR resources.

If a FHIR payload is in JSON, for example in an Interoperability request or response, you can convert it to a dynamic object for manipulation using the %FromJSON method.

<a id="HXFHIR_data_structure"></a>

### 3.1 FHIR Data and Dynamic Objects

Since FHIR data is often represented as dynamic objects within InterSystems products, knowing how to work with dynamic objects is essential. The following code fragments provide an introduction to manipulating with dynamic objects that contain FHIR data. As you’ll see, you need to be familiar enough with the [FHIR specification](https://www.hl7.org/fhir/resourcelist.html) to know the structure of fields in the JSON representation of a FHIR resource. For complete details on handling dynamic objects, see Using JSON.

These code examples assume you have a variable `patient` that is a dynamic object containing a FHIR Patient resource.

**Searching for a Value**

The following code searches through identifiers of the Patient resource looking for a particular system using two different approaches. In order to write this code, you would need to be familiar enough with the FHIR specification to know that the JSON structure of a Patient resource contains an `identifier` that has a `system` name/value pair.

```objectscript
 // Put JSON representation of Patient resource into a dynamic object
 set patient = ##class(%DynamicObject).%FromJSONFile("c:\localdata\myPatient.json")
 //Searching for a identifier with a specific system
 set mySystem = "urn:oid:1.2.36.146.595.217.0.1"
 //Approach 1: Use an Iterator
 if $isobject(patient.identifier)
 {
   set identifierIterator = patient.identifier.%GetIterator()
   while identifierIterator.%GetNext(, .identifier)
   {
     if identifier.system = mySystem
     {
       write "Found identifier: " _ identifier.value,!
     }
   }
 }
 //Approach 2: Use a 'for' loop
 if $isobject(patient.identifier)
 {
   for i=0:1:patient.identifier.%Size()-1
   {
     set identifier = patient.identifier.%Get(i)
     if identifier.system = mySystem
     {
       write "Found identifier: " _ identifier.value,!
     }
   }
 }
```

**Extracting a Value**

The following code fragment extracts the family name from the Patient resource.

```objectscript
 if $isobject(patient.name) && (patient.name.%Size() > 0)
 {
   set myFamilyname = patient.name.%Get(0).family
 }
```

**Modifying a Value**

The following code fragment sets the Patient resource’s `active` field, which is a boolean, to `0`.

```objectscript
 do patient.%Set("active", 0, "boolean")
```

**Adding a New JSON Object**

When you want to add a new JSON object to an existing dynamic object, you can choose whether to use an ObjectScript syntax or a JSON syntax. For example, the following code adds a new `identifier` to the patient, using two different approaches that have the same result.

```objectscript
 set mySystem = "urn:oid:1.2.36.146.595.217.0.1"
 set myValue = "ABCDE"
 // Approach 1: Use JSON syntax
 if '$isobject(patient.identifier) {
   set patient.identifier = ##class(%DynamicArray).%New()
  }
 do patient.identifier.%Push({
   "type": {
     "coding": [
       {
         "system": "http://terminology.hl7.org/CodeSystem/v2-0203",
         "code": "MR"
       }
     ]
   },
   "system": (mySystem),
   "value": (myValue)
 })
 //Approach 2: Use ObjectScript syntax
 set identifier = ##class(%DynamicObject).%New()
 set typeCode = ##class(%DynamicObject).%New()
 set typeCode.system = "http://terminology.hl7.org/CodeSystem/v2-0203"
 set typeCode.code = "MR"
 set identifier.type = ##class(%DynamicObject).%New()
 set identifier.type.coding = ##class(%DynamicArray).%New()
 do identifier.type.coding.%Push(typeCode)
 set identifier.system = mySystem
 set identifier.value = myValue
 if '$isobject(patient.identifier)
  {
   set patient.identifier = ##class(%DynamicArray).%New()
  }
  do patient.identifier.%Push(identifier)
```

<a id="HXFHIR_data_classes"></a>

### 3.2 FHIR Object Classes

The FHIR standard defines a huge number of resource types, with numerous elements, structures, and data constraints. Remembering the exact syntactic details for all of the resource types is a burden, and something as simple as misspelling a field name can result in errors and failure. FHIR payloads typically reside in `%DynamicAbstractObject` (DAO) structures, which are invisible to the auto-completion tooling within the InterSystems IRIS for Health ecosystem.

InterSystems IRIS for Health provides a set of FHIR R4 object classes, included in `HSLIB`, that enable your IDE to provide auto-completion prompts for FHIR resources, shifting the cognitive burden from recall to reference. You don’t have to remember how to spell an element name; the IDE reminds you.

> **Figure 1** — image omitted (see PDF page 13)

<a id="HXFHIR_data_classes_features"></a>

#### 3.2.1 Features of the FHIR Object Classes

Each R4 resource has a corresponding ObjectScript class in the `HS.FHIRModel.R4` package. For example, the `HS.FHIRModel.R4.AllergyIntolerance` class corresponds to the AllergyIntolerance resource. These classes streamline development by providing a shared, predictable framework of data structures and methods for resources and constituent elements, as defined by the base specification.

Within the `FHIRModel` framework:

- Elements unique to a resource are modeled by a class within a subpackage named `HS.FHIRModel.R4.[ResourceName]X`, For example, `HS.FHIRModel.R4.AllergyIntoleranceX.Reaction` models the data structure of an AllergyIntolerance resource’s `reaction` element.
- A collection of elements is modeled by a class named `SeqOf[ElementClassName]`. For a collection that is unique to a resource, this class is implemented within the `[ResourceName]X` subpackage. For example, the `HS.FHIRModel.R4.AllergyIntoleranceX.SeqOfAllergyIntoleranceXReaction` models the collection of `reaction` elements for an AllergyIntolerance resource.

> **Figure 2** — image omitted (see PDF page 14)

- A resource class includes an `Include[ElementName]()` method for each complex element or collection of elements within it. This method adds the appropriate nested data structure for the element or collection to the resource object.
- A collection class includes a `MakeEntry()` method, which adds a new element to the collection object. The following example illustrates both `MakeEntry()` and `Include[ElementName]()`:

  ```objectscript
  Set claim = ##class(HS.FHIRModel.R4.Claim).%New()
  Do claim.IncludeInsurance()
  Set ins = claim.insurance.MakeEntry()
  Do ins.includeCoverage()
  Set ins.coverage.display = "Supra Health"
  (...)
  ```

- All classes implement a common set of methods for fetching, navigating, and mutating their contents. These methods are inherited from the `%Library.AbstractSet` class.
- A dynamic abstract object that represents the JSON for a FHIR resource can be converted to an instance of its corresponding `FHIRModel` class using the `fromDao()` class method. Conversely, an instance of a `FHIRModel` class that represents a FHIR resource can be converted to a dynamic abstract object using the `toDao()` method. It can then be converted to a valid JSON payload using the dynamic object's `%ToJSON()` method. Alternately, you can use the FHIRModel class’s `toString()` method to directly generate the string-formatted JSON payload.
- You can extend the FHIR object classes as needed.

<a id="HXFHIR_data_classes_methods"></a>

#### 3.2.2 Methods for Use with FHIR Objects

This list includes the methods you will most likely need when converting between FHIR resources represented as Dynamic Abstract Object (DAO) structures and FHIR objects, and when working with FHIR objects. For more detail about these methods, or for additional methods, see the `%Library.AbstractSet` class or the relevant `HS.FHIRModel.R4` subclasses in the class reference.

A likely workflow is something like this:

1. receive a FHIR resource as a JSON payload.
2. Convert the JSON payload to a `%DynamicObject` (a subclass of `%DynamicAbstractObject`), as described in [Working with FHIR Data](#HXFHIR_data_structure).
3. Convert the `%DynamicObject` to an object of the analogous `FHIRModel` class using `fromDao()`.
4. Work with the FHIR object as needed.
5. Convert the FHIR object back into JSON format using `toString()`.

**3.2.2.1 Conversion Methods for FHIR Objects**

**fromDao(dao As %DynamicAbstractObject) As <HS.FHIRModel.R4 subclass>**

Converts from DAO to the specified FHIR object. For example, to convert from a JSON payload `dao` to a FHIR object `cls`:

```objectscript
Set rType = dao.resourceType
Set cls = $CLASSMETHOD("I4H.FhirR4."_rType,"fromDao",dao)
```

**toDao() As %DynamicAbstractObject**

Converts from FHIR object to DAO. For example, to convert the FHIR object `cls` to a DAO:

```objectscript
Set newDao = cls.toDao()
```

**toString()**

Converts from FHIR object directly to string-formatted JSON payload. For example, to convert the FHIR object `cls` directly to a JSON payload, a string:

```objectscript
Set payload = cls.toString()
```

**3.2.2.2 Fetch Methods for FHIR Objects**

For detailed examples of these fetch methods, see [Iteration in the FHIR Object Model](#HXFHIR_data_classes_iteration).

**get(key As %DataType) as %Any**

Get the element identified by the given key, which may be either a label for key-value collections or a numeric position in a zero-based sequence.

**iterator() as %Iterator**

Return an interator over the members of this set. The object returned will have the following methods:

- `hasNext()` — returns true (1) if there is more data waiting to be processed.
- `next()` — returns an actual tuple with properties named key and value, drawn from the data in the queue.

**3.2.2.3 Set and Clear Operations for FHIR Objects**

To invoke the set and clear methods, use `Do [object].[method]` syntax. For example, for the `add()` method:

```objectscript
Do item.IncludeEncounter()
Set ref = item.encounter.MakeEntry()
Set ref.reference = "urn:uuid:d8c2b161-7e3e-4e7f-9adc-ae464a9608bc"
Do item.encounter.add(ref)
```

**add(value As %Any) as %AbstractSet**

Sequences only. Append the new member `value` to the sequence.

**addAll(values As %AbstractSet) as %AbstractSet**

Sequences only. Append all members of the sequence `values` to the current sequence.

**clear()**

Remove all elements from the current set.

**put(key As %DataType, value As %Any) as %AbstractSet**

Labeled sets only. Put `value` into the set and associated it with the label `key`. If an element is already associated with the label `key`, replace it with the new `value`.

**putAll(keys As %AbstractSet, values As %AbstractSet) as %AbstractSet)**

Labeled sets only. Put all `{keys[n], values[n]}` elements into the set for all `n` in `values`.

**remove(key As %DataType) as %Any**

Remove the member identified by `key` from the set.

**replace(key As %DataType, value As %Any) as %AbstractSet**

Labeled sets only. Replace the value of the element identified by `key` with the new `value` provided.

**3.2.2.4 Introspection Operations for FHIR Objects**

**apply(expression As %Any) as %AbstractSet**

Return an array of members matching the provided SQL/JSON Path Language (JPL) expression. For example, to find the email address or addresses associated with a particular doctor resource:

```objectscript
Set key = "system"
Set value = "email"
Set query = "$[*]?(@."_key_"=='"_value_"')"
Set email = doctor.telecom.apply(query)
```

**contains(key As %DataType) as %Boolean**

Returns `true` (1) if `key` is currently a non-null member of the set or sequence; otherwise returns `false` (0). If the set is labeled, `key` should be a string; if dealing with a sequence, `key` should be a numeric value greater than or equal to zero.

**containsAll(array As %DynamicArray) as %Boolean**

Returns `true` (1) if the set contains all keys listed in `array`.

**size() as %Integer**

Returns the number of non-null members in this set.

<a id="HXFHIR_data_classes_best_practices"></a><a id="HXFHIR_data_classes_iteration"></a>

#### 3.2.3 Practical Hints for the FHIR Object Model

The following topics offer suggestions and examples of ways to make the most effective use of the FHIR object model.

**3.2.3.1 Iteration in the FHIR Object Model**

The following coding pattern may be applied anywhere in the FHIR object model, whether the underlying data resides in dynamic or static objects:

1. Use the `iterator()` method to request an iterator from a container class.
2. Use the `hasNext()` method to loop as long as there is new data to visit. Within the loop:
  a. Use the `next()` method to fetch the next key/value or index/value pair.
  b. Use `.key` and `.value` to process the data as needed.

The following example starts with `list`, a collection of FHIR resource records in sequence, such as you might find in the entry collection of a Bundle resource. It iterates over the collection, inspecting the `resourceType` field of each entry, and populates `summary`, a dynamic object with a count of how many of each type of resource was discovered:

```objectscript
Set summary = {}
Set itr = list.iterator()
While (itr.hasNext()) {
     Set rsc = itr.next().value
     Set rscName = rsc.resourceType
     Set count = summary.%Get(rscName,0)+1
     Do summary.%Set(rscName,count)
}
```

We can follow the same pattern to output the results, even though we have explicitly told the system that the summary object was a DAO. In this case, we see the keys as well as the values, rather than simply visiting each node in order:

```objectscript
Write !,"BUNDLE SUMMARY:",!
Write $J("RESOURCE TYPE",35)_"   COUNT",!
Set itr = summary.iterator()
While (itr.hasNext()) {
     Set node = itr.next()
     Write $J(node.key,35)_"   "_node.value,!
}
```

**3.2.3.2 Focusing the IDE’s FHIR Object Model Autocompletion Suggestions**

If you provide a few hints to the IDE, it can offer more meaningful suggestions regarding class, method, and property names when offering auto-completion options.

**#dim Directives**

One of the simplest ways to empower the IDE to provide useful hints is to make use of the `#dim` directive. For example:

```
#dim info As HS.HC.FHIRModel.R4.ClaimX.SupportingInfo
```

This example informs the IDE that the variable will refer to an instance of a SupportingInfo data structure within a Claim resource, significantly narrowing down the set of likely auto-completion options.

**%New() Directives**

A `%New()` directive will both allocate a new top-level resource and inform the IDE of the base type to be associated with the ORef. For example:

```objectscript
Set claim = ##class(HS.HC.FHIRModel.R4.Claim).%New()
```

Based on this directive, the IDE can offer suggestions for method and property names for any token prefixed by ‘claim.’ based on the class definition for `Claim.cls`.

**ClassMethod Declarations**

FHIR object classes are simply type definitions for ORefs, and they can be used when defining parameters to any method, providing crucial hints to the IDE to offer meaningful auto-completion suggestions. For example:

```objectscript
ClassMethod ExtractData(bundle As HS.HC.FHIRModel.R4.Bundle)
```

This example tells the system to treat the incoming ORef as an instance of a Bundle resource, while also enabling the IDE to offer suggestions regarding the proper structure and functionality of a Bundle class whenever ‘bundle.’ is referenced.

<a id="HXFHIR_server_requests_bulk"></a>

### 3.3 Data Load Utility

> [!NOTE]
> You can access the data load utility directly, as described in this topic. Alternatively, you can access the data load utility via the management portal. To do so:

1. Navigate to **Home > Health**, click **FHIR** in the banner
2. On the card for the desired FHIR server, open the menu and choose **Load Resources**.

The Data Load utility sends resources and bundles that are stored in a local system directory directly to the FHIR server with or without going over HTTP. The local FHIR data fed into the Data Load utility can be individual resources, bundles, or both. The data can be provided in any combination of JSON, NDJSON, and XML files with valid file extensions (`.json`, `.ndjson`, `.xml`). A common use of this utility is feeding large amounts of synthetic data from open source patient generators into the FHIR server.

When loading a high volume of FHIR bundles simultaneously, best practice to avoid potential performance issues is to exclude common resources (such as Organization, Practitioner, and Location) from individual bundles and instead load them into the FHIR store separately using a batch process (for example once daily).

If getting data to the FHIR server as fast as possible is the objective, it is better to send it directly to the server without using HTTP. In this case, pass the `FHIRServer` argument to the Data Load utility along with the server’s endpoint. For example, suppose the server’s endpoint is `/fhirapp/fhir/r4` and the directory that contains FHIR bundles is `c:\localdata`. To run the Data Load utility, navigate to the namespace containing the FHIR endpoint, then enter

```objectscript
 Set status = ##class(HS.FHIRServer.Tools.DataLoader).SubmitResourceFiles(
                      "c:\localdata",
                      "FHIRServer",
                      "/fhirapp/fhir/r4")
```

The utility should print `Completed Successfully` when it is done processing the files. If it does not, you can print any errors by entering `Do $SYSTEM.Status.DisplayError(status)`.

Alternatively, you can send all the bulk data over HTTP by passing `HTTP` along with the name of a Service Registry HTTP service. For more information about creating a HTTP service, see [Managing the Service Registry](HXREG.md#HXREG_ch_service_registry). For example, you could run:

```objectscript
 Set status = ##class(HS.FHIRServer.Tools.DataLoader).SubmitResourceFiles(
                      "c:\localdata",
                      "HTTP",
                      "MyUniqueServiceName")
```

The Data Load utility’s `SubmitResourceFiles()` utility takes optional arguments which control whether it displays progress, logs statistics, limits the number of files in the directory that it will process, or applies a translate table. In addition, you have the option to specify the number of workers to process the files as a multi-threaded operation. For details on these arguments, see `HS.FHIRServer.Tools.DataLoader.SubmitResourceFiles()`.

The utility also provides an API for loading FHIR data asynchronously. Using the methods in this API, you can initiate a new Data Load operation using `Job()`. The `Job()` method returns a job ID for this operation by reference, which you can then use to check its status (using `Status()`), cancel it (using `Cancel()`), and clean up associated globals after it is complete (using `CleanUp()`).

<a id="HXFHIR_server_requests_bulk_gui"></a>

#### 3.3.1 Loading Bundles Using the Management Portal

> [!NOTE]
> This option is available only for non-production FHIR servers.

You can also load custom bundles using the convenient **Load Bundles** menu option in the Management Portal, as follows:

1. In the Management Portal, navigate to **Home** > **Health** > *[MyFHIRNamespace]* > **FHIR Server Management**.
2. In the tile for the relevant FHIR server, open the menu and choose **Load Bundles**.
3. The resulting dialog allows you to load **Custom FHIR bundles**, as follows:

**Custom FHIR bundles**

  Allows a client to upload files to the server, then directly submits the FHIR resources to the FHIR server without going over HTTP.

  a. Choose the radio button for **Custom FHIR bundles** and click **Next**.
  b. Click **Select custom bundles** and browse to the desired bundles.
  c. Click **Load**.

For more details about data loading, or for instructions about using the Data Load Utility to load bundles and resources, see [Data Load Utility](#HXFHIR_server_requests_bulk).

<a id="HXFHIR_fhirpath"></a>

## 4 FHIRPath

> [!IMPORTANT]
> If you are using the cloud version of InterSystems FHIR, this is prerelease documentation. The features described are subject to change and may not yet be available for use.

FHIRPath is a language, similar to XPath, that allows you to navigate an HL7® FHIR® resource to evaluate and extract data from its fields using a straightforward syntax that includes paths, functions, and operations. For example, you could evaluate whether the given name of a Patient contained a value: `Patient.name.given.empty()`. Or you could extract the value of the Patient resource’s `telecom` field, but only if `offical` is the value of its `use` field: `Patient.telecom.where(use = 'official')`.

In FHIRPath, expressions are collection-based. Each function works on one input collection and each binary operator operates on two input collections, and the values returned by the expression are gathered into an output collection. Some functions and operations place constraints on the size of their input collections.

For complete details about FHIRPath including how to build an expression, see the [HL7 FHIRPath specification](https://hl7.org/fhirpath/). InterSystems supports a subset of the functions and operations that are defined in the specification.

<a id="HXFHIR_fhirpath_workflow"></a>

### 4.1 Workflow

With InterSystems technology, the process of using FHIRPath to evaluate and extract data from a resource is straightforward:

> **Figure 3** — image omitted (see PDF page 21)

The following sections provide details about each step in the workflow.

1. [Instantiate HS.FHIRPath.API](#HXFHIR_fhirpath_workflow_instantiate)
2. [Parse the FHIRPath Expression](#HXFHIR_fhirpath_workflow_parse)
3. [Evaluate the Resource](#HXFHIR_fhirpath_workflow_evaluate)
4. [Work with the Results](#HXFHIR_fhirpath_workflow_results)

Workflow examples:

- [evaluate() Method](#HXFHIR_fhirpath_workflow_example_evaluate)
- [evaluateArray() Method](#HXFHIR_fhirpath_workflow_example_evaluateArray)
- [evaluateToJson() Method](#HXFHIR_fhirpath_workflow_example_json)

<a id="HXFHIR_fhirpath_workflow_instantiate"></a>

#### 4.1.1 Instantiate HS.FHIRPath.API

The process of using FHIRPath to evaluate and extract data from a resource begins with calling `HS.FHIRPath.API.getInstance()`. When you call this method, you must specify the [FHIR package](HXFHIRADM.md#HXFHIRADM_server_customize_packages) that corresponds to a version of FHIR. For example, if the resources you are evaluating conform to FHIR R4, the corresponding package ID is currently `hl7.fhir.r4.core@4.0.1`. In this case, instantiating `HS.FHIRPath.API` would look like:

```objectscript
 set fhirPathAPI = ##class(HS.FHIRPath.API).getInstance($lb("hl7.fhir.r4.core@4.0.1"))
```

You can obtain the IDs of the currently loaded packages using the Management Portal or ObjectScript:

- Management Portal — Navigate to **Home** > **Health** > *MyFHIRNamespace* > **FHIR Configuration**, and select the **Package** **Configuration** card. The package ID is obtained by appending the `@` symbol and version number to the name of the package. For example, the ID of the following package is `hl7.fhir.r4.core@4.0.1`:
- ObjectScript — To list package IDs programmatically, see [Listing Available Packages](HXFHIRADM.md#HXFHIRADM_server_customize_profile_api_list).

The `HS.FHIRPath.API` object includes the methods used to parse FHIRPath expressions and evaluate resources. This object is also included as a property on the `HS.FHIRMeta.API` object under the `FHIRPathAPI` property.

<a id="HXFHIR_fhirpath_workflow_parse"></a>

#### 4.1.2 Parse the FHIRPath Expression

Once you have instantiated the `HS.FHIRPath.API` object, you are ready to parse the FHIRPath expression. The method that parses the expression, `HS.FHIRPath.API.parse()`, returns a tree structure that is used by the methods that evaluate a resource. For example, assuming you have an object named `fhirPathAPI` instantiated as shown in the previous section:

```objectscript
 set tree = fhirPathAPI.parse("name.given.empty()")
```

<a id="HXFHIR_fhirpath_workflow_evaluate"></a>

#### 4.1.3 Evaluate the Resource

Once you have parsed the FHIRPath expression, you can use its tree structure to evaluate or extract data from a resource. Two evaluation methods are available:

- `HS.FHIRPath.API.evaluate()` — The `evaluate()` method returns the results of the evaluation in a *multidimensional* array.
- `HS.FHIRPath.API.evaluateToJson()` — The `evaluateToJson()` method returns the collection in a *dynamic* array.

In both cases, the resource being evaluated is passed into the method as a dynamic object. The tree that was returned by the `parse()` method is also passed as an argument. For example:

```objectscript
 set tree = fhirPathAPI.parse("name.given.empty()")
 // myResource is a dynamic object
 do fhirPathAPI.evaluate(myResource, tree, .OUTPUT)
 set DynArray = fhirPathAPI.evaluateToJson(myResource, tree)
```

An additional method, `HS.FHIRPath.API.evaluateArray()`, can be used to parse the multidimensional array returned by the `evalaute()` method.

<a id="HXFHIR_fhirpath_workflow_results"></a>

#### 4.1.4 Work with the Results

While working with results in a *dynamic* array that is produced by `evaluateToJson()` has its benefits, the *multidimensional* array produced by `evaluate()` contains additional information that is not otherwise available. The following provides a guide to the data in the multidimensional array, assuming that your response to `evaluate()` was returned in a variable named `OUTPUT`.

| Node | Description |
| --- | --- |
| OUTPUT | Number of nodes in the array that contain values. |
| OUTPUT(n) | Value of the nth element of the array. |
| OUTPUT(n,"t") | Data type of the nth element in the array, including<br>identifying FHIR data types. |

You can further parse the returned multidimensional array using the `evaluateArray()` method.

By contrast. when using the `evaluateToJson()` method to produce a dynamic array, you can determine whether the data type is a string, boolean, number, or object from looking at the values in the array, but you cannot determine the FHIR data type.

<a id="HXFHIR_fhirpath_workflow_example_evaluate"></a>

#### 4.1.5 Workflow Example: evaluate() Method

This example includes the resource being evaluated, the ObjectScript needed to evaluate the resource, and a look at the multidimensional array produced by the evaluation.

**Sample Resource**

```objectscript
 set myResource = {
   "resourceType":"Patient",
   "telecom": [
     {
       "system": "phone",
       "value": "(03) 5555 6473",
       "use": "official"
    },
    {
      "system": "phone",
      "value": "(03) 5555 6473",
      "use": "home"
    },
    {
      "system": "email",
      "value": "myName@email.com",
      "use": "official"
     }
   ]
 }
```

**Extracting Data from the Resource**

```objectscript
 set fhirVersion = $lb("hl7.fhir.r4.core@4.0.1")
 set fhirPathAPI = ##class(HS.FHIRPath.API).getInstance(fhirVersion)
 set tree = fhirPathAPI.parse("telecom.where(use = 'official')")
 do fhirPathAPI.evaluate(myResource, tree, .OUTPUT)
```

**Viewing the Multidimensional Array**

If you used the `zw OUTPUT` command in the InterSystems Terminal to view the multidimensional array returned by `evaluate()`, the result would be:

```
OUTPUT=2
OUTPUT(1)={"system":"phone","value":"(03) 5555 6473","use":"official"}
OUTPUT(1,"t")="ContactPoint"
OUTPUT(2)={"system":"email","value":"myName@email.com","use":"official"}
OUTPUT(2,"t")="ContactPoint"
```

Notice that the values are identified as a `ContactPoint` FHIR data type.

<a id="HXFHIR_fhirpath_workflow_example_evaluateArray"></a>

#### 4.1.6 Workflow Example: evaluateArray() Method

This example takes the multidimensional array produced by the evaluation in the `evaluate()` example above as input and demonstrates the ObjectScript needed to evaluate the resulting array, and looks at the multidimensional array produced by the evaluation.

**Extracting Data from the Output Array**

```objectscript
 Merge INPUT = OUTPUT
 Kill OUTPUT
 Set tree = fhirPathAPI.parse("ContactPoint.value")
 do fhirPathAPI.evaluateArray(.INPUT, tree, .OUTPUT)
```

**Viewing the Multidimensional Array**

If you used the `zw OUTPUT` command in the InterSystems Terminal to view the multidimensional array returned by `evaluateArray()`, the result would be:

```
OUTPUT=2
OUTPUT(1)="(03) 5555 6473"
OUTPUT(1,"t")="string"
OUTPUT(2)=”myName@email.com"
OUTPUT(2,"t")="string"
```

Notice that the values are identified by their ObjectScript data type (string, boolean, number, or object).

<a id="HXFHIR_fhirpath_workflow_example_json"></a>

#### 4.1.7 Workflow Example: evaluateToJson() Method

This example includes the resource being evaluated, the ObjectScript needed to evaluate the resource, and a look at the dynamic array produced by the evaluation.

**Sample Resource**

```objectscript
 set myResource = {
   "resourceType":"Patient",
   "name": [
     {
       "family": "Cooper",
       "given": [
         "James",
         "Fenimore"
       ]
     }]
 }
```

**Evaluating the Resource**

```objectscript
 set fhirVersion = $lb("hl7.fhir.r4.core@4.0.1")
 set fhirPathAPI = ##class(HS.FHIRPath.API).getInstance(fhirVersion)
 set tree = fhirPathAPI.parse("name.given.empty()")
 set dynArray = fhirPathAPI.evaluateToJson(myResource, tree)
```

**Viewing the Dynamic Array**

If you used the `zw dynArray` command in the InterSystems Terminal to view the dynamic array, the result would be:

```
dynArray=[false]
```

<a id="HXFHIR_fhirpath_functions"></a>

### 4.2 Functions

<a id="GENSYM__1"></a>

The FHIRPath specification defines a wide range of functions that can be used in an expression. InterSystems supports a subset of those functions.

**Table 4–1: Supported FHIRPath Functions**

| Function | Example |
| --- | --- |
| [ ] (index) | Practitioner.name[1] |
| aggregate | item.factor.aggregate($total+$this,0) |
| as | Condition.abatement.as(string) |
| children | Encounter.participant.children().ofType(Reference) |
| descendants | Bundle.descendants().ofType(Patient) |
| empty | Patient.contact.where(relationship = 'N').name.empty() |
| endsWith | 'abcdefg'.endsWith('efg') |
| exists | Patient.telecom.exists(system = 'phone') |
| extension | extension('http://intersystems.com/fhir/extn/sda3/lib/code-table-detail-care-provider-description').value<br>as string |
| first | Patient.telecom.where(system = 'phone').first() |
| hasExtension | Returns true if any of the input collection have an extension with the specified URL.<br>(This function is not in the FHIRPath v2.0.0 specification.) |
| iif | iif(1=1,2,3) |
| indexOf | 'abcdefg'.indexOf('cd') |
| is | Condition.abatement.is(dateTime) |
| last | Patient.name.first().given.last() |
| not | Bundle.entry.resource.ofType(Patient).gender.not() |
| ofType | Bundle.entry.resource.ofType(Patient) |
| resolve | Organization.partOf.resolve() |
| skip | Bundle.entry.resource.ofType(Encounter).skip(5) |
| startsWith | 'abcdefg'.startsWith('abc') |
| substring | 'abcdefg'.substring(1, 2) |
| tail | Bundle.entry.resource.ofType(Observation).tail() |
| take | Patient.name.take(1) |
| union | Practitioner.name.family.union(Practitioner.id) |
| where | Patient.telecom.where(use = 'official') |

<a id="HXFHIR_fhirpath_operations"></a>

### 4.3 Operations

The FHIRPath specification defines a wide range of operations that can be used in an expression. InterSystems supports a subset of those operations.

<a id="GENSYM__2"></a>

**Table 4–2: Supported FHIRPath Operations**

| Operation | Example |
| --- | --- |
| + (addition) | 8 + 3<br>5 seconds + 3 seconds<br>'string1' + ' and ' + 'string2' |
| & (string concatenation) | 'string1' & ' and ' & 'string2' |
| = (equals) | Practitioner.name[0].family = 'Cooper'<br>Practitioner.meta.versionId = 10 |
| != (not equals) | Practitioner.name[1].family != 'Smith' |
| \| (union collections) | Practitioner.name.family \| Practitioner.id |
| and | true and false |
| as | See implementation notes. |
| implies | Patient.name.given.exists() implies<br>Patient.name.family.exists() |
| is | Practitioner.name[0] is HumanName |
| or | true or false |
| xor | true xor false |

<a id="HXFHIR_as_imp_note"></a>

**Implementation Notes for** `as`

According to the FHIRPath specification, the left operand of the [`as`](https://hl7.org/fhirpath/#as-type-specifier) operation must be a collection with a *single item*. However, the InterSystems implementation of FHIRPath allows this collection to have multiple values. For example, suppose you have an Observation with *multiple* extensions that reference a Patient. With the InterSystems implementation of FHIRPath, the following expression would still be valid: `extension.value as Reference`.

<a id="HXFHIR_fhirpath_cache"></a>

### 4.4 Improving Performance

InterSystems provides an in-memory cache that can store parsed FHIRPath expressions, improving performance when you have a set of expressions that are repeated frequently. Once the cache is enabled, tree structures produced by the `parse()` method are stored until the cache is cleared.

To enable the in-memory cache, call:

```objectscript
 do fhirPathAPI.enableCache(1)
```

To disable the cache, call:

```objectscript
 do fhirPathAPI.enableCache(0)
```

<a id="HXFHIR_server_customize_operations"></a>

## 5 Custom FHIR Operations

> [!IMPORTANT]
> If you are using the cloud version of InterSystems FHIR, this is prerelease documentation. The features described are subject to change and may not yet be available for use.

The FHIR server supports HL7® FHIR® [operations](https://www.hl7.org/fhir/operations.html) that perform special functions based on requests from the FHIR client

using an RPC-like approach rather than a RESTful one. These can be standard FHIR operations like `$everything` or custom ones. FHIR servers using or extending the Resource Repository already support certain standard FHIR operations (see [Supported FHIR Operations](HXFHIRSTD.md#HXFHIRSTD_operations) for a complete list).

The following is an overview of the process of adding FHIR operations to your FHIR server.

1. Subclass the FHIR server’s architecture. For details, see [Pre-Installation Subclassing](HXFHIRADM.md#HXFHIRADM_server_customize_arch_functionality_implement).
2. Create a subclass of `HS.FHIRServer.API.OperationHandler`. If you are using the [Resource Repository](HXFHIROVW.md#HXFHIROVW_storage_json), subclass `HS.FHIRServer.Storage.BuiltInOperations` instead of `HS.FHIRServer.API.OperationHandler` so you do not lose the default operations like `$everything`. As a best practice, you might want to create a separate subclass for each operation, and then create a master class that inherits from all of them.
3. In your Interactions subclass, override the value of the `OperationHandlerClass` parameter to be the classname of the operation subclass that you just created.
4. [Write a method](#HXFHIR_server_customize_operation_method) for each operation in your operation handler subclass.
5. [Add the operations to the CapabilityStatement resource](#HXFHIR_server_customize_operation_capabilityStatement).

The following sections provide more details on the last two steps of the process.

<a id="HXFHIR_server_customize_operation_method"></a>

### 5.1 Writing Methods for Custom Operations

Operations supported by the FHIR server correspond directly to methods in the operation handler subclass. The names of these methods must conform to the following syntax:

`FHIRScopeOpOperationName`

Within this syntax, the variables are:

- *Scope* identifies the type of endpoint to which the FHIR client is appending the operation. Possible values are:
  - `System` — Identifies operations that are appended to a “base” FHIR endpoint (for example, http://fhirserver.org/fhir). These operations apply to the entire server.
  - `Type` — Identifies operations that are appended to a FHIR endpoint with a resource type (for example, http://fhirserver.org/fhir/Patient). These operations work with all instances of the specified resource type.
  - `Instance` — Identifies operations that are appended to a FHIR endpoint that points to a specific instance of a resource (for example, http://fhirserver.org/fhir/Patient/1). These operations work solely with a specific instance of a resource.
- *OperationName* is the `$` operation that the FHIR client appends to its call to the server.

The following table of examples shows the correlation between method names and the operations called by a FHIR client.

| Method name | REST client call to the operation |
| --- | --- |
| FHIRSystemOpMyoperation | http://fhirserver.org/fhir/$myoperation |
| FHIRTypeOpValidate | http://fhirserver.org/fhir/Observation/$validate |
| FHIRInstanceOpEverything | http://fhirserver.org/fhir/Patient/1/$everything |

If your operation contains a hyphen (`-`), just remove the hyphen from the method name. For example, if the system-wide operation is `$my-operation`, name the method `FHIRSystemOpMyoperation`.

The following is an example of the method signature for `$everything`:

```objectscript
ClassMethod FHIRInstanceOpEverything(pService As HS.FHIRServer.API.Service,
                                     pRequest As HS.FHIRServer.API.Data.Request,
                                     pResponse As HS.FHIRServer.API.Data.Response) {}
```

<a id="HXFHIR_server_customize_operation_capabilityStatement"></a>

### 5.2 Adding the Operation to Capability Statement

The Capability Statement of the FHIR server should include all of the operations that the server supports. You have two choices for updating the Capability Statement with new operations:

- Manually add the operations to the Capability Statement. This approach has one drawback: the Capability Statement is sometimes regenerated, for example, when adding a new search parameter, and manual modifications are lost upon regeneration. For details on this process, see [Manually Updating Capability Statement](HXFHIRADM.md#HXFHIRADM_server_customize_arch_capability_retrieve).
- Modify the `AddSupportedOperations()` method in your operation handler subclass to automatically add the new operation to the Capability Statement when it is regenerated. See the following section for details on this approach.

You can use the following two-step procedure to automatically add a new operation to the Capability Statement.

1. Add the operation to the `AddSupportedOperations()` method of the operation handler subclass. When the command-line utility generates the server’s Capability Statement, it takes the supported operations from this method. As an example, the operation handling class for a server that supports the `$everything` operations would include a method that looked like:

  ```objectscript
  ClassMethod AddSupportedOperations(pMap As %DynamicObject)
    {
      Do pMap.%Set("everything","http://hl7.org/fhir/OperationDefinition/patient-everything")
    }
  ```

  If the superclass of your operation handling class already includes some operations, be sure to call the `AddSupportedOperations()` method of that superclass within the `AddSupportedOperations()` of the subclass. For example, the method of the operation handling subclass might look like:

  ```objectscript
  ClassMethod AddSupportedOperations(pMap As %DynamicObject)
    {
      Do ##class(HS.FHIRServer.MySuperclass.Validate).AddSupportedOperations(pMap)
      Do pMap.%Set("everything", "http://hl7.org/fhir/OperationDefinition/patient-everything")
    }
  ```

  If you created a subclass for each operation and a master class that inherits from all of them, make sure the master class calls the `AddSupportedOperations()` method of each operation’s subclass.

2. Use the command-line utility to regenerate the Capability Statement:
  a. From the InterSystems Terminal, change to the FHIR server’s namespace. For example:

    ```objectscript
     set $namespace = "MyFHIRNamespace"
    ```

  b. Run the installation and configuration utility:

    ```objectscript
     do ##class(HS.FHIRServer.ConsoleSetup).Setup()
    ```

  c. Choose the option `Update the CapabilityStatement Resource`.
  d. Select the endpoint you are configuring.
  e. Confirm your selection.

<a id="HXFHIR_server_applications"></a>

## 6 Bypassing the InterSystems FHIR Client

> [!IMPORTANT]
> If you are using the cloud version of InterSystems FHIR, this is prerelease documentation. The features described are subject to change and may not yet be available for use.

When using a server-side application to make HL7® FHIR® requests to the internal FHIR server, your application should usually use the standard FHIR client. For details about using these built-in classes, see [FHIR Client](#HXFHIR_client).

However, you may want to use a custom ObjectScript class so you can interact with the repository without making a request through the Service. For example, you might want to perform a write operation even though the server restricts requests to read-only interactions. In this case, you can [bypass the Service](#HXFHIR_server_requestProgram_interactions).

In other cases, you may want to use the same method that the FHIR client and REST handler use, but from a custom class. For details, see [Direct Calls to `DispatchRequest`](#HXFHIR_client_custom_dispatchrequest)

Your ObjectScript application can also [validate a resource](#HXFHIR_data_validate).

<a id="HXFHIR_server_requestProgram_interactions"></a>

### 6.1 Bypassing the Service

A server-side application can call the methods of an [Interactions](HXFHIROVW.md#HXFHIROVW_server_arch_interactions) subclass directly instead of submitting programmatic requests via the Service. For example, an application could call the Interactions subclass’ `Add()` method directly rather than sending a POST request to the Service. This is especially useful to avoid the overhead of normal protocol-level checks done by the Service if you have written an ObjectScript app that complies with FHIR and with the CapabilityStatement of the repo with which you are interacting, and if you are aware that you must submit valid FHIR.

Programmatic calls to methods of the Interactions class pass FHIR data as dynamic objects.

<a id="HXFHIR_client_custom_dispatchrequest"></a>

### 6.2 Direct Calls to DispatchRequest

An ObjectScript application can also act as a FHIR client by calling `DispatchRequest()` directly, which is the method used by the standard FHIR client and the internal FHIR server’s REST handler.

<a id="HXFHIR_server_requestProgram_get"></a>

#### 6.2.1 GET Resources

Your ObjectScript application can use the server’s Service to retrieve resources. For example, assuming `178.16.235.12` is the IP address of InterSystems server and `52783` is the superserver port, a REST call might be:

`GET http://178.16.235.12:52783/fhirapp/namespace/fhir/r4/patient/1`

Using ObjectScript to access the same endpoint looks like:

```objectscript
 set url = "/fhirapp/namespace/fhir/r4"
 set fhirService = ##class(HS.FHIRServer.Service).EnsureInstance(url)
 set request = ##class(HS.FHIRServer.API.Data.Request).%New()
 set request.RequestPath = "/Patient/1"
 set request.RequestMethod = "GET"
 do fhirService.DispatchRequest(request, .response)
```

In this example, the response is a data object (HS.FHIRServer.API.Data.Response) with the JSON response represented in a dynamic object.

> [!NOTE]
> The first request to the server must instantiate the FHIR service by calling the `EnsureInstance()` method. It does not cause problems to make this call before every request, but it takes a miniscule amount of time to check whether the service has been modified.

<a id="HXFHIR_server_requestProgram_post"></a>

#### 6.2.2 POST Resources

You can also post data to the FHIR server programmatically. In the following example, suppose the application is creating a Patient resource that is described in a JSON object in the file MyPatient.json. The ObjectScript code might look like:

```objectscript
 set url = "/csp/fhirapp/namespace/fhir/r4/"
 set fhirService = ##class(HS.FHIRServer.Service).EnsureInstance(url)
 set request = ##class(HS.FHIRServer.API.Data.Request).%New()
 set request.RequestPath = "/Patient"
 set request.RequestMethod = "POST"
 set request.Json = {}.%FromJSONFile("c:\resources\MyPatient.json")
 do fhirService.DispatchRequest(request, .response)
```

In this example, the source of the JSON stored in the request could have come from a dynamic object in your application rather than an external file.

<a id="HXFHIR_server_requestsProgram_xml"></a>

### 6.3 Handling FHIR Data as XML

When you use a REST client to perform CRUD operations on the FHIR server, the FHIR server automatically accepts or returns FHIR data as XML based on the incoming request. However, when you are performing CRUD operations programmatically from a custom ObjectScript class, all data going into the FHIR service must be in JSON format. Likewise, all data returned by the service is in JSON format. The FHIR server provides helper methods to convert XML to JSON and JSON to XML.

To send XML data into the FHIR service, put the XML into a stream object and send it to the `HS.FHIRServer.Service.StreamToJSON()` method, specifying that the format is XML. For example, the following code turns the XML payload into a JSON request that can be passed to the FHIR service:

```objectscript
 set url = "/csp/fhirapp/namespace/fhir/r4/"
 set fhirService = ##class(HS.FHIRServer.Service).EnsureInstance(url)
 set request = ##class(HS.FHIRServer.API.Data.Request).%New()
 set request.Json= fhirService.StreamToJSON(MyStream,"XML")
```

To convert a JSON response from the FHIR service into XML, use the `HS.FHIRServer.Util.JSONToXML.JSONToXML()` method.

<a id="HXFHIR_server_requestsProgram_stream"></a>

### 6.4 Handling FHIR Data as a Stream

The `HS.FHIRServer.Service.StreamToJSON()` method converts an XML or JSON stream into a JSON object so it can be passed to the FHIR service as part of a request. The FHIR service cannot handle a stream directly. The method accepts two arguments: the stream and the format of the data in the stream. For example, the following lines of code turn a JSON stream into a JSON object so it can be sent to the FHIR service:

```objectscript
 set url = "/csp/fhirapp/namespace/fhir/r4/"
 set fhirService = ##class(HS.FHIRServer.Service).EnsureInstance(url)
 set request = ##class(HS.FHIRServer.API.Data.Request).%New()
 set request.Json= fhirService.StreamToJSON(MyStream,"JSON")
```

For XML streams, simply pass `XML` as the second argument.

<a id="HXFHIR_data_validate"></a>

### 6.5 Validating FHIR Resources

Your ObjectScript application can programmatically validate a resource against the FHIR server’s metadata without using the FHIR `$validate` operation as long as the resource is represented as a dynamic object. For example, the following code validates a Patient resource against the server’s FHIR Release 4 metadata, which includes the schema for the Patient resource. When calling the `LoadSchema()` method, you can specify the common name of the FHIR version (for example, `R4` or `STU3`) or the name of the server’s base metadata (for example, `HL7v40` or `HL7v30`).

```objectscript
 // Put JSON representation of Patient resource into a dynamic object
 set patient = ##class(%DynamicObject).%FromJSONFile("c:\localdata\myPatient.json")
 //Validate the patient resource
 set schema = ##class(HS.FHIRServer.Schema).LoadSchema("R4")
 set resourceValidator = ##class(HS.FHIRServer.Util.ResourceValidator).%New(schema)
 do resourceValidator.ValidateResource(patient)
```
