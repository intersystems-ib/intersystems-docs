---
id: HXFHIRMRN
title: InterSystems FHIR Server Maintenance Release Information
product: IRISForHealth
version: 2026.3
release: Version 2026.2
doc_date: 2026-11-12
pages: 12
source_pdf: PDF/pdfs.zip!pdfs/pdfs/HXFHIRMRN.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=HXFHIRMRN"
stale_release: true
generated_by: pdf2md.py 1.0.0
---

# InterSystems FHIR Server Maintenance Release Information

## Contents

- [1 InterSystems FHIR Server 2026 Release Notes](#1-intersystems-fhir-server-2026-release-notes)
  - [1.1 2026.7.0 Release Notes](#HXFHIRMRN_relnotes_202670)
    - [1.1.1 Known Issues in 2026.7.0](#HXFHIRMRN_relnotes_202670_known)
  - [1.2 2026.5.0 Release Notes](#HXFHIRMRN_relnotes_202650)
  - [1.3 2026.4.0 Release Notes](#HXFHIRMRN_relnotes_202640)
    - [1.3.1 Known Issues in 2026.4.0](#HXFHIRMRN_relnotes_202640_known)
  - [1.4 2026.3.0 Release Notes](#HXFHIRMRN_relnotes_202630)

<a id="HXFHIRMRN_relnotes"></a>

## 1 InterSystems FHIR Server 2026 Release Notes

This page contain release notes and compatibility information for all releases of InterSystems FHIR Server, starting with version 2026.3.0.

<a id="HXFHIRMRN_relnotes_202670"></a>

### 1.1 2026.7.0 Release Notes

**IF-700: CreateFromQueryString skips empty search parameters**

Previously, HS.FHIRServer.API.Data.QueryParameters CreateFromQueryString() retained empty search parameters, which caused no search results to be returned, and caused it to be reflected in the returned self link. Downstream uses such as $lastn had to guard against it.

Now, CreateFromQueryString() drops empty parameters from the search, eliminating these issues.

**IF-1031: _include / _revinclude search results appear on each result page**

Previously, resources included in the results set due to _include or _revinclude were added to the end of the results set, using pagination dictated by the default page size or the count parameter.

Now it is possible to configure results so that each page includes a number (the default page size or the value of count) of match results, followed by any includes related to those direct results.

**IF-9528: HTTP Reason Phrase Returned**

Previously, InterSystems FHIR Server did not provide a reason phrase to accompany status codes in responses, which could result in responses like "404 OK" or simply "404" instead of the expected "404 File Not Found" or some other more meaningful response. Now, FHIR Server populates the reason phrase on FHIR responses, so in configurations where the web server does not override the provided reason phrase, responses contain both a status code and a useful reason phrase.

**IF-9546: FHIR Server loading of duplicate resource no longer results in lock error**

Previously, loading the same resource multiple times could result in a lock error. This has been fixed.

<a id="HXFHIRMRN_relnotes_202670_known"></a>

#### 1.1.1 Known Issues in 2026.7.0

**IF-9494: OAuth Client UI Discover button throws false error when re-clicked**

In the OAuth client UI, if you re-click the **Discover** button after a previous click, an incorrect error message will display: "Failed to discover issuer endpoint".

This error message is false, and the issue is ultimately only visual: there is no impact to your ability to create OAuth clients.

<a id="HXFHIRMRN_relnotes_202650"></a>

### 1.2 2026.5.0 Release Notes

**IF-9374: FHIR ingestion is now faster**

Internal algorithm improvements have resulted in faster FHIR ingestion performance.

**IF-9377: URL prefixes forbidden from FHIR Server and Bulk FHIR Coordinator endpoints**

The following URL prefixes are forbidden from FHIR Server or Bulk FHIR Coordinator endpoints: /api, /csp, /cloud, /isc, /ui

A UI check prevents users from submitting a URL with these prefixes, returning a descriptive error. The default URL will not include any of these prefixes.

**IF-9405: Search parameters now validated in FHIR Query, preventing error**

Previously, when Prefer handling was not strict, the `HS.FHIRServer.Service SearchNew()` handled malformed include and reverse include search parameters by including a warning in the response, but allowing the query to proceed into OAuth2 authentication, resulting in an error.

Now, these malformed parameters are considered errors regardless of Prefer handling, which prevents the query from proceeding, which simplifies identification of the problem.

**IF-9434:TLS Configuration dropdown menu now appears and functions as expected**

Previously, in a newly-created OAuth client, the TLS Configuration dropdown menu would not appear because a required resource `%Admin_Secure` was missing, creating a need to manually enter the a TLS Configuration option rather than selecting from the dropdown.

Now, this resource is no longer required, so the dropdown appears and the desired TLS Configuration option can be selected from the list.

**IF-9438: FHIR endpoint Reset using the FHIR Config UI no longer deletes the endpoint**

Previously, clicking the "RESET" button in the FHIR Configuration UI would delete the endpoint. Now, reset functions correctly.

**IF-9444: FHIR Endpoint Delete correctly deletes EarchTableVersion rows**

Previously, after deleting a FHIR Endpoint the HS_FHIRServer_Storage_Json.SearchTableVersion certain table rows were not deleted.

Now, the deletion logic has been updated to correctly delete these rows.

**IF-9458: Certain URL prefixes restricted in FHIR Server FHIR Management UI**

It is no longer possible to use the following prefixes in the URL when creating a new FHIR server from a cloud deployment of the FHIR management portal:

- `/api`
- `/csp`
- `/cloud`
- `/isc`
- `/ui`

  If one of these restricted prefixes is detected, the following error will be presented:

  `URL prefix must not be /api, /csp, /cloud, /isc, or /ui`

**IF-9459: Certain URL prefixes restricted in FHIR Management API queries**

When you construct the query URL for a `POST /endpoints` API call on a FHIR Server deployment to create a new FHIR server, the following URL prefixes cannot be used:

- `/api`
- `/csp`
- `/cloud`
- `/isc`
- `/ui`

  If one of these restricted prefixes is detected, the following error will be presented:

  FHIR Endpoint setting 'url' = '<bad-url>' is invalid

  `FHIR Endpoint setting 'url' = '<bad-url>' is invalid`

  The default URL will take the following form:

  `/fhir/<fhir-version><discriminator>`

  `<discriminator>` is a, b, c, etc, depending on whether an endpoint with this name already exists.

**IF-9460: Certain URL prefixes restricted in Bulk FHIR Configuration UI**

When you construct the endpoint URL or the file URL for a Bulk FHIR configuration, the following URL prefixes are not permitted:

- `/api`
- `/csp`
- `/cloud`
- `/isc`
- `/ui`

  If either URL has one of the restricted prefixes, you will not be able to save your configuration. If the UI detects a restricted prefix, the following error will be presented:

  `URL prefix must not be /api, /csp, /cloud, /isc, or /ui`

**IF-9461: Certain URL prefixes restricted in Bulk FHIR API**

When you construct a POST /config API call on a FHIR Server deployment to create a Bulk FHIR Configuration, the following URL prefixes cannot be used in the fetch_config.endpoint_url or the storage_config.file_url:

- `/api`
- `/csp`
- `/cloud`
- `/isc`
- `/ui`

  Requests that contain any of these restricted URLs will receive a 400 Bad Request response.

**IF-9471: FHIR Endpoint settings can now be edited via ##class(HS.FHIRServer.ConsoleSetup).Setup()**

**method**

Previously, the class `HS.FHIRServer.Tools.ConfigEditor` lacked the `Audience` and `ResourceValidation` fields, which prevented users from editing FHIR Endpoint settings from the terminal. Now, these fields have been added, and the FHIR Endpoint settings can be edited using the method `##class(HS.FHIRServer.ConsoleSetup).Setup()` as expected.

**IF-9486: FHIR queries using both _maxresults and _sort no longer fail**

Previously, FHIR searches that include both _maxresults and _sort would fail with HTTP 500 (Internal Server Error). This has been fixed, and now these queries succeed as expected.

<a id="HXFHIRMRN_relnotes_202640"></a>

### 1.3 2026.4.0 Release Notes

**IF-9221: Resolved BFC UI and authentication issues in MFE launch**

Previously, the BFC UI had some display issues related to the application of css rules. These have been fixed.

In addition, BFC standalone launch required user to re-authenticate, configs could not be deleted, and the user could be sent back to login after successful login in the event of timeout. These issues have all been fixed.

**IF-9239: BFC Auth Adapter "OAuth" no longer requires IRIS user for delegated auth**

Previously, BFC-served endpoints authenticated by the "OAuth 2.0" auth adapter (which is the ONLY choice for the cloud environment) inappropriately required privileged IRIS users by the same name as the clients that obtained the access token.

Now, if the BFC auth adapter is "OAuth", the export role is added to the CSP application serving up the BFC endpoint.

**IF-9314: Permitted audience configuration implemented**

You can now configure the FHIR Server to allow for a list of valid audience / aud values. Without this, customers are blocked from using Entra ID and Cognito as authorization servers.

**IF-9317: New "Inactive" setting for Bulk FHIR UI configs**

A new "Inactive" setting for BFC configs effectively turns off the BFC endpoint, so it no longer responds to any requests from any clients. Incomplete/invalid configs can be saved in inactive mode.

**IF-9352: FHIR Server UI OAuth Client Quickstart no longer enforces "/" ending in issuer endpoint**

Previously, in the FHIR server OAuth Quickstart UI, the application would add a "/" to the end of the issuer endpoint, even when the user entered a URL without one. This could result in failure to discover the issuer endpoint.

Now, this "/" is no longer added, and issuer endpoints can be discovered as expected.

**IF-9364: ##class(HS.HealthConnect.FHIRRepo.Upgrade.V4)."Upgrade-HSSYS-2"() is now async**

Previously, when a system had a massive number of orphaned search table rows, the ##class(HS.HealthConnect.FHIRRepo.Upgrade.V4)."Upgrade-HSSYS-2"() upgrade step took too long to complete, which could result in blocking the upgrade and extending downtime. Furthermore, because the delete was a single atomic SQL statement (and therefore in a transaction), being interrupted would trigger a rollback.

This upgrade step is now async, which has corrected these issues.

**IF-9384: BFC Field names/descriptions updated to clarify full URLs vs web app paths**

Previously, it was difficult to distinguish BFC-implemented URLs from Fetching URLs.

Field name descriptions have been updated to clarify that BFC-implemented URLs must be relative routes, whereas the fetching urls must be complete URLs with fully-qualified domains.

**IF-9386: Ambiguity between BFC config endpoint and Route ID eliminated**

Previously, the BFC config edit page returned a 404 when refreshing the page or navigating to the page via saved URL, because the BFC config endpoint was used as the route ID, preventing the browser from distinguishing between the app's route and the ID.

Now, the base64 encoded BFC config endpoint is used as the route ID, eliminating ambiguity and preventing this 404.

**IF-9396: FHIR MFE on Windows did not display content**

Previously, when the FHIR application was deployed and accessed via a URL with a web prefix that was DIFFERENT from the default as configured by the web server, the application content (right-hand side pane) didn't display.

This has been fixed.

**IF-9411: Endpoint settings no longer display incorrect default audience**

Previously, in the FHIR Management Portal, the default audience displayed in the allowed audiences list was incorrect: Each endpoint's settings displayed the `base_url` for the last endpoint as the default audience.

Now, the endpoint settings show the `base_url` value for the correct endpoint.

**IF-9415: FHIR Management "Import a FHIR package" fixed**

Previously, attempts to load a package via the UI resulted in a 404.

Now the package gets imported correctly.

<a id="HXFHIRMRN_relnotes_202640_known"></a>

#### 1.3.1 Known Issues in 2026.4.0

**IF-9438: Known Issue: FHIR endpoint Reset using the FHIR Config UI deletes the endpoint entirely**

Currently, clicking the "RESET" button in the FHIR Configuration UI deletes the endpoint.

The workaround is to reset using a direct API call rather than using the UI.

The API call to use is:

- `serviceId` is the service id of the FHIR server
- `namespace` is the namespace
- `action` should be `reset`

  If you have already triggered accidental deletion of your endpoint, you can correct the situation by creating a new endpoint with the same name and configurations in the same namespace. If necessary, reapply FHIRSQL projections to the endpoint.

**IF-9434:TLS Configuration dropdown menu does not appear**

Currently, when you create a new OAuth client, the TLS Configuration dropdown menu does not appear. This means you must manually enter the built-in option "BFC_SSL" or your preferred TLS Configuration option rather than selecting from the dropdown.

<a id="HXFHIRMRN_relnotes_202630"></a>

### 1.4 2026.3.0 Release Notes

**IF-1154: Ability to update endpoint FHIR package list**

Previously, there was no mechanism for deleting a FHIR package, which complicated efforts to update to a newer FHIR package version. Now, it is possible to remove packages, which makes it possible to effectively update them.

**IF-8218: Utility functions to integrate Bulk FHIR with additional FHIR servers**

The out-of-the-box configuration for the OAuth Client now integrates with additional known FHIR servers, most notably Epic, reducing the need for customization during implementation. Integration is achieved using utility functions, built in to clients, to wrap necessary functionality into methods that are invoked prior to the FHIR request being sent out.

**IF-8482: HTML5 (PathLocationStrategy) routing standard adopted**

The HTML5 path routing standard has been adopted for routing to all FHIR Server UIs, to avoid conflicts with OpenConnect OAuth2 authentication redirects to these UIs.

**IF-8502: New setting to correct Bulk FHIR _count error**

Because not all FHIR servers support the use of the _count parameter in patient $everything requests, some Bulk FHIR Patient/$export processes were taking unreasonable time to execute, eventually resulting in errors. Now, a new Bulk FHIR Configuration setting, "Paginate Resource Export," allows you to specify whether the target FHIR server supports _count, avoiding these delays and errors.

**IF-8990: Basic:subject reference no longer omitted as a valid _revinclude for MedicationKnowledge**

**resources**

Previously, the Basic:subject reference was omitted as a valid _revinclude for MedicationKnowledge resources, causing certain API queries to return an error message. This has been fixed.

**IF-9024: Lenient mode for saving Bulk FHIR Configurations**

Previously, during upgrades, saving a Bulk FHIR configuration forced a metadata/capability statement refresh by reaching out to the FHIR server. During upgrades where the FHIR server resides on the same instance as the BFC, these metadata fetches would time out.

BFC configs now include an "is_inactive" toggle, which allows the following when set:

- Saving "partial" or "draft" states of incomplete BFC configs
- Deactivation or temporary disabling of a BFC endpoint without the need to delete the entire endpoint.

  "is_inactive" will also be used during upgrades according to this algorithm:

- Upgrade code makes the changes to configs, saves
- If the specific error is failure to retrieve the target FHIR server's metadata endpoint, it will just ignore the error, and upgrade continues, using the current capability statement.
- For any other error, it will toggle the "is_inactive" flag on, and save the config as inactive. It will also add an entry to the upgrade log with the name and endpoint of the BFC config that failed to save. This is the catchall case. This ensures that BFC config upgrades cannot fail - At a minimum they will get updated and saved as inactive.

**IF-9229: "New" button restored to FHIR SQL Builder UI**

Previously, the "New" button was missing from the FHIR SQL Builder UI. This has been fixed.

**IF-9258: JsonAdvSQL queries for canonicals using _include / _revinclude no longer miss search**

**parameters**

Previously, searches with _include and _revinclude involving canonical references could return incomplete results. This has been fixed.

**IF-9276: BFC Download Logs button performs download**

Previously, the "Download Logs" button did not perform download. This has been fixed.

**IF-9283: $expand timestamp passes FHIR validation**

Previously, issues with date-time data types caused errors when using $expand. These issues have been corrected.

**IF-9298: BFC Ingestion Storage no longer strictly enforces 'meta' property**

Previously, if the 'meta' property was absent from exported resources, the resources would not be stored successfully in the data repository. The 'meta' property is no longer required in exported resources, and exported resources are stored as expected.
