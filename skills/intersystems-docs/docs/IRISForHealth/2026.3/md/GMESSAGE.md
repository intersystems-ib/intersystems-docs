---
id: GMESSAGE
title: Using APIs for External Messaging Platforms
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 36
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GMESSAGE.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=GMESSAGE"
generated_by: pdf2md.py 1.0.0
---

# Using APIs for External Messaging Platforms

## Contents

- [1 Using the Messaging APIs](#1-using-the-messaging-apis)
  - [1.1 Connecting to a Messaging Platform](#GMESSAGE_apis_connect)
  - [1.2 Creating Topics/Queues](#GMESSAGE_apis_topicqueue)
  - [1.3 Sending Messages](#GMESSAGE_apis_send)
  - [1.4 Receiving Messages](#GMESSAGE_apis_receive)
  - [1.5 Deleting Topics/Queues](#GMESSAGE_apis_topicqueuedelete)
  - [1.6 Disconnecting from a Messaging Platform](#GMESSAGE_apis_disconnect)
- [2 Using the JMS Messaging API](#2-using-the-jms-messaging-api)
  - [2.1 Connecting to JMS](#GMESSAGE_jms_connect)
  - [2.2 JMS Producers](#GMESSAGE_jms_producer)
  - [2.3 JMS Consumers](#GMESSAGE_jms_consumer)
  - [2.4 Working with Queues and Topics](#GMESSAGE_jms_destination)
    - [2.4.1 Create or Delete an Queue](#GMESSAGE_jms_destination_queue)
    - [2.4.2 Create or Delete a Topic](#GMESSAGE_jms_destination_topic)
  - [2.5 Close Client](#GMESSAGE_jms_close)
- [3 Using the Kafka Messaging API](#3-using-the-kafka-messaging-api)
  - [3.1 Connecting to Kafka](#GMESSAGE_kafka_connect)
  - [3.2 Kafka Producers](#GMESSAGE_kafka_producer)
  - [3.3 Kafka Consumers](#GMESSAGE_kafka_consumer)
  - [3.4 Defining AdminClient Configs](#GMESSAGE_kafka_adminconfigs)
  - [3.5 Using SASL/OAUTHBEARER for Authentication](#GMESSAGE_kafka_sasloauthbearer)
  - [3.6 Working with Topics](#GMESSAGE_kafka_topics)
    - [3.6.1 Delete a Topic](#GMESSAGE_kafka_topics_delete)
  - [3.7 Close Client](#GMESSAGE_kafka_close)
- [4 Using the RabbitMQ Messaging API](#4-using-the-rabbitmq-messaging-api)
  - [4.1 Connecting to RabbitMQ](#GMESSAGE_rabbitmq_connect)
  - [4.2 RabbitMQ Publishers](#GMESSAGE_rabbitmq_publisher)
  - [4.3 RabbitMQ Consumers](#GMESSAGE_rabbitmq_consumer)
  - [4.4 Working with Exchanges and Queues](#GMESSAGE_rabbitmq_routing)
    - [4.4.1 Create or Delete an Exchange](#GMESSAGE_rabbitmq_routing_exchange)
    - [4.4.2 Create or Delete a Queue](#GMESSAGE_rabbitmq_routing_queue)
    - [4.4.3 Bind a Queue to an Exchange](#GMESSAGE_rabbitmq_routing_binding)
  - [4.5 Close Client](#GMESSAGE_rabbitmq_close)
- [5 Using the Amazon SNS Messaging API](#5-using-the-amazon-sns-messaging-api)
  - [5.1 Connecting to Amazon SNS](#GMESSAGE_sns_connect)
  - [5.2 Amazon SNS Publishers](#GMESSAGE_sns_publisher)
  - [5.3 Working with Topics](#GMESSAGE_sns_topics)
  - [5.4 Close Client](#GMESSAGE_sns_close)
- [6 Using the Amazon SQS Messaging API](#6-using-the-amazon-sqs-messaging-api)
  - [6.1 Connecting to Amazon SQS](#GMESSAGE_sqs_connect)
  - [6.2 Amazon SQS Producers](#GMESSAGE_sqs_producer)
  - [6.3 Amazon SQS Consumers](#GMESSAGE_sqs_consumer)
  - [6.4 Working with Queues](#GMESSAGE_sqs_queues)
  - [6.5 Close Client](#GMESSAGE_sqs_close)

<a id="GMESSAGE_apis"></a>

## 1 Using the Messaging APIs

InterSystems IRIS provides messaging APIs that can be used to communicate directly with a variety of messaging platforms: [JMS](#GMESSAGE_jms), [Kafka](#GMESSAGE_kafka), [RabbitMQ](#GMESSAGE_rabbitmq), [Amazon Simple Notification Service (SNS)](#GMESSAGE_sns), and [Amazon Simple Queue Service (SQS)](#GMESSAGE_sqs). These API classes are available in the `%External.Messaging` package.

Most of the code flow is the same regardless of the platform. This page discusses this common flow and the common classes and methods. Other articles provide details for specific messaging platforms; see the links above.

(In addition to the APIs described in this page, InterSystems provides specialized classes for use in interoperability productions. These classes enable productions to communicate directly with the same messaging platforms; follow the links above for details.)

<a id="GMESSAGE_apis_connect"></a>

### 1.1 Connecting to a Messaging Platform

Before you can send or receive messages, your code needs to:

1. Create a *settings object*, which contains information about connecting to the platform. This object is an instance of one of the settings classes. InterSystems provides a set of platform-specific settings classes, which are all subclasses of `%External.Messaging.Settings`. Create an instance of the applicable class and set its properties as needed.

  For example (Kafka):

  ```objectscript
   Set settings = ##class(%External.Messaging.KafkaSettings).%New()
   Set settings.username = "amandasmith"
   Set settings.password = "234sdsge"
   Set settings.servers = "100.0.70.179:9092, 100.0.70.089:7070"
   Set settings.clientId = "BazcoApp"
   // If Consumer, specify a consumer group
   Set settings.groupId = "G1"
  ```

2. Create the *messaging client object*, which is also specific to the platform. This object is an instance of one of the client classes, which are all subclasses of `%External.Messaging.Client`.

  To create the messaging client object, call the `CreateClient()` method of `%External.Messaging.Client`, passing the settings object as the first argument. For example:

  ```objectscript
   Set client = ##class(%External.Messaging.Client).CreateClient(settings, .tSC)
   // if tSC is an error, handle error scenario
  ```

  The method returns a status code by reference as the second argument. Your code should check the status before proceeding.

  `CreateClient()` returns an instance of the appropriate client class. For example, if the *settings* variable is an instance of `%External.Messaging.KafkaSettings`, the returned object is an instance of `%External.Messaging.KafkaClient`.

  Similarly, if *settings* is an instance of `%External.Messaging.SNSSettings`, the returned object is an instance of `%External.Messaging.SNSClient`.

<a id="GMESSAGE_apis_topicqueue"></a>

### 1.2 Creating Topics/Queues

Before you can send messages, you may need a topic or queue depending on which is relevant to your specific messaging platform.

Platform-specific settings for a topic/queue are passed into the common method as a string, but these settings are defined using an object, so the object’s `ToJSON()` method must be called when passing in the settings. The following code creates a new Kafka topic using the common method:

```objectscript
 Set topic = "quick-start-events"
 Set queueSettings = ##class(%External.Messaging.KafkaTopicSettings).%New()
 Set queueSettings.numberOfPartitions = 1, queueSettings.replicationFactor = 1
 Set tSC = client.CreateQueueOrTopic(topic, queueSettings.ToJSON())
```

Be aware that some messaging platforms have their own method for creating a topic/queue that may include advanced capabilities.

<a id="GMESSAGE_apis_send"></a>

### 1.3 Sending Messages

Once you have a messaging client object and any relevant topic/queue object, call the methods of the client object to send messages, as follows:

1. Create a message object, which is an instance of a message class. InterSystems provides a set of platform-specific message classes, which are all subclasses of `%External.Messaging.Message`.

  For example (Kafka):

  ```objectscript
   Set msg = ##class(%External.Messaging.Messaging).%New()
   Set msg.topic = "quick-start-events"
   Set msg.value = "body of the message"
   Set msg.key = "somekey"
  ```

2. Call the `SendMessage()` method of the client object, passing the message object as the argument. For example:

  ```objectscript
   Set tSC = client.SendMessage(msg)
   // if tSC is an error, handle error scenario
  ```

  The method returns a status code, which your code should check before proceeding.

3. When your application no longer needs a topic/queue, your code can safely delete it using the `DeleteTopicOrQueue()` method of the client object.

  ```objectscript
   Do client.DeleteQueueOrTopic(topic)
  ```

  Be aware that some messaging platforms have their own method for deleting a topic/queue that may include advanced capabilities.

<a id="GMESSAGE_apis_receive"></a>

### 1.4 Receiving Messages

For messaging platforms that can receive messages, use the `ReceiveMessage()` method of the client object to receive messages. The first argument for this method is the name of the topic/queue. The second argument is an instance of `%ListOfObjects`. The method returns messages by reference using this second argument.

`ReceiveMessage()` also accepts a JSON-formatted string of *settings* as an optional third argument. Available settings vary by platform, and are defined as properties of the ReceiveSettings class for each platform. To define these settings, create a new instance of the ReceiveSettings class and set properties as desired. Then, use the `ToJSON()` method inherited by the ReceiveSettings object to provide these settings to the `ReceiveMessage()` method.

The `ReceiveMessage()` method returns a status code, which your program should check before it continues.

In the following example, a JMS client (*client*) receives messages from a JMS queue (*queue*), with the timeout for message retrieval set to 200 milliseconds:

```objectscript
 Set rset = ##class(%External.Messaging.JMSReceiveSettings).%New()
 Set rset.receiveTimeout = 200
 #dim messages As %ListOfObjects
 Set tSC = client.ReceiveMessage(queue, .messages, rset.ToJSON())
 // if tSC is an error, handle error scenario
```

The `%ListOfObjects` instance *messages* contains the messages obtained from the topic/queue.

<a id="GMESSAGE_apis_topicqueuedelete"></a>

### 1.5 Deleting Topics/Queues

When your application no longer needs a topic/queue, your code can safely delete it using the `DeleteTopicOrQueue()` method of the client object.

```objectscript
 Do client.DeleteQueueOrTopic(topic)
```

Be aware that some messaging platforms have their own method for deleting a topic/queue that may include advanced capabilities.

<a id="GMESSAGE_apis_disconnect"></a>

### 1.6 Disconnecting from a Messaging Platform

When your code is done communicating with the messaging platform, call the `Close()` method of the client object. For example:

```objectscript
 Do:client'="" client.Close()
```

<a id="GMESSAGE_jms"></a>

## 2 Using the JMS Messaging API

InterSystems provides an API you can use to produce and consume messages using a Java Messaging Service (JMS). Your code acts as a producer or consumer by [creating a client](#GMESSAGE_jms_connect), then calling the client’s methods to perform actions like [sending](#GMESSAGE_jms_producer) and [receiving](#GMESSAGE_jms_consumer) messages. InterSystems IRIS also provides methods to create and delete JMS [queues and topics](#GMESSAGE_jms_destination).

The JMS API is based on the [common messaging classes](#GMESSAGE_apis) that are shared by other messaging platforms. This page describes platform-specific variations in the work flow which these common classes establish.

In addition to the API described here, InterSystems provides specialized classes that you can use to send messages to a JMS and retrieve messages from a JMS as part of an interoperability production.

<a id="GMESSAGE_jms_connect"></a>

### 2.1 Connecting to JMS

To create a connection to a JMS application:

1. Create a settings object. To do this, create an instance of `%External.Messaging.JMSSettings` and set its properties as needed:

  ```objectscript
   Set settings = ##class(%External.Messaging.JMSSettings).%New()
   Set settings.url = "messaging.bazco.com"
   Set settings.connectionFactoryName = "connectionFactory"
   Set settings.initialContextFactoryName = "eventContextFactory"
   Set settings.username = "briannawaller"
   Set settings.password = "824yvpi"
  ```

  Refer to the JMSSettings class reference page (linked to above) for a full list of the properties available.

2. Create the *messaging client object*. To do this, call the `CreateClient()` method of the generic `%External.Messaging.Client` class, passing the settings object as the first argument. For example:

  ```objectscript
   Set client = ##class(%External.Messaging.Client).CreateClient(settings, .tSC)
   If $$$ISERR(tSC) {
         //handle error scenario
   }
  ```

  The method returns a status code by reference as the second argument. Your code should check the status before proceeding.

  Because the *settings* object is an instance of `%External.Messaging.JMSSettings`, the returned object (*client*) is an instance of `%External.Messaging.JMSClient`.

<a id="GMESSAGE_jms_producer"></a>

### 2.2 JMS Producers

InterSystems IRIS can act as a producer within a JMS application by calling API methods to create messages and then send them. If you need to create the queues or topics which will route your messages, see [Working with Queues and Topics](#GMESSAGE_jms_destination). The following flow uses the [client object](#GMESSAGE_jms_connect) to interact with a JMS application as a producer:

**Set Message Properties (Optional)**

The JMS specification allows you to attach a variety of metadata to a message, using both specified message headers and custom message properties. To create and set properties for a JMS message, you must create a %ListOfObjects [collection](GOBJ.md#GOBJ_propcoll) of JMS message property objects. A JMS message object (described in the next section) accepts this list as an optional property. For each message property you want to define:

1. Create a new instance of the `%External.Messaging.JMSMessageProperty` object.
2. Set the properties of the message property object:
  - `key`, the message property key
  - `type`, the data type of the message property value
  - `value`, a string representation of the message property value
3. Add the message property object to your [list](GOBJ.md#GOBJ_propcoll) of message property objects.

  Refer to the [JMS documentation](https://docs.oracle.com/javaee/6/tutorial/doc/bnceh.html#bnces) for more information about message properties. The following example prepares a custom time stamp property:

  ```objectscript
   Set propList = ##class(%ListOfObjects).%New()
   Set key = "odbcUtcTimestamp"
   Set type = "String"
   Set value = $zdatetime($horolog, 3, 8)
   Set msgProp1 = ##class(%External.Messaging.JMSMessageProperty).%New()
   Set msgProp1.key = key
   Set msgProp1.type = type
   Set msg.value = value
   Set tSC = propList.Insert(msgProp1)
  ```

**Create Message**

  To prepare a message to be sent, create a new instance of the `%External.Messaging.JMSMessage` object. Then, define properties for that message object. You must specify the name of the `destination` and the `type` (`"Text"` or `"Bytes"`) of the message. Depending on the message type, use the `textBody` property or the `bytesBody` property to set the message body. If you have created a list of message property objects as described in the previous section, provide that list as the `properties` property.

  ```objectscript
   Set destination = "quick-start-events-queue"
   Set type = "Text"
   Set textBody = "MyMessage"
   Set msg = ##class(%External.Messaging.JMSMessage).%New()
   Set msg.destination = destination
   Set msg.type = type
   Set msg.textBody = textBody
   Set msg.properties = propList
  ```

**Send Message**

  After creating a message, you can send it to the destination queue or topic by executing the `SendMessage()` method for the [JMS client object](#GMESSAGE_sqs_connect). For example:

  ```objectscript
   set tSC = client.SendMessage(msg)
   if $$$ISERR(tSC) {
         //handle error scenario
   }
  ```

<a id="GMESSAGE_jms_consumer"></a>

### 2.3 JMS Consumers

InterSystems IRIS can act as an a consumer within a JMS application by calling an API method to retrieve messages for a topic. The following flow uses the client to interact with a JMS application as a consumer:

**Configure Settings for Message Retrieval (Optional)**

The [JMS client object](#GMESSAGE_jms_connect) can use the `ReceiveMessage()` method to act as a consumer of JMS messages. This method allows you to specify settings for the message retrieval operation by providing a JSON-formatted string as an optional argument. To do so, create a new instance of the `%External.Messaging.JMSReceiveSettings` class and set properties as desired. The following properties are available:

- `receiveTimeout`, an integer specifying the duration of time (in milliseconds) before the retrieval operation times out. If not set, the default value is `100`.
- `subscriber` (optional), a string containing a subscriber name to identify the client

  For example:

  ```objectscript
   Set rset = ##class(%External.Messaging.JMSReceiveSettings).%New()
   Set rset.receiveTimeout = 200
  ```

**Retrieve Messages**

  To retrieve messages, invoke the `ReceiveMessage()` method inherited by the [JMS client object](#GMESSAGE_jms_connect). This method takes the name of a queue or a topic as an argument and returns messages as a %ListOfObjects by reference. If you have specified message retrieval settings as described in the preceding section, provide these settings as a third argument using the `ToJSON()` method for the settings object.

  ```objectscript
   #dim messages As %ListOfObjects
   Set tSC = client.ReceiveMessage(queue, .messages, rset.ToJSON())
  ```

<a id="GMESSAGE_jms_destination"></a>

### 2.4 Working with Queues and Topics

InterSystems IRIS provides an API to manage destinations for JMS messages. For point-to-point messaging, you can [create or delete a queue](#GMESSAGE_jms_destination_queue). For publisher-to-subscriber messaging, you can [create or delete a topic](#GMESSAGE_jms_destination_topic).

<a id="GMESSAGE_jms_destination_queue"></a>

#### 2.4.1 Create or Delete an Queue

**Create an Queue**

[A JMS client object](#GMESSAGE_jms_connect) includes a `CreateQueue()` method for creating a queue. `CreateQueue()` accepts the queue name as an argument:

```objectscript
 Set queueName = "quick-start-events"
 Set tSC = client.CreateQueue(queueName)
```

As an alterative, you can create the queue with a method that is common to all messaging platforms. See %External.Messaging.Client.CreateQueueOrTopic() for details.

**Delete an Queue**

You can delete a JMS queue with a method that is common to client objects for all messaging platforms supported by the API. See %External.Messaging.Client.DeleteQueueOrTopic() for details.

```objectscript
 Set tSC = client.DeleteQueueOrTopic(queueName)
```

<a id="GMESSAGE_jms_destination_topic"></a>

#### 2.4.2 Create or Delete a Topic

**Create a Topic**

[A JMS client object](#GMESSAGE_jms_connect) includes a `CreateTopic()` method for creating a topic. `CreateTopic()` accepts the topic name as an argument:

```objectscript
 Set topicName = "alerts_urgent"
 Set tSC = client.CreateTopic(topicName)
```

As an alterative, you can create the topic with a method that is common to all messaging platforms. See %External.Messaging.Client.CreateQueueOrTopic() for details.

**Delete a Topic**

You can delete a JMS topic with a method that is common to client objects for all messaging platforms supported by the API. See %External.Messaging.Client.DeleteQueueOrTopic() for details.

```objectscript
 Set tSC = client.DeleteQueueOrTopic(topicName)
```

<a id="GMESSAGE_jms_close"></a>

### 2.5 Close Client

An InterSystems IRIS application that is done communicating with a JMS application should close the client with the `Close()` method for the client object. For example:

```objectscript
 Do:client'="" client.Close()
```

<a id="GMESSAGE_kafka"></a>

## 3 Using the Kafka Messaging API

InterSystems provides an API you can use to produce and consume Kafka messages. Your code acts as a producer or consumer by [creating a client](#GMESSAGE_kafka_connect), then calling the client’s methods to perform actions like [sending](#GMESSAGE_kafka_producer) and [receiving](#GMESSAGE_kafka_consumer) messages. InterSystems IRIS also provides methods to create and delete Kafka [topics](#GMESSAGE_kafka_topics).

The Kafka API is based on the [common messaging classes](#GMESSAGE_apis) that are shared by other messaging platforms. This page describes platform-specific variations in the work flow these common classes establish.

In addition to the API described here, InterSystems provides specialized classes that you can use in interoperability productions. These classes enable your productions to send messages to Kafka and retrieve messages from Kafka.

<a id="GMESSAGE_kafka_connect"></a>

### 3.1 Connecting to Kafka

To create a connection to Kafka:

1. Create a settings object. To do this create an instance of `%External.Messaging.KafkaSettings` and set its properties as needed. Most of the properties, listed below, apply to both producers and consumers; the exception is the `groupId` setting, which is used only to assign a consumer to a consumer group.
  - `username` and `password` define the client's Kafka credentials.
  - `servers` defines a comma-separated list of IP address:port entries that identify servers in your Kafka broker cluster.
  - `clientId` optionally defines the client ID of the Kafka producer or consumer.
  - `groupId` defines the consumer group ID of a Consumer.
  - `securityprotocol` specifies the security protocol which secures connections to your Kafka broker cluster. Currently, this property supports two values:
    - `SASL_PLAINTEXT`, which performs SASL authentication of the client over an unencrypted channel.
    - `SASL_SSL`, which uses the truststore and keystore information you provide to establish an SSL/TLS connection over which SASL authentication takes place.
  - `saslmechanism` specifies the SASL authentication mechanism used to authenticate the client. Currently, only `PLAIN` is supported.
  - `truststorelocation` (optional) specifies the file system path to the truststore which contains the certificate authority certificates necessary to validate a certificate from your Kafka broker cluster and establish an SSL/TLS connection.
  - `truststorepassword` (optional) defines the password which provides access to the truststore at the location specified by `truststorelocation`.
  - `keystorelocation` (optional) specifies the file system path to the keystore which contains the keys necessary to establish an SSL/TLS connection with your Kafka broker cluster.
  - `keystorepassword` (optional) defines the password which provides access to the keystore at the location specified by `keystorelocation`.
  - `keypassword` (optional) defines the password which provides access to a private key within the keystore at the location specified by `keystorelocation`.

For example:

```objectscript
 Set settings = ##class(%External.Messaging.KafkaSettings).%New()
 Set settings.username = "amandasmith"
 Set settings.password = "234sdsge"
 Set settings.servers = "100.0.70.179:9092, 100.0.70.089:7070"
 Set settings.clientId = "BazcoApp"
 // If Consumer, specify a consumer group
 Set settings.groupId = "G1"
 Set settings.securityprotocol="SASL_SSL"
 Set settings.saslmechanism="PLAIN"
 Set settings.truststorelocation="/etc/kafkatls/trustcerts.jks"
 Set settings.truststorepassword="F00B&r!"
```

2. Create the *messaging client object*. To do this, call the `CreateClient()` method of `%External.Messaging.Client`, passing the settings object as the first argument. For example:

  ```objectscript
   Set client = ##class(%External.Messaging.Client).CreateClient(settings, .tSC)
   // if tSC is an error, handle error scenario
  ```

  The method returns a status code by reference as the second argument. Your code should check the status before proceeding.

  Because the *settings* object is an instance of `%External.Messaging.KafkaSettings`, the method returns an instance of `%External.Messaging.KafkaClient` for *client*.

<a id="GMESSAGE_kafka_producer"></a>

### 3.2 Kafka Producers

InterSystems IRIS can act as a Kafka producer by calling API methods to create messages and send them. If the application needs to create the topic where messages will be sent, see [Working with Topics](#GMESSAGE_kafka_topics). The following flow uses the client to interact with Kafka as a producer:

**Configure Client as Producer (Optional)**

After creating the [Kafka client](#GMESSAGE_kafka_connect) but before sending messages, the application can customize the Producer using standard Apache ProducerConfig configuration options. The client defaults to a standard Producer configuration, but modifications can be made by passing the Apache options as a JSON string to the `UpdateProducerConfig()` method. For a list of supported options, refer to the [Apache Kafka documentation](https://kafka.apache.org/documentation/#producerconfigs). For example, the following code configures the Kafka client with an Apache configuration option:

```objectscript
 Set client = ##class(%External.Messaging.Client).CreateClient(kafkaSettings, .tSC)
 Set producerSettings =
"{""key.serializer"":""org.apache.kafka.common.serialization.StringSerializer""}"
 Set tSC = client.UpdateProducerConfig(producerSettings)
```

**Create Message**

To prepare a message to be sent to a topic, create a new Kafka message object—that is, an instance of the `%External.Messaging.KafkaMessage` class. Then, define the properties of the message by assigning values to the properties of the message object, as needed. At minimum, a message sent to Kafka must contain a `topic` and either a `value` or a `binaryValue`. However, the `%External.Messaging.KafkaMessage` class also allows you to specify the values for other optional message properties. These include:

- `key`, which specifies a categorical tag for the message (usually, to assign the message to a partition).
- `headers`, which can store an array of headers for the message. The message object provides the SetHeaderAt() and SetHeaders() methods for defining the contents of the `headers` property.

  If your Kafka configuration supports the exchange of messages which exceed the length of an InterSystems IRIS %String, store your message content as an appropriately encoded binary stream using the property `binaryValue` instead of `value`. (The value of the `binaryValue` property can be arbitrarily long.)

  The following code provides a simple example of how to create a Kafka message object:

  ```objectscript
   Set topic = "quick-start-events"
   Set value = "MyMessage", key = "OptionalTag"
   Set msg = ##class(%External.Messaging.KafkaMessage).%New()
   Set msg.topic = topic
   Set msg.value = value
   Set msg.key = key
  ```

**Send Message**

  After creating a message, you can send it to the topic by executing the `SendMessage()` method. For example:

  ```objectscript
   Set tSC = client.SendMessage(msg)
  ```

<a id="GMESSAGE_kafka_consumer"></a>

### 3.3 Kafka Consumers

InterSystems IRIS can act as a Kafka consumer by calling APIs to retrieve messages for a topic. Be sure to define the `groupId` property when [defining the settings](#GMESSAGE_kafka_connect) of the client in order to identify the consumer group of the Consumer. The following flow uses the client to interact with Kafka as a Consumer:

**Configure Client as Consumer (Optional)**

After creating the [Kafka client](#GMESSAGE_kafka_connect) but before retrieving messages, the application can customize the Consumer using standard Apache ConsumerConfig configuration options. The client defaults to a standard Consumer configuration, but modifications can be made by passing the Apache options as a JSON string to the `UpdateConsumerConfig()` method. For a list of supported options, refer to the [Apache Kafka documentation](https://kafka.apache.org/documentation/#consumerconfigs). For example, the following code configures the Kafka client with an Apache configuration option:

```objectscript
 Set client = ##class(%External.Messaging.Client).CreateClient(kafkaSettings, .tSC)
 Set consumerSettings =
"{""key.deserializer"":""org.apache.kafka.common.serialization.StringDeserializer""}"
 Set tSC = client.UpdateConsumerConfig(consumerSettings)
```

**Configure Settings for Message Retrieval (Optional)**

The [Kafka client](#GMESSAGE_kafka_connect) can use the `ReceiveMessage()` method to act as a Kafka Consumer. This method allows you to set the poll timeout for the message retrieval operation (in milliseconds) by providing a JSON-formatted string as an optional argument. If you wish to do so, create a new instance of the `%External.Messaging.KafkaReceiveSettings` class and set the `pollTimeout` property:

```objectscript
 Set rset = ##class(%External.Messaging.KafkaReceiveSettings).%New()
 Set rset.pollTimeout = 500
```

If not set, the default poll timeout duration is 100 milliseconds.

**Retrieve Messages**

To retrieve messages, invoke the `ReceiveMessage()` method for the [Kafka client](#GMESSAGE_kafka_connect). This method takes the name of the topic as an argument and returns messages as a %ListOfObjects by reference. If you have specified message retrieval settings using a KafkaReceiveSettings object (as described in the preceding section), provide these settings as a third argument using the `ToJSON()` method for the settings object. In response to this request, Kafka returns only new messages—that is, only messages that have not been previously retrieved by the Consumer. For example, to retrieve and display messages for a given *topic*:

```objectscript
 #dim messages As %ListOfObjects
 Set tSC = client.ReceiveMessage(topic, .messages, rset.ToJSON())
 For i=1:1:messages.Size {
        Set msg = messages.GetAt(i)
        Write "Message: ", msg.ToJSON(), !
 }
```

The Kafka message class stores data about the message in appropriately named properties—the `partition` property identifies the partition to which the message was assigned, `offset` identifies its offset position in the partition, and so on. For messages which exceed the length of an InterSystems IRIS %String, the Kafka message class includes a `binaryValue` property which can store messages of arbitrary length as appropriately encoded binary streams. To retrieve a message’s `headers`, the class provides the GetHeaderAt() and GetHeaders() methods. Refer to the `%External.Messaging.KafkaMessage` class reference for further details.

<a id="GMESSAGE_kafka_adminconfigs"></a>

### 3.4 Defining AdminClient Configs

An application can customize the [Kafka client](#GMESSAGE_kafka_connect) using standard Apache AdminClient Configs. The client defaults to a standard configuration, but modifications can be made by passing the Apache options as a JSON string to the UpdateAdminConfig() method. For a list of supported options, refer to the [Apache Kafka documentation](https://kafka.apache.org/documentation/#adminclientconfigs). For example:

```objectscript
 Set client = ##class(%External.Messaging.Client).CreateClient(kafkaSettings, .tSC)
 Set adminSettings = "{""ssl.protocol"":""TLSv1.3""}"
 Set tSC = client.UpdateAdminConfig(adminSettings)
```

<a id="GMESSAGE_kafka_sasloauthbearer"></a>

### 3.5 Using SASL/OAUTHBEARER for Authentication

Via `%External.Messaging.KafkaSettings`, you can provide additional configuration parameters to authenticate your client via SASL/OAUTHBEARER. Specifically, `%External.Messaging.KafkaSettings` includes the `commonconfig` property, which should contain a JSON string containing the information needed to authenticate via SASL/OAUTHBEARER.

For example, to support keycloak as the identity provider and strimzi as the custom login handler, the `commonconfig` property would be as follows (with line breaks added):

```json
{
 "sasl.login.callback.handler.class":"io.strimzi.kafka.oauth.client.JaasClientOauthLoginCallbackHandler",
 "sasl.jaas.config":"org.apache.kafka.common.security.oauthbearer.OAuthBearerLoginModule required
oauth.token.endpoint.uri='https://keycloak.example.com/realms/kafka-realm/protocol/openid-connect/token'
  oauth.client.id='kafka-client'
  oauth.client.secret='kafka-client-secret';"
}
```

In such a case, you must also write the custom login handler. Be sure to include any additional JAR files within the additional class paths when creating the messaging client.

For example:

```objectscript
 Set settings = ##class(%External.Messaging.KafkaSettings).%New()
 Set settings.servers = "testserver:9092"
 Set settings.username = "usernamehere"
 Set settings.password = "passwordhere"
 Set settings.groupId = "G2"
 Set settings.securityprotocol = "SASL_PLAINTEXT"
 Set settings.saslmechanism = "OAUTHBEARER"
 Set settings.commonconfig = "{"
_"""sasl.login.callback.handler.class"":""io.strimzi.kafka.oauth.client.JaasClientOauthLoginCallbackHandler"","
 _"""sasl.jaas.config"":""org.apache.kafka.common.security.oauthbearer.OAuthBearerLoginModule required
 "
 _"oauth.token.endpoint.uri='http://localhost:8090/realms/kafka-realm/protocol/openid-connect/token'
"
 _"oauth.client.id='${username}' "
 _"oauth.client.secret='${password}';"""
 _"}"
 Set additionalClasspaths = ##class(%ListOfDataTypes).%New()
 Do additionalClasspaths.Insert("/somedirectory/kafka/oauth/kafka-oauth-client-0.17.1.jar")
 Do additionalClasspaths.Insert("/somedirectory/kafka/oauth/kafka-oauth-common-0.17.1.jar")
 Do additionalClasspaths.Insert("/somedirectory/kafka/oauth/nimbus-jose-jwt-10.0.2.jar")
 Set client = ##class(%External.Messaging.Client).CreateClient(settings, .tSC, additionalClasspaths)
```

<a id="GMESSAGE_kafka_topics"></a>

### 3.6 Working with Topics

InterSystems IRIS provides an API that can be used to create a new Kafka topic, and another that deletes a topic. When creating a topic, the number of partitions and the replication factor are passed in as arguments. For an introduction to partitions and replication factors, see the [Apache Kafka documentation](https://kafka.apache.org/documentation/). To create a topic:

```objectscript
 Set client = ##class(%External.Messaging.Client).CreateClient(kafkaSettings, .tSC)
 Set topic = "quick-start-events"
 Set numberOfPartitions = 1
 Set replicationFactor = 3
 Set tSC = client.CreateTopic(topic,numberOfPartitions,replicationFactor)
```

As an alterative, you can create the topic with a method that is common to all messaging platforms. When using this alternative, the topic settings are defined in an instance of the `%External.Messaging.KafkaTopicSettings` class and then passed to the method as a JSON object using the `ToJSON()` method. See %External.Messaging.Client.CreateQueueOrTopic() for details.

<a id="GMESSAGE_kafka_topics_delete"></a>

#### 3.6.1 Delete a Topic

An application can delete a Kafka topic using the `DeleteTopic()` method.

```objectscript
 Set tSC = client.DeleteTopic(topic)
```

As an alterative, you can delete the topic with a method that is common to all messaging platforms. See %External.Messaging.Client.DeleteQueueOrTopic() for details.

<a id="GMESSAGE_kafka_close"></a>

### 3.7 Close Client

An InterSystems IRIS application that is done communicating with Kafka should close the client with the `Close()` method. For example:

```objectscript
 Do:client'="" client.Close()
```

<a id="GMESSAGE_rabbitmq"></a>

## 4 Using the RabbitMQ Messaging API

InterSystems provides an API you can use to publish and consume RabbitMQ messages. Your code acts as a publisher or consumer by [creating a client](#GMESSAGE_rabbitmq_connect), then calling the client’s methods to perform actions like [sending](#GMESSAGE_rabbitmq_publisher) and [receiving](#GMESSAGE_rabbitmq_consumer) messages. InterSystems IRIS also provides methods to manage RabbitMQ [queues and exchanges](#GMESSAGE_rabbitmq_routing), and to set [bindings](#GMESSAGE_rabbitmq_routing_binding) between the two.

The RabbitMQ API is based on the [common messaging classes](#GMESSAGE_apis) that are shared by other messaging platforms. This page describes platform-specific variations in the work flow which these common classes establish.

In addition to the API described here, InterSystems provides specialized classes that you can use to send messages to RabbitMQ and retrieve messages from RabbitMQ as part of an interoperability production.

> [!NOTE]
> The InterSystems RabbitMQ API corresponds with the RabbitMQ implementation of the AMQP 0–9–1 protocol. To send and receive messages with an external messaging service using the AMQP 1.0 protocol, InterSystems recommends connecting to a JMS implementation of the protocol such as [Apache Qpid JMS](https://qpid.apache.org/components/jms/index.html). InterSystems provides a [JMS API](#GMESSAGE_jms) for working with JMS applications.

<a id="GMESSAGE_rabbitmq_connect"></a>

### 4.1 Connecting to RabbitMQ

To create a connection to RabbitMQ:

1. Create a settings object. To do this create an instance of `%External.Messaging.RabbitMQSettings` and set its properties as needed:
  - `username` and `password` define the client's RabbitMQ credentials. If you do not set the value for these properties, `"guest"` is provided as the default.
  - `host` defines the name for the host server. If not defined, `"localhost"` is the default.
  - `port` is an integer which defines the port number being used on the host server. The default is `5672`.
  - `virtualHost` optionally defines the name of the virtual host.

For example:

```objectscript
 Set settings = ##class(%External.Messaging.RabbitMQSettings).%New()
 Set settings.username = "ronaldkellogg"
 Set settings.password = "449!ds%t"
 Set settings.host = "bazco.com"
 Set settings.port = 5693
```

2. (Optional.) If you want to connect to RabbitMQ using SSL/TLS, set the `enableSSL` property for the settings object to `1`, and then set the following properties according to your TLS configuration:
  - `tlsVersion`, a string that specifies the version of the TLS protocol you are using. The default value is `"TLSv1.2"`
  - `enableHostnameVerification`, a boolean which determines whether the peer verification process includes a verification that the hostname of the server matches the name on the server certificate
  - `clientKeyFile`, a string specifying the path to the client’s private key file (if the server is configured to perform peer verification)
  - `keyPassword`, the password string which is required to access the client key file (if the key file is secured)
  - `keyStoreFile`, a string specifying the path to the key store file
  - `keyStorePassword`, the password string which is required to access the key store file (if the key store file is secured)
3. Create the *messaging client object*. To do this, call the `CreateClient()` method of the generic `%External.Messaging.Client` class, passing the settings object as the first argument. For example:

  ```objectscript
   Set client = ##class(%External.Messaging.Client).CreateClient(settings, .tSC)
   If $$$ISERR(tSC) { //handle error scenario }
  ```

  The method returns a status code by reference as the second argument. Your code should check the status before proceeding.

  Because the *settings* object is an instance of `%External.Messaging.RabbitMQSettings`, the returned object (*client*) is an instance of `%External.Messaging.RabbitMQClient`.

<a id="GMESSAGE_rabbitmq_publisher"></a>

### 4.2 RabbitMQ Publishers

InterSystems IRIS can act as a RabbitMQ publisher by calling API methods to create messages and send them. If the application needs to create the exchanges where messages will be sent or the queues where the exchanges will route them, see [Working with Exchanges and Queues](#GMESSAGE_rabbitmq_routing). The following flow uses the [client object](#GMESSAGE_rabbitmq_connect) to interact with RabbitMQ as a publisher:

**Create Message**

To prepare a message to be sent, create a new instance of the `%External.Messaging.RabbitMQMessage` object. Then, define the properties for that message object as needed. For a full description of the available message properties, refer to the [RabbitMQ documentation](https://www.rabbitmq.com/publishers.html#message-properties). Set the content of the message by invoking the `SetEncodedContent()` method (for UTF-8) or the `SetContent()` method (for other values of `contentEncoding`). For example:

```objectscript
set exchange = "events_handler"
set routingKey = "quick_start"
set deliveryMode = 2
set body = "MyMessage"
set msg = ##class(%External.Messaging.RabbitMQMessage).%New()
set msg.exchange = exchange
set msg.routingKey = routingKey
set msg.deliveryMode = deliveryMode
do msg.SetEncodedContent(body)
```

**Send Message**

After creating a message, you can send it to the topic by executing the `SendMessage()` method for the RabbitMQ client object. For example:

```objectscript
set tSC = client.SendMessage(msg)
if $$$ISERR(tSC) { //handle error scenario }
```

<a id="GMESSAGE_rabbitmq_consumer"></a>

### 4.3 RabbitMQ Consumers

InterSystems IRIS can act as a RabbitMQ consumer by calling APIs to retrieve messages from a queue. The following flow uses the [client object](#GMESSAGE_rabbitmq_connect) to interact with RabbitMQ as a consumer:

**Configure Settings for Message Retrieval (Optional)**

The [RabbitMQ client](#GMESSAGE_rabbitmq_connect) can use the `ReceiveMessage()` method to act as a RabbitMQ consumer. This method allows you to specify settings for the message retrieval operation by providing a JSON-formatted string as an optional argument. To do so, create a new instance of the `%External.Messaging.RabbitMQReceiveSettings` class and set properties as desired. The following properties are available:

- `autoAck`, a boolean. If true, the server considers messages acknowledged automatically once they are delivered. If false, the server expects explicit, manual acknowledgements from the consumer. If not set, `autoAck` defaults to `false`.
- `ackMultiple`, a boolean. If true, a manual acknowledgement acknowledges the batch of all messages up to and including the message corresponding to the delivery tag which the acknowledgement supplies. If false, an acknowledgement only acknowledges the message corresponding to the delivery tag it supplies. If not set, `ackMultiple` defaults to `false`.

  For example:

  ```objectscript
  Set rset = ##class(%External.Messaging.RabbitMQReceiveSettings).%New()
  Set rset.autoAck = 0
  ```

**Retrieve Messages**

  To retrieve messages, invoke the `ReceiveMessage()` method inherited by the [RabbitMQ client](#GMESSAGE_rabbitmq_connect). This method takes the name of a queue as an argument and returns messages as a %ListOfObjects by reference. If you have specified message retrieval settings as described in the preceding section, provide these settings as a third argument using the `ToJSON()` method. For example:

  ```objectscript
   #dim messages As %ListOfObjects
   Set tSC = client.ReceiveMessage(queue, .messages, rset.ToJSON())
   For i=1:1:messages.Size {
          Set msg = messages.GetAt(i)
          Write "Message: ", msg.ToJSON(), !
   }
  ```

<a id="GMESSAGE_rabbitmq_routing"></a>

### 4.4 Working with Exchanges and Queues

InterSystems IRIS provides an API for managing RabbitMQ exchanges and queues. This includes:

- [Creating or deleting an exchange](#GMESSAGE_rabbitmq_routing_exchange)
- [Creating or deleting a queue](#GMESSAGE_rabbitmq_routing_queue)
- [Binding a queue to an exchange](#GMESSAGE_rabbitmq_routing_binding)

This section describes how to use the API to perform these tasks. For a detailed explanation of exchanges and queues, refer to the [introduction to the AMQP 0–9–0 protocol](https://www.rabbitmq.com/tutorials/amqp-concepts.html) which is provided in the RabbitMQ documentation.

<a id="GMESSAGE_rabbitmq_routing_exchange"></a>

#### 4.4.1 Create or Delete an Exchange

Per the AMQP 0–9–0 specification, all RabbitMQ messages must be sent to an exchange, which routes them to their destination queue (or queues).

**Create an Exchange**

[A RabbitMQ client object](#GMESSAGE_rabbitmq_connect) includes a `CreateExchange()` method for creating an exchange. `CreateExchange()` accepts the following arguments, in order:

1. *exchangeName*, the name you wish to assign to the exchange.
2. *exchangeType*, a string specifying one of the four AMQP 0–9–1 exchange types: `"direct"`, `"fanout"`, `"topic"`, or `"headers".`
3. *durable*, a boolean. If true, the exchange survives after the server restarts. If false, the exchange must be created again.
4. *autoDelete*, a boolean. If true, the exchange is deleted when all queues are unbound from it. If false, the exchange persists.

  For example:

  ```objectscript
  Set exchangeName = "broadcast"
  Set exchangeType = "fanout"
  Set durable = 1
  Set autoDelete = 0
  Set tSC = client.CreateExchange(exchangeName, exchangeType, durable, autoDelete)
  ```

**Delete an Exchange**

  An application can delete a RabbitMQ exchange by invoking the `DeleteExchange()` method of the RabbitMQ client object, providing the name of the exchange as an argument.

  ```objectscript
  Set tSC = client.DeleteExchange(exchangeName)
  ```

<a id="GMESSAGE_rabbitmq_routing_queue"></a>

#### 4.4.2 Create or Delete a Queue

A RabbitMQ consumer receives messages when an exchange routes them to a queue to which the consumer is subscribed.

**Create a Queue**

To create a queue, invoke the `CreateQueue()` method of the [RabbitMQ client object](#GMESSAGE_rabbitmq_connect). `CreateQueue()` accepts the following arguments, in order:

1. *queueName*, the name you wish to assign to the queue.
2. *durable*, a boolean. If true, the queue persists after the server restarts. If false, the exchange must be created again after a restart.
3. *exclusive*, a boolean. If true, the queue is used by only one connection and is deleted when the connection closes.
4. *autoDelete*, a boolean. If true, the queue is deleted when all consumers unsubscribe. If false, the queue persists.

  For example:

  ```objectscript
   Set queue = "quick-start-events"
   Set durable = 1
   Set exclusive = 0
   Set autoDelete = 0
   Set tSC = client.CreateQueue(queue, durable, exclusive, autoDelete)
  ```

  As an alterative, you can create the queue with a method that is common to all messaging platforms. When using this alternative, the queue settings are defined in an instance of the `%External.Messaging.RabbitMQQueueSettings` class and then passed to the method as a JSON object using the `ToJSON()` method. See %External.Messaging.Client.CreateQueueOrTopic() for details.

**Delete a Queue**

  An application can delete a RabbitMQ queue by invoking the `DeleteQueue()` method of the RabbitMQ client object, providing the name of the queue as an argument.

  ```objectscript
  Set tSC = client.DeleteQueue(queueName)
  ```

  As an alterative, you can delete the queue with a method that is common to all messaging platforms. See %External.Messaging.Client.DeleteQueueOrTopic() for details.

<a id="GMESSAGE_rabbitmq_routing_binding"></a>

#### 4.4.3 Bind a Queue to an Exchange

To route messages to a queue, the queue must be bound to an exchange. An application can bind a queue to an exchange by invoking the `BindQueue()` method of the [RabbitMQ client object](#GMESSAGE_rabbitmq_connect).

As its arguments, the `BindQueue()` method accepts the queue name, the exchange name, and a string containing the binding keys separated by commas. A comma which is part of a binding key can be escaped by preceding it with the backslash character (`\`); backslashes which are part of a binding key can be escaped using a second backslash character.

For example, if the two desired binding keys were `"event-log,critical"` and `"event-log,urgent/important"`, application code could bind a queue as follows:

```objectscript
Set bindingKeys = "event-log\,critical,event-log\,urgent\\important"
Set tSC = client.BindQueue(queueName, exchangeName, bindingKeys)
```

<a id="GMESSAGE_rabbitmq_close"></a>

### 4.5 Close Client

An InterSystems IRIS application that is done communicating with RabbitMQ should close the client with the `Close()` method. For example:

```objectscript
 Do:client'="" client.Close()
```

<a id="GMESSAGE_sns"></a>

## 5 Using the Amazon SNS Messaging API

InterSystems provides an API you can use to publish messages using the Amazon Simple Notification Service (SNS). Your code acts as a publisher by [creating a client](#GMESSAGE_sns_connect) and then calling the client’s methods to [send messages](#GMESSAGE_sns_publisher). InterSystems IRIS also provides methods to create and delete Amazon SNS [topics](#GMESSAGE_sns_topics).

The Amazon SNS API is based on the [common messaging classes](#GMESSAGE_apis) that are shared by other messaging platforms. This page describes platform-specific variations in the work flow which these common classes establish.

In addition to the API described here, InterSystems provides specialized classes that you can use to send messages to Amazon SNS as part of an interoperability production.

<a id="GMESSAGE_sns_connect"></a>

### 5.1 Connecting to Amazon SNS

To create a connection to Amazon SNS:

1. Create a settings object. To do this create an instance of `%External.Messaging.SNSSettings` and set its properties as follows:
  - `credentialsFile`, a string specifying the location of your Amazon Simple Storage Service (S3) credentials file.
  - `accessKey`, a string containing your Amazon S3 access key. If you have specified a `credentialsFile`, you do not need to set this property.
  - `secretKey`, a string containing your Amazon S3 secret key. If you have specified a `credentialsFile`, you do not need to set this property.
  - `sessionToken`, a string containing an Amazon S3 session token. If you have specified a `credentialsFile` which includes a session token, you do not need to set this property.
  - `region`, a string specifying an Amazon S3 region.

For example:

```objectscript
 Set settings = ##class(%External.Messaging.SNSSettings).%New()
 Set settings.credentialsFile = "~/.aws/credentials/cred.ini"
 Set settings.region = "us-east-1"
```

2. Create the *messaging client object*. To do this, call the `CreateClient()` method of the generic `%External.Messaging.Client` class, passing the settings object as the first argument. For example:

  ```objectscript
   Set client = ##class(%External.Messaging.Client).CreateClient(settings, .tSC)
   // If tSC is an error, handle error scenario
  ```

  The method returns a status code by reference as the second argument. Your code should check the status before proceeding.

  Because the *settings* object is an instance of `%External.Messaging.SNSSettings`, the returned object (*client*) is an instance of `%External.Messaging.SNSClient`.

<a id="GMESSAGE_sns_publisher"></a>

### 5.2 Amazon SNS Publishers

InterSystems IRIS can act as an Amazon SNS publisher by calling API methods to create messages and then send them. If the application needs to create the topics where messages will be sent, see [Working with Topics](#GMESSAGE_sns_topics). The following flow uses the [client object](#GMESSAGE_sns_connect) to interact with Amazon SNS as a publisher:

**Create Message**

To prepare a message to be sent, create a new instance of the `%External.Messaging.SNSMessage` object. Then, define properties for that message object. You must specify the Amazon Resource Name (ARN) for the topic where the message will be sent (the `topicARN` property) and a message body (the `message` property). You can also specify an optional `subject` for the message.

```objectscript
 Set topicARN = "arn:aws:sns:us-east-1:123456789012:quick-start-events"
 Set message = "MyMessage"
 Set subject = "EventNotification"
 Set msg = ##class(%External.Messaging.SNSMessage).%New()
 Set msg.topicARN = topicARN
 Set msg.message = message
 Set msg.subject = subject
```

**Send Message**

After creating a message, you can send it to the topic by executing the `SendMessage()` method for the Amazon SNS client object. For example:

```objectscript
 set tSC = client.SendMessage(msg)
 if $$$ISERR(tSC) {
       //handle error scenario
 }
```

<a id="GMESSAGE_sns_topics"></a>

### 5.3 Working with Topics

InterSystems IRIS provides an API that can be used to create and delete Amazon SNS topics.

**Create a Topic**

To create a topic, invoke the `CreateTopic()` method of the [client object](#GMESSAGE_sns_connect). The method accepts the topic name as an argument, and returns an ARN for the topic by reference. For example:

```objectscript
 Set topicName = "quick-start-events"
 Set topicARN = ""
 Set tSC = client.CreateQueue(topicName, .topicARN)
```

As an alterative, you can create the topic with a method that is common to all messaging platforms: %External.Messaging.Client.CreateQueueOrTopic(). However, this generic method does not return the ARN for the new topic, which is required by the API methods for deleting a topic and for sending a message. To use the API to perform these tasks with a topic created using `CreateQueueOrTopic()`, you must obtain the ARN for the topic manually.

**Delete a Topic**

An application can delete an Amazon SNS topic by invoking the `DeleteTopic()` method of the client object, providing the ARN of the topic as an argument.

```objectscript
 Set tSC = client.DeleteTopic(topicARN)
```

As an alterative, you can delete the topic with a method that is common to all messaging platforms. See %External.Messaging.Client.DeleteQueueOrTopic() for details.

<a id="GMESSAGE_sns_close"></a>

### 5.4 Close Client

An InterSystems IRIS application that is done communicating with Amazon SNS should close the client with the `Close()` method. For example:

```objectscript
 Do:client'="" client.Close()
```

<a id="GMESSAGE_sqs"></a>

## 6 Using the Amazon SQS Messaging API

InterSystems provides an API you can use to produce and consume messages using the Amazon Simple Queue Service (SQS). Your code acts as a producer or consumer by [creating a client](#GMESSAGE_sqs_connect), then calling the client’s methods to perform actions like [sending](#GMESSAGE_sqs_producer) and [receiving](#GMESSAGE_sqs_consumer) messages. InterSystems IRIS also provides methods to create and delete Amazon SQS [queues](#GMESSAGE_sqs_queues).

The Amazon SQS API is based on the [common messaging classes](#GMESSAGE_apis) that are shared by other messaging platforms. This page describes platform-specific variations in the work flow which these common classes establish.

In addition to the API described here, InterSystems provides specialized classes that you can use to send messages to Amazon SQS and retrieve messages from Amazon SQS as part of an interoperability production.

<a id="GMESSAGE_sqs_connect"></a>

### 6.1 Connecting to Amazon SQS

To create a connection to Amazon SQS:

1. Create a settings object. To do this create an instance of `%External.Messaging.SQSSettings` and set its properties as follows:
  - `credentialsFile`, a string specifying the location of your Amazon Simple Storage Service (S3) credentials file.
  - `accessKey`, a string containing your Amazon S3 access key. If you have specified a `credentialsFile`, you do not need to set this property.
  - `secretKey`, a string containing your Amazon S3 secret key. If you have specified a `credentialsFile`, you do not need to set this property.
  - `sessionToken`, a string containing an Amazon S3 session token. If you have specified a `credentialsFile` which includes a session token, you do not need to set this property.
  - `region`, a string specifying an Amazon S3 region.

For example:

```objectscript
 Set settings = ##class(%External.Messaging.SQSSettings).%New()
 Set settings.credentialsFile = "~/.aws/credentials/cred.ini"
 Set settings.region = "us-east-1"
```

2. Create the *messaging client object*. To do this, call the `CreateClient()` method of the generic `%External.Messaging.Client` class, passing the settings object as the first argument. For example:

  ```objectscript
   Set client = ##class(%External.Messaging.Client).CreateClient(settings, .tSC)
   If $$$ISERR(tSC) {
         //handle error scenario
   }
  ```

  The method returns a status code by reference as the second argument. Your code should check the status before proceeding.

  Because the *settings* object is an instance of `%External.Messaging.SQSSettings`, the returned object (*client*) is an instance of `%External.Messaging.SQSClient`.

<a id="GMESSAGE_sqs_producer"></a>

### 6.2 Amazon SQS Producers

InterSystems IRIS can act as an Amazon SQS publisher by calling API methods to create messages and then send them. If the application needs to create the topics where messages will be sent, see [Working with Queues](#GMESSAGE_sqs_queues). The following flow uses the [client object](#GMESSAGE_sqs_connect) to interact with Amazon SQS as a publisher:

**Set Message Attributes (Optional)**

To attach custom metadata to your message using Amazon SQS message attributes, you must create an InterSystems IRIS %ListOfObjects [collection](GOBJ.md#GOBJ_propcoll) of SQS message attribute objects. The Amazon SQS message object you will create in the next section will accepts this list of attributes as an optional property. For each attribute you want to define:

1. Create a new instance of the `%External.Messaging.SQSMessageAttribute` object.
2. Set the properties of the message attribute object:
  - `key`, the message attribute key
  - `dataType`, the data type of the message attribute value (`"String"`, `"Number"`, or `"Binary"`)
  - `stringValue` or `binaryValue`, the message attribute value. Set the property appropriate to the data type you have specified.
3. Add each message attribute object to your [list](GOBJ.md#GOBJ_propcoll) of message attribute objects.

  Refer to the [Amazon SQS message metadata documentation](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-message-metadata.html#sqs-message-attributes) for more information about message attributes. The following example prepares a time stamp attribute:

  ```objectscript
   Set attrList = ##class(%ListOfObjects).%New()
   Set key = "timestamp"
   Set dataType = "String"
   Set value = $zdatetime($horolog)
   Set msgAttr1 = ##class(%External.Messaging.SQSMessageAttribute).%New()
   Set msgAttr1.key = key
   Set msgAttr1.dataType = dataType
   Set msg.stringValue = value
  ```

  ```objectscript
   Set tSC = attrList.Insert(msgAttr1)
  ```

**Create Message**

  To prepare a message to be sent, create a new instance of the `%External.Messaging.SQSMessage` object. Then, define properties for that message object. You must specify the name of the destination `queue` and the `body` of the message. If you have defined custom message attributes as described in the previous section, provide the list of message attribute objects as the `messageAttributes` property. For example:

  ```objectscript
   Set queue = "quick-start-events"
   Set body = "MyMessage"
   Set msg = ##class(%External.Messaging.SQSMessage).%New()
   Set msg.queue = queue
   Set msg.body = body
   Set msg.messageAttributes = attrList
  ```

**Send Message**

  After creating a message, you can send it to the topic by executing the `SendMessage()` method for the [Amazon SQS client object](#GMESSAGE_sqs_connect):

  ```objectscript
   set tSC = client.SendMessage(msg)
   if $$$ISERR(tSC) {
         //handle error scenario
   }
  ```

<a id="GMESSAGE_sqs_consumer"></a>

### 6.3 Amazon SQS Consumers

InterSystems IRIS can act as an Amazon SQS consumer by calling an API method to retrieve messages for a topic. The following flow uses the [client object](#GMESSAGE_sqs_connect) to interact with Amazon SQS as a consumer:

**Configure Settings for Message Retrieval (Optional)**

The Amazon SQS client can use the `ReceiveMessage()` method to act as an Amazon SQS consumer. This method allows you to specify settings for the message retrieval operation by providing a JSON-formatted string as an optional argument. To do so, create a new instance of the `%External.Messaging.SQSReceiveSettings` class and set properties as desired. The following properties are available:

- `maxNumberOfMessages`, an integer specifying the maximum number of messages to return
- `waitTimeSeconds`, an integer specifying the number of seconds before polling timeout
- `visibilityTimeout`, an integer specifying the number of seconds during which the messages returned by the method are effectively invisible to other consumers

  For example:

  ```objectscript
   Set rset = ##class(%External.Messaging.SQSReceiveSettings).%New()
   Set rset.waitTimeSeconds = 5
   Set rset.visibilityTimeout = 30
  ```

**Retrieve Messages**

  To retrieve messages, invoke the `ReceiveMessage()` method inherited by the [Amazon SQS client object](#GMESSAGE_sqs_connect). This method takes the name of a queue as an argument and returns messages as a %ListOfObjects by reference. If you have specified message retrieval settings as described in the preceding section, provide these settings as a third argument using the `ToJSON()` method. For example:

  ```objectscript
   #dim messages As %ListOfObjects
   Set tSC = client.ReceiveMessage(queue, .messages, rset.ToJSON())
  ```

**Delete Messages from the Queue**

  An Amazon SQS consumer is responsible for deleting messages from a queue as the consumer receives and processes them. To delete a message, invoke the `DeleteMessage()` method for the client object. `DeleteMessage()` requires you to provide the name of the queue as the first argument and the receipt handle for the message as the second argument. The receipt handle is stored in the `receiptHandle` property for each message object the `ReceiveMessage()` method returns.

  ```objectscript
   For i=1:1:messages.Size {
          Set msg = messages.GetAt(i)
          Write "Message: ", msg.ToJSON(), !
          Set tSC = client.DeleteMessage(queue, msg.receiptHandle)
   }
  ```

<a id="GMESSAGE_sqs_queues"></a>

### 6.4 Working with Queues

InterSystems IRIS provides an API that can be used to create and delete Amazon SQS queues.

**Specify Queue Settings (Optional)**

If you would like to specify settings for your queue, create an %External.Messaging.SQSQueueSettings object and set the properties of that object corresponding to your desired settings. For more information about the configuration options available, refer to the [Amazon SQS documentation](https://docs.aws.amazon.com/AWSJavaSDK/latest/javadoc/com/amazonaws/services/sqs/model/CreateQueueRequest.html).

For example, the following code creates a queue settings object which specifies a first-in-first-out queue and delays the delivery of all messages in the queue for five seconds:

```objectscript
 Set queueSet = ##class(%External.Messaging.SQSQueueSettings).%New()
 Set queueSet.FifoQueue = 1
 Set queueSet.DelaySeconds = 5
```

**Create a Queue**

To create a queue, invoke the `CreateQueue()` method of the [client object](#GMESSAGE_sqs_connect). `CreateQueue()` requires you to provide a queue name as an argument. If you have created a queue settings object for the queue (as described in the previous section), you may provide this object as an optional second argument.

```objectscript
 Set queue = "quick-start-events"
 Set tSC = client.CreateQueue(queue, queueSet)
```

As an alterative, you can create the queue with a method that is common to all messaging platforms. When using this alternative, you can provide the contents of your queue settings object as a JSON object using the `ToJSON()` method. See %External.Messaging.Client.CreateQueueOrTopic() for details.

**Delete a Queue**

An application can delete an Amazon SQS queue by invoking the `DeleteTopic()` method of the [client object](#GMESSAGE_sqs_connect). This method accepts the queue name as an argument.

```objectscript
 Set tSC = client.DeleteQueue(queue)
```

As an alterative, you can delete the queue with a method that is common to all messaging platforms. See %External.Messaging.Client.DeleteQueueOrTopic() for details.

<a id="GMESSAGE_sqs_close"></a>

### 6.5 Close Client

An InterSystems IRIS application that is done communicating with Amazon SQS should close the client with the `Close()` method. For example:

```objectscript
 Do:client'="" client.Close()
```
