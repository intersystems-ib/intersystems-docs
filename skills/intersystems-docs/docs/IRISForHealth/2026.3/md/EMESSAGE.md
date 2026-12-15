---
id: EMESSAGE
title: Using External Messaging Platforms in Productions
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 38
source_pdf: PDF/pdfs.zip!pdfs/pdfs/EMESSAGE.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=EMESSAGE"
generated_by: pdf2md.py 1.0.0
---

# Using External Messaging Platforms in Productions

## Contents

- [1 Sending Messages to Amazon SNS from a Production](#1-sending-messages-to-amazon-sns-from-a-production)
  - [1.1 Using the Business Operation](#EMESSAGE_sns_outbound)
  - [1.2 Using the Adapter](#EMESSAGE_sns_adapter)
  - [1.3 See Also](#EMESSAGE_sns_outbound_seealso)
- [2 Retrieving Amazon SQS Messages from a Production](#2-retrieving-amazon-sqs-messages-from-a-production)
  - [2.1 Using the Business Service](#EMESSAGE_sqs_inbound_bs)
  - [2.2 Using the Adapter](#EMESSAGE_sqs_inbound_details)
  - [2.3 See Also](#EMESSAGE_sqs_inbound_seealso)
- [3 Sending Messages to Amazon SQS from a Production](#3-sending-messages-to-amazon-sqs-from-a-production)
  - [3.1 Using the Business Operation](#EMESSAGE_sqs_outbound_bo)
  - [3.2 Amazon SQS Message Class](#EMESSAGE_sqs_outbound_messages)
  - [3.3 Using the Adapter](#EMESSAGE_sqs_outbound_details)
  - [3.4 See Also](#EMESSAGE_sqs_outbound_seealso)
- [4 Retrieving JMS Messages from a Production](#4-retrieving-jms-messages-from-a-production)
  - [4.1 Using the Business Service](#EMESSAGE_jms_inbound_bs)
  - [4.2 Using the Adapter](#EMESSAGE_jms_inbound_details)
  - [4.3 See Also](#EMESSAGE_jms_inbound_seealso)
- [5 Sending Messages to JMS from a Production](#5-sending-messages-to-jms-from-a-production)
  - [5.1 Using the Business Operation](#EMESSAGE_jms_outbound_bo)
  - [5.2 JMS Message Class](#EMESSAGE_jms_outbound_messages)
  - [5.3 Using the Adapter](#EMESSAGE_jms_outbound_details)
  - [5.4 See Also](#EMESSAGE_jms_outbound_seealso)
- [6 Retrieving Kafka Messages from a Production](#6-retrieving-kafka-messages-from-a-production)
  - [6.1 Using the Business Service](#EMESSAGE_kafka_inbound_bs)
  - [6.2 Using the Adapter](#EMESSAGE_kafka_inbound_details)
  - [6.3 See Also](#EMESSAGE_kafka_inbound_seealso)
- [7 Sending Messages to Kafka from a Production](#7-sending-messages-to-kafka-from-a-production)
  - [7.1 Using the Business Operation](#EMESSAGE_kafka_outbound_bo)
  - [7.2 Kafka Message Class](#EMESSAGE_kafka_outbound_messages)
  - [7.3 Using the Adapter](#EMESSAGE_kafka_outbound_details)
  - [7.4 See Also](#EMESSAGE_kafka_outbound_seealso)
- [8 Retrieving RabbitMQ Messages from a Production](#8-retrieving-rabbitmq-messages-from-a-production)
  - [8.1 Using the Business Service](#EMESSAGE_rabbitmq_inbound_bs)
  - [8.2 Using the Adapter](#EMESSAGE_rabbitmq_inbound_details)
  - [8.3 See Also](#EMESSAGE_rabbitmq_inbound_seealso)
- [9 Sending Messages to RabbitMQ from a Production](#9-sending-messages-to-rabbitmq-from-a-production)
  - [9.1 Using the Business Operation](#EMESSAGE_rabbitmq_outbound_bo)
  - [9.2 RabbitMQ Message Class](#EMESSAGE_rabbitmq_outbound_messages)
  - [9.3 Using the Adapter](#EMESSAGE_rabbitmq_outbound_details)
  - [9.4 See Also](#EMESSAGE_rabbitmq_outbound_seealso)
- [Messaging Platforms Settings Reference](#EMESSAGE_reference)
  - [Amazon AWS Settings](#EMESSAGE_reference_aws)
  - [Amazon SNS Settings](#EMESSAGE_reference_sns)
  - [Amazon SQS Settings](#EMESSAGE_reference_sqs)
  - [JMS Settings](#EMESSAGE_reference_jms)
  - [Kafka Settings](#EMESSAGE_reference_kafka)
  - [RabbitMQ Settings](#EMESSAGE_reference_rabbitmq)

<a id="EMESSAGE_sns"></a>

## 1 Sending Messages to Amazon SNS from a Production

[Amazon SNS](https://docs.aws.amazon.com/sns/latest/dg/welcome.html) is a cloud service that delivers messages from a publisher to a subscriber. You can configure your interoperability production to be an SNS publisher by using the [built-in SNS business operation](#EMESSAGE_sns) or by creating a custom business operation using the [SNS outbound adapter](#EMESSAGE_sns_adapter). There is also an API for use outside of a production.

There are three components to a message sent to SNS: a topic, a subject, and the content of the message. Each message sent by a publisher to SNS must be associated with a specific *topic*. SNS pushes messages to subscribers who have subscribed to a particular topic. A message sent to SNS can also include a *subject*, which SNS uses as the Subject line when the message is distributed to subscribers as an email.

<a id="EMESSAGE_sns_outbound"></a>

### 1.1 Using the Business Operation

InterSystems provides a built-in business operation that can be used to publish messages to SNS without needing to write custom code. To use this business operation:

1. Add `EnsLib.AmazonSNS.BusinessOperation` to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
2. Configure settings of this business host as described in [Amazon SNS Settings](#EMESSAGE_reference_sns). The settings include the topic and optional subject.

  If you need to be able to specify the topic and subject on a message-by-message basis, use the [adapter](#EMESSAGE_sns_adapter) instead.

3. Configure other business hosts to send `EnsLib.AmazonSNS.Message` requests to this business operation.

  A message of type `EnsLib.AmazonSNS.Message` has the following properties:

  - `topicARN`
  - `subject`
  - `message`

When this business operation receives a message of type `EnsLib.AmazonSNS.Message`, it publishes the message in `message` to SNS, using the topic (`topicARN`) and subject (`subject`) contained in that message object.

<a id="EMESSAGE_sns_adapter"></a>

### 1.2 Using the Adapter

If the [built-in SNS business operation](#EMESSAGE_sns) does not meet your needs, you can directly use the SNS adapter as follows:

1. Create a [custom business operation](EGDV.md#EGDV_busop) class:
  - The class should extend `Ens.BusinessOperation`.
  - The *ADAPTER* parameter should equal `EnsLib.AmazonSNS.OutboundAdapter`.
  - The class should define a message map:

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

  - The class should define all the methods in the message map. These methods are known as message handlers. Each message handler should have the following signature:

    ```objectscript
    Method Sample(pReq As RequestClass, Output pResp As ResponseClass) As %Status {
    }
    ```

    The message handlers can call the instance methods of the adapter, which is accessible as the `Adapter` property of the business operation. The general syntax for calling these methods is as follows:

    ```objectscript
     do ..Adapter.MethodName(arguments)
    ```

    The SNS outbound adapter has one instance method, named `Publish()`, with the following signature:

    ```objectscript
    Method Publish(arnTopic As %String,
                   message As %String,
                   subject As %String) As %Status{
    }
    ```

2. Add your business operation to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
3. Configure settings of this business host as described in [Amazon SNS Settings](#EMESSAGE_reference_sns).
4. Configure other business hosts to send requests to this business operation.

> [!NOTE]
> The SNS outbound adapter was developed using the InterSystems PEX framework, so the source code for the adapter looks different from most other adapters. For example, the adapter methods are actually wrappers for methods written in a Java PEX component.

<a id="EMESSAGE_sns_outbound_seealso"></a>

### 1.3 See Also

- [Amazon SNS Settings](#EMESSAGE_reference_sns)
- Using the Amazon SNS Messaging API (for use without a production)

<a id="EMESSAGE_sqs_inbound"></a>

## 2 Retrieving Amazon SQS Messages from a Production

An InterSystems IRIS interoperability production can be an SQS consumer. You have two options: use a [built-in business service](#EMESSAGE_sqs_inbound_bs) or build your own business service that uses the [SQS inbound adapter](#EMESSAGE_sqs_inbound_details). There is also an API for use outside of a production.

<a id="EMESSAGE_sqs_inbound_bs"></a>

### 2.1 Using the Business Service

InterSystems provides a built-in business service that can be used to retrieve messages from Amazon SQS without needing to write custom code. To use this business service:

1. Add `EnsLib.AmazonSQS.Service` to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
2. Configure settings of this business host as described in [Amazon SQS Settings](#EMESSAGE_reference_sqs).

The business service periodically polls for new messages. For each new message, the business service creates a message of type `EnsLib.AmazonSQS.Message` and populates that with the message contents, and then forwards the message to the configured targets within the production using asynchronous requests.

For details on this message class, see [Amazon SQS Message Class](#EMESSAGE_sqs_outbound_messages).

<a id="EMESSAGE_sqs_inbound_details"></a>

### 2.2 Using the Adapter

If the [built-in business service](#EMESSAGE_sqs_inbound_bs) does not meet your needs, you can directly use the SQS inbound adapter as follows:

1. Create a [custom business service class](EGDV.md#EGDV_busservice):
  - Your business service class should extend `Ens.BusinessService`.
  - In your class, the *ADAPTER* parameter should equal `EnsLib.AmazonSQS.InboundAdapter`.
  - Your class should implement the `OnProcessInput()` method:

    ```objectscript
    Method OnProcessInput(pInput As %Net.Remote.Object,
                          Output pOutput As %RegisteredObject) As %Status {
    }
    ```

2. Add your business service to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
3. Configure settings of this business host as described in [Amazon SQS Settings](#EMESSAGE_reference_sqs).

<a id="EMESSAGE_sqs_inbound_seealso"></a>

### 2.3 See Also

- [Amazon SQS Settings](#EMESSAGE_reference_sqs)
- [Sending Messages to Amazon SQS from a Production](#EMESSAGE_sqs_outbound)
- Using the Amazon SQS Messaging API (for use without a production)

<a id="EMESSAGE_sqs_outbound"></a>

## 3 Sending Messages to Amazon SQS from a Production

An InterSystems IRIS interoperability production can be an Amazon SQS producer. You have two options: use a [built-in business operation](#EMESSAGE_sqs_outbound_bo) or build your own business operation that uses the [SQS outbound adapter](#EMESSAGE_sqs_outbound_details). There is also an API for use outside of a production.

<a id="EMESSAGE_sqs_outbound_bo"></a>

### 3.1 Using the Business Operation

InterSystems provides a built-in business operation that can be used to publish messages to an Amazon SQS message queue without needing to write custom code. To use this business operation:

1. Add `EnsLib.AmazonSQS.BusinessOperation` to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
2. Configure settings of this business host as described in [Amazon SQS Settings](#EMESSAGE_reference_sqs).
3. Configure other business hosts to send `EnsLib.AmazonSQS.Message` requests to this business operation. See [Amazon SQS Message Class](#EMESSAGE_sqs_outbound_messages) for details.

When this business operation receives a message of type `EnsLib.AmazonSQS.Message`, it publishes that message to SQS.

<a id="EMESSAGE_sqs_outbound_messages"></a>

### 3.2 Amazon SQS Message Class

The `EnsLib.AmazonSQS.Message` class has properties for defining the message, including the following:

- `queue` defines the Amazon SQS queue where the producer is sending messages.
- `body` defines the content of the message

For full descriptions of the message identifiers this class makes available through message object properties, refer to the [Amazon SQS documentation](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-queue-message-identifiers.html).

You can also use the `messageAttributes` property to specify custom metadata for your message. The `messageAttributes` property accepts a %ListOfObjects collection of %External.Messaging.SQSMessageAttribute objects. See the documentation for the Amazon SQS API for further guidance on creating SQS message attribute objects. For general information about the use of message attributes to attach custom metadata, refer to the [Amazon SQS documentation](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-message-metadata.html#sqs-message-attributes).

<a id="EMESSAGE_sqs_outbound_details"></a>

### 3.3 Using the Adapter

If the [SQS business operation](#EMESSAGE_sns_outbound) does not meet your needs, you can directly use the SQS outbound adapter as follows:

1. Create a [custom business operation](EGDV.md#EGDV_busop) class:
  - The class should extend `Ens.BusinessOperation`.
  - The *ADAPTER* parameter should equal `EnsLib.AmazonSQS.OutboundAdapter`.
  - The class should define a message map:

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

  - The class should define all the methods in the message map. These methods are known as message handlers. Each message handler should have the following signature:

    ```objectscript
    Method Sample(pReq As RequestClass, Output pResp As ResponseClass) As %Status {
    }
    ```

    The message handlers can call the instance methods of the adapter, which is accessible as the `Adapter` property of the business operation. The general syntax for calling these methods is as follows:

    ```objectscript
     do ..Adapter.MethodName(arguments)
    ```

    The SQS outbound adapter has one instance method, named `SendMessage()`, with the following signature:

    ```objectscript
    Method SendMessage(msg As EnsLib.AmazonSQS.Message) As %Status{
    }
    ```

<a id="EMESSAGE_sqs_outbound_seealso"></a>

### 3.4 See Also

- [Amazon SQS Settings](#EMESSAGE_reference_sqs)
- [Retrieving Amazon SQS Messages from a Production](#EMESSAGE_sqs_inbound)
- Using the Amazon SQS Messaging API (for use without a production)

<a id="EMESSAGE_jms_inbound"></a>

## 4 Retrieving JMS Messages from a Production

An InterSystems IRIS interoperability production can be a JMS consumer. You have two options: use a [built-in business service](#EMESSAGE_jms_inbound_bs) or build your own business service that uses the [JMS inbound adapter](#EMESSAGE_jms_inbound_details). There is also an API for use outside of a production.

> [!IMPORTANT]
> This page refers to classes in the `EnsLib.JMSPEX` package, which is implemented using the [PEX](EPEX.md#EPEX_intro) framework. *Do not* use classes from the legacy `EnsLib.JMS` package, which may be removed in future releases.

<a id="EMESSAGE_jms_inbound_bs"></a>

### 4.1 Using the Business Service

InterSystems provides a built-in business service that can be used to retrieve JMS messages without needing to write custom code. To use this business service:

1. Add `EnsLib.JMSPEX.Service` to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
2. Configure settings of this business host as described in [JMS Settings](#EMESSAGE_reference_jms).

The business service periodically polls the configured JMS server for new messages. For each new message, the business service creates a message of type `EnsLib.JMSPEX.Message` and populates that with the message contents, and then forwards the message to the configured targets within the production using asynchronous requests.

For details on this message class, see [JMS Message Class](#EMESSAGE_jms_outbound_messages).

<a id="EMESSAGE_jms_inbound_details"></a>

### 4.2 Using the Adapter

If the [built-in business service](#EMESSAGE_jms_inbound_bs) does not meet your needs, you can directly use the JMS inbound adapter as follows:

1. Create a [custom business service class](EGDV.md#EGDV_busservice):
  - Your business service class should extend `Ens.BusinessService`.
  - In your class, the *ADAPTER* parameter should equal `EnsLib.JMSPEX.InboundAdapter`.
  - Your class should implement the `OnProcessInput()` method:

    ```objectscript
    Method OnProcessInput(pInput As %Net.Remote.Object,
                          Output pOutput As %RegisteredObject) As %Status {
    }
    ```

2. Add your business service to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
3. Configure settings of this business host as described in [JMS Settings](#EMESSAGE_reference_jms).

<a id="EMESSAGE_jms_inbound_seealso"></a>

### 4.3 See Also

- [JMS Settings](#EMESSAGE_reference_jms)
- [Sending Messages to JMS from a Production](#EMESSAGE_jms_outbound)
- Using the JMS Messaging API (for use without a production)

<a id="EMESSAGE_jms_outbound"></a>

## 5 Sending Messages to JMS from a Production

An InterSystems IRIS interoperability production can be a JMS producer. You have two options: use a [built-in business operation](#EMESSAGE_jms_outbound_bo) that leverages the outbound adapter or build your own business operation that uses the [JMS outbound adapter](#EMESSAGE_jms_outbound_details). There is also an API for use outside of a production.

> [!IMPORTANT]
> This page refers to classes in the `EnsLib.JMSPEX` package, which is implemented using the [PEX](EPEX.md#EPEX_intro) framework. *Do not* use classes from the legacy `EnsLib.JMS` package, which may be removed in future releases.

<a id="EMESSAGE_jms_outbound_bo"></a>

### 5.1 Using the Business Operation

InterSystems provides a built-in business operation that can be used to messages to a JMS queue or topic without needing to write custom code. To use this business operation:

1. Add `EnsLib.JMSPEX.BusinessOperation` to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
2. Configure settings of this business host as described in [JMS Settings](#EMESSAGE_reference_jms).
3. Configure other business hosts to send `EnsLib.JMSPEX.Message` requests to this business operation. See [JMS Message Class](#EMESSAGE_jms_outbound_messages) for details.

When this business operation receives a message of type `EnsLib.JMSPEX.Message`, it sends that message to JMS.

<a id="EMESSAGE_jms_outbound_messages"></a>

### 5.2 JMS Message Class

The `EnsLib.JMSPEX.Message` contains the following properties for defining the message:

- `destination` defines the JMS queue or topic where the producer is sending messages.
- `type` defines the message type (`"Text"` or `"Bytes"`).
- `textBody` or `bytesBody` defines the content of the message body. Of the two, set the property corresponding to the message `type`.

You can also use the `properties` property to attach metadata to your message. The `properties` property accepts a `%ListOfObjects` collection of `%External.Messaging.JMSMessageProperty` objects. See the documentation about the JMS API for further guidance on creating JMS message property objects. For general information about JMS message properties, refer to the [JMS documentation](https://docs.oracle.com/javaee/6/tutorial/doc/bnceh.html#bnces).

<a id="EMESSAGE_jms_outbound_details"></a>

### 5.3 Using the Adapter

If the [built-in business operation](#EMESSAGE_jms_outbound_bo) does not meet your needs, you can directly use the JMS outbound adapter as follows:

1. Create a [custom business operation](EGDV.md#EGDV_busop) class:
  - The class should extend `Ens.BusinessOperation`.
  - The *ADAPTER* parameter should equal `EnsLib.JMSPEX.OutboundAdapter`.
  - The class should define a message map:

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

  - The class should define all the methods in the message map. These methods are known as message handlers. Each message handler should have the following signature:

    ```objectscript
    Method Sample(pReq As RequestClass, Output pResp As ResponseClass) As %Status {
    }
    ```

    The message handlers can call the instance methods of the adapter, which is accessible as the `Adapter` property of the business operation. The general syntax for calling these methods is as follows:

    ```objectscript
     do ..Adapter.MethodName(arguments)
    ```

    The JMS outbound adapter has one instance method, named `SendMessage()`, with the following signature:

    ```objectscript
    Method SendMessage(msg As EnsLib.JMSPEX.Message) As %Status{
    }
    ```

2. Add your business operation to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
3. Configure settings of this business host as described in [JMS Settings](#EMESSAGE_reference_jms).
4. Configure other business hosts to send requests to this business operation.

<a id="EMESSAGE_jms_outbound_seealso"></a>

### 5.4 See Also

- [JMS Settings](#EMESSAGE_reference_jms)
- [Retrieving JMS Messages from a Production](#EMESSAGE_jms_inbound)
- Using the JMS Messaging API (for use without a production)

<a id="EMESSAGE_kafka_inbound"></a>

## 6 Retrieving Kafka Messages from a Production

An InterSystems IRIS interoperability production can be a Kafka Consumer. You have two options: use a [built-in business service](#EMESSAGE_kafka_inbound_bs) or build your own business service that uses the [Kafka inbound adapter](#EMESSAGE_kafka_inbound_details). There is also an API for use outside of a production.

<a id="EMESSAGE_kafka_inbound_bs"></a>

### 6.1 Using the Business Service

InterSystems provides a built-in business service that can be used to retrieve messages from a Kafka topic without needing to write custom code. To use this business service:

1. Add `EnsLib.Kafka.Service` to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
2. Configure settings of this business host as described in [Kafka Settings](#EMESSAGE_reference_kafka).

The business service periodically polls the configured Kafka topic for new messages. For each new message, the business service creates a message of type `EnsLib.Kafka.Message` and populates that with the message contents, and then forwards the message to the configured targets within the production using asynchronous requests.

For details on this message class, see [Kafka Message Class](#EMESSAGE_kafka_outbound_messages).

<a id="EMESSAGE_kafka_inbound_details"></a>

### 6.2 Using the Adapter

If the [built-in Kafka business service](#EMESSAGE_kafka_inbound_bs) does not meet your needs, you can directly use the Kafka inbound adapter as follows:

1. Create a [custom business service class](EGDV.md#EGDV_busservice):
  - Your business service class should extend `Ens.BusinessService`.
  - In your class, the *ADAPTER* parameter should equal `EnsLib.Kafka.InboundAdapter`.
  - Your class should implement the `OnProcessInput()` method:

    ```objectscript
    Method OnProcessInput(pInput As %Net.Remote.Object,
                          Output pOutput As %RegisteredObject) As %Status {
    }
    ```

  - Add your business service to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
  - Configure settings of this business host as described in [Kafka Settings](#EMESSAGE_reference_kafka).

<a id="EMESSAGE_kafka_inbound_seealso"></a>

### 6.3 See Also

- [Kafka Settings](#EMESSAGE_reference_kafka)
- [Sending Messages to Kafka from a Production](#EMESSAGE_kafka_outbound)
- Using the Kafka Messaging API (for use without a production)

<a id="EMESSAGE_kafka_outbound"></a>

## 7 Sending Messages to Kafka from a Production

An InterSystems IRIS interoperability production can be a Kafka Producer, which sends messages to a Kafka topic. You have two options: use a [built-in business operation](#EMESSAGE_kafka_outbound_bo) or create a [custom business operation](#EMESSAGE_kafka_outbound_details) that uses the Kafka outbound adapter. There is also an API for use outside of a production.

<a id="EMESSAGE_kafka_outbound_bo"></a>

### 7.1 Using the Business Operation

InterSystems provides a built-in business operation that can be used to send messages to a Kafka topic without needing to write custom code. To use this business operation:

1. Add `EnsLib.Kafka.BusinessOperation` to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
2. Configure settings of this business host as described in [Kafka Settings](#EMESSAGE_reference_kafka).
3. Configure other business hosts to send `EnsLib.Kafka.Message` requests to this business operation. See [Kafka Message Class](#EMESSAGE_kafka_outbound_messages) for details.

When this business operation receives a message of type `EnsLib.Kafka.Message`, it sends the contents of that message to the Kafka topic specified in the message.

<a id="EMESSAGE_kafka_outbound_messages"></a>

### 7.2 Kafka Message Class

The `EnsLib.Kafka.Message` message class has the following properties:

- `topic` defines the Kafka topic where the Producer is sending messages.
- `value` (a string) defines the content of the Kafka message. If `value` is set, you should not set `binaryValue`.
- `binaryValue` (a binary stream of arbitrary length) defines the content of the Kafka message when the length of the message exceeds the maximum length of a `%String`. If `binaryValue` is set, you should not set `value`.
- `key` defines an optional tag for the Kafka message.

<a id="EMESSAGE_kafka_outbound_details"></a>

### 7.3 Using the Adapter

If the [built-in Kafka business operation](#EMESSAGE_sns_outbound) does not meet your needs, you can directly use the Kafka outbound adapter as follows:

1. Create a [custom business operation](EGDV.md#EGDV_busop) class:
  - The class should extend `Ens.BusinessOperation`.
  - The *ADAPTER* parameter should equal `EnsLib.Kafka.OutboundAdapter`.
  - The class should define a message map:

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

  - The class should define all the methods in the message map. These methods are known as message handlers. Each message handler should have the following signature:

    ```objectscript
    Method Sample(pReq As RequestClass, Output pResp As ResponseClass) As %Status {
    }
    ```

    The message handlers can call the instance methods of the adapter, which is accessible as the `Adapter` property of the business operation. The general syntax for calling these methods is as follows:

    ```objectscript
     do ..Adapter.MethodName(arguments)
    ```

    The Kafka outbound adapter has one instance method, named `SendMessage()`, with the following signature:

    ```objectscript
    Method SendMessage(message As EnsLib.Kafka.Message) As %Status{
    }
    ```

2. Add your business operation to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
3. Configure settings of this business host as described in [Kafka Settings](#EMESSAGE_reference_kafka).
4. Configure other business hosts to send requests to this business operation.

<a id="EMESSAGE_kafka_outbound_seealso"></a>

### 7.4 See Also

- [Kafka Settings](#EMESSAGE_reference_kafka)
- [Retrieving Kafka Messages from a Production](#EMESSAGE_kafka_inbound)
- Using the Kafka Messaging API (for use without a production)

<a id="EMESSAGE_rabbitmq_inbound"></a>

## 8 Retrieving RabbitMQ Messages from a Production

An InterSystems IRIS interoperability production can be a RabbitMQ consumer. You have two options: use a [built-in business service](#EMESSAGE_rabbitmq_inbound_bs) or build your own business service that uses the [RabbitMQ inbound adapter](#EMESSAGE_rabbitmq_inbound_details). There is also an API for use outside of a production.

<a id="EMESSAGE_rabbitmq_inbound_bs"></a>

### 8.1 Using the Business Service

InterSystems provides a built-in business service that can be used to retrieve RabbitMQ messages without needing to write custom code. To use this business service:

1. Add `EnsLib.RabbitMQ.Service` to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
2. Configure settings of this business host as described in [RabbitMQ Settings](#EMESSAGE_reference_rabbitmq).

The business service periodically polls the configured RabbitMQ queue for new messages. For each new message, the business service creates a message of type `EnsLib.RabbitMQ.Message` and populates that with the message contents, and then forwards the message to the configured targets within the production using asynchronous requests.

For details on this message class, see [RabbitMQ Message Class](#EMESSAGE_rabbitmq_outbound_messages).

<a id="EMESSAGE_rabbitmq_inbound_details"></a>

### 8.2 Using the Adapter

If the [built-in business service](#EMESSAGE_rabbitmq_inbound_bs) does not meet your needs, you can directly use the RabbitMQ inbound adapter as follows:

1. Create a [custom business service class](EGDV.md#EGDV_busservice):
  - Your business service class should extend `Ens.BusinessService`.
  - In your class, the *ADAPTER* parameter should equal `EnsLib.RabbitMQ.InboundAdapter`.
  - Your class should implement the `OnProcessInput()` method:

    ```objectscript
    Method OnProcessInput(pInput As %Net.Remote.Object,
                          Output pOutput As %RegisteredObject) As %Status {
    }
    ```

2. Add your business service to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
3. Configure settings of this business host as described in [RabbitMQ Settings](#EMESSAGE_reference_rabbitmq).

<a id="EMESSAGE_rabbitmq_inbound_seealso"></a>

### 8.3 See Also

- [RabbitMQ Settings](#EMESSAGE_reference_rabbitmq)
- [Sending Messages to RabbitMQ from a Production](#EMESSAGE_rabbitmq_outbound)
- Using the RabbitMQ Messaging API (for use without a production)

<a id="EMESSAGE_rabbitmq_outbound"></a>

## 9 Sending Messages to RabbitMQ from a Production

An InterSystems IRIS interoperability production can be a RabbitMQ publisher. You have two options: use a [built-in business operation](#EMESSAGE_sqs_outbound_bo) or build your own business operation that uses the [RabbitMQ outbound adapter](#EMESSAGE_rabbitmq_outbound_details). There is also an API for use outside of a production.

<a id="EMESSAGE_rabbitmq_outbound_bo"></a>

### 9.1 Using the Business Operation

InterSystems provides a built-in business operation that can be used to publish messages to RabbitMQ without needing to write custom code. To use this business operation:

1. Add `EnsLib.RabbitMQ.Operation` to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
2. Configure settings of this business host. See [RabbitMQ Settings](#EMESSAGE_reference_rabbitmq).
3. Configure other business hosts to send `EnsLib.RabbitMQ.Message` requests to this business operation.

When this business operation receives a message of type `EnsLib.RabbitMQ.Message`, it publishes that message to RabbitMQ.

<a id="EMESSAGE_rabbitmq_outbound_messages"></a>

### 9.2 RabbitMQ Message Class

The `EnsLib.RabbitMQ.Message` class contains several properties for defining the message, including the following:

- `exchange` defines the RabbitMQ exchange where the publisher is sending messages.
- `routingKey` defines the routing key which the exchange will use to route the message.
- `deliveryMode` defines whether the message will be treated as persistent (if the value is `2`) or transient (if the value is `2`).
- `contentEncoding` defines the encoding of the message content (such as UTF-8).
- `encodedContent` defines the content of the message, encoded as specified by `contentEncoding`.

For full descriptions of the message properties in this class, refer to the [RabbitMQ documentation](https://www.rabbitmq.com/publishers.html#message-properties).

<a id="EMESSAGE_rabbitmq_outbound_details"></a>

### 9.3 Using the Adapter

If the [built-in business operation](#EMESSAGE_sqs_outbound_bo) does not meet your needs, you can directly use the RabbitMQ outbound adapter as follows:

1. Create a [custom business operation](EGDV.md#EGDV_busop) class:
  - The class should extend `Ens.BusinessOperation`.
  - The *ADAPTER* parameter should equal `EnsLib.RabbitMQ.OutboundAdapter`.
  - The class should define a message map:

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

  - The class should define all the methods in the message map. These methods are known as message handlers. Each message handler should have the following signature:

    ```objectscript
    Method Sample(pReq As RequestClass, Output pResp As ResponseClass) As %Status {
    }
    ```

    The message handlers can call the instance methods of the adapter, which is accessible as the `Adapter` property of the business operation. The general syntax for calling these methods is as follows:

    ```objectscript
     do ..Adapter.MethodName(arguments)
    ```

    The RabbitMQ outbound adapter has one instance method, named `SendMessage()`, with the following signature:

    ```objectscript
    Method SendMessage(msg As EnsLib.RabbitMQ.Message) As %Status{
    }
    ```

2. Add your business operation to your production. See [Adding Business Hosts](ECONFIG.md#ECONFIG_bushost).
3. Configure settings of this business host as described in [RabbitMQ Settings](#EMESSAGE_reference_rabbitmq).
4. Configure other business hosts to send requests to this business operation.

<a id="EMESSAGE_rabbitmq_outbound_seealso"></a>

### 9.4 See Also

- [RabbitMQ Settings](#EMESSAGE_reference_rabbitmq)
- [Retrieving RabbitMQ Messages from a Production](#EMESSAGE_rabbitmq_inbound)
- Using the RabbitMQ Messaging API (for use without a production)

<a id="EMESSAGE_reference"></a>

## Messaging Platforms Settings Reference

This section provides reference information for business hosts and adapters that provide connections to external message platforms.

<a id="EMESSAGE_reference_aws"></a>

### Amazon AWS Settings

Provides reference information for the common Amazon AWS settings inherited by all business hosts and adapters that communicate with Amazon messaging platforms. You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) an Amazon business host to your production.

**Summary**

All the business hosts and adapters that communicate with Amazon messaging platforms have the following settings:

| Group | Settings |
| --- | --- |
| AWS | CredentialsFile, Region |

<a id="EMESSAGE_reference_aws_CredentialsFile"></a>

**CredentialsFile**

If blank, Amazon uses the [default credential provider chain](https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/credentials.html) to obtain the credentials needed to access SNS. If you prefer to use an AWS credential file, enter its pathname.

<a id="EMESSAGE_reference_aws_Region"></a>

**Region**

Identifies the AWS region that you want to access. For a list of regions, see [Amazon Regions, Availability Zones, and Local Zones](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.RegionsAndAvailabilityZones.html).

**See Also**

- [Amazon SNS Settings](#EMESSAGE_reference_sns)
- [Amazon SQS Settings](#EMESSAGE_reference_sqs)

<a id="EMESSAGE_reference_sns"></a>

### Amazon SNS Settings

Provides reference information for the settings of `EnsLib.AmazonSNS.OutboundAdapter` and `EnsLib.AmazonSNS.BusinessOperation`. You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) the applicable business host to your production.

**Summary**

`EnsLib.AmazonSNS.OutboundAdapter` and `EnsLib.AmazonSNS.BusinessOperation` have the following settings:

| Group | Settings |
| --- | --- |
| AWS | CredentialsFile, Region |
| SNS | (Only in the business operation) ARNTopic, Subject |

The remaining settings are common to all business operations. For information, see [Settings for All Business Operations](ECONFIG.md#ECONFIG_settings_busop).

<a id="EMESSAGE_reference_sns_ARNTopic"></a>

**ARNTopic**

(Only for the business operation) Specifies the SNS topic to associate the messages with.

<a id="EMESSAGE_reference_sns_Subject"></a>

**Subject**

(Only for the business operation) Specifies an optional subject to associate the messages with.

**See Also**

- [Sending Messages to Amazon SNS from a Production](#EMESSAGE_sns)
- Using the Amazon SNS Messaging API (for use without a production)

<a id="EMESSAGE_reference_sqs"></a>

### Amazon SQS Settings

Provides reference information for the settings of `EnsLib.AmazonSQS.InboundAdapter`, `EnsLib.AmazonSQS.BusinessService`, `EnsLib.AmazonSQS.OutboundAdapter`, and `EnsLib.AmazonSQS.BusinessOperation`. You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) an applicable business host to your production.

**Summary**

The Amazon SQS adapters and business hosts have the following settings:

| Group | Settings |
| --- | --- |
| Amazon SQS | (Inbound adapter and business service only) Queue, DeleteAfterReceive,<br>ReceiveSettings |
| AWS | CredentialsFile, Region |

The remaining settings are common to all business hosts. For information, see [Settings for All Business Services](ECONFIG.md#ECONFIG_settings_busserv) and [Settings for All Business Operations](ECONFIG.md#ECONFIG_settings_busop).

<a id="EMESSAGE_reference_sqs_DeleteAfterReceive"></a>

**DeleteAfterReceive**

Determines whether the message is deleted from the queue after the production receives it.

<a id="EMESSAGE_reference_sqs_Queue"></a><a id="EMESSAGE_reference_sqs_ReceiveSettings"></a>

**Queue**

Defines the Amazon SQS queue from which the consumer is receiving messages.

**ReceiveSettings**

An optional JSON string defining settings for message retrieval. The list of available settings is the same as the list of properties of the `%External.Messaging.SQSReceiveSettings`, with each property name serving as the key; see Using the Amazon SQS Messaging API.

**See Also**

- [Retrieving Amazon SQS Messages from a Production](#EMESSAGE_sqs_inbound)
- [Sending Messages to Amazon SQS from a Production](#EMESSAGE_sqs_outbound)
- Using the Amazon SQS Messaging API (for use without a production)

<a id="EMESSAGE_reference_jms"></a>

### JMS Settings

Provides reference information for the settings of `EnsLib.JMSPEX.InboundAdapter`, `EnsLib.JMSPEX.Service`, `EnsLib.JMSPEX.OutboundAdapter`, and `EnsLib.JMSPEX.Operation`. You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) an applicable business host to your production.

**Summary**

The JMS adapters and business hosts have the following settings:

| Group | Settings |
| --- | --- |
| JMS Settings | (For the inbound adapter and business service) QueueOrTopicName, ReceiveSettings,<br>URL, InitialContextFactoryName, ConnectionFactoryName, ClientID, Credentials,<br>JNDIProperties, KeyStorePath, KeyStoreCredentials, TrustStorePath,<br>TrustStoreCredentials<br>(For the outbound adapter and business operation) URL, InitialContextFactoryName,<br>ConnectionFactoryName, ClientID, Credentials, JNDIProperties, KeyStorePath, Key-<br>StoreCredentials, TrustStorePath, TrustStoreCredentials |
| Gateway Settings | ExtraClassPaths |

The remaining settings are common to all business hosts. For information, see [Settings for All Business Services](ECONFIG.md#ECONFIG_settings_busserv) and [Settings for All Business Operations](ECONFIG.md#ECONFIG_settings_busop).

<a id="EMESSAGE_reference_jms_ClientID"></a><a id="EMESSAGE_reference_jms_ConnectionFactoryName"></a>

**ClientID**

Specifies a string to identify the production as a JMS client.

<a id="EMESSAGE_reference_jms_Credentials"></a>

**ConnectionFactoryName**

Specifies the JMS connection factory to use when creating the connection.

**Credentials**

Specifies the InterSystems credentials that correspond to the username and password of a JMS client. For details on creating credentials, see [Defining Reusable Items for Use in Settings](ECONFIG.md#ECONFIG_reusable).

<a id="EMESSAGE_reference_jms_InitialContextFactoryName"></a>

**ExtraClassPaths**

Specifies additional Gateway class paths delimited by "|".

<a id="EMESSAGE_reference_jms_JNDIProperties"></a>

**InitialContextFactoryName**

Specifies the Java class name that provides the initial JMS context factory.

<a id="EMESSAGE_reference_jms_KeyStoreCredentials"></a>

**JNDIProperties**

Specifies additional JNDI properties as a JSON string.

<a id="EMESSAGE_reference_jms_KeyStorePath"></a>

**KeyStoreCredentials**

Key store credentials. Only password needed.

**KeyStorePath**

Key store file path.

<a id="EMESSAGE_reference_jms_QueueOrTopicName"></a>

**QueueOrTopicName**

(Only for the inbound adapter and business service) Specifies the JMS queue or topic from which the consumer is receiving messages.

<a id="EMESSAGE_reference_jms_ReceiveSettings"></a>

**ReceiveSettings**

(Only for the inbound adapter and business service) Specifies a JSON string containing settings for message retrieval. The list of available settings is the same as the list of properties of the `%External.Messaging.JMSReceiveSettings` class, with each property name serving as the key; see Using the JMS Messaging API. At a minimum, this JSON string needs to specify the `subscriber` property.

<a id="EMESSAGE_reference_jms_TrustStoreCredentials"></a>

**TrustStoreCredentials**

Trust store credentials. Only password needed.

<a id="EMESSAGE_reference_jms_TrustStorePath"></a>

**TrustStorePath**

Trust store file path.

<a id="EMESSAGE_reference_jms_URL"></a>

**URL**

Specifies the URL for the JMS server.

**See Also**

- [Retrieving JMS Messages from a Production](#EMESSAGE_jms_inbound)
- [Sending Messages to JMS from a Production](#EMESSAGE_jms_outbound)
- Using the JMS Messaging API (for use without a production)

<a id="EMESSAGE_reference_kafka"></a>

### Kafka Settings

Provides reference information for the settings of `EnsLib.Kafka.InboundAdapter`, `EnsLib.Kafka.Service`, `EnsLib.Kafka.OutboundAdapter`, and `EnsLib.Kafka.Operation`. You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) an applicable business host to your production.

**Summary**

The Kafka adapters and business hosts have the following settings:

| Group | Settings |
| --- | --- |
| Kafka Settings | (For the inbound adapter and business service) Topic, GroupID, Receive Settings,<br>Client ID, Consumer Config, Servers, Credentials, Security Protocol, SASL Mechanism,<br>Trust Store Location, Trust Store Credentials, Key Store Location, Key Store<br>Credentials, Key Credentials<br>(For the outbound adapter and business operation) Producer Client ID, Producer<br>Config, Servers, Credentials, Security Protocol, SASL Mechanism, Trust Store Location,<br>Trust Store Credentials, Key Store Location, Key Store Credentials, Key Credentials,<br>Common Config |
| Gateway Settings | Extra Classpaths |

The remaining settings are common to all business hosts. For information, see [Settings for All Business Services](ECONFIG.md#ECONFIG_settings_busserv) and [Settings for All Business Operations](ECONFIG.md#ECONFIG_settings_busop).

<a id="EMESSAGE_reference_kafka_ClientID"></a><a id="EMESSAGE_reference_kafka_CommonConfig"></a>

**Client ID**

(For the inbound adapter and business service) Defines the Kafka client ID.

**Common Config**

Specifies additional configuration options as a JSON object.

For example, to support keycloak as the identity provider and strimzi as the custom login handler, specify this setting as follows (shown here with artificial line breaks):

```json
{"sasl.login.callback.handler.class":"io.strimzi.kafka.oauth.client.JaasClientOauthLoginCallbackHandler",
 "sasl.jaas.config":"org.apache.kafka.common.security.oauthbearer.OAuthBearerLoginModule required
  oauth.token.endpoint.uri='https://keycloak.example.com/realms/kafka-realm/protocol/openid-connect/token'
  oauth.client.id='${username}' oauth.client.secret='${password}';"}
```

For `sasl.login.callback.handler.class`, substitute your own custom login handler.

Within this setting, use the tokens `${username}` and `${password}` as placeholders for the username and password. At runtime, these tokens are replaced with the actual username and password configured in [Credentials](#EMESSAGE_reference_kafka_Credentials).

To use strimzi, add the following to **ExtraClassPaths** in the applicable Message Gateway settings:

```
/kafka-oauth-client-0.17.1.jar|/kafka-oauth-common-0.17.1.jar|/nimbus-jose-jwt-10.0.2.jar
```

<a id="EMESSAGE_reference_kafka_ConsumerConfig"></a>

**Consumer Config**

(For the inbound adapter and business service) Defines the consumer config.

<a id="EMESSAGE_reference_kafka_Credentials"></a>

**Credentials**

Defines the InterSystems credentials that correspond to the username and password of a Kafka client. For details on creating credentials, see [Defining Reusable Items for Use in Settings](ECONFIG.md#ECONFIG_reusable).

<a id="EMESSAGE_reference_kafka_ExtraClassPaths"></a>

**Extra Classpaths**

Additional Gateway class paths delimited by "|".

<a id="EMESSAGE_reference_kafka_GroupID"></a>

**GroupID**

(For the inbound adapter and business service) Defines the ID of the Consumer’s consumer group.

<a id="EMESSAGE_reference_kafka_KeyCredentials"></a>

**KeyCredentials**

Optionally) defines the InterSystems credentials which can be used to gain password-protected access to a private key within the keystore at the location specified by `KeyStoreLocation`

<a id="EMESSAGE_reference_kafka_KeyStoreCredentials"></a>

**KeyStoreCredentials**

Optionally defines the InterSystems credentials which can be used to gain password-protected access to the keystore at the location specified by `KeyStoreLocation`.

<a id="EMESSAGE_reference_kafka_KeyStoreLocation"></a>

**KeyStoreLocation**

Optionally specifies the file system path to the keystore which contains the keys necessary to establish an SSL/TLS connection with your Kafka broker cluster.

<a id="EMESSAGE_reference_kafka_ProducerClientID"></a><a id="EMESSAGE_reference_kafka_ProducerConfig"></a>

**Producer ClientID**

(For the outbound adapter and business operation) Defines the Kafka client ID of the Producer to send messages to.

<a id="EMESSAGE_reference_kafka_ReceiveSettings"></a>

**Producer Config**

(For the outbound adapter and business operation) Defines the producer config.

**ReceiveSettings**

An optional JSON string defining settings for message retrieval. The list of available settings is the same as the list of properties of the `%External.Messaging.KafkaReceiveSettings`, with each property name serving as the key; see Using the Kafka Messaging API.

<a id="EMESSAGE_reference_kafka_Servers"></a><a id="EMESSAGE_reference_kafka_SASLMechanism"></a>

**Servers**

Defines a comma-separated list of IP address:port entries that identify servers in the Kafka cluster.

**SASLMechanism**

Specifies the SASL authentication mechanism used to authenticate the Consumer using the credentials specified by `Credentials`. Choose one of the following:

- `PLAIN`
- `SCRAM-SHA-256`
- `SCRAM-SHA-512`

<a id="EMESSAGE_reference_kafka_SecurityProtocol"></a>

**SecurityProtocol**

Specifies the security protocol which secures connections to your Kafka broker cluster. Currently, this property supports two values:

- `SASL_PLAINTEXT`, which performs SASL authentication of the client over an unencrypted channel.
- `SASL_SSL`, which uses the truststore and keystore information you provide to establish an SSL/TLS connection over which SASL authentication takes place.

<a id="EMESSAGE_reference_kafka_Topic"></a>

**Topic**

(For the inbound adapter and business service) Defines the Kafka topic from which to retrieve messages.

<a id="EMESSAGE_reference_kafka_TrustStoreCredentials"></a>

**TrustStoreCredentials**

Optionally defines the InterSystems credentials which can be used to gain password-protected access to the truststore at the location specified by `TrustStoreLocation`.

<a id="EMESSAGE_reference_kafka_TrustStoreLocation"></a>

**TrustStoreLocation**

Optionally specifies the file system path to the truststore which contains the certificate authority certificates necessary to validate a certificate from your Kafka broker cluster and establish an SSL/TLS connection.

**See Also**

- [Retrieving Kafka Messages from a Production](#EMESSAGE_kafka_inbound)
- [Sending Messages to Kafka from a Production](#EMESSAGE_kafka_outbound)
- Using the Kafka Messaging API (for use without a production)

<a id="EMESSAGE_reference_rabbitmq"></a>

### RabbitMQ Settings

Provides reference information for the settings of `EnsLib.RabbitMQ.InboundAdapter`, `EnsLib.RabbitMQ.Service`, `EnsLib.RabbitMQ.OutboundAdapter`, and `EnsLib.RabbitMQ.Operation`. You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) an applicable business host to your production.

**Summary**

The RabbitMQ adapters and business hosts have the following settings:

| Group | Settings |
| --- | --- |
| RabbitMQ Settings | (For the inbound adapter and business service) Queue Name, ExchangeName,<br>BindingKeys, ReceiveSettings, MQHost, MQPort, MQVirtualHost, Credentials,<br>EnableSSL, TLSVersion, PrivateKeyCredentials, ClientKeyFile, KeyStoreCredentials,<br>KeyStoreFile, EnableHostnameVerification<br>(For the outbound adapter and business operation) MQHost, MQPort, MQVirtualHost,<br>Credentials, EnableSSL, TLSVersion, PrivateKeyCredentials, ClientKeyFile, KeyStore-<br>Credentials, KeyStoreFile, EnableHostnameVerification |
| Gateway Settings | ExtraClassPaths |

The remaining settings are common to all business hosts. For information, see [Settings for All Business Services](ECONFIG.md#ECONFIG_settings_busserv) and [Settings for All Business Operations](ECONFIG.md#ECONFIG_settings_busop).

<a id="EMESSAGE_reference_rabbitmq_BindingKeys"></a>

**BindingKeys**

(Only for the inbound adapter and business service) Optionally defines the keys that bind the queue your production is receiving messages from to the exchange you named.

<a id="EMESSAGE_reference_rabbitmq_ClientKeyFile"></a>

**ClientKeyFile**

A string specifying the path to the client’s private key file (if the server is configured to perform peer verification). See Connecting to RabbitMQ.

<a id="EMESSAGE_reference_rabbitmq_Credentials"></a><a id="EMESSAGE_reference_rabbitmq_EnableHostnameVerification"></a>

**Credentials**

Defines the InterSystems credentials that correspond to the username and password of a RabbitMQ client. For details on creating credentials, see [Defining Reusable Items for Use in Settings](ECONFIG.md#ECONFIG_reusable).

<a id="EMESSAGE_reference_rabbitmq_EnableSSL"></a>

**EnableHostnameVerification**

Specifies whether the peer verification process includes a verification that the hostname of the server matches the name on the server certificate. See Connecting to RabbitMQ.

<a id="EMESSAGE_reference_rabbitmq_ExchangeName"></a>

**EnableSSL**

Select this to enable TLS/SSL communication with the RabbitMQ server. See Connecting to RabbitMQ.

**ExchangeName**

(Only for the inbound adapter and business service) Optionally defines the RabbitMQ exchange which routes messages to the queue.

> [!NOTE]
> For information about how RabbitMQ routes messages, refer to the [RabbitMQ documentation](https://www.rabbitmq.com/tutorials/amqp-concepts.html).

<a id="EMESSAGE_reference_rabbitmq_ExtraClassPaths"></a>

**ExtraClassPaths**

Additional Gateway class paths delimited by "|".

<a id="EMESSAGE_reference_rabbitmq_KeyStoreCredentials"></a>

**KeyStoreCredentials**

Defines the InterSystems credentials that containing a key store password for RabbitMQ. For details on creating credentials, see [Defining Reusable Items for Use in Settings](ECONFIG.md#ECONFIG_reusable). See Connecting to RabbitMQ.

<a id="EMESSAGE_reference_rabbitmq_KeyStoreFile"></a>

**KeyStoreFile**

Key store filename. See Connecting to RabbitMQ.

<a id="EMESSAGE_reference_rabbitmq_MQHost"></a>

**MQHost**

Defines the hostname or IP address for the RabbitMQ server.

<a id="EMESSAGE_reference_rabbitmq_MQPort"></a>

**MQPort**

Defines the port number for communicating with RabbitMQ.

<a id="EMESSAGE_reference_rabbitmq_MQVirtualHost"></a>

**MQVirtualHost**

Optionally defines the virtual hostname for RabbitMQ.

<a id="EMESSAGE_reference_rabbitmq_PrivateKeyCredentials"></a><a id="EMESSAGE_reference_rabbitmq_QueueName"></a>

**PrivateKeyCredentials**

Credentials containing the private key password. See Connecting to RabbitMQ.

**Queue Name**

(Only for the inbound adapter and business service) Defines the RabbitMQ queue from which the consumer is receiving messages.

<a id="EMESSAGE_reference_rabbitmq_ReceiveSettings"></a>

**ReceiveSettings**

(Only for the inbound adapter and business service) An optional JSON string defining settings for message retrieval. The list of available settings is the same as the list of properties of the `%External.Messaging.RabbitMQReceiveSettings` class, with each property name serving as the key; see Using the RabbitMQ Messaging API.

<a id="EMESSAGE_reference_rabbitmq_TLSVersion"></a>

**TLSVersion**

Specify the TLS version to use. See Connecting to RabbitMQ.

**See Also**

- [Retrieving RabbitMQ Messages from a Production](#EMESSAGE_rabbitmq_inbound)
- [Sending Messages to RabbitMQ from a Production](#EMESSAGE_rabbitmq_outbound)
- Using the RabbitMQ Messaging API (for use without a production)
