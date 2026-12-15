---
id: BAIHUB
title: InterSystems IRIS AI Hub
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 100
source_pdf: PDF/pdfs.zip!pdfs/pdfs/BAIHUB.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=BAIHUB"
generated_by: pdf2md.py 1.0.0
---

# InterSystems IRIS AI Hub

## Contents

- [1 InterSystems IRIS AI Hub Overview](#1-intersystems-iris-ai-hub-overview)
- [2 InterSystems IRIS AI Hub ObjectScript SDK](#2-intersystems-iris-ai-hub-objectscript-sdk)
  - [2.1 SDK Overview](#BAIHUB_sdkoverview)
  - [2.2 Quickstart](#BAIHUB_quickstart)
    - [2.2.1 Declarative Configurations with Config Store](#BAIHUB_config_store_overview)
    - [2.2.2 Chat Types](#BAIHUB_sdkoverview_chat)
  - [2.3 Providers](#BAIHUB_providers)
    - [2.3.1 OpenAI](#BAIHUB_providers_openai)
    - [2.3.2 Anthropic](#BAIHUB_providers_anthropic)
    - [2.3.3 Google Gemini](#BAIHUB_providers_googlegemini)
    - [2.3.4 Google Vertex](#BAIHUB_providers_googlevertex)
    - [2.3.5 Amazon Bedrock](#BAIHUB_providers_amazon)
    - [2.3.6 Meta Llama](#BAIHUB_providers_metallama)
    - [2.3.7 xAI](#BAIHUB_providers_xai)
    - [2.3.8 NVIDIA NIM](#BAIHUB_providers_nvidianim)
    - [2.3.9 DeepSeek](#BAIHUB_providers_deepseek)
    - [2.3.10 Kimi (Moonshot AI)](#BAIHUB_providers_kimi)
    - [2.3.11 OpenRouter](#BAIHUB_providers_openrouter)
    - [2.3.12 Configuring HTTP and TLS Settings](#BAIHUB_providers_tls)
  - [2.4 Model Information and Capabilities](#BAIHUB_models)
  - [2.5 Agents](#BAIHUB_agents)
    - [2.5.1 Agent Properties](#BAIHUB_agent_properties)
    - [2.5.2 Sessions](#BAIHUB_agent_sessions)
    - [2.5.3 Sending Multi-Modal Content to Agents](#BAIHUB_agent_multimodal)
  - [2.6 AI Asset Catalog](#BAIHUB_catalog)
  - [2.7 Tools](#BAIHUB_tools)
    - [2.7.1 Tool Descriptions](#BAIHUB_tools_descriptions)
    - [2.7.2 Toolsets](#BAIHUB_tools_toolsets)
    - [2.7.3 Tool URIs](#BAIHUB_tools_uris)
    - [2.7.4 Reusing Existing Classes and Methods as Tools](#BAIHUB_tools_wrapping)
    - [2.7.5 Stateful Tools](#BAIHUB_tools_stateful)
    - [2.7.6 SQL Tools](#BAIHUB_tools_sql)
    - [2.7.7 Smart Discovery*](#BAIHUB_tools_rag)
    - [2.7.8 Tool Parameter Types](#BAIHUB_tools_parameters)
    - [2.7.9 Tool Class Parameters](#BAIHUB_tools_classproperties)
    - [2.7.10 Custom Codec Hooks*](#BAIHUB_tools_codec)
  - [2.8 Policies*](#BAIHUB_policies)
    - [2.8.1 Predefined Policies](#BAIHUB_policies_predefined)
    - [2.8.2 Authorization Policies](#BAIHUB_policies_authorization)
    - [2.8.3 Audit Policies](#BAIHUB_policies_audit)
    - [2.8.4 Discovery Policies](#BAIHUB_policies_discovery)
    - [2.8.5 Example Policies](#BAIHUB_policies_examples)
    - [2.8.6 Policy Composition](#BAIHUB_agents_policies_composition)
  - [2.9 Auditing](#BAIHUB_auditing)
  - [2.10 Skills*](#BAIHUB_skills)
    - [2.10.1 Markdown Skills](#BAIHUB_skills_md)
    - [2.10.2 Adding Skills Mid-Conversation](#BAIHUB_skills_conversation)
  - [2.11 Sub-Agents*](#BAIHUB_subagents)
  - [2.12 Placeholders](#BAIHUB_placeholders)
- [3 MCP Server](#3-mcp-server)
  - [3.1 Quickstart - Local MCP (stdio)](#BAIHUB_mcp_quickstart)
    - [3.1.1 Configuring Remote MCP (HTTP)](#BAIHUB_mcp_quickstart_remote)
    - [3.1.2 MCP Editor*](#BAIHUB_mcp_quickstart_mcpeditor)
  - [3.2 Configuring iris-mcp-server](#BAIHUB_mcp_config)
    - [3.2.1 Credential Fields](#BAIHUB_mcp_config_creds)
    - [3.2.2 Configuration File Reference](#BAIHUB_mcp_config_example)
    - [3.2.3 Multiple Listeners](#BAIHUB_mcp_config_listeners)
    - [3.2.4 Forwarding Extra Client Headers](#BAIHUB_mcp_config_forwardheaders)
  - [3.3 Transport Modes](#BAIHUB_transport)
    - [3.3.1 stdio](#BAIHUB_transport_stdio)
    - [3.3.2 http](#BAIHUB_transport_http)
    - [3.3.3 https](#BAIHUB_transport_https)
    - [3.3.4 Allowed Hosts and Networks](#BAIHUB_transport_allowedhosts)
  - [3.4 Connection Pools](#BAIHUB_connectionpool)
    - [3.4.1 Session Lifetime](#BAIHUB_connectionpool_sessionlifetime)
    - [3.4.2 Listener Resource Limits](#BAIHUB_connectionpool_listenerlimits)
  - [3.5 Authentication](#BAIHUB_authentication)
    - [3.5.1 Superserver Authentication (Layer 1)](#BAIHUB_authentication_superserver)
    - [3.5.2 MCP Client Authentication to an MCP Server Endpoint (Layer 2)](#BAIHUB_authentication_endpoint)
  - [3.6 Using TLS*](#BAIHUB_tls)
    - [3.6.1 Superserver-Side TLS](#BAIHUB_tls_superserver)
    - [3.6.2 MCP-Side TLS](#BAIHUB_tls_mcpside)
  - [3.7 Tool Discovery](#BAIHUB_discovery)
    - [3.7.1 Tool Refresh](#BAIHUB_discovery_refresh)
    - [3.7.2 Tool Name Prefixing](#BAIHUB_discovery_nameprefixing)
    - [3.7.3 Reconnection](#BAIHUB_discovery_reconnection)
  - [3.8 Monitoring and Telemetry](#BAIHUB_monitoring)
    - [3.8.1 Real-Time Monitoring](#BAIHUB_monitoring_realtime)
    - [3.8.2 Logging](#BAIHUB_monitoring_logging)
    - [3.8.3 OpenTelemetry Tracing](#BAIHUB_monitoring_opentelemetry)
  - [3.9 Troubleshooting](#BAIHUB_troubleshooting)
    - [3.9.1 The iris_status Diagnostic Tool](#BAIHUB_troubleshooting_irisstatus)
    - [3.9.2 Connection Failures](#BAIHUB_troubleshooting_connection)
    - [3.9.3 Authentication Failures (401 and 403)](#BAIHUB_troubleshooting_auth)
    - [3.9.4 Connected, But Tools Do Not Appear](#BAIHUB_troubleshooting_notools)
    - [3.9.5 Verifying Tool Discovery](#BAIHUB_troubleshooting_discovery)
    - [3.9.6 Particular Tool Not Shown](#BAIHUB_troubleshooting_notoollist)

<a id="BAIHUB_overview"></a>

## 1 InterSystems IRIS AI Hub Overview

The InterSystems IRIS AI Hub lets you develop agentic applications with Large Language Models (LLMs).

> [!NOTE]
> In the InterSystems IRIS 2026.3 release, AI Hub functionality is only available from an [AI Hub-enabled kit](https://downloads.intersystems.com/) or container image. You can upgrade from a standard InterSystems IRIS installation to a kit with InterSystems IRIS AI Hub as normal for [Continuous Delivery releases](PAGE.md#PAGE_rel_streams_cdrestrict), but you cannot "downgrade" to a regular, non-AI Hub InterSystems IRIS installation afterwards.

InterSystems IRIS installations with AI Hub cannot be "downgraded" back to a standard, non-AI Hub InterSystems IRIS installation.

- [ObjectScript SDK](#BAIHUB_sdk) — Used to create tools and agents with your preferred LLM provider.
- [**iris-mcp-server**](#BAIHUB_mcp) — A binary included with your InterSystems IRIS installation. You can use this to expose tools defined in InterSystems IRIS (using the ObjectScript SDK) to any client that implements the Model Context Protocol, such as Claude Desktop.

For additional examples, see the [Samples-AIHub](https://github.com/intersystems/Samples-AIHub) repository.

<a id="BAIHUB_sdk"></a>

## 2 InterSystems IRIS AI Hub ObjectScript SDK

InterSystems IRIS AI Hub includes an ObjectScript SDK that lets you connect your InterSystems IRIS instance to your AI provider's LLMs. You can then equip these models with tools (ObjectScript methods) and let them interact with your system in a dynamic, controlled way; tool calls are carefully controlled and audited by user-defined policies, giving strict safety guarantees about how and in what context LLMs are allowed to reach out into the outside world.

For additional examples, see the [Samples-AIHub](https://github.com/intersystems/Samples-AIHub) repository.

> [!NOTE]
> In the InterSystems IRIS 2026.3 release, AI Hub functionality is only available from an [AI Hub-enabled kit](https://downloads.intersystems.com/) or container image. You can upgrade from a standard InterSystems IRIS installation to a kit with InterSystems IRIS AI Hub as normal for [Continuous Delivery releases](PAGE.md#PAGE_rel_streams_cdrestrict), but you cannot "downgrade" to a regular, non-AI Hub InterSystems IRIS installation afterwards.

Features marked with `*` (asterisk) are experimental and their APIs may change in a future release.

<a id="BAIHUB_sdkoverview"></a>

### 2.1 SDK Overview

At a high level, developing agentic applications with the ObjectScript SDK involves the following workflow. To follow along, refer to the [Quickstart](#BAIHUB_quickstart):

1. Create a connection to an LLM provider (e.g. Anthropic) and instantiate one of its models (e.g. Sonnet 4.5) as an agent in your system. This creates a chat bot.
2. To let your agent interact with your system, give it a tool. A tool in this context can be any ObjectScript method. For example, if you want your agent to summarize documents, you can give it a method that reads a file; your agent will call the tool automatically.

You can extend this basic workflow by restricting or modifying tool calls ([authorization policies](#BAIHUB_policies_authorization)), logging tool execution ([audit policies](#BAIHUB_policies_audit)), delegating parts of a task to other agents ([sub-agents](#BAIHUB_subagents)), and even creating tools at run-time ([discovery policies](#BAIHUB_policies_discovery)).

As a best practice, you should use the Config Store to [declaratively configure providers and agents](#BAIHUB_config_store_overview) and manage secrets (such as API keys) for your providers and agents.

<a id="BAIHUB_quickstart"></a>

### 2.2 Quickstart

Create an `%AI.Provider` using the configuration options required by your LLM provider. These requirements vary between providers; providers like OpenAI and Anthropic only require an API key, while Amazon Bedrock and Google Vertex use cloud credentials, which you can either specify in the configuration or let the provider read from the standard AWS or Google Cloud credential sources, such as environment variables. For details on each provider's requirements and examples on how to configure them, see [Providers](#BAIHUB_providers).

For demonstration purposes, this example uses OpenAI, which only requires an API key.

> [!NOTE]
> This example is for demonstration purposes only. In production, you should configure providers and agents [declaratively](#BAIHUB_config_store_overview).

```objectscript
 Set key = "sk-..."
 Set provider = ##class(%AI.Provider).Create("openai", {"api_key" : (key)})
```

You can then use the provider to create an `%AI.Agent` and then change settings like its model, prompt, and temperature, [among others](#BAIHUB_agent_properties):

```objectscript
 Set agent = ##class(%AI.Agent).%New(provider)
 Set agent.SystemPrompt = "You are a helpful assistant. Answer concisely."
```

To interact with the agent, create a chat session and ask it a question:

```objectscript
 Set session = agent.CreateSession()
 Set response = agent.Chat(session, "Is zero considered an even number?")
 Do ##class(%AI.System).RenderMarkdown(response.Content)
Yes. Zero is considered an even number because it is divisible by 2 with no remainder.
```

To create a tool, create a subclass of `%AI.Tool`. This example tool returns the InterSystems IRIS server time:

```objectscript
Class Sample.GetServerTime Extends %AI.Tool
{
/// Get the current server time.
ClassMethod GetServerTime() As %String
{
    Return $ZTIME($PIECE($HOROLOG,",",2),1)
}
}
```

Verify that you're in the same namespace in which your tool is defined and register the tool with your agent using `%AI.Agent.UseToolSet`:

```text
$$$ThrowOnError(agent.UseToolSet("Sample.GetServerTime"))
Set response = agent.Chat(session, "What time is it?")
Do ##class(%AI.System).RenderMarkdown(response.Content)
The current server time is 17:30:14.
```

Tools are useful, but you usually want to bundle them together and restrict and monitor their use; `%AI.ToolSet` allows you to do this. You can think of toolsets as compositions of tools, other toolsets, and policies. This example demonstrates how to compose a tool into a toolset and how to attach [policies](#BAIHUB_policies) to it:

- Includes the previously defined `Sample.GetServerTime` tool in the toolset definition.
- Policies attached:
  - `%AI.Policy.ConsoleAuth` — Requests user approval from the console before calling a tool.
  - `%AI.Policy.ConsoleAudit` — Outputs information about the tool call to the console.

```objectscript
Class Sample.AuthToolSet Extends %AI.ToolSet
{
XData Definition [ MimeType = application/xml ]
{
<ToolSet Name="AuthToolSet">
    <Description>General utilities</Description>
```

```xml
    <!-- Include separately defined %AI.Tool classes -->
    <Include Class="Sample.GetServerTime" />
    <Policies>
        <!-- Prompt user for approval in console for each tool call -->
        <Authorization Class="%AI.Policy.ConsoleAuth"/>
        <!-- Print tool call in console -->
        <Audit Class="%AI.Policy.ConsoleAudit"/>
    </Policies>
</ToolSet>
}
}
```

The agent now asks for permission and writes the tool call, its result, and the duration of the call into the console:

```objectscript
$$$ThrowOnError(agent.UseToolSet("Sample.AuthToolSet"))
Set response = agent.Chat(session, "What time is it?")
  Authorization Request
  Tool:      GetServerTime
  Arguments: {}
      Allow execution? (Y/n/A) y
  OK GetServerTime   "17:35:21" [0ms]
Do ##class(%AI.System).RenderMarkdown(response.Content)
It's 17:35:21.
```

The [Samples-AIHub](https://github.com/intersystems/Samples-AIHub/blob/main/objectscript/cls/Sample/AI/Examples/BasicUsage.cls) repository contains some examples that demonstrate how to perform basic Q&A with various providers.

<a id="BAIHUB_config_store_overview"></a>

#### 2.2.1 Declarative Configurations with Config Store

To keep things simple, the [Quickstart example](#BAIHUB_quickstart) configured a simple provider with an API Key and did very little customization of the agent, but this is not the typical workflow; as a best practice, you should configure these things declaratively with the Config Store.

The Config Store is an audited, centrally-managed configuration-as-code mechanism that lets you declaratively configure your providers and agents (among other things) and validate them against a schema, which determines the required fields, types, and so on. The Config Store also integrates with the secure wallet for managing your secrets, such as API keys.

The following example securely stores an API key in the secure wallet and then recreates the Quickstart example's provider and agent declaratively.

> [!NOTE]
> To create a Configuration, you must have the `%Admin_ConfigStore:U` permission.

1. Create a secure wallet collection `AIHubCredentials`. The `CollUseResource` and `CollEditResource` are used to determine who has read and write access to the secrets stored in the collection:

  ```objectscript
   Write ##class(Security.Resources).Create("CollUseResource")
   Write ##class(Security.Resources).Create("CollEditResource")
   Write ##class(%Wallet.Collection).Create("AIHubCredentials", {"UseResource" : "CollUseResource",
   "EditResource" : "CollEditResource"})
  ```

2. Add your OpenAI API key to the `AIHubCredentials` collection:

  ```objectscript
  Set secret = {"Usage": "CUSTOM", "Secret": {"key": "sk-..."}}
  $$$ThrowOnError(##class(%Wallet.KeyValue).Create("AIHubCredentials.APIKey", secret))
  ```

3. Create a `%DynamicObject` containing the configuration information for the provider.

  ```objectscript
  Set details = { "model_provider": "openai", "model": "gpt-4o-mini", "api_key":
  "secret://AIHubCredentials.APIKey#key" }
  ```

4. Create the configuration `AI.LLM.SampleProviderConfig` and the resources that should protect it from reads and writes:

  ```objectscript
   // Create read and write resources
   Do ##class(Security.Resources).Create("ConfigReadResource")
   Do ##class(Security.Resources).Create("ConfigEditResource")
   Set $NAMESPACE = "USER"
   // Create the configuration SampleProviderConfig
   Set sc = ##class(%ConfigStore.Configuration).Create("AI", "LLM", "", "SampleProviderConfig",
  details, "OpenAI Configuration", "A configuration for OpenAI with gpt-4o-mini", "ConfigReadResource",
   "ConfigEditResource", 1, 1)
  ```

  `SampleProviderConfig` is the logical name of the configuration, while `AI.LLM` is the descriptor it validates against. InterSystems IRIS includes the predefined `%AI.ConfigStore.LLMDescriptor` for validating its providers, but you can also define your own descriptors to perform more specific validations.

> [!NOTE]
> On new installations, you might get the following error:

  ```objectscript
  Do $System.Status.DisplayError(sc)
  ERROR #26432: Configuration validation failed for 'AI.LLM.SampleProviderConfig':
  Validation exception: ERROR #26414: No descriptor found for AI.LLM
  ```

  To fix this, refresh the descriptor registry and then attempt to create the configuration again:

  ```objectscript
  Do ##class(%ConfigStore.DescriptorManager).RebuildRegistry()
  ```

5. Use the configuration to create a declarative agent, which is just a subclass of `%AI.Agent` with statically declared parameters. For the Config Store, this means setting the `PROVIDERCONFIG` parameter with a [placeholder](#BAIHUB_placeholders). The `INSTRUCTIONS` provide the agent with an initial prompt and the `TOOLSETS` parameter gives the agent access to the specified tools (`Sample.GetServerTime` was previously defined in the [Quickstart example](#BAIHUB_quickstart)):

  ```objectscript
  Class Sample.ConfigStoreAgent Extends %AI.Agent
  {
    // PROVIDERCONFIG retrieves and uses the values in AI.LLM.SampleProviderConfig
    Parameter PROVIDERCONFIG = "@{config:AI.LLM.SampleProviderConfig}";
    // Comma-delimited string of %AI.Tool or %AI.ToolSet names,
    // for example: "My.Tool,My.OtherTool,My.ToolSet"
    Parameter TOOLSETS = "Sample.GetServerTime";
    /// System prompt in Markdown
    XData INSTRUCTIONS [ MimeType = text/markdown ]
    {
  # Timekeeper Assistant
  You are a helpful assistant that knows the server time of the InterSystems IRIS instance.
  ## Available Tools
  - GetServerTime - Retrieves the current server time.
    }
  }
  ```

6. You can then instantiate and initialize the agent. Note that initialization was not required for non-declarative agents (like in the Quickstart guide):

  ```objectscript
  Set agent = ##class(Sample.ConfigStoreAgent).%New()
  $$$ThrowOnError(agent.%Init())
  ```

  You can then interact with it like you would any other `%AI.Agent` instance:

  ```objectscript
  Set session = agent.CreateSession()
  Set response = agent.Chat(session, "What time is it?")
  Do ##class(%AI.System).RenderMarkdown(response.Content)
  The current server time is 12:07:41
  ```

<a id="BAIHUB_sdkoverview_chat"></a>

#### 2.2.2 Chat Types

AI Hub has two main chat types:

- Blocking chat (`%AI.Agent.Chat`) — Used when you have client code that consumes the result returned by the agent or when the answer must be delivered in full to the caller, such as a REST endpoint's response.
- Streaming chat (`%AI.Agent.StreamChat`) — Used in cases where the answer should be delivered piece-by-piece, like in chat applications, server-sent events, or WebSockets. This can also be useful in cases where you expect the answer to be especially long and it's important that the first parts of an answer are delivered to the client before the full answer is ready.

Both methods take an optional callback object as their third argument, which lets your code handle the response as it is generated. The callback must be an instance or subclass of `%AI.Shell.StreamRenderer`. The callback object uses the following methods:

- **OnChunk(chunk)** — Called for each piece of text as it arrives.
- **OnMessage(content)** — Called once for each turn, including turns in which the model calls a tool.
- `OnBegin()`, `OnFeedback()`, and `OnEnd()` — Called when the call starts, periodically while the agent waits for the model, and when the call ends.

To handle the streamed text yourself, create a subclass of `%AI.Shell.StreamRenderer` and override **OnChunk**. For example, the following callback writes each piece of the response as it arrives and also keeps the full text:

```objectscript
Class MyApp.StreamCallback Extends %AI.Shell.StreamRenderer
{
Property Text As %String(MAXLEN = "");
/// Write each piece of the response and keep the full text.
Method OnChunk(chunk As %String)
{
    Write chunk
    Set ..Text = ..Text _ chunk
}
}
```

```objectscript
Set callback = ##class(MyApp.StreamCallback).%New()
Set response = agent.StreamChat(session, "Name three primary colors, one per line.", callback)
```

Overriding **OnChunk** replaces the default rendering. To render the response as Markdown in the terminal instead, pass an instance of `%AI.Shell.StreamRenderer` itself and call its **Flush** method after **StreamChat** returns. The renderer writes each line when it receives the newline that ends it, so without **Flush**, the last line of the response (or all of a one-line response) is never written:

```objectscript
Set renderer = ##class(%AI.Shell.StreamRenderer).%New()
Set response = agent.StreamChat(session, "What is InterSystems IRIS?", renderer)
Do renderer.Flush()
```

Examples of these chat types are included in the [`FileSystemAgent`](https://github.com/intersystems/Samples-AIHub/blob/main/objectscript/cls/Sample/AI/Agent/FileSystemAgent.cls) sample class.

<a id="BAIHUB_providers"></a>

### 2.3 Providers

An instance of `%AI.Provider` represents a connection to an LLM provider. The ObjectScript SDK currently supports the following providers; support for providers whose names are marked with an asterisk (*) is experimental:

- OpenAI
- Anthropic
- Google Gemini
- Amazon Bedrock
- Google Vertex*
- Meta Llama*
- NVIDIA NIM*
- xAI*
- DeepSeek*
- Kimi (Moonshot AI)*
- OpenRouter*

You can also connect to other services that implement the OpenAI API, such as a local Ollama server, with the [OpenAI provider](#BAIHUB_providers_openai).

> [!NOTE]
> This list is unrelated to the MCP clients supported by [AI Hub](#BAIHUB_mcp) ; any client that supports the Model Context Protocol is compatible with **iris-mcp-server**.

To create a `%AI.Provider` instance, you need to specify the provider's identifier and the relevant configuration options (for example, an API key), which varies by provider. The following sections list the provider identifier for and configuration options required by each provider and an example of how to configure them.

`%AI.Provider.Create` does not read configuration options from environment variables on its own. To pass the value of an environment variable as a configuration option, use an [environment variable placeholder](#BAIHUB_placeholders). If the environment variable is not set, **Create** throws an error:

```objectscript
Set provider = ##class(%AI.Provider).Create("gemini", {
    "api_key": "@{env:GOOGLE_API_KEY}"
})
```

The exceptions are [Amazon Bedrock](#BAIHUB_providers_amazon) and [Google Vertex](#BAIHUB_providers_googlevertex): if you omit their credentials from the configuration, they fall back to the standard AWS and Google Cloud credential sources, including environment variables. For details, see the section for each provider.

To create a new instance, provide the following:

- `id` — String, the provider ID.
- `config` — A `%DynamicObject`, a set of key-value pairs that represent the configuration options for the specified provider and (optionally) TLS. This typically includes at least an API key, but can also include other things such as a base URL if your API endpoint differs from the default (usually from self-hosting) or if the provider does not have a default endpoint.

```objectscript
Set provider = ##class(%AI.Provider).Create(id, config)
```

**Create** checks the configuration options themselves and throws an error if an option is missing, misspelled, or invalid. It does not contact the provider, so it does not check whether your credentials are valid or whether the endpoint is reachable. To check those, make a request to the provider, for example with `%AI.Provider.ListModels`:

```objectscript
Try {
    Set provider = ##class(%AI.Provider).Create("openai", {"api_key": "@{env:OPENAI_API_KEY}"})
    Set models = provider.ListModels()
    Write "Connected; ", models.%Size(), " models available", !
} Catch ex {
    Write "Provider error: ", ex.DisplayString(), !
}
```

<a id="BAIHUB_providers_openai"></a>

#### 2.3.1 OpenAI

- Provider ID: `"openai"`, or its alias `"openai-responses"`, which uses the Responses API regardless of the endpoint
- Configuration options:
  - `api_key` — The API Key. This option is required. If the endpoint does not require a key, specify an empty string.
  - `base_url` (optional) — The API base URL; set this if you self-host or use another service that implements the OpenAI API (default: `https://api.openai.com/v1/`).
  - `api` (optional) — The OpenAI API to use: `"responses"` for the Responses API or `"chat"` for the Chat Completions API. The default is `"responses"` for `api.openai.com` and its regional hosts, and `"chat"` for every other endpoint, such as a gateway or a local server.

> [!NOTE]
> If you want to [send audio](#BAIHUB_agent_multimodal), use the Chat Completions API. Function tools for GPT-6.x models require the Responses API. For other differences, see [Responses API Behavior](#BAIHUB_providers_openai_responses).

  - `org_id` (optional) — Organization ID. This value is sent as the `OpenAI-Organization` header.
  - `http_config` (optional) — A JSON object containing HTTP client settings, such as timeouts, a proxy, and TLS certificates. For details, see [Configuring HTTP and TLS Settings](#BAIHUB_providers_tls)
  - `extra_config` (optional) — A JSON object with an arbitrary set of keys. These keys are added to all requests to the provider and can be used to support vendor-specific configuration options.

```objectscript
Set provider = ##class(%AI.Provider).Create("openai", {
    "api_key": "..."
})
```

To connect to another service that implements the OpenAI API, specify its `base_url`. For example, to connect to a local Ollama server, which does not require an API key:

```objectscript
Set provider = ##class(%AI.Provider).Create("openai", {
    "api_key": "",
    "base_url": "http://localhost:11434/v1"
})
```

<a id="BAIHUB_providers_openai_responses"></a>

**2.3.1.1 Responses API Behavior**

When the OpenAI provider uses the Responses API, it differs from the Chat Completions API as follows:

- Function tools for GPT-6.x models work only with the Responses API. With the Chat Completions API, those calls fail with an `UnsupportedOption` error.
- Requests that contain [audio](#BAIHUB_agent_multimodal) are refused before they are sent. To send audio, specify `"api": "chat"`.
- For `max_tokens`, a value below 16 is raised to 16 and includes the warning `max_output_tokens_raised`, and a value of `0` causes an `InvalidOption` error; reasoning models spend part of this limit on hidden reasoning, so a very small limit can produce an empty answer.
- The `stop`, `presence_penalty`, and `frequency_penalty` settings are not sent, and the response includes a warning saying so.
- If the model refuses a `temperature` or `top_p` value, the provider drops the setting, retries the request, and does not send that setting to that model again. The response includes an `option_refused_by_model` warning. (The Chat Completions API also drops a refused setting, but only logs it.)
- With gpt-5.4, answers about an image are less accurate when the question comes before the image in a message. With that model, put images before the question, or specify `"api": "chat"`. Other models, including gpt-5.5 and the GPT-6.x models, are not affected.

<a id="BAIHUB_providers_anthropic"></a>

#### 2.3.2 Anthropic

- Provider ID: `"anthropic"`
- Configuration options:
  - `api_key` — The API Key.
  - `base_url` (optional) — The API base URL; set this if you self-host (default: `https://api.anthropic.com/v1/`).
  - `version` (optional) — The Anthropic API version.
  - `http_config` (optional) — A JSON object containing HTTP client settings, such as timeouts, a proxy, and TLS certificates. For details, see [Configuring HTTP and TLS Settings](#BAIHUB_providers_tls)
  - `extra_config` (optional) — A JSON object with an arbitrary set of keys. These keys are added to all requests to the provider and can be used to support vendor-specific configuration options.

```objectscript
Set provider = ##class(%AI.Provider).Create("anthropic", {
    "api_key": "..."
})
```

<a id="BAIHUB_providers_googlegemini"></a>

#### 2.3.3 Google Gemini

- Provider ID: `"gemini"`
- Configuration options:
  - `api_key` — The API Key.
  - `http_config` (optional) — A JSON object containing HTTP client settings, such as timeouts, a proxy, and TLS certificates. For details, see [Configuring HTTP and TLS Settings](#BAIHUB_providers_tls)
  - `extra_config` (optional) — A JSON object with an arbitrary set of keys. These keys are added to all requests to the provider and can be used to support vendor-specific configuration options.

```objectscript
Set provider = ##class(%AI.Provider).Create("gemini", {
    "api_key": "..."
})
```

<a id="BAIHUB_providers_googlevertex"></a>

#### 2.3.4 Google Vertex

- Provider ID: `"vertex"`
- Configuration options:
  - `project_id` — GCP Project ID.
  - `region` (optional) — Vertex AI region (default: `"global"`). Use `"global"` for the global endpoint or a specific region like `"us-east5"`.
  - `service_account_path` (optional) — Path to service account JSON file. If you omit both this option and `service_account_json`, the provider uses Google Application Default Credentials, which include the file named by the `GOOGLE_APPLICATION_CREDENTIALS` environment variable.
  - `service_account_json` (optional) — Service account JSON content, as an alternative to `service_account_path`. If you specify both, **Create** throws an error.
  - `http_config` (optional) — A JSON object containing HTTP client settings, such as timeouts, a proxy, and TLS certificates. For details, see [Configuring HTTP and TLS Settings](#BAIHUB_providers_tls)
  - `extra_config` (optional) — A JSON object with an arbitrary set of keys. These keys are added to all requests to the provider and can be used to support vendor-specific configuration options.

```objectscript
Set provider = ##class(%AI.Provider).Create("vertex", {
    "project_id": "your-project-id",
    "region": "us-east5",
    "service_account_path": "/path/to/service_account.json"
})
```

<a id="BAIHUB_providers_amazon"></a>

#### 2.3.5 Amazon Bedrock

- Provider ID: `"bedrock"`
- Configuration options:
  - `region` (optional) — AWS region (e.g. `us-east-1`). If omitted, the provider uses the region of the AWS profile, if any; otherwise the value of the `AWS_REGION` environment variable; otherwise `us-east-1`.
  - `api_key` or `bearer_token` (optional) — A long-lived Bedrock API key, for bearer token authentication instead of [AWS Signature V4 (SigV4)](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv.html). Bedrock API keys are region-specific, so `region` must match the region where the key was generated.
  - `access_key_id` and `secret_access_key` (optional) — Static AWS credentials for SigV4 authentication. You must specify both or neither.
  - `session_token` (optional) — An AWS session token, for temporary credentials. Use with `access_key_id` and `secret_access_key`.
  - `profile` (optional) — The name of an AWS profile in `~/.aws/config` or `~/.aws/credentials`, for SigV4 authentication. Standard and SSO profiles are supported. If omitted, the AWS SDK still uses the profile named by the `AWS_PROFILE` environment variable, if set.
  - `http_config` (optional) — A JSON object containing HTTP client settings, such as timeouts, a proxy, and TLS certificates. For details, see [Configuring HTTP and TLS Settings](#BAIHUB_providers_tls). Timeouts apply with either authentication method. The `tls`, `proxy_url`, and `custom_headers` settings require bearer token authentication; see [Bedrock HTTP Settings](#BAIHUB_providers_bedrock_http).
  - `extra_config` (optional) — A JSON object with an arbitrary set of keys. These keys are added to all requests to the provider and can be used to support vendor-specific configuration options.

The provider chooses one credential when it is created and uses it for every call, including **ListModels**. Credentials in the configuration take precedence over the environment, in this order:

1. `access_key_id` and `secret_access_key` — SigV4 with static credentials.
2. `profile` — SigV4 with the specified AWS profile.
3. `api_key` or `bearer_token` — Bearer token authentication.
4. The `AWS_BEARER_TOKEN_BEDROCK` environment variable of the InterSystems IRIS process — Bearer token authentication. An empty value counts as unset.
5. The AWS SDK's default credential chain — SigV4 with credentials from sources such as the `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` environment variables, the `AWS_PROFILE` environment variable or default profile, and IAM roles.

As a result, credentials in the environment never replace credentials in the configuration. If the configuration contains both SigV4 credentials and an `api_key`, the SigV4 credentials are used and a warning is logged. Because step 4 comes before step 5, if `AWS_BEARER_TOKEN_BEDROCK` is set where InterSystems IRIS runs, a provider with no credentials in its configuration uses that token rather than, for example, an IAM role.

To use the AWS default credential chain (or the `AWS_BEARER_TOKEN_BEDROCK` environment variable, if set), specify only the region:

```objectscript
Set provider = ##class(%AI.Provider).Create("bedrock", {
    "region": "us-east-1"
})
```

To use static credentials:

```objectscript
Set provider = ##class(%AI.Provider).Create("bedrock", {
    "region": "us-east-1",
    "access_key_id": "@{env:MY_AWS_KEY_ID}",
    "secret_access_key": "@{env:MY_AWS_SECRET}"
})
```

To use an AWS profile, including an SSO profile (for an SSO profile, run **aws sso login --profile** ***profile_name*** first):

```objectscript
Set provider = ##class(%AI.Provider).Create("bedrock", {
    "region": "us-east-1",
    "profile": "my-sso-profile"
})
```

To use a bearer token:

```objectscript
Set provider = ##class(%AI.Provider).Create("bedrock", {
    "region": "us-east-1",
    "api_key": "..."
})
```

<a id="BAIHUB_providers_bedrock_http"></a>

**2.3.5.1 Bedrock HTTP Settings**

With SigV4 authentication, the AWS SDK builds its own HTTP client, so the `tls`, `proxy_url`, and `custom_headers` settings of `http_config` cannot be applied. If you specify any of them with a value that would change behavior (a CA, a client certificate, a proxy, or a non-empty set of headers), **Create** throws an error rather than ignoring the setting. To use SigV4 behind a proxy, set the standard proxy environment variables (`HTTPS_PROXY`, `HTTP_PROXY`, `ALL_PROXY`, and `NO_PROXY`) for the InterSystems IRIS process; the AWS SDK reads them.

With bearer token authentication, these settings apply to chat requests, including streaming. However, **ListModels** always goes through the AWS SDK, so it throws an error if any of these settings is in effect.

The timeout settings apply with either authentication method. With SigV4, `request_timeout_secs` limits the whole call, including any retries made by the AWS SDK.

<a id="BAIHUB_providers_metallama"></a>

#### 2.3.6 Meta Llama

- Provider ID: `"meta"`
- Configuration options:
  - `api_key` — The API Key.
  - `http_config` (optional) — A JSON object containing HTTP client settings, such as timeouts, a proxy, and TLS certificates. For details, see [Configuring HTTP and TLS Settings](#BAIHUB_providers_tls)
  - `extra_config` (optional) — A JSON object with an arbitrary set of keys. These keys are added to all requests to the provider and can be used to support vendor-specific configuration options.

```objectscript
Set provider = ##class(%AI.Provider).Create("meta", {
    "api_key": "..."
})
```

<a id="BAIHUB_providers_xai"></a>

#### 2.3.7 xAI

- Provider ID: `"xai"` (alias: `"grok"`)
- Configuration options:
  - `api_key` — The API Key.
  - `http_config` (optional) — A JSON object containing HTTP client settings, such as timeouts, a proxy, and TLS certificates. For details, see [Configuring HTTP and TLS Settings](#BAIHUB_providers_tls)
  - `extra_config` (optional) — A JSON object with an arbitrary set of keys. These keys are added to all requests to the provider and can be used to support vendor-specific configuration options.

```objectscript
Set provider = ##class(%AI.Provider).Create("xai", {
    "api_key": "..."
})
```

<a id="BAIHUB_providers_nvidianim"></a>

#### 2.3.8 NVIDIA NIM

- Provider ID: `"nim"`
- Configuration options:
  - `base_url` — The API base URL.
  - `api_key` (optional) — The API Key.
  - `http_config` (optional) — A JSON object containing HTTP client settings, such as timeouts, a proxy, and TLS certificates. For details, see [Configuring HTTP and TLS Settings](#BAIHUB_providers_tls)
  - `extra_config` (optional) — A JSON object with an arbitrary set of keys. These keys are added to all requests to the provider and can be used to support vendor-specific configuration options.

```objectscript
Set provider = ##class(%AI.Provider).Create("nim", {
    "base_url": "http://localhost:8000/v1"
})
```

<a id="BAIHUB_providers_deepseek"></a>

#### 2.3.9 DeepSeek

- Provider ID: `"deepseek"`
- Configuration options:
  - `api_key` — The API Key.
  - `base_url` (optional) — The API base URL (default: `https://api.deepseek.com/v1`).
  - `http_config` (optional) — A JSON object containing HTTP client settings, such as timeouts, a proxy, and TLS certificates. For details, see [Configuring HTTP and TLS Settings](#BAIHUB_providers_tls)
  - `extra_config` (optional) — A JSON object with an arbitrary set of keys. These keys are added to all requests to the provider and can be used to support vendor-specific configuration options.

```objectscript
Set provider = ##class(%AI.Provider).Create("deepseek", {
    "api_key": "..."
})
```

<a id="BAIHUB_providers_kimi"></a>

#### 2.3.10 Kimi (Moonshot AI)

- Provider ID: `"kimi"` or its alias `"moonshot"`
- Configuration options:
  - `api_key` — The API Key.
  - `base_url` (optional) — The API base URL (default: `https://api.moonshot.ai/v1/`).
  - `http_config` (optional) — A JSON object containing HTTP client settings, such as timeouts, a proxy, and TLS certificates. For details, see [Configuring HTTP and TLS Settings](#BAIHUB_providers_tls)
  - `extra_config` (optional) — A JSON object with an arbitrary set of keys. These keys are added to all requests to the provider and can be used to support vendor-specific configuration options.

```objectscript
Set provider = ##class(%AI.Provider).Create("kimi", {
    "api_key": "..."
})
```

<a id="BAIHUB_providers_openrouter"></a>

#### 2.3.11 OpenRouter

- Provider ID: `"openrouter"`
- Configuration options:
  - `api_key` — OpenRouter API key.
  - `site_url` (optional) — Application URL sent as `HTTP-Referer` (shown in OpenRouter dashboard).
  - `site_name` (optional) — Application name sent as `X-Title` (shown in OpenRouter dashboard).
  - `base_url` (optional) — The API base URL (default: `https://openrouter.ai/api/v1`).
  - `http_config` (optional) — A JSON object containing HTTP client settings, such as timeouts, a proxy, and TLS certificates. For details, see [Configuring HTTP and TLS Settings](#BAIHUB_providers_tls)
  - `extra_config` (optional) — A JSON object with an arbitrary set of keys. These keys are added to all requests to the provider and can be used to support vendor-specific configuration options.

```objectscript
Set provider = ##class(%AI.Provider).Create("openrouter", {
    "api_key": "..."
})
```

<a id="BAIHUB_providers_tls"></a>

#### 2.3.12 Configuring HTTP and TLS Settings

By default, AI Hub trusts the certificate authorities (CAs) in your operating system's truststore. If you want to further configure how AI Hub uses TLS, you can do any of the following:

- Add custom CAs to your operating system's truststore. The method for doing this varies between operating systems; consult your vendor's documentation for the exact method.
- Use the `http_config` key inside your provider's configuration object to specify client certificates and keys (for mutual TLS) and custom CAs. For [Amazon Bedrock](#BAIHUB_providers_amazon), TLS settings are supported only with bearer token authentication.

All providers support the optional `http_config` key in their configuration object, which takes the following keys. Unrecognized keys in `http_config` are ignored rather than reported as errors, so verify the spelling of each key:

- `connect_timeout_secs` — The time limit, in seconds, for establishing a connection with the provider (default: `30`).
- `request_timeout_secs` — The time limit, in seconds, for a non-streaming request, from the start of the request to the end of the response body (default: `600`). This limit does not apply to streaming requests.
- `stream_idle_timeout_secs` — For a streaming request, the longest time, in seconds, to go without receiving any data from the provider (default: `120`). This value must be greater than `0`. For details, see [Timeouts and Retries](#BAIHUB_providers_timeouts).
- `retry` — A JSON object that controls how failed requests are retried. For details, see [Timeouts and Retries](#BAIHUB_providers_timeouts).
- `proxy_url` — The URL of a proxy used to access the provider.
- `custom_headers` — A JSON object of additional HTTP headers to send with every request, where each key is a header name and each value is the header value. For details, see [Headers and Redirects](#BAIHUB_providers_headers).
- `tls` — A JSON object containing TLS configuration information. This takes the following keys:
  - `ca_certificates` (optional) — An array of paths to custom CA certificate files in PEM format (default: `[]`, no custom CAs).
  - `accept_invalid_certs` (optional) — Whether to accept invalid provider certificates (default: `false`).
  - `accept_invalid_hostnames` (optional) — Whether to accept mismatched hostnames in the provider certificate (default: `false`).
  - `client_certificate` (optional) — A JSON object that specifies a client certificate for mutual TLS. This takes the following keys:
    - `cert_path` — The path to the client certificate.
    - `key_path` — The path to the client's private key. The key must not be encrypted.

**WARNING!** The `tls` block accepts `"accept_invalid_certs": true` and `"accept_invalid_hostnames":`

`true` for disabling certificate verification. These options should only be used in exceptional situations.

To enable these options, set the `ALLOW_DANGEROUS_TLS=1` environment variable.

The following example demonstrates various ways to use `http_config`:

```objectscript
 // Private or internal CA certificate (recommended for internal PKI)
 Set provider = ##class(%AI.Provider).Create("openai", {
     "api_key": "sk-...",
     "http_config": {
         "tls": {
             "ca_certificates": ["/etc/ssl/certs/my-internal-ca.pem"],
             "accept_invalid_certs": false,
             "accept_invalid_hostnames": false
         },
         "connect_timeout_secs": 10,
         "request_timeout_secs": 120
     }
 })
 // Mutual TLS (client certificate)
 Set provider = ##class(%AI.Provider).Create("openai", {
     "api_key": "sk-...",
     "http_config": {
         "tls": {
             "ca_certificates": [],
             "accept_invalid_certs": false,
             "accept_invalid_hostnames": false,
             "client_certificate": {
                 "cert_path": "/etc/ssl/client.pem",
                 "key_path":  "/etc/ssl/client.key"
             }
         }
     }
 })
 // Access OpenAI using the specified proxy
 Set provider = ##class(%AI.Provider).Create("openai", {
     "api_key": "sk-...",
     "http_config": {
         "proxy_url": "http://proxy.corp.example.com:8080"
     }
 })
```

<a id="BAIHUB_providers_timeouts"></a>

**2.3.12.1 Timeouts and Retries**

The `stream_idle_timeout_secs` setting does not limit how long a stream can run. Every read that delivers data restarts the clock, so heartbeats and partial events count as activity, and a long generation succeeds as long as data keeps arriving. This setting also limits the wait for the response to start, unless `retry.attempt_timeout_secs` is set, in which case that value limits the wait instead.

When a timeout occurs, the provider throws a `<%AICore>ProviderTimeout` error whose message names the setting to increase, for example:

```
Provider 'openai' timed out waiting for response data after 120s -- raise
http_config.stream_idle_timeout_secs
```

If the timeout came from the network rather than from one of these settings, the message says so and does not name a setting.

Requests that fail because of a connection error or an HTTP 429, 502, 503, or 504 response are retried automatically. Authentication errors (HTTP 401 and 403) and bad requests (HTTP 400) are never retried. To change this behavior, specify the `retry` object in `http_config`, which takes the following keys:

- `max_retries` — The maximum number of retries (default: `3`). Specify `0` to disable retries.
- `initial_backoff_ms` — The wait, in milliseconds, before the first retry (default: `500`).
- `max_backoff_ms` — The longest wait, in milliseconds, between retries (default: `30000`).
- `attempt_timeout_secs` (optional) — The time limit, in seconds, for each attempt, so that a stalled connection fails and is retried without using up the whole `request_timeout_secs`. For a streaming request, this limits only the wait for the response to start.
- `retry_on_timeout` — Whether to retry a request that timed out, including a connection timeout (default: `false`). Timeouts are not retried by default because a timeout can reflect a slow response rather than a transient failure.

For example, the following configuration fails each attempt after 30 seconds and retries timed-out requests up to twice:

```objectscript
Set provider = ##class(%AI.Provider).Create("openai", {
    "api_key": "@{env:OPENAI_API_KEY}",
    "http_config": {
        "retry": {
            "max_retries": 2,
            "attempt_timeout_secs": 30,
            "retry_on_timeout": true
        }
    }
})
```

For the differences that apply to Amazon Bedrock with SigV4 authentication, see [Bedrock HTTP Settings](#BAIHUB_providers_bedrock_http).

<a id="BAIHUB_providers_headers"></a>

**2.3.12.2 Custom Headers and Redirects**

The provider sends each header in `custom_headers` as given. The following rules also apply:

- If a header name or value is not valid HTTP, **Create** throws an error that names the header but does not show its value.
- With the OpenAI provider and an empty `api_key`, a custom `Authorization` header serves as the credential. This is useful for a gateway that requires its own token, as shown in the example below.
- The Anthropic provider does not replace a custom `x-api-key` header with its own.
- A query string in the `base_url` of an OpenAI-compatible endpoint, such as `?api-version=`, is kept on every request.
- The OpenAI provider sends `org_id` as the `OpenAI-Organization` header. A blank `org_id` counts as unset, a value that is not a valid header value causes **Create** to throw an error, and a custom `OpenAI-Organization` header takes precedence over `org_id`.

To prevent your API key and custom headers from reaching a host you did not configure, the provider follows a redirect only if it keeps the same scheme, host, and port, for at most ten redirects. Any other redirect is not followed, and the redirect response itself is returned as the result.

If `base_url` uses plain `http` while the `HTTP_PROXY` or `ALL_PROXY` environment variable is set for the InterSystems IRIS process, the provider logs a warning, because the proxy can read the request and its API key.

The following example connects to a gateway that requires its own token and an API version parameter:

```objectscript
Set provider = ##class(%AI.Provider).Create("openai", {
    "api_key": "",
    "base_url": "https://gateway.example.com/v1?api-version=2026-01-01",
    "http_config": {
        "custom_headers": {"Authorization": "Bearer @{env:GATEWAY_TOKEN}"}
    }
})
```

<a id="BAIHUB_models"></a>

### 2.4 Model Information and Capabilities

Each AI provider has its own catalog of available models. To get a `%DynamicArray` of available models, use `%AI.Provider.ListModels`:

```objectscript
 Set key = "sk-..."
 Set provider = ##class(%AI.Provider).Create("openai", {"api_key": (key)})
 Set iter = provider.ListModels().%GetIterator()
 While iter.%GetNext(.key, .item) { Write item.id, !}
 gpt-5.2-codex
 gpt-realtime-translate
 gpt-4-turbo
 chatgpt-image-latest
 gpt-5-pro
 o3-mini
 ...
```

To get a `%DynamicObject` of information about a particular model, use `%AI.Provider.GetModel`, specifying the `id` returned by `%AI.Provider.ListModels`:

```objectscript
 ZWRITE provider.GetModel("gpt-4o")
{
  "id":"gpt-4o",
  "name":"gpt-4o",
  "max_tokens":128000,
  "max_output_tokens":16384,
  "pricing":null,
  "capabilities":
    [
      "TextCompletion",
      "ChatCompletion",
      "StreamingResponse",
      "ToolCalling",
      "ImageUnderstanding"
    ]
}
```

For providers that report prices, the `pricing` property reports the cost of the model. Otherwise, `pricing` is null. It uses the keys:

- `input_price_per_1k_tokens`
- `output_price_per_1k_tokens`
- `currency` (always `"USD"`)

You can use these to view the price of a model:

```objectscript
 Set model = provider.GetModel("gpt-4o")
 If model.%GetTypeOf("pricing") = "object" {
     Write model.id, ": $", model.pricing."input_price_per_1k_tokens", " per 1k input tokens", !
 } Else {
     Write model.id, ": no price reported", !
 }
```

The `capabilities` array describes what the model can do. For example, `ImageUnderstanding` indicates that it can [interpret images](#BAIHUB_agent_multimodal).

The following is a list of all model capabilities and their definitions:

- `"ChatCompletion"` — Supports the chat/messages API
- `"StreamingResponse"` — Supports [streaming chat](#BAIHUB_sdkoverview_chat)
- `"ImageUnderstanding"` — Can receive [images](#BAIHUB_agent_multimodal)
- `"DocumentUnderstanding"` — Can receive [documents](#BAIHUB_agent_multimodal)
- `"AudioUnderstanding"` — Can receive [audio](#BAIHUB_agent_multimodal)
- `"ToolCalling"` — Can call tools
- `"PromptCaching"` — Can cache chat context
- `"Embeddings"` — Can produce embedding vectors

These capabilities currently have no effect:

- `"ImageGeneration"` — Can generate images. The ObjectScript SDK does not currently support receiving images from agents.
- `"TextCompletion"` — Supports the legacy completion API.

<a id="BAIHUB_agents"></a>

### 2.5 Agents

An agent (`%AI.Agent`) is the execution engine for all interactions between your program and the LLM. After creating a chat session (`%AI.Agent.Session`), your agent can use tools (defined as ObjectScript methods) to interact with your InterSystems IRIS instance and any of its connected resources; any method you can define in InterSystems IRIS, you can hand off to the agent.

To create an agent, you must first create a `%AI.Provider`. [The requirements for creating a provider vary between vendors](#BAIHUB_providers), but this usually requires at least an API key. This section of the documentation assumes that you have created both the provider and agent. For example:

```objectscript
// Create a provider using an API key
Set provider = ##class(%AI.Provider).Create("openai", {"api_key": "@{env:OPENAI_API_KEY}"})
// Create agent
Set agent = ##class(%AI.Agent).%New(provider)
```

Most of the examples below cover imperative agent and model configuration (that is, manually setting properties of instances), but information about these properties still apply to [declaratively created agents](#BAIHUB_agent_declarative).

<a id="BAIHUB_agent_properties"></a>

#### 2.5.1 Agent Properties

- `Model` — String, the model to use. If unspecified, the agent uses the provider's default model.

  You can override this parameter at the session level by [creating the session directly](#BAIHUB_agent_sessions_direct).

  For a list of available models, use `%AI.Provider.ListModels`.

  For information about a model, use `%AI.Provider.GetModel`.

- `SystemPrompt` — String, the agent's prompt.

  You can override this parameter at the session level by [creating the session directly](#BAIHUB_agent_sessions_direct).

- `Temperature` — Float, the creativity of the LLM. Greater values mean more creative responses. If unset, no temperature is sent and the provider uses its own default.

  Leave this property unset unless you need a specific value. Some models, including reasoning models from several providers and Kimi's `kimi-k3` and `kimi-k2.x` models, reject any value other than their fixed default and return an error. The [OpenAI provider](#BAIHUB_providers_openai_responses) is an exception: it drops a temperature that the model refuses.

  This property is the same as the `temperature` [session property](#BAIHUB_agent_sessions_props). If both are set, the agent-level value takes effect.

  If you want to set the property, set it based on your use-case:

  - `0.0-0.3` — Factual responses and reading data
  - `0.4-0.7` — General purpose
  - `0.8-1.2` — Creative activities (writing, brainstorming, etc.)
  - `1.3-2.0` — Experimental; responses can be incoherent
- `MaxIterations` — Integer, the maximum number of tool-call rounds in one "turn," where a round is one model response that asks for tools followed by calling those tools. A value of `0` removes the limit (default: `50`).

  If you remove the limit, also set the `timeout_ms` [session property](#BAIHUB_agent_sessions_props); otherwise, nothing bounds how long a run can continue.

  This property is the same as the `max_iterations` [session property](#BAIHUB_agent_sessions_props). If both are set, the session-level value takes effect.

- `AutoCompactOnTokenLimit` — Boolean, whether to [summarize the conversation](#BAIHUB_agent_sessions_summarize) if you exceed the token limit. If `0` (false), the agent throws a `<%AICore>TokenLimitExceeded` error (`$$$AICoreTokenLimitExceeded`) when you exceed the token limit (default: `0`).

  This value is copied into each session when the session is created, so set it before you call **CreateSession**.

The following examples show how to set the various properties on some `agent` instance:

```objectscript
Set agent.Model = "gpt-4"
Set agent.SystemPrompt = "You are a helpful assistant."
Set agent.Temperature = 0.7
Set agent.MaxIterations = 15
```

<a id="BAIHUB_agent_declarative"></a>

**2.5.1.1 Declarative Agent Configuration**

Rather than instantiating agents and setting their properties manually, you can create agents in a declarative way by creating a subclass of `%AI.Agent` and configuring it with class parameters; the main difference in usage is that, to properly instantiate the agent, you need to call `%Init` manually after `%New`.

AI Hub supports the following parameters for declarative agents:

- `PROVIDER` — The name of the provider. For example: `"anthropic"`, `"openai"`. This parameter is optional if `PROVIDERCONFIG` specifies `model_provider`.
- `MODEL` — The ID of the model. For example: `"claude-sonnet-4-5@20250929"`.
- `APIKEY` — An API key for your provider. Compatible with [placeholders](#BAIHUB_placeholders).
- `SKILLS` — A comma-delimited string of [skill](#BAIHUB_skills) class names.
- `TOOLSETS` — A comma-delimited string containing the names of `%AI.Tool` or `%AI.ToolSet` classes or [tool URIs if they do not contain commas](#BAIHUB_tools_uris).

  For example: `"%AI.Tools.FileSystem,%AI.Tools.SQL"`.

- `PROVIDERCONFIG` — A special parameter that takes either a [Config Store configuration](#BAIHUB_agent_declarative_configstore) or a JSON string. Compatible with [placeholders](#BAIHUB_placeholders).

  As a best practice, you should prefer using this setting with a Config Store configuration; configurations are centrally managed, audited, and prevent leaking secrets.

  As a JSON string, `PROVIDERCONFIG` takes any of the following keys. Values are compatible with [placeholders](#BAIHUB_placeholders):

  - `model_provider` — The equivalent of the `PROVIDER` class parameter. If both are set, `PROVIDER` takes priority.
  - `model` — The equivalent of the `MODEL` parameter. If both are set, `MODEL` takes priority.
  - `api_key` — The API key. This is the equivalent of the `APIKEY` parameter. If both are set, `api_key` takes priority.
  - Any [configuration option supported by your](#BAIHUB_providers) . For example, `base_url` and `org_id` for OpenAI.

The agent uses `model_provider` and `model` to choose the provider and model; they are not passed to the provider as configuration options. Every other key is passed to `%AI.Provider.Create`.

Because information from the [Config Store](#BAIHUB_agent_declarative_configstore) is centrally managed and audited, you should prefer using it with `PROVIDERCONFIG` to manage the configurations of all your models. A `@{config:...}` placeholder is replaced with the entire configuration, so it supplies the whole value of `PROVIDERCONFIG`:

```objectscript
 // (Recommended) Full configuration from the Config Store
 Parameter PROVIDERCONFIG = "@{config:AI.LLM.SampleProviderConfig}";
```

These examples demonstrate other ways to set the parameters with environment variables:

```objectscript
 // Environment variable for a parameter
 Parameter APIKEY = "@{env:OPENAI_API_KEY}";
 // Environment variable for a single value in PROVIDERCONFIG
 Parameter PROVIDERCONFIG =
"{""model_provider"":""vertex"",""project_id"":""my-proj"",""region"":""@{env:REGION}""}";
 // Non-secret settings in PROVIDERCONFIG, with the API key supplied separately by APIKEY
 // from a secure wallet secret whose value is a plain string
 Parameter PROVIDERCONFIG =
"{""model_provider"":""openai"",""base_url"":""https://gateway.example.com/v1""}";
 Parameter APIKEY = "@{wallet:MySecrets.OpenAIKey}";
```

The following example:

- Specifies the `PROVIDER` directly as part of the agent.

  This is equivalent to instantiating and passing in the `%AI.Provider` to the constructor of `%AI.Agent`.

- Uses a [placeholder](#BAIHUB_placeholders) to specify the API key with an environment variable.
- Specifies the tools available to the agent with the `TOOLSETS` parameter as a comma-delimited string of `%AI.Tool` or `%AI.ToolSet` class names. If you want to create an agent without any tools, you can comment out this parameter. This is equivalent to adding the tools to the agent manually with `%AI.Agent.UseToolSet`.
- Specifies a system prompt for the model in the `XData INSTRUCTIONS` block.

  This is equivalent to prompting the agent by manually setting the `%AI.Agent.SystemPrompt` property.

1. Create a `%AI.Tool` and/or `%AI.ToolSet`.

  `%AI.ToolSet` for reading files:

  ```objectscript
  Class Sample.FileSystemTools Extends %AI.ToolSet
  {
  XData Definition [ MimeType = application/xml ]
  {
  <ToolSet Name="FileSystemTools">
      <Tool Name="GetFileText" Method="GetFileText"/>
  </ToolSet>
  }
  /// Read from a file
  ClassMethod GetFileText(filePath As %String) As %String
  {
      Set text = ""
      Try {
          Set file = ##class(%File).%New(filePath)
          If 'file.Open("R") {
              $$$ThrowStatus($$$ERROR($$$GeneralError, "Could not open file: " _ filePath))
          }
          While 'file.AtEnd {
              Set text = text _ file.ReadLine() _ $Char(10)
          }
          Do file.Close()
      } Catch ex {
          Return "ERROR: " _ ex.DisplayString()
      }
      Return text
  }
  }
  ```

  `%AI.Tool` for getting the time on your InterSystems IRIS instance:

  ```objectscript
  Class Sample.GetServerTime Extends %AI.Tool
  {
  /// Get the current server time.
  ClassMethod GetServerTime() As %String
  {
      Return $ZTIME($PIECE($HOROLOG,",",2),1)
  }
  }
  ```

2. Create a subclass of `%AI.Agent`. This class should reference the tools and toolsets in the `TOOLSETS` parameter:

  ```objectscript
  Class Sample.DeclarativeAgent Extends %AI.Agent
  {
    /// LLM provider
    Parameter PROVIDER = "openai";
    /// Model to use
    Parameter MODEL = "gpt-4";
    /// API key is retrieved from the OPENAI_API_KEY environment variable at run-time
    Parameter APIKEY = "@{env:OPENAI_API_KEY}";
    /// Comma-delimited string of ToolSets
    Parameter TOOLSETS = "Sample.FileSystemTools, Sample.GetServerTime";
    /// System Instructions (Markdown)
    XData INSTRUCTIONS [ MimeType = text/markdown ]
    {
  # File System Assistant
  You are a helpful AI assistant specialized in file system operations.
  ## Available Tools
  - File System Operations
    }
    /// Custom initialization hook (optional)
    Method %OnInit() As %Status
    {
      // Configure additional properties if needed
      Return $$$OK
    }
  }
  ```

3. Create an instance of the agent:

  ```text
  Set agent = ##class(Sample.DeclarativeAgent).%New()
  ```

4. Initialize the agent:

  ```text
  Set sc = agent.%Init()
  ```

5. Interact with the agent like you would with any other `%AI.Agent` instance:

  ```text
  Set session = agent.CreateSession()
  Set response = agent.Chat(session, "Read the contents of /lorem.txt")
  Do ##class(%AI.System).RenderMarkdown(response.Content)
  Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore
   et dolore magna aliqua.
  Set response = agent.Chat(session, "What time is it?")
  Do ##class(%AI.System).RenderMarkdown(response.Content)
  The current server time is 11:43:44
  ```

**Instruction Templates**

The `XData INSTRUCTIONS` block can contain template tokens, which `%Init` replaces when it loads the instructions:

- `{{name}}` — Replaced with the value of *name*.
- `{{= expression }}` — Replaced with the result of an ObjectScript expression, which can refer to template values as local variables.

Whitespace inside the braces is ignored. The values available to a template are the agent's properties (except those whose names begin with `%`, internal properties, and object-valued properties), plus any values that you pass in the optional `%DynamicObject` argument of `%Init`. If a name appears in both, the value passed to `%Init` takes effect.

For example, the following agent personalizes its instructions for each customer:

```objectscript
Class Sample.SupportAgent Extends %AI.Agent
{
  Parameter PROVIDER = "openai";
  Parameter APIKEY = "@{env:OPENAI_API_KEY}";
  XData INSTRUCTIONS [ MimeType = text/markdown ]
  {
# Support Assistant
You are helping {{customerName}}, a {{tier}} customer.
Their account balance is {{= $FNUMBER(balance, ",", 2) }}.
  }
}
```

```objectscript
Set agent = ##class(Sample.SupportAgent).%New()
$$$ThrowOnError(agent.%Init({"customerName": "Alice", "tier": "Gold", "balance": "1234.5"}))
Write agent.SystemPrompt
# Support Assistant
You are helping Alice, a Gold customer.
Their account balance is 1,234.50.
```

`%Init` checks every `{{name}}` before it renders the instructions. If a name has no value, `%Init` returns a `<%AICore>TemplateUnresolvedName` error, and an unclosed token is a syntax error.

**WARNING!** A `{{= expression }}` token runs with the full privileges of the current process. Put expressions

only in instructions that you control, never in text built from user input, retrieved documents, tool output, or model responses. To include untrusted text, pass it as a value and reference it with `{{name}}`; values are inserted as plain text and are never evaluated as template tokens.

**Configuration Priority**

When a declarative agent's settings come from more than one place, they take effect in the following order, from highest to lowest priority:

1. Values that you assign at runtime, such as `Set agent.Model = "..."`.
2. A property's `InitialExpression`.
3. Class parameters, such as `MODEL`.
4. XData blocks, such as `INSTRUCTIONS`.

For example, if you set `SystemPrompt` after `%New` and before `%Init`, `%Init` does not load `XData INSTRUCTIONS`, and your value is used instead.

<a id="BAIHUB_agent_declarative_configstore"></a>

**Config Store Integration**

The Config Store is a configuration-as-code mechanism for InterSystems IRIS. You can access Config Store configurations to set the `PROVIDERCONFIG` parameter in a declarative agent configuration using the following syntax, where `area.type.subtype.logicalname` (`subtype` optional) is the fully qualified name of the configuration:

```objectscript
Parameter PROVIDERCONFIG = "@{config:area.type.subtype.logicalname}";
```

For example:

```objectscript
Parameter PROVIDERCONFIG = "@{config:AI.LLM.OpenAI.ProductionLLM}";
```

You must use the fully qualified name. A shorter key, such as `@{config:ProductionLLM}`, fails with a `ConfigKeyInvalid` error.

The configuration can contain the same keys as a `PROVIDERCONFIG` JSON string: `model_provider`, `model`, `api_key`, and any configuration option supported by the provider.

**Declarative and Inherited Skills**

You can provide skills to a declarative agent by specifying a comma-delimited string of names for the `SKILLS` parameter. For example:

```objectscript
 Parameter SKILLS = "Sample.SummarizeDocument,Sample.CreatePR";
```

If your agent inherits skills from its superclass, you can override their skill list using prefixes to add (`+`), remove (`-`), or remove all (`!`) skills from the set of skills that would be inherited by the subclass.

```objectscript
 // Add skill; the + is optional, both examples have the same effect
 Parameter SKILLS = "Sample.Calculate";
 Parameter SKILLS = "+Sample.Calculate";
 // Remove the specified skill from the inherited set of skills
 Parameter SKILLS = "-Sample.SummarizeDocument";
 // Remove all skills
 Parameter SKILLS = "!";
 // Remove all skills and then add Sample.Calculate
 Parameter SKILLS = "!Sample.Calculate";
```

> [!NOTE]
> The `SKILLS` parameter is unique in that specifying a value for `SKILLS` in the subclass does not override the superclass's version; doing this just appends the subclass's set of skills to the superclass's.

For example, this results in the subclass having the skills `Sample.Calculate,Sample.SummarizeDocument,Sample.CountFiles` (as opposed to only `Sample.CountFiles`).

```objectscript
 // Superclass
 Parameter SKILLS = "Sample.Calculate,Sample.SummarizeDocument";
 // Subclass
 Parameter SKILLS = "Sample.CountFiles";
```

To completely override the superclass's list, use `!` followed by the skills (if any) that you want the agent to have:

```objectscript
 Parameter SKILLS = "!Sample.CountFiles";
```

<a id="BAIHUB_agent_sessions"></a>

#### 2.5.2 Sessions

All interaction with a given agent is in the context of a session (`%AI.Agent.Session`), which maintains conversation state. To create a session, you must first create a provider and agent:

```text
// Create provider
Set provider = ##class(%AI.Provider).Create("openai", {"api_key": "@{env:OPENAI_API_KEY}"})
// Create agent
Set agent = ##class(%AI.Agent).%New(provider)
Set agent.Model = "gpt-4"
Set agent.SystemPrompt = "You are a helpful assistant."
// Create session from agent
Set session = agent.CreateSession()
```

You can then interact with your chosen model. The session acts as the context for your chat and lets the agent remember and build upon earlier parts of the discussion in its `%AI.LLM.Response`:

```text
Set response = agent.Chat(session, "Is zero considered an even number?")
Do ##class(%AI.System).RenderMarkdown(response.Content)
Yes, zero is considered an even number.
Set response = agent.Chat(session, "What about positive or negative?")
Do ##class(%AI.System).RenderMarkdown(response.Content)
Zero is neither positive nor negative.
```

<a id="BAIHUB_agent_sessions_direct"></a>

**2.5.2.1 Creating Sessions Directly**

You can use `%AI.Agent.Session.Create` to create a session directly (that is, without using `%AI.Agent.CreateSession`).

```objectscript
Set session = ##class(%AI.Agent.Session).Create(
    provider,                   // %AI.Provider instance
    "gpt-4",                    // Model
    "You are helpful.",         // System prompt
    toolsJson,                  // (Optional) Tool schemas from agent.ToolManager.%Discover()
    config                      // (Optional) %DynamicObject with session properties
)
```

This can be useful in cases where you want to craft a message history with the various [session management](#BAIHUB_agent_sessions_management) operations or want to override the `Model`, `SystemPrompt`, or `Temperature` [agent-level properties](#BAIHUB_agent_properties). The final parameter takes a `%DynamicObject` of [session properties](#BAIHUB_agent_sessions_props).

After creating a session, you can [resume it with an agent](#BAIHUB_agent_sessions_persistence).

<a id="BAIHUB_agent_sessions_props"></a>

**2.5.2.2 Session Properties**

You can provide various properties in a `JSON` object when you create a session to control how the model behaves:

- `max_iterations` — The maximum number of rounds of tool calls that the agent can make in one turn (one call to **Chat** or a related method) before it stops with a `<%AICore>MaxIterationsReached` error (default: `50`). The work done before the limit is reached stays in the session. A value of `0` removes the limit; if you do this, set `timeout_ms` so that the run is still bounded. This property overrides the [agent-level property](#BAIHUB_agent_properties).
- `timeout_ms` — Milliseconds, the wall-clock time limit for one run of the agent, independent of `max_iterations` (default: `0`, no limit). If the run exceeds this limit, the agent throws an error (`$$$AICoreTimeout`).

  The limit is checked before each round of tool calls, and it also applies to a model call that is in progress; if time runs out during a model call, the call ends and nothing is added from it to the session. A tool that has already started always runs to completion, but no new tool calls are performed after. AI Hub notifies the model that the tool was not started because it exceeded the time limit.

  Use `timeout_ms` together with `max_iterations` rather than instead of it: a slow provider or a slow tool can use up the time limit long before the agent reaches its iteration limit, and many fast tool calls can reach the iteration limit well within the time limit.

- `temperature` — A value in the range [0.0, 2.0]. This is the same property as the [agent-level property](#BAIHUB_agent_properties), which takes precedence if it is set. If neither is set, the provider's default is used.
- `max_tokens` — The response length.
- `top_p` — A value in the range [0.0, 1.0] for nucleus sampling, which controls how varied the responses are. Lower values (about 0.1 to 0.7) give more focused, deterministic responses; higher values (about 0.8 to 1.0) give more diverse ones.
- `presence_penalty` — A value in the range [-2.0, 2.0], how much to encourage new topics; positive values encourage new topics, while negative values penalize them.
- `frequency_penalty` — A value in the range [-2.0, 2.0], how much to discourage repetition; positive values discourage repetition, while negative values encourage it.
- `stop_sequences` — A list of strings that cause the agent to stop responding.
- `cache` — Controls whether and what parts of the input the provider should cache. Anthropic supports prompt caching natively, as do Amazon Bedrock and Google Vertex AI when they run Claude models; Bedrock also caches the system prompt of Amazon Nova models. OpenAI and Google Gemini cache automatically on the server side and need no settings. This object can contain the following keys:
  - `enabled` — Whether to enable caching. This key is required to turn caching on.
  - `cache_system_prompt` — Whether to cache the system prompt (default: `1`).
  - `cache_tool_definitions` — Whether to cache tool definitions (default: `1`).
  - `cache_messages_before` — For Claude models, how much of the conversation history to cache. If omitted or null, the whole conversation is cached: each request writes the history so far to the cache, and the next request reads it back, so a long series of tool calls pays for each step only once. If `0`, only the system prompt and tool definitions are cached. If a positive number *n*, only the first *n* messages are cached.
  - `min_tokens_for_cache` — The minimum size, in tokens, of content to cache (default: `1024`).

Caching is also controlled by the agent's `CachingEnabled` property, which is `1` by default, so caching is on for supported providers without any configuration. To turn caching off for an agent, set `CachingEnabled` to `0`. If a session has a `cache` setting, that setting takes precedence over `CachingEnabled`.

The response's `Usage` object reports cached tokens as `cache_creation_tokens` and `cache_read_tokens`; use `%Get` to read them (for example, `response.Usage.%Get("cache_read_tokens")`). The usage for a turn adds up every model call that the turn makes, including the calls between rounds of tool calls. Because `prompt_tokens` includes cached tokens on every provider, `cache_read_tokens` divided by `prompt_tokens` gives the cache hit rate.

The following example shows how to create a session with the various model properties:

```objectscript
Set config = {
    "max_iterations": 10,
    "temperature": 0.7,
    "max_tokens": 1000,
    "top_p": 0.9,
    "presence_penalty": 0.1,
    "frequency_penalty": 0.1,
    "stop_sequences": ["END"],
    "cache": {
        "enabled": (1),
        "cache_system_prompt": (1),
        "cache_tool_definitions": (1)
    }
}
Set sessionWithProps = agent.CreateSession(config)
```

<a id="BAIHUB_agent_sessions_management"></a><a id="BAIHUB_agent_sessions_persistence"></a>

**2.5.2.3 Session Management**

`%AI.Agent.Session` provides various methods for inspecting and managing its state.

**Session Persistence and Restoration**

To save a session to your InterSystems IRIS instance, use `%AI.Agent.Session.%Save`. You can call `%Save` at any point in a conversation; later saves are incremental and only append the new messages. For example, a stateless REST handler might save the session after each turn and return its ID to the client for the next request:

```objectscript
Set response = agent.Chat(session, userMessage)
$$$ThrowOnError(session.%Save())
Set sessionId = session.%Id()
```

The session properties that you pass to **CreateSession** (such as `max_tokens`, `temperature`, `max_iterations`, and `timeout_ms`) are stored in the session's `Config` property and saved with it. Only the keys that you specify are stored, not the agent's defaults. When you restore the session with any of the methods below, the agent applies the stored properties and then its own settings, as **CreateSession** would. Because `Config` is saved as plain JSON, do not put secrets in it.

To restore a session with a programmatic agent, you can either use it to set the agent's `Session` property or call `%AI.Agent.%Init` and then call `%AI.Agent.OpenSession` and specify the session's (object ID):

```objectscript
// Method 1: Get a session object and set agent's Session property
Set session = ##class(%AI.Agent.Session).%OpenId(id, , .sc)
$$$ThrowOnError(sc)
Set agent.Session = session
// Method 2: Initialize the agent and restore the session with OpenSession
Set agent = ##class(%AI.Agent).%New(provider)
$$$ThrowOnError(agent.%Init())
Set session = agent.OpenSession(id)
```

For [declarative agents](#BAIHUB_agent_declarative), use `%AI.Agent.%InitWithSession`, providing the session object. This method performs the work of `%Init` and then restores the saved session in a single call:

```objectscript
Set session = ##class(%AI.Agent.Session).%OpenId(id, , .sc)
$$$ThrowOnError(sc)
$$$ThrowOnError(declarativeAgent.%InitWithSession(session))
```

**Inspecting Sessions**

To get general information about the session, use `%AI.Agent.Session.GetStats`

```text
Set stats = session.GetStats()
Set out = "Interactions: "_stats."total_interactions"_" | Prompt tokens: "_stats."total_prompt_tokens"_"
 | Completion tokens: "_stats."total_completion_tokens"_" | Tool calls: "_stats."total_tool_calls"_"
| LLM time: "_stats."total_llm_duration_ms"_"ms"
Write out, !
Interactions: 1 | Prompt tokens: 23 | Completion tokens: 42 | Tool calls: 12 | LLM time: 1795ms
```

You can use this method to monitor performance:

```text
// Track session performance
Set stats = session.GetStats()
// Calculate tokens per second
Set totalTokens = stats."total_prompt_tokens" + stats."total_completion_tokens"
Set totalSeconds = stats."total_llm_duration_ms" / 1000
Set tokensPerSec = totalTokens / totalSeconds
Write "Throughput: ", $FNUMBER(tokensPerSec, "", 1), " tokens/sec", !
Throughput: 36.2 tokens/sec
// Context window usage
Set pctUsed = (stats."current_context_tokens" / stats."model_context_size") * 100
Write "Context: ", $FNUMBER(pctUsed, "", 1), "% used", !
Context: 1.8% used
```

To inspect your conversation context, use `%AI.Agent.Session.GetContext`:

```objectscript
Set messages = session.GetContext()
Set iter = messages.%GetIterator()
While iter.%GetNext(.i, .msg) { Write msg.role, ": ", $EXTRACT(msg.content, 1, 80), "...", ! }
user: Is zero considered an even number?...
assistant: Yes, zero is considered an even number because it can be divided evenly by 2. In...
user: What about infinity?...
assistant: Infinity is not considered an even number because it's not a number at all in th...
```

**Editing Messages**

For advanced use cases, such as injecting tool results, correcting facts, or building training data, you can read and modify individual messages in the session. Messages are zero-indexed, and each message is a `%DynamicObject` with `role` and `content` properties:

- **GetMessage(*****index*****)** — Returns the message at the specified index.
- **SetMessage(*****index*****,** ***message*****)** — Replaces the message at the specified index.
- **InsertMessage(*****index*****,** ***message*****)** — Inserts a message before the specified index.
- **RemoveMessage(*****index*****)** — Removes the message at the specified index and returns it.
- `MessageCount()` — Returns the number of messages in the session.

```objectscript
// Read and replace a message
Set msg = session.GetMessage(0)
Set msg.content = "Updated content"
$$$ThrowOnError(session.SetMessage(0, msg))
// Insert a synthetic message before index 2
$$$ThrowOnError(session.InsertMessage(2, {"role": "user", "content": "Actually, disregard that last
request."}))
// Remove a message
Set removed = session.RemoveMessage(3)
Write "Removed a ", removed.role, " message; ", session.MessageCount(), " messages remain", !
```

When you insert or remove a message, the indices of [checkpoints](#BAIHUB_agent_sessions_management_checkpoints) and [tags](#BAIHUB_agent_sessions_tagging) shift with the messages, so they continue to refer to the same messages.

<a id="BAIHUB_agent_sessions_management_checkpoints"></a>

**Session Checkpoints**

You can save conversation state at a checkpoint and then restore it later. This can be useful for branching conversations or recovering from errors.

To add a checkpoint, use `%AI.Agent.Session.AddCheckpoint`, specifying the name of the checkpoint and an optional note:

```objectscript
// Save a checkpoint after the user confirms their request
$$$ThrowOnError(session.AddCheckpoint("First Checkpoint", "My first checkpoint"))
$$$ThrowOnError(session.AddCheckpoint("Second Checkpoint"))
```

Then, if you want to rewind back to that checkpoint, use `%AI.Agent.Session.RewindTo`, specifying the name of the checkpoint:

```objectscript
$$$ThrowOnError(session.RewindTo("First Checkpoint"))
```

To get a list of your current checkpoints, use `%AI.Agent.Session.ListCheckpoints`. This returns information about your checkpoints in a `%DynamicArray`:

```objectscript
Set checkpoints = session.ListCheckpoints()
ZWrite checkpoints
checkpoints=[
    {"name":"First Checkpoint","message_index":0,"note":"My first
checkpoint","created_at":"2026-06-10T17:07:28.789125261+00:00"},
    {"name":"Second Checkpoint","message_index":0,"created_at":"2026-06-10T17:15:29.658711743+00:00"}
]
```

To remove a checkpoint, use `%AI.Agent.Session.RemoveCheckpoint`, specifying the name of the checkpoint. This method returns `1` if it removed the checkpoint and `0` if no checkpoint had that name:

```objectscript
Set removed = session.RemoveCheckpoint("First Checkpoint")
```

`%AI.Agent.Session.Fork` creates a deep copy of the session. This does not modify the original session; forked sessions are independent. This can be helpful, for example, for exploring different approaches to the same problem.

By default, forked sessions do not inherit the statistics of the original session. To override this behavior, use **Fork(1)**:

```objectscript
Set main = session
Set branch  = session.Fork()
Set branchWithOriginalStats = session.Fork(1)
// Run different paths
Set r1 = agent.Chat(main,   "Try approach A")
Set r2 = agent.Chat(branch, "Try approach B")
Set r3 = agent.Chat(branchWithOriginalStats, "Try approach C")
```

<a id="BAIHUB_agent_sessions_summarize"></a>

**Summarizing Sessions**

When the conversation grows too long for the model's context window, you can use `%AI.Agent.Session.Summarize` to replace the oldest messages with a summary while keeping the most recent messages intact. This method takes the following arguments:

- *provider* — The `%AI.Provider` to use to create the summary.
- *model* — (Optional) The model to use to create the summary. If omitted or empty, the session's model is used. A smaller, less expensive model is often sufficient.
- *preserveRecent* — (Optional) The number of recent messages to keep intact (default: `10`).
- *customPrompt* — (Optional) A prompt that replaces the default summarization prompt. A custom prompt must still ask the model to return only a JSON object with the summary fields `user_goals`, `constraints`, `decisions`, `facts_learned`, `tool_actions`, `open_questions`, and `next_steps`.

```objectscript
// Summarize all but the 10 most recent messages
$$$ThrowOnError(session.Summarize(provider))
// Keep the 15 most recent messages and use a smaller model for the summary
$$$ThrowOnError(session.Summarize(provider, "gpt-4o-mini", 15))
// Use a custom summarization prompt
Set prompt = "Summarize tersely, keeping every decision and name. Return ONLY valid JSON with the fields
 user_goals, constraints, decisions, facts_learned, tool_actions, open_questions and next_steps."
$$$ThrowOnError(session.Summarize(provider, "", 10, prompt))
```

Summarizing follows these rules:

- The summary is added as user text at the start of the context, never as a system message. If the first message that is kept is a user message, the summary is merged into it; otherwise, the summary is its own user message.
- A tool call always stays with its results. If the boundary between summarized and kept messages would separate them, the boundary moves, so slightly more or fewer messages than *preserveRecent* might be kept.
- Checkpoints within the summarized messages are removed, and later checkpoints shift with their messages. A checkpoint named `compaction` is added at index 0, replacing any existing checkpoint with that name.
- Tags on summarized messages are removed; tags on kept messages stay with them.
- If there is nothing to summarize, the method succeeds and changes nothing.
- If the summary that the model returns is empty or contains only whitespace or invisible characters, the method returns an error and the session is unchanged.

To summarize without changing the original session, use `%AI.Agent.Session.ForkAndSummarize`, which returns a summarized copy of the session:

```objectscript
Set compact = session.ForkAndSummarize(provider)
```

To summarize automatically instead, set the agent's [`AutoCompactOnTokenLimit`](#BAIHUB_agent_properties) to `1` before you create the session. When the context window fills, the session is summarized using the same rules, keeping the 10 most recent messages.

**Resetting Sessions**

To selectively clear parts of your session state:

```objectscript
Do session.Reset()          // Clear everything (context, stats, checkpoints, summary, system prompt)
Do session.ResetContext()   // Clear context and checkpoints; preserve stats and system prompt
Do session.ResetStats()     // Reset stats only; context and checkpoints are preserved
```

Because **Reset** also clears the session's system prompt, later turns in the session are sent without one. To keep the system prompt, use **ResetContext** and **ResetStats** instead, or set the session's `SystemPrompt` property again after **Reset**.

<a id="BAIHUB_agent_sessions_importexport"></a>

**Importing and Exporting Sessions**

You can export a session as JSON and import it elsewhere, for example to transfer it to another InterSystems IRIS instance or to store it in an external system. To save and restore sessions within an instance, use [`%Save%OpenId`](#BAIHUB_agent_sessions_persistence) instead.

To export a session, use `%AI.Agent.Session.Export`:

```objectscript
 // Export the full session as a JSON string
 Set json = session.Export()
```

To import a session, create a session and then use `%AI.Agent.Session.Import`, specifying the JSON data:

```objectscript
 // Import into a new live session (the session must already be active)
 Set newSession = agent.CreateSession()
 $$$ThrowOnError(newSession.Import(json))
```

> [!NOTE]
> With the [OpenAI Responses API](#BAIHUB_providers_openai_responses), the provider also keeps the model's own record of each answer, including its reasoning, and sends it back on the next turn. That record exists only in the running process: `%Save`, **Export**, and **Import** do not carry it, and summarizing the session or editing or removing messages discards it from the affected turns onward. The conversation itself is always kept, so a restored or edited session continues normally, but the model sees only the plain transcript for those turns.

<a id="BAIHUB_agent_sessions_tagging"></a>

**2.5.2.4 Message Tagging**

Tags let you label messages (specified by index) with one or more keywords. You can then search or remove messages by referencing these tags. This can be useful for marking grounding context, flagging tool results, or pruning messages without affecting the rest of the conversation. Tags are saved with the session: they survive [`%Save`](#BAIHUB_agent_sessions_persistence), [**ExportImport**](#BAIHUB_agent_sessions_importexport), and [**Fork**](#BAIHUB_agent_sessions_management_checkpoints). When messages are inserted or removed, tags shift with them, as checkpoints do.

To tag a message, use `%AI.Agent.Session.TagMessage`, specifying the index of the message you want to tag and a comma-delimited string of tags. Messages are zero-indexed, so this example tags:

- The first message with `grounding` and `userProvided`
- The third message with `toolResult`

```objectscript
 $$$ThrowOnError(session.TagMessage(0, "grounding,userProvided"))
 $$$ThrowOnError(session.TagMessage(2, "toolResult"))
```

Tag characters are made lowercase and stripped of non-alphanumeric characters when stored. This means that `My Tag!` and `mytag` refer to the same tag. Duplicate tags are ignored.

To retrieve the tags for a message, use `%AI.Agent.Session.GetTags`, specifying the index of the message:

```objectscript
 // Get the normalized tags on a message as a %DynamicArray (sorted)
 Set tags = session.GetTags(0)
 // -> ["grounding", "userprovided"]
```

To remove tags from a message, use `%AI.Agent.Session.UntagMessage`, specifying the index of the message and a comma-delimited string of the tags you want to remove. To remove all tags from a message, use `%AI.Agent.Session.ClearTags`, specifying the index of the message:

```objectscript
 // Remove specific tags from a message
 $$$ThrowOnError(session.UntagMessage(0, "grounding"))
 // Remove all tags from a message
 $$$ThrowOnError(session.ClearTags(2))
```

To search for all messages with a certain tag, use `%AI.Agent.Session.FindByTag`. This method returns the indices of messages with that tag in an array:

```objectscript
 // Find all messages (by 0-based index) that carry a tag
 Set indices = session.FindByTag("toolResult")
 // -> [2, 5, 7]
```

To delete all messages that have a tag, use `%AI.Agent.Session.DeleteByTag`:

```objectscript
 // Delete all messages that carry a tag (back-to-front; checkpoint indices stay valid)
 Set deleted = session.DeleteByTag("toolResult")
```

The indices of messages are automatically shifted to keep [checkpoint](#BAIHUB_agent_sessions_management_checkpoints) indices valid.

<a id="BAIHUB_agent_multimodal"></a>

#### 2.5.3 Sending Multi-Modal Content to Agents

The `%AI.LLM.ContentPart`API provides an interface for creating objects that contain multi-modal content, such as documents (PDFs or plaintext files), images, audio, and video. These objects can then be sent to the model with `%AI.Agent.ChatWithContent`.

The basic usage pattern is as follows:

1. Pass the path of the multi-modal file to `%AI.LLM.ContentPart.File`. While there [are other methods specific to each file type](#BAIHUB_agent_multimodal_filetypes), **File** detects your file type automatically.
2. Specify what you want the agent to do with the file using `%AI.LLM.ContentPart.Text`.
3. Pass the above two return values to `%AI.LLM.ContentPart.Build`.
4. Pass that object to `%AI.Agent.ChatWithContent` (or `%AI.Agent.StreamChat`) to send it to the agent.

This example uses `%AI.LLM.ContentPart.Build` using two pieces of data and then sends it to the model with `%AI.Agent.ChatWithContent`:

- The multi-modal content itself which is specified by its file path (using `%AI.LLM.ContentPart.File`).
- A string that describes what you want the model to do with the multi-modal content.

```objectscript
 Set filePath = "/sample/image.jpeg"
 Set content = ##class(%AI.LLM.ContentPart).Build(
    ##class(%AI.LLM.ContentPart).File(filePath),
    ##class(%AI.LLM.ContentPart).Text("Describe what you see in this image in one sentence.")
 )
 Set response = agent.ChatWithContent(session, content)
 Do ##class(%AI.System).RenderMarkdown(response.Content)
 A colorful three-tiered birthday cake with dripping frosting, candy decorations, and five lit candles
 is shown.
```

To stream the response instead, use `%AI.Agent.StreamChatWithContent`. See [Chat Types](#BAIHUB_sdkoverview_chat) for details.

<a id="BAIHUB_agent_multimodal_filetypes"></a>

**2.5.3.1 Supported File Types**

Whether a given model can understand the various forms of multi-modal content depends on its [capabilities](#BAIHUB_models). The following list provides a list of each category, the file types supported by the `%AI.LLM.ContentPart` API, and the capabilities that a model needs to have to understand it.

> [!NOTE]
> In the context of AI Hub, "multi-modal" content refers to non-plaintext files, like images or PDF files; models do not need the below capabilities to handle plaintext files, such as `txt` or `csv`.

> [!NOTE]
> When you use **File** with an unsupported file type, it is treated as text if its contents are UTF-8 text. Otherwise, it's treated as a document part with the [MIME type](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/MIME_types) `application/octet-stream`. Despite being unsupported, a document part like this might work, depending on your model.

- Images
  - Supported file types — `jpg`, `jpeg`, `png`, `gif`, `webp`, `bmp`, `svg`, `tiff`, `tif`
  - Required capability — `ImageUnderstanding`

> [!NOTE]
> Most providers accept only `jpg`/`jpeg`, `png`, `gif`, and `webp` images. `%AI.LLM.ContentPart` can handle `bmp`, `svg`, and `tiff` files, but the providers might still reject it.

- Documents
  - Supported file types — `pdf`
  - Required capability — `DocumentUnderstanding`
- Audio (Experimental)
  - Supported file types — `mp3`, `wav`
  - Required capability — `AudioUnderstanding`

<a id="BAIHUB_catalog"></a>

### 2.6 AI Asset Catalog

The `%AI.Catalog` provides a queryable interface for finding all compiled AI assets (that is, agents, tools, toolsets, and skills) defined in the current namespace. It provides the following methods for searching for these assets. Each method takes a single optional argument: a pattern in SQL `LIKE` syntax that is matched against the class name, such as `"MyApp.%"`. If the pattern is unspecified, these methods return all assets of their category. Each asset found is returned as an entry with the following fields:

- `%AI.Catalog.Tools` — `name`, `description`
- `%AI.Catalog.ToolSets` — `name`, `description`
- `%AI.Catalog.Agents` — `name`, `description`
- `%AI.Catalog.Skills` — `name`, `description`, `tools`

  For skills, the `description` refers to `Parameter DESCRIPTION` when set. If the skill does not have this parameter, it falls back to the class comment.

> [!NOTE]
> Abstract, hidden, and system classes are excluded from these queries.

To list all skills:

```objectscript
 Set skills = ##class(%AI.Catalog).Skills()
 Set iter = skills.%GetIterator()
 While iter.%GetNext(.key, .entry) {
     Write entry.name, " — ", entry.description, !!
     If entry.tools '= "" { Write "  tools: ", entry.tools, ! }
 }
```

To find all skills, tools, toolsets, and agents compiled in the current namespace a package (in this case, `MyApp`):

```objectscript
Set skills = ##class(%AI.Catalog).Skills("MyApp.%")
Set tools = ##class(%AI.Catalog).Tools("MyApp.%")
Set toolsets  = ##class(%AI.Catalog).ToolSets("MyApp.%")
Set agents = ##class(%AI.Catalog).Agents("MyApp.%")
```

If you know the exact name of your asset's class, then you can use `%AI.Catalog.Find`:

```objectscript
 // Find a single entry by class name (returns type + metadata, or "" if not found)
 Set entry = ##class(%AI.Catalog).Find("MyApp.Skill.CreatePR")
 Write entry.type, ": ", entry.name, !   // skill: MyApp.Skill.CreatePR
```

<a id="BAIHUB_tools"></a>

### 2.7 Tools

A tool is an instance of `%AI.Tool` whose methods an agent can call to help form its response. InterSystems IRIS provides some utility tools for interacting with SQL (`%AI.Tools.SQL`), the file system (`%AI.Tools.FileSystem`), and the shell (`%AI.Tools.ShellTools`), but you can also define your own tools.

> [!NOTE]
> Agents can only see the return values of tools and cannot, for example, inspect the contents of an `Output` argument. You should write new tools with this in mind, but if you have existing business-logic code that uses `Output` arguments, you can wrap them in the tool body and extract the result before returning it to your agent. For details, see [Reusing Existing Classes and Methods as Tools](#BAIHUB_tools_wrapping).

The simplest way to create tools is by extending `%AI.Tool` and defining methods (which will be called as tools) in the class body. This example defines a simple tool for counting the number of files in a directory. Each method becomes a tool with the same name as the method, and the method's documentation comment (`///`) becomes the tool's description, which tells the LLM what the tool does:

```objectscript
Class Sample.CountFiles Extends %AI.Tool
{
/// Returns the number of files in a directory.
ClassMethod CountFiles(path As %String) As %Integer
{
    Set dir = ##class(%File).NormalizeDirectory(path)
    Set res = ##class(%ResultSet).%New("%File:FileSet")
    Do res.Execute(dir, "*", , 0)
    Set count = 0
    While res.Next() { Set count = count + 1 }
    Return count
}
}
```

> [!NOTE]
> Typed tool parameters become JSON Schema properties, and any parameters without a default value are required. For details on how these types map to ObjectScript types, see [Tool Parameter Types](#BAIHUB_tools_parameters).

You can then register a tool or toolset with your [agent](#BAIHUB_agents) by passing its class name to `%AI.Agent.UseToolSet`. The agent will automatically use the tools when they're relevant to your request:

```objectscript
$$$ThrowOnError(agent.UseToolSet("Sample.CountFiles"))
Set session = agent.CreateSession()
Set response = agent.Chat(session, "How many files are in /home/testdir?")
Do ##class(%AI.System).RenderMarkdown(response.Content)
There are 3 files in the directory /home/testdir.
```

> [!NOTE]
> If you register multiple tools with the same name, only one of them is ever visible to the agent, subject to the following rules:

- If one tool comes from an [external MCP server](#BAIHUB_tools_toolsets_externalmcp) and the other does not, then the other tool takes precedence. Tools defined in InterSystems IRIS and built-in tools (`rust:` [URIs](#BAIHUB_tools_uris)) count as the same type.
- Otherwise, the one registered first takes precedence.

<a id="BAIHUB_tools_descriptions"></a>

#### 2.7.1 Tool Descriptions

While agents can already infer how to use a tool based on its method and parameter names, more detailed descriptions can help agents use the tools in more intelligent ways.

There are several kinds of tool descriptions and they can be used together in the same method:

- Comments — A natural-language description of how the tool works and what its parameters mean. For example:

  ```objectscript
  /// Calculate the result of a simple arithmetic expression.
  /// a is the left operand, op is the operator (+ - * /), b is the right operand.
  ClassMethod Calculate(a As %Numeric, op As %String, b As %Numeric) As %String { ... }
  ```

- `<Description>` elements — For a tool in a [toolset](#BAIHUB_tools_toolsets), a `<Description>` element in the `<Tool>` definition replaces the method's comment as the tool's description. This is useful when the method's comment is written for developers rather than for an LLM.
- `DESCRIPTION` parameters — A more formal way to describe parameters. This should be used together with a standard comment description; you cannot write a description of the tool itself using the `DESCRIPTION` parameter tag, so the following example uses both `DESCRIPTION` parameters and a comment for the method as a whole:

  ```objectscript
  /// Calculate the result of a simple arithmetic expression.
  ClassMethod Calculate(
      a As %Numeric(DESCRIPTION = "Left operand"),
      op As %String(DESCRIPTION = "Operator: + - * /"),
      b As %Numeric(DESCRIPTION = "Right operand")
  ) As %String { ... }
  ```

  Each `DESCRIPTION` parameter becomes the `description` field of that parameter in the tool's JSON schema. For example, the model sees the `a` parameter above as `{"type": "number", "description": "Left operand"}`.

The model sees two kinds of description for each tool. They come from different sources and do not affect each other:

- The tool description, which tells the model what the tool does and when to call it. If the tool's definition in a toolset has a `<Description>` element, that element is the tool description and the method's comment is ignored. Otherwise, the method's comment is used exactly as written, so write it for the LLM: say what the tool does, what it returns, and when the model should call it.
- The parameter descriptions, which come from `DESCRIPTION` parameters.

<a id="BAIHUB_tools_toolsets"></a>

#### 2.7.2 Toolsets

A toolset (`%AI.ToolSet`) bundles `%AI.Tool`s and other `%AI.ToolSet`s together into a convenient package. You can also apply [Policies](#BAIHUB_policies) to toolsets to control and monitor how its constituent tools are used.

> [!CAUTION]
> When toolset A `<Include>` toolset B, toolset A inherits the tools from toolset B, but not its policies.

For example, suppose you have two tools: one for getting the server time and one for counting the number of files in a directory:

```objectscript
Class Sample.GetServerTime Extends %AI.Tool
{
/// Gets the current server time.
ClassMethod GetServerTime() As %String
{
    Return $ZTIME($PIECE($HOROLOG,",",2),1)
}
}
```

```objectscript
Class Sample.CountFiles Extends %AI.Tool
{
/// Returns the number of files in a directory.
ClassMethod CountFiles(path As %String) As %Integer
{
    Set dir = ##class(%File).NormalizeDirectory(path)
    Set res = ##class(%ResultSet).%New("%File:FileSet")
    Do res.Execute(dir, "*", , 0)
    Set count = 0
    While res.Next() { Set count = count + 1 }
    Return count
}
}
```

You can compose these into a single toolset by extending `%AI.ToolSet` and including the class names of any combination of `%AI.Tool`s (or `%AI.ToolSet`s) in your `XData Definition`, which defines which tools are visible to the model:

```objectscript
Class Sample.SampleToolset Extends %AI.ToolSet
{
XData Definition [ MimeType = application/xml ]
{
<ToolSet Name="SampleToolset">
    <Description>General utilities</Description>
    <!-- Include separately defined %AI.Tool or %AI.ToolSet classes -->
    <Include Class="Sample.GetServerTime" />
    <Include Class="Sample.CountFiles" />
</ToolSet>
}
}
```

You can also include other `%AI.ToolSet` classes inside this toolset. For example, this toolset contains two tools for interacting with a simple log file: one tool returns the last `n` line in the file and another appends to it.

Because this reads and writes files, it also includes an [an authorization policy](#BAIHUB_policies):

```objectscript
Class Sample.LogUtils Extends %AI.ToolSet
{
XData Definition [ MimeType = application/xml ]
{
<ToolSet Name="LogUtils">
    <Policies>
        <!-- Ask for approval in the console before each tool call -->
        <Authorization Class="%AI.Policy.ConsoleAuth"/>
    </Policies>
    <Tool Name="TailFile" Method="TailFile"/>
    <Tool Name="AppendLine" Method="AppendLine"/>
</ToolSet>
}
/// Returns the last n lines of the text file at path.
ClassMethod TailFile(path As %String, n As %Integer = 10) As %String
{
    Set file = ##class(%Stream.FileCharacter).%New()
    $$$ThrowOnError(file.LinkToFile(path))
    Set count = 0
    While 'file.AtEnd {
        Set count = count + 1
        Set lines(count) = file.ReadLine()
        Kill lines(count - n)
    }
    Set result = ""
    For i = $SELECT(count > n: count - n + 1, 1: 1):1:count {
        Set result = result _ lines(i) _ $CHAR(10)
    }
    Return result
}
/// Adds line to the end of the text file at path, creating the file if needed.
ClassMethod AppendLine(path As %String, line As %String) As %String
{
    Set file = ##class(%Stream.FileCharacter).%New()
    $$$ThrowOnError(file.LinkToFile(path))
    Do file.MoveToEnd()
    Do file.WriteLine(line)
    $$$ThrowOnError(file.%Save())
    Return "Line added to "_path
}
}
```

To include this toolset, you can add it to the `XData Definition`. However, this only includes that toolset's tools, not its policies; this means that an agent that uses `Sample.SampleToolset` can call the tools of `Sample.LogUtils` without going through its authorization policy.

Because reading and writing to files is still a sensitive action, `Sample.SampleToolSet` should still have an authorization policy, so it is reapplied here:

```objectscript
Class Sample.SampleToolset Extends %AI.ToolSet
{
XData Definition [ MimeType = application/xml ]
{
<ToolSet Name="SampleToolset">
    <Description>General utilities</Description>
    <Policies>
        <!-- Add an authorization policy -->
        <Authorization Class="%AI.Policy.ConsoleAuth"/>
    </Policies>
    <Include Class="Sample.GetServerTime" />
    <Include Class="Sample.CountFiles" />
    <!-- Include the new LogUtils toolset -->
    <Include Class="Sample.LogUtils" />
</ToolSet>
}
}
```

You can then register these toolsets with `%AI.Agent.UseToolSet` just like you would a regular tool:

```text
Set sc = agent.UseToolSet("Sample.SampleToolset")
```

Not all tools available in a given toolset need to come from those included in the `XData Definition`; you can also define methods inside the `%AI.ToolSet` itself and then expose them to your model in the `XData Definition` using a `<Tool>` block.

In this example, `Sample.SampleToolset` defines a **GetDate** method and exposes it as **GetServerDate** to the model (though you can make the method name and exposed tool name match if you want):

```objectscript
Class Sample.SampleToolset Extends %AI.ToolSet
{
XData Definition [ MimeType = application/xml ]
{
<ToolSet Name="SampleToolset">
    <Description>General utilities</Description>
    <!-- Include separately defined %AI.Tool classes -->
    <Include Class="Sample.GetServerTime" />
    <Include Class="Sample.CountFiles" />
    <!-- Include a method defined inside this %AI.ToolSet -->
    <Tool Name="GetServerDate" Method="GetDate"/>
</ToolSet>
}
ClassMethod GetDate() As %String
{
    Return $ZDATE($PIECE($HOROLOG,",",1),1)
}
}
```

If your method's usage or behavior isn't obvious from its name, you can add a `<Description>`:

```xml
<Tool Name="GetServerDate" Method="GetDate">
 <Description>Returns the server date of the InterSystems IRIS instance.</Description>
</Tool>
```

<a id="BAIHUB_tools_toolsets_composition"></a>

**2.7.2.1 Tool Composition and Filtering**

By default, including a toolset means exposing all of its tools to the model. For example, if you `<Include>` a toolset A inside toolset B, all the tools exposed by toolset A will be visible to models that use toolset B. If you don't want to include all of the tools from toolset A, you can use a `<Filter>`.

Filters are defined in the `XData Definition` of the `%AI.ToolSet` and are applied during compile-time, so constructing tools on filters has no performance penalty.

To include a tool only if its name exactly matches a specified string, use `<Include Class=class Tool=string>`. In this example, the toolset `ReadOnlyOrders` only includes the **GetOrder** tool.

```xml
<ToolSet Name="ReadOnlyOrders">
    <!-- Only expose GetOrder, not CreateOrder, CancelOrder, etc. -->
    <Include Class="MyApp.OrderTools" Tool="GetOrder"/>
</ToolSet>
```

To match on a regular expression, use `<Include Class=classname Match=pattern>`. A partial match is sufficient for including the tool.

In this example, the `^Get` pattern includes all methods inside `MyApp.CustomerTools` that start with `Get`:

```xml
<ToolSet Name="GettersOnly">
    <!-- Include any tool whose name starts with "Get" -->
    <Include Class="MyApp.CustomerTools" Match="^Get"/>
</ToolSet>
```

In this example, the `^(Search|List)` pattern includes tools that start with either `Search` or `List`:

```xml
<ToolSet Name="SearchAndList">
    <!-- Include tools starting with "Search" OR "List" -->
    <Include Class="MyApp.ProductTools" Match="^(Search|List)"/>
</ToolSet>
```

When you need to match tools by more than one name pattern, add `<Filter>` children to your `<Include>` block. A tool will be included if it matches at least one filter. In this example, the `SelectedTools` toolset includes, from the `MyApp.InventoryTools` toolset, the methods **GetStockLevel**, **GetReorderPoint**, and any methods that begin with `List`:

```xml
<ToolSet Name="SelectedTools">
    <Include Class="MyApp.InventoryTools">
        <Filter Tool="GetStockLevel"/>
        <Filter Tool="GetReorderPoint"/>
        <Filter Match="^List"/>
    </Include>
</ToolSet>
```

You can also exclude tools from a composed toolset with `<Exclude>`. `<Exclude>` filters are applied after `<Include>` filters and use the same semantics (exact match, regular expression, child `<Filter>` blocks).

This example first includes all tools from `MyApp.DatabaseTools` and then removes all `Delete`, `Drop`, and `Truncate` methods:

```xml
<ToolSet Name="SafeTools">
    <Include Class="MyApp.DatabaseTools"/>
    <!-- Remove destructive operations -->
    <Exclude Match="^(Delete|Drop|Truncate)"/>
</ToolSet>
```

This example includes all tools from `MyApp.AdminTools` and then applies two exact filters to exclude **ResetAllUsers** and **WipeDatabase** and a regular expression filter to remove `Debug` methods:

```xml
<ToolSet Name="LimitedTools">
    <Include Class="MyApp.AdminTools"/>
    <Exclude>
        <Filter Tool="ResetAllUsers"/>
        <Filter Tool="WipeDatabase"/>
        <Filter Match="^Debug"/>
    </Exclude>
</ToolSet>
```

This example includes all tools from both `MyApp.OrderTools` and `MyApp.ProductTools` and then removes **DeleteOrder** from `MyApp.OrderTools`. Notice that this would not remove `MyApp.ProductTools.DeleteOrder`:

```
<ToolSet Name="CompositeTools">
    <Include Class="MyApp.OrderTools"/>
    <Include Class="MyApp.ProductTools"/>
    <!-- Remove Delete only from OrderTools, not from ProductTools -->
    <Exclude Class="MyApp.OrderTools" Tool="DeleteOrder"/>
```

<a id="BAIHUB_tools_toolsets_composition_requirements"></a>

```
</ToolSet>
```

**Tool Requirements**

When you `<Include>` a tool, you can add a `<Requirement>` block inside it. The information expressed in the `<Requirement>` is accessible to [authorization and audit policies](#BAIHUB_policies) through the `metadata` objects passed to their respective methods.

For example, suppose you add the following requirements when you include `%AI.Tools.SQL` in you toolset's `XData` `Definition`:

```xml
<Include Class="%AI.Tools.SQL">
    <Requirement Name="ReadOnly" Value="1"/>
    <Requirement Name="Role" Value="%All"/>
</Include>
```

This means that when a model attempts to use the `%AI.Tools.SQL` in a tool call, the `metadata` object would contain the following information (`origin_class` is added automatically):

```
{
    "ReadOnly" : "1",
    "Role" : "%All",
    "origin_class" : "%AI.Tools.SQL",
    "requires_auth" : false
}
```

> [!NOTE]
> The following values are reserved and included automatically in the requirement metadata and therefore should not be used for the `Name` attribute of a user-defined `<Requirement>`:

- `name` — The name of the tool. This is only included in `%CanList`, which, unlike `%CanExecute`, would not normally have a way to retrieve the tool name.
- `origin_class` — The class that the tool came from.
- `kind` — Included only for query tools. Its value is `"query"` for a tool created from a class query and `"inline_query"` for a tool defined with `<Query>` in a toolset.
- `requires_auth` — The value of the tool's [REQUIRESAUTH](#BAIHUB_tools_classproperties) parameter.

You can then use this data to enforce certain restrictions on the call or fine tune how you audit it. In the above example, the requirements express that the user running the agent should have the `%All` role and that the call should be a read-only operation, so you could examine `$ROLES` to verify that the caller has `%All` and use the `call` object (which, like `metadata` is passed to `%AI.Policy.Authorization.%CanExecute`) to verify that the operation is considered read-only.

<a id="BAIHUB_tools_toolsets_externalmcp"></a>

**2.7.2.2 External MCP**

You can include tools from an external Model Context Protocol (MCP) server by adding its connection information to a `%AI.ToolSet`. These tools are treated exactly like the tools you define in your own InterSystems IRIS instance and are therefore subject to all [policies](#BAIHUB_policies), [filtering, and composition rules](#BAIHUB_tools_toolsets_composition).

In a similar fashion as tools and toolsets, external MCP servers are added to a toolset with the `<MCP>` element in your toolset's `XData Definition`:

```objectscript
Class Sample.SampleToolset Extends %AI.ToolSet
{
XData Definition [ MimeType = application/xml ]
{
<ToolSet Name="SampleToolset">
    <MCP Name="ExternalUtilities">
        <Remote URL="http://localhost:8080/mcp"/>
    </MCP>
</ToolSet>
}
}
```

<a id="BAIHUB_tools_toolsets_externalmcp_local"></a>

This should not be confused with the act of [exposing your own tools to MCP clients](#BAIHUB_mcp).

**Local External MCP**

For local MCP, InterSystems IRIS starts the external MCP server as a child process and communicates with it with standard input/output. The basic form is:

```xml
<MCP Name="MyLocalMCP">
    <Stdio Executable="/path/to/external-mcp-binary">
    </Stdio>
</MCP>
```

If you want to pass arguments to the binary, use either or both of the following forms. If both are provided, `Args` come first:

- `<Stdio Args=>` — A string of arguments. You should only use this if your arguments do not contain spaces.
- `<Arg>` — A single argument passed to the binary in order from top to bottom. These are passed to the binary exactly as they are written, so this form supports spaces.

Here, the external MCP server is a binary `/usr/local/bin/mcp-server-filesystem` and it is given arguments using both `Args=` and `<Arg>`. The `<Env>` element, which passes on the `LOG_LEVEL` environment variable, also keeps the last argument whole:

```xml
<MCP Name="FileServer">
    <Stdio Executable="/usr/local/bin/mcp-server-filesystem" Args="--readonly --log-format json">
        <Arg>/data</Arg>
        <Arg>/path with spaces/tmp</Arg>
        <Env Name="LOG_LEVEL"/>
    </Stdio>
</MCP>
```

This produces the call:

```
/usr/local/bin/mcp-server-filesystem --readonly --log-format json /data "/path with spaces/tmp"
```

If you want to provide environment variables, use `<Env>`; barring some basic exceptions for system operation (see below), the child process is given its own clean environment and does not inherit environment variables from InterSystems IRIS.

For convenience, the following common environment variables are automatically inherited by the child process (if they are set): `PATH`, `HOME`, `USERPROFILE`, `TMPDIR`, `TEMP`, `TMP`, `LANG`, `LC_ALL`, `LC_CTYPE`, `USER`, `USERNAME`, `LOGNAME`, `TERM`, `COLORTERM`, `SHELL`, `SystemRoot`, `SystemDrive`, `WINDIR`, `COMSPEC`, `PROCESSOR_ARCHITECTURE`, `OS`, `NUMBER_OF_PROCESSORS`, `NODE_PATH`, `NODE_ENV`, `PYENV_ROOT`, `VIRTUAL_ENV`, `CONDA_DEFAULT_ENV`.

The value the child process receives from `<Env>` varies slightly based on whether you also provide a `Value`:

- `<Env Name="MyVar" Value="foo">` — `MyVar` has the value `foo`.
- `<Env Name="MyVar">` — `MyVar` inherits the value of `MyVar` in the InterSystems IRIS environment.

A `Value` can contain [placeholders](#BAIHUB_placeholders). This lets you refer to and use secrets without actually including them in your class definition.

This example sets the `ALLOWED_PATHS` (explicitly set) and `LOG_LEVEL` (inherited from the InterSystems IRIS environment) environment variables:

```xml
<MCP Name="FileServer">
    <Stdio Executable="/usr/local/bin/mcp-server-filesystem">
        <Env Name="ALLOWED_PATHS" Value="/data,/tmp"/>
        <Env Name="LOG_LEVEL"/>
    </Stdio>
</MCP>
```

You can also customize the execution command for different platforms by providing multiple elements in the same `<MCP>` block, differentiating them with the `Platform` attribute, which takes a regular expression. This regular expression matches on the platform information provided by `%AI.System.Platform`; if any part of the string matches, then that platform is used.

To retrieve the string that identifies your platform:

```objectscript
Write ##class(%AI.System).Platform()
windows 10.0.26100 x86_64
```

AI Hub uses the first matching platform, from top to bottom. An element with no `Platform` attribute acts as a wildcard and matches any platform, so this should be placed last as a default.

This example uses `Platform` to run different commands for Windows and macOS. The last entry does not specify a `Platform` and therefore matches for non-Windows and non-macOS platforms:

```objectscript
<MCP Name="FileServer">
    <Stdio Platform="windows" Executable="C:\tools\mcp-server-filesystem.exe">
        <Arg>C:\data</Arg>
    </Stdio>
    <Stdio Platform="macos" Executable="/opt/homebrew/bin/mcp-server-filesystem">
        <Arg>/Users/shared/data</Arg>
    </Stdio>
```

<a id="BAIHUB_tools_toolsets_externalmcp_remote"></a>

```xml
    <Stdio Executable="/usr/local/bin/mcp-server-filesystem">
        <Arg>/data</Arg>
    </Stdio>
</MCP>
```

**Remote External MCP**

To communicate with a remote MCP server, use `<Remote>`. The basic form is:

```objectscript
<MCP Name="RemoteServer">
    <Remote URL="protocol://host:port/path"/>
</MCP>
```

If you want to use HTTP, then the `URL` host must be either `localhost` or the loopback IP address:

```objectscript
<MCP Name="LoopbackServer">
    <Remote URL="http://localhost:8080/mcp"/>
</MCP>
```

All actual remote URLs (that is, connections to hosts besides `localhost` or the loopback address) must use HTTPS.

> [!NOTE]
> If you need to enable insecure remote HTTP access, you can instead register the server with a [tool URI](#BAIHUB_tools_uris) and set `allow_insecure_http`. This allows the connection, but logs a warning:

```objectscript
$$$ThrowOnError(agent.UseToolSet("mcp:remote:{""url"":""http://10.0.0.5:8080/mcp"",""allow_insecure_http"":true}"))
```

If your MCP server requires authentication, specify the `<AuthType>` and the relevant credentials. To keep secrets out of your class definitions, specify them with [placeholders](#BAIHUB_placeholders):

For basic authentication:

```xml
<MCP Name="BasicAuthServer">
    <Remote URL="https://mcp.example.com/mcp"
            AuthType="basic"
            Username="_SYSTEM"
            Password="@{env:MCP_PASSWORD}"/>
</MCP>
```

For a bearer token:

```xml
<MCP Name="SecureServer">
    <Remote URL="https://mcp.example.com/mcp"
            AuthType="bearer"
            Token="@{env:MCP_TOKEN}"/>
</MCP>
```

To provide credentials as part of an arbitrary header:

```xml
<MCP Name="ApiKeyServer">
    <Remote URL="https://mcp.example.com/mcp"
            AuthType="header"
            HeaderName="X-API-Key"
            HeaderValue="@{env:MCP_API_KEY}"/>
</MCP>
```

Like `<Stdio>`, `<Remote>` accepts a `Platform` attribute, so you can use different URLs and authentication methods on different platforms.

<a id="BAIHUB_tools_uris"></a>

#### 2.7.3 Tool URIs

In addition to a class name, `%AI.Agent.UseToolSet` accepts a *tool URI*, a string of the form `scheme:target` that identifies a tool provider. With a tool URI, you can register the built-in tools and [MCP servers](#BAIHUB_tools_toolsets_externalmcp) without defining a class:

```objectscript
$$$ThrowOnError(agent.UseToolSet("iris:%AI.Tools.SQL"))
$$$ThrowOnError(agent.UseToolSet("rust:hexdump"))
$$$ThrowOnError(agent.UseToolSet("mcp:stdio:npx @modelcontextprotocol/server-git"))
```

The following tool URIs are available:

- `iris:classname` — The tools of a `%AI.Tool` or `%AI.ToolSet` class, including the policies of a toolset. This is equivalent to specifying the class name by itself.
- `rust:filesystem:{"base_dir":"directory"}` — Read-only file tools (`read_directory`, `read_file`, `read_lines`, `glob_files`, and `grep_files`) that can access only *directory* and its contents. The `base_dir` setting is required.
- `rust:shell` — Tools that run shell commands (`bash`, `change_directory`, `get_working_directory`, `list_tasks`, `task_io`, and `terminate_task`). All of these tools except `get_working_directory` and `list_tasks` require an [authorization policy](#BAIHUB_policies_authorization) to approve each call.
- `rust:web_search`, `rust:web_search:brave`, `rust:web_search:bing` — A `web_search` tool that uses Brave Search (the default) or Bing. Set the `BRAVE_SEARCH_API_KEY` or `BING_SEARCH_API_KEY` environment variable, or specify an `api_key` setting.
- `rust:hexdump` — A `hexdump` tool that displays base64-encoded binary data as hexadecimal and ASCII.
- `mcp:stdio:command` — The tools of a [local MCP server](#BAIHUB_tools_toolsets_externalmcp_local) that AI Hub starts with *command*.
- `mcp:remote:url` — The tools of a [remote MCP server](#BAIHUB_tools_toolsets_externalmcp_remote) at *url*.

To configure a tool, append its settings to the URI as a JSON object. Use two quotation marks to escape them:

```objectscript
$$$ThrowOnError(agent.UseToolSet("rust:filesystem:{""base_dir"":""/data""}"))
$$$ThrowOnError(agent.UseToolSet("rust:web_search:bing:{""count"":3}"))
```

You can also register tools by calling **AddTool** on the agent's tool manager (`agent.ToolManager`) directly. **AddTool** accepts the same URIs, a `%DynamicObject` of the form `{"type": "scheme:target", "config": { ... }}`, or an instance of a tool class. Unlike **UseToolSet**, **AddTool** requires the scheme to determine the source of the tool. In general, you should prefer **UseToolSet** unless you need one of these other forms:

```objectscript
$$$ThrowOnError(agent.ToolManager.AddTool({"type": "rust:filesystem", "config": {"base_dir": "/data"}}))
```

<a id="BAIHUB_tools_wrapping"></a>

#### 2.7.4 Reusing Existing Classes and Methods as Tools

Rather than creating tools from scratch, it's often most convenient to reuse existing classes and their methods. Since tools are just methods, reusing existing classes is as simple as calling the existing method or instantiating the existing class from the body of your tool. This also gives you a good opportunity to manipulate the format of the output if, for example, you want the output to be JSON:

```objectscript
Class Sample.DataTools Extends %AI.ToolSet
{
    /// Delegates to Patient.SearchByName and returns JSON
    Method SearchPatients(name As %String) As %String
    {
        Set results = ##class(MyApp.Patient).SearchByName(name)
        Set output = []
        While results.%Next() {
            Do output.%Push({
                "id": (results.ID),
                "name": (results.Name),
                "dob": (results.DOB)
            })
        }
        Return output.%ToJSON()
    }
}
```

<a id="BAIHUB_tools_stateful"></a>

#### 2.7.5 Stateful Tools

If you need your tools to maintain state, you can either use the [STATEFUL](#BAIHUB_tools_classproperties) class property or define an instance method with `Method` (as opposed to a `ClassMethod`). AI Hub automatically creates a single instance of the tool class when the [session starts and keeps it alive](#BAIHUB_connectionpool) for the duration of the session.

The following tool models a simple notepad and stores notes in a `Property`:

```objectscript
Class Sample.Notepad Extends %AI.Tool
{
Property Notes As %String(MAXLEN = "");
/// Store a note for later retrieval in this session.
Method Remember(note As %String(DESCRIPTION="The note to store")) As %String
{
        Set ..Notes = ..Notes _ note _ $C(10)
        Return "Noted."
}
/// Recall all notes stored in this session.
Method Recall() As %String
{
        Return $SELECT(..Notes = "": "No notes stored yet.", 1: ..Notes)
}
/// Clear all stored notes.
Method Forget() As %String
{
        Set ..Notes = ""
        Return "Notes cleared."
}
}
```

Example chat:

```objectscript
$$$ThrowOnError(agent.UseToolSet("Sample.Notepad"))
Set response = agent.Chat(session, "Make a note to buy eggs.")
Set response = agent.Chat(session, "Note the weather (chilly).")
Set response = agent.Chat(session, "I forgot the milk, so add a note for that.")
Set response = agent.Chat(session, "What do my notes say?")
Do ##class(%AI.System).RenderMarkdown(response.Content)
Here are your notes:
1. Buy eggs
2. The weather is chilly
3. Buy milk
```

Instance methods of a tool class that a toolset [includes](#BAIHUB_tools_toolsets) work the same way: AI Hub creates one instance of the included class per session and uses it for all calls to that class's tools for the lifetime of that session.

<a id="BAIHUB_tools_sql"></a>

#### 2.7.6 SQL Tools

SQL tools are tools that let your agent query SQL tables with `SELECT`.

For demonstration purposes, most of the following examples in this section use this simple table:

```
| ID |      Name      |       Email       |
| -- | -------------- | ----------------- |
| 1  | Alice Johnson  | alice@example.com |
| 2  | Bob Smith      | bob@example.com   |
| 3  | Carol White    | carol@example.com |
| 4  | April May      | april@example.com |
```

To reproduce this table in your instance:

```objectscript
Do $SYSTEM.SQL.Execute("CREATE TABLE users.customers (ID INTEGER IDENTITY, Name VARCHAR(100), Email
VARCHAR(255))")
Do $SYSTEM.SQL.Execute("INSERT INTO users.customers VALUES ('Alice Johnson', 'alice@example.com')")
Do $SYSTEM.SQL.Execute("INSERT INTO users.customers VALUES ('Bob Smith', 'bob@example.com')")
Do $SYSTEM.SQL.Execute("INSERT INTO users.customers VALUES ('Carol White', 'carol@example.com')")
Do $SYSTEM.SQL.Execute("INSERT INTO users.customers VALUES ('April May', 'april@example.com')")
```

**2.7.6.1 %AI.Tools.SQL**

AI Hub SDK provides the `%AI.Tools.SQL` tool for querying tables in your InterSystems IRIS instance.

The following example uses the predefined `%AI.Tools.SQL` tool:

```objectscript
Set agent = ##class(%AI.Agent).%New(provider)
Set agent.Model = "gpt-4"
Set agent.SystemPrompt = "You are a helpful assistant."
Set sc = agent.UseToolSet("%AI.Tools.SQL")
Set session = agent.CreateSession()
Set response = agent.Chat(session, "Query users.customers.")
Do ##class(%AI.System).RenderMarkdown(response.Content)
Here are the customers:
1. Customer ID: 1, Name: Alice Johnson, Email: alice@example.com
2. Customer ID: 2, Name: Bob Smith, Email: bob@example.com
3. Customer ID: 3, Name: Carol White, Email: carol@example.com
4. Customer ID: 4, Name: April May, Email: april@example.com
```

`%AI.Tools.SQL` gives your model very broad access to your database's tables. If you want this access to be more granular or structured, you can define your own query.

<a id="BAIHUB_tools_sql_classqueries"></a>

**2.7.6.2 Class Queries**

To use a class query, simply define a `Query` inside a `%AI.Tool` or `%AI.ToolSet`:

```objectscript
Class Sample.CustomerQuery Extends %AI.Tool
{
    /// Returns customer information from the users.customers table
    Query getCustomerInfoByName(Name As %String) As %SQLQuery [ SqlProc ]
    {
        SELECT *
        FROM users.customers
        WHERE Name = :Name
    }
}
```

Register it with your agent:

```objectscript
Set sc = agent.UseToolSet("Sample.CustomerQuery")
Set response = agent.Chat(session, "Give me information about the customer Alice Johnson")
Do ##class(%AI.System).RenderMarkdown(response.Content)
Here is the information I found for Alice Johnson:
- ID: 1
- Name: Alice Johnson
- Email: alice@example.com
```

When a toolset [includes](#BAIHUB_tools_toolsets) a `%AI.Tool` class, the class's queries are included along with its methods.

<a id="BAIHUB_tools_sql_inline"></a>

**2.7.6.3 Inline Queries**

`%AI.ToolSet` lets you define SQL queries directly in its `XData Definition` using a `<Query>` block and expose it as a tool. For details on `%AI.ToolSet`, see [Toolsets](#BAIHUB_tools_toolsets).

The following example creates a query and exposes it as the tool `getCustomerInfoByName`:

```objectscript
Class Sample.InlineSQL Extends %AI.ToolSet
{
XData Definition [ MimeType = application/xml ]
{
    <ToolSet Name="InlineSQL">
        <Query Name="getCustomerInfoByName"
            Description="Returns customer information from the users.customers table"
            Arguments="name As %String"
            MaxRows="20">
        SELECT *
        FROM users.customers
        WHERE Name = :name
        </Query>
    </ToolSet>
}
}
```

Register it with your agent:

```objectscript
Set sc = agent.UseToolSet("Sample.InlineSQL")
Set response = agent.Chat(session, "Give me information about the customer April May")
Do ##class(%AI.System).RenderMarkdown(response.Content)
Here is the information I found about April May:
- ID: 4
- Name: April May
- Email: april@example.com
```

**2.7.6.4 Dynamic SQL**

To create a dynamic SQL tool, create a method in `%AI.Tool` or `%AI.ToolSet` that constructs the query and returns the result.

Create a method that performs a dynamic SQL query:

```objectscript
Class Sample.DynamicSQL Extends %AI.Tool
{
/// Queries the users.customers table for customers with the specified name.
ClassMethod QueryCustomers(Name As %String) As %DynamicArray
{
    Set customers = []
    Set statement = ##class(%SQL.Statement).%New()
    $$$ThrowOnError(statement.%Prepare("SELECT ID, Name, Email FROM users.customers WHERE Name = ?"))
    Set result = statement.%Execute(Name)
    If result.%SQLCODE < 0 {
        $$$ThrowStatus($$$ERROR($$$SQLError, result.%SQLCODE, result.%Message))
    }
    While result.%Next() {
        Do customers.%Push({"ID": (result.%Get("ID")), "Name": (result.%Get("Name")), "Email":
(result.%Get("Email"))})
    }
    Return customers
}
}
```

Register it with your agent:

```text
Set sc = agent.UseToolSet("Sample.DynamicSQL")
Set session = agent.CreateSession()
Set response = agent.Chat(session, "Get me information about the customer Bob Smith")
Do ##class(%AI.System).RenderMarkdown(response.Content)
Here is the information I found about the customer named Bob Smith:
- ID: 2
- Name: Bob Smith
- Email: bob@example.com
```

<a id="BAIHUB_tools_rag"></a>

#### 2.7.7 Smart Discovery*

In cases where your agent has access to many tools (that is, more than 10), it can be useful to enable smart discovery. This feature lets your agent query for tools. This reduces the size of the prompt and gives your agent a more focused set of tools to choose from:

```objectscript
// Enable Smart Discovery
$$$ThrowOnError(agent.ToolManager.EnableSmartDiscovery())
```

With smart discovery enabled, the model gets a `search_tools` tool. If the agent has 10 or fewer tools, the model also sees all of them, as usual, and therefore smart discovery has no effect. If it has more than 10, the model sees only `search_tools` and uses that tool to find the others.

The model can call `search_tools` with a description of what it needs and choose which tool to call from the results.

Smart discovery requires the fast-embed model, which AI Hub retrieves from Hugging Face. If for some reason it can't retrieve this model, attempting to enable smart discovery will cause an error (`<%AICore>SmartDiscoveryUnavailable`).

> [!NOTE]
> Smart discovery replaces any manual [discovery policy](#BAIHUB_policies_discovery).

<a id="BAIHUB_tools_parameters"></a>

#### 2.7.8 Tool Parameter Types

Tool parameter types are translated from their ObjectScript types to a JSON Schema before being passed to your agent. While not strictly required, it's best practice to include ObjectScript type information in your tool definitions, especially

<a id="GENSYM__1"></a>

for custom types, to give your agent as much information as possible about how to call your tool.

The following table shows mapping between ObjectScript types and their JSON Schema representations for primitive types:

**Table 2–1:Tool Parameter Type Mappings**

| ObjectScript Type | JSON Schema |
| --- | --- |
| %String | {"type": "string"} |
| %Integer | {"type": "integer"} |
| %Float, %Numeric,<br>%Double | {"type": "number"} |
| %Boolean | {"type": "boolean"} |
| %Date | {"type": "string", "format": "date"} |
| %Time | {"type": "string", "format": "time"} |
| %TimeStamp | {"type": "string", "format": "date-time"} |
| %DynamicObject | {"type": "object"} |
| %DynamicArray | {"type": "array", "items": {"type": "string"}} (see %DynamicArray) |
| %Stream.GlobalCharacter | {"type": "string"} |
| %Stream.GlobalBinary | {"type": "string", "contentEncoding": "base64"} |
| Circular type<br>references | {"type": "object"} |
| List of Class* | {"type": "array", "items": { ...schema... }} |
| Array of Class* | {"type": "object", "additionalProperties": { ...schema... }} |

The following example illustrates this mapping; when a parameter is typed to a concrete ObjectScript class (`%Persistent`, `%SerialObject`, or `%RegisteredObject`), the schema is built automatically from the type information provided by your class definition.

In this example, the **FindNearby** method takes as argument an instance of `MyApp.Address`:

```objectscript
/// Find businesses within the radius (in miles) of the specified address
Method FindNearby(address As MyApp.Address, radiusMiles As %Float) As %DynamicArray { ... }
```

Suppose that `MyApp.Address` is defined as:

```objectscript
Class MyApp.Address Extends %RegisteredObject
{
    Property Street As %String;
    Property City As %String;
    Property ZipCode As %String;
}
```

The agent therefore interprets the parameter `address As MyApp.Address` with the following JSON Schema:

```json
{
    "type": "object",
    "properties": {
      "Street": {"type": "string"},
      "City":   {"type": "string"},
      "ZipCode": {"type": "string"}
    }
}
```

**2.7.8.1 %JSON.Adaptor***

If a parameter's type extends `%JSON.Adaptor`, the schema respects its JSON configuration:

- `%JSONFIELDNAME` — The JSON Schema uses the remapped field name (as opposed to the property name).
- `%JSONINCLUDE = "none"` or `"outputonly"` — The property is excluded from the JSON Schema.

For example, `MyApp.Product` extends `%JSON.Adaptor` and indicates that `ProductId` should be included in the JSON schema as `id` and that `InternalCostCode` should be excluded entirely:

```objectscript
Class MyApp.Product Extends (%RegisteredObject, %JSON.Adaptor)
    {
        Property ProductId As %Integer(%JSONFIELDNAME = "id");
        Property Name As %String;
        Property InternalCostCode As %String(%JSONINCLUDE = "none"); // hidden from the LLM
    }
```

The model sees the following schema:

```json
{"type": "object", "properties": {"id": {"type": "integer"}, "Name": {"type": "string"}}}
```

<a id="BAIHUB_tools_parameters_dynamicarray"></a>

**2.7.8.2 %DynamicArray**

For `%DynamicArray` parameters, add the `ELEMENTTYPE` schema hint to the parameter to indicate what the array contains. If you exclude this hint, the JSON schema is `{"type": "array", "items": {"type": "string"}}`, an array of strings.

In this example, `ELEMENTTYPE` indicates that the contents of the `items %DynamicArray` are of type `MyApp.OrderItem`:

```objectscript
ClassMethod MyMethod(
    customerId As %Integer(DESCRIPTION = "Customer ID"),
    items As %DynamicArray(ELEMENTTYPE = "MyApp.OrderItem", DESCRIPTION = "Items to order")
) As %String { ... }
```

<a id="BAIHUB_tools_classproperties"></a>

#### 2.7.9 Tool Class Parameters

`%AI.Tool` and `%AI.ToolSet` have class-level parameters that control how the tool is used and behaves:

- `REQUIRESAUTH` — Boolean, whether the tool requires an [authorization policy](#BAIHUB_policies_authorization) to approve the tool call. If `1`, then every tool in the class returns an access-denied error unless it includes an authorization policy that explicitly allows the call. Use this parameter for any class whose methods perform destructive operations. For example:

  ```objectscript
  Class MyApp.DatabaseAdmin Extends %AI.Tool
      {
          /// All tools in this class require authorization policy approval.
          Parameter REQUIRESAUTH As BOOLEAN = 1;
          /// Drop a database table. Requires explicit admin authorization.
          ClassMethod DropTable(tableName As %String) As %String { ... }
          /// Truncate all rows. Requires explicit admin authorization.
          ClassMethod TruncateTable(tableName As %String) As %String { ... }
      }
  ```

- `DISCOVERYLIMIT` — String, the name of an ancestor class whose methods should also be exposed as tools. By default, [tool discovery](#BAIHUB_discovery) exposes only the methods defined in the class itself; inherited methods are not tools. For example, if you have a subclass `Derived` and a superclass `Base`, the methods of `Base` are not tools of `Derived` unless you set this parameter to `Base`. The methods of all classes in the hierarchy from `Derived` up to that class are then exposed:

  ```objectscript
  Class MyApp.Derived Extends MyApp.Base
      {
          /// Also expose the tools defined in MyApp.Base.
          /// Methods from classes above MyApp.Base are not included.
          Parameter DISCOVERYLIMIT = "MyApp.Base";
          ClassMethod MyNewTool() As %String { ... }
      }
  ```

- `STATEFUL` — Boolean, whether the class maintains state. By default, class methods are stateless and [instance methods are stateful](#BAIHUB_tools_stateful). Adding the `STATEFUL` class parameter overrides this automatic detection, letting you make class methods stateful or instance methods stateless. Note that stateful classes require a persistent session connection. For example:

  ```objectscript
  Class MyApp.GlobalCounter Extends %AI.Tool
      {
          /// This class uses globals, so all tools require session affinity.
          Parameter STATEFUL As BOOLEAN = 1;
          ClassMethod Increment(by As %Integer = 1) As %Integer
          {
              Set ^MyApp.Counter = $GET(^MyApp.Counter) + by
              Return ^MyApp.Counter
          }
      }
  ```

- `QUERYMAXROWS` — Integer, the maximum number of rows that a [class query tool](#BAIHUB_tools_sql_classqueries) in this class returns (default: `100`).
- `TIMEOUT` — String, the time limit for tool calls for this class. You can use strings like `"90s"`, `"5m"`, and `"1h"`, or an integer for seconds. In a toolset, an individual `<Tool>` can override it with a `Timeout` attribute. For example:

  ```
  <Tool Name="SlowReport" Method="SlowReport" Timeout="10m"/>
  ```

  This parameter applies only to tool calls made by MCP clients through [the InterSystems IRIS MCP server](#BAIHUB_mcp), which otherwise applies its own default timeout (60 seconds). It has no effect on tool calls made by an agent in ObjectScript.

  ```objectscript
  Class MyApp.Tools.Reports Extends %AI.Tool
      {
          /// This class's tools may take up to 5 minutes.
          Parameter TIMEOUT As STRING = "5m";
          ClassMethod SlowReport() As %DynamicObject { ... }
      }
  ```

<a id="BAIHUB_tools_codec"></a>

#### 2.7.10 Custom Codec Hooks*

`%AI.Tool` (and by extension, its subclasses like `%AI.ToolSet`) have two methods, `%AI.Tool.%Decode` and `%AI.Tool.%Encode`, that let you control how complex arguments from the LLM are decoded before they are passed to your method, and how return values are encoded before they are sent back to the LLM. You can override these methods in your own tools to support more advanced use cases that involve manipulating arguments and return values.

**2.7.10.1 Decoding Arguments**

`%AI.Tool.%Decode` is called (by `%AI.Tool.%Invoke`) when the argument (`argname`) is a concrete InterSystems IRIS class (and whose class name is given by `cls`); that is, not a scalar value, `%DynamicObject`, `%DynamicArray` or collection. The default implementation creates a new instance of the specified `cls` and populates it with the values given by the JSON value specified by `input`:

```
Method %Decode(
    toolname As %String,   // Name of the tool being invoked
    argname  As %String,   // Name of the argument being decoded
    cls      As %String,   // Fully-qualified target class name
    input    As %Any       // Raw JSON value from the LLM (%DynamicObject)
) As %Any
```

You can override this method to perform pre-processing, validation, or per-tool dispatch.

In this example, `%Decode` logs the arguments before delegating to the default implementation given by its superclass (`%AI.Tool`):

```objectscript
Method %Decode(toolname As %String, argname As %String, cls As %String, input As %Any) As %Any
{
    // Log all inbound complex arguments
    Do ##class(MyApp.ToolLog).LogArg(toolname, argname, input.%ToJSON())
    // Delegate to default behaviour
    Return ##super(toolname, argname, cls, input)
}
```

This example shows how to provide a custom mapping for a particular tool and argument name. Here, the model calls the **PlaceOrder** tool with `sku` in the `input` JSON, but the concrete InterSystems IRIS object expects a `ProductCode` instead. Common reasons this mismatch might occur include:

- If the user provides the input JSON object with mismatched fields for the relevant tool call in the chat. In this case, the user provides `sku` and `qty` instead of a `MyApp.OrderItem` object.
- If the output of one tool call does not match the expected input of the next tool call. In this case, the user might have said "purchase milk" in the chat, which would require the model to first call the **ListProducts** tool which might then return fields that don't match the input of **PlaceOrder**.

For tool calls that don't use this combination (that is, **PlaceOrder** with an `item` argument), `%Decode` uses the default implementation:

```objectscript
Method %Decode(toolname As %String, argname As %String, cls As %String, input As %Any) As %Any
{
    If (toolname = "PlaceOrder") && (argname = "item") {
        // Custom mapping: LLM sends "sku" but the class property is "ProductCode"
        Set obj = ##class(MyApp.OrderItem).%New()
        Set obj.ProductCode = input.sku
        Set obj.Quantity    = input.qty
        Return obj
    }
    Return ##super(toolname, argname, cls, input)
}
```

> [!NOTE]
> This goal of this example is to demonstrate how `%AI.Tool.%Decode` works and how to use its arguments. In general, if the names of the fields match up intuitively as they do here, the model should be able to do the mapping automatically. You should use `%AI.Tool.%Decode` for more unintuitive mappings.

**2.7.10.2 Encoding Return Values**

`%AI.Tool.%Encode` is called (by `%AI.Tool.%Invoke`) after the tool's underlying method returns. `%Encode` returns scalars, `%DynamicObject`s, and `%DynamicArray`s unchanged; InterSystems IRIS objects are serialized to `%DynamicObject`s.

```
Method %Encode(
    toolname As %String,   // name of the tool that was invoked
    rv       As %Any       // raw return value from the tool method
) As %Any
```

You can override this method to perform additional processing on the return values before they're returned to the model.

In this example, `%Encode` first calls its default implementation and then wraps it in a `%DynamicObject` that contains additional metadata about the call (the tool that was called and the timestamp):

```objectscript
 Method %Encode(toolname As %String, rv As %Any) As %Any
 {
     // Wrap the result in an envelope that includes metadata
     Set encoded = ##super(toolname, rv)
     If $ISOBJECT(encoded) && encoded.%IsA("%Library.DynamicAbstractObject") {
         Return {"tool": (toolname), "result": (encoded), "ts": ($ZDATETIME($HOROLOG, 3))}
     }
     Return encoded
 }
```

<a id="BAIHUB_policies"></a>

### 2.8 Policies*

Policies let you control and audit how toolsets are used by your agents. The types of policies are as follows:

- Authorization (`%AI.Policy.Authorization`) — Restricts who and under what conditions a tool can be run.
- Audit (`%AI.Policy.Audit`) — Logs tool executions.
- Discovery (`%AI.Policy.Discovery`) — Filters or adds to the list of tools that the model sees, at runtime.

> [!CAUTION]
> When toolset A `<Include>`s toolset B, toolset A inherits the tools from toolset B, but not its policies. For details, see [Toolsets](#BAIHUB_tools_toolsets).

The general procedure for implementing a policy is as follows:

1. Extend the policy type's associated abstract class.
2. Implement the methods of the superclass, which define how the policy behaves.
3. Attach the policy to either your agent's `%AI.ToolMgr` or declaratively specify the policy in your `ToolSet` definition:

  To attach the policy to your agent's `%AI.ToolMgr` at runtime (which applies to all of that agent's tools):

  ```objectscript
  $$$ThrowOnError(agent.ToolManager.SetAuthPolicy(##class(MyApp.AuthPolicy).%New()))
  $$$ThrowOnError(agent.ToolManager.SetAuditPolicy(##class(MyApp.AuditPolicy).%New()))
  $$$ThrowOnError(agent.ToolManager.SetDiscoveryPolicy(##class(MyApp.DiscoveryPolicy).%New()))
  ```

  To declaratively attach the policy to a `%AI.ToolSet`, create a `<Policies>` block in its `XData Definition`. The following example attaches the [predefined](#BAIHUB_policies_predefined) `%AI.Policy.ConsoleAuth` and `%AI.Policy.ConsoleAudit` policies to a toolset:

  ```objectscript
  Class Sample.AuthToolSet Extends %AI.ToolSet
  {
  XData Definition [ MimeType = application/xml ]
  {
  <ToolSet Name="SampleToolset">
      <Description>General utilities</Description>
      <!-- Include separately defined %AI.Tool classes -->
      <Include Class="Sample.GetServerTime" />
      <Policies>
          <!-- Prompt user for approval in console for each tool call -->
          <Authorization Class="%AI.Policy.ConsoleAuth"/>
          <!-- Print tool call in console -->
          <Audit Class="%AI.Policy.ConsoleAudit"/>
      </Policies>
  </ToolSet>
  }
  }
  ```

  For details on how toolset- and `ToolMgr`-level policies interact, see [Policy Composition](#BAIHUB_agents_policies_composition).

<a id="BAIHUB_policies_predefined"></a>

#### 2.8.1 Predefined Policies

InterSystems IRIS predefines some policy classes for auditing common use cases. In particular:

- `%AI.Policy.SystemAudit` — Writes to the audit log when a tool in this toolset is called. `%System/%MCP/ToolCall` must be enabled.
- `%AI.Policy.SystemDiscovery` — Writes to the audit log when tool discovery is performed on this toolset. `%System/%MCP/ToolDiscovery` must be enabled.

To use these predefined policies, specify their class names in the toolset's `<Policies>` block:

```
XData Definition [ MimeType = application/xml ]
{
<ToolSet Name="AuditedToolSet">
  <Policies>
    <Audit Class="%AI.Policy.SystemAudit"/>
    <Discovery Class="%AI.Policy.SystemDiscovery"/>
  </Policies>
</ToolSet>
}
```

AI Hub also includes two predefined policies for usage in the console. For an example of their usage, see [Quickstart](#BAIHUB_quickstart):

- `%AI.Policy.ConsoleAuth` — Authorization policy; user approval (`Y`es/`n`o/`A`lways for this session) from the console before calling a tool.
- `%AI.Policy.ConsoleAudit` — Audit policy; outputs information about the tool call to the console.

<a id="BAIHUB_policies_authorization"></a>

#### 2.8.2 Authorization Policies

An authorization policy is any class that extends `%AI.Policy.Authorization`. These let you control both whether the model can see the tool and how the tool behaves when it's called.

The `%AI.Policy.Authorization.%CanList` method determines whether agents can see a tool. To allow the agent to see the tool, return `1` and `0` otherwise. It takes the following arguments:

- `toolref` — The reference under which the tool was registered, such as the [tool URI](#BAIHUB_tools_uris) `iris:%AI.Tools.SQL`. This identifies the registration, which can provide many tools, rather than an individual tool; treat it as an opaque string and do not parse it.
- `metadata` — A `%DynamicObject` containing the tool's metadata, including the name of the tool (`name`) and any [`<Requirement>`](#BAIHUB_tools_toolsets_composition_requirements) from the `<Include>` that added the tool. You can use this data to verify whether, for example, the caller has the roles that a requirement specifies.

If your agent can see the tool, then your agent can attempt to call it. When it does so, `%AI.Policy.Authorization.%CanExecute` determines how the tool behaves. It receives the `toolref`, the `call`, and the tool's `metadata`, and you can use these to determine if the tool call should succeed (return `$$$OK`) or not (return an error):

- `call` — A `%DynamicObject` containing information about the call. It contains:
  - `id` — A unique identifier. Changes to this value are ignored.
  - `name` — The name of the tool. To redirect the call to a different tool, change this value.
  - `arguments` — A `%DynamicObject` of the arguments of the call. To change the arguments that the tool receives, modify this object in place.
  - `extra` — Additional metadata for the call, if any, such as "thinking" data from the model. Changes to this value are ignored.
- `metadata` — A `%DynamicObject` containing the tool's [`<Requirement>`](#BAIHUB_tools_toolsets_composition_requirements) and the `requires_auth` key. To get the name of the tool, use `call.name`.

The above information can be used to determine whether the call should be allowed, disallowed, or allowed with some modification, depending on what you return:

- An error status, such as `$$$ERROR($$$AICoreToolAccessDenied, "reason")` — The agent cannot make the tool call. Denials are passed to the `%LogDenial` method of the [audit policy](#BAIHUB_policies_audit).
- `$$$OK` — The agent can make the tool call, possibly with modifications. To modify the call before giving your approval, change `call.name` or the contents of `call.arguments` (for example, `Set call.arguments.path =` `"/safe/path"`) and then return `$$$OK`.

In this example, `Sample.AI.Policies.PathSanitizerPolicy` implements an authorization policy that restricts and modifies the file paths allowed in tool calls. A tool that uses this policy:

- Must only use paths that match the specified `AllowedPath` prefixes.
- Assuming the path does match, the policy sanitizes the path with `%Library.File.NormalizeFilename` and then overwrites the path in the tool call's arguments before giving the caller approval.

```objectscript
Include %AI
/// Sample authorization policy that restricts file access to allowed paths
/// This example demonstrates how to implement security policies for file operations
Class Sample.AI.Policies.PathSanitizerPolicy Extends %AI.Policy.Authorization
{
/// List of allowed path prefixes
Property AllowedPath As list Of %String(MAXLEN = "");
/// If true, deny access to paths not in AllowedPath list
Property Strict As %Boolean;
Method %CanExecute(toolref As %String, call As %DynamicObject, metadata As %DynamicObject) As %Status
{
    // call.arguments is a %DynamicObject
    // Edit it to change what the tool receives
    Set args = call.arguments
    Return:'$ISOBJECT(args) $$$OK
    // Check for path parameter
    If args.%IsDefined("path") {
        Set path = args.path
        Set allowed = 0
        // Check if path starts with an allowed prefix
        For i=1:1:..AllowedPath.Count() {
            Set allowedPrefix = ..AllowedPath.GetAt(i)
            If $EXTRACT(path, 1, $LENGTH(allowedPrefix)) = allowedPrefix {
                Set allowed = 1
                Quit
            }
        }
        If 'allowed && ..Strict {
            Return $$$ERROR($$$AICoreToolAccessDenied, "Path not in allowed list: "_path)
        }
        // Sanitize path (remove relative components)
        Set sanitized = ##class(%File).NormalizeFilename(path)
        If sanitized '= path {
            Set args.path = sanitized
        }
    }
    Return $$$OK
}
}
```

<a id="BAIHUB_policies_audit"></a>

#### 2.8.3 Audit Policies

An audit policy is a class that extends `%AI.Policy.Audit`. Its `%AI.Policy.Audit.%LogExecution` method lets you log the activity of a tool call, including whether the call succeeded, the tool name, ID, arguments, and whatever it returned; this data is contained in its arguments:

- `call` — A `%DynamicObject` containing the call as the model requested it, before any authorization policy modified it. It contains:
  - `id` — A unique identifier.
  - `name` — The name of the tool that the model originally attempted to call. To find out which tool actually ran, use `result.tool_name`.
  - `arguments` — A `%DynamicObject` of the call's original arguments, before any authorization policy modified them.
- `metadata` — A `%DynamicObject` containing the toolset's [`<Requirement>`](#BAIHUB_tools_toolsets_composition_requirements).
- `result` — A `%DynamicObject` containing the results of the call. If there was an error, this is `null`. Otherwise, it contains:
  - `tool_name` — The name of the tool that was actually called. This can differ from `call.name` if the [authorization policy gave its approval but modified the call to use a different tool](#BAIHUB_policies_authorization).
  - `result_json` — A JSON string containing the result of the call.
  - `display_text` — The text written by the tool to `stdout`, if any.
- `duration` — How long it took, in milliseconds, to finish execution.
- `status` — The `%Status` of the call, either `$$$OK` if the call succeeded or an error if it failed.

In this example, each entry in the audit log is represented by an instance of `MyApp.ToolAuditLog`. `MyApp.DatabaseAudit` implements the `%AI.Policy.Audit.%LogExecution` method to create instances of `MyApp.ToolAuditLog` and record details of the tool execution to its properties:

```objectscript
Class MyApp.DatabaseAudit Extends %AI.Policy.Audit
{
Method %LogExecution(call As %DynamicObject, metadata As %DynamicObject, result As %DynamicObject,
duration As %Integer, status As %Status) As %Status
{
    Set log = ##class(MyApp.ToolAuditLog).%New()
    Set log.Timestamp = $ZDATETIME($HOROLOG, 3)
    Set log.ToolName = call.name
    Set log.Arguments = $SELECT($ISOBJECT(call.arguments): call.arguments.%ToJSON(), 1: call.arguments)
    Set log.Success = $$$ISOK(status)
    Set log.DurationMs = duration
    // result is null if the tool call failed
    If $ISOBJECT(result) {
        Set resultJson = result."result_json"
        Set log.ResultSize = $LENGTH(resultJson)
        Set log.ResultPreview = $EXTRACT(resultJson, 1, 200)
    }
    If $$$ISERR(status) {
        Set log.Error = $SYSTEM.Status.GetErrorText(status)
    }
    Do log.%Save()
    Return $$$OK
}
}
```

> [!NOTE]
> `result` is null if the tool call failed; verify it with `$ISOBJECT` before you use it.

If an [authorization policy](#BAIHUB_policies_authorization) denies a call, the tool does not run and `%LogExecution` is not called, and the denial is passed to the audit policy's `%LogDenial` method, which takes the following arguments:

- `call` — The tool call.
- `metadata` — The tool's metadata.
- `status` — The error status returned by the authorization policy's `%CanExecute` method.

Implementing `%LogDenial` is optional. For example, add the following method to `MyApp.DatabaseAudit` to record denied calls in the same log:

```objectscript
Method %LogDenial(call As %DynamicObject, metadata As %DynamicObject, status As %Status) As %Status
{
    Set log = ##class(MyApp.ToolAuditLog).%New()
    Set log.Timestamp = $ZDATETIME($HOROLOG, 3)
    Set log.ToolName = call.name
    Set log.Arguments = $SELECT($ISOBJECT(call.arguments): call.arguments.%ToJSON(), 1: call.arguments)
    Set log.Success = 0
    Set log.Error = $SYSTEM.Status.GetErrorText(status)
    Do log.%Save()
    Return $$$OK
}
```

<a id="BAIHUB_policies_discovery"></a>

#### 2.8.4 Discovery Policies

When you make a request to an agent the prompt includes, in addition to your natural-language question, a catalog of tools. This catalog is populated by both tools explicitly assigned to your agent (for example, with `agent.UseToolSet("MyTools.SimpleTools")`) and the tools dynamically constructed by your discovery policy, if any. Discovery policies let you dynamically construct a set of tools from non-tool classes and methods without compile-time registration.

A discovery policy is a subclass of `%AI.Policy.Discovery` that implements the following methods:

- `%Resolve` — Populates the tool catalog.
- `%Execute` — Called when the agent wants to execute a particular tool made available by this policy. Because the tools created by this discovery policies involve non-tool types, this method performs the work involved with actually executing the method and then returns the results to the agent.

[This example class](https://github.com/intersystems/Samples-AIHub/blob/main/objectscript/cls/Sample/AI/Policies/ClassQueryDiscovery.cls) creates a discovery policy `ClassQueryDiscovery` that dynamically adds tools that perform class queries to the agent's catalog.

`%Resolve` constructs a tool for each class query in the specified classes and pushes it to the catalog, including the tool name, description, and parameters. It uses helper methods of `%AI.Tool.Schema` and `%AI.Tools.SQL` to build the parameter and result schemas. It also creates an internal record of tools (`ToolMap`) so the discovery policy knows which tools it's responsible for executing.

`%Execute` is called when the agent actually wants to call a particular tool. This method checks (with the `ToolMap` created by `%Resolve`) whether it's responsible for executing the tool and then performing the action advertised by the tool. Again, these tools execute a class query, so your implementation of `%Execute` performs the "work" involved with doing the query and then returns the result to the agent.

From the agent's perspective, these dynamically constructed class query tools behave like any other tool in its catalog.

To use the policy, instantiate it. Recall that this particular discovery policy involves constructing class queries and presenting them to the agent as tools, so the instance is created with a comma-delimited string of the classes to query:

```objectscript
Set policy = ##class(Sample.AI.Policies.ClassQueryDiscovery).%New("Example.Order,Example.Product")
```

You can then attach the policy to your agent's `ToolManager` (this disables [Smart Discovery](#BAIHUB_tools_rag)):

```objectscript
$$$ThrowOnError(agent.ToolManager.SetDiscoveryPolicy(policy))
```

<a id="BAIHUB_policies_examples"></a>

#### 2.8.5 Example Policies

In addition to the examples below, InterSystems IRIS provides the `%AI.Policy.ConsoleAuth` and `%AI.Policy.ConsoleAudit` classes.

In this example, the agent has access to a set of tools for reading and writing to the filesystem: `read_file`, `delete_file`, `write_file`, and `append_file`. To restrict the agent to read operations, `MyApp.ReadOnlyPolicy` implements the `%CanExecute` method to prevent agents from using write-related tools by verifying their names (which are known to users ahead of time):

```objectscript
Class MyApp.ReadOnlyPolicy Extends %AI.Policy.Authorization
    {
        Method %CanExecute(toolref As %String, call As %DynamicObject, metadata As %DynamicObject) As
 %Status
        {
            // Extract tool name (toolref identifies the registration, not the tool)
            Set toolName = call.name
            // Deny all write/delete operations
            If (toolName = "delete_file") ||
               (toolName = "write_file") ||
               (toolName = "append_file") {
                Return $$$ERROR($$$AICoreToolAccessDenied, "Write operations not allowed in read-only
 mode")
            }
            Return $$$OK
        }
    }
```

Rather than checking tool names, a single authorization policy can decide for each tool based on the [`<Requirement>`](#BAIHUB_tools_toolsets_composition_requirements) of the `<Include>` that added the tool. In this example, `MyApp.HubTools` includes a set of public tools with no requirements and a set of administrative tools that require the `MyApp_Admin` role:

```objectscript
Class MyApp.HubTools Extends %AI.ToolSet
{
XData Definition [ MimeType = application/xml ]
{
<ToolSet Name="HubTools">
    <Policies>
        <Authorization Class="MyApp.RolePolicy"/>
    </Policies>
    <!-- Public tools: no requirement -->
    <Include Class="MyApp.PublicTools"/>
    <!-- Administrative tools: available only to users with the MyApp_Admin role -->
    <Include Class="MyApp.AdminTools">
        <Requirement Name="RequiredRole" Value="MyApp_Admin"/>
    </Include>
</ToolSet>
}
}
```

`MyApp.RolePolicy` reads the `RequiredRole` requirement from the tool's `metadata`. If the current user does not hold that role, the policy hides the tool from the model and refuses any call to it:

```objectscript
Class MyApp.RolePolicy Extends %AI.Policy.Authorization
{
/// Hide tools whose RequiredRole the current user does not hold.
Method %CanList(toolref As %String, metadata As %DynamicObject) As %Boolean
{
    Return ..HasRequiredRole(metadata)
}
/// Refuse calls to tools whose RequiredRole the current user does not hold.
Method %CanExecute(toolref As %String, call As %DynamicObject, metadata As %DynamicObject) As %Status
{
    If '..HasRequiredRole(metadata) {
        Return $$$ERROR($$$AICoreToolAccessDenied, "Role required: "_metadata.%Get("RequiredRole"))
    }
    Return $$$OK
}
/// Returns 1 if the tool has no RequiredRole or the current user holds that role.
ClassMethod HasRequiredRole(metadata As %DynamicObject) As %Boolean
{
    Set required = metadata.%Get("RequiredRole")
    If required = "" Return 1
    Return (","_$ROLES_",") [ (","_required_",")
}
}
```

For an example of an audit policy, see [Audit Policies](#BAIHUB_policies_audit).

<a id="BAIHUB_agents_policies_composition"></a>

#### 2.8.6 Policy Composition

Policies can be defined at two levels:

- Global — Attached to the agent's tool manager (`agent.ToolManager`, an instance of `%AI.ToolMgr`), and therefore applies to all of that agent's tools.
- ToolSet — Defined in the `%AI.ToolSet`, and therefore applies only to the tools in that `ToolSet`.

The behavior of these composed policies varies based on the policy type:

- Authorization — Both the global-level and ToolSet-level policy must allow the execution of the tool. The global-level policy is applied first.
- Audit — Both the global-level and ToolSet audit policies take effect. The global-level policy is applied first.
- Discovery — The ToolSet-level discovery policy has priority over the global-level policy. The ToolSet-level policy is applied first.

The execution order matters when a policy modifies a call. A rewrite of a call is applied once, and the other policies then check the rewritten call; for example, if the global authorization policy rewrites a call's arguments, the toolset-level authorization policy checks the rewritten arguments. The order is also useful for debugging policies at a particular level if, for example, it's not clear which policy is or isn't taking effect when you see a certain behavior.

For example, the following agent has a global authorization policy and a global audit policy, and also uses the `MyApp.HubTools` toolset from [Example Policies](#BAIHUB_policies_examples), which defines its own authorization policy:

```objectscript
Set agent = ##class(%AI.Agent).%New(provider)
// Global policies apply to all of the agent's tools
$$$ThrowOnError(agent.ToolManager.SetAuthPolicy(##class(MyApp.ReadOnlyPolicy).%New()))
$$$ThrowOnError(agent.ToolManager.SetAuditPolicy(##class(MyApp.DatabaseAudit).%New()))
// MyApp.HubTools adds MyApp.RolePolicy for its own tools
$$$ThrowOnError(agent.UseToolSet("MyApp.HubTools"))
```

When the model calls one of the tools in `MyApp.HubTools`, the following happens:

1. `MyApp.ReadOnlyPolicy` (global) checks the call.
2. `MyApp.RolePolicy` (toolset) checks the call.
3. If both policies allow the call, the tool runs. Otherwise, the tool does not run, and the call fails by returning an error and the refusing policy.
4. `MyApp.DatabaseAudit` (global) logs the call with either `%LogExecution` if the call succeeded or with `%LogDenial` if the policy denied. If the toolset also defined an audit policy, that policy would log the call next.

A call to a tool outside `MyApp.HubTools` is checked only by the global policies.

<a id="BAIHUB_auditing"></a>

### 2.9 Auditing

In addition to the auditing performed by [audit policies](#BAIHUB_policies_audit), InterSystems IRIS also performs its own auditing when certain events occur. These are all enabled by default; to change these settings, go to **System > Security Management > System** **Audit Events** in the Management Portal.

- `%System/%MCP/ToolDiscovery` — Triggered during tool discovery and includes the timestamp, username, roles, tool name, tool description, tool provider, and the tool's [`REQUIRESAUTH`](#BAIHUB_tools_classproperties).
- `%System/%MCP/ToolCall` — Triggered when a tool is called and includes the tool name, authorization policies, a timestamp of the call, and the user's username and roles. Note that this does not include the tool's arguments as they might contain sensitive information; this should be implemented by [audit policies](#BAIHUB_policies_audit).
- `%System/%MCP/Login` — Triggered during login attempts to an MCP server endpoint and includes the standard login metadata, such as the user, roles, and timestamp of the attempt.

<a id="BAIHUB_skills"></a>

### 2.10 Skills*

A `%AI.Agent.Skill` is a reusable prompt with optional helper methods. You can create a skill by extending `%AI.Agent.Skill` and then defining its properties in `XData` blocks. These properties include:

- `Parameter TOOLS` — A comma-separated list of `ToolSet` classes that help the agent perform the skill.
- `XData SUMMARY` — A YAML-formatted specification of the skill:
  - `name` — The name of the skill.
  - `description` — The skill's description.
  - `parameters` — The parameters that should be passed to the skill.
  - `tags` — Keywords related to the skill.
- `XData INSTRUCTIONS` — A system prompt for the skill.

After creating a skill, you can add it to your agent at any time using `%AI.Agent.UseSkill`.

> [!NOTE]
> "Adding" a skill to an agent is different from "activating" a skill. Adding a skill to an agent (using `%AI.Agent.UseSkill`) only exposes that skill's metadata. It's up to the agent to decide (like with tool calls) when the chat context requires an added skill to be activated and used (that is, added to the prompt and its tools made callable).

You can use `%AI.Agent.Session.AvailableSkills` to see which skills have been added to the agent and `%AI.Agent.Session.ActiveSkills` to see which skills have been activated. This can be useful for debugging and logging:

```objectscript
 // Skills registered on this session, whether activated or not
 Set available = session.AvailableSkills
 Set iter = available.%GetIterator()
 While iter.%GetNext(.i, .skill) { Write skill.name, " -- ", skill.description, ! }
 // Skills the model has actually activated so far
 Set active = session.ActiveSkills
 Set iter = active.%GetIterator()
 While iter.%GetNext(.i, .skill) { Write skill.name, " activated at ", skill.activated_at, !
}
```

The following is an example of a very simple skill to demonstrate how to set the various properties and how to create helper methods. When a skill is used by an agent, these helper methods appear to them tools. This particular skill prompts the agent to echo back the user's input with a word count.

Create the `Echo` tool:

```objectscript
Class Sample.Echo Extends %AI.Tool
{
/// Echoes back the provided string.
ClassMethod Echo(message As %String) As %String
{
    Return message
}
}
```

Refer to the `Echo` tool in the skill definition (`TOOLS`):

```objectscript
Class Sample.Skill Extends %AI.Agent.Skill
{
```

```objectscript
/// Previously defined %AI.Tool or %AI.ToolSet classes
Parameter TOOLS = "Sample.Echo";
/// YAML metadata for this skill
XData SUMMARY [ MimeType = "text/yaml" ]
{
name: echo
description: Echo back the user's request
}
/// SubAgent instructions (markdown format)
XData INSTRUCTIONS [ MimeType = "text/markdown" ]
{
You are an echo assistant. When the user provides input, echo back the original message.
}
/// Optional: Another helper method
Method CountWords(text As %String) As %Integer
{
    Set words = $LENGTH($ZSTRIP(text, "<>W"), " ")
    Return words
}
}
```

Example chat:

```objectscript
Set agent = ##class(%AI.Agent).%New(provider)
Set sc = agent.UseSkill("Sample.Skill")
Set response = agent.Chat(session, "Hello world")
Do ##class(%AI.System).RenderMarkdown(response.Content)
Hello world
Set response = agent.Chat(session, "How many words did I use?")
Do ##class(%AI.System).RenderMarkdown(response.Content)
You used 2 words.
```

This example is a document summarization skill. Notice that this skill does not contain any helper functions and instead uses the [`Sample.FileSystemTools`](#BAIHUB_agent_declarative) tool to let the agent retrieve files from the filesystem and summarize them:

```objectscript
Class Sample.SummarizeDocument Extends %AI.Agent.Skill
{
    /// ToolSet classes whose tools this skill contributes (comma-separated)
    Parameter TOOLS = "Sample.FileSystemTools";
    XData SUMMARY [ MimeType = "text/yaml" ]
    {
name: summarize-document
description: Summarize a document from the filesystem. Returns a concise summary.
tags:
  - summarization
  - documents
    }
    XData INSTRUCTIONS [ MimeType = "text/markdown" ]
    {
## Document Summarization
When asked to summarize a document:
1. Read the file using the filesystem tools.
2. Produce a clear, concise summary under 200 words.
3. Focus on key points and main conclusions.
    }
}
```

To prompt the agent with the skill, use `%AI.Agent.UseSkill`:

```objectscript
// Create the provider and agent
set config = ##class(%DynamicObject).%New()
set key = "sk-..."
do config.%Set("api_key", key)
set provider = ##class(%AI.Provider).Create("openai", config)
Set agent = ##class(%AI.Agent).%New(provider)
Set agent.Model = "gpt-4"
Set agent.Temperature = 0.3
// Prompt the agent with a skill
$$$ThrowOnError(agent.UseSkill("Sample.SummarizeDocument"))
// Create a session and interact with the agent
Set session = agent.CreateSession()
Set response = agent.Chat(session, "What is your prompt?")
Do ##class(%AI.System).RenderMarkdown(response.Content)
My prompt is to summarize a provided document succinctly and accurately.
This includes reading the file, creating a clear, concise summary under 200 words,
and focusing on key points and main conclusions.
Set response = agent.Chat(session, "Summarize the content of /vanka.txt")
Do ##class(%AI.System).RenderMarkdown(response.Content)
Vanka, a character from Anton Chekhov's story, writes a desperate letter to his grandfather,
detailing the harsh conditions of his life as an abused and hungry orphan.
He implores his grandfather to rescue him and cherishes his concertina, not wanting it to be given
away.
The tragedy is in the delivery; Vanka, not knowing how to properly address the letter, simply
writes, "To grandfather in the village." This makes it unlikely the letter will ever reach its
destination. Despite this, Vanka falls asleep with dreams fueled by hope.
```

<a id="BAIHUB_skills_md"></a>

#### 2.10.1 Markdown Skills

Because skills are declarative and use a consistent YAML structure for their definitions, AI Hub includes a method for importing and exporting skills as simple Markdown files so they can be easily shared.

To export an existing skill, use `%AI.Agent.Skill.ExportSkill`, specifying a path to a directory, a path to a file, or a stream:

```objectscript
// Create an instance of the skill
Set skill = ##class(Sample.SummarizeDocument).%New()
// Export to a directory
// This exports the skill to /opt/skills/summarize-document/SKILL.md
Set path = skill.ExportSkill("/opt/skills")
// Export to a file
// This exports the skill to /opt/skills/summarize-document.md
Set path = skill.ExportSkill("/opt/skills/summarize-document.md")
// Export to a stream
Set stream = ##class(%Stream.GlobalCharacter).%New()
Do skill.ExportSkill(stream)
```

To import a skill, use `%AI.Agent.Skill.GetSkillFromURI`, specifying a URI (local or remote):

```objectscript
// From a directory
Set skillFromDirectory = ##class(%AI.Agent.Skill).GetSkillFromURI("file:///opt/skills/summarize")
// From a file path
Set skillFromFile = ##class(%AI.Agent.Skill).GetSkillFromURI("file:///opt/skills/summarize-document.md")
// From a git repository
Set skillFromRemote = ##class(%AI.Agent.Skill).GetSkillFromURI("https://github.com/myorg/skills",
"summarize")
```

You can then use the skill with `%AI.Agent.UseSkill`, specifying the `%AI.Agent.Skill` instance returned by **GetSkillFromURI**:

```objectscript
$$$ThrowOnError(agent.UseSkill(skillFromFile))
```

<a id="BAIHUB_skills_conversation"></a>

#### 2.10.2 Adding Skills Mid-Conversation

You can call `%AI.Agent.UseSkill` at any time, including during an ongoing chat session. If the agent's current session (that is, the one most recently returned by `%AI.Agent.CreateSession` or [restored](#BAIHUB_agent_sessions_persistence) with `agent.Session = ...`) is still active, call `%AI.Agent.UseSkill` to immediately make that skill available to it in the current conversation.

```objectscript
 Set session = agent.CreateSession()
// Add the skill after after session creation
 $$$ThrowOnError(agent.UseSkill("Sample.SummarizeDocument"))
 Set response = agent.Chat(session, "Summarize the content of /the-nose.txt")
```

> [!NOTE]
> If an agent has multiple active sessions, only the session most recently created or reconnected one is updated with the skill. Newly created sessions with that agent will also have access to the skill. Older sessions will not have access to the skill until you call `%AI.Agent.UseSkill` again while that session is current.

<a id="BAIHUB_subagents"></a>

### 2.11 Sub-Agents*

The InterSystems IRIS AI Hub provides an agent-nesting mechanism for implementing the recursive language model (RLM) pattern. This allows agents ("parents") to break tasks down hierarchically and delegate these subtasks to more specialized sub-agents. You can configure these sub-agents independently of their parent agent with their own system prompts, tools, and conversation contexts.

Sub-agents inherit, on creation (`%AI.Agent.CreateSubAgent`), the model settings and tool policies of their parent agent:

- `Provider`
- `Model`
- `Temperature`
- `MaxIterations`
- `AutoCompactOnTokenLimit`

Sub-agents can also spawn their own sub-agents for further delegation.

The goal of this delegation is to prevent polluting the parent agent's conversation context; by creating agents for certain types of tasks, you can dedicate that sub-agent's conversation context to solving that particular problem. This generally leads to better results for both the task and subtask.

**WARNING!** Manage your nesting carefully and monitor your costs; deep nesting can be expensive. In general, you

should not exceed 2 or 3 layers of nesting.

To create a sub-agent, call the parent agent's `%AI.Agent.CreateSubAgent` method with the sub-agent's system prompt. The sub-agent inherits the following from its parent:

- `Provider` — The parent's provider instance, which the sub-agent shares, so the sub-agent does not open another connection to the LLM.
- `Model`, `Temperature`, `MaxIterations`, and `AutoCompactOnTokenLimit` — The parent's values when you call **CreateSubAgent**. Later changes to the parent do not affect the sub-agent.
- The [authorization, audit, and discovery policies](#BAIHUB_policies) attached to the parent's tool manager, so a policy that restricts the parent also restricts its sub-agents.

Everything else starts with its default value. In particular:

- The sub-agent has no tools until you register them; the parent's tools and toolsets are not inherited.
- The sub-agent has no skills and no session.
- `CachingEnabled` has its default value (`1`).
- If you do not specify a system prompt, the sub-agent has none; it does not inherit the parent's.

For example:

```objectscript
// Create parent agent
Set config = ##class(%DynamicObject).%New()
Set key = "sk-..."
Do config.%Set("api_key", key)
Set provider = ##class(%AI.Provider).Create("openai", config)
Set agent = ##class(%AI.Agent).%New(provider)
Set agent.Model = "gpt-4"
Set agent.SystemPrompt = "You are a helpful assistant."
Set agent.Temperature = 0.3
// Create a sub-agent that shares the parent's provider (no extra API connection)
// Prompt the sub-agent differently
Set subagent = agent.CreateSubAgent("You are a creative poet. Write short, beautiful poems.")
// Add tools specific to this sub-agent's role
$$$ThrowOnError(subagent.UseToolSet("Sample.SimpleTools"))
// Run the sub-agent
Set session = subagent.CreateSession()
Set response = subagent.Run(session, "Write a haiku.")
```

<a id="BAIHUB_placeholders"></a>

### 2.12 Placeholders

A placeholder is a string that refers to a value stored in a different location that gets expanded into that stored value when it's needed. You can also think of it as a macro. It has the following form:

```
@{source:key}
```

Where:

- `source` — The source of the value. This can be one of:
  - `env` — An environment variable.
  - `config` — A configuration in the Config Store.
  - `wallet` — A secret in the secure wallet.
- `key` — The name of the key in the specified `source` that identifies the stored value.

  The value of `key` varies depending on the `source`:

  - `env` — The name of the environment variable. On Linux and macOS, `key` is case-sensitive.
  - `config` — The fully qualified name of the configuration, in the form `Area.Type[.Subtype].Name`, such as `AI.LLM.ProductionLLM`. For details, see [Config Store Integration](#BAIHUB_agent_declarative_configstore).
  - `wallet` — The secret in the form `CollectionName.SecretName`.

You can manually expand a placeholder string with `%AI.Utils.SettingStore.Expand`:

```objectscript
WRITE ##class(%AI.Utils.SettingStore).Expand("@{env:example}")
```

These placeholders are compatible with the following locations:

- `%AI.Agent` class parameters `APIKEY` and `PROVIDERCONFIG`. `PROVIDERCONFIG` is the [recommended way to configure agents in production](#BAIHUB_config_store_overview).
- The `settings %DynamicObject` provided to `%AI.Provider.Create`.
- In the `%AI.ToolSet` XML, values for `<MCP>`-related elements:
  - For `<Stdio>` — `Executable`, `Args`, `<Arg>`
  - For `<Env>` — `Value`
  - For `<Remote>` — `URL`, `Token`, `Username`, `Password`, `HeaderName`, `HeaderValue`

> [!NOTE]
> While the `env` source is always available, the `config` and `wallet` sources must be registered with each process before use.

    Creating an `%AI.Agent` or `%AI.ToolMgr` instance registers them automatically, but if a process calls `%AI.Provider.Create` or `%AI.Utils.SettingStore.Expand` with a `config` or `wallet` placeholder before creating either, the call fails with a `<%AICore>SettingUnknownPrefix` error. In that case, register the sources first:

    ```objectscript
    $$$ThrowOnError(##class(%AI.Utils.SettingStore).RegisterDefaults())
    Set provider = ##class(%AI.Provider).Create("openai", {"api_key":
    "@{wallet:MySecrets.OpenAIKey}"})
    ```

    `%AI.Utils.SettingStore.RegisterDefaults` is idempotent.

To better illustrate where placeholders work, the following examples show how to use placeholders in their compatible locations using the `@{env:example}` placeholder for most of the values.

In a `%AI.Agent`:

```objectscript
Class MyApp.PlaceholderAgent Extends %AI.Agent
{
Parameter PROVIDERCONFIG = "@{config:AI.LLM.SampleProviderConfig}";
/// Expanded (only used if PROVIDERCONFIG does not include api_key)
Parameter APIKEY = "@{env:example}";
}
```

In the `settings` object used to create a `%AI.Provider`:

```objectscript
Set provider = ##class(%AI.Provider).Create("openai", {
    "api_key":  "@{env:example}",
    "base_url": "@{env:example}",
    "extra_config": { "user": "@{env:example}" }
})
```

In a `%AI.ToolSet` for [external MCP](#BAIHUB_tools_toolsets_externalmcp):

```objectscript
Class MyApp.PlaceholderDemo Extends %AI.ToolSet
{
XData Definition [ MimeType = application/xml ]
{
<ToolSet Name="PlaceholderDemo">
  <MCP Name="StdioServer">
    <Stdio Executable="@{env:example}" Args="--root @{env:example}">
      <Arg>--token</Arg>
      <Arg>@{env:example}</Arg>
      <Env Name="EXAMPLE_VAR" Value="@{env:example}"/>
    </Stdio>
  </MCP>
  <MCP Name="RemoteBearer">
    <Remote URL="https://@{env:example}/mcp" AuthType="bearer"
            Token="@{env:example}"/>
  </MCP>
  <MCP Name="RemoteBasic">
    <Remote URL="@{env:example}" AuthType="basic"
            Username="@{env:example}" Password="@{env:example}"/>
  </MCP>
  <MCP Name="RemoteHeader">
    <Remote URL="@{env:example}" AuthType="header"
            HeaderName="@{env:example}" HeaderValue="@{env:example}"/>
  </MCP>
</ToolSet>
}
}
```

<a id="BAIHUB_mcp"></a>

## 3 MCP Server

The Model Context Protocol (MCP) is a method for giving LLMs access to external systems and data. In the context of InterSystems IRIS, the MCP lets you expose tools and data in your InterSystems IRIS instance to your preferred models. Implementing this protocol is the `iris-mcp-server` binary, an MCP gateway that bridges LLM clients to InterSystems IRIS MCP server endpoints. These endpoints provide the tools to your agent.

> [!NOTE]
> In the InterSystems IRIS 2026.3 release, AI Hub functionality is only available from an [AI Hub-enabled kit](https://downloads.intersystems.com/) or container image. You can upgrade from a standard InterSystems IRIS installation to a kit with InterSystems IRIS AI Hub as normal for [Continuous Delivery releases](PAGE.md#PAGE_rel_streams_cdrestrict), but you cannot "downgrade" to a regular, non-AI Hub InterSystems IRIS installation afterwards.

Features marked with `*` (asterisk) are experimental and their APIs may change in a future release.

For additional examples, see the [Samples-AIHub](https://github.com/intersystems/Samples-AIHub) repository.

<a id="BAIHUB_mcp_quickstart"></a>

### 3.1 Quickstart - Local MCP (stdio)

The following procedure shows how to set up a local connection between an MCP client and **iris-mcp-server**, which connects that client to an MCP endpoint in InterSystems IRIS. This endpoint exposes an [ObjectScript method as a tool](#BAIHUB_sdk), which the MCP client can call to fulfill a request.

Connections between an MCP client and an InterSystems IRIS MCP endpoint are mediated by the **iris-mcp-server** binary included with your InterSystems IRIS installation:

1. Create a `%AI.Tool` or `%AI.ToolSet`:

  ```objectscript
  Class Sample.GetServerTime Extends %AI.Tool
  {
  /// Get the current server time.
  ClassMethod GetServerTime() As %String
  {
      Return $ZTIME($PIECE($HOROLOG,",",2),1)
  }
  }
  ```

  The tool takes its name from the method (`GetServerTime`) and its description from the comment above it. For more information about tools, see [AI Hub ObjectScript SDK](#BAIHUB_sdk).

2. Create an MCP service class, specifying the name of your tool. This allows your MCP client to use the tool when responding to requests:

  ```objectscript
  Class MyApp.MCP.MyService Extends %AI.MCP.Service
  {
    // Comma-delimited string of %AI.Tool or %AI.ToolSet names,
    // for example: "My.Tool,My.OtherTool,My.ToolSet"
      Parameter SPECIFICATION As STRING = "Sample.GetServerTime";
  }
  ```

3. Add an MCP server to your InterSystems IRIS and specify your service class:
  a. In the Management Portal, go to **System Administration > Security > Applications > MCP Servers**.
  b. Select **Create New MCP Server**, specifying the following:
    - **Name** — `/mcp/myservice`
    - **Namespace** — `USER`
    - **MCP Service Class** — `MyApp.MCP.MyService`
    - **Enable Service** — Select this option.
    - **Allowed Authentication Methods** — `Password`

      For details on authenticating MCP endpoints, see [MCP Server Endpoint Authentication](#BAIHUB_authentication_endpoint).

4. Configure **iris-mcp-server** to point to your InterSystems IRIS instance and its MCP server. The example below contains the contents of `config.toml`, a configuration file that specifies the InterSystems IRIS instance with `server` and the MCP endpoint with `endpoints`:

  ```
  # Connection method and information for the connection between
  # your MCP client and iris-mcp-server (which acts as a bridge between your client
  # and the MCP endpoint exposed by InterSystems IRIS)
  [mcp]
  transport = "stdio"
  [[iris]]
  # Arbitrary name for this block of InterSystems IRIS connection information
  name   = "local"
  # Server connection information: the host, superserver port, and the user that
  # iris-mcp-server (not the MCP client) authenticates as. This must be a
  # privileged gateway user, such as CSPSystem.
  server = { host = "localhost", port = 1972, username = "CSPSystem", password = "SYS" }
  # Connection pool
  pool   = { min = 2, max = 5 }
  # The MCP endpoints in InterSystems IRIS
  # The credentials specified for this endpoint are sent with each request
  # to determine the InterSystems IRIS user that executes the tool call.
  endpoints = [
    { path = "/mcp/myservice", username = "superuser", password = "SYS" },
  ]
  [logging]
  level  = "info"
  output = "file"
  file   = "/logs/iris-mcp.log"
  ```

  In this configuration:

  - The `[logging]` section describes how **iris-mcp-server** should handle logging. This example uses `output =` `"file"`, which is recommended for the `stdio` transport mode. For details, see [`stdio`](#BAIHUB_transport_stdio).
  - For demonstration purposes, this example includes plaintext credentials. You can replace these credentials with references to environment variables instead, for example `password = "@{env:MY_ENV_VAR}"` to get the password from a user-defined environment variable. For details, see [Credential Fields](#BAIHUB_mcp_config_creds).
  - This example `endpoints` entry includes a `username` and `password` because the MCP server endpoint was configured with the `Password` authentication method. For details on how to use other authentication methods, see [MCP Client Authentication to an MCP Server Endpoint](#BAIHUB_authentication_endpoint).
5. Start **iris-mcp-server**. This example uses the `stdio` transport mode, so you should configure your MCP client to run the following command to start **iris-mcp-server** on its own:

  ```text
  iris-mcp-server --config=/path/to/config.toml run
  ```

6. Restart your MCP client and try to ask it a question that requires the use of one of the tools that you defined. Your MCP client might prompt you to allow the use of the tool before answering your question.

  In this example, Claude Desktop uses the user-defined **GetServerTime** tool to get the time on the current instance. Tool names are given the MCP endpoint name as a prefix, so the MCP client in this example receives the tool `mcp_myservice_GetServerTime`:

  ```
  What's the current server time?
  The current InterSystems IRIS instance time is 1:35:56 PM.
  ```

<a id="BAIHUB_mcp_quickstart_remote"></a>

#### 3.1.1 Configuring Remote MCP (HTTP)

The [quickstart](#BAIHUB_mcp_quickstart) example configures an MCP client to communicate with a local **iris-mcp-server**. To connect your MCP client with a remote **iris-mcp-server**, you should instead use the [`http`](#BAIHUB_transport) or `https` transport modes.

This particular example covers `http`, so the connection between the MCP client and **iris-mcp-server** is not encrypted. For details on how to configure `https`, see [Using TLS](#BAIHUB_tls).

1. Suppose the machine running **iris-mcp-server** is reachable at host `example.com`. For `http`, add the following in your **iris-mcp-server** configuration file:

  ```
  [mcp]
  # iris-mcp-server binds to all interfaces on port 38991
  # Reachable by the client at http://iris-mcp-server-host:38991/mcp
  transport = "http"
  host = "0.0.0.0"
  port = 38991
  [[iris]]
  # Arbitrary name for this block of InterSystems IRIS connection information
  name   = "local"
  # Server connection information: the host, superserver port, and the user that
  # iris-mcp-server (not the MCP client) authenticates as. This must be a
  # privileged gateway user, such as CSPSystem.
  server = { host = "localhost", port = 1972, username = "CSPSystem", password = "SYS" }
  # Connection pool
  pool   = { min = 2, max = 5 }
  # The MCP endpoints in InterSystems IRIS
  # The credentials specified for this endpoint are sent with each request
  # to determine the InterSystems IRIS user that executes the tool call.
  endpoints = [
    { path = "/mcp/myservice" },
  ]
  [logging]
  level  = "info"
  output = "file"
  file   = "/logs/iris-mcp.log"
  ```

> [!NOTE]
> While not required, because this example binds to `0.0.0.0` rather than a loopback address, **iris-mcp-server** accepts requests with any `Host` or `Origin` header and logs a warning when it starts:

  ```
  WARN Host header validation is permissive (bind address '0.0.0.0' is not loopback).
  Ensure authentication is properly configured.
  To enforce a strict allowlist set [mcp] allowed_hosts in your config.
  WARN Origin header validation is permissive (bind address '0.0.0.0' is not loopback).
  Ensure authentication is properly configured.
  To enforce a strict allowlist set [mcp] allowed_origins in your config.
  ```

  To remove this warning, you can either bind to the loopback address or specify one or both of `allowed_hosts` and `allowed_origins` to only allow connections from clients with known `Host` and `Origin` headers:

  ```
  [mcp]
  allowed_hosts   = ["example.com", "example.com:38991"]
  allowed_origins = ["https://app.example.com"]
  ```

  For details, see [Allowed Hosts and Networks](#BAIHUB_transport_allowedhosts).

2. Start **iris-mcp-server**, specifying the configuration file:

  ```
  iris-mcp-server --config=/path/to/config.toml run
  ```

3. Configure your MCP client to connect to the host and port running **iris-mcp-server** and (because the InterSystems IRIS endpoint is configured for `Passwrod` authentication) to authenticate with the `Basic` HTTP authentication scheme, specifying the username and password of the InterSystems IRIS user that the MCP client should authenticate as.

<a id="BAIHUB_mcp_quickstart_mcpeditor"></a>

#### 3.1.2 MCP Editor*

The MCP Editor is an experimental Management Portal interface for composing existing tools, toolsets, and queries to make new toolsets and then using those toolsets to create an MCP service. To view it, on the **MCP Servers** page (**System** **Administration > Security > Applications > MCP Servers**), select either **Create New MCP Server** or an existing MCP server and then select **open toolset definition wizard**.

The general flow for using this interface is as follows:

1. In **General**, give your toolset a name and description. You can also choose to expose it as an MCP server endpoint.
2. In **Custom Tools** or **Toolsets** tabs, define your toolset or MCP server endpoint as a composition of existing tools and custom inline queries.
3. Select **Save** to save your toolset or MCP server endpoint.

In the **General** tab, you can give your toolset a name and description, and expose it as an MCP server:

- **Toolset Name** — The name of the toolset.
- **Toolset Class** — The name of the `%AI.ToolSet` class.
- **Description** — An optional description.
- **Expose as MCP Server** — Whether to use the toolset for a service class and expose it as an MCP server endpoint. Selecting this option creates both a `%AI.ToolSet` and `%AI.MCP.Service` subclass and uses it to create a new MCP server and also enables the **ToolSet** tab. Use this to define which roles or resources (if any) are required to access the endpoint.

  For example, if your **Toolset Name** is `SampleToolSet`:

  - Toolset subclass — `SampleToolSet.ToolSet`
  - MCP service subclass — `SampleToolSet.MCPService`

If you choose not to expose the toolset as an MCP server, selecting **Save** (only available after you add tools in the **Custom Tools** or **Toolsets** tabs) will instead only generate the toolset subclass.

In the **Toolsets** tab, you can associate this MCP server endpoint with an existing toolset. This tab is only available if you select **Expose as MCP Server**. **Add Toolset** lets you select one or more toolsets to associate with this MCP server endpoint. If you need more granularity than that, use **Custom Tools**.

> [!NOTE]
> In the current version of the MCP Editor, associating a toolset through the **Toolsets** tab alone is not enough to save it as an MCP endpoint; you must also use the **Custom Tools** tab to add tools. If you don't want to create new tools or a new toolset, you can use the **Custom Tools** tab, select an existing toolset, and **Copy** its tools.

Alternatively, you can also [create a service class manually](#BAIHUB_mcp_quickstart), specifying the tools in the `SPECIFICATION` class parameter as a comma-delimited string of toolset names. For example:

```objectscript
Class MySample.MCPService Extends %AI.MCP.Service
{
Parameter SPECIFICATION As STRING = "SampleToolSet.ToolSet,OtherSampleToolSet.ToolSet";
}
```

In the **Custom Tools** tab, you can create a custom toolset using a combination of existing tools. You can also use this interface to define new [inline queries](#BAIHUB_tools_sql_inline):

- **Import Tools From...** lets you define your new toolset as a composition of tools in existing classes.
  - **Copy from Existing MCP Toolset** — Imports tools from an existing `%AI.ToolSet`.
  - **Import from Existing Tool Class** — Imports tools from an existing `%AI.Tool`.

After you select a tool or toolset to import, you can use **Copy** (for toolsets) or **Discover Tools** (for tools) to get a list of tools to import. You can also provide a pattern to **Filter Mask** to filter for tools that match the pattern, which can be useful if you have an especially long list of tools.

- **Add Custom Query** lets you create a new SQL query as a tool:
  - **Query Name** — The name of the query.
  - **Description** — A description of what the query does. This can be useful for giving the agent additional context about the query, such as when it should be called, what its parameters mean, or how the data is formatted.
  - **SQL Query** — The SQL query with optional parameters. To add a parameter, select **Add Parameter** and specify its name and type.

    For example, if your query `getCustomer` is:

    ```sql
    SELECT ID, Name
    FROM Sample.Person
    WHERE ID = :customerId
    ```

    Then your parameter name would be `customerId` with type **integer**. This results in the [inline query](#BAIHUB_tools_sql_inline):

    ```sql
    XData Definition [ MimeType = application/xml ]
    {
    <ToolSet Name="ToolSet">
      <Query Name="getCustomer" Arguments="customerId As %Integer">
        SELECT ID, Name
    FROM Sample.Person
    WHERE ID = :customerId
      </Query>
    </ToolSet>
    }
    ```

<a id="BAIHUB_mcp_config"></a>

### 3.2 Configuring iris-mcp-server

The behavior and features of **iris-mcp-server** are determined by a combination of CLI flags, a `config.toml`, and its default settings. When the same value is specified in multiple locations, the setting with the highest priority applies:

1. CLI flag (highest)
2. `config.toml`
3. Default settings (lowest)

Environment variables do not override values in `config.toml` directly. To read a value from an environment variable, refer to it inside the file with `@{env:VAR}`; for details, see [Credential Fields](#BAIHUB_mcp_config_creds).

<a id="BAIHUB_mcp_config_creds"></a>

#### 3.2.1 Credential Fields

The **iris-mcp-server** configuration file accepts various formats for the value of credential fields:

- Literal — A string, such as `"CSPSystem"`.
- Environment variable — A string in the form `"@{env:CRED}"`, where `CRED` is an environment variable.

The credential fields in the **iris-mcp-server** configuration file are as follows:

- In `[[iris]] server`:
  - `username`
  - `password`
- In `[[iris]] endpoints`:
  - `username`
  - `password`
  - `bearer`
- In `[[mcp]] tls`:
  - `cert` — If you specify a literal string, then this must be the file path to a PEM certificate. If you specify an environment variable, then this must be the actual PEM content of the certificate.
  - `key` — If you specify a literal string, then this must be the file path to a PEM key. If you specify an environment variable, then this must be the actual PEM content of the key.

<a id="BAIHUB_mcp_config_example"></a>

#### 3.2.2 Configuration File Reference

```
# -- MCP Transport --
# Here, a single [mcp] table configures one iris-mcp-server listener. To run more
# than one listener from the same process (for example, a private loopback/stdio
# interface and a public HTTP interface) use an [[mcp]] array of tables instead.
[mcp]
transport  = "stdio"        # stdio | http | https
host       = "127.0.0.1"   # bind address for HTTP/HTTPS transports (default: 127.0.0.1)
                             # IPv6 literals are also accepted, e.g. "::1" or "::".
port       = 8080           # bind port
base_route = "/mcp"         # HTTP route prefix (default: /mcp)
# Display name for diagnostics (optional). Defaults to "{host}:{port}".
# Only necessary if you run more than one listener.
# name = "public"
# Restricts the listener to a subset of the [[iris]] backends (optional).
# If omitted, all [[iris]] backends are exposed.
# iris = ["production"]
# Specifies an allowlist for clients with the "Host" header for inbound
# HTTP/HTTPS requests (optional for loopback bindings). By default:
#   loopback bind (127.0.0.1) - only local connections accepted
#   public bind  (0.0.0.0)    - all Host values accepted (a warning is logged)
# Set to enforce a strict allowlist on a public server:
# allowed_hosts = ["mcp.example.com", "mcp.example.com:8080"]
# An IPv6 entry must be bracketed, e.g. "[2001:db8::1]:8443".
# Specifies an allowlist for clients with the "Origin" header for inbound
# HTTP/HTTPS requests (optional for loopback bindings). Requests without an
# Origin header are always accepted, with or without this setting.
# By default:
#   loopback bind (127.0.0.1): only the origin this listener itself serves
#                              (e.g. http://localhost:8080) is accepted.
#   public bind  (0.0.0.0):    all Origin values accepted (a warning is logged).
# allowed_origins = ["https://app.example.com"]
# Peer IP allow/deny lists, in CIDR notation (optional, IPv4 and IPv6 may be
# mixed freely). Enforced at TCP-accept time, before any HTTP/TLS handshake.
# Empty allowed_networks (the default) means all peers are allowed, subject
# to denied_networks; denied_networks always takes precedence.
# allowed_networks = ["10.0.0.0/8", "2001:db8::/32"]
# denied_networks  = ["10.0.5.0/24"]
# Require an Authorization header on every HTTP/HTTPS request before falling
# back to a configured "endpoints" credential (default: false).
# Only set to true if you want MCP clients to execute tools as the user
# specified by the credentials in [[iris]] endpoints.
# On a non-loopback bind, setting allow_anonymous = true also requires
# one of either allowed_hosts or allowed_origins to be set.
# allow_anonymous = false
# Maximum concurrently accepted TCP connections on this listener (HTTP/HTTPS
# only; default: 1024). Bounds file-descriptor/memory exhaustion from a
# connection flood (including Slowloris-style attacks).
# max_connections = 1024
# Maximum number of tools/call and initialize-triggered discovery requests
# this listener processes concurrently across all sessions (default: 128).
# Additional requests are rejected immediately rather than queuing, so a
# burst of concurrent requests can't drive unbounded load onto IRIS.
# max_concurrent_requests = 128
# Extra client request headers to forward to InterSystems IRIS
# aside from Authorization, which is always forwarded (default: none).
# Case insensitive.
# Forwarded values are passed to the MCP service class's OnAuthenticate().
# Read-only gateway headers (Such as Remote-User, HTTPS, Remote-Addr, Server-Name)
# are refused.
# forward_headers = ["X-API-Key"]
# TLS for the MCP HTTP transport (required when transport = "https")
# If you use an environment variable reference to specify cert or key,
# then the environment variable must contain the actual contents of the
# cert or key, not the path.
# [mcp.tls]
# cert = "/etc/certs/server.crt"             # path to PEM certificate
# key  = "/etc/certs/server.key"             # path to PEM private key
# -- InterSystems IRIS Servers --
# Use [[iris]] (double brackets), one entry per InterSystems IRIS instance.
# Multiple instances can be declared in the same file.
[[iris]]
name = "production"
# Superserver connection information and credentials.
# Credential fields accept a literal value or @{env:VAR}.
# If "host" refers to a remote host (as opposed to a loopback address)
# like it does here and allow_plaintext = false, then "tls" is also required
server = { host = "iris.example.com", port = 1972, username = "@{env:WEBGATEWAY_USER}", password =
"@{env:WEBGATEWAY_PASSWORD}" }
# Session pool for the InterSystems IRIS instance.
pool = { min = 2, max = 10 }
# MCP endpoint paths to expose on the InterSystems IRIS instance.
# Authentication options per endpoint:
#   username + password  ->  HTTP Basic (Authorization: Basic ...)
#   bearer               ->  Bearer token (Authorization: Bearer ...)
#   (no auth fields)     ->  unauthenticated endpoint (not recommended for production)
endpoints = [
  { path = "/mcp/myapp" },
  { path = "/mcp/secure", username = "@{env:APP_USER}", password = "@{env:APP_PASS}" },
  { path = "/mcp/api",    bearer = "@{env:token}" },
]
# Several of the settings below configure lengths of time.
# These accept various forms, such as "1h", "5m", "30s", "500ms"
# How often to retry after losing the connection (default: "30s").
reconnect_interval = "30s"
# How often to refresh the tool list.
tool_refresh_interval = "5m"
# Maximum bytes to accumulate from InterSystems IRIS for a single tool response (default: 10 MiB).
# Increase for tools that return very large payloads and decrease if your LLM has a
# small context window.
max_response_bytes = 10485760
# Maximum time to wait for a WebSocket session to open (default: "30s").
connect_timeout = "30s"
# Maximum time to wait for a tool call to complete once the connection is
# established (default: "60s").
request_timeout = "60s"
# How long a pooled WebSocket session may sit idle before it is closed (default: "5m").
idle_timeout = "5m"
# Maximum number of concurrent pooled sessions per (endpoint, auth_context) pair.
# Each OAuth user or opaque token gets its own pool up to this limit.
# Prevents runaway license consumption when many distinct identities are active.
# Default: The value of pool.max.
max_sessions_per_auth_context = 10
# Hard cap on total session lifetime, regardless of activity.
# When set, a session older than this is dropped the next time it becomes idle.
# max_age = "1h"
# TLS for the connection to this instance (optional).
# Including this field enables TLS. If omitted, iris-mcp-server uses plaintext.
# tls = {}                                         # system CA roots
# tls = { ca_cert = "/etc/certs/iris-ca.crt" }     # custom CA
# tls = { ca_cert = "/etc/certs/iris-ca.crt",      # mutual TLS
#          cert    = "/etc/certs/client.crt",
#          key     = "/etc/certs/client.key" }
# A plaintext connection (no tls) to a host other than localhost or a loopback
# address stops startup unless you opt in (default: false). See "wgproto TLS".
# allow_plaintext = false
# -- OAuth 2.1 Authorization Server Proxy --
# Optional. When present, iris-mcp-server serves:
#   GET /.well-known/oauth-authorization-server  (RFC 8414 — AS metadata discovery)
#   GET /.well-known/oauth-protected-resource    (RFC 9728 — resource metadata, MCP 2025-11-25)
# and proxies OAuth flows (authorize, token, JWKS, register) to InterSystems IRIS.
# [oauth]
# iris                 = "production"                    # [[iris]] section that is the AS
# host                 = "https://mcp.example.com"       # public base URL (optional)
# well_known_path      = "/.well-known/oauth-authorization-server"  # override if non-standard
# allowed_paths        = ["/csp/sys/auth"]               # extra paths to proxy (e.g. login pages)
# metadata_cache_ttl   = "5m"                            # how long to cache AS metadata
# -- Secret Provider --
[secrets]
provider = "env"            # env (default: env)
# -- Logging --
[logging]
level  = "info"                    # error | warn | info | debug
output = "stderr"                  # stderr | file
# file = "/var/log/iris-mcp.log"   # required when output = "file"
# -- Optional Feature Toggles --
[features]
telemetry       = false     # enable OpenTelemetry tracing
monitor_ipc     = true      # run the IPC metrics server iris-mcp-server monitor connects to
                             # (default: true); override per-invocation with
--monitor-ipc/--no-monitor-ipc
```

<a id="BAIHUB_mcp_config_flags"></a>

**3.2.2.1 CLI Flags**

The following is a list of supported CLI flags and their respective effects.

<a id="GENSYM__2"></a>

***Table 3–1:*** `iris-mcp-server` ***flags***

*Flag* *Description and Example*

`--log-level level` Where *level* is the minimum severity level of event to

[log](#BAIHUB_monitoring_logging), one of the following:

1. `error` (most severe)
2. `warn`
3. `info` (default)
4. `debug`

`--log-output out` Where *out* is the location where logs are written, one

of the following:

- `stderr` (default) — Writes logs to `stderr`. If you use the `stdio` [transport mode](#BAIHUB_transport), `file` is recommended.
- `file` — Writes logs to the file specified by `--log-file`, which is required if `--log-output` `file`.

`--log-file path` The location to output the log file, where *path* is a file

path. This option is required if you set `--log-output` `file`.

`--config path` Where *path* is the path to a TOML configuration file.

`--transport mode` The [transport mode](#BAIHUB_transport) with which `iris-mcp-server`

communicates with MCP clients, where `mode` is one of the following:

- `stdio`
- `http://host:port`
- `https://host:port`

`--http-tls-cert path` A TLS certificate in `PEM` format, where *path* is a path to

the file.This option is required if you use `--transport` `https`.

`--http-tls-key path` A TLS key in `PEM` format, where *path* is a path to the

file. This option is required if you use `--transport` `https`.

`--http-base-route path` The HTTP route prefix, where *path* is the prefix (default:

`/mcp`).

`--help` Prints command information.

`--version` Prints version information.

The following are the CLI flags for the `run` subcommand:

<a id="GENSYM__3"></a>

***Table 3–2:*** `iris-mcp-server run` ***subcommand flags***

*Flag* *Description and Example*

`--status-tool boolean` Whether to [expose the diagnostic tool](#BAIHUB_troubleshooting_irisstatus) (default: `true`).

`--iris-host host` The host for the InterSystems IRIS instance, where *host*

is a hostname or IP address.

`--iris-port port` The port for the InterSystems IRIS instance, where *port*

is the superserver port.

`--iris-endpoint path` for each endpoint Where *path* is the name of an [MCP server endpoint](#BAIHUB_mcp_quickstart)

configured in InterSystems IRIS. To specify more than one endpoint, use the `--iris-endpoint` flag for each one. For example:

```
--iris-endpoint /mcp/myservice --iris-endpoint
/mcp/myotherservice
```

`--monitor-ipc boolean` Whether to enable the IPC metrics server used by

`iris-mcp-server monitor` (default: `true`).

`--help` Prints command information.

<a id="GENSYM__4"></a>

The following are the CLI flags for the `monitor` subcommand (see [Monitoring and Telemetry](#BAIHUB_monitoring) for details):

***Table 3–3:*** `iris-mcp-server monitor` ***subcommand flags***

*Flag* *Description and Example*

`--pid pid` The process to monitor, where *pid* is the process ID.

`--socket path` The IPC socket to connect to, where *path* is the IPC

path.

<a id="BAIHUB_mcp_config_listeners"></a>

#### 3.2.3 Multiple Listeners

A single **iris-mcp-server** process can run more than one MCP listener at once, each with its own transport mode, host, port, and authentication settings (though they share the same connection pools). To use multiple listeners, use an `[[mcp]]` array of tables instead of a single `[mcp]` table.

This example configures two listeners: one for private local `stdio` and another for public remote `http`:

```
# Private listener: exposes every configured [[iris]] server
[[mcp]]
name      = "local"
transport = "stdio"
# Public listener: HTTP, restricted to the "prod-public" [[iris]] server, so
# tools on "prod-internal" are not available on this listener.
[[mcp]]
name      = "public"
transport = "http"
host      = "0.0.0.0"
port      = 8080
iris      = ["prod-public"] # restricts which [[iris]] servers are exposed by this listener
[[iris]]
name = "prod-internal" # Used to distinguish [[iris]] servers from each other in logs
server = { host = "iris.example.com", port = 1972, username = "@{env:WEBGATEWAY_USER}", password =
"@{env:WEBGATEWAY_PASS}" }
pool = { min = 2, max = 10 }
endpoints = [{ path = "/mcp/internal" }]
[[iris]]
name = "prod-public"
server = { host = "iris.example.com", port = 1972, username = "@{env:WEBGATEWAY_USER}", password =
"@{env:WEBGATEWAY_PASS}" }
pool = { min = 2, max = 10 }
endpoints = [{ path = "/mcp/public-api", bearer = "@{env:IRIS_TOKEN}" }]
```

<a id="BAIHUB_mcp_config_forwardheaders"></a>

#### 3.2.4 Forwarding Extra Client Headers

By default, **iris-mcp-server** only the client's `Authorization` header to InterSystems IRIS. To forward other client request headers, specify them in `forward_headers` (case-insensitive):

```
[mcp]
transport       = "http"
host            = "0.0.0.0"
port            = 8080
forward_headers = ["X-API-Key"]
```

Fowarded headers are passed to `%AI.MCP.Service.OnAuthenticate` in its `headers` argument. The keys available in `headers` is based on the header's name. For example, `X-API-Key` is accessible with `headers.%Get("HTTP_X_API_KEY")`. A value of `""` indicates that the header was not forwarded.

The following restrictions apply to `forward_headers`:

- By default, **iris-mcp-server** only forwards additional headers if the client provides an `Authorization` header. If you need to forward the headers of clients that do not provide `Authorization`, set [`allow_anonymous = true`](#BAIHUB_mcp_quickstart_remote_anonymous).
- By default, **iris-mcp-server** only forwards additional headers if the client provides an `Authorization` header. If you need to forward the headers of clients that do not provide `Authorization`, set [`allow_anonymous = true`](#BAIHUB_mcp_quickstart_remote_anonymous).
- `forward_headers` cannot specify a read-only gateway header, such as `HTTPS`, `Remote-User`, `Remote-Addr`, or `Server-Name`.

<a id="BAIHUB_transport"></a>

### 3.3 Transport Modes

The transport mode is the protocol the **iris-mcp-server** uses to communicate with an MCP client.

All of the following examples set up a configuration file with the relevant settings. After setting up this configuration file, you can start the **iris-mcp-server** with:

```
iris-mcp-server --config config.toml run
```

<a id="BAIHUB_transport_stdio"></a>

#### 3.3.1 stdio

The `stdio` transport mode communicates with a local MCP client through standard I/O.

If you use `stdio`, you should prefer logging to a separate file (as opposed to `stderr`, the default). For details, see [Logging](#BAIHUB_monitoring_logging).

The following example configures **iris-mcp-server** to use `stdio` and to write logs to a file:

```
[mcp]
transport = "stdio"
[logging]
output = "file"
file   = "/path/to/iris-mcp.log"
```

<a id="BAIHUB_transport_http"></a>

#### 3.3.2 http

The `http` transport mode communicates with a remote MCP client through HTTP. This is an unencrypted connection, so you should only use it if your network is secured in some other way.

The following example configures **iris-mcp-server** to use `http`:

```
[mcp]
transport = "http"
host      = "127.0.0.1"
port      = 8080
```

<a id="BAIHUB_transport_https"></a>

#### 3.3.3 https

The `https` transport mode communicates with a remote MCP client, such as ChatGPT, through HTTPS. This transport mode encrypts the connection with TLS, so you need to provide a server TLS certificate and key in PEM format. The following example configures **iris-mcp-server** to use `https`:

```
[mcp]
transport = "https"
host      = "127.0.0.1"
port      = 8443
[mcp.tls]
cert = "/etc/certs/server.crt"
key  = "/etc/certs/server.key"
```

<a id="BAIHUB_transport_allowedhosts"></a>

#### 3.3.4 Allowed Hosts and Networks

When using `http` or `https` , **iris-mcp-server** validates the `Host` header on incoming requests to prevent DNS rebinding attacks. By default, the accepted values depend on the bind address:

- A loopback address — Only requests from `localhost` are accepted.
- `0.0.0.0` — All `Host` values are accepted, and **iris-mcp-server** logs a warning when it starts.

You can create an allow list with `allowed_hosts`. When set, only clients with one of the specified `Host` headers (in addition to local requests, which are always allowed) can reach **iris-mcp-server**. An IPv6 entry must be enclosed in brackets:

```
[mcp]
transport     = "http"
host          = "0.0.0.0"
port          = 8080
allowed_hosts = ["mcp.example.com", "mcp.example.com:8080", "[2001:db8::1]:8443"]
```

This can be useful in cases where, for example, your InterSystems IRIS instance and **iris-mcp-server** are in a container in AWS and are behind a load balancer hosted on `mcp.example.com`. MCP clients would therefore send requests to `mcp.example.com`, which would then forward those requests to **iris-mcp-server**. If you set `allowed_hosts`, **iris-mcp-server** accepts only requests whose `Host` header names the host that clients used to reach that server (`mcp.example.com`, in this case).

**iris-mcp-server** also validates the `Origin` header, which protects against DNS rebinding attacks from web pages. Browsers send this header, but most other MCP clients do not, and a request with no `Origin` header is always accepted. By default, the accepted values depend on the bind address:

- A loopback address — Only the origin served by the listener (such as `http://localhost:8080`) is accepted.
- `0.0.0.0` — All `Origin` values are accepted and **iris-mcp-server** logs a warning when it starts.

You can create an allow list `allowed_origins`. When set, only clients with one of the sepecified `Origin` headers can reach **iris-mcp-server**. Each entry must include a scheme (`https` in this example):

```
[mcp]
transport       = "http"
host            = "0.0.0.0"
port            = 8080
allowed_origins = ["https://app.example.com"]
```

You can also create allow and deny lists for particular networks by IP address:

```
# Networks identified by IP address notation
allowed_networks = ["10.0.0.0/8", "2001:db8::/32"]
denied_networks  = ["10.0.5.0/24"]
```

If the same IP address appears in both lists, `denied_networks` takes pecedence and that IP address is blocked.

<a id="BAIHUB_connectionpool"></a>

### 3.4 Connection Pools

Each InterSystems IRIS instance has its own WebSocket session pool, the size of which is determined by `pool = {` `min, max }`, where:

- `min` — The number of connections that should be kept in the pool when idle (default: `2`).
- `max` — The maximum number of connections in the pool. As a general rule, this value should be at least as large as the number of simultaneous tool calls you expect to have (default: `10`).

Each pool slot is one connection to InterSystems IRIS and owns one tool call at a time. Most tools run over these connections, so `max` limits how many of tool calls can run at the same time. Additional calls wait in a queue for an open slot.

> [!NOTE]
> [Stateful tools](#BAIHUB_tools_stateful) and tools that have an authorization or audit policy run differently: each runs in its own session and tool calls that share a session run one at a time. These sessions do not use pool slots and instead use `max_sessions_per_auth_context`, which limits how many sessions each caller can have.

The following example shows how to use the `pool` field:

```
[[iris]]
name      = "production"
server    = { host = "iris.example.com", port = 1972, username = "CSPSystem", password = "SYS" }
pool      = { min = 5, max = 20 }    # up to 20 concurrent tool calls
endpoints = [{ path = "/mcp/prod" }]
```

<a id="BAIHUB_connectionpool_sessionlifetime"></a>

#### 3.4.1 Session Lifetime

Each pooled session corresponds to one InterSystems IRIS license slot. The following settings control how long sessions can last. The durations specified by these settings are specified by strings, such as such as `"500ms"` (500 milliseconds), `"30s"` (30 seconds), `"2m"` (two minutes), and `"1h"` (one hour):

- `idle_timeout` — (Default: `"5m"`) How long a session can be idle before it is closed.
- `max_sessions_per_auth_context` — (Default: inherits the value of `pool.max`) The maximum number of concurrent sessions per OAuth user, identified by their token. A value of `0` removes the limit.
- `max_age` — (Default: none; only `idle_timeout` applies) The maximum length of a session, regardless of activity. If a session's length exceeds this, it is closed the next time it is idle.

The following settings limit how long **iris-mcp-server** waits for InterSystems IRIS:

- `connect_timeout` — (Default: `"30s"`) The maximum time to wait for a session to open.
- `request_timeout` — (Default: `"60s"`) The maximum time to wait for a tool call to complete after the connection is established before it is closed.

In deployments with many OAuth users (OAuth users get their own session pool), set `idle_timeout` to a lower value and set `max_sessions_per_auth_context` to avoid exhausting licenses:

```
[[iris]]
name                          = "production"
server                        = { host = "iris.example.com", port = 1972, username = "CSPSystem",
password = "SYS" }
pool                          = { min = 2, max = 10 }
idle_timeout                  = "2m"   # free licenses after 2 minutes idle
max_sessions_per_auth_context = 3      # each user may have at most 3 concurrent sessions
max_age                       = "1h"   # recycle sessions after 1 hour regardless of activity
endpoints                     = [{ path = "/mcp/prod" }]
```

In deployments with multiple InterSystems IRIS instances, each instance gets its own pool:

```
[[iris]]
name   = "primary"
server = { host = "iris1.example.com", port = 1972, username = "CSPSystem", password = "SYS" }
pool   = { min = 5, max = 20 }
endpoints = [{ path = "/mcp/prod" }]
[[iris]]
name   = "analytics"
server = { host = "iris2.example.com", port = 1972, username = "CSPSystem", password = "SYS" }
pool   = { min = 2, max = 10 }
endpoints = [{ path = "/mcp/analytics" }]
```

<a id="BAIHUB_connectionpool_listenerlimits"></a>

#### 3.4.2 Listener Resource Limits

While `pool` limits the connections to a particular InterSystems IRIS instance, the folowing settings limit the load from MCP clients on the listener. This is not affected by how many InterSystems IRIS instances the listener uses:

- `max_connections` — (Default: `1024`) The maximum number of concurrent connections over a remote transport mode.
- `max_concurrent_requests` — (Default: `128`) The maximum number of `tools/call` and tool discovery requests. After reaching this limit, additional requests are rejected.

```
[mcp]
transport               = "http"
host                    = "0.0.0.0"
port                    = 8080
max_connections         = 2048
max_concurrent_requests = 256
```

**iris-mcp-server** logs a warning when it rejects a request because of these limits. If you see such a warning, it might help to raise these limits.

<a id="BAIHUB_authentication"></a>

### 3.5 Authentication

A connection between **iris-mcp-server** and InterSystems IRIS consists of two different authentication layers. For the purposes of the **iris-mcp-server**, you must authenticate to both layers:

1. Layer 1 — Authentication by **iris-mcp-server** to the InterSystems IRIS superserver
2. Layer 2 — Authentication by the MCP client to an MCP server endpoint

<a id="BAIHUB_authentication_superserver"></a>

#### 3.5.1 Superserver Authentication (Layer 1)

To authenticate to InterSystems IRIS with the **iris-mcp-server**, provide the credentials of a privileged gateway user (such as CSPSystem) in `server`:

```
server = { host = "iris.example.com", port = 1972, username = "CSPSystem", password = "SYS" }
```

<a id="BAIHUB_authentication_endpoint"></a>

#### 3.5.2 MCP Client Authentication to an MCP Server Endpoint (Layer 2)

An MCP client can only authenticate to an InterSystems IRIS MCP endpoint with the authentication methods allowed by that endpoint; when you configure an MCP endpoint (**System Administration > Security > Applications > MCP Servers**), the **Allowed Authentication Methods** determines what types of credentials the endpoint will accept from the MCP client.

For the `stdio` transport mode, the MCP client supplies credentials through the `endpoints` entry for that MCP endpoint. The following example shows how to supply credentials with each of the various **Allowed Authentication Methods**:

```
endpoints = [
  # Unauthenticated (should only be used with the stdio transport mode, if at all).
  { path = "/mcp/myservice0" },
  # Password or LDAP
  { path = "/mcp/myservice1", username = "myuser", password = "mypassword" },
  # Password or LDAP with environment variables
  { path = "/mcp/myservice2", username = "@{env:IRIS_APP_USER}", password = "@{env:IRIS_APP_PASSWORD}"
 },
  # OAuth with a fixed bearer token from an environment variable
  # For standard OAuth flow where the client dynamically retrieves
  # the OAuth token, use http or https transport modes instead.
  { path = "/mcp/myservice3", bearer = "@{env:IRIS_TOKEN}"},
]
```

> [!NOTE]
> OAuth with a fixed bearer token (for `/mcp/myservice3` above) involves putting a known token into the configuration file before **iris-mcp-server** runs and is the equivalent of putting a bearer token into your HTTP requests. In the **iris-mcp-server** configuration file, this requires only the above `endpoints` entry, but you must still [configure the MCP server endpoint in InterSystems IRIS to accept it](#BAIHUB_authentication_endpoint_oauth_resource).

**iris-mcp-server** does not refresh a fixed bearer token. When the token expires, tool calls fail, although the MCP client still lists the tools, until you provide a new token in the configuration file or environment variable and restart **iris-mcp-server**. A fixed bearer token is therefore best suited to tokens with a long lifetime.

A fixed bearer token does not represent the full OAuth flow where a client without a token authenticates with an authorization server to get a token and then presents it to InterSystems IRIS to get access to the MCP server endpoint. For details on how to configure the full flow, see [OAuth Integration](#BAIHUB_authentication_endpoint_oauth).

For HTTP-based (remote) transport modes, **iris-mcp-server** forwards any credentials it receives from your MCP client directly to your MCP endpoint in InterSystems IRIS.

For example, if your MCP server endpoint's **Allowed Authentication Methods** is `Password`, you can authenticate from your MCP client with the `Basic HTTP Authorization` scheme, providing a base64-encoded username and password in your request. For `OAuth`, you would use the `Bearer` scheme. The exact method for providing these credentials varies between MCP clients; refer to your MCP client's documentation for details.

Alternatively, if you want to provide credentials inside `endpoints` in your configuration file (like with `stdio`), you can enable allow anonymous remote clients. For details, see [Anonymous Remote Access](#BAIHUB_mcp_quickstart_remote_anonymous).

<a id="BAIHUB_authentication_endpoint_oauth"></a>

**3.5.2.1 OAuth Integration**

AI Hub supports the full OAuth authentication flow for HTTP-based [transport modes](#BAIHUB_transport). To configure it:

- Configure an authorization server. The exact steps for this vary between vendors; consult your authorization server's documentation.
- [In InterSystems IRIS, configure a resource server to protect the MCP server endpoint.](#BAIHUB_authentication_endpoint_oauth_resource)
- [In the configuration file, add information about the authorization server. The MCP client will receive this information when it attempts to connect without a token.](#BAIHUB_authentication_endpoint_oauth_config)

After InterSystems IRIS accepts a JWT, a refreshed token for the same user continues the same session, so the user keeps the state of any stateful tools.

> [!NOTE]
> For JWT tokens, expired `Bearer` tokens (indicated by their `exp` claim) are rejected by **iris-mcp-server** before they reach InterSystems IRIS; this optimization is not available for opaque tokens.

<a id="BAIHUB_authentication_endpoint_oauth_resource"></a>

**Configure Resource Server for MCP Endpoint**

Configure InterSystems IRIS as a resource server and have it protect your MCP endpoint with a resource mapping:

1. Configure InterSystems IRIS as an OAuth resource server. For an example, see OAuth Resource Server Demo.
2. In **System Administration > Security > System Security > Authentication/Web Session Options**, verify that **Allow OAuth2** **authentication** is selected.
3. In **System Administration > Security > Applications > MCP Servers**, select your MCP server endpoint.
4. In **Allowed Authentication Methods**, select **OAuth2**.
5. Verify that the resource server is responsible for the MCP server endpoint. In **System Administration > Security > OAuth** **2.0 > Resource Server**, select the **Mappings** tab. Under **Web Gateway Mappings**, the **Application** column should contain either the name of your MCP server endpoint (for example, `/mcp/myservice`) or `* (Default)`, which matches all web application and MCP server endpoint names, and the **Resource Server** column should contain your resource server.

<a id="BAIHUB_authentication_endpoint_oauth_config"></a>

  To add a mapping, select **New**, select the `%Service_WebGateway` service, enter the name of your MCP server endpoint in **Key** (or select **Default**), select your resource server, and select **Save**.

**Configure iris-mcp-server for OAuth**

When the **iris-mcp-server** configuration file has an `[oauth]` section and an MCP client sends a request without an `Authorization` header, or with a `Bearer` token that has expired or that InterSystems IRIS rejects, **iris-mcp-server** replies with a `401` response that points the MCP client to [information about the authorization server](https://datatracker.ietf.org/doc/rfc9728/), so that the MCP client can authenticate with it and get a token before trying again. This applies to every MCP server endpoint on the listener, whatever its **Allowed Authentication Methods**; without `[oauth]`, the `401` response does not include this information.

If you use a third-party authorization server like Keycloak, then you need to include its connection information in the **iris-mcp-server** configuration file. More specifically:

- `authorization_servers` — A list of the issuer identifiers of your authorization servers. For remote hosts, each authorization server must use `https` (`http` is allowed for `localhost`).
- `scopes_supported` — Used to tell the MCP client which scopes it should request from your authorization server to gain access to the resource.

In this example:

- The authorization server is reachable at `https://localhost:18443/realms/aihub-demo`.
- The MCP client should request the `mcp`, `tools` scopes from the authorization server to gain access to the MCP server endpoint.

```
[oauth]
authorization_servers = ["https://localhost:18443/realms/aihub-demo"]
scopes_supported = ["mcp", "tools"]
```

<a id="BAIHUB_mcp_quickstart_remote_anonymous"></a>

**3.5.2.2 Anonymous Remote Access**

The `endpoints` block allows you to specify a set of default credentials for any user that attempts to connect to **iris-mcp-server**. This behavior is normally limited to `stdio`, but you can also enable it for remote transport modes.

> [!NOTE]
> Setting `allow_anonymous = true` also stops the listener from replying `401` to requests without credentials, so MCP clients that connect to it cannot use the [full OAuth flow](#BAIHUB_authentication_endpoint_oauth) to discover your authorization server.

If you want to enable this behavior for `http` or `https` transport modes, set the default credentials in the `endpoints` block and set `allow_anonymous` to allow anonymous clients:

```
[[iris]]
endpoints = [
  { path = "/mcp/myservice", username = "superuser", password = "SYS" },
]
[mcp]
allow_anonymous = true
```

If you bind to a non-loopback address (for example, `0.0.0.0`), you must also set one or both of `allowed_hosts` or `allowed_origins` to verify the `Host` and `Origin` headers of your MCP clients. For details on these options, see [Allowed Hosts and Networks](#BAIHUB_transport_allowedhosts):

```
[mcp]
allowed_hosts   = ["example.com", "example.com:38991"]
allowed_origins = ["https://app.example.com"]
```

You can then configure the service account for clients by specifing the credentials in `endpoints`:

```
endpoints = [
  # Password or LDAP
  { path = "/mcp/myservice1", username = "myuser", password = "mypassword" },
  # Password or LDAP with environment variables
  { path = "/mcp/myservice2", username = "@{env:IRIS_APP_USER}", password = "@{env:IRIS_APP_PASSWORD}"
 },
  # OAuth with a fixed bearer token from an environment variable
  { path = "/mcp/myservice3", bearer = "@{env:IRIS_TOKEN}"},
]
```

> [!NOTE]
> OAuth with a fixed bearer token (for `/mcp/myservice3` above) involves putting a known token into the configuration file before **iris-mcp-server** runs and is the equivalent of putting a bearer token into your HTTP requests. In the **iris-mcp-server** configuration file, this requires only the above `endpoints` entry, but you must still [configure the MCP server endpoint in InterSystems IRIS to accept it](#BAIHUB_authentication_endpoint_oauth_resource).

**iris-mcp-server** does not refresh a fixed bearer token. When the token expires, tool calls fail, although the MCP client still lists the tools, until you provide a new token in the configuration file or environment variable and restart **iris-mcp-server**. A fixed bearer token is therefore best suited to tokens with a long lifetime.

A fixed bearer token does not represent the full OAuth flow where a client without a token authenticates with an authorization server to get a token and then presents it to InterSystems IRIS to get access to the MCP server endpoint. For details on how to configure the full flow, see [OAuth Integration](#BAIHUB_authentication_endpoint_oauth).

<a id="BAIHUB_tls"></a>

### 3.6 Using TLS*

**iris-mcp-server** is associated with two connections:

- Superserver-side — The connection from **iris-mcp-server** (client) to InterSystems IRIS (server). In this case, **iris-mcp-server** must verify the certificate presented by InterSystems IRIS: the certificate must be issued by a CA that **iris-mcp-server** trusts, and it must be valid for the exact value of `server.host` (for example, `localhost` or `iris.example.com`). InterSystems IRIS certificates are configured with a TLS configuration. This is configured inside the `[[iris]]` part of the **iris-mcp-server** configuration file.
- MCP-side — The connection from MCP clients (client) to **iris-mcp-server** (server). This is configured inside the `[mcp]` part of the **iris-mcp-server** configuration file.

The sections below detail how to encrypt each connection.

For reference, a completed configuration for TLS that encrypts both connections (superserver-side and MCP-side) should look something like this:

```
[mcp]
transport = "https"
host = "192.0.2.10"
port = 38991
# The certificates that iris-mcp-server presents to MCP clients
tls = { cert = "/path/to/mcp-server.crt", key = "/path/to/mcp-server.key" }
[[iris]]
name   = "demo"
# Superserver port that accepts TLS connections
server = { host = "localhost", port = 1972, username = "CSPSystem", password = "SYS" }
# The CA certificate iris-mcp-server uses to verify the identity of the InterSystems IRIS instance
tls    = { ca_cert = "/path/to/iris-ca.crt" }
pool   = { min = 2, max = 5 }
endpoints = [
  { path = "/mcp/myservice" },
]
[logging]
level  = "debug"
output = "file"
file   = "/path/to/my-iris-mcp.log"
```

<a id="BAIHUB_tls_superserver"></a>

#### 3.6.1 Superserver-Side TLS

The presence of the `tls` field enables TLS between **iris-mcp-server** and InterSystems IRIS. This is required if `server.host` specifies a non-loopback address and `allow_plaintext = false` (default). For example:

```
server = { host = "iris.example.com", port = 1972, username = "@{env:WEBGATEWAY_USER}", password =
"@{env:WEBGATEWAY_PASSWORD}" }
```

To encrypt the superserver-side connection with TLS, add the `tls` field to `[[iris]]`. Its value determines which certificates **iris-mcp-server** uses:

- `tls = {}` — Use the system's default CA certificates to verify the identity of the InterSystems IRIS server.
- `tls = { ca_cert = "/path/to/ca.crt" }` — Use the CA certificate `ca.crt` to verify the identity of the InterSystems IRIS server.
- `tls = { ca_cert = "/path/to/ca.crt", cert = "/path/to/client.crt", key =` `"/path/to/client.key" }` — (Mutual TLS only) Use the CA certificate `ca.crt` to verify the identity of the InterSystems IRIS server and present the certificate `client.crt` to InterSystems IRIS.

  `cert` and `key` must be specified together, if at all, and if you want to [use an environment variable to specify these values](#BAIHUB_mcp_config_creds), they must include the contents of the file, not the path.

For example:

```
[[iris]]
name   = "production"
server = { host = "iris.example.com", port = 1972, username = "CSPSystem", password = "SYS" }
tls    = { ca_cert = "/path/to/iris-ca.crt" }
pool   = { min = 2, max = 10 }
endpoints = [{ path = "/mcp/myservice" }]
```

You must then configure your InterSystems IRIS instance to accept TLS connections on the superserver that **iris-mcp-server** connects to:

1. Create a `Server` type TLS configuration that contains a server certificate issued by the CA certificate you specified inside your configuration file above (or by one of the system's trusted CAs, if you specified `tls = {}`). The certificate must be valid for the value of `server.host`. For mutual TLS, this TLS configuration should also:
  - Set **Client certificate verification** to `Require`. `Request` also accepts clients that do not present a certificate, so it does not enforce mutual TLS.
  - Specify a CA certificate in **File containing trusted Certificate Authority certificate(s)** that verifies the identity of the **iris-mcp-server** client certificate
2. In **System Administration > Security > Superservers**, select the superserver whose port you specified in `server.port`, or create one. For details, see Managing Superservers.
3. In **SSL/TLS configuration**, select the TLS configuration that you created.
4. In **SSL/TLS support level**, select **Enabled** (to accept both TLS and plaintext connections) or **Required** (to accept only TLS connections).
5. Verify that **Enable CSP/REST** is selected.

<a id="BAIHUB_tls_mcpside"></a>

#### 3.6.2 MCP-Side TLS

You can encrypt the connection between MCP clients and **iris-mcp-server** by setting `transport = "https"` and adding the `cert` and `key` fields to `[mcp.tls]`. These settings go together: the `https` transport mode requires `tls`, and with `transport = "http"`, **iris-mcp-server** ignores `tls` and accepts unencrypted connections:

```
[mcp]
transport = "https"
host = "192.0.2.10"
port = 38991
# The certificates that iris-mcp-server presents to MCP clients
tls = { cert = "/path/to/mcp-server.crt", key = "/path/to/mcp-server.key" }
```

MCP clients must trust the CA that issued the certificate, and the certificate must be valid for the host name that MCP clients use in the URL of **iris-mcp-server**. If you want to [use an environment variable to specify these values](#BAIHUB_mcp_config_creds), they must include the contents of the file, not the path.

You can also specify the transport mode and certificates on the command line, with `--transport`, `--http-tls-cert`, and `--http-tls-key`. For details, see [CLI Flags](#BAIHUB_mcp_config_flags):

```
iris-mcp-server --transport=https://0.0.0.0:38991 --http-tls-cert=/path/to/mcp-server.crt
--http-tls-key=/path/to/mcp-server.key --config /path/to/config.toml run
```

<a id="BAIHUB_discovery"></a>

### 3.7 Tool Discovery

Before **iris-mcp-server** can make tools available to MCP clients, it needs to fetch the list of available tools from each InterSystems IRIS MCP endpoint. This process of fetching tools is called discovery.

If discovery fails (for example, if the InterSystems IRIS instance is unreachable), **iris-mcp-server** continues to provide the tools from that identity's earlier discovery, for up to the time defined by `discovery_cache_ttl` (default: `"30m"`), and makes a new discovery attempt during the next tool call. If there was no earlier discovery for that identity, the MCP client sees only the [`iris_status`](#BAIHUB_troubleshooting_irisstatus) tool.

<a id="BAIHUB_discovery_refresh"></a>

#### 3.7.1 Tool Refresh

Tool lists are automatically refresh at a frequency defined by `tool_refresh_interval` (default: `"5m"`). To disable automatic tool refresh, specify `"0s"`.

The following example shows how to configure `tool_refresh_interval` and `discovery_cache_ttl`:

```
[[iris]]
name                       = "dev"
server                     = { host = "localhost", port = 1972, username = "CSPSystem", password =
"SYS" }
pool                       = { min = 2, max = 5 }
tool_refresh_interval      = "1m"    # poll every minute
discovery_cache_ttl        = "30m"   # keep discovered tools for 30 minutes if InterSystems IRIS is
unreachable
endpoints                  = [{ path = "/mcp/myapp" }]
```

> [!NOTE]
> If you have more than one `[[iris]]` entry, **iris-mcp-server** uses the `tool_refresh_interval` and `reconnect_interval` of the last entry for all of them.

<a id="BAIHUB_discovery_nameprefixing"></a>

#### 3.7.2 Tool Name Prefixing

When **iris-mcp-server** is connected to an MCP server endpoint, the tools provided by that endpoint are prefixed with a service ID derived from the MCP server's path. These prefixes prevent name collisions and tell the LLM which service each tool belongs to.

> [!NOTE]
> Tool name prefixes are applied even if **iris-mcp-server** is only connected to a single endpoint.

<a id="GENSYM__5"></a>

The service ID is the endpoint path of the MCP Server with the leading slash stripped and remaining slashes replaced with underscores. For example:

**Table 3–4:Tool Name Prefix Examples**

*MCP server endpoint name* *Service ID prefix* *Example tool name*

`/mcp` `mcp` `mcp_ExecuteQuery`

`/mcp/database` `mcp_database` `mcp_database_ExecuteQuery`

`/mcp/myapp` `mcp_myapp` `mcp_myapp_GetCustomer`

> [!NOTE]
> Because the prefix is derived only from the `endpoint` path, endpoints with the same path produce tools with the same names. In this case, only the tools of the entry that is registered first can be called, and **iris-mcp-server** logs a warning.

<a id="BAIHUB_discovery_reconnection"></a>

#### 3.7.3 Reconnection

If **iris-mcp-server** loses its connection to InterSystems IRIS, or cannot connect when it starts, it automatically attempts to reconnect in the background in the interval defined by `reconnect_interval` (default: `"30s"`). You do not need to restart **iris-mcp-server**.

To disable automatic reconnection, specify `"0s"`.

The example below configures **iris-mcp-server** to attempt to reconnect every 10 seconds:

```
[[iris]]
name                    = "dev"
server                  = { host = "localhost", port = 1972, username = "CSPSystem", password = "SYS"
 }
pool                    = { min = 2, max = 5 }
reconnect_interval      = "10s"     # attempt to reconnect every 10 seconds
endpoints               = [{ path = "/mcp/myapp" }]
```

<a id="BAIHUB_monitoring"></a>

### 3.8 Monitoring and Telemetry

**iris-mcp-server** provides several features for monitoring and telemetry.

<a id="BAIHUB_monitoring_realtime"></a>

#### 3.8.1 Real-Time Monitoring

**iris-mcp-server** includes a live terminal dashboard that shows connection pool status, active sessions, tool call throughput, among others.

To use this monitoring tool:

1. Start **iris-mcp-server**. When it starts, it logs the path of its IPC channel, which includes its process ID (PID):

  For example:

  ```
  iris-mcp-server.exe --config config.toml run
  ...
  INFO IPC server listening on \\.\pipe\iris-mcp-1234 (local-only, owner/SYSTEM/Administrators DACL)
  ...
  ```

2. Start the monitoring tool, specifying either the socket path or PID to connect to the **iris-mcp-server**:

  Unix:

  ```
  # Connect by PID
  iris-mcp-server monitor --pid 15108
  # Connect by explicit socket path
  iris-mcp-server monitor --socket /run/user/1000/iris-mcp-15108.sock
  ```

  Windows:

  ```
  # Connect by PID
  iris-mcp-server.exe monitor --pid 15108
  # Connect by explicit socket path
  iris-mcp-server.exe monitor --socket \\.\pipe\iris-mcp-15108
  ```

3. To exit the monitoring tool, press **q** or **Esc**. This does not interrupt the **iris-mcp-server** process.

> [!NOTE]
> The IPC channel is enabled by default. To disable it, specify `--monitor-ipc false` when you run **iris-mcp-server**, or set `monitor_ipc = false` in the configuration file. The monitoring tool then cannot connect to that **iris-mcp-server**:

  ```
  iris-mcp-server --config config.toml run --monitor-ipc false
  ```

The monitoring tool provides the following dashboard panels:

- **GATEWAY** — Active MCP sessions, authenticated contexts (distinct OAuth identities), WebSocket sessions, error counts, and discovery cache hit rates
- **THROUGHPUT** — Tool call rates and totals for REST and WebSocket calls, the rate of OAuth requests proxied to InterSystems IRIS, and authentication rejections
- **TOP TOOLS** — Tools sorted by calls per second, with the transport (REST or WebSocket), calls per second, total calls, P50/P99 execution latency, and errors for each tool
- **CONNECTIONS** — Per-endpoint WebSocket pool state (active, queued, idle, total), session eviction counts by reason, InterSystems IRIS connection failure breakdown by reason, HTTP pool self-heal counters (stale/healed/failed), and WebSocket session error breakdown (send, receive, stale-session)
- **LOG** — Live stream of recent INFO/WARN/ERROR log lines, color-coded by severity

If the standard output or standard input of the monitoring tool is not a terminal (for example, if its output is redirected to a file or another program), or if you specify `--no-tui`, the monitoring tool prints each metrics snapshot as one line of JSON instead of displaying the dashboard. This is useful for collecting metrics with scripts:

```
iris-mcp-server monitor --pid 15108 --no-tui
```

The monitoring tool communicates with the **iris-mcp-server** through a local IPC channel (a named pipe on Windows and a Unix domain socket on Unix). The channel is strictly one-way; the monitor receives periodic read-only metrics and cannot send commands to the server. This local IPC channel also cannot be accessed over the network.

- Windows — Access to the monitoring tool is restricted to the user who started **iris-mcp-server**, the `SYSTEM` account, and members of the local `Administrators` group. No other local user account can connect to the monitor.
- Unix — The socket file is created with mode `0600`. Only the user who started **iris-mcp-server** and `root` can connect to the monitor.

<a id="BAIHUB_monitoring_logging"></a>

#### 3.8.2 Logging

**iris-mcp-server** has robust logging capabilities. It collects and outputs the following information:

- Connection events (connect, disconnect, reconnect)
- Tool discovery requests and whether the tool lists changed
- STP request/response JSON

Logging is configured by specifying, in the `[logging]` section of the configuration file, a log `level` and an `output` location.

The log `level` expresses the minimum level of severity that you want to record. This means that if you set the log level to `info`, the log will contain messages of severity `info` and above, which includes `info`, `warn`, and `error`. These are ordered by the most to least severe:

1. `error` (most severe)
2. `warn`
3. `info` (default)
4. `debug`

The `output` location expresses where the logs should be written:

- `stderr` (default) — Logs are written to `stderr`. With the `stdio` [transport mode](#BAIHUB_transport_stdio), `file` is recommended instead.
- `file` — Logs are written to the file specified by the `file` setting.

The `file` setting specifies the path of the log file. It is required if `output = "file"` and ignored otherwise.

The following examples show how to set these options with [CLI flags](#BAIHUB_mcp_config_flags) and a configuration file.

To write logs of severity `debug` and higher to `stderr`:

```
iris-mcp-server --log-level debug --log-output stderr --config config.toml run
```

To write logs of severity `debug` and higher to `/example/iris-mcp.log`:

```
[logging]
level  = "debug"
output = "file"
file   = "/example/iris-mcp.log"
```

<a id="BAIHUB_monitoring_opentelemetry"></a>

#### 3.8.3 OpenTelemetry Tracing

**iris-mcp-server** exports traces over the OpenTelemetry Protocol (OTLP), using gRPC, when the `OTEL_EXPORTER_OTLP_ENDPOINT` environment variable is set. To enable OpenTelemetry tracing:

1. Set up the OTLP endpoint with the `OTEL_EXPORTER_OTLP_ENDPOINT` environment variable before you start **iris-mcp-server**. On Linux and macOS:

  ```
  export OTEL_EXPORTER_OTLP_ENDPOINT="http://localhost:4317"
  ```

  On Windows (PowerShell):

  ```
  $env:OTEL_EXPORTER_OTLP_ENDPOINT = "http://localhost:4317"
  ```

  When tracing is enabled, **iris-mcp-server** logs `OpenTelemetry tracing initialized` when it starts. Traces use the service name `iris-mcp-server` unless you set the `OTEL_SERVICE_NAME` environment variable.

2. Run **Jaeger** for local trace visualization:

  ```
  docker run -d --name jaeger \
    -p 16686:16686 \
    -p 4317:4317 \
    jaegertracing/all-in-one:latest
  # View traces at http://localhost:16686
  ```

<a id="BAIHUB_troubleshooting"></a>

### 3.9 Troubleshooting

When troubleshooting, you should first examine the following:

- The [log of](#BAIHUB_monitoring_logging) The [`iris_status`](#BAIHUB_troubleshooting_irisstatus) tool, which your agent can call.

**•**

<a id="BAIHUB_troubleshooting_irisstatus"></a>

#### 3.9.1 The iris_status Diagnostic Tool

**iris-mcp-server** provides a special MCP tool called `iris_status` that the agent can call to report connection errors and startup failures. The tool is enabled by default and is made available to the agent when the agent's tool list would otherwise be empty or if there are errors.

This tool allows the agent to diagnose and report errors.

Calling `iris_status` returns a JSON report with the number of connected services, their names, and the errors that occurred. For example, if the endpoint credentials are incorrect:

```json
{
  "connected_services": 0,
  "services": [],
  "startup_errors": [
    {
      "backend": "local",
      "error": "Discovery failed for local/mcp/myservice: Service discovery failed: HTTP 401 Unauthorized:
 /mcp/myservice/v1/services — Unauthorized: Authentication required. (no previous registration; tools
 unavailable until next refresh)",
      "timestamp": "2026-06-05T18:38:27.520506800+00:00"
    }
  ]
}
```

> [!IMPORTANT]
> `iris_status` reports details of your configuration and InterSystems IRIS instance to the agent. In a production environment, disable it by specifying `--status-tool false` when you run **iris-mcp-server**:

```
iris-mcp-server --config config.toml run --status-tool false
```

<a id="BAIHUB_troubleshooting_connection"></a>

#### 3.9.2 Connection Failures

If **iris-mcp-server** cannot connect to InterSystems IRIS, it lists the `iris_status` tool and logs an error. To troubleshoot this:

1. Verify that the InterSystems IRIS superserver is running on the configured port.
2. Verify that the MCP server endpoint in InterSystems IRIS (**System Administration > Security > Applications > MCP** **Servers**) exists and is enabled.
3. Verify that the **MCP Service Class** is set in the MCP server endpoint and that the class is compiled in InterSystems IRIS.
4. Verify that the credentials specified for `server.username` and `server.password` in `[[iris]]` are correct. These are gateway-level credentials for a privileged gateway user (for example, CSPSystem), not InterSystems IRIS application user credentials. If they are wrong, the log reports `HTTP 403`; see [Authentication Failures](#BAIHUB_troubleshooting_auth).
5. Verify that your firewall allows TCP connections to the InterSystems IRIS superserver port.

<a id="BAIHUB_troubleshooting_auth"></a>

#### 3.9.3 Authentication Failures (401 and 403)

**iris-mcp-server** authenticates in [two layers](#BAIHUB_authentication), and the HTTP status code tells you which one failed:

- `403` — [Superserver authentication](#BAIHUB_authentication_superserver) failed: InterSystems IRIS rejected the gateway credentials in `server`. **iris-mcp-server** cannot connect at all, and logs:

  ```
  ERROR Failed to connect to IRIS 'local': IRIS authentication failed for user 'CSPSystem' at
  localhost:1972: HTTP 403: Access Denied (check the configured username and password)
  ```

  Verify `server.username` and `server.password`.

- `401` — The connection to InterSystems IRIS succeeded, but [authentication with the MCP server endpoint](#BAIHUB_authentication_endpoint) failed. Discovery fails for that endpoint, and **iris-mcp-server** logs:

  ```
  WARN  Discovery failed for local/mcp/myservice: Service discovery failed: HTTP 401 Unauthorized:
  /mcp/myservice/v1/services — Unauthorized: Authentication required.
  ```

For a `401` error:

1. Verify that the MCP server `endpoint` entry in `[[iris]]` has the correct credentials (`username` and `password` or `bearer`).
2. For HTTP Basic authentication: verify that the username and password are valid InterSystems IRIS credentials for a user with the required resource for that endpoint.
3. If MCP clients send their own credentials (for example, with [OAuth](#BAIHUB_authentication_endpoint_oauth)), verify that the MCP client is sending an `Authorization` header, and that its token has not expired and has the issuer and audience that the InterSystems IRIS resource server expects.
4. Verify that the MCP server's **Allowed Authentication Methods** are what you expect.

<a id="BAIHUB_troubleshooting_notools"></a>

#### 3.9.4 Connected, But Tools Do Not Appear

**iris-mcp-server** establishes the connection between your LLM and InterSystems IRIS, but you do not see any tools (or your LLM only sees the special `iris_status` tool).

Verify whether the cause is the connection or the configuration of the MCP server in InterSystems IRIS:

- Have your agent call the `iris_status` tool. If it reports errors, they identify the cause; see [Connection Failures](#BAIHUB_troubleshooting_connection) and [Authentication Failures](#BAIHUB_troubleshooting_auth).
- Verify the tool count that **iris-mcp-server** logs during discovery (see [Verifying Tool Discovery](#BAIHUB_troubleshooting_discovery)).

> [!NOTE]
> Because [discovery](#BAIHUB_discovery) is different for each MCP client, tools can be missing for one identity but not another, possibly because the InterSystems IRIS user does not have a required role or resource.

If the MCP server in InterSystems IRIS provides no tools, it is misconfigured:

1. Verify that the `SPECIFICATION` parameter of the MCP service class is not empty and references the correct class names.
2. Verify that all listed tool/toolset classes are compiled in the correct namespace.
3. Verify that the **Namespace** setting of all MCP servers match where the service classes are compiled.

<a id="BAIHUB_troubleshooting_discovery"></a>

#### 3.9.5 Verifying Tool Discovery

The easiest way to confirm whether **iris-mcp-server** is discovering tools is to check its logs. Start **iris-mcp-server** with the log level set to `debug`:

```
iris-mcp-server --log-level=debug --config=config.toml run
```

Then, try connecting with an MCP client. For each MCP server endpoint, look for lines like the following:

```
INFO  Discovered N tool(s) from /mcp/myservice
INFO  Service local_mcp_myservice registered: N tool(s)
```

Where *N* is the number of tools discovered from that endpoint. If these lines do not appear, look for `Discovery failed` warnings and other discovery errors in the log.

<a id="BAIHUB_troubleshooting_notoollist"></a>

#### 3.9.6 Particular Tool Not Shown

If a tool appears in discovery but the tool call fails or if a particular tool is not shown that particular tool might be misconfigured:

1. Verify that the `SPECIFICATION` parameter of the MCP service class includes the tool or toolset.
2. Verify that the method is public (that is, not set as `Private` or `Internal`).
3. Tool names are case-sensitive; verify the names logged during discovery by [setting the log level](#BAIHUB_monitoring_logging) to `debug`.
