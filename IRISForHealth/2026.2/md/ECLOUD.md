---
id: ECLOUD
title: Accessing Cloud Storage
product: IRISForHealth
version: 2026.2
release: Version 2026.2
doc_date: 2026-09-09
pages: 26
source_pdf: PDF/pdfs.zip!pdfs/pdfs/ECLOUD.pdf
source_url: "https://docs.intersystems.com/irisforhealth20262/csp/docbook/DocBook.UI.Page.cls?KEY=ECLOUD"
generated_by: pdf2md.py 1.0.0
---

# Accessing Cloud Storage

## Contents

- [1 Introduction to Cloud Storage Adapters](#1-introduction-to-cloud-storage-adapters)
- [2 Using the Inbound Adapter for Cloud Storage](#2-using-the-inbound-adapter-for-cloud-storage)
  - [2.1 Overall Behavior of the Adapter](#ECLOUD_inbound_behavior)
  - [2.2 Creating a Business Service](#ECLOUD_inbound_createbs)
  - [2.3 Implementing the OnProcessInput() Method](#ECLOUD_inbound_onprocessinput)
  - [2.4 Properties of the Input Object](#ECLOUD_inbound_inputobject)
  - [2.5 Reprocessing a Blob](#ECLOUD_inbound_reprocessing)
  - [2.6 See Also](#ECLOUD_inbound_seealso)
- [3 Using the Outbound Adapter for Cloud Storage](#3-using-the-outbound-adapter-for-cloud-storage)
  - [3.1 Creating a Business Operation to Use the Adapter](#ECLOUD_outbound_creatingoperation)
  - [3.2 Deleting Blobs](#ECLOUD_outbound_delete)
  - [3.3 Uploading Blobs](#ECLOUD_outbound_upload)
  - [3.4 Prebuilt Cloud Business Operation](#ECLOUD_outbound_bo)
  - [3.5 See Also](#ECLOUD_outbound_seealso)
- [Cloud Adapter Settings](#ECLOUD_settings)
  - [Settings for the Cloud Inbound Adapter](#ECLOUD_settings_inbound)
  - [Settings for the Cloud Outbound Adapter](#ECLOUD_settings_outbound)
- [4 Cloud Storage APIs](#4-cloud-storage-apis)
  - [4.1 Creating a Client](#ECLOUD_api_create)
    - [4.1.1 Closing a Client](#ECLOUD_api_close)
  - [4.2 Working with Buckets](#ECLOUD_api_bucket)
    - [4.2.1 Bucket Details](#ECLOUD_api_bucket_detail)
  - [4.3 Retrieving Blob Information](#ECLOUD_api_blobinfo)
    - [4.3.1 Blob Details](#ECLOUD_api_blobinfo_details)
  - [4.4 Uploading Blobs](#ECLOUD_api_upload)
  - [4.5 Downloading Blobs](#ECLOUD_api_download)
  - [4.6 Single Method for Uploading Blobs](#ECLOUD_uploadblob_singlemeth)
  - [4.7 Single Method for Downloading Blobs](#ECLOUD_downloadblob_singlemeth)
  - [4.8 Deleting Blobs](#ECLOUD_api_delete)
  - [4.9 Working with Presigned Blobs](#ECLOUD_api_presignedblobs)

<a id="ECLOUD_intro"></a>

## 1 Introduction to Cloud Storage Adapters

InterSystems IRIS® makes it easy to retrieve, store, and delete data from a cloud storage provider like Amazon Web Services (AWS), Azure Blob Storage (Azure) or Google Cloud Platform (GCP). When using an InterSystems product to access cloud storage, you have two options: use an interoperability production or call low-level APIs.

Interoperability productions are designed to connect external systems, and you can use one to access cloud storage. If you want to bring data from cloud storage into your production, create a business service that uses the [inbound adapter](#ECLOUD_inbound). Creating a business operation that uses the [outbound adapter](#ECLOUD_outbound) allows you to delete or upload data in the cloud.

[Low-level APIs](#ECLOUD_api) allow your code to access cloud storage without using the production framework. They give you programmatic access to cloud storage providers using simple calls within your code.

In AWS, data is stored as *objects*. However, other cloud storage providers use the term *blob* to refer to the same concept. Within InterSystems IRIS, data in cloud storage is referred to as a blob.

> [!NOTE]
> The cloud storage adapters were developed using the InterSystems PEX framework, so the source code for the adapter looks different from other adapters. For example, the outbound adapter methods are actually ObjectScript wrappers for methods written in a Java PEX component.

<a id="ECLOUD_inbound"></a>

## 2 Using the Inbound Adapter for Cloud Storage

Within a [production](EGIN.md), you can include custom business services that use the [inbound cloud adapter](#ECLOUD_inbound_behavior) to retrieve data from cloud storage. To do so, create one or more business service classes as [described here](#ECLOUD_inbound_createbs). Then [add](ECONFIG.md#ECONFIG_bushost) them to your production and [configure](#ECLOUD_settings_inbound) them.

<a id="ECLOUD_inbound_behavior"></a>

### 2.1 Overall Behavior of the Adapter

The cloud inbound adapter, `EnsLib.CloudStorage.InboundAdapter`, provides settings that you can use to specify the location of the cloud storage to examine, as well as settings to authenticate to the service provider. When included in a business service, the adapter periodically polls for available resources. Then at each polling interval:

1. If the adapter finds input from its configured data source, it constructs an input object to hold the data, and it calls the internal `ProcessInput()` method of the business service, passing the object to it. The input object depends upon the adapter.
2. The internal `ProcessInput()` method of the business service receives the input object. It then performs basic production tasks such as maintaining internal information as needed by all business services. You do not customize or override this method, which your business service class inherits.
3. The `ProcessInput()` method then calls your custom `OnProcessInput()` method, passing the input object. The requirements for this method are described in [Implementing the OnProcessInput() Method](#ECLOUD_inbound_onprocessinput).
4. Your custom `OnProcessInput()` method examines the input object and sends it to other hosts in the production (or creates and sends new messages based on the input object).

<a id="ECLOUD_inbound_createbs"></a>

### 2.2 Creating a Business Service

To use the cloud inbound adapter, create a business service class as follows:

- Your business service class should extend `Ens.BusinessService`.
- In your class, the *ADAPTER* parameter should equal `EnsLib.CloudStorage.InboundAdapter`.
- Your class should implement the `OnProcessInput()` method, as described in [Implementing the OnProcessInput() Method](#ECLOUD_inbound_onprocessinput).
- For other options and general information, see [Defining a Business Service Class](EGDV.md#EGDV_busservice_creating).

<a id="ECLOUD_inbound_onprocessinput"></a>

### 2.3 Implementing the OnProcessInput() Method

Within your business service class, your `OnProcessInput()` method should have the following signature:

```objectscript
Method OnProcessInput(pInput As EnsLib.CloudStorage.InboundInput,
                      Output pOutput As %RegisteredObject) As %Status {
}
```

Where:

- *pInput* is the input object created by the adapter, using data retrieved from cloud storage.
- *pOutput* is the generic output argument required in the method signature. You can use a more specific message class in the method signature.

The `OnProcessInput()` method should do the following:

1. Examine the [input object](#ECLOUD_inbound_inputobject)  (*pInput*) and decide how to use it. The `Content` property of this object is a stream that contains the data retrieved from the cloud storage.
2. Create an instance of the request message, which will be the message that your business service sends.

  For information on creating message classes, see [Defining Messages](EGDV.md#EGDV_messages).

3. For the request message, set its properties as appropriate, using values in the input.
4. Call a suitable method of the business service to send the request to some destination within the production. Specifically, call `SendRequestSync()`, `SendRequestAsync()`, or (less common) `SendDeferredResponse()`. For details, see [Sending Request Messages](EGDV.md#EGDV_busserv_sendmsg).

  Each of these methods returns a status (specifically, an instance of `%Status`).

5. Make sure that you set the output argument (*pOutput*). Typically you set this equal to the response message that you have received. This step is required.
6. Return an appropriate status. This step is required.

<a id="ECLOUD_inbound_inputobject"></a>

### 2.4 Properties of the Input Object

The input object is an instance of `EnsLib.CloudStorage.InboundInput`, which has the following properties:

- `Name` is the name of cloud storage blob.
- `Meta` contains the metadata associated with the cloud storage blob.
- `Content` is a stream that contains the data from cloud storage.

Your `OnProcessInput()` method should examine these properties and use them as needed for your business case.

<a id="ECLOUD_inbound_reprocessing"></a>

### 2.5 Reprocessing a Blob

Normally, if a blob has been processed, it will be ignored by future processing. If you need to force the production to reprocess a blob, you can remove the global node that tells the system the blob has been processed:

```
^Ens.AppData(..BusinessHost.%ConfigName, BucketName, BlobName)
```

For example, suppose that the business host `MyProduction.MyService` processes blobs and suppose that its configuration name is `BucketProcessor`. Also suppose that this business host has processed a blob named `mysample/data1` in a bucket named `Bucket1`. To force this business host to reprocess this blob, use the ObjectScript shell, go to the namespace where the production is running, and execute the following command:

```objectscript
 kill ^Ens.AppData("BucketProcessor", "Bucket1", "mysample/data1")
```

<a id="ECLOUD_inbound_seealso"></a>

### 2.6 See Also

- [Settings for the Cloud Inbound Adapter](#ECLOUD_settings_inbound)

<a id="ECLOUD_outbound"></a>

## 3 Using the Outbound Adapter for Cloud Storage

Within a [production](EGIN.md), you can use the cloud outbound adapter to access data in cloud storage. To do so, create a custom business operation as [described here](#ECLOUD_outbound_creatingoperation). After creating the business operation, [add](ECONFIG.md#ECONFIG_bushost) it to your production and [configure](#ECLOUD_settings_outbound) it.

<a id="ECLOUD_outbound_creatingoperation"></a>

### 3.1 Creating a Business Operation to Use the Adapter

To use the cloud outbound adapter, create a business operation class as follows:

- Your business operation class should extend `Ens.BusinessOperation`.
- In your class, the *ADAPTER* parameter should equal `EnsLib.CloudStorage.OutboundAdapter`.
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

  Here *Sample* is the name of the method, *RequestClass* is the name of a request message class, and *ResponseClass* is the name of a response message class. See [Defining Messages](EGDV.md#EGDV_messages).

  To use the adapter, the method code must call methods of the `Adapter` property of your business operation. See [Deleting Blobs](#ECLOUD_outbound_delete) and [Uploading Blobs](#ECLOUD_outbound_upload).

- For other options and general information, see [Defining a Business Operation Class](EGDV.md#EGDV_busop_creating).

The following example shows the general structure that you need:

```objectscript
Class ECLOUD.NewOperation1 Extends Ens.BusinessOperation
{
Parameter ADAPTER = "EnsLib.CloudStorage.OutboundAdapter";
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

<a id="ECLOUD_outbound_delete"></a>

### 3.2 Deleting Blobs

A business operation deletes an blob from cloud storage by calling the `DeleteBlob()` method of the outbound adapter. The signature of this method is as follows:

```objectscript
method DeleteBlob(bucketName as %String, blobName as %String) as %Status {
}
```

Where:

- *bucketName* is the name of the bucket where the blob is stored.
- *blobName* is the name of the blob.

For example, one of your custom methods could include this:

```objectscript
 Set tSC = ..Adapter.DeleteBlob(..BucketName, request.BlobName)
```

This code uses the `BucketName` property to refer to the cloud storage bucket. The name of the blob to delete is taken from the request message.

<a id="ECLOUD_outbound_upload"></a>

### 3.3 Uploading Blobs

The outbound adapter provides three different methods for uploading blobs, depending on the source or data type of the data. The signatures of these methods are as follows:

```objectscript
method UploadBlobFromFile(bucketName as %String, blobName as %String, filePath as %String) as %Status
 {
}
```

```objectscript
method UploadBlobFromStream(bucketName as %String, blobName as %String, content as %Stream.Object) as
 %Status {
}
```

```objectscript
method UploadBlobFromString(bucketName as %String, blobName as %String, content as %String) as %Status
 {
}
```

Where:

- *bucketName* is the name of the bucket where the blob is stored.
- *blobName* is the name of the blob.
- *filePath*, used by `UploadBlobFromFile()`, is the full pathname of the file to be read and uploaded.
- *content*, used by the other methods, is the data to be uploaded. For `UploadBlobFromStream()`, this must be an instance of `%Stream.Object`. For `UploadBlobFromString()`, this is a string.

For example, one of your custom methods could include this:

```objectscript
 Set tSC = ..Adapter.UploadBlobFromStream(..BucketName,
            request.BlobName, request.Content)
```

<a id="ECLOUD_outbound_bo"></a>

### 3.4 Prebuilt Cloud Business Operation

For your convenience, InterSystems provides a simple business operation, `EnsLib.CloudStorage.BusinessOperation`, that demonstrates how to delete a blob and upload a blob from a stream. This sample business operation uses two simple message classes, `EnsLib.CloudStorage.DeleteRequest` and `EnsLib.CloudStorage.UploadRequest` to delete and upload blobs. `EnsLib.CloudStorage.BusinessOperation` includes the property `BucketName` as described above. The outbound adapter does not include this property, so custom business operations must include it.

<a id="ECLOUD_outbound_seealso"></a>

### 3.5 See Also

- [Settings for the Cloud Outbound Adapter](#ECLOUD_settings_outbound)

<a id="ECLOUD_settings"></a>

## Cloud Adapter Settings

This section provides reference information for the cloud adapters.

Also see [Settings in All Productions](ECONFIG.md#ECONFIG_settings).

<a id="ECLOUD_settings_inbound"></a>

### Settings for the Cloud Inbound Adapter

Provides reference information for settings of `EnsLib.CloudStorage.InboundAdapter`. You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) a business service that uses [this adapter](#ECLOUD_inbound) to your production.

**Summary**

The cloud inbound adapter has the following settings:

| Group | Settings |
| --- | --- |
| Cloud Storage | BucketName, BlobNamePrefix, BlobNamePattern, DeleteAfterDownload,<br>AppendTimeStamp, ArchiveBucket, ArchiveFolder, ErrorBucket, ErrorFolder,<br>StorageProvider, EndPoint, ProviderCredentialFile, StorageRegion |

The remaining settings are common to all business services. For information, see [Settings for All Business Services](ECONFIG.md#ECONFIG_settings_busserv).

> [!NOTE]
> The setting names use AWS terminology; however, they can be used with any cloud storage provider. For example, when using Microsoft Azure, to specify the `BucketName` setting, use the Microsoft Azure container name.

<a id="ECLOUD_settings_inbound_AppendTimeStamp"></a><a id="ECLOUD_settings_inbound_ArchiveBucket"></a>

**AppendTimeStamp**

Flag to indicate whether appending a timestamp when archiving a blob .

<a id="ECLOUD_settings_inbound_ArchiveFolder"></a>

**ArchiveBucket**

Name of the bucket to use when archiving a blob. This bucket must already exist and must be writable.

<a id="ECLOUD_settings_inbound_BucketName"></a>

**ArchiveFolder**

Name of the folder (in the `ArchiveBucket`) to use when archiving a blob.

<a id="ECLOUD_settings_inbound_BlobNamePrefix"></a>

**BucketName**

Identifies the cloud storage bucket that contains the blobs you want to work with. This bucket must already exist and must be writable.

**BlobNamePrefix**

`BlobNamePrefix` and `BlobNamePattern` determine which blobs are retrieved from cloud storage. Looking at an example is the easiest way to understand how these properties work together. Consider an AWS S3 bucket that contains the following blobs:

`foo/bar/baz` `foo/bar/bash` `foo/bar/bang` `foo/boo`

AWS uses `/` in blob names to create virtual hierarchies, similar to how a file system organizes files into directories. Within this scheme, the `BlobNamePrefix` works like a directory name. For example, `foo/` chooses all blobs, while `foo/bar/` only selects the first three blobs. This selection happens on the AWS server side.

After the client gets a list of blobs from the server, `BlobNamePattern` is used to filter the list further. For example, if `BlobNamePrefix="/foo/bar/"` and `BlobNamePattern="*ba?"`, the adapter retrieves just the first blob. This filtering happens on the client side. The `BlobNamePattern` property supports the wildcards `*` and `?`.

If more than one blob meets the criteria set by `BlobNamePrefix` and `BlobNamePattern`, the adapter forwards each blob to the business service individually in separate `InboundInput` objects.

<a id="ECLOUD_settings_inbound_BlobNamePattern"></a>

**BlobNamePattern**

See [BlobNamePrefix](#ECLOUD_settings_inbound_BlobNamePrefix).

<a id="ECLOUD_settings_inbound_DeleteAfterDownload"></a>

**DeleteAfterDownload**

If this setting is enabled, the adapter deletes the blob after downloading it.

<a id="ECLOUD_settings_inbound_ErrorBucket"></a>

**ErrorBucket**

Name of the bucket to use when an error occurs when archiving a blob. This bucket must already exist and must be writable.

<a id="ECLOUD_settings_inbound_ErrorFolder"></a>

**ErrorFolder**

Name of the folder (in the `ErrorBucket`) to use when an error occurs when archiving a blob.

<a id="ECLOUD_settings_inbound_StorageProvider"></a>

**StorageProvider**

Identifies the cloud storage provider.

<a id="ECLOUD_settings_inbound_EndPoint"></a>

**EndPoint**

PrivateLink endpoint.

<a id="ECLOUD_settings_inbound_ProviderCredentialFile"></a>

**ProviderCredentialFile**

Credentials needed to access the provider. These should be stored securely.

- AWS — With AWS, you can leave this blank to use the [default credential provider chain](https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/credentials.html) to obtain the credentials needed to access and S3 bucket. If you prefer to use a credentials file, you can download the credentials file from AWS and then specify its file path. See, [Sign Up for AWS and Create an IAM User](https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/signup-create-iam-user.html) for more details.
- GCP — Create access credentials by following [Create and manage service account keys](https://cloud.google.com/iam/docs/creating-managing-service-account-keys).
- Azure — Azure doesn’t support credentials files. It uses a connection string instead, see [Configure Azure Storage connection strings](https://learn.microsoft.com/en-us/azure/storage/common/storage-configure-connection-string) for details. The connection string contains key-value pairs delimited by semicolons. The string should be edited to remove the semicolons and each key-value pair placed on its own line.

  A sample connection string looks like:

  ```
  DefaultEndpointsProtocol=https;AccountName=sampleuser;AccountKey=5X774mvEs41WxQsOw19PB2Y;EndpointSuffix=core.windows.net
  ```

  This needs to be broken down to create a file that looks like:

  ```
  DefaultEndpointsProtocol=https
  AccountName=sampleuser
  AccountKey=5X774mvEs41WxQsOw19PB2Y
  EndpointSuffix=core.windows.net
  ```

<a id="ECLOUD_settings_inbound_StorageRegion"></a>

**StorageRegion**

Identifies the region of your cloud storage.

- AWS — For a list of AWS regions, see [Amazon Regions, Availability Zones, and Local Zones](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.RegionsAndAvailabilityZones.html).
- GCP — For a list of GCP regions, see [Bucket Locations](https://cloud.google.com/storage/docs/locations).
- Azure — The region is implied in the connection string. No explicit setting is required.

<a id="ECLOUD_settings_outbound"></a>

### Settings for the Cloud Outbound Adapter

Provides reference information for settings of `EnsLib.CloudStorage.OutboundAdapter`. You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) a business operation that uses [this adapter](#ECLOUD_outbound) to your production.

**Summary**

The cloud outbound adapter has the following settings:

| Group | Settings |
| --- | --- |
| Cloud Storage | StorageProvider, EndPoint, ProviderCredentialFile, StorageRegion |

The remaining settings are common to all business operations. For information, see [Settings for All Business Operations](ECONFIG.md#ECONFIG_settings_busop).

<a id="ECLOUD_settings_outbound_StorageProvider"></a>

**StorageProvider**

Identifies the cloud storage provider.

<a id="ECLOUD_settings_outbound_EndPoint"></a>

**EndPoint**

PrivateLink endpoint.

<a id="ECLOUD_settings_outbound_ProviderCredentialFile"></a>

**ProviderCredentialFile**

- AWS — With AWS, you can leave this blank to use the [default credential provider chain](https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/credentials.html) to obtain the credentials needed to access and S3 bucket. If you prefer to use a credentials file, you can download the credentials file from AWS and then specify its file path. See, [Sign Up for AWS and Create an IAM User](https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/signup-create-iam-user.html) for more details.
- GCP — Create access credentials by following [Create and manage service account keys](https://cloud.google.com/iam/docs/creating-managing-service-account-keys).
- Azure — Azure doesn’t support credentials files. It uses a connection string instead, see [Configure Azure Storage connection strings](https://learn.microsoft.com/en-us/azure/storage/common/storage-configure-connection-string) for details. The connection string contains key-value pairs delimited by semicolons. The string should be edited to remove the semicolons and each key-value pair placed on its own line.

  A sample connection string looks like:

  ```
  DefaultEndpointsProtocol=https;AccountName=sampleuser;AccountKey=5X774mvEs41WxQsOw19PB2Y;EndpointSuffix=core.windows.net
  ```

  This needs to be broken down to create a file that looks like:

  ```
  DefaultEndpointsProtocol=https
  AccountName=sampleuser
  AccountKey=5X774mvEs41WxQsOw19PB2Y
  EndpointSuffix=core.windows.net
  ```

If you are working with AWS, leave blank to use the [default credential provider chain](https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/credentials.html) to obtain the credentials needed to access an S3 bucket. If you prefer to use a credential file, enter its pathname.

<a id="ECLOUD_settings_outbound_StorageRegion"></a>

**StorageRegion**

Identifies the region of your cloud storage. For a list of AWS regions, see [Amazon Regions, Availability Zones, and Local Zones](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.RegionsAndAvailabilityZones.html).

- AWS — For a list of AWS regions, see [Amazon Regions, Availability Zones, and Local Zones](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.RegionsAndAvailabilityZones.html).
- GCP — For a list of GCP regions, see [Bucket Locations](https://cloud.google.com/storage/docs/locations).
- Azure — The region is implied in the connection string. No explicit setting is required.

<a id="ECLOUD_api"></a>

## 4 Cloud Storage APIs

Your ObjectScript code can upload, download, and delete data from a cloud storage provider by calling a set of low-level APIs, allowing you to access cloud storage without using an interoperability production. Your code interacts with the cloud storage provider by creating a client, then calling the client’s methods to perform actions like uploading a blob or deleting a blob. The class for this cloud storage client is `%Net.Cloud.Storage.Client`. It is the same class for each cloud storage provider.

The cloud storage APIs are simple to use. For example, the following code is all you need to upload a file to an Amazon Web Services S3 bucket:

```objectscript
 Set bucketName = "s3-bucket"
 Set blobName = "s3-object-blob"
 // Create Cloud Storage Client for S3
 Set myClient = ##class(%Net.Cloud.Storage.Client).CreateClient(,0,
                "/home/AWSCredentials", "us-east-1", .tSC)
 // Upload file to S3
 If myClient.BucketExists(bucketName){
    Do myClient.UploadBlobFromFile(bucketName, blobName, "/usr/file.jpg")
 }
 // Close client
 Do myClient.Close()
```

<a id="ECLOUD_api_create"></a>

### 4.1 Creating a Client

Before working with a cloud storage provider’s buckets and blobs, your code must create a cloud storage client using the following syntax:

```objectscript
 Set myClient = ##class(%Net.Cloud.Storage.Client).CreateClient(javaServer,
    provider,credentialsFile,region,.tSC,endPoint)
```

Where:

- *javaServer* is the name of an InterSystems external server for Java (also known as a Java gateway). To use the default Java external server rather than creating a custom one, simply leave this argument empty.
- *provider* is an integer that indicates which cloud storage provider is being accessed with the client. For S3 buckets, use `0`.
- *credentialsFile* is a file that contains the credentials used to access the cloud storage provider. The file must be formatted according to the provider’s specifications. If you are accessing an S3 bucket, you can leave this argument empty to use the [default credential provider chain](https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/credentials.html).
- *region* is the region containing the buckets you want to work with. For a list of AWS regions, see [Amazon Regions, Availability Zones, and Local Zones](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.RegionsAndAvailabilityZones.html).
- *tSC*, which is returned by reference, is the status code returned by the method call.
- *endPoint* is an optional endpoint for [AWS PrivateLink](https://docs.aws.amazon.com/AmazonS3/latest/userguide/privatelink-interface-endpoints.html#accessing-s3-interface-endpoints).

<a id="ECLOUD_api_close"></a>

#### 4.1.1 Closing a Client

Once you are done working with a provider’s buckets and blobs, be sure to use the `Close()` method to close the client that you created. For example:

```objectscript
 Do myClient.Close()
```

<a id="ECLOUD_api_bucket"></a>

### 4.2 Working with Buckets

The cloud storage client includes a set of methods designed to work with a provider’s buckets, which are the storage containers for blobs. The signatures of these methods are:

`Method BucketExists(bucketName As %String) As %Boolean` `Method GetBucketInfo(bucketName As %String) As BucketInfo` `Method ListBuckets() As %ListOfObjects` `Method CreateBucket(bucketName As %String)` `Method DeleteBucket(bucketName As %String)`

For example, to create a cloud storage client in order to retrieve details about a bucket, enter:

```objectscript
 Set bucketName = "s3-bucket"
 Set myClient = ##class(%Net.Cloud.Storage.Client).CreateClient(,0,
                "/home/AWSCredentials", "us-east-1", .tSC)
 Set bucketDetails = myClient.GetBucketInfo(bucketName)
 Do myClient.Close()
```

<a id="ECLOUD_api_bucket_detail"></a>

#### 4.2.1 Bucket Details

The cloud storage client uses a `%Net.Cloud.Storage.BucketInfo` object to represent the details about a bucket. When you call `GetBucketInfo()`, the details about the specified bucket are returned in an instance of `%Net.Cloud.Storage.BucketInfo` object. Likewise, a call to `ListBuckets()` returns all of the available buckets in a collection of these objects, allowing you to access details about each bucket. To learn more about what bucket details are available, see the properties of %Net.Cloud.Storage.BucketInfo.

For convenience, the `%Net.Cloud.Storage.BucketInfo` class includes a method that allows you to put the details of a bucket into JSON format; the method is `toJSON()`.

<a id="ECLOUD_api_blobinfo"></a>

### 4.3 Retrieving Blob Information

The cloud storage client uses the following methods to retrieve information about blobs in a particular bucket:

`Method BlobExists(bucketName As %String, blobName As %String) As %Boolean` `Method GetBlobInfo(bucketName As %String, blobName As %String) As BlobInfo` `Method ListBlobs(bucketName As %String) As %ListOfObjects`

The client provides separate methods to [download the content of a blob](#ECLOUD_api_download).

As an example, if you wanted to retrieve details about a particular blob, like its size, you could enter:

```objectscript
Set bucketName = "s3-bucket"
Set blobName = "s3-object-blob"
Set myClient = ##class(%Net.Cloud.Storage.Client).CreateClient(,0,"/home/AWSCredentials", "us-east-1",
 .tSC)
Set blobDetails = myClient.GetBlobInfo(bucketName, blobName)
Do myClient.Close()
```

<a id="ECLOUD_api_blobinfo_details"></a>

#### 4.3.1 Blob Details

The cloud storage client uses a `%Net.Cloud.Storage.BlobInfo` object to represent the details about a blob. When you call `GetBlobInfo()`, the details about the specified blob are returned in an instance of `%Net.Cloud.Storage.BlobInfo` object. Likewise, a call to `ListBlobs()` returns all of the available blobs in a collection of these objects, allowing you to access details about each blob. To learn more about what blob details are available, see the properties of %Net.Cloud.Storage.BlobInfo.

For convenience, the `%Net.Cloud.Storage.BlobInfo` class includes a method that allows you to put the details of a blob into JSON format: `toJSON()`.

<a id="ECLOUD_api_upload"></a>

### 4.4 Uploading Blobs

The cloud storage APIs allow you to upload data and files to cloud storage from InterSystems IRIS®. You can use any of the following methods to upload blobs to a cloud storage provider, depending on the source of the blob’s data:

`Method UploadBlobFromString(bucketName As %String, blobName As %String, content As %String)` `Method UploadBlobFromFile(bucketName As %String, blobName As %String, filePath As %String)` `Method UploadBlobFromStream(bucketName As %String, blobName As %String, stream As %GlobalBinaryStream)`

For example, to upload a file to an S3 bucket, you could include:

```objectscript
 Set bucketName = "s3-bucket"
 Set blobName = "s3-object-blob"
 Set myClient = ##class(%Net.Cloud.Storage.Client).CreateClient(,0,
              "/home/AWSCredentials", "us-east-1", .tSC)
 Do myClient.UploadBlobFromFile(bucketName, blobName, "/usr/file.jpg")
 Do myClient.Close()
```

<a id="ECLOUD_api_download"></a>

### 4.5 Downloading Blobs

You can use the cloud storage APIs to download data from a cloud storage provider in order to work with it in InterSystems IRIS. Various methods are available, allowing you to choose the target format of the data:

`Method DownloadBlobToString(bucketName As %String, blobName As %String) As %String` `Method DownloadBlobToFile(bucketName As %String, blobName As %String, filePath As %String)` `Method DownloadBlobToStream(bucketName As %String, blobName As %String) As %GlobalBinaryStream`

For example, to download a blob from an S3 bucket and store it in a stream, enter:

```objectscript
 Set bucketName = "s3-bucket"
 Set blobName = "s3-object-blob"
 Set myClient = ##class(%Net.Cloud.Storage.Client).CreateClient(,0,
                "/home/AWSCredentials", "us-east-1", .tSC)
 Set IRISStream = myClient.DownloadBlobToStream(bucketName, blobName)
 Do myClient.Close()
```

<a id="ECLOUD_uploadblob_singlemeth"></a>

### 4.6 Single Method for Uploading Blobs

The cloud storage APIs allow you to upload data and files to cloud storage without using an interoperability production. These class methods allow you to make a single call which will create a client, upload the blob, then close the client:

- `SingleUploadBlobFromFile`
- `SingleUploadBlobFromStream`
- `SingleUploadBlobFromString`

For example, to upload a file to Amazon S3, you could include:

```objectscript
 Set bucketName = "s3-bucket"
 Set blobName = "s3-object-blob"
 Set credentials = "/home/AWSCredentials"
 Set region = "us-east-1"
 Set filePath = "/usr/file.jpg"
 Set status = ##class(%Net.Cloud.Storage.Client).SingleUploadBlobFromFile(, 0,
               credentials, region, bucketName, blobName, filePath)
```

<a id="ECLOUD_downloadblob_singlemeth"></a>

### 4.7 Single Method for Downloading Blobs

You can use the cloud storage APIs to download data from a cloud storage provider in order to work with it in InterSystems IRIS. These class methods allow you to make a single call which will create a client, download the blob, then close the client:

- `SingleDownloadBlobToFile`
- `SingleDownloadBlobToStream`
- `SingleDownloadBlobToString`

```objectscript
 Set bucketName = "s3-bucket"
 Set blobName = "s3-object-blob"
 Set credentials = "/home/AWSCredentials"
 Set region = "us-east-1"
 Set status = ##class(%Net.Cloud.Storage.Client).SingleDownloadBlobToStream(, 0,
              credentials, region, bucketName, blobName)
```

<a id="ECLOUD_api_delete"></a>

### 4.8 Deleting Blobs

Like the other cloud storage APIs, the method to delete a blob from cloud storage is straightforward. All it requires is the name of the blob you want to delete, including the bucket where it is stored.

`Method DeleteBlob(bucketName As %String, blobName As %String)`

For example, to delete a blob from an S3 bucket, enter:

```objectscript
 Set bucketName = "s3-bucket"
 Set blobName = "s3-object-blob"
 Set myClient = ##class(%Net.Cloud.Storage.Client).CreateClient(,0,
                "/home/AWSCredentials", "us-east-1", .tSC)
 Do myClient.DeleteBlob(bucketName, blobName)
 Do myClient.Close()
```

<a id="ECLOUD_api_presignedblobs"></a>

### 4.9 Working with Presigned Blobs

`%Net.Cloud.Storage.Client` includes methods for generating and working with presigned blobs. These methods are as follows:

**GeneratePresignedURL()**

```objectscript
Method GeneratePresignedUrl(bucketName As %String,
                            blobName As %String,
                            duration As %BigInt,
                            method As %String,
                            metadata As %String = "") As %String
```

Generates a presigned URL. The arguments are as follows:

- *bucketName* specifies the bucket.
- *blobName* specifies the blob.
- *duration* specifies the duration of the URL in milliseconds.
- *method* specifies the URL method to use. The options depend on the cloud storage provider:
  - Amazon S3 supports DELETE, GET, HEAD, PATCH, POST, and PUT.
  - Azure supports a subset of "acdrw"(ADD,CREATE,DELETE,READ,WRITE).
  - GCS supports DELETE, GET, HEAD, OPTIONS, POST, and PUT.
- *metadata* specifies any user metadata as a JSON string. Note the following points:
  - For Amazon S3, user metadata must be specified when generating the URL and cannot be later modified. The property names have the prefix `x-amx-meta-`
  - Azure ignores user metadata when generating a presigned URL.
  - For GCS, user metadata must be specified when generating the URL and cannot be later modified. The property names have the prefix `x-goog-meta-`. In this case, the generated signature contains user metadata information.

**GetBlobMetadata()**

    ```objectscript
    Method GetBlobMetadata(bucketName As %String,
                           blobName As %String) As %String
    ```

    Returns user metadata (as a JSON string) for the given blob. The arguments are as follows:

- *bucketName* specifies the bucket.
- *blobName* specifies the blob.

  Note that in this metadata, property names have no prefixes.

**GetBlobMetadataWithPresignedUrl()**

  ```objectscript
  ClassMethod GetBlobMetadataWithPresignedUrl(presignedUrl As %String,
                                              Output metadata As %String,
                                              javaServer
  As
  %RawString
  = "") As %Status
  ```

  Retrieves metadata (as a JSON string) from the blob, accessible via a presigned URL. The arguments are as follows:

- *presignedUrl* is the presigned URL.
- *metadata*, which is returned as output, is the metadata as a JSON string.
- *javaServer* is the name of the Java External Language Server to use.

  This method returns a status value, which you should check before proceeding.

**UploadBlobWithPresignedUrl()**

  ```objectscript
  ClassMethod UploadBlobWithPresignedUrl(presignedUrl As %String,
                                         input As %Stream.Object,
                                         metadataJson As %String = ""
                                         javaServer
  As
  %RawString
  = "") As %Status
  ```

  Uploads data to the given blob, accessible via a presigned URL. The arguments are as follows:

- *presignedUrl* is the presigned URL.
- *input* is an instance of `%Stream.Object`, containing the data to be uploaded.
- *metadataJson* is the optional metadata as a JSON string. Note the following points:
  - For Amazon S3, user metadata should not be provided here; it can be provided only when generating the URL.
  - For Azure, the property names have the prefix `x-ms-meta-`. Also, the property `x-ms-blob-type` with value `BlockBlob` must be included.
  - For GCS, user metadata should exactly match what was provided when generating the presigned URL.
- *javaServer* is the name of the Java External Language Server to use.

  This method returns a status value, which you should check before proceeding.

**DownloadBlobWithPresignedUrl()**

  ```objectscript
  ClassMethod DownloadBlobWithPresignedUrl(presignedUrl As %String,
                                           start As %BigInt = "",
                                           end As %BigInt = "",
                                           Output outStream As %Stream.GlobalBinary,
                  javaServer
  As
  %RawString
  = "") As %Status
  ```

  Downloads data from the given blob, accessible via a presigned URL. The arguments are as follows:

- *presignedUrl* is the presigned URL.
- *start* is the first position within the blob to be downloaded. The first position in the blob is 0. If this argument is a negative value, it is treated as 0. If this argument is an empty string, the entire blob is downloaded.
- *end* is the last position within the blob to be downloaded. If this argument is a negative value, the last position downloaded is the last position in the blob. If this argument is an empty string, the entire blob is downloaded.
- *output*, which is returned as output, is an instance of `%Stream.Object` containing the downloaded data.
- *javaServer* is the name of the Java External Language Server to use.

  This method returns a status value, which you should check before proceeding.
