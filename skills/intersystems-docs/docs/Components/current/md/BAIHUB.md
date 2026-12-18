---
id: BAIHUB
title: AI Hub
product: Components
version: current
release: ""
doc_date: 2026-12-16
pages: 68
source_pdf: PDF/pdfs.zip!pdfs/pdfs/BAIHUB.pdf
source_url: "https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=BAIHUB"
generated_by: pdf2md.py 1.0.0
---

# AI Hub

## Contents

- [1 AI Hub Overview](#1-ai-hub-overview)
- [2 ObjectScript SDK](#2-objectscript-sdk)
  - [2.1 SDK Overview](#BAIHUB_sdkoverview)
  - [2.2 Quickstart](#BAIHUB_quickstart)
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
  - [2.4 Agents](#BAIHUB_agents)
    - [2.4.1 Agent Properties](#BAIHUB_agent_properties)
    - [2.4.2 Sessions](#BAIHUB_agent_sessions)
    - [2.4.3 Sending Multi-Modal Content to Agents](#BAIHUB_agent_binarycontent)
  - [2.5 Tools](#BAIHUB_tools)
    - [2.5.1 Tool Descriptions](#BAIHUB_tools_descriptions)
    - [2.5.2 Toolsets](#BAIHUB_tools_toolsets)
    - [2.5.3 Reusing Existing Classes and Methods as Tools](#BAIHUB_tools_wrapping)
    - [2.5.4 Stateful Tools](#BAIHUB_tools_stateful)
    - [2.5.5 SQL Tools](#BAIHUB_tools_sql)
    - [2.5.6 Smart Discovery*](#BAIHUB_tools_rag)
    - [2.5.7 Tool Parameter Types](#BAIHUB_tools_parameters)
    - [2.5.8 Tool Class Properties](#BAIHUB_tools_classproperties)
  - [2.6 Policies*](#BAIHUB_policies)
    - [2.6.1 Authorization Policies](#BAIHUB_policies_authorization)
    - [2.6.2 Audit Policies](#BAIHUB_policies_audit)
    - [2.6.3 Discovery Policies](#BAIHUB_policies_discovery)
    - [2.6.4 Example Policies](#BAIHUB_policies_examples)
    - [2.6.5 Policy Composition](#BAIHUB_agents_policies_composition)
  - [2.7 Sub-Agents*](#BAIHUB_subagents)
  - [2.8 Skills*](#BAIHUB_skills)
    - [2.8.1 Markdown Skills](#BAIHUB_skills_md)
  - [2.9 Auditing](#BAIHUB_auditing)
  - [2.10 Config Store Integration](#BAIHUB_configstore)
    - [2.10.1 API Overview](#BAIHUB_configstore_overview)
    - [2.10.2 Required Permissions](#BAIHUB_configstore_permissions)
- [3 MCP Server](#3-mcp-server)
  - [3.1 Configuring an MCP Endpoint (Quick Start)](#BAIHUB_mcp_quickstart)
  - [3.2 Configuring iris-mcp-server](#BAIHUB_mcp_config)
    - [3.2.1 Credential Fields](#BAIHUB_mcp_config_creds)
    - [3.2.2 Configuration File Reference](#BAIHUB_mcp_config_example)
  - [3.3 Transport Modes](#BAIHUB_transport)
    - [3.3.1 stdio](#BAIHUB_transport_stdio)
    - [3.3.2 http](#BAIHUB_transport_http)
    - [3.3.3 https](#BAIHUB_transport_https)
    - [3.3.4 Allowed Hosts and Networks](#BAIHUB_transport_allowedhosts)
  - [3.4 Connection Pools](#BAIHUB_connectionpool)
    - [3.4.1 Session Lifetime](#BAIHUB_connectionpool_sessionlifetime)
  - [3.5 Authentication](#BAIHUB_authentication)
    - [3.5.1 Superserver Authentication (Layer 1)](#BAIHUB_authentication_superserver)
    - [3.5.2 User Authentication to an MCP Server Endpoint (Layer 2)](#BAIHUB_authentication_endpoint)
  - [3.6 HashiCorp Vault Integration](#BAIHUB_vault)
  - [3.7 Using TLS](#BAIHUB_tls)
    - [3.7.1 Superserver-Side TLS](#BAIHUB_tls_superserver)
    - [3.7.2 Server-Side TLS (Remote MCP endpoint)](#BAIHUB_tls_serverside)
  - [3.8 Discovery](#BAIHUB_discovery)
    - [3.8.1 Smart Discovery (RAG)](#BAIHUB_discovery_rag)
    - [3.8.2 Tool Refresh](#BAIHUB_discovery_refresh)
    - [3.8.3 Endpoint Auto-Discovery](#BAIHUB_discovery_auto)
    - [3.8.4 Tool Name Prefixing](#BAIHUB_discovery_nameprefixing)
    - [3.8.5 Reconnection](#BAIHUB_discovery_reconnection)
  - [3.9 Monitoring and Telemetry](#BAIHUB_monitoring)
    - [3.9.1 Real-Time Monitoring](#BAIHUB_monitoring_realtime)
    - [3.9.2 Logging](#BAIHUB_monitoring_logging)
    - [3.9.3 OpenTelemetry Tracing](#BAIHUB_monitoring_opentelemetry)
  - [3.10 Troubleshooting](#BAIHUB_troubleshooting)
    - [3.10.1 The iris_status Diagnostic Tool](#BAIHUB_troubleshooting_irisstatus)
    - [3.10.2 Connection Failures](#BAIHUB_troubleshooting_connection)
    - [3.10.3 Authentication Failures (403)](#BAIHUB_troubleshooting_auth)
    - [3.10.4 Connected, But Tools Do Not Appear](#BAIHUB_troubleshooting_notools)
    - [3.10.5 Verifying Tool Discovery](#BAIHUB_troubleshooting_discovery)
    - [3.10.6 Particular Tool Not Shown](#BAIHUB_troubleshooting_notoollist)
    - [3.10.7 Secret and Credential Resolution Failures](#BAIHUB_troubleshooting_secrets)

<a id="BAIHUB_overview"></a>

## 1 AI Hub Overview

The InterSystems AI Hub lets you develop agentic applications with LLMs.

The AI Hub is a new capability of InterSystems IRIS, and an Early Access Program is available to assist early adopters. After signing up to the EAP, you'll get advance notice of updates to the software and a channel to report feedback and issues directly to the product team.

- [ObjectScript SDK](#BAIHUB_sdk) — Used to connect to create tools and agents with your preferred LLM provider.
- [**iris-mcp-server**](#BAIHUB_mcp) — A binary included with your InterSystems IRIS installation. You can use this to expose tools defined in InterSystems IRIS (using the ObjectScript SDK) to any client that implements the Model Context Protocol, such as Claude Desktop.

<a id="BAIHUB_sdk"></a>

## 2 ObjectScript SDK

The AI Hub ObjectScript SDK lets you connect your InterSystems IRIS instance to your AI provider's LLMs. You can then equip these models with tools (ObjectScript methods) and let them interact with your system in a dynamic, controlled way; tool calls are carefully controlled and audited by user-defined policies, giving strict safety guarantees about how and in what context LLMs are allowed to reach out into the outside world.

The InterSystems IRIS AI Hub is a new capability of InterSystems IRIS, and an Early Access Program is available to assist early adopters. After signing up to the EAP, you'll get advance notice of updates to the software and a channel to report feedback and issues directly to the product team.

Features marked with `*` (asterisk) are experimental and its APIs may change in a future release.

<a id="BAIHUB_sdkoverview"></a>

### 2.1 SDK Overview

At a high level, developing agentic applications with the AI Hub ObjectScript SDK involves the following workflow. To follow along, refer to the [Quickstart](#BAIHUB_quickstart):

1. Create a connection to an LLM provider (e.g. Anthropic) and instantiate one of its models (e.g. Sonnet 4.5) as an agent in your system. This basically creates a chat bot.
2. To let your agent interact with your system, give it a tool. A tool in this context can be any ObjectScript method. For example, if you want your agent to summarize documents, you can give it a method that reads a file; your agent will call the tool automatically.

You can extend this basic workflow by restricting or modifying tool calls ([authorization policies](#BAIHUB_policies_authorization)), logging tool execution ([audit policies](#BAIHUB_policies_audit)), delegating parts of a task to other agents ([sub-agents](#BAIHUB_subagents)), and even creating tools at run-time ([discovery policies](#BAIHUB_policies_discovery)).

<a id="BAIHUB_quickstart"></a>

### 2.2 Quickstart

Create an `%AI.Provider` using the configuration options required by your LLM provider. These requirements vary between providers; providers like OpenAI and Anthropic only require an API key, while Amazon requires some combination of a region and credentials set as environment variables. For details on each provider's requirements and examples on how to configure them, see [Providers](#BAIHUB_providers).

For demonstration purposes, this example uses OpenAI, which only requires an API key. The API key is retrieved from an environment variable, but you can also pass the API key in directly as a string for testing purposes:

```objectscript
Set config = ##class(%DynamicObject).%New()
Set key = $SYSTEM.Util.GetEnviron("OPENAI_API_KEY")
Do config.%Set("api_key", key)
Set provider = ##class(%AI.Provider).Create("openai", config)
```

> [!NOTE]
> To set your API key as an environment variable in Linux and macOS:

```
export OPENAI_API_KEY="sk-..."
```

In Windows, `$SYSTEM.Util.GetEnviron()` can only retrieve system-level environment variables. To set system-level variables, open an elevated PowerShell session and run the following:

```
[Environment]::SetEnvironmentVariable('OPENAI_API_KEY', 'sk-...', 'Machine')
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
Write response.Content
Yes. Zero is considered an even number because it is divisible by 2 with no remainder.
```

To create a tool, create a subclass of `%AI.Tool`. This example tool returns the InterSystems IRIS server time:

```objectscript
Class Sample.GetServerTime Extends %AI.Tool
{
Property Name As %String [ InitialExpression = "GetServerTime" ];
Property Description As %String(MAXLEN = "") [ InitialExpression = "Gets the current system time." ];
/// Get the current server time.
ClassMethod GetServerTime() As %String
{
    Return $ZTIME($PIECE($HOROLOG,",",2),1)
}
```

```
}
```

Verify that you're in the same namespace in which your tool is defined and register the tool with your agent using `%AI.Agent.UseToolSet()`:

```text
Set sc = agent.UseToolSet("Sample.GetServerTime")
Set response = agent.Chat(session, "What time is it?")
Write response.Content
The current server time is 17:30:14.
```

<a id="BAIHUB_providers"></a>

### 2.3 Providers

An instance of `%AI.Provider` represents a connection to an LLM provider. The ObjectScript SDK currently supports the following providers; support for providers whose names are marked with an asterisk (*) is experimental:

- OpenAI
- Anthropic
- Google Gemini
- AWS Bedrock
- Google Vertex*
- Meta Llama*
- NIM*
- xAI*
- DeepSeek*
- Kimi Moonshot AI*
- OpenRouter*
- Ollama*

> [!NOTE]
> This list is unrelated to the MCP clients supported by the [AI Hub's](#BAIHUB_mcp) ; any client that supports the Model Context Protocol is supported.

To create a `%AI.Provider` instance, you need to specify the provider's identifier and the relevant configuration options (for example, an API key), which varies by provider. The following sections list the provider identifier for and configuration options required by each provider and an example of how to configure them.

In cases where configuration options can be set in an environment variable, the option description will express this with `env: environment_variable`.

To create a new instance, provide the following:

- `id` — String, the provider ID.
- `config` — A `%DynamicObject`, a set of key-value pairs that represent the configuration options for the specified provider. This typically includes at least an API key, but can also include other things such as a base URL if your API endpoint differs from the default (usually from self-hosting) or if the provider does not have a default endpoint.

```objectscript
Set provider = ##class(%AI.Provider).Create(id, config)
```

To validate a configuration, use `%AI.Provider.ValidateConfig()`:

```text
// Returns a Boolean; 1 is valid, 0 invalid
Write provider.ValidateConfig()
1
```

<a id="BAIHUB_providers_openai"></a>

#### 2.3.1 OpenAI

- Provider ID: `"openai"`
- Configuration options:
  - `api_key` — The API Key.
  - `base_url` (optional) — The API base URL; set this if you self-host (default: `https://api.openai.com/v1/`).
  - `org_id` (optional) — Organization ID.

```objectscript
Set provider = ##class(%AI.Provider).Create("openai", {
    "api_key": "..."
})
```

<a id="BAIHUB_providers_anthropic"></a>

#### 2.3.2 Anthropic

- Provider ID: `"anthropic"`
- Configuration options:
  - `api_key` — The API Key.
  - `base_url` (optional) — The API base URL; set this if you self-host (default: `https://api.anthropic.com/v1/`).
  - `version` (optional) — The Anthropic API version.

```objectscript
Set provider = ##class(%AI.Provider).Create("anthropic", {
    "api_key": "..."
})
```

<a id="BAIHUB_providers_googlegemini"></a>

#### 2.3.3 Google Gemini

- Provider ID: `"gemini"`
- Configuration options:
  - `api_key` (`env: GOOGLE_API_KEY`) — The API Key. You can also set this with the `GOOGLE_API_KEY` environment variable.

```objectscript
Set provider = ##class(%AI.Provider).Create("gemini", {
    "api_key": "..."
})
```

<a id="BAIHUB_providers_googlevertex"></a>

#### 2.3.4 Google Vertex

- Provider ID: `"gemini"`
- Configuration options:
  - `project_id` (env: `GOOGLE_CLOUD_PROJECT`) — GCP Project ID.
  - `region` (env: `GOOGLE_CLOUD_LOCATION`) (optional) — Vertex AI region (default: `"global"`). Use `"global"` for the global endpoint or a specific region like `"us-east5"`.
  - `service_account_path` (env: `GOOGLE_APPLICATION_CREDENTIALS`) (optional) — Path to service account JSON file.
  - `service_account_json` (optional) — Service account JSON content (alternative to `service_account_path`).

```objectscript
Set provider = ##class(%AI.Provider).Create("vertex", {
    "project_id": "your-project-id"
    "region": "us-east5",
    "service_account_path": "/path/to/service_account.json"
})
```

<a id="BAIHUB_providers_amazon"></a>

#### 2.3.5 Amazon Bedrock

- Provider ID: `"bedrock"`
- Configuration options:
  - `region` (Required for [AWS Signature V4 (SigV4)](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv.html), env: `AWS_REGION`) — AWS region (e.g. `us-east-1`). If you use AWS Signature V4 (SigV4), then
  - `api_key` or `bearer_token` (Required if you don't use SigV4, env: `AWS_BEARER_TOKEN_BEDROCK`) — Longlived Bedrock API key for bearer token authentication. If set, bypasses SigV4 signing. Also accepted as `bearer_token`.

To use SigV4, provide your credentials with the `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` environment variables and then specify the `region`:

```objectscript
Set provider = ##class(%AI.Provider).Create("bedrock", {
    "region": "us-east-1"
})
```

Otherwise, provide the `region` and the `bearer_token`:

```objectscript
Set provider = ##class(%AI.Provider).Create("bedrock", {
    "region": "us-east-1",
    "bearer_token": "..."
})
```

You can also provide the `bearer_token` in the `AWS_BEARER_TOKEN_BEDROCK` environment variable. In this case, you only need to provide the region:

```objectscript
Set provider = ##class(%AI.Provider).Create("bedrock", {
    "region": "us-east-1"
})
```

<a id="BAIHUB_providers_metallama"></a>

#### 2.3.6 Meta Llama

- Provider ID: `"meta"`
- Configuration options:
  - `api_key` (env: `LLAMA_API_KEY`) — The API Key.

```objectscript
Set provider = ##class(%AI.Provider).Create("meta", {
    "api_key": "..."
})
```

<a id="BAIHUB_providers_xai"></a>

#### 2.3.7 xAI

- Provider ID: `"xai"` (alias: `"grok"`)
- Configuration options:
  - `api_key` (env: `XAI_API_KEY`) — The API Key.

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

```objectscript
Set provider = ##class(%AI.Provider).Create("nim", {
    "base_url": "http://localhost:8000/v1"
})
```

<a id="BAIHUB_providers_deepseek"></a>

#### 2.3.9 DeepSeek

- Provider ID: `"deepseek"`
- Configuration options:
  - `api_key` (env: `DEEPSEEK_API_KEY`) — The API Key.
  - `base_url` (optional) — The API base URL (default: `https://api.deepseek.com/v1`).

```objectscript
Set provider = ##class(%AI.Provider).Create("deepseek", {
    "api_key": "..."
})
```

<a id="BAIHUB_providers_kimi"></a>

#### 2.3.10 Kimi (Moonshot AI)

- Provider ID: `"kimi"` or its alias `"moonshot"`
- Configuration options:
  - `api_key` (env: `MOONSHOT_API_KEY`) — The API Key.
  - `base_url` (optional) — The API base URL (default: `https://api.moonshot.ai/v1/`).

```objectscript
Set provider = ##class(%AI.Provider).Create("kimi", {
    "api_key": "...",
})
```

<a id="BAIHUB_providers_openrouter"></a>

#### 2.3.11 OpenRouter

- Provider ID: `"openrouter"`
- Configuration options:
  - `api_key` (env: `OPENROUTER_API_KEY`) — OpenRouter API key.
  - `site_url` (optional, env: `OPENROUTER_SITE_URL`) — Application URL sent as `HTTP-Referer` (shown in OpenRouter dashboard).
  - `site_name` (optional, env: `OPENROUTER_SITE_NAME`) — Application name sent as `X-Title` (shown in OpenRouter dashboard).
  - `base_url` (optional) — The API base URL (default: `https://openrouter.ai/api/v1`).

```objectscript
Set provider = ##class(%AI.Provider).Create("openrouter", {
    "api_key": "...",
})
```

<a id="BAIHUB_agents"></a>

### 2.4 Agents

An agent (`%AI.Agent`) is the execution engine for all interactions between your program and the LLM. After creating a chat session (`%AI.Agent.Session`), your agent can use tools (defined as ObjectScript methods) to interact with your InterSystems IRIS instance and any of its connected resources; any method you can define in InterSystems IRIS, you can hand off to the agent.

To create an agent, you must first create a `%AI.Provider`. [The requirements for creating a provider vary between vendors](#BAIHUB_providers), but this usually requires at least an API key. This section of the documentation assumes that you have created both the provider and agent. For example:

```objectscript
// Create provider using the API key in the OPENAI_API_KEY environment variable
Set config = ##class(%DynamicObject).%New()
Set key = $SYSTEM.Util.GetEnviron("OPENAI_API_KEY")
Do config.%Set("api_key", key)
Set provider = ##class(%AI.Provider).Create("openai", config)
// Create agent
Set agent = ##class(%AI.Agent).%New(provider)
```

Most of the examples below cover imperative agent and model configuration (that is, manually setting properties of instances), but information about these properties still apply to [declaratively created agents](#BAIHUB_agent_declarative).

<a id="BAIHUB_agent_properties"></a>

#### 2.4.1 Agent Properties

After you create an agent, you can set its properties. The following is a list of the most important properties that you can optionally set during agent creation; other properties are set automatically in other contexts:

- `Model` — String, the model to use. If unspecified, the agent uses the provider's default model. For a list of available models, use `%AI.Provider.ListModels`.
- `SystemPrompt` — String, the agent's prompt.
- `Temperature` — Float, the creativity of the LLM. Greater values mean more creative responses. This parameter is the same as your model's `temperature` [session property](BAIHUB.md#BAIHUB_agent_sessionprops). If unset, this uses the provider's default.

  If you want to set the property, set it based on your use-case:

  - `0.0-0.3` — Factual responses and reading data
  - `0.4-0.7` — General purpose
  - `0.8-1.2` — Creative activities (writing, brainstorming, etc.)
  - `1.3-2.0` — Experimental; responses can be incoherent
- `MaxIterations` — Integer, the maximum number of "turns" (that is, iterations of `%AI.Agent.Run`), where each turn consists of sending one prompt to and receiving one response from the provider's model (default: `10`).

> [!NOTE]
> This is not the same as the `max_iterations` [session property](BAIHUB.md#BAIHUB_agent_sessionprops), which controls the number of tool calls per turn.

- `AutoCompactOnTokenLimit` — Boolean, whether to summarize the conversation if you exceed the token limit. If false, the agent raises a `$$AIErrorTokenLimitExceeded` error instead (default: `0`).

The following examples show how to set the various properties on some `agent` instance:

```objectscript
Set agent.Model = "gpt-4"
Set agent.SystemPrompt = "You are a helpful assistant."
Set agent.Temperature = 0.7
Set agent.MaxIterations = 15
```

<a id="BAIHUB_agent_declarative"></a>

**2.4.1.1 Declarative Agent Configuration**

Rather than instantiating agents and setting their properties manually, you can create agents in a declarative way by creating a subclass of `%AI.Agent`; the main difference is that, to properly instantiate the agent, you need to call `%Init()` manually after `%New()`.

The following example:

- Specifies the `PROVIDER` directly as part of the agent.

  This is equivalent to instantiating and passing in the `%AI.Provider` to the constructor of `%AI.Agent`.

- Uses a macro to specify the API key with an environment variable.
- Specifies the tools available to the agent as a comma-delimited string of `%AI.Tool` or `%AI.ToolSet` class names. If you want to create an agent without any tools, you can comment out this property. This is equivalent to adding the tool to the agent manually with `%AI.Agent.UseToolSet`.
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
  Property Name As %String [ InitialExpression = "GetServerTime" ];
  Property Description As %String(MAXLEN = "") [ InitialExpression = "Gets the current system time."
   ];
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
  ```

  ```objectscript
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
  Write response.Content
  Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore
   et dolore magna aliqua.
  Set response = agent.Chat(session, "What time is it?")
  Write response.Content
  The current server time is 11:43:44
  ```

<a id="BAIHUB_agent_sessions"></a>

#### 2.4.2 Sessions

All interaction with a given agent is in the context of a session (`%AI.Agent.Session`), which maintains conversation state. To create a session, you must first create a provider and agent:

```text
// Create provider
Set config = ##class(%DynamicObject).%New()
Set key = $SYSTEM.Util.GetEnviron("OPENAI_API_KEY")
Do config.%Set("api_key", key)
Set provider = ##class(%AI.Provider).Create("openai", config)
// Create agent
Set agent = ##class(%AI.Agent).%New(provider)
Set agent.Model = "gpt-4"
Set agent.SystemPrompt = "You are a helpful assistant."
// Create session from agent
Set session = agent.CreateSession()
```

You can also create a session directly from a provider, but you still need an agent to use the various `Chat()` methods:

```objectscript
Set session = ##class(%AI.Agent.Session).Create(
    provider,                   // %AI.Provider instance
    "gpt-4",                    // model
    "You are helpful.",         // system prompt
    toolsJson,                  // (optional) tool schemas from agent.ToolManager.%Discover()
    config                      // (optional) config object with session properties
)
```

You can then interact with your chosen model. The session acts as the context for your chat and lets the agent remember and build upon earlier parts of the discussion in its `%AI.LLM.Response`:

```text
Set response = agent.Chat(session, "Is zero considered an even number?")
Write response.Content
Yes, zero is considered an even number.
Set response = agent.Chat(session, "What about positive or negative?")
Write response.Content
Zero is neither positive nor negative.
```

**2.4.2.1 Session Properties**

You can provide various properties in a `JSON` object when you create a session to control how the model behaves:

- `max_iterations` — The maximum number of tool calls an agent can make per iteration of `%AI.Agent.Run()`.
- `temperature` — A value in the range [0.0, 2.0]. This is the same property as the [agent-level property](#BAIHUB_agent_properties). If unset, it uses the provider's default.
- `max_tokens` — The response length.
- `top_p` — Controls how varied the responses are; the higher the value, the more varied the responses. As a general guideline, InterSystems recommends a value in the range [0.1-0.7].
- `presence_penalty` — A value in the range [-2.0, 2.0], how much to encourage new topics; positive values encourage new topics, while negative values penalize them.
- `frequency_penalty` — A value in the range [-2.0, 2.0], how much to discourage repetition; positive values discourage repetition, while negative values encourage it.
- `stop_sequences` — A list of strings that cause the agent to stop responding.
- `cache` — Controls whether and what parts the model should cache:
  - `enabled` — Whether to enable caching.
  - `cache_system_prompt` — Whether to cache the system prompt.
  - `cache_tool_definitions` — Whether to cache tool definitions.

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

**2.4.2.2 Session Management**

`%AI.Agent.Session` provides various methods for inspecting and managing its state.

**Inspecting Sessions**

To get general information about the session, use `%AI.Agent.Session.GetStats()`:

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

To inspect your conversation context, use `%AI.Agent.Session.GetContext()`:

```objectscript
Set messages = session.GetContext()
Set iter = messages.%GetIterator()
While iter.%GetNext(.i, .msg) { Write msg.role, ": ", $EXTRACT(msg.content, 1, 80), "...", ! }
user: Is zero considered an even number?...
assistant: Yes, zero is considered an even number because it can be divided evenly by 2. In...
user: What about infinity?...
assistant: Infinity is not considered an even number because it's not a number at all in th...
```

**Saving and Restoring Session State**

You can save conversation state at a checkpoint and then restore it later. This can be useful for branching conversations or recovering from errors.

To save your session, use `%AI.Agent.Session.AddCheckpoint`, specifying the name of the checkpoint and an optional note:

```objectscript
// Save a checkpoint after the user confirms their request
Do session.AddCheckpoint("First Checkpoint", "My first checkpoint")
Do session.AddCheckpoint("Second Checkpoint")
```

Then, if you want to rewind back to that checkpoint, use `%AI.Agent.Session.RewindTo()`, specifying the name of the checkpoint:

```objectscript
Do session.RewindTo("First Checkpoint")
```

To get a list of your current checkpoints, use `%AI.Agent.Session.ListCheckpoints()`. This returns information about your checkpoints in a `%DynamicArray`:

```objectscript
Set checkpoints = session.ListCheckpoints()
ZWrite checkpoints
checkpoints=[
    {"name":"First Checkpoint","message_index":0,"note":"My first
checkpoint","created_at":"2026-06-10T17:07:28.789125261+00:00"},
    {"name":"Second Checkpoint","message_index":0,"created_at":"2026-06-10T17:15:29.658711743+00:00"}
]
```

To remove a checkpoint, use `%AI.Agent.Session.RemoveCheckpoint()`, specifying the name of the checkpoint:

```objectscript
DO session.RemoveCheckpoint("First Checkpoint")
```

`%AI.Agent.Session.Fork()` creates a deep copy of the session. This does not modify the original session; forked sessions are independent. This can be helpful, for example, for exploring different approaches to the same problem.

By default, forked sessions do not inherit the statistics of the original session. To override this behavior, use **Fork(1)**:

```objectscript
Set main = session
Set branch  = session.Fork()
Set branchWithOriginalStats = session.Fork(1)
// Run different paths
Set r1 = agent.Chat(main,   "Try approach A")
Set r2 = agent.Chat(branch, "Try approach B")
Set r3 = agent.Chat(branch, "Try approach C")
```

```objectscript
// keepStats:1 copies current stats into the fork (default is fresh stats)
Set fork2 = session.Fork(1)
```

**Resetting Session State**

To selectively clear parts of your session state:

```objectscript
Do session.Reset()          // Clear everything (context, stats, checkpoints, summary)
Do session.ResetContext()   // Clear context and checkpoints; preserve stats
Do session.ResetStats()     // Reset stats only; context and checkpoints are preserved
```

<a id="BAIHUB_agent_binarycontent"></a>

#### 2.4.3 Sending Multi-Modal Content to Agents

To send multi-modal content like images to an agent, construct the content with the `%AI.LLM.ContentPart` API and then pass it to your agent with `%AI.Agent.ChatWithContent`. `%AI.LLM.ContentPart` expects the content of the image to be Base64-encoded:

```text
Set tinyPng = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk" _
"+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="
Set content = ##class(%AI.LLM.ContentPart).Build(
    ##class(%AI.LLM.ContentPart).Text("Describe what you see in this image in one sentence."),
    ##class(%AI.LLM.ContentPart).ImageData(tinyPng, "image/png")
)
// The model must be able to view images; the default model for a given provider
// does not necessarily have this capability
Set agent.Model = "gpt-4o"
Set response = agent.ChatWithContent(session, content)
Write response.Content
The image is a solid green square.
```

The following method generalizes this process; it takes a path to an image and a prompt and returns a `%AI.LLM.ContentPart`:

```objectscript
Class Sample.MultiModal Extends %RegisteredObject
{
ClassMethod CreateContentPart(imagePath As %String, prompt As %String) As %AI.LLM.ContentPart
{
    // Read and encode image in Base64
    Set stream = ##class(%Stream.FileBinary).%New()
    Do stream.LinkToFile(imagePath)
    Set bytes = stream.Read(stream.Size)
    Set base64 = $SYSTEM.Encryption.Base64Encode(bytes)
    Set extension = $piece(imagePath, ".", *)
    // Construct the ContentPart
    Set contentPart = ##class(%AI.LLM.ContentPart).Build(
        ##class(%AI.LLM.ContentPart).Text(prompt),
        ##class(%AI.LLM.ContentPart).ImageData(base64, "image/" _ extension)
    )
    Return contentPart
}
}
```

Usage:

```text
Set contentPart = ##class(Sample.MultiModal).CreateContentPart("/img/example.png", "Describe the image.")
Set response = agent.ChatWithContent(session, contentPart)
Write response.Content
The image shows a beaver resting on a log with lush foliage in the background.
```

You can also retrieve images from a remote source and pass them to the agent:

```objectscript
Set content = ##class(%AI.LLM.ContentPart).Build(
##class(%AI.LLM.ContentPart).Text("What do you see in this image?"),
##class(%AI.LLM.ContentPart).ImageURL("https://example.com/image.jpg"))
```

<a id="BAIHUB_tools"></a>

### 2.5 Tools

A tool is an instance of `%AI.Tool` whose methods an agent can call to help form its response. InterSystems IRIS provides some utility tools for interacting with SQL (`%AI.Tools.SQL`*), the file system (`%AI.Tools.FileSystem`*), and the shell (`%AI.Tools.ShellTools`*), but you can also define your own tools.

> [!NOTE]
> Models can only see the return values of tools and cannot, for example, inspect the contents of an [`Output` argument](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GCOS_invoking#GCOS_invoking_byref). You should write new tools with this in mind, but if you have existing business logic code that use `Output` arguments, you can simply wrap them in the tool body and extract the result before returning. For details, see [Reusing Existing Classes and Methods as Tools](#BAIHUB_tools_wrapping).

The simplest way to create tools is by extending `%AI.Tool` and defining methods (which will be called as tools) in the class body. This example defines a simple tool for counting the number of files in a directory. The `Name` and `Description` properties describe how to the LLM how the tool works:

```objectscript
Class Sample.CountFiles Extends %AI.Tool
{
Property Name As %String [ InitialExpression = "CountFiles" ];
Property Description As %String(MAXLEN = "") [ InitialExpression = "Returns the number of files in a
directory." ];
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

You can then instruct the [agent](BAIHUB.md#BAIHUB_sdk_agents) to use these tools by specifying the class name with `%AI.Agent.UseToolSet()`. The agent will automatically use the tools when they're relevant to your request:

```objectscript
Set sc = agent.UseToolSet("Sample.CountFiles")
Set session = agent.CreateSession()
Set response = agent.Chat(session, "How many files are in /home/testdir?")
Write response.Content
There are 3 files in the directory /home/testdir.
```

<a id="BAIHUB_tools_descriptions"></a>

#### 2.5.1 Tool Descriptions

It can be helpful for your model if you add descriptions to your tools and their parameters. While agents can already infer the usage a tool based on its method and parameter names, a detailed description can help agents use your tools in more intelligent ways.

There are several kinds of tool descriptions and they can be used together in the same method:

- Comments — A natural-language description of how the tool works and what its parameters mean. For example:

  ```objectscript
  /// Calculate the result of a simple arithmetic expression.
  /// a is the left operand, op is the operator (+ - * /), b is the right operand.
  ClassMethod Calculate(a As %Numeric, op As %String, b As %Numeric) As %String { ... }
  ```

- `Description` class properties — A way to describe the `%AI.Tool` or `%AI.ToolSet` at the class level. For example:

  ```objectscript
  Property Description As %String(MAXLEN = "") [ InitialExpression = "Returns the number of files in
   a directory." ];
  ```

- `DESCRIPTION` parameters — A more formal way to describe parameters. This should be used together with a standard comment description; you cannot write a description of the tool itself using the `DESCRIPTION` parameter tag, so the following example uses both:

  ```objectscript
  /// Calculate the result of a simple arithmetic expression.
  ClassMethod Calculate(
      a As %Numeric(DESCRIPTION = "Left operand"),
      op As %String(DESCRIPTION = "Operator: + - * /"),
      b As %Numeric(DESCRIPTION = "Right operand")
  ) As %String { ... }
  ```

<a id="BAIHUB_tools_toolsets"></a>

#### 2.5.2 Toolsets

A toolset (`%AI.ToolSet`) bundles `%AI.Tool`s and other `%AI.ToolSet`s together into a convenient package. You can also apply policies to toolsets to control and monitor how its constituent tools are used. For details, see [Policies](#BAIHUB_policies).

For example, suppose you have a tool for getting the server time and counting the number of files in a directory:

```objectscript
Class Sample.GetServerTime Extends %AI.Tool
{
Property Name As %String [ InitialExpression = "GetServerTime" ];
Property Description As %String(MAXLEN = "") [ InitialExpression = "Gets the current server time." ];
ClassMethod GetServerTime() As %String
{
    Return $ZTIME($PIECE($HOROLOG,",",2),1)
}
}
```

```objectscript
Class Sample.CountFiles Extends %AI.Tool
{
Property Name As %String [ InitialExpression = "CountFiles" ];
Property Description As %String(MAXLEN = "") [ InitialExpression = "Returns the number of files in a
directory." ];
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

You can compose these into a single toolset by extending `%AI.ToolSet` and including the class names of any combination of `%AI.Tool`s and `%AI.ToolSet`s in your `XData Definition`, which defines which tools are visible to the model:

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

If your method's usage or behavior isn't be obvious from its name, you can add a `<Description>`:

```xml
<Tool Name="GetServerDate" Method="GetDate">
 <Description>Returns the server date of the InterSystems IRIS instance.</Description>
</Tool>
```

**2.5.2.1 Tool Composition and Filtering**

By default, including a toolset means exposing all of its tools to the model. For example, if you `<Include>` a toolset A inside toolset B, all the tools exposed by toolset A will be visible to models that use toolset B. If you don't want to include all of the tools from toolset A, you can use a `<Filter>`.

Filters are defined in the `XData Definition` of the `%AI.ToolSet` and are applied during compile-time, so constructing tools on filters has no performance penalty.

To include a tool only if its name exactly matches a specified string, use `<Include Class=class Tool=string>`. In this example, the toolset `ReadOnlyOrders` only includes the **GetOrder** tool.

```xml
<ToolSet Name="ReadOnlyOrders">
    <!-- Only expose GetOrder, not CreateOrder, CancelOrder, etc. -->
    <Include Class="MyApp.OrderTools" Tool="GetOrder"/>
</ToolSet>
```

To match on a regular expression, use `<Include Class=classname Tool=pattern>`. A partial match is sufficient for including the tool.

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

When you need to match tools by more than one name pattern, add `<Filter>` children to your `<Include>` block. A tool will be included if it matches at least one filter. In this example, the `SelectedTools` toolset includes, from the `MyApp.InventoryTools` toolset, the methods `MGetStockLevel()`, `GetReorderPoint()`, and any methods that begin with `List`:

```xml
<ToolSet Name="SelectedTools">
    <Include Class="MyApp.InventoryTools">
        <Filter Tool="GetStockLevel"/>
        <Filter Tool="GetReorderPoint"/>
        <Filter Match="^List"/>
    </Include>
</ToolSet>
```

You can also exclude tools from a composed with with `<Exclude>`. `<Exclude>` filters are applied after `<Include>` filters and use the same semantics (exact match, regular expression, child `<Filter>` blocks).

This example first includes all tools from `MyApp.DatabaseTools` and then removes all `Delete`, `Drop`, and `Truncate` methods:

```xml
<ToolSet Name="SafeTools">
    <Include Class="MyApp.DatabaseTools"/>
    <!-- Remove destructive operations -->
    <Exclude Match="^(Delete|Drop|Truncate)"/>
</ToolSet>
```

This example includes all tools from `MyApp.AdminTools` and then applies two exact filters to exclude `ResetAllUsers()` and `WipeDatabase()` and a regular expression filter to remove `Debug` methods:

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

This example includes all tools from both `MyApp.OrderTools` and `MyApp.ProductTools` and then removes `DeleteOrder()` from `MyApp.OrderTools`. Notice that this would not remove `MyApp.ProductTools.DeleteOrder()`:

```
<ToolSet Name="CompositeTools">
    <Include Class="MyApp.OrderTools"/>
    <Include Class="MyApp.ProductTools"/>
    <!-- Remove Delete only from OrderTools, not from ProductTools -->
```

<a id="BAIHUB_tools_toolsets_composition_requirements"></a>

```xml
    <Exclude Class="MyApp.OrderTools" Tool="DeleteOrder"/>
</ToolSet>
```

**Requirement Blocks**

When you `<Include>` a tool, you can add a `<Requirement>` block inside it. The information expressed in the `<Requirement>` is accessible to [authorization and audit policies](#BAIHUB_policies) through the `metadata` objects passed to their respective methods.

For example, suppose you add the following requirements when you include `%AI.Tools.SQL` in you toolset's `XData` `Definition`:

```xml
<Include Class="%AI.Tools.SQL">
    <Requirement Name="ReadOnly" Value="1"/>
    <Requirement Name="Role" Value="%All"/>
</Include>
```

This means that when a model attempts to use the `%AI.Tools.SQL` in a tool call, the `metadata` object would contain the following information:

```
{
    "ReadOnly" : "1",
    "Role" : "%All"
}
```

You can then use this data to enforce certain restrictions on the call or fine tune how you audit it. In the above example, the requirements express that the model should have the `%All` role and that the call should be a read-only operation, so you could examine `$ROLES` to verify that the caller has `%All` and use the `call` object (which, like `metadata` is passed to `%AI.Policy.Authorization.%CanExecute`) to verify that the operation is considered read-only.

<a id="BAIHUB_tools_wrapping"></a>

#### 2.5.3 Reusing Existing Classes and Methods as Tools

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

#### 2.5.4 Stateful Tools

If you need your tools to maintain state, define a `Method` (as opposed to a `ClassMethod`). The LLM automatically instantiates a single instance of the tool class and keeps it alive for the duration of the session.

The following tool models a simple notepad and stores notes in a `Property`:

```objectscript
Class Sample.Notepad Extends %AI.Tool
{
Property Name As %String [ InitialExpression = "Notepad" ];
Property Description As %String(MAXLEN = "") [ InitialExpression = "A notepad." ];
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
SET sc = agent.UseToolSet("Sample.Notepad")
Set response = agent.Chat(session, "Make a note to buy eggs.")
Set response = agent.Chat(session, "Note the weather (chilly).")
Set response = agent.Chat(session, "I forgot the milk, so add a note for that.")
Set response = agent.Chat(session, "What do my notes say?")
Write response.Content
Here are your notes:
1. Buy eggs
2. The weather is chilly
3. Buy milk
```

<a id="BAIHUB_tools_sql"></a>

#### 2.5.5 SQL Tools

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

**2.5.5.1 %AI.Tools.SQL**

The AI Hub SDK provides the `%AI.Tools.SQL` tool for querying tables in your InterSystems IRIS instance.

The following example uses the predefined `%AI.Tools.SQL` tool:

```objectscript
Set agent = ##class(%AI.Agent).%New(provider)
Set agent.Model = "gpt-4"
Set agent.SystemPrompt = "You are a helpful assistant."
Set sc = agent.UseToolSet("%AI.Tools.SQL")
Set session = agent.CreateSession()
Set response = agent.Chat(session, "Query users.customers.")
Write response.Content
Here are the customers:
1. Customer ID: 1, Name: Alice Johnson, Email: alice@example.com
2. Customer ID: 2, Name: Bob Smith, Email: bob@example.com
3. Customer ID: 3, Name: Carol White, Email: carol@example.com
4. Customer ID: 4, Name: April May, Email: april@example.com
```

`%AI.Tools.SQL` gives your model very broad to your database's tables. If you want this access to be more granular or structured, you can define your own query.

**2.5.5.2 Class Queries**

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
Write response.Content
Here is the information I found for Alice Johnson:
- ID: 1
- Name: Alice Johnson
- Email: alice@example.com
```

**2.5.5.3 Inline Queries**

`%AI.ToolSet` lets you define SQL queries directly in its `XData Definition` using a `<Query>` block and expose it as a tool. For details on `%AI.ToolSet`, see [Toolsets](#BAIHUB_tools_toolsets).

The following example creates a query and exposes it as the tool `getCustomerInfoName`:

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
Write response.Content
Here is the information I found about April May:
- ID: 4
- Name: April May
- Email: april@example.com
```

**2.5.5.4 Dynamic SQL**

To create a dynamic SQL tool, create a method in `%AI.Tool` or `%AI.ToolSet` that constructs the query and returns the result.

Create a method that performs a dynamic SQL query:

```objectscript
Class Sample.DynamicSQL Extends %AI.Tool
{
Property Name As %String [ InitialExpression = "DynamicSQL" ];
Property Description As %String(MAXLEN = "") [ InitialExpression = "Queries the user.customers table"
 ];
// Queries the user.customers table for customers with the specified name
ClassMethod QueryCustomers(Name As %String) As %DynamicArray
{
    Set tCustomers = ##class(%DynamicArray).%New()
    Try {
        Set tStatement = ##class(%SQL.Statement).%New()
        Set tStatus = tStatement.%Prepare("SELECT ID, Name, Email FROM users.customers WHERE Name =
?")
        If $$$ISERR(tStatus) Quit
        Set tResult = tStatement.%Execute(Name)
        If tResult.%SQLCODE < 0 Quit
        While tResult.%Next() {
            Set tCustomer = ##class(%DynamicObject).%New()
            Set tCustomer.ID = tResult.%Get("ID")
            Set tCustomer.Name = tResult.%Get("Name")
            Set tCustomer.Email = tResult.%Get("Email")
            Do tCustomers.%Push(tCustomer)
        }
    }
    Catch ex {}
    return tCustomers
}
}
```

Register it with your agent:

```text
Set sc = agent.UseToolSet("Sample.CustomerQueryTool")
Set session = agent.CreateSession()
Set response = agent.Chat(session, "Get me information about the customer Bob Smith")
Write response.Content
Here is the information I found about the customer named Bob Smith:
- ID: 2
- Name: Bob Smith
- Email: bob@example.com
```

<a id="BAIHUB_tools_rag"></a>

#### 2.5.6 Smart Discovery*

You can configure your agent's `%AI.ToolMgr` to automatically find and filter out tools with RAG-based (retrieval-augmented generation) smart discovery, which reduces the size of the prompt and gives your agent a more focused set of tools to choose from:

```objectscript
// Enable Smart Discovery
Do agent.ToolMgr.EnableSmartDiscovery()
```

> [!NOTE]
> Smart discovery replaces any manual [discovery policy](#BAIHUB_policies_discovery).

<a id="BAIHUB_tools_parameters"></a>

#### 2.5.7 Tool Parameter Types

Tool parameter types are translated from their [ObjectScript types](https://docs.intersystems.com/irislatest/csp/docbook/Doc.View.cls?KEY=GOBJ_parameters_def) to a JSON Schema before being passed to your agent. While not strictly required, it's best practice to include ObjectScript type information in your tool definitions, especially for custom types, to give your agent as much information as possible about how to call your tool.

<a id="GENSYM__1"></a>

The following table shows mapping between ObjectScript types and their JSON Schema representations for primitive types:

**Table 2–1:Tool Parameter Type Mappings**

| ObjectScript Type | JSON Schema |
| --- | --- |
| %String | {"type": "string"} |
| %Integer | {"type": "integer"} |
| %Float, %Numetric,<br>%Double | {"type": "number"} |
| %Boolean | {"type": "boolean"} |
| %Date | {"type": "string", "format": "date"} |
| %Time | {"type": "string", "format": "time"} |
| %TimeStamp | {"type": "string", "format": "date-time"} |
| %DynamicObject | {"type": "object"} |
| %DynamicArray | {"type": "array"} |
| %Stream.GlobalCharacter | {"type": "string"} |
| %Stream.GlobalBinary | {"type": "string", "contentEncoding": "base64"} |
| Circular type<br>references | {"type": "object} |
| List of Class* | {"type": "array", "items": { ...schema... }} |
| Array of Class* | {"type": "object", "additionalProperties": { ...schema... }} |

The following example illustrates this mapping; when a parameter is typed to a concrete ObjectScript class (`%Persistent`, `%SerialObject`, or `%RegisteredObject`), the schema is built automatically from the type information provided by your class definition.

In this example, the `FindNearby()` method takes as argument an instance of `MyApp.Address`:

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

**2.5.7.1 %JSON.Adaptor***

If a parameter's type [extends `%JSON.Adaptor`](https://docs.intersystems.com/irislatest/csp/docbook/Doc.View.cls?KEY=GJSON_adaptor), the schema respects its JSON configuration:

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

**2.5.7.2 %DynamicArray***

For `%DynamicArray` parameters, add the `ELEMENTTYPE` schema hint to the parameter to tell the framework what the array contains. If you exclude this hint, the JSON schema will be `{"type": "array"}`.

In this example, `ELEMENTTYPE` indicates that the contents of the `items %DynamicArray` are of type `MyApp.OrderItem`:

```objectscript
ClassMethod MyMethod(
    customerId As %Integer(DESCRIPTION = "Customer ID"),
    items As %DynamicArray(ELEMENTTYPE = "MyApp.OrderItem", DESCRIPTION = "Items to order")
) As %String { ... }
```

<a id="BAIHUB_tools_classproperties"></a>

#### 2.5.8 Tool Class Properties

`%AI.Tool` and `%AI.ToolSet` have class-level parameters that control how the tool is used and behaves:

- `REQUIRESAUTH` — Boolean, whether the tool requires an [authorization policy](#BAIHUB_policies_authorization) to approve the tool call. For example:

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

- `DISCOVERYLIMIT` — String, the name of the class to which discovery should be limited. By default, [tool discovery](#BAIHUB_discovery) automatically considers the methods of all classes in a hierarchy as tools. For example, if you have a subclass `Derived` and a superclass `Base`, tool discovery will automatically consider the inherited methods of `Base` as valid tools for agents. To restrict tool discovery to `Derived`, you can add the this parameter. For example:

  ```objectscript
  Class MyApp.Derived Extends MyApp.Base
      {
          /// Only expose tools defined on MyApp.Derived and its subclasses.
          /// Methods from MyApp.Base and above are not included.
          Parameter DISCOVERYLIMIT = "MyApp.Derived";
          ClassMethod MyNewTool() As %String { ... }
      }
  ```

- `STATEFUL` — Boolean, whether the class maintains state. By default, class methods are stateless and [instance methods are stateful](BAIHUB.md#BAIHUB_agents_tools_stateful). Adding the `STATEFUL` class parameter overrides this automatic detection, letting you make class methods stateful or instance methods stateless. Note that stateful classes require a persistent session connection. For example:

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

<a id="BAIHUB_policies"></a>

### 2.6 Policies*

Policies let you control and audit how tools are used by your agents. The types of policies are as follows:

- Authorization (`%AI.Policy.Authorization`, `%AI.Policy.ConsoleAuth`) — Restricts who and under what conditions a tool can be run.
- Audit (`%AI.Policy.Audit`, `%AI.Policy.ConsoleAudit`) — Logs tool executions.
- Discovery (`%AI.Policy.Discovery`) — Dynamically constructs tools at runtime.

The general procedure for implementing a policy is as follows:

1. Extend the policy type's associated abstract class.
2. Implement the methods of the superclass, which define the how the policy behaves.
3. Attach the policy to either your agent's `%AI.ToolMgr` or declaratively specify the policy in your `ToolSet` definition:

  To attach the policy to your agent's `%AI.ToolMgr` (which applies to all of that agent's tools):

  ```objectscript
  Do agent.ToolMgr.SetAuthPolicy(##class(MyApp.AuthPolicy).%New())
  Do agent.ToolMgr.SetAuditPolicy(##class(MyApp.AuditPolicy).%New())
  Do agent.ToolMgr.SetDiscoveryPolicy(##class(MyApp.DiscoveryPolicy).%New())
  ```

  To declaratively attach the policy to a `%AI.ToolSet`, create a `<Policies>` block in its `XData Definition`. The following example attaches `MyApp.PathSanitizerPolicy` and `MyApp.FileAuditPolicy` to the `FileSystemsTools` toolset:

  ```
  XData Definition [ MimeType = application/xml ]
      {
          <ToolSet Name="FileSystemTools">
              <Description>Secure file system operations.</Description>
              <!-- Policy Definitions -->
              <Policies>
                  <!-- Authorization Policy with Configuration -->
                  <Authorization Class="MyApp.PathSanitizerPolicy">
                      <AllowedPath>/data</AllowedPath>
                      <AllowedPath>/tmp</AllowedPath>
                      <Strict>true</Strict>
                  </Authorization>
                  <!-- Audit Policy -->
                  <Audit Class="MyApp.FileAuditPolicy">
                      <LogLevel>INFO</LogLevel>
                  </Audit>
              </Policies>
      }
  ```

  For details on how toolset- and `ToolMgr`-level policies interact, see [Policy Composition](#BAIHUB_agents_policies_composition)

<a id="BAIHUB_policies_authorization"></a>

#### 2.6.1 Authorization Policies

An authorization policy is any class that extends `%AI.Policy.Authorization`. These let you control who and under what conditions an agent can use your tool.

The `%AI.Policy.Authorization.CanList()` method returns a `%Boolean` and determines whether agents can see the tool. You can use the `metadata` object passed to this method to verify if, for example, the caller has the required roles [specified by the blocks attached to the toolset itself](#BAIHUB_tools_toolsets_composition_requirements).

Assuming your agent can see the tool, the agent can then call it. When it does so, the `call` and the tool's associated `metadata` are passed to `%AI.Policy.Authorization%CanExecute()`:

- `call` — A `%DynamicObject` containing information about the call. It contains:
  - `id` — A unique identifier.
  - `name` — The name of the tool.
  - `arguments` — A `%DynamicObject` of the arguments of the call.
  - `extra` — Additional metadata for the call, if any, such as "thinking" data from the model.
- `metadata` — A `%DynamicObject` containing the toolset's [`<Requirement>`](#BAIHUB_tools_toolsets_composition_requirements).

The above information can be used to determine whether the call should be allowed, disallowed, or allowed with some modification, depending on what you return:

- `$$$ERROR` — The agent cannot make the tool call.
- `$$$OK` — The agent can make the tool call, possibly with modifications. Returning `$$$OK` lets you (optionally) perform modifications on the tool call before giving your approval. To modify the call, change the contents of the `call` argument.

In this example, `Sample.AI.Policies.PathSanitizerPolicy` implements an authorization policy that restricts and modifies the file paths allowed in tool calls. A tool that uses this policy:

- Must only use paths that match the specified `AllowedPath` prefixes.
- Assuming the path does match, the policy sanitizes the path with `%SYS.Library.File.NormalizeFilename()` and then overwrites the path specified in the tool call before giving the caller approval.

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
Method %CanExecute(tool As %String, call As %DynamicObject, metadata As %DynamicObject) As %Status
{
    // Parse arguments
    Set args = {}.%FromJSON(call.arguments)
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
            Set call.arguments = args.%ToJSON()
        }
    }
    Return $$$OK
}
}
```

<a id="BAIHUB_policies_audit"></a>

#### 2.6.2 Audit Policies

An audit policy is a class that extends `%AI.Policy.Audit`. Its `%AI.Policy.Audit.%LogExecution` method lets you log the activity of a tool call, including whether the call succeeded, the tool name, ID, arguments, and whatever it returned; this data is contained in its arguments:

- `call` — A `%DynamicObject` containing information about the call. It contains:
  - `id` — A unique identifier.
  - `name` — The name of the tool that the model originally attempted to call.
  - `arguments` — A `%DynamicObject` of the call's arguments.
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
    Method %LogExecution(call, metadata, result, duration, status)
    {
        Set log = ##class(MyApp.ToolAuditLog).%New()
        Set log.Timestamp = $ZDATETIME($HOROLOG, 3)
        Set log.ToolName = call.name
        Set log.Arguments = call.arguments.%ToJSON()
        Set log.Success = $$$ISOK(status)
        Set log.DurationMs = duration
        Set resultJson = result.%ToJSON()
        Set log.ResultSize = $LENGTH(resultJson)
        If $$$ISOK(status) {
            Set log.ResultPreview = $EXTRACT(resultJson, 1, 200)
        } Else {
            Set log.Error = $SYSTEM.Status.GetErrorText(status)
        }
        Do log.%Save()
    }
}
```

<a id="BAIHUB_policies_discovery"></a>

#### 2.6.3 Discovery Policies

When you make a request to an agent the prompt includes, in addition to your natural-language question, a catalog of tools. This catalog is populated by both tools explicitly assigned to your agent (for example, with `agent.UseToolSet("MyTools.SimpleTools")`) and the tools dynamically constructed by your discovery policy, if any. Discovery policies let you dynamically construct a set of tools from non-tool classes and methods without compile-time registration.

A discovery policy is a subclass of `%AI.Policy.Discovery` that implements the following methods:

- `%Resolve()` — Populates the tool catalog.
- `%Execute()` — Called when the agent wants to execute a particular tool made available by this policy. Because the tools created by this discovery policies involve non-tool types, this method performs the work involved with actually executing the method and then returns the results to the agent.

The following example creates a discovery policy `ClassQueryDiscovery` that dynamically adds tools that perform class queries to the agent's catalog.

`%Resolve()` constructs and pushes tools (in this case, `%AI.Tools.SQL` tools which perform class queries) to the catalog, including the tool name and description. It also creates an internal record of tools (`ToolMap`) so the discovery policy knows which tools it's responsible for executing.

`%Execute()` is called when the agent actually wants to call a particular tool. This method checks (with the `ToolMap` created by `%Resolve`) whether it's responsible for executing the tool and then performing the action advertised by the tool. Again, these tools execute a class query, so your implementation of `%Execute()` performs the "work" involved with doing the query and then returns the result to the agent.

From the agent's perspective, these dynamically constructed class query tools behave like any other tool in its catalog.

```objectscript
Include %AI
/// Dynamic tool discovery from compiled class queries.
///
/// Scans one or more ObjectScript classes for SqlProc class queries and makes each one
/// callable as an agent tool without any compile-time registration.
/// Demonstrates both halves of %AI.Policy.Discovery:
///
///   %Resolve  -- query %Dictionary.CompiledQuery for all metadata in one pass,
///                build tool specs from FormalSpec (parameters) and ResultSetReturnsSchema,
///                reusing %AI.Tool.Schema and %AI.Tools.SQL helpers
///   %Execute  -- dispatch to %PrepareClassQuery + %Execute via variadic args,
///                then format results via %AI.Tools.SQL.FormatResultSet
///
/// Tool names are prefixed with the last class-name segment, e.g.:
///   Sample.AI.Orders.Order + SearchByStatus -> Order_SearchByStatus
///
Class Sample.AI.Policies.ClassQueryDiscovery Extends %AI.Policy.Discovery
{
/// Comma-separated list of fully-qualified class names to scan.
Property Classes As %String(MAXLEN = "");
/// Maximum rows returned per query call.
Property MaxRows As %Integer [ InitialExpression = 100 ];
/// Internal dispatch table: toolname -> {class, query, params}
/// params is a $LIST of parameter names in declaration order.
Property ToolMap As %DynamicObject [ Internal ];
Method %OnNew(classes As %String, maxRows As %Integer = 100) As %Status [ Internal ]
{
    Set ..Classes = classes
    Set ..MaxRows = maxRows
    Set ..ToolMap = {}
    Return $$$OK
}
// ---------------------------------------------------------------------------
// %Resolve
// ---------------------------------------------------------------------------
Method %Resolve(catalog As %DynamicArray) As %Status
{
    Set ..ToolMap = {}
    For i = 1:1:$LENGTH(..Classes, ",") {
        Set cls = $ZSTRIP($PIECE(..Classes, ",", i), "<>W")
        If cls = "" Continue
        $$$ThrowOnError(..ResolveClass(cls, catalog))
    }
    Return $$$OK
}
Method ResolveClass(cls As %String, catalog As %DynamicArray) As %Status [ Internal, Private ]
{
    Set prefix = $PIECE(cls, ".", *)  // last segment used as tool-name prefix
    // Single query fetches all metadata needed for the tool spec and dispatch table.
    // SqlRowSpec is not used directly -- return shape comes from ResultSetReturnsSchema().
    Set rs = ##class(%SQL.Statement).%ExecDirect(,
        "SELECT Name, Description, FormalSpec " _
        "FROM %Dictionary.CompiledQuery " _
        "WHERE parent->ID = ? AND SqlProc = 1 AND Deprecated = 0 " _
        "ORDER BY Name",
        cls)
    If rs.%SQLCODE < 0 {
        Return $$$ERROR($$$SQLError, rs.%SQLCODE, rs.%Message)
    }
    While rs.%Next() {
        Set qname      = rs.%Get("Name")
        Set desc       = rs.%Get("Description")
        Set formalspec = rs.%Get("FormalSpec")
        If desc = "" Set desc = "Execute " _ cls _ " query " _ qname _ "."
        // Parse the FormalSpec into a local array; ParseFormalSpec kills parsedArgs first
        $$$ThrowOnError(..ParseFormalSpec(qname, formalspec, .parsedArgs))
        // Build parameter JSON Schema and record name order for dispatch
        Set paramschema = {"type": "object", "properties": {}, "required": []}
        Set paramorder  = ""
        For i = 1:1:parsedArgs {
            Set argname = parsedArgs(i)
            Set argtype = $GET(parsedArgs(i, 2), "%String")
            Set argdesc = ##class(%Global).Unquote($GET(parsedArgs(i, 2, "DESCRIPTION")))
            Set sc = ##class(%AI.Tool.Schema).%ElementSchema(argtype, .propschema)
            If $$$ISERR(sc) Set propschema = {"type": "string"}
            If argdesc '= "" Set propschema.description = argdesc
            Do paramschema.properties.%Set(argname, propschema)
            If '$DATA(parsedArgs(i, 3)) Do paramschema.required.%Push(argname)
            Set paramorder = paramorder _ $LB(argname)
        }
        Set toolname = prefix _ "_" _ qname
        Do catalog.%Push({
            "name":        (toolname),
            "description": (desc),
            "source":      "iris",
            "parameters":  (paramschema),
            "returns":     (##class(%AI.Tools.SQL).ResultSetReturnsSchema()),
            "metadata":    {"kind": "query", "provider": "ClassQueryDiscovery"}
        })
        Do ..ToolMap.%Set(toolname, {
            "class":  (cls),
            "query":  (qname),
            "params": (paramorder)
        })
    }
    If rs.%SQLCODE < 0 {
        Return $$$ERROR($$$SQLError, rs.%SQLCODE, rs.%Message)
    }
    Return $$$OK
}
/// Parse a compiled query FormalSpec string into a local array of argument
/// descriptors, using the IRIS compiler's own parsing routine.
///
/// After the call, parsedArgs contains:
///   parsedArgs       = total number of arguments
///   parsedArgs(i)    = argument name
///   parsedArgs(i, 2) = IRIS type (e.g. "%String", "%Integer")
///   parsedArgs(i, 2, "DESCRIPTION") = DESCRIPTION type-parameter if present
///   parsedArgs(i, 3) = default value (key absent = no default = required)
///
/// $$parseFormal^%occName is the IRIS compiler utility used internally to parse
/// method and query formal specifications.  The first argument must be "Method"
/// even for queries -- it controls how the spec is interpreted.
ClassMethod ParseFormalSpec(queryName As %String, formalSpec As %String, Output parsedArgs) As %Status
 [ Internal, Private ]
{
    Kill parsedArgs
    Try {
        Do $$parseFormal^%occName("Method", queryName, formalSpec, .parsedArgs)
    } Catch ex {
        Return ex.AsStatus()
    }
    Return $$$OK
}
// ---------------------------------------------------------------------------
// %Execute
// ---------------------------------------------------------------------------
Method %Execute(toolName As %String, args As %DynamicObject) As %DynamicObject
{
    Set entry = ..ToolMap.%Get(toolName)
    If '$ISOBJECT(entry) Return $$$NULLOREF  // not our tool
    Set cls    = entry.class
    Set qname  = entry.query
    Set porder = entry.params  // $LIST of parameter names in declaration order
    Set stmt = ##class(%SQL.Statement).%New()
    $$$ThrowOnError(stmt.%PrepareClassQuery(cls, qname))
    // Build positional args in formalspec order then spread into %Execute.
    // callArgs = 0 ensures zero-parameter queries dispatch correctly.
    Kill callArgs
    Set callArgs = 0
    For i = 1:1:$LL(porder) {
        Set callArgs($I(callArgs)) = args.%Get($LG(porder, i))
    }
    Set t0 = $zh
    // %SQLCODE on the result is checked inside FormatResultSet (returns error object on failure)
    Set rs = stmt.%Execute(callArgs...)
    Return ##class(%AI.Tools.SQL).FormatResultSet(rs, ..MaxRows, t0)
}
}
```

To use the policy, instantiate it. Recall that this particular discovery policy involves constructing class queries and presenting them to the agent as tools, so the instance is created with a comma-delimited string of the classes to query:

```objectscript
Set policy = ##class(Sample.AI.Policies.ClassQueryDiscovery).%New("Example.Order,Example.Product")
```

You can then attach the policy to your agent's `ToolMgr` (this disables [Smart Discovery](#BAIHUB_tools_rag)):

```objectscript
Do agent.ToolMgr.SetDiscoveryPolicy(policy)
```

<a id="BAIHUB_policies_examples"></a>

#### 2.6.4 Example Policies

In addition to the examples below, InterSystems IRIS provides the `%AI.Policy.ConsoleAuth` and `%AI.Policy.ConsoleAudit` classes.

In this example, the agent has access to a set of tools for reading and writing to the filesystem: `read_file`, `delete_file`, `write_file`, and `append_file`. To restrict the agent to read operations, `MyApp.ReadOnlyPolicy` implements the `%CanExecute()` method to prevent agents from using write-related tools by verifying their names (which are known to users ahead of time):

```objectscript
Class MyApp.ReadOnlyPolicy Extends %AI.Policy.Authorization
    {
        Method %CanExecute(tool As %String, call As %DynamicObject, metadata As %DynamicObject) As
%Status
        {
            // Extract tool name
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

In this example, each entry in the audit log is represented by an instance of `MyApp.ToolAuditLog`. `MyApp.DatabaseAudit` implements the `%LogExecution()` to create instances of `MyApp.ToolAuditLog`, which records details of each tool execution:

```objectscript
Class MyApp.DatabaseAudit Extends %AI.Policy.Audit
    {
        Method %LogExecution(call, metadata, result, duration, status)
        {
            Set log = ##class(MyApp.ToolAuditLog).%New()
            Set log.Timestamp = $ZDATETIME($HOROLOG, 3)
            Set log.ToolName = call.name
            Set log.Arguments = call.arguments.%ToJSON()
            Set log.Success = $$$ISOK(status)
            Set log.DurationMs = duration
            Set resultJson = result.%ToJSON()
            Set log.ResultSize = $LENGTH(resultJson)
            If $$$ISOK(status) {
                Set log.ResultPreview = $EXTRACT(resultJson, 1, 200)
            } Else {
                Set log.Error = $SYSTEM.Status.GetErrorText(status)
            }
            Do log.%Save()
        }
    }
```

<a id="BAIHUB_agents_policies_composition"></a>

#### 2.6.5 Policy Composition

Policies to be defined at two levels:

- Global — Attached to the agent's `ToolMgr`, and therefore applies to all of that agent's tools.
- ToolSet — Defined in the `%AI.ToolSet`, and therefore applies to only to the tools in that `ToolSet`.

The behavior of these composed policies varies based on the policy type:

- Authorization — Both the global-level and ToolSet-level policy must allow the execution of the tool. The global-level policy is applied first.
- Audit — Both the global-level and ToolSet audit policies take effect. The global-level policy is applied first.
- Discovery — The ToolSet-level discovery policy has priority over the global-level policy. The ToolSet-level policy is applied first.

In practice, the execution order doesn't affect how tools are used or discovered, but this information can be useful for debugging policies at a particular level if, for example, it's not clear which policy is or isn't taking effect when you see a certain behavior.

<a id="BAIHUB_subagents"></a>

### 2.7 Sub-Agents*

The InterSystems AI Hub provides an agent-nesting mechanism for implementing the recursive language model (RLM) pattern. This allows agents ("parents") to break tasks down hierarchically and delegate these subtasks to more specialized sub-agents. These sub-agents act independently with their own system prompts and conversation contexts, but they inherit all other properties from their parent agent. Sub-agents can even spawn their own sub-agents for further delegation.

The goal of this delegation is to prevent polluting the parent agent's conversation context; by creating agents for certain types of tasks, you can dedicate that sub-agent's conversation context to solving that particular problem. This generally leads to better results for both the task and subtask.

**WARNING!** Manage your nesting carefully and monitor your costs; deep nesting can be expensive. In general, you

should not exceed 2 or 3 layers of nesting.

To create a sub-agent, use the parent agent's `%AI.Agent.CreateSubAgent`. This method creates a sub-agent that inherits all the properties of its parent; only its system prompt changes:

```objectscript
// Create parent agent
Set config = ##class(%DynamicObject).%New()
Set key = $SYSTEM.Util.GetEnviron("OPENAI_API_KEY")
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
Do subagent.ToolMgr.AddTool("Sample.SimpleTools")
// Run the sub-agent
Set session = subagent.CreateSession()
Set response = subagent.Run(session, "Write a haiku.")
```

<a id="BAIHUB_skills"></a>

### 2.8 Skills*

A skill is a reusable prompt with optional helper methods.

You create a skill manually by extending `%AI.Agent.Skill` and then defining its properties in `XData` blocks. These properties include:

- `Parameter TOOLS` — A comma-separated list of `ToolSet` classes that help the agent perform the skill.
- `XData Summary` — A YAML-formatted specification of the skill:
  - `name` — The name of the skill.
  - `description` — The skill's description. This helps the agent know what it does and when to call it.
  - `parameters` — The parameters that should be passed to the skill.
  - `tags` — Keywords related to the skill.
- `XData INSTRUCTIONS` — A system prompt for the skill.

The following is an example of a very simple skill to demonstrate how to set the various properties and how to create helper methods. When a skill is used by an agent, these helper methods appear to them tools. This particular skill prompts the agent to echo back the user's input with a word count.

Create the `Echo` tool:

```objectscript
Class Sample.Echo Extends %AI.Tool
{
Property Name As %String [ InitialExpression = "Echo" ];
Property Description As %String(MAXLEN = "") [ InitialExpression = "Echoes back the provided string."
 ];
ClassMethod Echo(message As %String) As %String
{
    Return message
}
}
```

```objectscript
Class Sample.Skill Extends %AI.Agent.Skill
{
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
Write response.Content
Hello world
Set response = agent.Chat(session, "How many words did I use?")
Write response.Content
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

To prompt the agent with the skill, use `%AI.Agent.UseSkill()`:

```objectscript
// Create the provider and agent
set config = ##class(%DynamicObject).%New()
set key = $SYSTEM.Util.GetEnviron("OPENAI_API_KEY")
do config.%Set("api_key", key)
set provider = ##class(%AI.Provider).Create("openai", config)
Set agent = ##class(%AI.Agent).%New(provider)
Set agent.Model = "gpt-4"
Set agent.Temperature = 0.3
// Prompt the agent with a skill
$$$ThrowOnError(agent.UseSkill("Sample.SummarizeDocument"))
// Create a session and interact with the agent
Do agent.CreateSession()
Set response = agent.Chat(session, "What is your prompt?")
Write response.Content
My prompt is to summarize a provided document succinctly and accurately. This includes reading the
file, creating a clear, concise summary under 200 words, and focusing on key points and main conclusions.
Set response = agent.Chat(session, "Summarize the content of /vanka.txt")
Write response.Content
Vanka, a character from Anton Chekhov's story, writes a desperate letter to his grandfather, detailing
 the harsh conditions of his life as an abused and hungry orphan. He implores his grandfather to rescue
 him and cherishes his concertina, not wanting it to be given away. The tragedy is in the delivery;
Vanka, not knowing how to properly address the letter, simply writes, "To grandfather in the village."
 This makes it unlikely the letter will ever reach its destination. Despite this, Vanka falls asleep
with dreams fueled by hope.
```

<a id="BAIHUB_skills_md"></a>

#### 2.8.1 Markdown Skills

Because skills are declarative and use a consistent YAML structure for their definitions, InterSystems IRIS includes a method for importing and exporting skills as simple Markdown files so they can be easily shared.

To export an existing skill, use `%AI.Agent.Skill.ExportSkill()`, specifying a path to a directory, a path to a file, or a stream:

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

To import a skill, use `%AI.Agent.Skill.GetSkillFromURI()`, specifying a URI (local or remote):

```objectscript
// From a directory
Set skillFromDirectory = ##class(%AI.Agent.Skill).("file:///opt/skills/summarize")
// From a file path
Set skillFromFile = ##class(%AI.Agent.Skill).GetSkillFromURI("file:///opt/skills/summarize-document.md")
// From a git repository
Set skillFromRemote = ##class(%AI.Agent.Skill).GetSkillFromURI("https://github.com/myorg/skills",
"summarize")
```

You can then use the skill with `%AI.Agent.UseSkill()`, specifying the `%AI.Agent.Skill` instance returned by `GetSkillFromURI()`:

```
agent.useSkill(skillFromFile)
```

<a id="BAIHUB_auditing"></a>

### 2.9 Auditing

In addition to the auditing performed by [audit policies](#BAIHUB_policies_audit), InterSystems IRIS also performs its own auditing when certain events occur. These are all enabled by default; to change these settings, go to **System > Security Management > System** **Audit Events** in the Management Portal.

- `%System/%MCP/ToolDiscovery` — Triggered during tool discovery and includes the timestamp, username, roles, tool name, tool description, tool provider, and the tool's [`REQUIRESAUTH`](#BAIHUB_tools_classproperties).
- `%System/%MCP/ToolCall` — Triggered when a tool is called and includes the tool name, authorization policies, a timestamp of the call, and the user's username and roles. Note that this does not include the tool's arguments as they might contain sensitive information; this should be implemented by [audit policies](#BAIHUB_policies_audit).
- `%System/%MCP/Login` — Triggered during login attempts to an MCP server endpoint and includes the standard login metadata, such as the user, roles, and timestamp of the attempt.

<a id="BAIHUB_configstore"></a>

### 2.10 Config Store Integration

The Config Store is an ObjectScript API for centralized management of configuration data. Access and usage of configuration data are governed by the standard InterSystems IRIS [resource-based](#BAIHUB_configstore_permissions) security model.

> [!NOTE]
> To create a Configuration, you must have the [`%Admin_ConfigStore:U`](https://docs.intersystems.com/irislatest/csp/docbook/Doc.View.cls?KEY=GSA_using_resources) permission.

<a id="BAIHUB_configstore_overview"></a>

#### 2.10.1 API Overview

A piece of configuration data is called a configuration, which is an instance of `%ConfigStore.Configuration` and consists of the following:

- Name — String, the name of the configuration, which has the form: *area*.*type*.*subtype*.*logicalname*. The *subtype* is optional.

  For example:

  - `AI.MCP.MyServer` (subtype omitted; `MyServer` is the logical name)
  - `AI.LLM.AWSBedrock.my_other_server`
- Details — JSON objects, the actual configuration data. For example:

  ```objectscript
  set configData = {
      "model_provider": "openai",
      "model": "gpt-4o",
      "api_key": "sk-..."
  }
  ```

  You can also use a `%DynamicObject`:

  ```text
  Set config = ##class(%DynamicObject).%New()
  Do config.%Set("model_provider", "openai")
  Do config.%Set("model", "gpt-4o")
  Do config.%Set("api_key", "sk-...")
  ```

To create and save a configuration to the Config Store, use `%ConfigStore.Configuration.Create()`. This example shows how to use each field (a `*` (asterisk) indicates that the argument is required):

```objectscript
Set sampleConfigData = { "domain" : "example.com" }
Do ##class(Security.Resources).Create("ExampleReadResource")
Do ##class(Security.Resources).Create("ExampleEditResource")
Do ##(%ConfigStore.Configuration).Create(
    "Area",                      ; Area*
    "Type",                      ; Type*
    "Subtype",                   ; Subtype
    "Example",                   ; Logical name*
    sampleConfigData,            ; Details, either JSON or %DynamicObject*
    "Example Configuration",     ; Display name
    "An example configuration",  ; Description
    "ExampleReadResource",       ; Read resource; if omitted, any user can read the resource
    "ExampleEditResource",       ; Edit resource; if omitted, any user can edit the resource
    1                            ; Enables the Configuration (default: 1)
    0                            ; Validates the Configuration with a descriptor (default: 1)
)
```

The previous simple example disabled validation; this is an optional feature that allows you to define `ConfigStore.Descriptor`s for a given *area.type.subtype* and validate configurations that match that naming pattern as they're instantiated.

The following example demonstrates the validation feature by defining a descriptor for `AI.LLM` configurations. These configurations will eventually be used to create an OpenAI or Google Gemini provider, and [creating either of these providers](#BAIHUB_providers) requires provider ID and API key, so these fields are listed as required in the descriptor:

```objectscript
Class Sample.ProviderDescriptor Extends ConfigStore.Descriptor
{
    Parameter Area = "AI";
    Parameter Type = "LLM";
    Parameter Subtype = "";
    XData Schema [ MimeType = application/json ]
    {
        {
            "provider": {
                "type": "string",
                "required": true,
                "description": "The provider ID, one of the following: openai | gemini"
            },
            "api_key": {
                "type": "secret",
                "required": true,
                "description": "The API key"
            }
        }
    }
}
```

The `secret` type indicates that the data in that field should not be the secret itself, but instead be a string that references a secret stored in the [Secure Wallet](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_secrets_mgmt). This field type should be used for storing things like API keys. References to secrets are strings that use the format:

```
secret://CollectionName.SecretName.FieldName
```

For example, to create a configuration for an OpenAI model:

```objectscript
// Secure Wallet Setup
// Create Collection: AISecrets
Write ##class(Security.Resources).Create("CollUseResource")
Write ##class(Security.Resources).Create("CollEditResource")
Write ##class(%Wallet.Collection).Create("AISecrets", {"UseResource" : "CollUseResource", "EditResource"
 : "CollEditResource"})
// Create a secret containing the OpenAI API key: OpenAIKey
// (which is retrieved from the "OPENAI_API_KEY" environment variable)
Set secret = {"Usage": "CUSTOM", "Secret": {"api_key": ($SYSTEM.Util.GetEnviron("OPENAI_API_KEY"))}}
Set sc = ##class(%Wallet.KeyValue).Create("AISecrets.OpenAIKey", secret)
// Create details, referencing the api_key secret stored in the Secure Wallet
Set details = { "provider": "openai", "api_key": "secret://AISecrets.OpenAIKey#api_key" }
// Create the configuration, specifying 1 for the final argument to validate it against the descriptor
Set sc = ##class(%ConfigStore.Configuration).Create("AI", "LLM", "", "OpenAIExample", details, "", "",
 "", "", 1, 1)
```

To retrieve a saved configuration, use `%ConfigStore.Configuration.GetDetails`. The final two Boolean arguments in the call are for validation and secret resolution (that is, replacing the secret reference string with the actual secret), respectively:

```objectscript
// Retrieve details from config store
Set sc = ##class(%ConfigStore.Configuration).GetDetails("AI.LLM.OpenAIExample", .retrievedDetails, 1,
 1)
// Create provider
Set provider = ##class(%AI.Provider).Create(retrievedDetails.provider, retrievedDetails)
```

You can also retrieve data for `Parameter`s, which can be useful for [creating agents declaratively](#BAIHUB_agent_declarative):

```objectscript
// Full FQN -- used as-is
Parameter PROVIDERCONFIG = "@{config.AI.LLM.ProductionLLM}";
// Short form -- AI.LLM is prepended automatically
Parameter PROVIDERCONFIG = "@{config.ProductionLLM}";
// With subtype
Parameter PROVIDERCONFIG = "@{config.AI.LLM.OpenAI.ProductionLLM}";
```

To modify a configuration, you must have the `Use` permission on the Configuration's EditResource (if it has one) and use `%ConfigStore.Configuration.Modify()`. You can modify any of the properties of a Configuration except its name; the `name` is used to specify which Configuration to change:

```
%ConfigStore.Configuration.Modify(
    name,             ; %String
    details,          ; JSON/%DynamicObject
    displayName,      ; %String
    description,      ; %String
    readResourceName, ; %String, modifying this requires %Admin_ConfigStore:U
    editResourceName, ; %String, modifying this requires %Admin_ConfigStore:U
    enabled           ; %Boolean
    validateDetails   ; %Boolean, whether to validate the configuration with a descriptor
)
```

To not modify a particular field, leave it empty. For example, to only change the description:

```objectscript
Set sc = ##class(%ConfigStore.Configuration).Modify(
    "AI.LLM.openai",,,"New description"
)
```

To delete a configuration, use `%ConfigStore.Configuration.Delete()`:

```objectscript
do ##class(%ConfigStore.Configuration).Delete("AI.LLM.openai")
```

<a id="BAIHUB_configstore_permissions"></a>

#### 2.10.2 Required Permissions

Like other parts of InterSystems IRIS, the Config Store uses [resources](https://docs.intersystems.com/irislatest/csp/docbook/Doc.View.cls?KEY=GSA_using_resources) to control who can create, read, and modify Configurations:

- Create Configurations — Requires `%Admin_ConfigStore:U`
- Modify (with `Modify()`) Configurations — Requires the `Use` permission on the Configuration's Edit resource, if any. If you want to change the Configuration's Edit or Read resource, you also need `%Admin_ConfigStore:U`.
- Retrieve (with `Get()`) Configurations — Requires the `Use` permission on the Configuration's Read resource, if any.

<a id="BAIHUB_mcp"></a>

## 3 MCP Server

The Model Context Protocol (MCP) is a method for giving LLMs access to external systems and data. In the context of InterSystems IRIS, the MCP lets you expose tools and data in your InterSystems IRIS instance to your preferred models. Implementing this protocol is the `iris-mcp-server` binary, an MCP gateway that bridges LLM clients to InterSystems IRIS MCP server endpoints. These endpoints provide the tools to your agent.

The AI Hub is a new capability of InterSystems IRIS, and an Early Access Program is available to assist early adopters. After signing up to the EAP, you'll get advance notice of updates to the software and a channel to report feedback and issues directly to the product team.

Features marked with `*` (asterisk) are experimental and its APIs may change in a future release.

<a id="BAIHUB_mcp_quickstart"></a>

### 3.1 Configuring an MCP Endpoint (Quick Start)

The following procedure shows how to set up an MCP endpoint with some simple tools in InterSystems IRIS and how to link it to **iris-mcp-server**. The **iris-mcp-server** exposes this endpoint to your MCP client so that it can use your tools. The example uses Claude Desktop, but any LLM client that implements the MCP will work:

1. [Create a or](#BAIHUB_sdk) :

  ```objectscript
  Class Sample.GetTime Extends %AI.Tool
  {
  Property Name As %String [ InitialExpression = "GetTime" ];
  Property Description As %String(MAXLEN = "") [ InitialExpression = "Gets the current system time."
   ];
  /// Get the current server time.
  ClassMethod GetTime() As %String
  {
      Return $ZTIME($PIECE($HOROLOG,",",2),1)
  }
  }
  ```

2. Create an MCP service class, specifying the name of your tool:

  ```objectscript
  Class MyApp.MCP.MyService Extends %AI.MCP.Service
  {
      Comma-delimited list of %AI.Tools or %AI.ToolSets
      Parameter SPECIFICATION As STRING = "Sample.GetTime";
  }
  ```

3. Add an MCP server to your InterSystems IRIS and specify your service class:
  a. In the Management Portal, go to **System Administration > Security > Applications > MCP Servers**.
  b. Select **Create New MCP server***, specifying the following:
    - **Name** — `/mcp/myservice`
    - **Namespace** — `USER`
    - **Dispatch Class** — `MyApp.MCP.MyService`
    - **Enable Service** — Select this option.
    - **Allowed Authentication Methods** — For demonstration purposes, you can select **Unauthenticated**. Do not use this setting in for a real endpoint in a production environment (unless you use the [`stdio`](#BAIHUB_transport)).

      For details on authenticating MCP endpoints in production, see [MCP Server Endpoint Authentication](#BAIHUB_authentication_endpoint).

4. Configure **iris-mcp-server** to point to your InterSystems IRIS instance and its MCP server. The example below contains the contents of `config.toml`, a configuration file that specifies the InterSystems IRIS instance with `server` and the MCP server with `endpoints`:

  ```
  [mcp]
  transport = "stdio"
  [[iris]]
  name   = "local"
  server = { host = "localhost", port = 1972, username = "CSPSystem", password = "SYS" }
  pool   = { min = 2, max = 5 }
  endpoints = [
    { path = "/mcp/myservice" },
  ]
  [logging]
  level  = "info"
  output = "file"
  file   = "iris-mcp.log"
  ```

5. Configure your MCP client to point to the **iris-mcp-server** binary. This example uses Claude Desktop, so it adds the entry to `mcpServers` in `claude_desktop_config.json`:

  ```
  "mcpServers": {
    "iris": {
      "command": "C:\\InterSystems\\IRIS\\bin\\iris-mcp-server.exe",
      "args": [
        "--config=C:\\InterSystems\\IRIS\\bin\\config.toml",
        "run"
      ]
    }
  },
  ```

6. Restart your MCP client and try to ask it a question that requires the use of one of the tools that you defined. Your MCP client might prompt you to allow the use of the tool before answering your question.

  In this example, Claude Desktop uses the **GetTime** method to get the time on the current instance:

  ```
  What's the current server time?
  The current InterSystems IRIS instance time is 1:35:56 PM.
  ```

<a id="BAIHUB_mcp_config"></a>

### 3.2 Configuring iris-mcp-server

The behavior and features of **iris-mcp-server** are determined by a combination of CLI flags, a `config.toml`, and its default settings. When the same value is specified in multiple locations, the setting with the highest priority applies:

1. CLI flag (highest)
2. `config.toml`
3. Default settings (lowest)

<a id="BAIHUB_mcp_config_creds"></a>

#### 3.2.1 Credential Fields

The **iris-mcp-server** configuration file accepts several formats for credential fields:

- Literal — A string, such as `"CSPSystem"`.
- Environment variable — A string in the form `"@{env:CRED}"`, where `CRED` is an environment variable.
- Vault KV2 — A string in the form `"@{vault:path/#field}"`, where `path/` is the path relative to the [`vault_mount`](https://registry.terraform.io/providers/hashicorp/vault/latest/docs/resources/mount) and `field` is the Vault field.

  This option is only available for HashiCorp Vault users and requires you to enable the `vault` feature in your configuration file. For details, see [HashiCorp Vault Integration](#BAIHUB_vault).

As a best practice, you should prefer using either environment variables or references to HashiCorp Vault credentials over using literals.

<a id="BAIHUB_mcp_config_example"></a>

#### 3.2.2 Configuration File Reference

```
#    MCP Transport
[mcp]
transport  = "stdio"        # stdio | http | https
host       = "127.0.0.1"   # bind address for HTTP/HTTPS transports (default: 127.0.0.1)
                             # IPv6 literals are also accepted, e.g. "::1" or "::".
port       = 8080           # bind port
base_route = "/mcp"         # HTTP route prefix (default: /mcp)
# Allowed Host header values for inbound HTTP/HTTPS requests (optional).
# Localhost variants are always permitted. Default behaviour:
#   loopback bind (127.0.0.1): only localhost variants accepted.
#   public bind  (0.0.0.0):    all Host values accepted (a warning is logged).
# Set to enforce a strict allowlist on a public server:
# allowed_hosts = ["mcp.example.com", "mcp.example.com:8080"]
# An IPv6 entry must be bracketed, e.g. "[2001:db8::1]:8443".
# Peer IP allow/deny lists, in CIDR notation (optional, IPv4 and IPv6 may be
# mixed freely). Enforced at TCP-accept time, before any HTTP/TLS handshake.
# Empty allowed_networks (the default) means all peers are allowed, subject
# to denied_networks; denied_networks always takes precedence.
# allowed_networks = ["10.0.0.0/8", "2001:db8::/32"]
# denied_networks  = ["10.0.5.0/24"]
# Require a bearer token from remote (non-loopback) callers before falling
# back to a configured endpoint credential (default: false, i.e. required).
# Only set to true if you specifically want an anonymous remote caller to
# execute tools as the operator-configured [iris.user_auth] identity -- see
# "Remote MCP — OAuth Passthrough" below.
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
# TLS for the MCP HTTP transport (required when transport = "https")
# [mcp.tls]
# cert = "/etc/certs/server.crt"             # path to PEM certificate
# key  = "/etc/certs/server.key"             # path to PEM private key
# Secret references are also accepted:
# cert = "@{vault:tls/iris-mcp#certificate}"
# key  = "@{vault:tls/iris-mcp#private_key}"
#    IRIS Servers
# Use [[iris]] (double brackets) — one entry per IRIS instance.
# Multiple instances can be declared in the same file.
[[iris]]
name = "production"
# Super-server connection credentials.
# Credential fields accept a literal value, @{env:VAR}, or @{vault:path#field}.
server = { host = "iris.example.com", port = 52773, username = "@{env:WG_USER}", password =
"@{env:WG_PASS}" }
# WebSocket session pool for this instance.
pool = { min = 2, max = 10 }
# MCP endpoint paths on this InterSystems IRIS instance.
# Each entry is a CSP web application path, with optional application-layer auth.
# Auth options per endpoint:
#   username + password  ->  HTTP Basic (Authorization: Basic ...)
#   bearer               ->  Bearer token (Authorization: Bearer ...)
#   (no auth fields)     ->  unauthenticated endpoint
endpoints = [
  { path = "/mcp/myapp" },
  { path = "/mcp/secure", username = "@{env:APP_USER}", password = "@{env:APP_PASS}" },
  { path = "/mcp/api",    bearer = "@{vault:iris/prod#api_token}" },
]
# How often to retry a lost connection (default: "30s"). Accepts "30s", "1m", "500ms" etc.
reconnect_interval = "30s"
# How often to re-fetch the tool list (default: "5m").
tool_refresh_interval = "5m"
# Maximum bytes to accumulate from InterSystems IRIS for a single tool response (default: 10 MiB).
# Increase for tools that return very large payloads; decrease if your LLM has a
# small context window and is being overwhelmed by large results.
max_response_bytes = 10485760
# Maximum time to wait for a WebSocket session to open (default: "30s").
connect_timeout = "30s"
# Maximum time to wait for a tool call to complete once the connection is
# established -- covers both the REST tool-call round trip and the WebSocket
# response wait (default: "60s"). A hung/silent backend fails and releases
# the pooled connection instead of holding it indefinitely.
request_timeout = "60s"
# How long a pooled WebSocket session may sit idle before it is closed (default: "5m").
# Closing an idle session causes the InterSystems IRIS job to Halt, freeing its license slot.
# Lower values free licenses faster; higher values reduce reconnection overhead.
idle_timeout = "5m"
# Maximum number of concurrent pooled sessions per (endpoint, auth_context) pair.
# Each OAuth user or opaque token gets its own pool up to this limit.
# Prevents runaway license consumption when many distinct identities are active.
# Default: same as pool.max.
max_sessions_per_auth_context = 10
# Hard cap on total session lifetime, regardless of activity.
# When set, a session older than this is dropped the next time it becomes idle
# (InterSystems IRIS job Halts, license freed). Off by default — only idle_timeout applies.
# Useful in high-churn environments to guarantee periodic license recycling.
# max_age = "1h"
# TLS for the connection to this instance (optional).
# Presence of the tls field enables TLS; absence means plaintext.
# tls = {}                                         # system CA roots
# tls = { ca_cert = "/etc/certs/iris-ca.crt" }    # custom CA
# tls = { ca_cert = "/etc/certs/iris-ca.crt",      # mutual TLS
#          cert    = "/etc/certs/client.crt",
#          key     = "/etc/certs/client.key" }
#    OAuth 2.1 Authorization Server Proxy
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
#    Secret Provider
[secrets]
provider = "env"            # env | vault  (default: env)
# Required only when provider = "vault":
# vault_addr       = "http://127.0.0.1:8200"
# vault_token      = "s.xxxx"                # literal token
# vault_token_file = "/var/run/vault/token"  # or path to token file
# vault_mount      = "secret"                # KV v2 mount (default: secret)
#    Logging
[logging]
level  = "info"             # error | warn | info | debug
output = "stderr"           # stderr | file
# file = "/var/log/iris-mcp.log"   # required when output = "file"
#    Optional Feature Toggles
[features]
smart_discovery = false     # enable RAG tool search (requires smart-discovery feature)
telemetry       = false     # enable OpenTelemetry tracing
vault           = false     # enable Vault secret provider
monitor_ipc     = true      # run the IPC metrics server `iris-mcp-server monitor` connects to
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

- `stderr` (default) — Writes logs to `stderr`.You should not use `stderr` if `--transport stdio`; use `file` instead.
- `file` — Writes logs to the file specified by `--log-file`, which is required if `--log-output` `file`.

`--log-file path` The location to output the log file, where *path* is a file

path. This option is required if you set `--log-output` `file`.

`--config path` Where *path* is the path to a TOML configuration file.

`--transport mode` The method with which `iris-mcp-server`

communicates with InterSystems IRIS, where `mode` is one of the following:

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

<a id="BAIHUB_transport"></a>

### 3.3 Transport Modes

The transport mode is the protocol the **iris-mcp-server** uses to communicate with an MCP client.

> [!NOTE]
> This transport mode is incompatible with the [`stderr`](BAIHB.md#BAIHB_mcp_monitoring_logging) logging `output` location.

All of the following examples set up a configuration file with the relevant settings. After setting up this configuration file, you can start the **iris-mcp-server** with:

```
iris-mcp-server --config config.toml run
```

<a id="BAIHUB_transport_stdio"></a>

#### 3.3.1 stdio

The `stdio` transport mode communicates with a local MCP client through standard I/O.

The following example configures **iris-mcp-server** to use `stdio`. It also includes a section for logging directly to a file because the default logging output mode, `stderr`, is not compatible with `stdio`:

```
[mcp]
transport = "stdio"
[logging]
output = "file"
file   = "C:\\logs\\iris-mcp.log"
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

The `https` transport mode communicates with a remote MCP client through HTTPS, such as ChatGPT. This transport mode encrypts the connection with TLS, so you need to provide a server TLS certificate and key in PEM format:

The following example configures **iris-mcp-server** to use `https`:

```
[mcp]
transport = "https"
host      = "127.0.0.1"
port      = 8443
[mcp.tls]
cert = "/etc/certs/server.crt"
key  = "/etc/certs/server.key"
```

Alternatively, if you use HashiCorp Vault and have [enabled integration](#BAIHUB_vault), then you specify the `cert` and `key` from your Vault:

```
[mcp.tls]
cert = "@{vault:tls/iris-mcp#certificate}"
key  = "@{vault:tls/iris-mcp#private_key}"
```

<a id="BAIHUB_transport_allowedhosts"></a>

#### 3.3.4 Allowed Hosts and Networks

When using `http` or `https` transport and binding to `0.0.0.0`, you can configure **iris-mcp-server** to validate the `Host` header on incoming requests to prevent DNS rebinding attacks.

To validate incoming requests, you can provide a list of allowed hosts in `mcp.allowed_hosts`:

```
[mcp]
transport     = "http"
host          = "0.0.0.0"
port          = 8080
allowed_hosts = ["mcp.example.com", "mcp.example.com:8080", "[2001:db8::1]:8443"]
```

This can be useful in cases where for example, your InterSystems IRIS instance and **iris-mcp-server** are in a container in AWS and are behind a load balancer hosted on `mcp.example.com`. MCP clients would therefore send requests to `mcp.example.com`, which would then forward those requests to **iris-mcp-server**. If you set `allowed_hosts`, it will validate that the requests are coming from the hosts you expect (the load balancer, `mcp.example.com`, in this case).

You can also specifically allow or deny particular networks by IP address. If the same IP address is specified in both lists, it is denied:

```
# Peer IP allow/deny lists, in CIDR notation (optional, IPv4 and IPv6 may be
# mixed freely). Enforced at TCP-accept time, before any HTTP/TLS handshake.
# Empty allowed_networks (the default) means all peers are allowed, subject
# to denied_networks; denied_networks always takes precedence.
# allowed_networks = ["10.0.0.0/8", "2001:db8::/32"]
# denied_networks  = ["10.0.5.0/24"]
```

<a id="BAIHUB_connectionpool"></a>

### 3.4 Connection Pools

Each InterSystems IRIS instance has its own WebSocket session pool, the size of which is determined by `pool = {` `min, max }`, where:

- `min` — The number of connections that should be kept in the pool when idle.
- `max` — The maximum number of connections in the pool. As a general rule, this value should be at least as large as the number of simultaneous tool calls you expect to have.

Each pool slot is one WebSocket connection to InterSystems IRIS (one concurrent, in-flight tool call per slot).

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

Each pooled session corresponds to one InterSystems IRIS license slot (job). Three settings control how long sessions live:

- `idle_timeout` — (Default: "5m") How long, a session can be idle before it is closed, which halts the InterSystems IRIS job and frees its license. This parameter is a string and accepts values with units such as `"70ms"` (70 milliseconds), `"1m"` (one minute), `"2h"` (two hours), and so on.

  For OAuth sessions, InterSystems IRIS validates a Bearer token once when the WebSocket session is opened. It does not re-validate the token while the session is running; a session stays alive even after the token expires. `idle_timeout` is therefore the primary mechanism for cleaning up stale-token sessions; you should set `idle_timeout` to a value less than or equal to your OAuth token lifetime so that expired sessions are recycled before the next token rotation.

- `max_sessions_per_auth_context` — (Default: `pool.max`) The maximum number of sessions per token identity (OAuth or otherwise).
- `max_age` — (Default: None; only `idle_timeout` applies) The maximum length of a session. If a session's length exceeds this, it is closed the next time it's idle. This parameter is a string and accepts values with units such as `"70ms"` (70 miliseconds), `"1m"` (one minute), `"2h"` (two hours), and so on.

In deployments with many OAuth users (each user gets their own session pool), lower `idle_timeout` and set `max_sessions_per_auth_context` to prevent license exhaustion:

```
[[iris]]
name                          = "production"
server                        = { host = "iris.example.com", port = 1972, username = "CSPSystem",
password = "SYS" }
pool                          = { min = 2, max = 10 }
idle_timeout                  = "5m"   # free licenses after 5 minutes idle
max_sessions_per_auth_context = 3    # each user may have at most 3 concurrent sessions
max_age                       = "1h"  # recycle sessions after 1 hour regardless of activity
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

<a id="BAIHUB_authentication"></a>

### 3.5 Authentication

A connection between **iris-mcp-server** and InterSystems IRIS consists of two different authentication layers. For the purposes of the **iris-mcp-server**, you must authenticate to both layers:

1. Layer 1 — Authentication to the InterSystems IRIS superserver
2. Layer 2 — User authentication to an [MCP server endpoint](#BAIHUB_mcp_quickstart).

<a id="BAIHUB_authentication_superserver"></a>

#### 3.5.1 Superserver Authentication (Layer 1)

To authenticate to InterSystems IRIS with the **iris-mcp-server**, provide the credentials of a privileged gateway user (such as [CSPSystem](https://docs.intersystems.com/irislatest/csp/docbook/Doc.View.cls?KEY=GSA_config_user_accounts_predefined)) in the `server` inline table:

```
server = { host = "iris.example.com", port = 1972, username = "CSPSystem", password = "SYS" }
```

<a id="BAIHUB_authentication_endpoint"></a>

#### 3.5.2 User Authentication to an MCP Server Endpoint (Layer 2)

To authenticate to an [MCP server endpoint](#BAIHUB_mcp_quickstart) with the **iris-mcp-server**, provide the credentials in the `endpoints` array, where each entry consists of an inline table of a path and credentials. The following example shows how to provide credentials depending on their **Allowed Authentication Methods**:

```
endpoints = [
  # Unauthenticated (should only be used with stdio, if at all) or OAuth2.
  # For OAuth2, the credentials are provided to your authorization server and the token is used to
validate
  # to the resource server (the resource being the MCP server endpoint); it is not stored in the
configuration file.
  { path = "/mcp/myservice" },
  # Password or LDAP
  { path = "/mcp/myotherservice", username = "myUser", password = "myPassword" },
]
```

**3.5.2.1 OAuth Integration**

You can configure InterSystems IRIS to be your OAuth resource server and have it protect MCP server endpoint through a resource mapping.

If you want to use InterSystems IRIS as a resource server (where the MCP server endpoint is the protected resource):

1. In **System Administration > Security > System Security > Authentication/Web Session Options**, verify that **Allow OAuth2** **authentication** is selected.
2. In **System Administration > Security > Applications > MCP Servers**, select your MCP server endpoint.
3. In **Allowed Authentication Methods**, select **OAuth2**.
4. Configure [InterSystems IRIS as an OAuth resource server](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_iam_oauth).
5. Verify that the resource server is responsible for the MCP Server endpoint. This is specified in the resource mapping (**System Administration > Security > OAuth 2.0 > Resource Server > Mappings**) and its associated **Key**, which should either contain the name of the name of your MCP server endpoint (for example, `/mcp/myservice`) or a `*` (asterisk) which matches all web application and MCP server endpoint names.

<a id="BAIHUB_authentication_endpoint_oauthpassthrough"></a>

**3.5.2.2 OAuth Passthrough (Remote MCP)**

When **iris-mcp-server** uses an HTTP-based transfer mode (that is, `http` or `https`), each MCP client session contains an `Authorization` header (commonly an OAuth 2.0 Bearer token). **iris-mcp-server** forwards this header value, unchanged, to the InterSystems IRIS MCP endpoint in every request within that session. This is called OAuth Passthrough. Any valid scheme works without server-side changes.

OAuth Passthrough is always active for the HTTP-based transfer modes; the credentials provided for each endpoint acts as a fallback only when no `Authorization` header arrives from the MCP client.

For InterSystems IRIS to validate incoming `Bearer` tokens automatically, OAuth authentication must be enabled on the [MCP server endpoint](#BAIHUB_mcp_quickstart). When enabled, InterSystems IRIS validates the token when the WebSocket session is opened; by the time a tool call runs, the MCP client would have already authenticated to the endpoint using their token.

> [!NOTE]
> For JWT tokens, expired Bearer tokens (indicated by its `exp` claim) are rejected by **iris-mcp-server** before they reach InterSystems IRIS; this optimization is not available for opaque tokens.

**3.5.2.3 iris-mcp-server as an OAuth Proxy**

If you use InterSystems IRIS as your OAuth resource server, you can configure **iris-mcp-server** to act as its proxy for all OAuth flows sent to InterSystems IRIS. It does this by providing its own OpenID Connect Discovery endpoint, rewriting the endpoints to point to **iris-mcp-server** instead of your InterSystems IRIS instance, keeping the InterSystems IRIS instance hidden.

With **iris-mcp-server** as a proxy for your resource server, the authentication process is as follows:

1. The MCP client sends a request to the OpenID Connect Discovery endpoint ([RFC 8414](https://www.rfc-editor.org/rfc/rfc8414.html)) exposed by the **iris-mcp-server** (`GET /.well-known/oauth-authorization-server`).
2. **iris-mcp-server** retrieves the authorization server metadata from InterSystems IRIS, rewrites all endpoint URLs to point to **iris-mcp-server** (replacing the InterSystems IRIS host), and returns this rewritten version to the MCP client.
3. The client uses the discovered endpoints to obtain a token. All requests go to the **iris-mcp-server** proxy, which sends them to InterSystems IRIS.
4. The client uses the resulting Bearer token for MCP calls: **iris-mcp-server** forwards the token to InterSystems IRIS using [OAuth Passthrough](#BAIHUB_authentication_endpoint_oauthpassthrough).

To enable this behavior:

1. Configure InterSystems IRIS as a [resource server](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_iam_oauth#ROARS_iam_oauth_resource).
2. Add an `[oauth]` section to your configuration file. In the example below, `production` refers to the `name` of the InterSystems IRIS instance specified in the `[[iris]]` section of the configuration file (`iris[0].name`); this instance acts as the authorization server for all MCP endpoints:

  ```
  [oauth]
  iris = "production"          # name of the [[iris]] section whose InterSystems IRIS instance is
  the authorization server
  # Optional: public base URL for URL rewriting in the AS metadata response.
  # If omitted, derived from the incoming Host header.
  # Set explicitly when running behind a reverse proxy that does not forward Host accurately.
  host = "https://mcp.example.com"
  # Optional: path to fetch AS metadata from InterSystems IRIS.
  # Defaults to /.well-known/oauth-authorization-server (RFC 8414 standard).
  # Override when the AS metadata is served at a non-standard path.
  # well_known_path = "/custom/as-metadata"
  # Optional: additional URL prefixes to allow through the proxy beyond those
  # listed in the AS metadata. Use for IRIS login pages served outside the
  # standard OAuth prefix when supporting the Authorization Code flow interactively.
  # allowed_paths = ["/csp/sys/auth"]
  ```

> [!NOTE]
> InterSystems IRIS must be configured with its public issuer URL (the value of `host`, which is the URL that MCP clients use to reach the **iris-mcp-server**) so that the `issuer` field in the authorization server metadata matches the `iss` claim in issued tokens; while **iris-mcp-server** is capable of rewriting endpoint URLs, it cannot rewrite `iss` claims. A mismatch in the `issuer` and the `iss` claim will cause clients that validate the `iss` to reject otherwise valid tokens.

<a id="BAIHUB_vault"></a>

### 3.6 HashiCorp Vault Integration

You can integrate **iris-mcp-server** with HashiCorp Vault by enabling the `vault` feature and pointing **iris-mcp-server** to your Vault.

All secret references are resolved once at startup before any connections are established. If any secret fails to resolve, the **iris-mcp-server** exits with an error.

The following example configures **iris-mcp-server** to use secrets from a local Vault and shows how to reference secrets in various credential fields:

1. Add information about your Vault to the `secrets` section of your configuration file:

  ```
  [secrets]
  provider         = "vault"
  vault_addr       = "http://127.0.0.1:8200"
  vault_token      = "@{env:VAULT_TOKEN}"         # token as env var reference
  # vault_token_file = "/var/run/vault/token"     # or path to a token file
  vault_mount      = "secret"                     # KV v2 mount name (default: "secret")
  [features]
  vault = true
  ```

> [!NOTE]
> For Kubernetes, use `vault_token_file` with a [projected service account token](https://developer.hashicorp.com/vault/docs/auth/kubernetes) volume rather than storing a static token in a secret. To do this, mount the projected token at a path like `/var/run/secrets/vault/token` and set `vault_token_file` to that path. This token is automatically rotated by Kubernetes and reread by **iris-mcp-server** on the next startup.

2. Reference your secrets in credential fields using the format `@{vault:path#field}`, where the `path` is relative to `vault_mount`.

  For example, with `vault_mount = secret`, the reference `@{vault:iris/gateway#password}` reads the field `password` from the Vault KV2 secret at `secret/data/iris/gateway`:

  ```
  [[iris]]
  name   = "production"
  server = { host = "iris.example.com", port = 52773,
            username = "@{vault:iris/gateway#username}",
            password = "@{vault:iris/gateway#password}" }
  pool   = { min = 10, max = 50 }
  endpoints = [
    { path = "/mcp/prod", bearer = "@{vault:iris/prod#app_token}" },
  ]
  ```

3. Set up the Vault secrets:

  ```
  # Enable KV v2 secrets engine (if not already enabled)
  vault secrets enable -path=secret kv-v2
  # Store InterSystems IRIS gateway credentials
  vault kv put secret/iris/gateway \
    username=CSPSystem \
    password=SYS
  # Store InterSystems IRIS application token
  vault kv put secret/iris/prod \
    app_token=eyJ...
  ```

4. Run **iris-mcp-server** with the token in the environment:

  ```
  export VAULT_TOKEN="s.xxxx"
  iris-mcp-server --config config.toml run
  ```

<a id="BAIHUB_tls"></a>

### 3.7 Using TLS

**iris-mcp-server** is associated with two connections:

- `Superserver-side` — The connection from **iris-mcp-server** to InterSystems IRIS.
- Server-side — The connection from LLM clients to **iris-mcp-server**

The sections below detail how to encrypt each connection.

<a id="BAIHUB_tls_superserver"></a>

#### 3.7.1 Superserver-Side TLS

You can encrypt the superserver-side connection between **iris-mcp-server** and InterSystems IRIS by adding the `tls` field to the `[[iris]]` entry of your configuration file. The presence of the `tls` field enables TLS and its value determines which certificates and keys to use for the connection:

- `tls = {}` — Use the system's default CA certificates to verify the identity of the InterSystems IRIS server.
- `tls = { ca_cert = path/to/ca.crt }` - Use the CA certificate `ca.crt` to verify the identity of the InterSystems IRIS server.
- `tls = { ca_cert = path/to/ca.crt, cert = path/to/client.crt, key = /path/to/client.key` `}` — (Mutual TLS only) Use the CA certificate `ca.crt` to verify the identity of the InterSystems IRIS server and present the certificate `client.crt` to InterSystems IRIS.

> [!NOTE]
> All certificates and keys must be in `PEM` format.

If you've integrated **iris-mcp-server** with [HashiCorp Vault](#BAIHUB_vault), you can reference your secrets instead:

```
tls = { ca_cert = "@{vault:tls/iris#ca_cert}" }
```

<a id="BAIHUB_tls_serverside"></a>

#### 3.7.2 Server-Side TLS (Remote MCP endpoint)

You can encrypt the connection between LLM clients and **iris-mcp-server** the MCP server endpoints by adding the `cert` and `key` fields to `[mcp.tls]`:

```
# Both from files
[mcp.tls]
cert = "/etc/certs/server.crt"
key  = "/etc/certs/server.key"
# HashiCorp Vault integration
[mcp.tls]
cert = "@{vault:tls/iris-mcp#certificate}"
key  = "@{vault:tls/iris-mcp#private_key}"
```

<a id="BAIHUB_discovery"></a>

### 3.8 Discovery

Before **iris-mcp-server** can make tools available to MCP clients, it has to fetch the list from each InterSystems IRIS MCP endpoint. This process of fetching tools is called discovery.

Discovery is deferred until the first MCP client connects to **iris-mcp-server**. When it does, **iris-mcp-server** discovers the tools from each MCP server endpoint in InterSystems IRIS.

If discovery fails (for example, if the InterSystems IRIS instance is unreachable), existing tool registrations are used as a fallback; **iris-mcp-server** makes a new discovery attempt on the next tool call.

<a id="BAIHUB_discovery_rag"></a>

#### 3.8.1 Smart Discovery (RAG)

**iris-mcp-server** supports RAG-based (Retrieval-Augmented Generation) smart tool discovery, to perform a semantic search across all registered tool descriptions. When an LLM asks for tools with a natural-language query, the relevant tools are returned automatically.

> [!NOTE]
> The embedding model is automatically downloaded from HuggingFace on first use (~25 MB).

To enable this feature in your configuration file:

```
[features]
smart_discovery = true
```

<a id="BAIHUB_discovery_refresh"></a>

#### 3.8.2 Tool Refresh

The background tool-refresh loop fetches tool lists in the interval defined by `tool_refresh_interval` (default: "5m"). This parameter is a string and accepts values with units such as `"70ms"` (70 milliseconds), `"1m"` (one minute), `"2h"` (two hours), and so on.

A `304 Not Modified` response means no change and tools are not reregistered. On a `200` response, **iris-mcp-server** only reregisters and sends notifications to MCP clients for tools that have changed.

The following example shows how to configure `tool_refresh_interval`:

```
[[iris]]
name                       = "dev"
server                     = { host = "localhost", port = 1972, username = "CSPSystem", password =
"SYS" }
pool                       = { min = 2, max = 5 }
tool_refresh_interval      = "1m"    # poll every minute
endpoints                  = [{ path = "/mcp/myapp" }]
```

<a id="BAIHUB_discovery_auto"></a>

#### 3.8.3 Endpoint Auto-Discovery

If don't specify any MCP server `endpoints` in `[[iris]]`, **iris-mcp-server** queries the InterSystems IRIS CSP application registry for all applications whose names start with `/mcp` and connects to each one automatically.

```
[[iris]]
name   = "local"
server = { host = "localhost", port = 1972, username = "CSPSystem", password = "SYS" }
pool   = { min = 2, max = 5 }
# endpoints omitted, so auto-discover /mcp* apps
```

<a id="BAIHUB_discovery_nameprefixing"></a>

#### 3.8.4 Tool Name Prefixing

When **iris-mcp-server** is connected to an MCP server endpoint, the tools provided by that endpoint are prefixed with a service ID derived from the MCP server's path. These prefixes prevent name collisions and tell the LLM which service each tool belongs to.

> [!NOTE]
> Tool name prefixes are applied even if **iris-mcp-server** is only connected to a single endpoint.

<a id="GENSYM__5"></a>

The service ID is the endpoint path of the MCP Server with the leading slash stripped and remaining slashes replaced with underscores. For example:

**Table 3–4:Tool Name Prefix Examples**

*MCP server endpoint name* *Service ID prefix* *Example tool name*

`/mcp` `mcp`

`/mcp/database` `mcp_database`

`/mcp/myapp` `mcp_myapp`

<a id="BAIHUB_discovery_reconnection"></a>

#### 3.8.5 Reconnection

If **iris-mcp-server** loses its connection to InterSystems IRIS, **iris-mcp-server** automatically attempts to reconnect in the background in the interval defined by `reconnect_interval` (default: "30s"). You do not need to restart **iris-mcp-server**.

This parameter is a string and accepts values with units such as `"70ms"` (70 milliseconds), `"1m"` (one minute), `"2h"` (two hours), and so on.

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

### 3.9 Monitoring and Telemetry

**iris-mcp-server** provides several features for monitoring and telemetry.

<a id="BAIHUB_monitoring_realtime"></a>

#### 3.9.1 Real-Time Monitoring

**iris-mcp-server** includes a live terminal dashboard that shows connection pool status, active sessions, tool call throughput, and a live log feed. These are updated every 500 milliseconds.

To use this monitoring tool:

1. Start **iris-mcp-server**. This outputs the IPC socket path in the form `/tmp/iris-mcp-PID.sock`:

  ```
  ./iris-mcp-server run
  ...
  2026-06-05 20:20:56.521  INFO IPC server listening on /tmp/iris-mcp-15108.sock (mode 0600, owner-only)
  2026-06-05 20:20:56.522  INFO IPC metrics socket: /tmp/iris-mcp-15108.sock  (iris-mcp-server monitor
   --socket /tmp/iris-mcp-15108.sock)
  ...
  ```

2. Start the monitoring tool, specifying either the socket path or PID to connect to the **iris-mcp-server**:

  Linux:

  ```
  # Unix, connect by PID
  iris-mcp-server monitor --pid 15108
  # Unix, connect by explicit socket path
  iris-mcp-server monitor --socket /run/user/1000/iris-mcp-15108.sock
  ```

  Windows:

  ```
  # Windows, connect by PID
  iris-mcp-server.exe monitor --pid 15108
  # Windows, connect by explicit socket path
  iris-mcp-server.exe monitor --socket \\.\pipe\iris-mcp-15108
  ```

3. To exit the monitoring tool, press **q**. This does not interrupt the **iris-mcp-server** process.

The monitoring tool provides the following dashboard panels:

- **GATEWAY** — Active MCP sessions, authenticated contexts (distinct OAuth identities), WebSocket sessions, error counts, and discovery cache hit rates
- **CONNECTIONS** — Per-endpoint WebSocket pool state (active, queued, idle, total), P50/P99 latency per tool, session eviction counts by reason, InterSystems IRIS connection failure breakdown by reason, HTTP pool self-heal counters (stale/healed/failed), and WebSocket session error breakdown (send, receive, stale-session)
- **TOOLS** — Per-tool call counts, success/error rates, P50/P99 execution latency, and input/output byte totals
- **LOG** — Live stream of recent INFO/WARN/ERROR log lines, color-coded by severity

The monitoring tool communicates with the **iris-mcp-server** through a local IPC channel (a named pipe on Windows and a Unix domain socket on Unix). The channel is strictly one-way; the monitor receives periodic read-only metrics and cannot send commands to the server. This local IPC channel also cannot be accessed over the network.

- Windows — Access to the monitoring tool is restricted to the user who started **iris-mcp-server**, the `SYSTEM` account, and members of the local `Administrators` group. No other local user account can connect to the monitor.
- Unix — The socket file is created with mode `0600`. Only the user who started **iris-mcp-server** and `root` can connect to the monitor.

<a id="BAIHUB_monitoring_logging"></a>

#### 3.9.2 Logging

**iris-mcp-server** has robust logging capabilities. It collects and outputs the following information:

- Connection events (connect, disconnect, reconnect)
- Tool discovery requests and ETag comparisons
- STP request/response JSON
- Smart discovery indexing

Logging is configured by specifying, in the `[logging` section of the configuration file, a log `level` and an `output` location.

The log `level` expresses the minimum level of severity that you want to record. This means that if you set the log level to `info`, the log will contain messages of severity `info` and above, which includes `info`, `warn`, and `error`. These are ordered by the most to least severe:

1. `error` (most severe)
2. `warn`
3. `info` (default)
4. `debug`

The `output` location expresses where the logs should be written:

- `stderr` (default) — Logs are written to `stderr`. This logging method is incompatible with the `stdio` [transport mode](#BAIHUB_transport_stdio).
- `output` — Logs are written to the file specified by `logging.file`.
- `file` — (Required only if `output = "file"`; ignored otherwise) A file path to write logs to.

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

#### 3.9.3 OpenTelemetry Tracing

To enable OpenTelemetry tracing:

1. Enable the `telemetry` feature in your configuration file:
2. Set up the OpenTelemetry Protocol (OTLP) endpoint with the `OTEL_EXPORTER_OTLP_ENDPOINT` environment variable.

  ```
  export OTEL_EXPORTER_OTLP_ENDPOINT="http://localhost:4317"
  ```

3. Run **Jaeger** for local trace visualization:

  ```
  docker run -d --name jaeger \
    -p 16686:16686 \
    -p 4317:4317 \
    jaegertracing/all-in-one:latest
  # View traces at http://localhost:16686
  ```

<a id="BAIHUB_troubleshooting"></a>

### 3.10 Troubleshooting

<a id="BAIHUB_troubleshooting_irisstatus"></a>

#### 3.10.1 The iris_status Diagnostic Tool

If you use the `--status-tool` flag, **iris-mcp-server** exposes a special MCP tool called `iris_status` that the LLM can call to report connection errors or startup failures. This tool only appears in the tool list when there are active errors.

If the LLM sees that the `iris_status` tool is available, it means that something went wrong. Calling it returns a structured report of all current errors:

```
iris_status result:
- mcp_database: connection failed — refused at localhost:1972
- mcp_analytics: authentication error — 403 Forbidden (check endpoint credentials)
```

This allows the LLM to proactively report issues rather than silently failing when tools are called.

> [!IMPORTANT]
> `iris_status` should only be used in a development environment.

<a id="BAIHUB_troubleshooting_connection"></a>

#### 3.10.2 Connection Failures

1. Verify that the InterSystems IRIS superserver is running on the configured port.
2. Verify that the MCP server endpoint in InterSystems IRIS (**System Administration > Security > Applications > MCP** **Servers**) exists and is enabled.
3. Verify that the **Dispatch Class** is set in the MCP server endpoint and that the class is compiled in InterSystems IRIS.
4. Verify that the credentials specified for `server.username` and `server.password` in `[[iris]]` are correct. These are gateway-level credentials for a privileged gateway user (for example, CSPSystem), not InterSystems IRIS application user credentials.
5. Verify that your firewall allows TCP connections to the InterSystems IRIS superserver port.

<a id="BAIHUB_troubleshooting_auth"></a>

#### 3.10.3 Authentication Failures (403)

The `Tool call error: 403 Forbidden` error means that you successfully [authenticated with InterSystems IRIS](#BAIHUB_authentication_superserver), but not [with the MCP server endpoint](#BAIHUB_authentication_endpoint).

1. Verify that the MCP server `endpoint` entry in `[[iris]]` has the correct credentials (`username` and `password` or `bearer`).
2. For HTTP Basic authentication: verify that the username and password are valid InterSystems IRIS credentials for a user with the required resource for that endpoint.
3. [OAuth passthrough](#BAIHUB_authentication_endpoint_oauthpassthrough): Verify that the MCP client is sending a valid `Authorization` header with its requests.
4. Verify that the MCP server's **Allowed Authentication Methods** are what you expect.

<a id="BAIHUB_troubleshooting_notools"></a>

#### 3.10.4 Connected, But Tools Do Not Appear

**iris-mcp-server** establishes the connection between your LLM and InterSystems IRIS, but you do not see any tools (or your LLM only sees the special `iris_status` tool).

First, verify whether the issue is on the InterSystems IRIS side or the LLM side:

- View the output of `iris_status` to see if it reported the source of the error. If it does not report any issues, then the error is on the InterSystems IRIS side.
- Run **iris-mcp-server** with the [log level set to](#BAIHUB_monitoring_logging) `debug` and look for the tool count logged during discovery. If this shows 0 tools, then the issue is on the InterSystems IRIS side.

If the issue is on the InterSystems IRIS side, then your tools aren't appearing because of a misconfigured MCP server:

1. Verify that the `SPECIFICATION` parameter of the MCP service class is not empty and references the correct class names.
2. Verify that all listed tool/toolset classes are compiled in the correct namespace.
3. Verify that the **Namespace** setting of all MCP servers match where the service classes are compiled.

<a id="BAIHUB_troubleshooting_discovery"></a>

#### 3.10.5 Verifying Tool Discovery

To confirm whether **iris-mcp-server** is discovering tools, verify that the startup logs contain entries in the form:

```
registered N tools from /mcp/database
```

Where *N* refers is the number of tools registered. If no tools are registered, set the logging level to `debug` and look for discovery errors.

If you have access to an InterSystems IRIS web gateway (not the superserver port), you can also send a request to the InterSystems IRIS `health` endpoint directly:

```
curl http://iris-web-gateway-host/mcp/database/v1/health
```

<a id="BAIHUB_troubleshooting_notoollist"></a>

#### 3.10.6 Particular Tool Not Shown

If a tool appears in discovery but the tool call fails or if a particular tool is not shown that particular tool might be misconfigured:

1. Verify that the `SPECIFICATION` parameter of the MCP service class includes the tool or toolset.
2. Verify that the method is public (that is, not set as `Private` or `Internal`).
3. Tool names are case-sensitive; verify the names logged during discovery by [setting the log level](#BAIHUB_monitoring_logging) to `debug`.

<a id="BAIHUB_troubleshooting_secrets"></a>

#### 3.10.7 Secret and Credential Resolution Failures

If your **iris-mcp-server** exits at startup with a secret resolution error:

1. For environment variables (`@{env:VAR}`), verify that the environment variable is set.
2. For [vault secrets](#BAIHUB_vault) (`@{vault:path#field}`), verify that the Vault specified by your configuration file is accessible. This includes:
  - Verify that `vault_addr` is reachable.
  - Verify that `vault_token` is valid.
  - Verify that you have permission for the specified secret: [**vault token lookup**](https://developer.hashicorp.com/vault/docs/commands/token/lookup)
  - Verify that the `path` in the secret reference exists.
  - Verify that the `field` in the secret reference exactly matches the one in the Vault.
