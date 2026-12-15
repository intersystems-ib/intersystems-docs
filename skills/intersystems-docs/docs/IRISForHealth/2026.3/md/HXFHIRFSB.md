---
id: HXFHIRFSB
title: FHIR SQL Builder
product: IRISForHealth
version: 2026.3
release: Version 2026.2
doc_date: 2026-11-12
pages: 24
source_pdf: PDF/pdfs.zip!pdfs/pdfs/HXFHIRFSB.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=HXFHIRFSB"
stale_release: true
generated_by: pdf2md.py 1.0.0
---

# FHIR SQL Builder

## Contents

- [1 FHIR SQL Builder Introduction](#1-fhir-sql-builder-introduction)
- [2 FHIR SQL Builder Schema Generation Overview](#2-fhir-sql-builder-schema-generation-overview)
- [3 Accessing FHIR SQL Builder](#3-accessing-fhir-sql-builder)
  - [3.1 The FHIR SQL Builder Web Apps](#HXFHIRFSB_installation_webapps)
  - [3.2 FHIR SQL Builder Home Page](#HXFHIRFSB_installation_url)
  - [3.3 FHIR SQL Builder Roles](#HXFHIRFSB_installation_roles)
- [4 Analyze the FHIR Repository for SQL Builder](#4-analyze-the-fhir-repository-for-sql-builder)
- [5 Creating a New Transformation Specification for FHIR SQL Builder](#5-creating-a-new-transformation-specification-for-fhir-sql-builder)
  - [5.1 Adding a Primitive Element to the Schema](#HXFHIRFSB_element)
  - [5.2 Adding Data from Collections to the Schema](#HXFHIRFSB_collection)
  - [5.3 Adding an Object to the Schema](#HXFHIRFSB_object)
  - [5.4 Viewing Transformation Specifications](#HXFHIRFSB_viewing-transspec)
- [6 Exporting, Importing, and Copying a Transformation Specification for FHIR SQL Builder](#6-exporting-importing-and-copying-a-transformation-specification-for-fhir-sql-builder)
  - [6.1 Exporting a Transformation Specification](#HXFHIRFSB_advanced-export)
  - [6.2 Importing a Transformation Specification](#HXFHIRFSB_advanced-import)
  - [6.3 Copying a Transformation Specification](#HXFHIRFSB_advanced-copy)
- [7 Create the Projection for FHIR SQL Builder](#7-create-the-projection-for-fhir-sql-builder)
- [8 Prerequisite Considerations for xDBC Queries](#8-prerequisite-considerations-for-xdbc-queries)

<a id="HXFHIRFSB_intro"></a>

## 1 FHIR SQL Builder Introduction

The FHIR SQL Builder, or *Builder*, is a sophisticated projection tool used to create custom SQL schemas using data in an HL7® FHIR® repository without moving the data to a separate SQL repository. The Builder is designed specifically to work with FHIR repositories and multi-model databases in InterSystems products.

The objective of the Builder is to enable data analysts and business intelligence developers to work with FHIR using familiar analytic tools, without having to learn a new query syntax. FHIR data is encoded in a complex directed graph and cannot be queried using standard SQL syntax. A graph-based query language, FHIRPath, is designed to query FHIR data, but it is non-relational. Enabling a data steward to create a customized SQL projection of their FHIR repository, using tables, columns, and indexes, the Builder makes it possible for data analysts to query FHIR data without the complexity of learning FHIRPath or the FHIR search syntax.

The following diagram shows the relationships between the Builder and other components in InterSystems products.

InterSystems

Product Instance

FHIR SQL Builder FHIR Repository

FHIR SQL

Projection Tables

Builder Client

The Builder analyzes a FHIR repository to generate summary information, including the types of resources, elements, and values it contains, as well as the number of each type of resource. You decide which FHIR resources and elements to include in your custom SQL projection and how to map them.

When setting up your custom SQL projection, you can set up the following additional structures to improve later query speed:

- You can create standard indexes on individual columns. For example, if a customer reports slow response time when seeking certain data, you can set up an index for the column containing that data to improve speed.
- You can store a local copy of a set of columns. This is especially effective for queries related to data in collections where a single value is projected as a column. For instance, if you have a collection of identifiers — say driver’s license number, hospital ID, and social security number, and SSN is in the last position — if you were looking for a SSN, it is faster to fetch from a local copy than to iterate the collection over and over.

> [!NOTE]
> Setting up these structures can improve query speed, but doing so uses additional space, and can also cost time during FHIR resource ingestion.

<a id="HXFHIRFSB_schema-gen-overview"></a>

## 2 FHIR SQL Builder Schema Generation Overview

To generate a schema the main actions are:

1. Analyze the FHIR repository.
2. Present the analysis to the user.
3. Use decisions made by the user to create the required tables.

The analysis process needs to examine enough of the repository to provide useful information, while limiting how much it examines to conserve time and resources. You can make decisions that influence this balance when configuring the analysis task. You can also configure the task to run at a time when there is less demand for computing resources.

<a id="HXFHIRFSB_installation"></a>

## 3 Accessing FHIR SQL Builder

To access the FHIR SQL Builder, first ensure that the [web applications are enabled](#HXFHIRFSB_installation_webapps). Then you can navigate to the [Builder home page](#HXFHIRFSB_installation_url) as user with a [valid role](#HXFHIRFSB_installation_roles).

<a id="HXFHIRFSB_installation_webapps"></a>

### 3.1 The FHIR SQL Builder Web Apps

If your license key is in place before the installation of your InterSystems product finishes, the web applications that implement the Builder will already be enabled. Otherwise, you will need to manually enable them. On the instance that is running the Builder:

1. In the Management Portal, go to **System Administration** > **Security** > **Applications** > **Web Applications**.
2. On the **Web Applications** page, enable the applications `/csp/fhirsql` and `/csp/fhirsql/api/ui` by selecting the name of the application, which opens the **Edit Web Application** page.
3. On the **General** tab of the **Edit Web Application** page, click the **Enable Application** check box and then click **Save**.

<a id="HXFHIRFSB_installation_url"></a>

### 3.2 FHIR SQL Builder Home Page

Once the web apps have been properly enabled, you will be able to open the Builder.

- The URL has the following form, using the <baseURL> of your instance:

  `<baseURL>/csp/fhirsql/index.html#/`

Starting the FHIR SQL Builder application brings you to the home page. The work area is divided into sections that let you configure the [**Analyses**](#HXFHIRFSB_analyze-repo), [**Transformation Specifications**](#HXFHIRFSB_create-trans-spec), and [**Projections**](#HXFHIRFSB_create-projection) of your repository.

<a id="HXFHIRFSB_installation_roles"></a>

### 3.3 FHIR SQL Builder Roles

Users that access the Builder must be assigned to one of the pre-configured FHIR SQL Builder roles:

`FSB_Analyst`

Allows a user to access the FHIR SQL Builder application. It also allows a user to query a FHIR SQL projection table if the user has been added as a package user for the projection table.

`FSB_Data_Steward`

Provides the privileges of `FSB_Analyst` and also allows a user to [launch an analysis of a FHIR Repository](#HXFHIRFSB_analyze-repo), [manage transform specifications](#HXFHIRFSB_create-trans-spec) for a FHIR SQL projection table, and [create and manage FHIR SQL projection tables](#HXFHIRFSB_create-projection).

`FSB_Admin`

Provides the privileges of `FSB_Data_Steward` and also allows a user to [create a new FHIR Repository configuration for analysis](#HXFHIRFSB_analyze-repo).

Users who are not assigned one of these roles encounter a 403 error when they attempt to access the FHIR SQL Builder. For more information about assigning roles to users in InterSystems products, see Managing Roles.

<a id="HXFHIRFSB_analyze-repo"></a>

## 4 Analyze the FHIR Repository for SQL Builder

The goal of analyzing your FHIR Repository is to summarize the available structural relationships, constituent elements, and embedded collections of the repository. It forms the basis for defining a transformation specification by outlining how various elements are related to one another and providing a range of values you can expect for a given element. The analysis task does not need to look at every record in the repository; is up to you to decide the size of the sample that you will analyze.

> [!NOTE]
> In the cloud version of InterSystems FHIR, a user must have the **Administrator** role to configure an analysis.

If necessary, you can create a user and assign them the **Administrator** role on the Connect Users page.

To configure an analysis:

1. Click **New** on the right side of the **Analyses** section to open the **New FHIR Analysis** dialog.
2. Select a repository from the dropdown. To create a new repository:

  Click **New** to the right of the field to open the **New FHIR Repository Configuration** dialog:

**Name**

  Enter a name for the repository.

**Host**

  Enter the DNS name or IP address of the host where the repository you wish to analyze is hosted.

  You can use `localhost`.

  If you are using the cloud version of InterSystems FHIR, this should be the full external hostname of the service.

  For example, if the URL for the Builder UI is `https://mydomain.mycomputer.cloud.io/fhirsql/index.html#/home`, the value of **Host** must be `mydomain.mycomputer.cloud.io`.

**Port**

  Enter the port used to access the repository.

  If you are using the cloud version of InterSystems FHIR, the port must be `443`.

**SSL Configuration**

  If you are using SSL, select the SSL configuration you want to use. For information about creating a new SSL configuration, refer to “Create or Edit a TLS Configuration” in About Configurations.

  Otherwise, leave this blank.

  If you are using the cloud version of InterSystems FHIR, the value of **SSL Configuration** must be `BFC_SSL`.

**Credentials**

  Select credentials from the drop-down list or create new credentials by clicking the **New** button to the right of the field to open the **New Credentials** dialog. Fill out this dialog as follows

  - **Name** – Enter a name for this credentials object.
  - **Username** – Enter the username. This must be the name of a User on the FHIR repository instance. To see a full list of the available names, open the Management Portal and navigate to **System Administration** > **Security Management** > **Users**.
  - **Password** – Enter the password.
  - Click **Save** to return to the **New FHIR Repository Configuration** dialog.

> [!IMPORTANT]
> The user account you specify with a FHIR Repository must also be assigned to the `FSB_Admin` role.

    The user account you specify with a FHIR Repository must also be assigned to the `Administrator` role.

**FHIR Repository URL**

    Select a repository from the drop-down list. When the values entered for **Name**, **Host**, **Port**, and **Credentials** establish a valid connection, this field provides a list of available FHIR repositories.

Click **Save** to return to the **New FHIR Analysis** dialog

3. Fill out the other fields in the dialog:

**Selectivity Percentage**

  Limits analysis to a percentage of the FHIR repository. If used, **Maximum Records** cannot be used.

**Maximum Records**

  Limits analysis to a maximum number of records in the FHIR repository. If used, **Selectivity Percentage** cannot be used.

**Defer Start of Task**

  Select this check box to run the analysis task at a later point in time. If selected, enter a **Start Date** and a **Start** **Time**.

4. Click **Launch Analysis Task** to start analyzing the FHIR repository.

You will see the newly started analysis on the list of analyses on the Builder home page. Columns provide the following information:

**FHIR Repository**

The name you provided when configuring the analysis.

**Start Time**

The date and time the analysis started.

**Last Modified**

The date and time you last modified the analysis.

**Status**

The possible values are:

- **Running**
- **Stopping**
- **Stopped**
- **Completed**
- **Errored**

**Total Resources**

  The number of FHIR records analyzed.

**Percent Complete**

  The amount of the analysis completed as a percentage of the anticipated total

**Actions**

  Provides buttons you can use to control the progress of the analysis.

  **•**

  **Resume** – Resumes running a paused analysis.

  **•**

  **Pause** – Pauses a running analysis.

  **•**

  **Delete** – Deletes the analysis of the repository. An analysis cannot be deleted if a Transformation Speci-

  fication depends on it.

<a id="HXFHIRFSB_create-trans-spec"></a>

## 5 Creating a New Transformation Specification for FHIR SQL Builder

Once the FHIR Repository analysis is complete, you can use the resulting information to create a transformation specification. A transformation specification structures the table schemas it generates and determines which resources and elements should be included in the projection. Transformation specifications can also be exported, imported, and copied; see [Exporting, Importing, and Copying a Transformation Specification](#HXFHIRFSB_advanced) for more information.

1. To create a new Transformation Specification, click the **New** button on the right side of the **Transformation Specifications** section to open the **New Transformation Specification** dialog.
2. Fill out this dialog as follows:
  - **Name** – Provide a unique name for this specification.
  - **Analysis** – Select a FHIR Repository analysis from the drop-down list. Analyses are identified by the repository name and the date the analysis was created.
  - **Description (Optional)** — Provide a brief description of the transformation specification.
3. Click **Create Transformation Specification** to open the **Edit Transformation Specification** page.

  The page opens listing resources and elements in the FHIR repository and their counts. Selecting a resource, such as **Patient**, shows the elements in that resource.

  The structure presented by the analysis reflects the often deeply nested structure of the FHIR repository. Elements are:

  - primitives, such as string, boolean, date, or number
  - objects, which contain properties that are primitives, objects, or collections
  - collections, which contain primitives, objects, or collections

Resources are structured like trees, and selecting a node (which represents either an object or a collection in the repository) opens the properties it contains below it. Leafs (which represent primitive elements) across the repository may have identical names, like “code.” As such, it is best to refer to a primitive element in the tree by the full path through the nodes from the parent resource to the child leaf (for example, “AllergyIntolerance.code.coding.code” as opposed to “Patient.code.coding.code”).

<a id="HXFHIRFSB_element"></a>

### 5.1 Adding a Primitive Element to the Schema

Select a primitive element to open a panel that allows you to add the element to the schema. For primitives, such as strings or numbers, you can do the following:

- Click **Show Histogram** to view a histogram of the unique values in the repository.
- Edit the name of the column that will appear in the table by editing the **Column name** field.
- Select the **Index** check box to add an index on this column in the table.

  For information regarding which elements you may want to add an index to, see “What to Index” in the SQL optimiztion documentation.

- Select the **Store a copy** check box to store this as a column in your set of locally-stored columns. This is most useful for data in collections.

Click **Add To Projection** to add the element to the Projection, including adding it to an index and/or the local copy depending which checkboxes you selected.

The **Currently Selected Items** table on the edit page shows the current state of the schema. It has columns the following columns:

- **Table** – The name of the table the added column is for. You can add elements from multiple different resources to a schema in a Transformation Specification; theses elements will appear in the tables as specified by the values in this column.
- **Column** – The name of the column that will appear in the table.
- **Type** – The datatype of the contents of the column.
- **Index** – Indicates whether an index will be created for the column.
- **Store a copy** – Indicates whether the column will be added to the local copy.
- **Actions** – Provides buttons you can use to edit or delete the specific element.

  **–**

  **Edit** – Opens the panel that you used to add the element to the schema, enabling you to edit your preferences

  for this column, including setting filters, in the schema.

  **–**

  **Delete** – Deletes the column specified by the from the schema.

You can add as many elements to the schema as needed. Click **Done** to return to the home page, where you will find the new specification listed.

<a id="HXFHIRFSB_collection"></a>

### 5.2 Adding Data from Collections to the Schema

Some elements have collections associated with them. Selecting a collection will bring up a selection panel where all the elements at the bottom node of the collection are listed in rows. An example, using the **Identifier** collection of a **Patient**, is below. Note that this particular collection has both a object and primitive elements within it.

> **Figure 1** — image omitted (see PDF page 17)

Click the check boxes next to the primitive elements you would like to add to the projection. When adding data from a collection in this manner, the Builder will automatically create a subtable for this data and it will not be included in the table of the parent resource. The name of the table is identified by the **Subtable name** field, which you can edit. The rows of this table correspond to individual entries of the collection and the columns are the elements of the collection you have specified, plus some special columns that help identify what resource they came from and where in the collection they appear.

However, it is sometimes desirable to have data from a collection stored within a table representing the resource it came from and not in a subtable. To do so, you should navigate to a primitive element you would like to add by clicking through the collection and selecting **Add to Projection**. However, this action will automatically populate the column with the value of the first element of the collection. As this element is likely arbitrary, it is not recommended to leave the column as such. Instead, you should use the **Filter** option.

The **Filter** option allows you to choose specific data from a collection to include in the projection. From any leaf in the resource’s tree, you are able to click on a preceding node in the full path, except for the initial resource you are drawing from (for example, the **Patient** resource name) or the leaf itself (for example, the terminal **display** node). In the example below, the filter has been created by clicking on **coding**; it is usually best practice to set a filter on the deepest node of the resource tree. You can set conditions to determine which fields to show in the projection. The filter is set to include the **display** element of the item in the collection where the **code** element equals “SS.”

> **Figure 2** — image omitted (see PDF page 17)

The table projected by this transformation will show the **display** element of the **coding** objects that had a **code** of “SS.” However, if the filter was set on **code** elements equal to “MR,” the table will show the **display** element of the **coding** objects that had a **code** of “MR.”

You can use the filter option with different operations, not just **equals**. Additional operations include **greater than**, **less than** **or equal to**, **greater than or equal to**, **exists**, **like regex**, **resolves to type**, and more. You should configure a filter that fits your needs.

You can also add multiple filters for a particular element to finely tune which data appears in your table; however, multiple filters cannot be set on the same tier of a path. Additionally, you cannot set a filter on elements of a subtable; instead, you must set a filter on the subtable itself, which will then include only the elements that meet the filtered condition.

Note that in some cases, a collection may not include an object that matches the filter you have specified. In these cases, the rows that do not contain such elements will not have any data in that column.

<a id="HXFHIRFSB_object"></a>

### 5.3 Adding an Object to the Schema

To add an element of an object associated with the resource, click through the object’s elements until you get to a primitive element as described in “[Adding a Primitive Element](#HXFHIRFSB_element).”

You are allowed to set a filter on objects, as you can with collections. In this case, the filter is most useful as a method to remove any values from the table that do not match a certain criteria. In the example below, the filter is used to show the **start** element of a CarePlan when the **end** element is January 31, 1969. In the resultant **CarePlan** table, rows that did not end on that date will not have any data in the **start** column.

> **Figure 3** — image omitted (see PDF page 18)

<a id="HXFHIRFSB_viewing-transspec"></a>

### 5.4 Viewing Transformation Specifications

On the main FHIR SQL Builder page, you will see your Transformation Specifications listed under the header. Columns in the listing provide the following information:

- **Name** – The name of this specification.
- **Analysis** – The analysis used to create this specification.
- **Description** – The description of the transformation specification as defined when it was initially created.
- **Last Modified** – The date and time the specification was last modified.
- **Actions** – Provides buttons you can use to manage the specification.

  **–**

  **Edit** – Opens the **Edit Transformation Specification** page.

  **–**

  **Copy** – Opens the **Copy Transformation Specification** dialog box to create a new specification identical to this

  one. For more information, see “[Copying a Transformation Specification](#HXFHIRFSB_advanced-copy).”

  **–**

  **Export** – Downloads a JSON file of the transformation specification that can be shared and imported. For

  more information, see “[Exporting a Transformation Specification](#HXFHIRFSB_advanced-export).”

  **–**

  **Delete** – Deletes the transformation specification. A transformation specification cannot be deleted if a projection

  depends on it.

<a id="HXFHIRFSB_advanced"></a>

## 6 Exporting, Importing, and Copying a Transformation Specification for FHIR SQL Builder

Transformation specifications can be exported, imported, and copied. Imported and copy transformation specifications can be further edited to further customize them.

<a id="HXFHIRFSB_advanced-export"></a>

### 6.1 Exporting a Transformation Specification

Transformation specifications can be exported to allow you to share these specifications with other users or instances, where they can be imported. To export a transformation specification, click the **Export** icon on the row of the **Transformation** **Specifications** table on the home page. A JSON file will be downloaded to you local file system. This file can be shared and imported into other systems.

<a id="HXFHIRFSB_advanced-import"></a>

### 6.2 Importing a Transformation Specification

A previously exported transformation specification can be re-imported on the same system or imported on another system.

To import a transformation specification, click on the **Import** button on the **Transformation Specifications** table on the home page. You will then be prompted to select the JSON transformation specification file that you want to import from your file system. When a valid file is selected, the **Import Transformation Specification** dialog will open with the following fields:

- **Name** – The name of the imported transformation specification. This will be pre-populated from the JSON file, but can be edited here.
- **Analysis** – The completed FHIR repository analysis from which to build the transformation specification. The analysis should have resources that correspond with the resources in the transformation specification.
- **Description** – A brief description to help distinguish between specifications. This will be pre-populated from the JSON file, but can be edited here.

Click the **Import** button to complete the import process. The new specification will appear in the **Transformation Specifications** table.

<a id="HXFHIRFSB_advanced-copy"></a>

### 6.3 Copying a Transformation Specification

Any existing transformation specification can be copied to create a new specification with a new name and description. This new specification can be further modified and used, independent of its original specification.

To copy a transformation specification, click the **Copy** icon on the row of the **Transformation Specifications** table on the home page. Fill out the dialog box as follows:

- **Name** – The name of this new specification. This will come pre-populated as “Copy of `transformation`,” where `transformation` is the name of the transformation specification that is being copied.
- **Description** – A brief description to help distinguish between specifications. Like the **Name** field, this will come pre-populated as “Copy of `transformation`,” where `transformation` is the name of the transformation specification that is being copied.

Click the **Copy** button to complete the copy process. The new specification will appear in the **Transformation Specifications** table.

<a id="HXFHIRFSB_create-projection"></a>

## 7 Create the Projection for FHIR SQL Builder

The final step is to create a data **Projection**:

1. Click **New** on the right side of the **Projections** pane to open the **New Projection** dialog.

  Fill out this dialog as follows:

  - **FHIR Repository** – The repository to use for this projection. This drop-down menu includes the names of the repositories added when creating a new **Analysis**.
  - **Transformation Specification** – The specification used to create this projection.
  - **Package Name** – A name for the package the SQL tables will be put in.
  - **Package Users** – This is a list of the users who will be granted SQL access to the projection. These users can query the SQL tables generated in the projection's package (schema). Adding a user here does not grant permission to create or modify projections; those capabilities are controlled by FHIR SQL Builder roles. To appear in this list, a package user must be a user on the system that hosts the FHIR server. To add a user to this list, click **+Add Entry**. To remove a user from the list, click the trash can icon in that user's row.
2. Click **Launch Projection** to create the projection.

  Once you have created the projections, columns provide the following information:

  - **FHIR Repository** – The name of the FHIR repository on which the projection is based.
  - **Transformation Specification** – The `transformation specification` that the projection is based on.
  - **Namespace** – The `namespace` that the projection will be stored in.
  - **Package Name** – The `package` that the projection will be stored in.
  - **Actions** – Provides buttons you can use to manage the specification.

    **–**

    **Link** – Opens the **SQL Explorer** page of the Management Portal (**Home** > **System Explorer** > **SQL**).

    **–**

    **Update** – Updates the projection to reflect changes in the underlying `transformation specification`.

    **–**

    **Delete** – Deletes the projection.

3. Click the **Link** action to open the **SQL Explorer** page in the Management Portal.
4. On the **SQL Explorer** page, enter the `package name` you specified when you created the projection into the **Filter** field in the upper left-hand corner of the page.

  Your projections will appear under **Tables** on the left.

5. Drag the table to the **Execute Query** tab, as shown:

> **Figure 4** — image omitted (see PDF page 22)

6. Execute the query. The table will appear below.

> **Figure 5** — image omitted (see PDF page 22)

> [!NOTE]
> A system task called **IndicesTask** is created on the FHIR Repository if the system shuts down while indexes are being built. This task will resume building indexes when the system starts up again.

<a id="HXFHIRFSB_xdbc"></a>

## 8 Prerequisite Considerations for xDBC Queries

If you wish to query a Builder table using JDBC or ODBC in the cloud version of InterSystems FHIR, you must perform these prerequisite tasks:

- Open port `51773` in the firewall. This is the port the xDBC client must connect to.
- Ensure the client is connecting via TLS.
- Connect to the `FHIR` namespace.
- Connect to the `sql.*` domain rather than the `iris.*` domain.

For example, a JDBC query might look like this:

`jdbc:IRIS://sql.<domain_name>:51773/FHIR/:::true`

> [!NOTE]
> Additional details about xDBC configuration:

- For more general details about JDBC configuration, see Using the JDBC Driver.
- For more general details about ODBC configuration, see Using the InterSystems ODBC Driver.
