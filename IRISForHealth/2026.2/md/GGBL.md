---
id: GGBL
title: Using Multidimensional Storage (Globals)
product: IRISForHealth
version: 2026.2
release: Version 2026.2
doc_date: 2026-09-09
pages: 28
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GGBL.pdf
source_url: "https://docs.intersystems.com/irisforhealth20262/csp/docbook/DocBook.UI.Page.cls?KEY=GGBL"
generated_by: pdf2md.py 1.0.0
---

# Using Multidimensional Storage (Globals)

## Contents

- [1 Introduction to Globals](#1-introduction-to-globals)
  - [1.1 What Are Globals?](#GGBL_intro_what)
  - [1.2 Why Should Application Developers Learn About Globals?](#12-why-should-application-developers-learn-about-globals)
  - [1.3 Examples of Globals](#GGBL_intro_examples)
    - [1.3.1 Scalars](#GGBL_intro_examples_scalar)
    - [1.3.2 Arrays](#GGBL_intro_examples_array)
    - [1.3.3 Dictionaries](#GGBL_intro_examples_dictionary)
    - [1.3.4 Ordered Trees](#GGBL_intro_examples_tree)
  - [1.4 Globals and External Languages](#GGBL_intro_external)
- [2 Formal Rules about Globals](#2-formal-rules-about-globals)
  - [2.1 Introduction to Global Names and Limits](#GGBL_structure_naming)
    - [2.1.1 Variations](#GGBL_structure_naming_vars)
  - [2.2 Introduction to Global Nodes and Subscripts](#GGBL_structure_nodes_and_subscripts)
  - [2.3 Rules for Global Subscripts](#GGBL_structure_subscripts)
  - [2.4 Collation of Globals](#GGBL_structure_collation)
  - [2.5 See Also](#GGBL_structure_seealso)
- [3 Global Mapping and Subscript-Level Mapping](#3-global-mapping-and-subscript-level-mapping)
  - [3.1 Simple Example of Subscript-Level Mapping](#GGBL_structure_mapping)
  - [3.2 More Complex Example of Subscript-Level Mapping](#GGBL_structure_mapping_ex2)
  - [3.3 Key Principles](#GGBL_mapping_principles)
    - [3.3.1 Using Distinct Ranges of Globals and Subscripts](#331-using-distinct-ranges-of-globals-and-subscripts)
    - [3.3.2 Logging Changes](#GGBL_structure_mapping_logchange)
  - [3.4 See Also](#GGBL_mapping_seealso)
- [4 SQL and Persistent Class Use of Multidimensional Storage](#4-sql-and-persistent-class-use-of-multidimensional-storage)
  - [4.1 Storage Definitions](#GGBL_sqlobj_data)
    - [4.1.1 Default Structure](#GGBL_sqlobj_defstruct)
    - [4.1.2 IDKEY](#GGBL_sqlobj_idkey)
    - [4.1.3 Subclasses](#GGBL_sqlobj_subclass)
    - [4.1.4 Parent-Child Relationships](#GGBL_sqlobj_parentchildrel)
    - [4.1.5 Embedded Objects](#GGBL_sqlobj_embeddedobjs)
    - [4.1.6 Streams](#GGBL_sqlobj_streams)
  - [4.2 Indices](#GGBL_sqlobj_indexes)
    - [4.2.1 Storage Structure of Standard Indexes](#GGBL_sqlobj_indexes_storage)
  - [4.3 Bitmap Indexes](#GGBL_sqlobj_bitmap)
    - [4.3.1 Logical Operation of Bitmap Indexes](#GGBL_sqlobj_bitmap_logicalop)
    - [4.3.2 Storage Structure of Bitmap Indexes](#GGBL_sqlobj_bitmap_storage)
    - [4.3.3 Direct Access of Bitmap Indexes](#GGBL_sqlobj_bitmap_diracc)
  - [4.4 See Also](#GGBL_sqlobj_seealso)
- [5 Temporary Globals and the IRISTEMP Database](#5-temporary-globals-and-the-iristemp-database)
  - [5.1 Using Temporary Globals](#GGBL_tempgbl_using)
  - [5.2 Defining a Mapping for Temporary Globals](#GGBL_tempgbl_def)
  - [5.3 System Use of IRISTEMP](#GGBL_tempgbl_system)
  - [5.4 ^CacheTemp Globals](#GGBL_tempgbl_cache)
  - [5.5 See Also](#GGBL_tempgbl_seealso)

<a id="GGBL_intro"></a>

## 1 Introduction to Globals

This page introduces *globals*, the underlying multidimensional storage structure for InterSystems IRIS® data platform. No matter how you decide to store or access your data, what you’re doing is using globals.

Globals can be accessed using a relational model, using an object model, or directly. For a video that explains the benefits of this multi-model access and a hands-on exercise that lets you try the three alternatives yourself, see [Exploring Multiple Data Models with Globals](https://learning.intersystems.com/course/view.php?name=QSGlobals).

<a id="GGBL_intro_what"></a>

### 1.1 What Are Globals?

One of the hallmarks of the InterSystems IRIS is its ability to store data once and allow you to access it using multiple paradigms. For example, you can use InterSystems SQL to visualize your data as rows and columns, or you can use ObjectScript and think of your data in terms of objects that have properties and methods. Your application can even mix these data models, using whichever model is easiest and more efficient for a given task. But no matter how you write or access your data, InterSystems IRIS stores it in underlying data structures known as globals.

Globals are persistent multidimensional sparse arrays:

- *Persistent* — Globals are stored in the database and can be retrieved at any time, by any process that can access that database.
- *Multidimensional* — The nodes in a global can have any number of subscripts. These subscripts can be integers, decimal numbers, or strings.
- *Sparse* — Node subscripts do not have to be contiguous, meaning that subscripts without a stored value do not use any storage.

Nodes in a global can store many types of data, including:

- Strings
- Numeric data
- Streams of character or binary data
- Collections of data, such as lists or arrays
- References to other storage locations

Even the server-side code you write is ultimately stored in globals!

<a id="GGBL_intro_why"></a>

### 1.2 Why Should Application Developers Learn About Globals?

While it is possible to write an application on the InterSystems IRIS platform with little or no knowledge of globals, there are several reasons why you may want to learn more about them:

- Some operations may be easier or more efficient if you access globals directly.
- You may want to create custom data structures for data that does not conform to relational or object data models.
- Some system administration tasks are done at the global level, and understanding globals will make these tasks more meaningful to you.

<a id="GGBL_intro_examples"></a>

### 1.3 Examples of Globals

If you’re new to InterSystems IRIS, you may be tempted to compare globals to data structures you have encountered from programming in other languages. This is a difficult exercise because a global is a flexible data structure that can be used in many different ways. But no matter the type of data it holds, a global is differentiated from a regular variable by placing a caret (^) in front of the name. This indicates that the variable is persisted to the database.

<a id="GGBL_intro_examples_scalar"></a>

#### 1.3.1 Scalars

In its simplest form, a global can be used to store a single value, or scalar:

```
^a = 4
```

In this example, the global `^a` holds an integer with the value 4, but as mentioned earlier, it can hold data of other types just as easily.

<a id="GGBL_intro_examples_array"></a>

#### 1.3.2 Arrays

Globals can also be used as you would use an array in other languages, for example:

```
^month(1) = "January"
^month(2) = "February"
^month(3) = "March"
^month(4) = "April"
.
.
.
^month(12) = "December"
```

However, not every subscript in the array must include data. Since an array can be sparse, no storage is allocated for locations in an array that are not used.

```
^sparse(1,2,3) = 16
^sparse(1,2,5000) = 400
```

And, unlike arrays in many languages, the subscripts of a global can be negative numbers, real numbers, or strings. And the same array can hold data of varying types.

```
^misc(-4, "hello", 3.14) = 0
^misc("Sam", 27) = "Persimmon"
```

<a id="GGBL_intro_examples_dictionary"></a>

#### 1.3.3 Dictionaries

Because of their flexibility, many people conceptualize globals as dictionaries (or nested dictionaries), with key-value pairs. In the following example, the global `^team` stores information about a baseball team:

```
^team("ballpark") = "Fenway Park"
^team("division") = "East"
^team("established") = 1901
^team("league") = "American"
^team("name") = "Boston Red Sox"
^team("retired number",1) = "Bobby Doerr"
^team("retired number",4) = "Joe Cronin"
^team("retired number",6) = "Johnny Pesky"
^team("retired number",8) = "Carl Yastrzemski"
^team("retired number",9) = "Ted Williams"
^team("world series titles") = $lb(1903,1912,1915,1916,1918,2004,2007,2013,2018)
```

In many languages, dictionaries are unordered, meaning that when you retrieve data from the dictionary, the data can be returned in some unspecified order. With globals, however, data is sorted according to its subscripts as it is stored.

<a id="GGBL_intro_examples_tree"></a>

#### 1.3.4 Ordered Trees

It is more accurate to visualize a global as an ordered tree, where each node in the tree can have a value and/or children. In this regard, it is more flexible than nested dictionaries in other languages, where typically only the leaves of the tree contain data. In the following example, the global `^bird` stores birds according to their scientific names, with the names of each bird stored at the leaves of the tree. Here, the root node stores an overall description of the global, while a node representing a family of birds stores a description of that family:

```
^bird = "Birds of North America"
^bird("Anatidae") = "Ducks, Geese and Swans"
^bird("Anatidae", "Aix", "sponsa") = "Wood Duck"
^bird("Anatidae", "Anas", "rubripes") = "American Black Duck"
^bird("Anatidae", "Branta", "leucopsis") = "Barnacle Goose"
^bird("Odontophoridae") = "New World Quails"
^bird("Odontophoridae", "Callipepia", "californica") = "California Quail"
^bird("Odontophoridae", "Callipepia", "gambelii") = "Gambel's Quail"
```

For an animated illustration of how data is stored in ordered trees, see Ordered Trees.

<a id="GGBL_intro_external"></a>

### 1.4 Globals and External Languages

If you are writing an application in any of the supported external languages, InterSystems IRIS provides APIs that allow you to manipulate your data using the three models discussed in this topic, as follows:

- Relational access through [JDBC](AFL_jdbc.md), ADO.NET, DB-API, or ODBC
- Object access through the InterSystems XEP APIs for Java and .Net
- Direct access to globals through the InterSystems Native SDKs

> [!NOTE]
> Not all forms of access are supported for all languages.

<a id="GGBL_structure"></a>

## 2 Formal Rules about Globals

This page describes formal rules governing [globals](#GGBL_intro) and global references (apart from [extended global references](GCOS.md#GCOS_extendedrefs_forms), discussed separately).

> [!NOTE]
> This page has some examples that use ObjectScript. Except where noted, this page applies to any language.

<a id="GGBL_structure_naming"></a>

### 2.1 Introduction to Global Names and Limits

The basic rules for global names are as follows:

- The name begins with a caret character (`^`) prefix. This caret distinguishes a global from a local variable.
- The next character can be a letter or the percent character (`%`):
  - Globals with names that start `^%` are available in all namespaces. These are sometimes called *percent globals*.
  - Globals with names that do not use `%` are available only in the current namespace unless there are global mappings in effect.
- The other characters of a global name may be letters, numbers, or the period (.) character, except that the last character of the name cannot be a period.
- A global name may be up to 31 characters long (exclusive of the caret character prefix). You can specify global names that are significantly longer, but InterSystems IRIS treats only the first 31 characters as significant.
- Global names are case-sensitive.
- InterSystems IRIS provides special treatment for globals with names that start `^IRIS.TempUser` — for example, `^IRIS.TempUser.MyApp`. If you create such globals, these globals are written to the `IRISTEMP` database; see [Temporary Globals and the IRISTEMP Database](#GGBL_tempgbl).
- There are naming conventions to follow to avoid collision with InterSystems globals; see [Global Variable Names to Avoid](RCOS.md#RCOS_appx_identifiers_cos_avoid_global).
- InterSystems IRIS imposes a limit on the total length of a global reference, and this limit, in turn, imposes limits on the length of any subscript values. See [Maximum Length of a Global Reference](RCOS.md#RCOS_appx_limits_globalref).

For more details, see [Rules and Guidelines for Identifiers](RCOS.md#RCOS_appx_identifiers).

<a id="GGBL_structure_naming_vars"></a>

#### 2.1.1 Variations

There are two variations that apply to code written in ObjectScript:

- An ObjectScript process-private global is an array variable that is only accessible to the process that created it. The name of a process-private global starts with `^||` rather than a single caret (`^`). For details, see [Process-Private Globals](GCOS.md#GCOS_ppg).
- In ObjectScript, you can refer to a global in another namespace via an [extended global reference](GCOS.md#GCOS_extendedrefs_forms).

<a id="GGBL_structure_nodes_and_subscripts"></a>

### 2.2 Introduction to Global Nodes and Subscripts

A global typically has multiple *nodes*, generally identified by a *subscript* or set of subscripts. For a basic example:

```objectscript
 set ^Demo(1)="Cleopatra"
```

This statement refers to the global node `^Demo(1)`, which is a node within the `^Demo` global. This node is identified by one subscript.

For another example:

```objectscript
 set ^Demo("subscript1","subscript2","subscript3")=12
```

This statement refers to the global node `^Demo("subscript1","subscript2","subscript3")`, which is another node within the same global. This node is identified by three subscripts.

For yet another example:

```objectscript
 set ^Demo="hello world"
```

This statement refers to the global node `^Demo`, which does not use any subscripts.

The nodes of a global form a hierarchical structure. ObjectScript provides commands that take advantage of this structure. You can, for example, remove a node or remove a node and all its children; see [Using Globals](GCOS.md#GCOS_globals).

> [!IMPORTANT]
> Note that any global node cannot contain a string longer than the string length limit, which is extremely long. See [General System Limits](RCOS.md#RCOS_appx_limits).

<a id="GGBL_structure_subscripts"></a>

### 2.3 Rules for Global Subscripts

Subscripts have the following rules:

- Subscript values are case-sensitive.
- A subscript value can be any ObjectScript expression, provided that the expression does not evaluate to the null string ("").

  The value can include characters of all types, including blank spaces, non-printing characters, and Unicode characters. (Note that non-printing characters are less practical in subscript values.)

- Before resolving a global reference, InterSystems IRIS evaluates each subscript in the same way it evaluates any other expression. In the following example, we set one node of the `^Demo` global, and then we refer to that node in several equivalent ways:

  ```
  SAMPLES>s ^Demo(1+2+3)="a value"
  SAMPLES>w ^Demo(3+3)
  a value
  SAMPLES>w ^Demo(03+03)
  a value
  SAMPLES>w ^Demo(03.0+03.0)
  a value
  SAMPLES>set x=6
  SAMPLES>w ^Demo(x)
  a value
  ```

- InterSystems IRIS imposes a limit on the total length of a global reference, and this limit, in turn, imposes limits on the length of any subscript values. See [Maximum Length of a Global Reference](RCOS.md#RCOS_appx_limits_globalref).

> [!CAUTION]
> The preceding rules apply for all [InterSystems IRIS supported collations](GSTU.md#GSTU_customize_nls_collations_list). For older collations still in use for compatibility reasons, such as “pre-ISM-6.1”, the rules for subscripts are more restrictive. For example, character subscripts cannot have a control character as their initial character; and there are limitations on the number of digits that can be used in integer subscripts.

<a id="GGBL_structure_collation"></a>

### 2.4 Collation of Globals

Within a global, nodes are stored in a collated (sorted) order.

Applications typically control the order in which nodes are sorted by applying a conversion to values used as subscripts. For example, the SQL engine, when creating an index on string values, converts all string values to uppercase letters and prepends a space character to make sure that the index is both not case-sensitive and collates as text (even if numeric values are stored as strings).

<a id="GGBL_structure_seealso"></a>

### 2.5 See Also

- [Introduction to Globals](#GGBL_intro)
- [Extended References](GCOS.md#GCOS_extendedrefs_forms)

<a id="GGBL_mapping"></a>

## 3 Global Mapping and Subscript-Level Mapping

You can map [globals](#GGBL_intro) and routines from one database to another on the same or different systems. This allows simple references to data which can exist anywhere and is the primary feature of a namespace. You can map whole globals or pieces of globals; mapping a piece of a global (or a subscript) is known as *subscript-level mapping (SLM)*.

You can map globals and routines from one database to another on the same or different systems. Because you can map global subscripts, data can easily span disks.

To configure this type of mapping, see [Adding Mappings to a Namespace](GSA.md#GSA_config_namespace_addmap).

<a id="GGBL_structure_mapping"></a>

### 3.1 Simple Example of Subscript-Level Mapping

Global mapping is applied hierarchically. For example, if the NSX namespace has an associated DBX database, but maps the *^x* global to the DBY database and *^x(1)* to the DBZ database, then any subscripted form of the ^x global — except those that are part of the *^x(1)* hierarchy — is mapped to DBY; those globals that are part of the *^x(1)* hierarchy are mapped to DBZ. The following diagram illustrates this hierarchy:

> **Diagram:** ^x · DBY · ^x(1) · ^x(2) · DBZ · DBY · ^x(1,1) · ^x(1,2) · ^x(2,1) · ^x(2,2) · DBZ · DBZ · DBY · DBY

In this diagram, the globals and their hierarchy appear in gray, and the databases to which they are mapped appear in black.

<a id="GGBL_structure_mapping_ex2"></a>

### 3.2 More Complex Example of Subscript-Level Mapping

It is also possible to map part of a mapped, subscripted global to another database, or even back to the database to which the initial global is mapped. Suppose that the previous example had the additional mapping of the *^x(1,2)* global back to the DBY database. This would appear as follows:

> **Diagram:** ^x · DBY · ^x(1) · ^x(2) · DBZ · DBY · ^x(1,1) · ^x(1,2) · ^x(2,1) · ^x(2,2) · DBZ · DBY · DBY · DBY · ^x(1,1,1) · ^x(1,2,1) · DBZ · DBY

Again, the globals and their hierarchy appear in gray, and the databases to which they are mapped appear in black.

Once you have mapped a global from one namespace to another, you can reference the mapped global as if it were in the current namespace — with a simple reference, such as *^ORDER* or *^X(1)*.

> [!IMPORTANT]
> When establishing subscript-level mapping ranges, the behavior of string subscripts differs from that of integer subscripts. For strings, the first character determines the range, while the range for integers uses numeric values. For example, a subscript range of ("A"):("C") contains not only AA but also AC and ABCDEF; by contrast, a subscript range of (1):(2) does not contain 11.

<a id="GGBL_mapping_principles"></a><a id="GGBL_structure_mapping_distrange"></a>

### 3.3 Key Principles

#### 3.3.1 Using Distinct Ranges of Globals and Subscripts

Each of a namespace’s mappings must refer to distinct ranges of globals or subscripts. Mapping validation prevents the establishment of any kind of overlap. For example, if you attempt to use the Management Portal to create a new mapping that overlaps with an existing mapping, the Portal prevents this from occurring and displays an error message.

<a id="GGBL_structure_mapping_logchange"></a>

#### 3.3.2 Logging Changes

Successful changes to the mappings through the Portal are also logged in `messages.log`; unsuccessful changes are not logged. Any failed attempts to establish mappings by hand-editing the configuration parameter (CPF) file are logged in `messages.log`; for details on editing the CPF, see [Editing the Active CPF](RACS.md#RACS_cpf_editingactive).

<a id="GGBL_mapping_seealso"></a>

### 3.4 See Also

- [Introduction to Globals](#GGBL_intro)
- [Adding Mappings to a Namespace](GSA.md#GSA_config_namespace_addmap)

<a id="GGBL_sqlobj"></a>

## 4 SQL and Persistent Class Use of Multidimensional Storage

This page describes how InterSystems IRIS® data platform persistent classes and SQL engine make use of multidimensional storage ([globals](#GGBL_intro)) for storing persistent objects, relational tables, and indexes.

Though the InterSystems IRIS object and SQL engines automatically provide and manage data storage structures, it can be useful to understand the details of how this works.

The storage structures used by the object and relational view of data are identical. For simplicity, this document only describes storage from the object perspective.

<a id="GGBL_sqlobj_data"></a>

### 4.1 Storage Definitions

Every persistent class that uses the `%Storage.Persistent` storage class (the default) can store instances of itself within the InterSystems IRIS database using one or more nodes of multidimensional storage (globals). Specifically, every persistent class has a *storage definition* that defines how its properties are stored within global nodes. This storage definition (referred to as “default structure”) is managed automatically by the class compiler. (You can modify this storage definition or even provide alternate versions of it if you like. This is not discussed in this document.)

<a id="GGBL_sqlobj_defstruct"></a>

#### 4.1.1 Default Structure

The default structure used for storing persistent objects is quite simple:

- Data is stored in a global whose name starts with the complete class name, including package name. A `D` is appended to form the name of the data global, while an `I` is appended for the index global.

  (See [Hashed Global Names](GOBJ.md#GOBJ_storageglobals_hashed) for an option that results in a shorter global name.)

- Data for each instance is stored within a single node of the data global with all non-transient properties placed within a [`$List`](RCOS.md#RCOS_flist) structure.
- Each node in the data global is subscripted by object ID value. For persistent classes (other than those created via SQL), the default storage structure uses [`$Increment`](RCOS.md#RCOS_fincrement) to assign unique object (row) identifier values. For persistent classes created via SQL, the default storage structure instead uses [`$Sequence`](RCOS.md#RCOS_fsequence).

For example, suppose we define a simple persistent class, `MyApp.Person`, with two literal properties:

```objectscript
Class MyApp.Person Extends %Persistent
{
Property Name As %String;
Property Age As %Integer;
}
```

If we create and save two instances of this class, the resulting global will be similar to:

```
 ^MyApp.PersonD = 2  // counter node
 ^MyApp.PersonD(1) = $LB("",530,"Abraham")
 ^MyApp.PersonD(2) = $LB("",680,"Philip")
```

Note that the first piece of the `$List` structure stored in each node is empty; this is reserved for a class name. If we define any subclasses of this `Person` class, this slot contains the subclass name. The `%OpenId` method (provided by the `%Persistent` class) uses this information to polymorphically open the correct type of object when multiple objects are stored within the same extent. This slot shows up in the class storage definition as a property named “%%CLASSNAME”.

For more details, refer to the section on [subclasses](#GGBL_sqlobj_subclass) below.

> [!CAUTION]
> Globals that are part of an extent are managed by corresponding ObjectScript and SQL code. Any changes made to such a global through direct global access may corrupt the structure of the global (rendering its data inaccessible) or otherwise compromise access to its data through ObjectScript or SQL.

To prevent this, you should not use the [kill](RCOS.md#RCOS_ckill) command on globals for tasks like dropping all the data in an extent. Instead, you should use API methods such as %KillExtent() or [TRUNCATE TABLE](RSQL.md#RSQL_truncatetable), which perform important maintenance, such as resetting associated in-memory counters. However, classes that use a customized storage definition to project data from globals, are fully managed by application code, are exceptions to this rule. In such classes, you should consider setting either [READONLY](GOBJ.md#GOBJ_persother_readonly) to 1 or [MANAGEDEXTENT](GOBJ.md#GOBJ_model_extmgmt_extdef) to 0 or both.

<a id="GGBL_sqlobj_idkey"></a>

#### 4.1.2 IDKEY

The IDKEY mechanism allows you to explicitly define the value used as an object ID. To do this, you simply add an IDKEY index definition to your class and specify the property or properties that will provide the ID value. Note that once you save an object, its object ID value cannot change. This means that after you save an object that uses the IDKEY mechanism, you can no longer modify any of the properties on which the object ID is based.

For example, we can modify the `Person` class used in the previous example to use an IDKEY index:

```objectscript
Class MyApp.Person Extends %Persistent
{
Index IDKEY On Name [ Idkey ];
Property Name As %String;
Property Age As %Integer;
}
```

If we create and save two instances of the `Person` class, the resulting global is now similar to:

```
 ^MyApp.PersonD("Abraham") = $LB("",530,"Abraham")
 ^MyApp.PersonD("Philip") = $LB("",680,"Philip")
```

Note that there is no longer any counter node defined. Also note that by basing the object ID on the `Name` property, we have implied that the value of `Name` must be unique for each object.

If the IDKEY index is based on multiple properties, then the main data nodes has multiple subscripts. For example:

```objectscript
Class MyApp.Person Extends %Persistent
{
Index IDKEY On (Name,Age) [ Idkey ];
Property Name As %String;
Property Age As %Integer;
}
```

In this case, the resulting global will now be similar to:

```
 ^MyApp.PersonD("Abraham",530) = $LB("",530,"Abraham")
 ^MyApp.PersonD("Philip",680) = $LB("",680,"Philip")
```

> [!IMPORTANT]
> There must not be a sequential pair of vertical bars (`||`) within the values of any property used by an IDKEY index, unless that property is a valid reference to an instance of a persistent class. This restriction is imposed by the way in which the InterSystems SQL mechanism works. The use of `||` in IDKey properties can result in unpredictable behavior.

<a id="GGBL_sqlobj_subclass"></a>

#### 4.1.3 Subclasses

By default, any fields introduced by a subclass of a persistent object are stored in an additional node. The name of the subclass is used as an additional subscript value.

For example, suppose we define a simple persistent `MyApp.Person` class with two literal properties:

```objectscript
Class MyApp.Person Extends %Persistent
{
Property Name As %String;
Property Age As %Integer;
}
```

Now we define a persistent subclass, `MyApp.Student`, that introduces two additional literal properties:

```objectscript
Class MyApp.Student Extends Person
{
Property Major As %String;
Property GPA As %Double;
}
```

If we create and save two instances of this `MyApp.Student` class, the resulting global will be similar to:

```
^MyApp.PersonD = 2  // counter node
^MyApp.PersonD(1) = $LB("Student",19,"Jack")
^MyApp.PersonD(1,"Student") = $LB(3.2,"Physics")
^MyApp.PersonD(2) = $LB("Student",20,"Jill")
^MyApp.PersonD(2,"Student") = $LB(3.8,"Chemistry")
```

The properties inherited from the `Person` class are stored in the main node, and those introduced by the `Student` class are stored in an additional subnode. This structure ensures that the `Student` data can be used interchangeably as `Person` data. For example, an SQL query listing names of all `Person` objects correctly picks up both `Person` and `Student` data. This structure also makes it easier for the Class Compiler to maintain data compatibility as properties are added to either the super- or subclasses.

Note that the first piece of the main node contains the string “Student” — this identifies nodes containing `Student` data.

<a id="GGBL_sqlobj_parentchildrel"></a>

#### 4.1.4 Parent-Child Relationships

Within parent-child relationships, instances of child objects are stored as subnodes of the parent object to which they belong. This structure ensures that child instance data is physically clustered along with parent data.

For example, here is the definition for two related classes, `Invoice`:

```objectscript
/// An Invoice class
Class MyApp.Invoice Extends %Persistent
{
Property CustomerName As %String;
/// an Invoice has CHILDREN that are LineItems
Relationship Items As LineItem  [inverse = TheInvoice, cardinality = CHILDREN];
}
```

and `LineItem`:

```objectscript
/// A LineItem class
Class MyApp.LineItem Extends %Persistent
{
Property Product As %String;
Property Quantity As %Integer;
/// a LineItem has a PARENT that is an Invoice
Relationship TheInvoice As Invoice [inverse = Items, cardinality = PARENT];
}
```

If we store several instances of `Invoice` object, each with associated `LineItem` objects, the resulting global will be similar to:

```
^MyApp.InvoiceD = 2  // invoice counter node
^MyApp.InvoiceD(1) = $LB("","Wiley Coyote")
^MyApp.InvoiceD(1,"Items",1) = $LB("","Rocket Roller Skates",2)
^MyApp.InvoiceD(1,"Items",2) = $LB("","Acme Magnet",1)
^MyApp.InvoiceD(2) = $LB("","Road Runner")
^MyApp.InvoiceD(2,"Items",1) = $LB("","Birdseed",30)
```

For more information on relationships, see [Relationships](GOBJ.md#GOBJ_relationships).

<a id="GGBL_sqlobj_embeddedobjs"></a>

#### 4.1.5 Embedded Objects

Embedded objects are stored by first converting them to a serialized state (by default a `$List` structure containing the object’s properties) and then storing this serial state in the same way as any other property.

For example, suppose we define a simple serial (embeddable) class with two literal properties:

```objectscript
Class MyApp.MyAddress Extends %SerialObject
{
Property City As %String;
Property State As %String;
}
```

We now modify our earlier example to add an embedded `Home` address property:

```objectscript
Class MyApp.MyClass Extends %Persistent
{
Property Name As %String;
Property Age As %Integer;
Property Home As MyAddress;
}
```

If we create and save two instances of this class, the resulting global is equivalent to:

```
 ^MyApp.MyClassD = 2  // counter node
 ^MyApp.MyClassD(1) = $LB(530,"Abraham",$LB("UR","Mesopotamia"))
 ^MyApp.MyClassD(2) = $LB(680,"Philip",$LB("Bethsaida","Israel"))
```

<a id="GGBL_sqlobj_streams"></a>

#### 4.1.6 Streams

Global streams are stored within globals by splitting their data into a series of chunks, each smaller than 32K bytes, and writing the chunks into a series of sequential nodes. File streams are stored in external files.

<a id="GGBL_sqlobj_indexes"></a>

### 4.2 Indices

Persistent classes can define one or more indexes; additional data structures are used to make operations (such as sorting or conditional searches) more efficient. InterSystems SQL makes use of such indexes when executing queries. InterSystems IRIS Object and SQL automatically maintain the correct values within indexes as insert, update, and delete operations are carried out.

<a id="GGBL_sqlobj_indexes_storage"></a>

#### 4.2.1 Storage Structure of Standard Indexes

A standard index associates an ordered set of one or more property values with the object ID values of the object containing the properties.

For example, suppose we define a simple persistent `MyApp.Person` class with two literal properties and an index on its `Name` property:

```objectscript
Class MyApp.Person Extends %Persistent
{
Index NameIdx On Name;
Property Name As %String;
Property Age As %Integer;
}
```

If we create and save several instances of this `Person` class, the resulting data and index globals is similar to:

```
 // data global
 ^MyApp.PersonD = 3  // counter node
 ^MyApp.PersonD(1) = $LB("",34,"Jones")
 ^MyApp.PersonD(2) = $LB("",22,"Smith")
 ^MyApp.PersonD(3) = $LB("",45,"Jones")
```

```
 // index global
 ^MyApp.PersonI("NameIdx"," JONES",1) = ""
 ^MyApp.PersonI("NameIdx"," JONES",3) = ""
 ^MyApp.PersonI("NameIdx"," SMITH",2) = ""
```

Note the following things about the index global:

1. By default, it is placed in a global whose name is the class name with an “I” (for Index) appended to it.
2. By default, the first subscript is the index name; this allows multiple indexes to be stored in the same global without conflict.
3. The second subscript contains the *collated* data value. In this case, the data is collated using the default SQLUPPER collation function. This converts all characters to uppercase (to sort without regard to case) and prepends a space character (to force all data to collate as strings).
4. The third subscript contains the Object ID value of the object that contains the indexed data value.
5. The nodes themselves are empty; all the needed data is held within the subscripts. Note that if an index definition specifies that data should be stored along with the index, it is placed in the nodes of the index global.

This index contains enough information to satisfy a number of queries, such as listing all `Person` class order by `Name`.

<a id="GGBL_sqlobj_bitmap"></a>

### 4.3 Bitmap Indexes

A bitmap index is similar to a standard index except that it uses a series of bitstrings to store the set of object ID values that correspond to the indexed value.

<a id="GGBL_sqlobj_bitmap_logicalop"></a>

#### 4.3.1 Logical Operation of Bitmap Indexes

A bitstring is a string containing a set of bits (0 and 1 values) in a special compressed format. InterSystems IRIS includes a set of functions to efficiently create and work with bitstrings:

- [$Bit](RCOS.md#RCOS_fbit) — Set or get a bit within a bitstring. ‘
- [$BitCount](RCOS.md#RCOS_fbitcount) — Count the number of bits within a bitstring.
- [$BitFind](RCOS.md#RCOS_fbitfind) — Find the next occurrence of a bit within a bitstring.
- [$BitLogic](RCOS.md#RCOS_fbitlogic) — Perform logical (AND, OR) operations on two or more bitstrings.

Within a bitmap index, ordinal positions within a bitstring correspond to rows (Object ID number) within the indexed table. For a given value, a bitmap index maintains a bitstring that contains 1 for each row in which the given value is present, and contains 0 for every row in which it is absent. Note that bitmap indexes only work for objects that use the default storage structure with system-assigned, numeric Object ID values.

For example, suppose we have a table similar to the following:

| ID | State | Product |
| --- | --- | --- |
| 1 | MA | Hat |
| 2 | NY | Hat |
| 3 | NY | Chair |
| 4 | MA | Chair |
| 5 | MA | Hat |

If the `State` and `Product` columns have bitmap indexes, then they contain the following values:

A bitmap index on the `State` column contains the following bitstring values:

| MA | 1 | 0 | 0 | 1 | 1 |
| --- | --- | --- | --- | --- | --- |
| NY | 0 | 1 | 1 | 0 | 0 |

Note that for the value, “MA”, there is a 1 in the positions (1, 4, and 5) that correspond to the table rows with `State` equal to “MA”.

Similarly, a bitmap index on the `Product` column contains the following bitstring values (note that the values are collated to uppercase within the index):

| CHAIR | 0 | 0 | 1 | 1 | 0 |
| --- | --- | --- | --- | --- | --- |
| HAT | 1 | 1 | 0 | 0 | 1 |

The InterSystems SQL Engine can execute a number of operations by iterating over, counting the bits within, or performing logical combinations (AND, OR) on the bitstrings maintained by these indexes. For example, to find all rows that have `State` equal to “MA” and `Product` equal to “HAT”, the SQL Engine can simply combine the appropriate bitstrings together with logical AND.

In addition to these indexes, the system maintains an additional index, called an “extent index,” that contains a 1 for every row that exists and a 0 for rows that do not (such as deleted rows). This is used for certain operations, such as negation.

<a id="GGBL_sqlobj_bitmap_storage"></a>

#### 4.3.2 Storage Structure of Bitmap Indexes

A bitmap index associates an ordered set of one or more property values with one or more bitstrings containing the Object ID values corresponding to the property values.

For example, suppose we define a simple persistent `MyApp.Person` class with two literal properties and a bitmap index on its `Age` property:

```objectscript
Class MyApp.Person Extends %Persistent
{
Index AgeIdx On Age [Type = bitmap];
Property Name As %String;
Property Age As %Integer;
}
```

If we create and save several instances of this `Person` class, the resulting data and index globals is similar to:

```
 // data global
 ^MyApp.PersonD = 3  // counter node
 ^MyApp.PersonD(1) = $LB("",34,"Jones")
 ^MyApp.PersonD(2) = $LB("",34,"Smith")
 ^MyApp.PersonD(3) = $LB("",45,"Jones")
 // index global
 ^MyApp.PersonI("AgeIdx",34,1) = 110...
 ^MyApp.PersonI("AgeIdx",45,1) = 001...
 // extent index global
 ^MyApp.PersonI("$Person",1) = 111...
 ^MyApp.PersonI("$Person",2) = 111...
```

Note the following things about the index global:

1. By default, it is placed in a global whose name is the class name with an “I” (for Index) appended to it.
2. By default, the first subscript is the index name; this allows multiple indexes to be stored in the same global without conflict.
3. The second subscript contains the *collated* data value. In this case, a collation function is not applied as this is an index on numeric data.
4. The third subscript contains a *chunk* number; for efficiency, bitmap indexes are divided into a series of bitstrings each containing information for about 64000 rows from the table. Each of these bitstrings are referred to as a chunk.
5. The nodes contain the bitstrings.

Also note: because this table has a bitmap index, an extent index is automatically maintained. This extent index is stored within the index global and uses the class name, with a “$” character prepended to it, as its first subscript.

<a id="GGBL_sqlobj_bitmap_diracc"></a>

#### 4.3.3 Direct Access of Bitmap Indexes

The following example uses a class extent index to compute the total number of stored object instances (rows). Note that it uses [`$Order`](RCOS.md#RCOS_forder) to iterate over the chunks of the extent index (each chunk contains information for about 64000 rows):

```objectscript
/// Return the number of objects for this class.<BR>
/// Equivalent to SELECT COUNT(*) FROM Person
ClassMethod Count() As %Integer
{
    New total,chunk,data
    Set total = 0
    Set chunk = $Order(^MyApp.PersonI("$Person",""),1,data)
    While (chunk '= "") {
        Set total = total + $bitcount(data,1)
        Set chunk = $Order(^MyApp.PersonI("$Person",chunk),1,data)
    }
    Quit total
}
```

<a id="GGBL_sqlobj_seealso"></a>

### 4.4 See Also

- [Introduction to Globals](#GGBL_intro)
- [Introduction to Persistent Objects](GOBJ.md#GOBJ_persobj_intro)
- [Persistent Objects and Storage Globals](GOBJ.md#GOBJ_storageglobals)

<a id="GGBL_tempgbl"></a>

## 5 Temporary Globals and the IRISTEMP Database

For some operations, you may need the power of [globals](#GGBL_intro) without requiring the data to be saved indefinitely. For example, you may want to use a global to sort some data which you do not need to store to disk. For these operations, InterSystems IRIS® data platform provides the mechanism of *temporary globals*.

Temporary globals have the following characteristics:

- Temporary globals are stored within the `IRISTEMP` database, which is always defined to be a local (that is, a non-network) database. All globals mapped to the `IRISTEMP` database are treated as temporary globals.
- Changes to temporary globals are not written to disk. Instead the changes are maintained within the in-memory buffer pool. A large temporary global may be written to disk if there is not sufficient space for it within the buffer pool.
- For maximum efficiency, changes to temporary globals are not logged to a journal file.
- Temporary globals are automatically deleted whenever InterSystems IRIS is restarted. (Note: it can be a very long time before a live system is restarted; so you should not count on this for cleaning up temporary globals.)

> [!TIP]
> Temporary globals are useful when you need temporary data for use by multiple processes. If you need temporary data for use only within a single process, consider using a [process-private global](GCOS.md#GCOS_ppg), which is a special form of variable that is available only within the process that creates it and that is automatically removed when the process ends.

<a id="GGBL_tempgbl_using"></a>

### 5.1 Using Temporary Globals

The mechanism for using temporary globals works as follows:

- For your application namespace, you define a global mapping so that globals with a specific naming convention are to be mapped to the `IRISTEMP` database, which is a special database as discussed below.

  For example, you might define a global mapping so that all globals with names of the form `^AcmeTemp*` are mapped to the `IRISTEMP` database.

- When your code needs to store data temporarily and read it again, your code writes to and reads from globals that use that naming convention.

By using temporary globals, you take advantage of the fact that the `IRISTEMP` database is not [journaled](GCDI.md#GCDI_journal). Because the database is not journaled, operations that use the database do not result in journal files. Journal files can become large and can cause space issues. However, note the following points:

- You cannot roll back any transactions that modify globals in the `IRISTEMP` database; this behavior is specific to `IRISTEMP`. If you need to manage temporary work via transactions, do not use globals in `IRISTEMP` for that purpose.
- Take care to use `IRISTEMP` only for work that does not need to be saved.
- The `IRISTEMP` database increases in size when it requires more memory. You can use the [MaxIRISTempSizeAtStart](RACS.md#RACS_MaxIRISTempSizeAtStart) parameter to help manage the size of `IRISTEMP`.

<a id="GGBL_tempgbl_def"></a>

### 5.2 Defining a Mapping for Temporary Globals

To define a mapping for temporary globals, do the following:

1. Choose a naming convention and ensure that all of your developers are aware of it. Note the following points:
  - Consider whether to have many temporary globals or fewer temporary globals with multiple nodes. It is easier for InterSystems IRIS to efficiently read or write different nodes within the same global, compared to reading or writing the equivalent number of separate globals. The efficiency difference is negligible for small numbers of globals but is noticeable when there are hundreds of separate globals.
  - If you plan to use the same global mapping in multiple namespaces, then devise a system so that work in one namespace does not interfere with work in another namespace. For example, you could use the namespace name as a subscript in the globals.
  - Similarly, even within one namespace, devise a system so that each part of the code uses a different global or a different subscript in the same global, again to avoid interference.
  - Do not use system-reserved global names. See [Global Variable Names to Avoid](RCOS.md#RCOS_appx_identifiers_cos_avoid_global).
2. In the Management Portal, navigate to the **Namespaces** page (**System Administration** > **Configuration** > **System Configuration** > **Namespaces**).
3. In the row for your application namespace, click **Global Mappings**.
4. From the **Global Mappings** page, click **New Global Mapping** .
5. For **Global database location**, select `IRISTEMP`.
6. For **Global name**, enter a name ending in an asterisk (`*`). Do not include the initial caret of the name.

  For example: `AcmeTemp*`

  This mapping causes all globals with names that start `AcmeTemp*` to be mapped to the `IRISTEMP` database.

7. Click **OK**.

> [!NOTE]
> The **>>** symbol displayed in the first column of the new mappings row indicates that you opened the mapping for editing.

8. To save the mappings so that InterSystems IRIS uses them, click **Save Changes**.

For more details, see [Configuring Namespaces](GSA.md#GSA_config_namespace).

<a id="GGBL_tempgbl_system"></a>

### 5.3 System Use of IRISTEMP

Note that InterSystems uses temporary system globals as scratch space, for example, as temporary indexes during the execution of certain queries (for sorting, grouping, calculating aggregates, etc.). These globals are automatically mapped to `IRISTEMP` and include:

- *^IRIS.Temp**
- *^CacheTemp**
- *^mtemp**

Never change any of these globals.

<a id="GGBL_tempgbl_cache"></a>

### 5.4 ^CacheTemp Globals

Historically, customers have used globals having names starting with `^CacheTemp` as temporary globals. By convention, these globals use names starting with `^CacheTempUser` to avoid possible conflict with temporary system globals. However, the best practice is to define your own temporary globals and map them to `IRISTEMP`, as described in [Using Temporary Globals](#GGBL_tempgbl_using).

<a id="GGBL_tempgbl_seealso"></a>

### 5.5 See Also

- [Introduction to Globals](#GGBL_intro)
- [Configuring Namespaces](GSA.md#GSA_config_namespace)
- [Process-Private Globals](GCOS.md#GCOS_ppg)
- [Using Temporary Globals](#GGBL_tempgbl_using)
