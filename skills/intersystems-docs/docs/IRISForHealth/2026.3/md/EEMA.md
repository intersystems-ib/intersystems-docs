---
id: EEMA
title: Using Email Adapters in Productions
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 22
source_pdf: PDF/pdfs.zip!pdfs/pdfs/EEMA.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=EEMA"
generated_by: pdf2md.py 1.0.0
---

# Using Email Adapters in Productions

## Contents

- [1 Using the Email Inbound Adapter](#1-using-the-email-inbound-adapter)
  - [1.1 Overall Behavior](#EEMA_inbound_default_behavior)
  - [1.2 Creating a Business Service to Use the Email Inbound Adapter](#12-creating-a-business-service-to-use-the-email-inbound-adapter)
  - [1.3 Implementing the OnProcessInput() Method](#EEMA_onprocessinput_requirements)
  - [1.4 Adding and Configuring the Business Service](#EEMA_creating_bus_service_config)
    - [1.4.1 Authenticating to a POP3 Server](#EEMA_inbound_pop3_server)
    - [1.4.2 Specifying the Messages to Retrieve](#EEMA_inbound_msg_matching)
  - [1.5 See Also](#EEMA_inbound_seealso)
- [2 Using the Email Outbound Adapter](#2-using-the-email-outbound-adapter)
  - [2.1 Overall Behavior](#EEMA_outbound_default_behavior)
  - [2.2 Creating a Business Operation to Use the Adapter](#EEMA_creating_bus_operation)
  - [2.3 Creating Message Handler Methods](#EEMA_outbound_methods_creating)
    - [2.3.1 Available Methods](#EEMA_outbound_methods_creating_available_methods)
    - [2.3.2 Example](#EEMA_outbound_methods_creating_example)
  - [2.4 Adding and Configuring the Business Operation](#EEMA_creating_bus_operation_config)
    - [2.4.1 Specifying How to Authenticate to the SMTP Server](#EEMA_outbound_smtp_server)
    - [2.4.2 Specifying Additional Email Addresses](#EEMA_outbound_settings_other)
  - [2.5 See Also](#EEMA_outbound_seealso)
- [Email Adapter Settings](#EEMA_reference)
  - [Settings for the Email Inbound Adapter](#EEMA_settings_inbound)
  - [Settings for the Email Outbound Adapter](#EEMA_settings_outbound)

<a id="EEMA_inbound"></a>

## 1 Using the Email Inbound Adapter

This page describes the default behavior of the email inbound adapter (`EnsLib.EMail.InboundAdapter`) so that the production and receive email and describes how to use this adapter in your productions. You should be familiar with the requirements and limitations of the POP3 server with which you are working.

<a id="EEMA_inbound_default_behavior"></a>

### 1.1 Overall Behavior

First, it is useful to understand the details that you specify for the adapter. The `EnsLib.EMail.InboundAdapter` class provides runtime settings that you use to specify items like the following:

- The POP3 server to use and login details for the mailbox from which to read messages
- Matching criteria that indicate the messages of interest
- A polling interval, which controls how frequently the adapter checks for new input

In general, the inbound email adapter (`EnsLib.EMail.InboundAdapter`) periodically checks the mailbox, finds matches, sends the messages (as instances of `%Net.MailMessage`) to the associated business service, and deletes the messages from the email server. The business service, which you create and configure, uses these messages and communicates with the rest of the production. The following figure shows the overall flow:

> **Diagram:** Outside · Inside Production · Production · Email Inbound · Business Service · Adapter · ProcessInput() method: · Call Interval · 1. Perform internal · OnTask() method: · activities · email · %Net. · 2. Forward · 1. Look at messages · messages · MailMessage · %Net.MailMessage · on server · on POP3 · 2. If message meets · server · %Net.MailMessage · criteria, create · and send · OnProcessInput() method: · other parts · %Net.MailMessage · 1. Receive · of the · %Net.MailMessage · production · request · 2. Create and send · request message

More specifically:

1. The adapter regularly executes its `OnTask()` method, which connects to the POP3 server and logs on, using a specific username and password. The polling interval is determined by the `CallInterval` setting.
2. The adapter looks at all the messages in this mailbox and compares them against the match criteria.
3. When the adapter finds a message that meets the criteria, it does the following:
  a. The adapter creates an instance of the `%Net.MailMessage` class and puts the email data into it.
  b. The adapter calls the internal `ProcessInput()` method of the associated business service class, passing the `%Net.MailMessage` instance as input.
  c. The adapter deletes the mail message from the server.
4. The internal `ProcessInput()` method of the business service class executes. This method performs basic production tasks such as maintaining internal information as needed by all business services. You do not customize or override this method, which your business service class inherits.
5. The `ProcessInput()` method then calls your custom `OnProcessInput()` method, passing the `%Net.MailMessage` instance as input. The requirements for this method are described later in [Implementing the OnProcessInput() Method](#EEMA_onprocessinput_requirements).

The response message follows the same path, in reverse.

<a id="EEMA_creating_bus_service"></a>

### 1.2 Creating a Business Service to Use the Email Inbound Adapter

To use this adapter in your production, create a new business service class as described here. Later, [add it to your production and configure it](#EEMA_creating_bus_service_config). You must also create appropriate message classes, if none yet exist. See [Defining Messages](EGDV.md#EGDV_messages).

The following list describes the basic requirements of the business service class:

- Your business service class should extend `Ens.BusinessService`.
- In your class, the *ADAPTER* parameter should equal `EnsLib.EMail.InboundAdapter`.
- Your class should implement the `OnProcessInput()` method, as described in [Implementing the OnProcessInput() Method](#EEMA_onprocessinput_requirements).
- For other options and general information, see [Defining a Business Service Class](EGDV.md#EGDV_busservice_creating).

The following example shows the general structure that you need:

```objectscript
Class EEMA.EmailService Extends Ens.BusinessService
{
Parameter ADAPTER = "EnsLib.EMail.InboundAdapter";
Method OnProcessInput(pInput As %Net.MailMessage,
                      pOutput As %RegisteredObject) As %Status
{
   set tsc=$$$OK
   //your code here
   Quit tsc
}
}
```

<a id="EEMA_onprocessinput_requirements"></a>

### 1.3 Implementing the OnProcessInput() Method

Within your custom business service class, your `OnProcessInput()` method should have the following signature:

```objectscript
Method OnProcessInput(pInput As %Net.MailMessage,
                      pOutput As %RegisteredObject) As %Status
```

Here *pInput* is the email message object that the adapter will send to this business service; this is an instance of `%Net.MailMessage`. Also, *pOutput* is the generic output argument required in the method signature.

The `OnProcessInput()` method should do some or all of the following:

1. Examine the email message and decide how to use it. For more information, see Working with Received Email.
2. Create an instance of the request message, which will be the message that your business service sends.

  For information on creating message classes, see [Defining Messages](EGDV.md#EGDV_messages).

3. For the request message, set its properties as appropriate, using values in the email message.
4. Call a suitable method of the business service to send the request to some destination within the production. Specifically, call `SendRequestSync()`, `SendRequestAsync()`, or (less common) `SendDeferredResponse()`. For details, see [Sending Request Messages](EGDV.md#EGDV_busserv_sendmsg).

  Each of these methods returns a status (specifically, an instance of `%Status`).

5. Make sure that you set the output argument (`pOutput`). Typically you set this equal to the response message that you have received. This step is required.
6. Return an appropriate status. This step is required.

The following shows a simple example:

```objectscript
Method OnProcessInput(pInput As %Net.MailMessage,
pOutput As %RegisteredObject) As %Status
{
    //Check if mail message has multiple parts
    Set multi=pInput.IsMultiPart
    If multi
        {$$$TRACE("This message has multiple parts; not expected")
        Quit $$$ERROR($$$GeneralError,"Message has multiple parts")
        }
    //Check if mail message is binary
    Set bin=pInput.IsBinary
    If bin
        {$$$TRACE("This message is binary; not expected")
        Quit $$$ERROR($$$GeneralError,"Message is binary")
        }
    //Check if mail message is HTML
    Set html=pInput.IsHTML
    If html
        {$$$TRACE("This message is HTML not expected")
        Quit $$$ERROR($$$GeneralError,"Message is HTML")
        }
    //now safe to get text of message
    Set pReq=##class(EEMA.EmailContents).%New()
    Set pReq.MessageText=pInput.TextData
    Set tSc=..SendRequestSync("EEMA.EmailProcessor",pReq,.pResp)
    Set pOutput=pResp
    Quit tSc
}
```

For information on properties and methods of `%Net.MailMessage`, see Working with Received Email.

<a id="EEMA_creating_bus_service_config"></a>

### 1.4 Adding and Configuring the Business Service

To add your business service to a production, use the Management Portal to do the following:

1. Add an instance of your custom business service class to the production.
2. Enable the business service.
3. Configure the adapter to access a POP3 mail server and download messages. Specifically:
  - [Authenticate to a POP3 mail server](#EEMA_inbound_pop3_server)
  - [Specify criteria to determine which messages to download](#EEMA_inbound_msg_matching)
  - Use [Call Interv\al](#EEMA_CallInterval) to specify how often the adapter looks for email
4. Run the production.

<a id="EEMA_inbound_pop3_server"></a>

#### 1.4.1 Authenticating to a POP3 Server

Specify values for the following settings to indicate the POP3 server to log onto, as well as the security information to access a mailbox:

- [POP3 Server](#EEMA_POP3Server)
- [POP3 Port](#EEMA_POP3Port)
- [Credentials](#EEMA_Credentials)
- [SSL Configuration](#EEMA_SSLConfiguration)

<a id="EEMA_inbound_msg_matching"></a>

#### 1.4.2 Specifying the Messages to Retrieve

Specify values for the following settings to control which messages to retrieve. Only messages that match *all* the given criteria are used. The matching is case-sensitive.

- [Match From](#EEMA_MatchFrom)
- [Match To](#EEMA_MatchTo)
- [Match Subject](#EEMA_MatchSubject)

If you change these criteria, the adapter will examine and possibly process messages that did not match the criteria before.

<a id="EEMA_inbound_seealso"></a>

### 1.5 See Also

- Working with Received Email
- [Settings for the Email Inbound Adapter](#EEMA_settings_inbound)

<a id="EEMA_outbound"></a>

## 2 Using the Email Outbound Adapter

This page describes the behavior of the email outbound adapter (`EnsLib.EMail.OutboundAdapter`) and describes how to use this adapter in your productions.

<a id="EEMA_outbound_default_behavior"></a>

### 2.1 Overall Behavior

Within a production, an outbound adapter is associated with a business operation that you create and configure. The business operation receives a message from within the production, looks up the message type, and executes the appropriate method. This method usually executes methods of the associated adapter.

The email outbound adapter (`EnsLib.EMail.OutboundAdapter`) provides settings that you use to specify the following:

- The SMTP server to connect to and how to authenticate to it.
- The default address to send email from (the `From:` header).
- Recipients to add to any messages sent by the adapter, in addition to any hardcoded recipients.

It provides methods to do the following three actions:

- Add a recipient to the `To:` list.
- Add a recipient to the `Cc:` list.
- Send a message.

<a id="EEMA_creating_bus_operation"></a>

### 2.2 Creating a Business Operation to Use the Adapter

To create a business operation to use the `EnsLib.EMail.OutBoundAdapter`, you create a new business operation class. Later, [add it to your production and configure it](#EEMA_creating_bus_operation_config).

You must also create appropriate message classes, if none yet exist. See [Defining Messages](EGDV.md#EGDV_messages).

The following list describes the basic requirements of the business operation class:

- Your business operation class should extend `Ens.BusinessOperation`.
- In your class, the *ADAPTER* parameter should equal `EnsLib.EMail.OutboundAdapter`.
- In your class, the *INVOCATION* parameter should specify the invocation style you want to use, which must be one of the following.
  - **Queue** means the message is created within one background job and placed on a queue, at which time the original job is released. Later, when the message is processed, a different background job will be allocated for the task. This is the most common setting.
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
  Method Sample(pReq As RequestClass, Output pResp As ResponseClass) As %Status
  ```

  Here *Sample* is the name of the method, *RequestClass* is the name of a request message class, and *ResponseClass* is the name of a response message class. In general, these methods will refer to properties and methods of the `Adapter` property of your business operation.

- For other options and general information, see [Defining a Business Operation Class](EGDV.md#EGDV_busop_creating).

The following example shows the general structure that you need:

```objectscript
Class EEMA.NewOperation1 Extends Ens.BusinessOperation
{
Parameter ADAPTER = "EnsLib.EMail.OutboundAdapter";
Parameter INVOCATION = "Queue";
Method SampleCall(pRequest As Ens.Request,
                  Output pResponse As Ens.Response) As %Status
{
  Quit $$$ERROR($$$NotImplemented)
}
XData MessageMap
{
<MapItems>
  <MapItem MessageType="Ens.Request">
    <Method>SampleCall</Method>
  </MapItem>
</MapItems>
}
}
```

<a id="EEMA_outbound_methods_creating"></a>

### 2.3 Creating Message Handler Methods

When you create a business operation class for use with `EnsLib.EMail.OutboundAdapter`, typically your biggest task is writing message handlers for use with this adapter, that is, methods that receive production messages and then send email messages via an SMTP server.

Each message handler method should have the following signature:

```objectscript
Method Sample(pReq As RequestClass, Output pResp As ResponseClass) As %Status
```

Here *Sample* is the name of the method, *RequestClass* is the name of a request message class, and *ResponseClass* is the name of a response message class.

In general, the method should do the following:

1. Examine the inbound request message.
2. Create an email message to send; for information, see Creating Email Messages.
3. Optionally call the `AddRecipients()`, `AddCcRecipients()`, and `AddBccRecipients()`methods of the `Adapter` property of your business operation. These methods add email addresses to the `To:`, `Cc:`, and `Bcc:` headers when you send the email message. These methods are discussed after these steps.
4. Call the `SendMail()` method of the `Adapter` property of your business operation:

  ```objectscript
      Set tSc=..Adapter.SendMail(email,.pf)
  ```

  This method is discussed after these steps.

5. Examine the response.
6. Use information in the response to create a response message (an instance of `Ens.Response` or a subclass), which the method returns as output.

  For information on defining message classes, see [Defining Messages](EGDV.md#EGDV_messages).

7. Make sure that you set the output argument (`pOutput`). Typically you set this equal to the response message. This step is required.
8. Return an appropriate status. This step is required.

<a id="EEMA_outbound_methods_creating_available_methods"></a>

#### 2.3.1 Available Methods

The adapter provides the following methods:

**SendMail**

```objectscript
Method SendMail(pMailMessage As %Net.MailMessage,
                Output pFailedRecipients As %ListOfDataTypes) As %Status
```

Given an email message, this method sends the message by means of the configured SMTP server. It returns, as output, as list of failed recipients, if the SMTP server returns this information.

**AddRecipients**

```objectscript
Method AddRecipients(pMailMessage As %Net.MailMessage,
                     pRecipients As %String)
```

Given an email message, this method adds the listed email addresses to the `To:` header of the message.

**AddCcRecipients**

```objectscript
Method AddCcRecipients(pMailMessage As %Net.MailMessage,
                       pRecipients As %String)
```

Given an email message, this method adds the listed email addresses to the `Cc:` header of the message.

**AddBccRecipients**

```objectscript
Method AddBccRecipients(pMailMessage As %Net.MailMessage,
                       pRecipients As %String)
```

Given an email message, this method adds the listed email addresses to the `Bcc:` header of the message. When sending an email there must be at least one address in the `To:` or `Cc:` header.

**ContinueAfterBadSendSet**

```objectscript
Method ContinueAfterBadSendSet(%val As %Integer) as %Status
```

If %val is true, the adapter continues to send the message if one or more of the recipients have an invalid address. The default is true.

<a id="EEMA_outbound_methods_creating_example"></a>

#### 2.3.2 Example

A method might look like the following:

```objectscript
Method SendMultipartEmailMessage(pRequest As EEMA.MultipartEmailMsg,
Output pResponse As Ens.Response) As %Status
{
    Set part1=##class(%Net.MailMessage).%New()
    Do part1.TextData.Write(pRequest.Message1)
    Set part2=##class(%Net.MailMessage).%New()
    Do part2.TextData.Write(pRequest.Message2)
    Set part3=##class(%Net.MailMessage).%New()
    Do part3.TextData.Write(pRequest.Message3)
    Set email=##class(%Net.MailMessage).%New()
    Set email.Subject=pRequest.Subject
    Set email.IsMultiPart=1
    Do email.Parts.SetAt(part1,1)
    Do email.Parts.SetAt(part2,2)
    Do email.Parts.SetAt(part3,3)
    Set tSc=..Adapter.SendMail(email,.pf)
    Set pResponse=##class(EEMA.EmailFailedRecipients).%New()
    Set pResponse.FailedRecipients=pf
    if pf.Count()'=""
    {
        set count=pf.Count()
        for i=1:1:count
        {
            $$$TRACE("Failed recipient:"_pf.GetAt(i))
            }
        }
    Quit tSc
}
```

For information on creating email messages, see Creating Email Messages.

<a id="EEMA_creating_bus_operation_config"></a>

### 2.4 Adding and Configuring the Business Operation

To add your business operation to a production, use the Management Portal to do the following:

1. Add an instance of your custom business operation class to the production.
2. Enable the business operation.
3. [Specify an SMTP mail server and credentials needed to access it](#EEMA_outbound_smtp_server).
4. [Optionally specify additional addresses for the email messages](#EEMA_outbound_settings_other).
5. Run the production.

<a id="EEMA_outbound_smtp_server"></a>

#### 2.4.1 Specifying How to Authenticate to the SMTP Server

To specify the SMTP server to use and any associated login credentials, specify values for the following settings of `EnsLib.EMail.OutboundAdapter`:

- [SMTP Server](#EEMA_SMTPServer)
- [SMTP Port](#EEMA_SMTPPort)
- [Credentials](#EEMA_Credentials_outbound)
- [SSL Configuration](#EEMA_SSLConfiguration_outbound)

<a id="EEMA_outbound_settings_other"></a>

#### 2.4.2 Specifying Additional Email Addresses

You can use the following settings of `EnsLib.EMail.OutboundAdapter` to specify email addresses for email messages sent by this adapter:

- [Recipient](#EEMA_Recipient)
- [Cc](#EEMA_Cc)
- [From](#EEMA_From)

For any settings not listed here, see [Configuring Productions](ECONFIG.md).

<a id="EEMA_outbound_seealso"></a>

### 2.5 See Also

- Creating Email Messages
- [Settings for the Email Outbound Adapter](#EEMA_settings_outbound)

<a id="EEMA_reference"></a>

## Email Adapter Settings

This section provides reference information for settings for the email adapters.

<a id="EEMA_settings_inbound"></a>

### Settings for the Email Inbound Adapter

Provides reference information for settings of the email inbound adapter. You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) a business service that uses [this adapter](#EEMA_inbound) to your production.

**Summary**

The inbound email adapter has the following settings:

| Group | Settings |
| --- | --- |
| Basic Settings | POP3 Server, POP3 Port, Credentials, Call Interval |
| Connection<br>Settings | SSL Configuration, SSL Check Server Identity |
| OAuth2 | OAuth2 Authorization Properties, OAuth2 Authorization Workflow Role, OAuth2 Callback<br>Handler, OAuth2 Client Application Name, OAuth2 Grant Type, OAuth2 Scope |
| OAuth2 Grant<br>Specific | OAuth2 JWT Subject |
| Additional Settings | Match From, Match To, Match Subject |

The remaining settings are common to all business services. For information, see [Settings for All Business Services](ECONFIG.md#ECONFIG_settings_busserv).

<a id="EEMA_CallInterval"></a>

**Call Interval**

Number of seconds that the adapter will wait before checking again for new email, before checking for a shutdown signal from the production framework.

If the adapter finds input, it acquires the data and passes it to the business service. The business service processes the data, and then the adapter immediately begins waiting for new input. This cycle continues whenever the production is running and the business service is enabled and scheduled to be active.

The default `Call Interval` is 5 seconds. The minimum is 0.1 seconds.

<a id="EEMA_Credentials"></a><a id="EEMA_MatchFrom"></a>

**Credentials**

ID of the production credentials that contain the username and password of a valid mailbox on the given POP3 server. See [Defining Production Credentials](ECONFIG.md#ECONFIG_reusable_credentials).

<a id="EEMA_MatchSubject"></a>

**Match From**

A list of strings to look for in the `From:` field of incoming email messages, separated by semicolons (`;`). If this setting is null, the `From:` field is ignored when selecting messages to retrieve. For details, see [Specifying the Messages to Retrieve](#EEMA_inbound_msg_matching).

<a id="EEMA_MatchTo"></a>

**Match Subject**

A list of strings to look for in the `Subject:` field of email messages, separated by semicolons (`;`). If this setting is null, the `Subject:` field is ignored when selecting messages to retrieve. For details, see [Specifying the Messages to Retrieve](#EEMA_inbound_msg_matching).

**Match To**

A list of strings to look for in the `To:` field of email messages, separated by semicolons (`;`). If this setting is null, the `To:` field is ignored when selecting messages to retrieve. For details, see [Specifying the Messages to Retrieve](#EEMA_inbound_msg_matching).

<a id="EEMA_OAuth2_authorizationproperties"></a>

**OAuth2 Authorization Properties**

Extra properties in the grant flow authorization process.

Comma separated key value pairs such as `access_type=offline,prompt=consent`.

<a id="EEMA_OAuth2_authorizationworkflowrole"></a>

**OAuth2 Authorization Workflow Role**

The Workflow Role to which authorization requests will be sent depending on Grant Type flow. For more information on workflow roles, see [Workflow Roles and Users](EGWF.md#EGWF_overview_workflow_roles).

<a id="EEMA_OAuth2_callbackhandler"></a>

**OAuth2 Callback Handler**

If **OAuth2 Client Application Name** is specified, this class is used to handle obtaining the access token. The default is `Ens.Util.XOAuth2.Handler` which can be subclassed for access token retrieval customization.

<a id="EEMA_OAuth2_clientapplicationname"></a>

**OAuth2 Client Application Name**

The OAuth2 Client Configuration Application name to use. This is the client configuration created in InterSystems IRIS® OAuth 2.0 settings. If specified, sub classes can use this as an indication that OAuth 2.0 is to be used and the name is used in the Authorization and Access Token retrieval process.

<a id="EEMA_OAuth2_granttype"></a>

**OAuth2 Grant Type**

This is the grant type flow that the OAuth2 Callback Handler will follow. Ability to follow the grant flow type will depend on the OAuth2 Callback Handler implementation, as well as InterSystems IRIS® and the external OAuth2 server's support for the grant type flow.

<a id="EEMA_OAuth2_jwtsubject"></a>

**OAuth2 JWT Subject**

This is the JWT Subject when using the JWT Authorization Grant Type flow. For more information on JWTs, please see [Introduction to JSON Web Tokens](https://jwt.io/introduction).

<a id="EEMA_OAuth2_scope"></a><a id="EEMA_POP3Port"></a>

**OAuth2 Scope**

This specifies the scope included in the authorization request. If not specified, it uses the default scope specified in the OAuth2 Client Application Name.

<a id="EEMA_POP3Server"></a>

**POP3 Port**

TCP port on the POP3 email server to get mail from. The default value is 110.

<a id="EEMA_SSLConfiguration"></a>

**POP3 Server**

Address of the POP3 email server to get mail from.

**SSL Configuration**

The name of an existing TLS configuration to use to authenticate this connection. Choose a client TLS configuration, because the adapter initiates the communication.

To create and manage TLS configurations, use the Management Portal. See InterSystems TLS Guide. The first field on the **Edit SSL/TLS Configuration** page is **Configuration Name**. Use this string as the value for the **SSLConfig** setting.

<a id="EEMA_SSLCheckServerIdentity"></a>

**SSL Check Server Identity**

When connecting to a POP3 or SMTP server via TLS, the server name in the certificate must match the DNS name used to connect to the server. This match is based on the rules in section 3.1 of RFC 2818.

<a id="EEMA_settings_outbound"></a>

### Settings for the Email Outbound Adapter

Provides reference information for settings of the email outbound adapter. You can [configure](ECONFIG.md#ECONFIG_config_settings) these settings after you have [added](ECONFIG.md#ECONFIG_bushost) a business operation that uses [this adapter](#EEMA_outbound) to your production.

**Summary**

The outbound email adapter has the following settings:

| Group | Settings |
| --- | --- |
| Basic Settings | SMTP Server, SMTP Port, Credentials |
| Connection<br>Settings | SSL Configuration, SSL Check Server Identity |
| OAuth2 | OAuth2 Authorization Properties, OAuth2 Authorization Workflow Role, OAuth2 Callback<br>Handler, OAuth2 Client Application Name, OAuth2 Grant Type, OAuth2 Scope |
| OAuth2 Grant<br>Specific | OAuth2 JWT Subject |
| Additional Settings | Recipient, Cc, Bcc, From, ContinueIfInvalidRecipient |

The remaining settings are common to all business services. For information, see [Settings for All Business Services](ECONFIG.md#ECONFIG_settings_busserv).

<a id="EEMA_bcc"></a><a id="EEMA_Cc"></a>

**Bcc**

Specifies a comma-separated list of email addresses to *add* to the `Bcc:` list of each mail message sent.

<a id="EEMA_continue"></a>

**Cc**

Specifies a comma-separated list of email addresses to *add* to the `Cc:` list of each mail message sent.

<a id="EEMA_Credentials_outbound"></a>

**ContinueIfInvalidRecipient**

If selected, the adapter continues to send the message if one or more of the recipients have an invalid address.

<a id="EEMA_From"></a>

**Credentials**

The ID of the production credentials that can authorize a connection to the given server. See [Defining Production Credentials](ECONFIG.md#ECONFIG_reusable_credentials).

<a id="EEMA_OAuth2_authorizationproperties_outbound"></a>

**From**

The default `From:` address to put in mail messages. May be overridden by the business operation implementation code.

<a id="EEMA_OAuth2_authorizationworkflowrole_outbound"></a>

**OAuth2 Authorization Properties**

Extra properties in the grant flow authorization process.

Comma separated key value pairs such as `access_type=offline,prompt=consent`.

**OAuth2 Authorization Workflow Role**

The Workflow Role to which authorization requests will be sent depending on Grant Type flow. For more information on workflow roles, see [Workflow Roles and Users](EGWF.md#EGWF_overview_workflow_roles).

<a id="EEMA_OAuth2_callbackhandler_outbound"></a>

**OAuth2 Callback Handler**

If **OAuth2 Client Application Name** is specified, this class is used to handle obtaining the access token. The default is `Ens.Util.XOAuth2.Handler` which can be subclassed for access token retrieval customization.

<a id="EEMA_OAuth2_clientapplicationname_outbound"></a>

**OAuth2 Client Application Name**

OAuth2 Client Configuration Application name to use. This is the client configuration created in InterSystems IRIS® OAuth 2.0 settings. If specified, sub classes can use this as an indication that OAuth 2.0 is to be used and the name is used in the Authorization and Access Token retrieval process.

<a id="EEMA_OAuth2_granttype_outbound"></a>

**OAuth2 Grant Type**

This is the grant type flow that the OAuth2 Callback Handler will follow. Ability to follow the grant flow type will depend on the OAuth2 Callback Handler implementation, as well as InterSystems IRIS® and the external OAuth2 server's support for the grant type flow.

<a id="EEMA_OAuth2_jwtsubject_outbound"></a>

**OAuth2 JWT Subject**

This is the JWT Subject when using the JWT Authorization Grant Type flow. For more information on JWTs, please see [Introduction to JSON Web Tokens](https://jwt.io/introduction).

<a id="EEMA_OAuth2_scope_outbound"></a>

**OAuth2 Scope**

This specifies the scope included in the authorization request. If not specified, it uses the default scope specified in the OAuth2 Client Application Name.

<a id="EEMA_Recipient"></a><a id="EEMA_SMTPPort"></a>

**Recipient**

Specifies a comma-separated list of email addresses to *add* to the `To:` list of each mail message sent.

<a id="EEMA_SMTPServer"></a>

**SMTP Port**

The port on the SMTP server to send mail to. The default value is 25.

<a id="EEMA_SSLConfiguration_outbound"></a>

**SMTP Server**

The IP address of the SMTP server to send mail to. (Note: the timeouts for connecting and sending mail can be more than 10 minutes).

**SSL Configuration**

The name of an existing TLS configuration to use to authenticate this connection. Choose a client TLS configuration, because the adapter initiates the communication.

To create and manage TLS configurations, use the Management Portal. See InterSystems TLS Guide. The first field on the **Edit SSL/TLS Configuration** form is **Configuration Name**. Use this string as the value for the **SSLConfig** setting.

Generally, when you specify a value for this setting, outbound email opens a socket on default port 465 and uses SMTP over TLS. However, the **SSL Config** setting also supports the server interaction described in the RFC3207 standard. Specifically, you can enable the system to initiate the connection by opening a standard TCP socket and then switching to a TLS connection on the same port. The system achieves the switch by issuing the issue the `STARTTLS` command. To enable this special type of connection, you include an asterisk at the end of the **SSL Config** value, for example, `MySSLItem*`. The default SMTP port in this case is 25.

For further information, see the description of the *SSLConfig* property in the Class Reference entry for `EnsLib.EMail.OutboundAdapter`.

<a id="EEMA_SSLCheckServerIdentity_outbound"></a>

**SSL Check Server Identity**

When connecting to a POP3 or SMTP server via TLS, the server name in the certificate must match the DNS name used to connect to the server. This match is based on the rules in section 3.1 of RFC 2818.
