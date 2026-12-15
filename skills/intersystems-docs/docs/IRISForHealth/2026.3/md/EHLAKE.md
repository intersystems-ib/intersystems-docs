---
id: EHLAKE
title: Amazon HealthLake Adapters
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 22
source_pdf: PDF/pdfs.zip!pdfs/pdfs/EHLAKE.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=EHLAKE"
generated_by: pdf2md.py 1.0.0
---

# Amazon HealthLake Adapters

## Contents

- [1 Introduction to HealthLake Connectivity](#1-introduction-to-healthlake-connectivity)
  - [1.1 See Also](#EHLAKE_intro_seealso)
- [2 Using the HealthLake Inbound Adapters](#2-using-the-healthlake-inbound-adapters)
  - [2.1 Introduction to the Adapters](#EHLAKE_inbound_intro)
  - [2.2 Overall Behavior of the Adapters](#EHLAKE_inbound_behavior)
  - [2.3 Creating a Business Service](#EHLAKE_inbound_createbs)
  - [2.4 Implementing the OnProcessInput() Method](#EHLAKE_inbound_onprocessinput)
  - [2.5 Properties of the Input Object](#EHLAKE_inbound_inputobject)
  - [2.6 See Also](#EHLAKE_inbound_seealso)
- [3 Using the HealthLake Business Operation](#3-using-the-healthlake-business-operation)
  - [3.1 Introduction](#EHLAKE_outboundbo_intro)
  - [3.2 Specialized Message Classes](#EHLAKE_outboundbo_expectedmessages)
  - [3.3 See Also](#EHLAKE_outboundbo_seealso)
- [4 Using the HealthLake Outbound Adapter](#4-using-the-healthlake-outbound-adapter)
  - [4.1 Creating a Business Operation to Use the Adapter](#EHLAKE_outbound_creatingoperation)
  - [4.2 Methods of the Adapter](#EHLAKE_outbound_methods)
  - [4.3 See Also](#EHLAKE_outbound_seealso)
- [HealthLake Settings](#EHLAKE_reference)
  - [Settings for the HealthLake Inbound Adapter](#EHLAKE_settings_inbound)
  - [Settings for the HealthLake Inbound Query Adapter](#EHLAKE_settings_inboundquery)
  - [Settings for the HealthLake Outbound Adapter](#EHLAKE_settings_outbound)

<a id="EHLAKE_intro"></a>

## 1 Introduction to HealthLake Connectivity

[Amazon HealthLake](https://aws.amazon.com/healthlake/) is an AWS product that provides a way to store healthcare data as FHIR® resources. InterSystems products are able to retrieve, create, update, and delete resources in a HealthLake data store using business hosts in an interoperability production. Within a production, a business service can use one of the [inbound adapters](#EHLAKE_inbound) to retrieve resources from HealthLake. In addition, a business operation can use the [specialized business operation](#EHLAKE_outboundbo) or the [outbound adapter](#EHLAKE_outbound) to interact with HealthLake, for example, to create a new FHIR resource in a data store.

All the options provide configurable settings that you can use to specify the AWS region to connect to and credentials to use when connecting. You can also use the AssumeRole feature as described in the [Amazon documentation](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html).

If you are new to interoperability productions, including the use of business services, business operations, and adapters, see [Introduction to Interoperability Productions](EGIN.md#EGIN_intro).

<a id="EHLAKE_intro_seealso"></a>

### 1.1 See Also

- [Using the HealthLake Inbound Adapters](#EHLAKE_inbound)
- [Using the HealthLake Business Operation](#EHLAKE_outboundbo)
- [Using the HealthLake Outbound Adapter](#EHLAKE_outbound)
- [HealthLake Settings](#EHLAKE_reference)

<a id="EHLAKE_inbound"></a>

## 2 Using the HealthLake Inbound Adapters

Within a [production](EGIN.md), you can include custom business services that retrieve FHIR® resources from [Amazon HealthLake](https://aws.amazon.com/healthlake/). To do so, create one or more business service classes as described here. Then [add](ECONFIG.md#ECONFIG_bushost) them to your production and [configure them](#EHLAKE_reference).

<a id="EHLAKE_inbound_intro"></a>

### 2.1 Introduction to the Adapters

InterSystems IRIS® data platform provides two inbound adapters that can be used to retrieve FHIR® resources from HealthLake:

- `EnsLib.AmazonHealthLake.InboundAdapter` performs a FHIR® [Read interaction](https://www.hl7.org/fhir/http.html#read), which retrieves a single resource based

  on its ID.

- `EnsLib.AmazonHealthLake.InboundAdapterQuery` performs a FHIR® [Search interaction](https://www.hl7.org/fhir/http.html#search), with a context limited to the

  specified resource type. With this adapter, you receive a bundle that contains the resource, not just the resource by itself.

<a id="EHLAKE_inbound_behavior"></a>

### 2.2 Overall Behavior of the Adapters

Each of the HealthLake inbound adapters provides settings that you can use to specify the location of the FHIR® resources to check for, as well as settings to authenticate to AWS. When included in a business service, each of these adapters periodically polls for available resources. Then at each polling interval:

1. If the adapter finds input from its configured data source, it constructs an input object to hold the data, and it calls the internal `ProcessInput()` method of the business service, passing the object to it. The input object depends upon the adapter.
2. The internal `ProcessInput()` method of the business service receives the input object. It then performs basic production tasks such as maintaining internal information as needed by all business services. You do not customize or override this method, which your business service class inherits.
3. The `ProcessInput()` method then calls your custom `OnProcessInput()` method, passing the input object. The requirements for this method are described in [Implementing the OnProcessInput() Method](#EHLAKE_inbound_onprocessinput).
4. Your custom `OnProcessInput()` method examines the input object and sends it to other hosts in the production (or creates and sends new messages based on the input object).

<a id="EHLAKE_inbound_createbs"></a>

### 2.3 Creating a Business Service

The following list describes the basic requirements of the business service class:

- Your business service class should extend `Ens.BusinessService`.
- In your class, the *ADAPTER* parameter should equal one of the HealthLake inbound adapters:
  - Use `EnsLib.AmazonHealthLake.InboundAdapter` for a FHIR® [Read interaction](https://www.hl7.org/fhir/http.html#read), where you can refer to the exact

    resource needed.

  - Use `EnsLib.AmazonHealthLake.InboundAdapterQuery` for a FHIR® [Search interaction](https://www.hl7.org/fhir/http.html#search), where you need to query

    for the resource.

- Your class should implement the `OnProcessInput()` method, as described in [Implementing the OnProcessInput() Method](#EHLAKE_inbound_onprocessinput).
- For other options and general information, see [Defining a Business Service Class](EGDV.md#EGDV_busservice_creating).

<a id="EHLAKE_inbound_onprocessinput"></a>

### 2.4 Implementing the OnProcessInput() Method

Within your business service class, your `OnProcessInput()` method should have one of the following signatures, depending on the inbound adapter class:

- If you use `EnsLib.AmazonHealthLake.InboundAdapter`:

  ```objectscript
  Method
  OnProcessInput(pInput
  As
  EnsLib.AmazonHealthLake.InboundInput,
                       Output
  pOutput
  As
  %RegisteredObject) As
  %Status {
  }
  ```

- If you use `EnsLib.AmazonHealthLake.InboundAdapterQuery`:

  ```objectscript
  Method
  OnProcessInput(pInput
  As
  EnsLib.AmazonHealthLake.InboundInputQuery,
                       Output
  pOutput
  As
  %RegisteredObject) As
  %Status {
  }
  ```

Where:

- *pInput* is the [input object](#EHLAKE_inbound_inputobject) created by the adapter, using data retrieved from HealthLake.
- *pOutput* is the generic output argument required in the method signature. You can use a more specific message class in the method signature.

The `OnProcessInput()` method should do the following:

1. Examine the input object (*pInput*) and decide how to use it.

  The `PayLoad` property of this object is an instance of `%GlobalBinarySteam` containing the JSON representation of the FHIR resource. Use methods and properties of `%GlobalBinarySteam` to work with this data. See [Properties of the Input Object](#EHLAKE_inbound_inputobject) for information on other properties, which depend on the adapter you are using.

2. Create an instance of the request message, which will be the message that your business service sends.

  For information on creating message classes, see [Defining Messages](EGDV.md#EGDV_messages).

3. For the request message, set its properties as appropriate, using values in the input.
4. Call a suitable method of the business service to send the request to some destination within the production. Specifically, call `SendRequestSync()`, `SendRequestAsync()`, or (less common) `SendDeferredResponse()`. For details, see [Sending Request Messages](EGDV.md#EGDV_busserv_sendmsg).

  Each of these methods returns a status (specifically, an instance of `%Status`).

5. Make sure that you set the output argument (`pOutput`). Typically you set this equal to the response message that you have received. This step is required.
6. Return an appropriate status. This step is required.

<a id="EHLAKE_inbound_inputobject"></a>

### 2.5 Properties of the Input Object

When you use `EnsLib.AmazonHealthLake.InboundAdapter`, the input object is an instance of `EnsLib.AmazonHealthLake.InboundInput`, which has the following properties:

- `PayLoad` is an instance of `%GlobalBinarySteam` containing the JSON representation of the FHIR resource. Use methods and properties of `%GlobalBinarySteam` to work with this data.
- `DatastoreId`, `ResourceId`, `ResourceType` are the ID of the data store, the ID of the resource, and the type of resource from which the data was obtained. These properties are all strings.

When you use `EnsLib.AmazonHealthLake.InboundAdapterQuery`, the input object is an instance of `EnsLib.AmazonHealthLake.InboundInputQuery`, which has the following properties:

- `PayLoad` is an instance of `%GlobalBinarySteam` containing the JSON representation of the FHIR resource. Use methods and properties of `%GlobalBinarySteam` to work with this data.
- `DatastoreId` is the ID of the data store from which the data was obtained. This property is a string.
- `SearchType` is the type of search that was performed. This property is a string.
- `SearchParameters` is the search parameters used to obtain the data. This property is a string.

Your `OnProcessInput()` method should examine these properties and use them as needed for your business case.

<a id="EHLAKE_inbound_seealso"></a>

### 2.6 See Also

- [Using the HealthLake Business Operation](#EHLAKE_outboundbo)
- [Using the HealthLake Outbound Adapter](#EHLAKE_outbound)
- [HealthLake Settings](#EHLAKE_reference)

<a id="EHLAKE_outboundbo"></a>

## 3 Using the HealthLake Business Operation

Within a [production](EGIN.md), you can include a pre-built business operation to access FHIR® resources in [Amazon HealthLake](https://aws.amazon.com/healthlake/). To do so, [add](ECONFIG.md#ECONFIG_bushost) `EnsLib.AmazonHealthLake.BusinessOperation` to your production and [configure it](#EHLAKE_reference). Elsewhere in your production, create messages to send to this business operation. For these messages, use a set of specialized message classes that carry data for FHIR® interactions.

If this business operation does not meet your needs, create a [custom business operation](#EHLAKE_outbound) that directly uses the HealthLake outbound adapter.

<a id="EHLAKE_outboundbo_intro"></a>

### 3.1 Introduction

`EnsLib.AmazonHealthLake.BusinessOperation` is a pre-built business operation that supports FHIR® interactions. This

business operation provides configurable settings that you use to authenticate to Amazon HealthLake. The business operation is designed to receive a specific set of specialized messages and use them for FHIR® interactions. The message classes support the following requests:

- POST
- GET
- PUT
- DELETE
- FHIR search queries

For example, if `EnsLib.AmazonHealthLake.BusinessOperation` receives a message of type `EnsLib.AmazonHealthLake.POSTRequest`, it makes a POST request, using the data store, resource type, and content contained in the message. In each case, this business operation returns an instance of `EnsLib.HTTP.GenericMessage`, with the HealthLake data within the `Stream` property of that instance.

<a id="EHLAKE_outboundbo_expectedmessages"></a>

### 3.2 Specialized Message Classes

InterSystems IRIS® data platform provides the following message classes, recognized as input by `EnsLib.AmazonHealthLake.BusinessOperation`:

- `EnsLib.AmazonHealthLake.POSTRequest`—When `EnsLib.AmazonHealthLake.BusinessOperation` receives this type of message, it creates a POST request using the `Content` and `ResourceType` properties of the message.

  `Content` is the FHIR data in JSON format, and `ResourceType` is the type of resource (such as `Patient`).

- `EnsLib.AmazonHealthLake.GETRequest`—When `EnsLib.AmazonHealthLake.BusinessOperation` receives this type of message, it creates a GET request using the `ResourceID` and `ResourceType` properties of the message.

  `ResourceID` is the ID of the resource and `ResourceType` is the type of resource (such as `Patient`).

- `EnsLib.AmazonHealthLake.PUTRequest`—When `EnsLib.AmazonHealthLake.BusinessOperation` receives this type of message, it creates a PUT request using the `Content`, `ResourceID`, and `ResourceType` properties of the message.

  `Content` is the FHIR data in JSON format, `ResourceID` is the ID of the resource, and `ResourceType` is the type of resource (such as `Patient`).

- `EnsLib.AmazonHealthLake.DELETERequest`—When `EnsLib.AmazonHealthLake.BusinessOperation` receives this type of message, it creates a DELETE request using the `ResourceID` and `ResourceType` properties of the message.

  `ResourceID` is the ID of the resource and `ResourceType` is the type of resource (such as `Patient`).

- `EnsLib.AmazonHealthLake.QueryRequest`—When `EnsLib.AmazonHealthLake.BusinessOperation` receives this type of message, it creates a query request using the `SearchType` and `SearchParameters` properties of the message.

  `SearchType` is the type of resource to query. `SearchParameters` is a comma-separated list of valid FHIR search parameters supported by HealthLake. For a list of search parameters supported by HealthLake, see the [HealthLake Documentation](https://docs.aws.amazon.com/healthlake/latest/devguide/supported-search-healthlake.html).

To use `EnsLib.AmazonHealthLake.BusinessOperation` in a production, customize other business hosts to create instances of these specialized message classes and send them to the `EnsLib.AmazonHealthLake.BusinessOperation`.

In each case, `EnsLib.AmazonHealthLake.BusinessOperation` returns (as output) an instance of `EnsLib.HTTP.GenericMessage`, whose `Stream` property carries data returned from HealthLake.

<a id="EHLAKE_outboundbo_seealso"></a>

### 3.3 See Also

- [Using the HealthLake Inbound Adapters](#EHLAKE_inbound)
- [Using the HealthLake Outbound Adapter](#EHLAKE_outbound)
- [HealthLake Settings](#EHLAKE_reference)

<a id="EHLAKE_outbound"></a>

## 4 Using the HealthLake Outbound Adapter

Within a [production](EGIN.md), you can access FHIR® resources in [Amazon HealthLake](https://aws.amazon.com/healthlake/). If the [pre-built business operation](#EHLAKE_outboundbo) does not meet your needs, you can create a custom business operation that directly uses the HealthLake outbound adapter. After creating the business operation, [add](ECONFIG.md#ECONFIG_bushost) it to your production and [configure it](#EHLAKE_reference).

<a id="EHLAKE_outbound_creatingoperation"></a>

### 4.1 Creating a Business Operation to Use the Adapter

The following list describes the basic requirements of the business operation class:

- Your business operation class should extend `Ens.BusinessOperation`.
- In your class, the *ADAPTER* parameter should equal `EnsLib.AmazonHealthLake.OutboundAdapter`.
- In your class, the *INVOCATION* parameter should specify the invocation style you want to use, which must be one of the following.
  - **Queue** means the message is created within one background job and placed on a queue, at which time the original job is released. Later, when the message is processed, a different background job is allocated for the task. This is the most common setting.
  - **InProc** means the message will be formulated, sent, and delivered in the same job in which it was created. The job will not be released to the sender’s pool until the message is delivered to the target. This is only suitable for special cases.
- Your class should define a *message map* that includes at least one entry. A message map is an XData block entry that has the following structure:

  ```
  XData MessageMap
  {
  <MapItems>
    <MapItem MessageType="messageclass">
      <Method>methodname</Method>
    </MapItem>
    ...
  </MapItems>
  }
  ```

- Your class should define all the methods named in the message map. These methods are known as *message handlers*. Each message handler should have the following signature:

  ```objectscript
  Method Sample(pReq As RequestClass, Output pResp As ResponseClass) As %Status {
  }
  ```

  Here *Sample* is the name of the method, *RequestClass* is the name of a request message class, and *ResponseClass* is the name of a response message class.

  Depending on your use case, you may be able to use the [specialized HealthLake message classes](#EHLAKE_outboundbo_expectedmessages). If not, see [Defining Messages](EGDV.md#EGDV_messages).

  To use the adapter, the method code must call methods of the `Adapter` property of your business operation.

- For other options and general information, see [Defining a Business Operation Class](EGDV.md#EGDV_busop_creating).

The following example shows the general structure that you need:

```objectscript
Class EHLAKE.NewOperation1 Extends Ens.BusinessOperation
{
Parameter ADAPTER = "EnsLib.AmazonHealthLake.OutboundAdapter";
Parameter INVOCATION = "Queue";
Method Sample(pReq As RequestClass, Output pResp As ResponseClass) As %Status
{
  Quit $$$ERROR($$$NotImplemented)
}
XData MessageMap
{
<MapItems>
  <MapItem MessageType="RequestClass">
    <Method>Sample</Method>
  </MapItem>
</MapItems>
}
}
```

<a id="EHLAKE_outbound_methods"></a>

### 4.2 Methods of the Adapter

`EnsLib.AmazonHealthLake.OutboundAdapter` provides the following instance methods:

**MakePOSTRequest()**

```objectscript
method MakePOSTRequest(datastoreId As %String,
                       resourceType As %String,
                       content As %String,
                       Output response As EnsLib.HTTP.GenericMessage) as %Status {
}
```

This method creates an instance of a resource. The arguments are as follows:

- *datastoreId* is the ID of the Amazon HealthLake data store.
- *resourceType* is the type of resource to create.
- *content* is the FHIR data in JSON form. This method can handle *content* as a string or a stream.
- *response*, which is returned as output, is the response from HealthLake.

**MakeGETRequest()**

  ```objectscript
  method MakeGETRequest(datastoreId As %String,
                        resourceType As %String,
                        resourceId As %String,
                        Output response As EnsLib.HTTP.GenericMessage) as %Status {
  }
  ```

  This method obtains an instance of a resource. The arguments are as follows:

- *datastoreId* is the ID of the Amazon HealthLake data store.
- *resourceType* is the type of resource to obtain.
- *resourceId* is the ID of the resource.
- *response*, which is returned as output, is the response from HealthLake.

**MakePUTRequest()**

  ```objectscript
  method MakePUTRequest(datastoreId As %String,
                        resourceType As %String,
                        resourceId As %String,
                        content As %String,
                        Output response As EnsLib.HTTP.GenericMessage) as %Status {
  }
  ```

  This method updates an instance of a resource. The arguments are as follows:

- *datastoreId* is the ID of the Amazon HealthLake data store.
- *resourceType* is the type of resource to obtain.
- *resourceId* is the ID of the resource.
- *content* is the FHIR data in JSON form. This method can handle *content* as a string or a stream.
- *response*, which is returned as output, is the response from HealthLake.

**MakeDELETERequest()**

  ```objectscript
  method MakeDELETERequest(datastoreId As %String,
                           resourceType As %String,
                           resourceId As %String,
                           Output response As EnsLib.HTTP.GenericMessage) as %Status {
  }
  ```

  This method deletes an instance of a resource. The arguments are as follows:

- *datastoreId* is the ID of the Amazon HealthLake data store.
- *resourceType* is the type of resource to delete.
- *resourceId* is the ID of the resource.
- *response*, which is returned as output, is the response from HealthLake.

**MakeQueryRequest()**

  ```objectscript
  method MakeQueryRequest(datastoreId As %String,
                          searchType As %String,
                          searchParameters As %String,
                          Output response As EnsLib.HTTP.GenericMessage) as %Status {
  }
  ```

  This method executes a query and obtains matching resources. The arguments are as follows:

- *datastoreId* is the ID of the Amazon HealthLake data store.
- *searchType* is the type of resource to query.
- *searchParameters* is a comma-separated list of [valid HealthLake search parameters](https://docs.aws.amazon.com/healthlake/latest/devguide/supported-search-healthlake.html). For a list of search parameters supported by HealthLake, see the [HealthLake Documentation](https://docs.aws.amazon.com/healthlake/latest/devguide/supported-search-healthlake.html).
- *response*, which is returned as output, is the response from HealthLake.

<a id="EHLAKE_outbound_seealso"></a>

### 4.3 See Also

- [Using the HealthLake Inbound Adapters](#EHLAKE_inbound)
- [Using the HealthLake Business Operation](#EHLAKE_outboundbo)
- [HealthLake Settings](#EHLAKE_reference)

<a id="EHLAKE_reference"></a>

## HealthLake Settings

This section provides reference information for the HealthLake adapters and the HealthLake business operation:

Also see [Settings in All Productions](ECONFIG.md#ECONFIG_settings).

<a id="EHLAKE_settings_inbound"></a>

### Settings for the HealthLake Inbound Adapter

Provides reference information for settings of `EnsLib.AmazonHealthLake.InboundAdapter`. You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) an business service that uses [this adapter](#EHLAKE_inbound) to your production.

**Summary**

`EnsLib.AmazonHealthLake.InboundAdapter` has the following settings:

| Group | Settings |
| --- | --- |
| HealthLake | DatastoreId, ResourceType, ResourceId, DeleteAfterGET |
| AWS | CredentialsFile, Region, AssumeRole ARN, AssumeRole Session Name, AssumeRole<br>External ID |

The remaining settings are common to all business services. For information, see [Settings for All Business Services](ECONFIG.md#ECONFIG_settings_busserv).

See [Settings for the HealthLake Inbound Query Adapter](#EHLAKE_settings_inboundquery) for information on the other inbound HealthLake adapter.

<a id="EHLAKE_settings_inbound_AssumeRoleARN"></a>

**AssumeRole ARN**

Specifies the ARN (Amazon Resource Name) of the role to assume. See the [Amazon documentation](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) on the AssumeRole feature, which enables you to use a set of temporary security credentials to access AWS resources.

<a id="EHLAKE_settings_inbound_AssumeRoleExternalID"></a>

**AssumeRole External ID**

Specifies a unique identifier that might be required when you assume a role in another account. See the [Amazon documentation](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) on the AssumeRole feature.

<a id="EHLAKE_settings_inbound_AssumeRoleSessionName"></a>

**AssumeRole Session Name**

Specifies an identifier for the assumed role session. For requirements, see the [Amazon documentation](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) on the AssumeRole feature.

<a id="EHLAKE_settings_inbound_CredentialsFile"></a><a id="EHLAKE_settings_inbound_DatastoreId"></a>

**CredentialsFile**

If this setting is blank, Amazon uses the [default credential provider chain](https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/credentials.html) to obtain the credentials needed to access HealthLake. If you prefer to use an AWS credential file, enter its pathname.

<a id="EHLAKE_settings_inbound_DeleteAfterGET"></a>

**DatastoreId**

Specifies the ID of the data store to access.

<a id="EHLAKE_settings_inbound_Region"></a>

**DeleteAfterGET**

If this setting is true, the adapter deletes the data from AWS after retrieving it.

<a id="EHLAKE_settings_inbound_ResourceId"></a>

**Region**

Identifies the AWS region that you want to access. For a list of regions, see [Amazon Regions, Availability Zones, and Local Zones](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.RegionsAndAvailabilityZones.html).

**ResourceId**

Specifies the ID of the resource to access.

<a id="EHLAKE_settings_inbound_ResourceType"></a>

**ResourceType**

Specifies the type of resource to access.

**See Also**

- [Settings for the HealthLake Inbound Query Adapter](#EHLAKE_settings_inboundquery)
- [Using the HealthLake Inbound Adapters](#EHLAKE_inbound)

<a id="EHLAKE_settings_inboundquery"></a>

### Settings for the HealthLake Inbound Query Adapter

Provides reference information for settings of `EnsLib.AmazonHealthLake.InboundAdapterQuery`. You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) an business service that uses [this adapter](#EHLAKE_settings_inboundquery) to your production.

**Summary**

`EnsLib.AmazonHealthLake.InboundAdapterQuery` has the following settings:

| Group | Settings |
| --- | --- |
| HealthLake | DatastoreId, SearchType, SearchParameters |
| AWS | CredentialsFile, Region, AssumeRole ARN, AssumeRole Session Name, AssumeRole<br>External ID |

The remaining settings are common to all business services. For information, see [Settings for All Business Services](ECONFIG.md#ECONFIG_settings_busserv).

See [Settings for the HealthLake Inbound Adapter](#EHLAKE_settings_inbound) for information on the other inbound HealthLake adapter.

<a id="EHLAKE_settings_inboundquery_AssumeRoleARN"></a>

**AssumeRole ARN**

Specifies the ARN (Amazon Resource Name) of the role to assume. See the [Amazon documentation](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) on the AssumeRole feature, which enables you to use a set of temporary security credentials to access AWS resources.

<a id="EHLAKE_settings_inboundquery_AssumeRoleExternalID"></a>

**AssumeRole External ID**

Specifies a unique identifier that might be required when you assume a role in another account. See the [Amazon documentation](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) on the AssumeRole feature.

<a id="EHLAKE_settings_inboundquery_AssumeRoleSessionName"></a>

**AssumeRole Session Name**

Specifies an identifier for the assumed role session. For requirements, see the [Amazon documentation](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) on the AssumeRole feature.

<a id="EHLAKE_settings_inboundquery_CredentialsFile"></a><a id="EHLAKE_settings_inboundquery_DatastoreId"></a>

**CredentialsFile**

If this setting is blank, Amazon uses the [default credential provider chain](https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/credentials.html) to obtain the credentials needed to access HealthLake. If you prefer to use an AWS credential file, enter its pathname.

<a id="EHLAKE_settings_inboundquery_Region"></a>

**DatastoreId**

Specifies the ID of the data store to query.

<a id="EHLAKE_settings_inboundquery_SearchType"></a>

**Region**

Specifies the AWS region that you want to access. For a list of regions, see [Amazon Regions, Availability Zones, and Local Zones](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.RegionsAndAvailabilityZones.html).

**SearchType**

Specifies the resource type of the search, for example, `Patient` or `Observation`.

For example, consider a search like this:

`GET [base]/datastore/12asdf45/Patient?name=Smith&birthdate=1944-08-23`

For this search, specify `SearchType` as `Patient`.

<a id="EHLAKE_settings_inboundquery_SearchParameters"></a>

**SearchParameters**

A comma-separated list of valid FHIR search parameters supported by HealthLake.

For example, consider a search like this:

`GET [base]/datastore/12asdf45/Patient?name=Smith&birthdate=1944-08-23`

For this search, specify `SearchParameters` as `name=Smith&birthdate=1944-08-23`.

For a list of search parameters supported by HealthLake, see the [HealthLake Documentation](https://docs.aws.amazon.com/healthlake/latest/devguide/supported-search-healthlake.html).

**See Also**

- [Settings for the HealthLake Inbound Adapter](#EHLAKE_settings_inbound)
- [Using the HealthLake Inbound Adapters](#EHLAKE_inbound)

<a id="EHLAKE_settings_outbound"></a>

### Settings for the HealthLake Outbound Adapter

Provides reference information for settings of `EnsLib.AmazonHealthLake.OutboundAdapter`. You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) an business operation that uses [this adapter](#EHLAKE_outbound) to your production.

**Summary**

`EnsLib.AmazonHealthLake.OutboundAdapter` has the following settings:

| Group | Settings |
| --- | --- |
| AWS | CredentialsFile, Region, AssumeRole ARN, AssumeRole Session Name, AssumeRole<br>External ID |

The remaining settings are common to all business operations. For information, see [Settings for All Business Operations](ECONFIG.md#ECONFIG_settings_busop).

<a id="EHLAKE_settings_outbound_AssumeRoleARN"></a>

**AssumeRole ARN**

Specifies the ARN (Amazon Resource Name) of the role to assume. See the [Amazon documentation](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) on the AssumeRole feature, which enables you to use a set of temporary security credentials to access AWS resources.

<a id="EHLAKE_settings_outbound_AssumeRoleExternalID"></a>

**AssumeRole External ID**

Specifies a unique identifier that might be required when you assume a role in another account. See the [Amazon documentation](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) on the AssumeRole feature.

<a id="EHLAKE_settings_outbound_AssumeRoleSessionName"></a>

**AssumeRole Session Name**

Specifies an identifier for the assumed role session. For requirements, see the [Amazon documentation](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) on the AssumeRole feature.

<a id="EHLAKE_settings_outbound_CredentialsFile"></a>

**CredentialsFile**

If this setting is blank, Amazon uses the [default credential provider chain](https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/credentials.html) to obtain the credentials needed to access HealthLake. If you prefer to use an AWS credential file, enter its pathname.

<a id="EHLAKE_settings_outbound_Region"></a>

**Region**

Specifies the AWS region that you want to access. For a list of regions, see [Amazon Regions, Availability Zones, and Local Zones](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.RegionsAndAvailabilityZones.html).

**See Also**

- [Using the HealthLake Outbound Adapter](#EHLAKE_outbound)
- [Using the HealthLake Business Operation](#EHLAKE_outboundbo)
