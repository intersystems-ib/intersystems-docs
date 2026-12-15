---
id: HXFHIRSTD
title: Supported FHIR Interactions and Operations
product: IRISForHealth
version: 2026.3
release: Version 2026.2
doc_date: 2026-11-12
pages: 16
source_pdf: PDF/pdfs.zip!pdfs/pdfs/HXFHIRSTD.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=HXFHIRSTD"
stale_release: true
generated_by: pdf2md.py 1.0.0
---

# Supported FHIR Interactions and Operations

## Contents

- [1 Supported FHIR Interactions](#1-supported-fhir-interactions)
  - [1.1 Searching for Resources of Multiple Types](#HXFHIRSTD_search_limitations)
  - [1.2 Search Parameter Types](#HXFHIRSTD_search_types)
  - [1.3 Search Parameters](#HXFHIRSTD_search_params)
  - [1.4 Modifiers in Search](#HXFHIRSTD_search_modifier)
  - [1.5 Prefixes in Search](#HXFHIRSTD_search_prefix)
  - [1.6 Search Result Parameters](#HXFHIRSTD_search_results)
  - [1.7 Search in Legacy Resource Repositories](#HXFHIRSTD_legacy)
    - [1.7.1 Search in Legacy Resource Repositories Older than 2024.1](#HXFHIRSTD_legacy_20241)
    - [1.7.2 Search in Legacy Resource Repositories Older than 2020.1](#HXFHIRSTD_legacy_20201)
- [2 Supported FHIR Operations](#2-supported-fhir-operations)
  - [2.1 Details of $expand Support](#HXFHIRSTD_operations_expand)
  - [2.2 Working with Functional Lists](#HXFHIRSTD_operation_functional_lists)
  - [2.3 Operation Query Parameters](#HXFHIRSTD_operation_query_parameters)
    - [2.3.1 Recursive Behavior of the _type Operation Query Parameter for $everything](#231-recursive-behavior-of-the-type-operation-query-parameter-for-everything)
  - [2.4 FHIR Profile Validation](#HXFHIRSTD_operation_validate)

<a id="HXFHIRSTD_interactions"></a>

## 1 Supported FHIR Interactions

When using the [Resource Repository](HXFHIROVW.md#HXFHIROVW_storage_json) storage strategy provided with the FHIR server, the server supports the following interactions and operations. If your custom FHIR server extends the Resource Repository, it also supports these interactions and operations by default.

[HL7® FHIR® interactions](https://www.hl7.org/fhir/http.html) are the set of actions that a FHIR client can take on resources. These interactions can be grouped according to whether they act upon an instance, a type, or the whole system. An instance is a specific instance of a resource, for example, `Patient/1` refers to an instance of a Patient resource with an `id` of `1`. A type refers to a particular FHIR resource, for example, a Patient or Observation.

The following table summarizes the support for FHIR interactions in the Resource Repository, or a custom FHIR server that has extended the Resource Repository. Click on an interaction to see how it is defined in the HL7 REST API and how to use it.

| Interaction | Level of Support |
| --- | --- |
| create | Fully supported, including conditional create. |
| read | Conditional read is not supported. |
| vread | Conditional read is not supported. |
| update | Fully supported, including conditional update. |
| patch | Supported for JSON patch documents only. Conditional patch is supported. |
| delete | Fully supported, including conditional delete. |
| history | Supported for instance interactions only, not type or system. For example, GET<br>[baseURL]/Patient/1/ history is supported, but not GET<br>_<br>[baseURL]/Patient/ history or GET [baseURL]/ history.<br>_ _<br>The count and at parameters are not supported.<br>_ _<br>Paging is not supported. |
| batch | Fully supported |
| transaction | Circular references within the bundle are not supported. |
| search | Supported with some limitations. For details, see FHIR Search Interaction. |

<a id="HXFHIRSTD_search"></a>

**The Search Interaction**

FHIR clients use the search interaction to retrieve resources from the Resource Repository. For full details about the search interaction, refer to [FHIR specification](https://www.hl7.org/fhir/search.html). The sections below summarize the default support for the search interaction when the FHIR server is using or extending the Resource Repository:

- [Searching for Resources of Multiple Types](#HXFHIRSTD_search_limitations)
- [Search Parameter Types](#HXFHIRSTD_search_types)
- [Parameters](#HXFHIRSTD_search_params)
- [Modifiers](#HXFHIRSTD_search_modifier)
- [Prefixes](#HXFHIRSTD_search_prefix)
- [Search Result Parameters](#HXFHIRSTD_search_results)

<a id="HXFHIRSTD_search_limitations"></a>

### 1.1 Searching for Resources of Multiple Types

The resource repository supports [searching for resources of multiple types](https://www.hl7.org/fhir/search.html#type) in the following contexts:

**System-level Search**

If you search without specifying one particular compartment or resource type, your search will potentially look at all resources in the repository.

The generic format for system-level searching is `GET [base]?[parameter_list]`

For example, to search for all resources updated since January 29, 2025:

`GET [base]?_lastUpdated=ge2025-01-29`

To search for multiple resource types at the System level, you can search a specified set of resource types by using `_type`; in this case, all parameters must be common to all specified types. If you do not specify a set of resource types using `_type`, resources of all types will be searched; in this case all parameters must be supported by all resource types.

For example, because both the MedicationRequest and MedicationDispense resources support the `medication` parameter, you can search for all MedicationRequest and MedicationDispense resources that have a relationship to a specific medication:

`GET [base]?_type=MedicationRequest,MedicationDispense&medication=Medication/med1`

**Compartment-level Search**

You can search within a specific resource [compartment](https://www.hl7.org/fhir/compartmentdefinition.html), a logical structure that identifies all resources related to a particular Patient, Encounter, RelatedPerson, Practitioner, or Device resource. Compartments can streamline searching.

The generic format for compartment-level searching is `GET` `[base]/[compartment_type]/[compartment_ID]/[type]?[parameter_list]`

To search for multiple resource types within the same compartment, you can use the wildcard character (*) in the `[type]` position of the query URL, and you can use the `$everything` operation:

- A simple example of how to use the wildcard character: `GET [base]/Patient/100000001/*` returns all resources in the compartment.
- You can also use the wildcard character in conjunction with any search parameters common to all the resource types the search is targeting. This is especially useful if you use the `_type` parameter. For example: `GET` `[base]/Patient/100000001/*?status=final&_type=Observation,DiagnosticReport` is supported because both the Observation and DiagnosticReport resource type include the `status` element. This query searches all Observation and DiagnosticReport resources associated with the specified patient, and returns those that are in final status.
- The wildcard syntax provides a different result than the `$everything` [operation](#HXFHIRSTD_operation_query_parameters). `GET` `[base]/Patient/100000001/*` returns any and all resources associated with the specified Patient—including, for example, a Patient’s DiagnosticReport resources. By contrast, `GET` `[base]/Patient/100000001/$everything` returns all resources associated with the Patient resource as well as resources associated with those resources. Compared with the previous search, this search would also include Practitioner resources associated with the Patient’s DiagnosticReport resources.

> [!NOTE]
> **•** For detailed information about the `_type` parameter, see [the FHIR specification](https://www.hl7.org/fhir/search.html#_type).

- By definition, searching in the Type context searches against a single specified resource type.

<a id="HXFHIRSTD_search_types"></a>

### 1.2 Search Parameter Types

Each search parameter has a [search parameter type](https://www.hl7.org/fhir/search.html#ptypes) that determines how the parameter behaves.

| Parameter Type | Level of Support |
| --- | --- |
| composite | Not supported |
| date | Fully supported |
| number | Fully supported |
| quantity | Fully supported |
| reference | *<br>Fully supported |
| string | Fully supported |
| token | Fully supported |
| uri | Fully supported |

* In addition to the reference search functionality described in the FHIR specification, chained search is supported for canonical references, including the use of the `_include` and `_revinclude` search result parameters.

<a id="HXFHIRSTD_search_params"></a>

### 1.3 Search Parameters

The following summarizes FHIR server support for [standard search parameters](https://www.hl7.org/fhir/search.html#standard) when retrieving resources from the Resource Repository.

| Parameter | Level of Support |
| --- | --- |
| content<br>_ | Not supported |
| filter<br>_ | Not supported |
| has<br>_ | Fully supported as described in the official<br>specification |
| id<br>_ | Fully supported as described in the official<br>specification |
| lastUpdated<br>_ | Fully supported as described in the official<br>specification |
| list<br>_ | Fully supported for Type-level search and Type-level<br>+ functional list search as described in the official<br>specification. Supported for system-level search only<br>when the list value is a resource ID. (For example,<br>_<br>system-level search on a functional list, which requires<br>a scoping search parameter, is not supported) |
| profile<br>_ | Fully supported as described in the official<br>specification |
| query<br>_ | Not supported |
| security<br>_ | Fully supported as described in the official<br>specification |
| source<br>_ | Fully supported |
| tag<br>_ | Fully supported as described in the official<br>specification |
| text<br>_ | Not supported |
| type<br>_ | Fully supported as described in the official<br>specification. |

<a id="HXFHIRSTD_search_modifier"></a>

### 1.4 Modifiers in Search

[Modifiers](https://www.hl7.org/fhir/search.html#modifiers) can be added to the end of a parameter to affect the results of the search.

| Modifier | Level of Support |
| --- | --- |
| :above | Supported for URI |
| :below | Supported for URI |
| :code-text | Not supported |
| :contains | Fully supported (strings and URIs) |
| :exact | Fully supported |
| :identifier | Fully supported |
| :in | Not supported |
| :iterate | Fully supported |
| :missing | Fully supported |
| :not | Fully supported |
| :not-in | Not supported |
| :of-type | Fully supported |
| :text | Supported for references and tokens, not supported<br>for strings |
| :text-advanced | Not supported |
| :[type] | Fully supported |

<a id="HXFHIRSTD_search_prefix"></a>

### 1.5 Prefixes in Search

When using search parameters of type number, date, and quantity, you can add a [prefix](https://www.hl7.org/fhir/search.html#prefix) to the parameter’s value to affect what resources match the search. For example, `[parameter]=le100` returns values that are less than or equal to 100.

| Prefix | Level of Support |
| --- | --- |
| eq | Fully supported |
| ne | Fully supported |
| gt | Fully supported |
| lt | Fully supported |
| ge | Fully supported |
| le | Fully supported |
| sa | Fully supported |
| eb | Fully supported |
| ap | Fully supported |

<a id="HXFHIRSTD_search_results"></a>

### 1.6 Search Result Parameters

[Search result parameters](https://www.hl7.org/fhir/search.html#return) help manage the resources returned by a search.

| Search result parameter | Level of Support |
| --- | --- |
| contained<br>_ | Not supported |
| containedType<br>_ | Not supported |
| count<br>_ | Fully supported as described in the official<br>specification |
| elements<br>_ | Fully supported as described in the official<br>specification |
| graph<br>_ | Not supported |
| include<br>_ | Fully supported as described in the official<br>specification |
| maxresults<br>_ | Fully supported as described in the official<br>specification.<br>Note: Queries using this parameter can be made<br>more efficient by setting the Use TOP for<br>maxresults FHIR configuration setting. See<br>_<br>the table in Configuring an Existing FHIR<br>Server for details and important considera-<br>tions. |
| revinclude<br>_ | Fully supported as described in the official<br>specification |
| score<br>_ | Not supported |
| sort<br>_ | Fully supported as described in the official<br>specification |
| summary<br>_ | Supports summary=count, summary=data, and<br>_ _<br>summary=text. For details, see the official<br>_<br>specification. |
| total<br>_ | Not supported |

<a id="HXFHIRSTD_legacy"></a>

### 1.7 Search in Legacy Resource Repositories

- [Search in legacy Resource Repositories older than 2024.1](#HXFHIRSTD_legacy_20241)
- [Search in legacy Resource Repositories older than 2020.1](#HXFHIRSTD_legacy_20201)

<a id="HXFHIRSTD_legacy_20241"></a>

#### 1.7.1 Search in Legacy Resource Repositories Older than 2024.1

Prior to version 2024.1, the Resource Repository’s search interaction was implemented using a different search strategy. This legacy strategy is still supported in this version; however, the legacy strategy provides a limited set of features compared to the current strategy that is described here.

If you have upgraded an instance with a preexisting Resource Repository to this version from a version prior to 2024.1, see [JSON Legacy SQL Strategy](HXFHIRLegacy.md#HXFHIRLegacy_SQL) for a comparison of supported features and instructions for upgrading your Resource Repository from the legacy strategy to the current strategy.

<a id="HXFHIRSTD_legacy_20201"></a>

#### 1.7.2 Search in Legacy Resource Repositories Older than 2020.1

For FHIR servers developed using InterSystems IRIS for Health 2019.4 or earlier, the data in the old Resource Repository must be migrated before using the new FHIR server architecture.

See [Migrating Data from a Pre–2020.1 Resource Repository](HXFHIRLegacy.md#HXFHIRLegacy_server_repo_migrate).

<a id="HXFHIRSTD_operations"></a>

## 2 Supported FHIR Operations

When using the [Resource Repository](HXFHIROVW.md#HXFHIROVW_storage_json) storage strategy provided with the FHIR server, the server supports the following interactions and operations. If your custom FHIR server extends the Resource Repository, it also supports these interactions and operations by default. See also [Supported FHIR Interactions](#HXFHIRSTD_interactions).

For FHIR servers that use or extend the default Resource Repository, the following operations are supported:

| Operation | Level of Support |
| --- | --- |
| $expand | Partially supported. See Details of $expand Support. |
| $everything | Fully supported for Patient and Encounter.<br>Not supported for EpisodeOfCare, Group, MedicinalProduct, or Medicinal-<br>ProductDefinition. |
| $find | Fully supported |
| $lastn | Fully supported |
| $update-functional | Not part of the FHIR specification. See Working With Functional Lists for<br>details. |
| $validate | Partially supported. See FHIR Profile Validation. |

> [!NOTE]
> For FHIR servers developed using InterSystems IRIS for Health 2019.4 or earlier, the data in the old Resource Repository must be migrated before using the new FHIR server architecture.

See [Migrating Data from a Pre–2020.1 Resource Repository](HXFHIRLegacy.md#HXFHIRLegacy_server_repo_migrate)

<a id="HXFHIRSTD_operations_expand"></a>

### 2.1 Details of $expand Support

The `$expand` operation allows you to retrieve a ValueSet resource that is a subset of a given CodeSystem or ValueSet, based on a set of predefined criteria. The output ValueSet could include expanded details. For example, given a CodeSystem that includes insurance codes for pharmaceuticals, you could specify a value set to retrieve a list of medications appropriate for children suffering from acute allergies. The output might list the matching medical codes, along with the chemical name and brand names associated with each medication.

The `$expand` operation is partially supported, as follows:

- Only the `URL`, `ValueSet`, and `ValueSetVersion` input parameters are supported.
- The `generalizes`, `child-of`, and `descendent-leaf` filter operators are not supported.
- The regular FHIR REST API read function for CodeSystem or ValueSet is only supported for ValueSet, and only for the purpose of supporting the `GET baseURL/ValueSet/id/$expand` use case. In order to use the read function in this way, you must first populate the ValueSet resources into your FHIR repository.

For additional information, see the [HL7 FHIR specification for $expand](https://www.hl7.org/fhir/valueset-operation-expand.html).

<a id="HXFHIRSTD_operation_functional_lists"></a>

### 2.2 Working with Functional Lists

A *functional list*, also called a *current resource list*, is a List resource populated with the subset of relevant information that is currently in use. For example, a patient’s `$current-problems` functional list includes only those injuries and illnesses that the patient is currently suffering; this list would not include illnesses and injuries from which the patient has fully recovered. Each functional list is specific to a particular *subject* resource, often a Patient. For full details about functional lists, see [the FHIR specification](https://hl7.org/fhir/lifecycle.html#current).

> [!NOTE]
> The particular functional lists that your FHIR server recognizes are defined in the **Functional List Configuration** field in the **Interactions Strategy Settings** section of the [server settings](HXFHIRINS.md#HXFHIRINS_server_install_configure). By default, the following functional lists are defined: `$current-problems`, `$current-medications`, `$current-allergies`, `$current-drug-allergies`. If you wish to work with a functional list that is not defined for the server, you must first add it to the **Functional List Configuration** field.

The `$update-functional` operation facilitates creation and updating of functional lists.

To update a particular functional list, use `$update-functional` in a POST query, specifying the target functional list name in the URL, and including the desired contents of the List resource in the request body, either directly as a standalone List resource or encased in a Parameters resource. If the specified List resource already exists, it will be replaced with the List resource you sent in the request body. If the specified List resource does not yet exist, it will be created with the contents of the List resource you sent.

For example:

`POST [base]/List/$update-functional?for=[subject_resource_id]&name=[functional_list_name]` `In the request body:` `{` `"resourceType": "List",` `...` `"entry": [` `{` `"item": {` `"reference": "Condition/7"` `}` `},` `{` `"item": {` `"reference": "Condition/17"` `}` `},` `{` `"item": {` `"reference": "Condition/20"` `}` `}` `]` `...` `}`

**subject_resource_id**

The resource ID of the functional list’s subject. For example, if the functional list being updated is the `$current-problems` list for Patient/123, `subject_resource_id` would be 123, and the syntax would be `for=123`.

**functional_list_name**

Set the name parameter equal to the desired functional list name. The initial $ must be escaped using a \ character. For example `name=\$current-problems`

<a id="HXFHIRSTD_operation_query_parameters"></a>

### 2.3 Operation Query Parameters

For specific operations, certain operation query parameters are supported:

| Operation | Query Parameter |
| --- | --- |
| $everything | • since is supported for Patient and Encounter,<br>_<br>and accepts a dateTime value.<br>• type is supported for Patient and Encounter.<br>_<br>See “Recursive Behavior of the type Operation<br>_<br>Query Parameter for $everything” for details. |
| $lastn | max is supported. |

<a id="HXFHIRSTD_operation_query_parameters_type"></a>

#### 2.3.1 Recursive Behavior of the _type Operation Query Parameter for $everything

When a list of resource types is provided in the `_type` query parameter for the `$everything` operation, the compartment search will return only resources of the type listed. Recursive resource reference retrieval in the compartment will skip over references to resource types that are not specified in the `_types` parameter. Some examples illustrate how the `_type` query parameter for `$everything` operates on the [Patient](https://hl7.org/fhir/compartmentdefinition-patient.html) compartment:

1. `/Patient/123/$everything?_type=DiagnosticReport,Observation` — returns DiagnosticReport and Observation resources but *not the Patient resource*.
2. `/Patient/123/$everything?_type=Observation` — returns the patient's Observation resources, even though the referring DiagnosticReport resources *are not included*, because Observation is also in the Patient compartment.
3. `/Patient/123/$everything?_type=Practitioner` — returns nothing. Practitioner is *not* in the Patient compartment, and no other resource type that could refer to Practitioner was specified.
4. `/Patient/123/$everything?_type=Patient,DiagnosticReport,Practitioner` — returns the Patient resource, all of the DiagnosticReport resources, and *only* the Practitioner resources directly referred to by the returned DiagnosticReport resources.

<a id="HXFHIRSTD_operation_validate"></a>

### 2.4 FHIR Profile Validation

> [!NOTE]
> Profile validation is currently designed to work only with FHIR version R4. Later releases will target R5.

InterSystems IRIS for Health supports profile validation by implementing part of [the FHIR standard](https://build.fhir.org/resource-operation-validate.html#2.1.27.5.8.1) for the `$validate` operation, which checks a resource against the most recent version of a specified profile.

> [!NOTE]
> Although [the standard allows use of a snapshot or a differential](https://build.fhir.org/profiling.html#snapshot), profile validation provided by InterSystems IRIS for health requires the use of a snapshot.

The following query syntax options are supported:

- You can specify the profile in the query URL:

  Query URL `POST <FHIR Endpoint>/<Resource Type>/$validate?profile=<Profile`

  `URL>|<Profile Version Number>`

  Body Resource details in XML or JSON format

  *<Profile Version Number>* is required. Note that the character separating *<Profile URL>* from *<Profile Version* *Number>* is a pipe, not a slash.

- You can provide the profile in the query body, optionally specifying a supported mode:

  Query URL `POST <FHIR Endpoint>/<Resource Type>/<Optional Resource ID>/$validate`

  Body A `Parameters` block, which must include the resource details, and which may include

  the mode and a profile, in XML or JSON format.

  Providing a profile is optional. If no profile is provided, validation is performed based on the core schema for the resource type.

  `<Optional Resource ID>` may be required or forbidden, based on the value of the `mode` parameter, as follows:

  *Value of mode* *ID Required?* *Checks Performed by $validate*

  `create` Forbidden `$validate` operation confirms that no resource ID is included,

  and compares the potential new resource to the profile or the core schema for the resource type, if no profile is provided.

  `update` Required `$validate` operation checks that a resource ID is included in

  the request URL and matches the ID in the query body, that the resource URL resource type matches the resource included in the query body, and compares the potential outcome of the update to the profile or the core schema for the resource type, if no profile is provided.

  `delete` Required `$validate` operation checks to ensure that a resource ID is

  included in the request URL. This ID is required for the deletion operation, but no profile validation occurs.

  `profile` Required `$validate` operation checks to ensure that a resource ID is

  included in the request URL, and that a profile is specified either in the request body (in a `Parameters` resource) or as a query parameter in the request URL.

  unspecified Forbidden `$validate` operation checks the resource in the query body

  against the profile or the core schema for the resource type, if no profile is provided.
