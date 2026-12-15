---
id: HXFHIRLegacy
title: Support for Legacy FHIR Implementations
product: IRISForHealth
version: 2026.3
release: Version 2026.2
doc_date: 2026-11-12
pages: 16
source_pdf: PDF/pdfs.zip!pdfs/pdfs/HXFHIRLegacy.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=HXFHIRLegacy"
stale_release: true
generated_by: pdf2md.py 1.0.0
---

# Support for Legacy FHIR Implementations

## Contents

- [1 Migrating from Legacy FHIR Technology](#1-migrating-from-legacy-fhir-technology)
- [2 Migrating Data from a Legacy FHIR Resource Repository](#2-migrating-data-from-a-legacy-fhir-resource-repository)
- [3 Migrating Legacy Transformations](#3-migrating-legacy-transformations)
  - [3.1 Migrating Transformation Productions](#HXFHIRLegacy_transforms_upgrade_production)
- [4 Upgrade a Legacy Repository to JSON Advanced SQL](#4-upgrade-a-legacy-repository-to-json-advanced-sql)
  - [4.1 Comparison of Legacy Repository to JSON Advanced SQL](#HXFHIRLegacy_SQL_repo_classes)
    - [4.1.1 Resource Repository Classes](#411-resource-repository-classes)
    - [4.1.2 General Search Limitations](#HXFHIRLegacy_SQL_repo_general)
    - [4.1.3 Search Parameter Types](#HXFHIRLegacy_SQL_search_paramtypes)
    - [4.1.4 Search Modifiers](#HXFHIRLegacy_SQL_search_mods)
    - [4.1.5 Prefixes](#HXFHIRLegacy_SQL_prefixes)
    - [4.1.6 Search Result Parameters](#HXFHIRLegacy_SQL_result_params)
  - [4.2 Migrating to JSON Advanced SQL](#HXFHIRLegacy_SQL_upgrade)

<a id="HXFHIRLegacy_convert"></a>

## 1 Migrating from Legacy FHIR Technology

> [!NOTE]
> Details about using legacy HL7® FHIR® technology (earlier than 2020.2), are in the legacy FHIR books that are

available at [InterSystems Legacy Documentation](https://docs.intersystems.com/priordocexcerpts).

To migrate a FHIR implementation from the older InterSystems FHIR architecture to the new architecture, follow the instructions in this guide:

- [Migrate Data from a Legacy FHIR Resource Repository (earlier than 2020.1)](#HXFHIRLegacy_server_repo_migrate)
- [Upgrade Legacy Transformations (earlier than 2020.2)](#HXFHIRLegacy_transforms_upgrade)
- [Upgrade a Legacy Repository to JSON Advanced SQL (earlier than 2024.1)](#HXFHIRLegacy_SQL)

<a id="HXFHIRLegacy_server_repo_migrate"></a>

## 2 Migrating Data from a Legacy FHIR Resource Repository

> [!NOTE]
> Details about using legacy HL7® FHIR® technology (earlier than 2020.2), are in the legacy FHIR books that are

available at [InterSystems Legacy Documentation](https://docs.intersystems.com/priordocexcerpts).

For FHIR servers developed using InterSystems IRIS for Health 2019.4 or earlier, the data in the old Resource Repository must be migrated before using the new FHIR server architecture. To migrate your FHIR data:

1. In the Management Portal, switch to the namespace of your legacy FHIR server, and then [create a STU3 endpoint](HXFHIRINS.md#HXFHIRINS_server_install_new).
2. Open the InterSystems Terminal and navigate to the namespace of your legacy FHIR server.
3. Run:

  ```objectscript
   do ##class(HS.FHIRServer.ConsoleSetup).Migrate()
  ```

4. Select the STU3 endpoint and confirm the migration.

<a id="HXFHIRLegacy_transforms_upgrade"></a>

## 3 Migrating Legacy Transformations

> [!NOTE]
> Details about using legacy HL7® FHIR® technology (earlier than 2020.2), are in the legacy FHIR books that are

available at [InterSystems Legacy Documentation](https://docs.intersystems.com/priordocexcerpts).

The strategy for customizing bi-directional SDA-FHIR transformations in InterSystems products was different in the legacy FHIR technology (earlier than 2020.2). This section discusses how to convert code developed to customize transformation in legacy FHIR implementations to the new FHIR architecture.

The APIs called by an application to perform transformations have changed. In the legacy implementation, applications called methods of the `HS.FHIR.DTL.Util.API.HC.Transform` class to invoke the transformation. This class is obsolete and direct calls to its methods will not work with the new FHIR architecture. Now, transformations are invoked with methods of the [`HS.FHIR.DTL.Util.API.Transform.SDA3ToFHIR`](HXFHIRPROD.md#HXFHIRPROD_transforms_api_sdafhir) and [`HS.FHIR.DTL.Util.API.Transform.FHIRToSDA3`](HXFHIRPROD.md#HXFHIRPROD_transforms_api_fhirsda) classes.

The legacy FHIR technology used callback objects to implement custom logic controlling how transformations were executed. In the new architecture, customization is accomplished by subclassing the transformation API class and overriding its methods. For information about customizing these transformation methods, see [Customizing Transformation API Classes](HXFHIRPROD.md#HXFHIRPROD_transforms_customize_api).

When upgrading from your legacy callback classes, you need to migrate the logic in your callback methods to the overridable methods in the new transformation classes. The following table summarizes the relationship between callback methods in the legacy `HS.FHIR.DTL.Util.API.HC.Callback.Default.SDA3ToSTU3` class and new overridable methods in `HS.FHIR.DTL.Util.API.Transform.SDA3ToFHIR`.

| Legacy Callback Method | New Overridable Method |
| --- | --- |
| IsDuplicate | IsDuplicate |
| AssignResourceId | GetId |
| GetIdByIdentifier | GetId |
| GetPatientId | GetId |
| GetURLPrefix | GetBaseURL |

The following table summarizes the relationship between callback methods in the legacy `HS.FHIR.DTL.Util.API.HC.Callback.Default.STU3ToSDA3` class and new overridable methods in `HS.FHIR.DTL.Util.API.Transform.FHIRToSDA3`.

| Legacy Callback Method | New Overridable Method |
| --- | --- |
| AssignEncounterNumber | GetIdentifier |
| AssignExternalId | GetIdentifier |
| GetSendingFacility | GetSendingFacility |
| GetSendingFacilityFromReference | GetSendingFacility |

One of the methods in the new transformation classes, `GetDTL()`, can be overridden to select a custom DTL class that was written for the pre-2020.2 FHIR technology. In this case, the `GetDTL()` method should call the old method `GetDTLPackageAndClass()`. For example:

```objectscript
Method GetDTL(source As HS.SDA3.DataType, DTL As %Dictionary.Classname = "") As %Dictionary.Classname
{
  // Get the standard product DTL class name for this SDA3 data type.
  Set className = ##super(source, DTL)
  Set className = ##class(HS.FHIR.DTL.Util.API.ExecDefinition).GetDTLPackageAndClass(className)
  Quit className
}
```

<a id="HXFHIRLegacy_transforms_upgrade_production"></a>

### 3.1 Migrating Transformation Productions

The business processes used to perform transformations in a FHIR interoperability production, `HS.FHIR.DTL.Util.HC.SDA3.FHIR.Process` and `HS.FHIR.DTL.Util.HC.FHIR.SDA3.Process`, have been updated to use the new transformation API. If your legacy implementation used the standard business processes, you must complete the following tasks before starting the production after the upgrade:

- Specify a value for the `FHIRMetadataSet` setting of the business process.
- If the `TransmissionMode` setting was set to **Batch**, you must change the setting to specify **transaction** or **individual**.

<a id="HXFHIRLegacy_SQL"></a>

## 4 Upgrade a Legacy Repository to JSON Advanced SQL

Version 2024.1 introduces the JSON Advanced SQL for the Resource Repository. Although it is recommended to use the JSON Advanced SQL strategy when possible, the legacy strategy is still supported. This page provides details comparing the legacy strategy to the advanced strategy, and includes migration instructions for those currently using the legacy strategy who wish to take advantage of the additional features available with the advanced strategy.

<a id="HXFHIRLegacy_SQL_mappings"></a>

<a id="HXFHIRLegacy_SQL_repo_classes"></a>

### 4.1 Comparison of Legacy Repository to JSON Advanced SQL

#### 4.1.1 Resource Repository Classes

The Resource Repository consists of the following architectural classes:

**Interactions**

- Legacy Repository Class: `HS.FHIRServer.Storage.Json.Interactions`
- Advanced Repository Class: `HS.FHIRServer.Storage.JsonAdvSQL.Interactions`

**InteractionsStrategy**

- Legacy Repository Class: `HS.FHIRServer.Storage.Json.InteractionsStrategy`
- Advanced Repository Class: `HS.FHIRServer.Storage.JsonAdvSQL.InteractionsStrategy`

**RepoManager**

- Legacy Repository Class: `HS.FHIRServer.Storage.Json.RepoManager`
- Advanced Repository Class: `HS.FHIRServer.Storage.JsonAdvSQL.RepoManager`

<a id="HXFHIRLegacy_SQL_repo_general"></a>

#### 4.1.2 General Search Limitations

The JSON Advanced SQL strategy supports searching across multiple resource types within a compartment, as described in [Wildcard Support](HXFHIRSTD.md#HXFHIRSTD_search_limitations).

The legacy strategy does *not* support searching across multiple resource types within a compartment.

<a id="HXFHIRLegacy_SQL_search_paramtypes"></a>

#### 4.1.3 Search Parameter Types

**4.1.3.1 Date, Number, and Quantity**

For searches using the date, number, or quantity search parameters, the JSON Advanced SQL strategy interprets the parameter value as an implicit range. In other words, a search for a quantity parameter with a value of 100 matches any values in the range [99.5, 100.5). This is in full conformance with the HL7® FHIR® specification for these search types (for example, [http://hl7.org/fhir/search.html#date](http://hl7.org/fhir/search.html#date)).

The legacy strategy does *not* interpret values for these search parameter types as implicit ranges.

**4.1.3.2 Reference**

For searches that use a reference parameter to search for canonical references, the JSON Advanced SQL strategy supports the use of versions within the search, as described by the FHIR specification ([https://hl7.org/fhir/search.html#versions](https://hl7.org/fhir/search.html#versions)).

The legacy strategy does *not* support versioned searches for canonical references.

<a id="HXFHIRLegacy_SQL_search_mods"></a>

#### 4.1.4 Search Modifiers

| Modifier | Legacy Strategy Support | JSON Advanced SQL Support |
| --- | --- | --- |
| :above | Supported for uri | Supported for URI |
| :below | Supported for uri | Supported for URI |
| :code-text | Not supported | Not supported |
| :contains | Supported for strings | Full support (string and URI) |
| :exact | Supported for strings except for<br>accented characters. For example,<br>?given:exact=Nino returns<br>Patient with given name Niño | Full support |
| :identifier | Not supported | Full support |
| :in | Not supported | Not supported |
| :iterate | Limited to include<br>_ | Full support |
| :missing | Not supported | Full support |
| :not | Not supported | Full support |
| :not-in | Not supported | Not supported |
| :of-type | Not supported | Full support |
| :text | Not supported | Supported for reference and token,<br>not supported for string |
| :text-advanced | Not supported | Not supported |
| :[type] | Full support | Full support |

<a id="HXFHIRLegacy_SQL_prefixes"></a>

#### 4.1.5 Prefixes

| Prefix | Legacy Strategy Support | JSON Advanced SQL Support |
| --- | --- | --- |
| eq | Full support | Full Support |
| ne | Full support | Full support |
| gt | Full support | Full support |
| lt | Full support | Full support |
| ge | Full support | Full support |
| le | Full support | Full support |
| sa | Not supported | Full support |
| eb | Not supported | Full support |
| ap | Not supported | Full support |

<a id="HXFHIRLegacy_SQL_result_params"></a>

#### 4.1.6 Search Result Parameters

| Parameter | Legacy Strategy Support | JSON Advanced SQL Support |
| --- | --- | --- |
| contained<br>_ | Not supported | Not supported |
| count<br>_ | Full support as described in the official<br>specification | Full support as described in the official<br>specification |
| elements<br>_ | Full support as described in the official<br>specification | Full support as described in the official<br>specification |
| graph<br>_ | Not supported | Not supported |
| include<br>_ | Full support as described in the official<br>specification | Full support as described in the official<br>specification |
| maxresults<br>_ | Not supported | Not supported |
| revinclude<br>_ | Full support as described in the official<br>specification | Full support as described in the official<br>specification |
| score<br>_ | Not supported | Not supported |
| sort<br>_ | Full support as described in the official<br>specification | Full support as described in the official<br>specification |
| summary<br>_ | Support for summary=count,<br>_<br>summary=data, and summary=text.<br>_ _<br>For details, see the official specification. | Support for summary=count,<br>_<br>summary=data, and summary=text.<br>_ _<br>For details, see the official specification. |
| total<br>_ | Not supported | Not supported |

<a id="HXFHIRLegacy_SQL_upgrade"></a>

### 4.2 Migrating to JSON Advanced SQL

Follow these instructions to migrate from the legacy strategy to the JSON Advanced SQL strategy with no down time:

1. Before you begin migrating from the legacy strategy to the JSON Advanced SQL strategy, perform these pre-migration steps:
  a. Evaluate your customizations of the existing repository that extends the legacy JSON strategy.
  b. Create a new strategy by extending [these classes](HXFHIRADM.md#HXFHIRADM_server_customize_arch_functionality_implement):
    - `HS.FHIRServer.Storage.JsonAdvSQL.InteractionsStrategy`
    - `HS.FHIRServer.Storage.JsonAdvSQL.RepoManager`
    - `HS.FHIRServer.Storage.JsonAdvSQL.Interactions`
  c. Migrate the relevant customizations from your legacy strategy to the new extended classes in your JSON Advanced SQL strategy.
  d. Validate that the new customizations work, and make needed fixes.
2. Begin migration by creating a new repository. To do so, execute the following command in the terminal:

  `set status = ##class(HS.FHIRServer.Storage.JsonAdvSQL.ConvertJson).Start(<endpoint_to_be_converted>, <new_strategy_key>)`

  `<new_strategy_key>` is the strategy key associated with your extended JSON Advanced SQL classes. For more information about strategy keys, see [Subclass Parameters](HXFHIRADM.md#HXFHIRADM_server_customize_arch_functionality_implement_params). For information about additional optional parameters such as `pNumWorkers` and `pWait`, see `HS.FHIRServer.Storage.JsonAdvSQL.ConvertJson` in the class reference.

  This command creates a new repository that uses existing `Resource` and `Version` tables as well as most other settings from the old repository. It creates new search tables and maps them to the `Resource` database if needed. It runs indexing of the new search tables in a background job.

3. Wait for the background job indexing the new search tables to finish. Progress and completion of this job are logged in the interoperability event log.
4. When the background job is complete, cut over from the old `Json`-based repository to the new one based on `JsonAdvSQL`, by executing the following command:

  `set status = ##class(HS.FHIRServer.Storage.JsonAdvSQL.ConvertJson).Cutover(<endpoint_to_be_converted>,<service_id_of_new_endpoint>)`

  The exact arguments to use in this command are included in the background job completion message in the interoperability event log.

  This command assocates the `cspUrl` with the new repository and disables the old one. Once this is complete, all new requests to that URL will be handled by the new `JsonAdvSQL`-based code and data structures. The search tables associated with the old repository will no longer be maintained.

5. Optional. You can clean up unnecessary parts of the old `Json`-based endpoint by executing the following command:

  `set status = ##class(HS.FHIRServer.Storage.JsonAdvSQL.ConvertJson).Cleanup(<old_repo_service_id>)`

  The old repository service ID is included in the terminal output from the cut-over process.

  The following entities are cleaned up:

  - All `HSFHIR` search tables associated with the old endpoint
  - All `HS_FHIRServer_Storage_JSON.SearchColumn` rows associated with the old service key
  - The cached `CapabilityStatement` for the old endpoint
  - The `ComparmentsIdx` index from the resource table
  - The `HS_FHIRServer.Repo` where ID = `<old_repo_service_id>`
