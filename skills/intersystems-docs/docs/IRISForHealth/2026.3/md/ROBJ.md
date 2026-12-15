---
id: ROBJ
title: Class Definition Syntax and Keyword Reference
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 218
source_pdf: PDF/pdfs.zip!pdfs/pdfs/ROBJ.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=ROBJ"
generated_by: pdf2md.py 1.0.0
---

# Class Definition Syntax and Keyword Reference

## Contents

- [1 Introduction to Class Definition Syntax and Keywords](#1-introduction-to-class-definition-syntax-and-keywords)
  - [1.1 Class Definitions](#ROBJ_classdef_class)
  - [1.2 Foreign Key Definitions](#ROBJ_classdef_foreignkey)
  - [1.3 Index Definitions](#ROBJ_classdef_index)
  - [1.4 Method Definitions](#ROBJ_classdef_method)
  - [1.5 Parameter Definitions](#ROBJ_classdef_parameter)
  - [1.6 Projection Definitions](#ROBJ_classdef_projection)
  - [1.7 Property Definitions](#ROBJ_classdef_property)
  - [1.8 Query Definitions](#ROBJ_classdef_query)
  - [1.9 Trigger Definitions](#ROBJ_classdef_trigger)
  - [1.10 XData Blocks](#ROBJ_classdef_xdata)
  - [1.11 Storage Definitions](#ROBJ_classdef_storage)
- [Top Level Class Syntax and Keywords](#ROBJ_class)
  - [Top Level Class Syntax](#ROBJ_class_syntax)
  - [Abstract (Class Keyword)](#ROBJ_class_abstract)
  - [ClassType (Class Keyword)](#ROBJ_class_classtype)
  - [ClientDataType (Class Keyword)](#ROBJ_class_clientdatatype)
  - [ClientName (Class Keyword)](#ROBJ_class_clientname)
  - [CompileAfter (Class Keyword)](#ROBJ_class_compileafter)
  - [DdlAllowed (Class Keyword)](#ROBJ_class_ddlallowed)
  - [DependsOn (Class Keyword)](#ROBJ_class_dependson)
  - [Deprecated (Class Keyword)](#ROBJ_class_deprecated)
  - [Final (Class Keyword)](#ROBJ_class_final)
  - [GeneratedBy (Class Keyword)](#ROBJ_class_generatedby)
  - [Hidden (Class Keyword)](#ROBJ_class_hidden)
  - [Inheritance (Class Keyword)](#ROBJ_class_inheritance)
  - [Language (Class Keyword)](#ROBJ_class_language)
  - [LegacyInstanceContext (Class Keyword)](#ROBJ_class_legacyinstancecontext)
  - [NoExtent (Class Keyword)](#ROBJ_class_noextent)
  - [OdbcType (Class Keyword)](#ROBJ_class_odbctype)
  - [Owner (Class Keyword)](#ROBJ_class_owner)
  - [ProcedureBlock (Class Keyword)](#ROBJ_class_procedureblock)
  - [PropertyClass (Class Keyword)](#ROBJ_class_propertyclass)
  - [ServerOnly (Class Keyword)](#ROBJ_class_serveronly)
  - [Sharded (Class Keyword)](#ROBJ_class_sharded)
  - [SoapBindingStyle (Class Keyword)](#ROBJ_class_soapbindingstyle)
  - [SoapBodyUse (Class Keyword)](#ROBJ_class_soapbodyuse)
  - [SqlCategory (Class Keyword)](#ROBJ_class_sqlcategory)
  - [SqlRowIdName (Class Keyword)](#ROBJ_class_sqlrowidname)
  - [SqlRowIdPrivate (Class Keyword)](#ROBJ_class_sqlrowidprivate)
  - [SqlTableName (Class Keyword)](#ROBJ_class_sqltablename)
  - [StorageStrategy (Class Keyword)](#ROBJ_class_storagestrategy)
  - [System (Class Keyword)](#ROBJ_class_system)
  - [ViewQuery (Class Keyword)](#ROBJ_class_viewquery)
- [Foreign Key Syntax and Keywords](#ROBJ_foreignkey)
  - [Syntax of Foreign Keys in Class Definitions](#ROBJ_foreignkey_syntax)
  - [Internal (Foreign Key Keyword)](#ROBJ_foreignkey_internal)
  - [NoCheck (Foreign Key Keyword)](#ROBJ_foreignkey_nocheck)
  - [OnDelete (Foreign Key Keyword)](#ROBJ_foreignkey_ondelete)
  - [OnUpdate (Foreign Key Keyword)](#ROBJ_foreignkey_onupdate)
  - [SqlName (Foreign Key Keyword)](#ROBJ_foreignkey_sqlname)
- [Index Syntax and Keywords](#ROBJ_index)
  - [Syntax of Indexes in Class Definitions](#ROBJ_index_syntax)
  - [Abstract (Index Keyword)](#ROBJ_index_abstract)
  - [Condition (Index Keyword)](#ROBJ_index_condition)
  - [CoshardWith (Index Keyword)](#ROBJ_index_coshardwith)
  - [Data (Index Keyword)](#ROBJ_index_data)
  - [Deferred (Index Keyword)](#ROBJ_index_deferred)
  - [Extent (Index Keyword)](#ROBJ_index_extent)
  - [IdKey (Index Keyword)](#ROBJ_index_idkey)
  - [Internal (Index Keyword)](#ROBJ_index_internal)
  - [PrimaryKey (Index Keyword)](#ROBJ_index_primarykey)
  - [ShardKey (Index Keyword)](#ROBJ_index_shardkey)
  - [SqlName (Index Keyword)](#ROBJ_index_sqlname)
  - [Type (Index Keyword)](#ROBJ_index_type)
  - [Unique (Index Keyword)](#ROBJ_index_unique)
- [Method Syntax and Keywords](#ROBJ_method)
  - [Syntax of Methods in Class Definitions](#ROBJ_method_syntax)
  - [Abstract (Method Keyword)](#ROBJ_method_abstract)
  - [ClientName (Method Keyword)](#ROBJ_method_clientname)
  - [CodeMode (Method Keyword)](#ROBJ_method_codemode)
  - [Deprecated (Method Keyword)](#ROBJ_method_deprecated)
  - [ExternalProcName (Method Keyword)](#ROBJ_method_externalprocname)
  - [Final (Method Keyword)](#ROBJ_method_final)
  - [ForceGenerate (Method Keyword)](#ROBJ_method_forcegenerate)
  - [GenerateAfter (Method Keyword)](#ROBJ_method_generateafter)
  - [Internal (Method Keyword)](#ROBJ_method_internal)
  - [Language (Method Keyword)](#ROBJ_method_language)
  - [NotInheritable (Method Keyword)](#ROBJ_method_notinheritable)
  - [PlaceAfter (Method Keyword)](#ROBJ_method_placeafter)
  - [Private (Method Keyword)](#ROBJ_method_private)
  - [ProcedureBlock (Method Keyword)](#ROBJ_method_procedureblock)
  - [PublicList (Method Keyword)](#ROBJ_method_publiclist)
  - [Requires (Method Keyword)](#ROBJ_method_requires)
  - [ReturnResultsets (Method Keyword)](#ROBJ_method_returnresultsets)
  - [ServerOnly (Method Keyword)](#ROBJ_method_serveronly)
  - [SoapAction (Method Keyword)](#ROBJ_method_soapaction)
  - [SoapBindingStyle (Method Keyword)](#ROBJ_method_soapbindingstyle)
  - [SoapBodyUse (Method Keyword)](#ROBJ_method_soapbodyuse)
  - [SoapMessageName (Method Keyword)](#ROBJ_method_soapmessagename)
  - [SoapNameSpace (Method Keyword)](#ROBJ_method_soapnamespace)
  - [SoapRequestMessage (Method Keyword)](#ROBJ_method_soaprequestmessage)
  - [SoapTypeNameSpace (Method Keyword)](#ROBJ_method_soaptypenamespace)
  - [SqlName (Method Keyword)](#ROBJ_method_sqlname)
  - [SqlProc (Method Keyword)](#ROBJ_method_sqlproc)
  - [WebMethod (Method Keyword)](#ROBJ_method_webmethod)
- [Parameter Syntax and Keywords](#ROBJ_parameter)
  - [Syntax of Parameters in Class Definitions](#ROBJ_parameter_syntax)
  - [Abstract (Parameter Keyword)](#ROBJ_parameter_abstract)
  - [Constraint (Parameter Keyword)](#ROBJ_parameter_constraint)
  - [Deprecated (Parameter Keyword)](#ROBJ_parameter_deprecated)
  - [Final (Parameter Keyword)](#ROBJ_parameter_final)
  - [Flags (Parameter Keyword)](#ROBJ_parameter_flags)
  - [Internal (Parameter Keyword)](#ROBJ_parameter_internal)
- [Projection Syntax and Keywords](#ROBJ_projection)
  - [Syntax of Projections in Class Definitions](#ROBJ_projection_syntax)
  - [Internal (Projection Keyword)](#ROBJ_projection_internal)
- [Property Syntax and Keywords](#ROBJ_property)
  - [Syntax of Properties in Class Definitions](#ROBJ_property_syntax)
  - [Aliases (Property Keyword)](#ROBJ_property_aliases)
  - [Calculated (Property Keyword)](#ROBJ_property_calculated)
  - [Cardinality (Property Keyword)](#ROBJ_property_cardinality)
  - [ClientName (Property Keyword)](#ROBJ_property_clientname)
  - [Collection (Property Keyword)](#ROBJ_property_collection)
  - [ComputeLocalOnly (Property Keyword)](#ROBJ_property_computelocalonly)
  - [Deferred (Property Keyword)](#ROBJ_property_deferred)
  - [Deprecated (Property Keyword)](#ROBJ_property_deprecated)
  - [Final (Property Keyword)](#ROBJ_property_final)
  - [Identity (Property Keyword)](#ROBJ_property_identity)
  - [InitialExpression (Property Keyword)](#ROBJ_property_initialexpression)
  - [Internal (Property Keyword)](#ROBJ_property_internal)
  - [Inverse (Property Keyword)](#ROBJ_property_inverse)
  - [MultiDimensional (Property Keyword)](#ROBJ_property_multidimensional)
  - [OnDelete (Property Keyword)](#ROBJ_property_ondelete)
  - [Private (Property Keyword)](#ROBJ_property_private)
  - [ReadOnly (Property Keyword)](#ROBJ_property_readonly)
  - [Required (Property Keyword)](#ROBJ_property_required)
  - [ServerOnly (Property Keyword)](#ROBJ_property_serveronly)
  - [SqlColumnNumber (Property Keyword)](#ROBJ_property_sqlcolumnnumber)
  - [SqlComputeCode (Property Keyword)](#ROBJ_property_sqlcomputecode)
  - [SqlComputed (Property Keyword)](#ROBJ_property_sqlcomputed)
  - [SqlComputeOnChange (Property Keyword)](#ROBJ_property_sqlcomputeonchange)
  - [SqlFieldName (Property Keyword)](#ROBJ_property_sqlfieldname)
  - [SqlListDelimiter (Property Keyword)](#ROBJ_property_sqllistdelimiter)
  - [SqlListType (Property Keyword)](#ROBJ_property_sqllisttype)
  - [Transient (Property Keyword)](#ROBJ_property_transient)
- [Query Syntax and Keywords](#ROBJ_query)
  - [Syntax of Queries in Class Definitions](#ROBJ_query_syntax)
  - [ClientName (Query Keyword)](#ROBJ_query_clientname)
  - [Final (Query Keyword)](#ROBJ_query_final)
  - [Internal (Query Keyword)](#ROBJ_query_internal)
  - [Private (Query Keyword)](#ROBJ_query_private)
  - [Requires (Query Keyword)](#ROBJ_query_requires)
  - [SoapBindingStyle (Query Keyword)](#ROBJ_query_soapbindingstyle)
  - [SoapBodyUse (Query Keyword)](#ROBJ_query_soapbodyuse)
  - [SoapNameSpace (Query Keyword)](#ROBJ_query_soapnamespace)
  - [SqlName (Query Keyword)](#ROBJ_query_sqlname)
  - [SqlProc (Query Keyword)](#ROBJ_query_sqlproc)
  - [SqlView (Query Keyword)](#ROBJ_query_sqlview)
  - [SqlViewName (Query Keyword)](#ROBJ_query_sqlviewname)
  - [WebMethod (Query Keyword)](#ROBJ_query_webmethod)
- [Trigger Syntax and Keywords](#ROBJ_trigger)
  - [Syntax of Triggers in Class Definitions](#ROBJ_trigger_syntax)
  - [CodeMode (Trigger Keyword)](#ROBJ_trigger_codemode)
  - [Event (Trigger Keyword)](#ROBJ_trigger_event)
  - [Final (Trigger Keyword)](#ROBJ_trigger_final)
  - [Foreach (Trigger Keyword)](#ROBJ_trigger_foreach)
  - [Internal (Trigger Keyword)](#ROBJ_trigger_internal)
  - [Language (Trigger Keyword)](#ROBJ_trigger_language)
  - [NewTable (Trigger Keyword)](#ROBJ_trigger_newtable)
  - [OldTable (Trigger Keyword)](#ROBJ_trigger_oldtable)
  - [Order (Trigger Keyword)](#ROBJ_trigger_order)
  - [SqlName (Trigger Keyword)](#ROBJ_trigger_sqlname)
  - [Time (Trigger Keyword)](#ROBJ_trigger_time)
  - [UpdateColumnList (Trigger Keyword)](#ROBJ_trigger_updatecolumnlist)
- [XData Syntax and Keywords](#ROBJ_xdata)
  - [Syntax of XData Blocks in Class Definitions](#ROBJ_xdata_syntax)
  - [Internal (XData Keyword)](#ROBJ_xdata_internal)
  - [MimeType (XData Keyword)](#ROBJ_xdata_mimetype)
  - [SchemaSpec (XData Keyword)](#ROBJ_xdata_schemaspec)
  - [XMLNamespace (XData Keyword)](#ROBJ_xdata_xmlnamespace)
- [Storage Keywords](#ROBJ_storage)
  - [DataLocation (Storage Keyword)](#ROBJ_storage_datalocation)
  - [DefaultData (Storage Keyword)](#ROBJ_storage_defaultdata)
  - [Final (Storage Keyword)](#ROBJ_storage_final)
  - [IdFunction (Storage Keyword)](#ROBJ_storage_idfunction)
  - [IdLocation (Storage Keyword)](#ROBJ_storage_idlocation)
  - [IndexLocation (Storage Keyword)](#ROBJ_storage_indexlocation)
  - [SqlRowIdName (Storage Keyword)](#ROBJ_storage_sqlrowidname)
  - [SqlRowIdProperty (Storage Keyword)](#ROBJ_storage_sqlrowidproperty)
  - [SqlTableNumber (Storage Keyword)](#ROBJ_storage_sqltablenumber)
  - [State (Storage Keyword)](#ROBJ_storage_state)
  - [StreamLocation (Storage Keyword)](#ROBJ_storage_streamlocation)
  - [Type (Storage Keyword)](#ROBJ_storage_type)

<a id="ROBJ"></a><a id="ROBJ_classdef"></a>

## 1 Introduction to Class Definition Syntax and Keywords

This reference formally describes the syntax and keywords used in class definitions. See the [Table of Contents](#ROBJ) for a complete list of structures and keywords that apply to specific class members.

Class definitions are not formally part of [ObjectScript](RCOS.md). Rather, you can use ObjectScript within specific parts of class definitions (particularly within method definitions, where you can also use other implementation languages).

This page briefly surveys the class definition structures that are discussed in this reference.

<a id="ROBJ_classdef_class"></a>

### 1.1 Class Definitions

A class definition defines a class. A class definition consists of class members (such as properties and methods) and other items, called keywords, each with associated values, that specify details of the class behavior. In InterSystems IRIS, a class can also include items not usually defined in classes, including triggers, queries, and indexes.

The language used to define the various class members (not including any ObjectScript, Python, SQL or other code used to implement the members) is sometimes referred to as the Class Definition Language (CDL).

See [Class Definition Syntax and Keywords](#ROBJ_class) in this reference.

See also:

- [Basic Ideas in Class Programming](GOBJ.md#GOBJ_intro)
- [Basic Contents of a Class Definition](GORIENT.md#GORIENT_class_basic)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Class Definitions and Types](GOBJ.md#GOBJ_intro_classdefs)
- [Class Limits](RCOS.md#RCOS_appx_limits_classmem)
- [Class Definitions](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=GSTUDIO_Int_Class_Def)

<a id="ROBJ_classdef_foreignkey"></a>

### 1.2 Foreign Key Definitions

A foreign key defines a referential integrity constraint. When a table containing a foreign key constraint is modified, the foreign key constraints are checked. You can add foreign key definitions to persistent classes. They are not meaningful in other kinds of classes. You can also enforce reference integrity by defining relationship properties that connect the classes.

See [Foreign Key Syntax and Keywords](#ROBJ_foreignkey) in this reference.

See also:

- [Using Foreign Keys](GSQL.md#GSQL_foreignkeys)
- [Defining a Foreign Key](GSQL.md#GSQL_foreignkeys_defining) in Relationships Between Tables

<a id="ROBJ_classdef_index"></a>

### 1.3 Index Definitions

An index is a structure maintained by a persistent class that is intended to be used to optimize queries and other functions. These indexes are automatically maintained whenever INSERT, UPDATE, or DELETE SQL-based operations are carried out against the database; likewise for object-based actions. The SQL Query Processor makes use of available indexes when preparing and executing SQL queries. You can add index definitions to persistent classes. They are not meaningful in other kinds of classes.

See [Index Syntax and Keywords](#ROBJ_index) in this reference.

See also:

- [Defining and Building Indexes](GSOD.md#GSOD_indexes)

<a id="ROBJ_classdef_method"></a>

### 1.4 Method Definitions

InterSystems IRIS supports two types of methods: instance methods and class methods. An *instance method* is invoked from a specific instance of a class and performs some action related to that instance; this type of method is useful only in [object classes](GOBJ.md#GOBJ_objapi). A *class method* is a method that can be invoked whether or not an instance of its class is in memory; this type of method is called a *static method* in other languages.

See [Method Syntax and Keywords](#ROBJ_method) in this reference.

See also:

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)

<a id="ROBJ_classdef_parameter"></a>

### 1.5 Parameter Definitions

A parameter definition defines a constant value available to all objects of a given class. When you create a class definition (or at any point before compilation), you can set the values for its class parameters. By default, the value of each parameter is the null string, but you can specify a non-null value as part of the parameter definition. At compile-time, the value of the parameter is established for all instances of a class. With rare exceptions, this value cannot be altered at runtime.

See [Parameter Syntax and Keywords](#ROBJ_parameter) in this reference.

See also:

- [Defining and Referring to Class Parameters](GOBJ.md#GOBJ_parameters)

<a id="ROBJ_classdef_projection"></a>

### 1.6 Projection Definitions

A class projection provides a way to extend the behavior of the class compiler. The projection mechanism is used by the Java projections; hence the origin of the term *projection*.

A projection definition instructs the class compiler to perform specified operations when a class definition is compiled or removed. A projection defines the name of a projection class (derived from the `%Projection.AbstractProjection` class) that implements methods that are called when the compilation of a class is complete and when a class definition is removed (either because it is being deleted or because the class is about to be recompiled).

See [Projection Syntax and Keywords](#ROBJ_projection) in this reference.

See also:

- [Defining Class Projections](GOBJ.md#GOBJ_projections)

<a id="ROBJ_classdef_property"></a>

### 1.7 Property Definitions

A property contains information relevant to an instance of a class. You can add property definitions to [object classes](GOBJ.md#GOBJ_objapi). They are not meaningful in other kinds of classes.

See [Property Syntax and Keywords](#ROBJ_property) in this reference.

See also:

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)

<a id="ROBJ_classdef_query"></a>

### 1.8 Query Definitions

A class query defines an SQL query that can be used by the class and specifies a class to use as a container for the query. Often (but not necessarily), you define class queries in a persistent class, to perform queries on the stored data for that class. You can, however, define class queries in any class.

See [Query Syntax and Keywords](#ROBJ_query) in this reference.

See also:

- [Defining and Using Class Queries](GOBJ.md#GOBJ_queries)

<a id="ROBJ_classdef_trigger"></a>

### 1.9 Trigger Definitions

Triggers are code segments executed when specific events occur in InterSystems SQL. InterSystems IRIS supports triggers based on the execution of INSERT, UPDATE, and DELETE commands. The specified code will be executed either immediately before or immediately after the relevant command is executed, depending on the trigger definition. Each event can have multiple triggers as long as they are assigned an execution order. You can add trigger definitions to persistent classes. They are not meaningful in other kinds of classes.

See [Trigger Syntax and Keywords](#ROBJ_trigger) in this reference.

See also:

- [Using Triggers](GSQL.md#GSQL_triggers)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)

<a id="ROBJ_classdef_xdata"></a>

### 1.10 XData Blocks

An XData block is a named unit of data defined within the class, typically for use by a method in the class. These have many possible applications.

See [XData Block Syntax and Keywords](#ROBJ_xdata) in this reference.

See also:

- [Defining and Using XData Blocks](GOBJ.md#GOBJ_xdata)

<a id="ROBJ_classdef_storage"></a>

### 1.11 Storage Definitions

The `%Persistent` class provides the high-level interface for storing and retrieving objects in the database. The actual work of storing and loading objects is performed by a *storage class*. The class is specified by a storage definition, which contains a set of keywords, values, and additional parameters used by the storage interface.

See [Storage Keywords](#ROBJ_storage) in this reference.

See also:

- [Storage Definitions and Storage Classes](GOBJ.md#GOBJ_storage)
- [Storage](GORIENT.md#GORIENT_persistence_storage)

<a id="ROBJ_class"></a>

## Top Level Class Syntax and Keywords

This reference describes the syntax and keywords that apply to a class as a whole or that specify the default behavior of its members. Later reference sections describe the keywords that apply to specific class members.

See [Class Definitions](#ROBJ_classdef_class) for links to general information on defining classes.

See the [Table of Contents](#ROBJ) for a complete list of structures and keywords that apply to specific class members.

<a id="ROBJ_class_syntax"></a>

### Top Level Class Syntax

Describes the structure of a class definition. See [Class Definitions](#ROBJ_classdef_class) for links to general information on defining classes.

**Introduction**

In InterSystems IRIS, a class can include familiar class elements such as properties, methods, and parameters (known as constants in other class languages). It can also include items not usually defined in classes, including triggers, queries, and indexes.

A class definition defines a class. A class definition consists of class members (such as properties and methods) and other items, called keywords, each with associated values, that specify details of the class behavior.

**Details**

A class definition has the following structure:

```objectscript
Import import_ppackage_list
Include include_code
IncludeGenerator include_generator_code
/// description
Class package.shortclassname Extends superclass_list [ class_keyword_list ]
{
Class_members
  [Parameter]
  [Property]
  [Method]
  [Foreign Key]
  [Index]
  [Projection]
  [Query]
  [Storage]
  [Trigger]
  [XData Block]
}
```

Where:

- *import_package_list* (optional) specifies the names of any packages that you wish your class to import from. This affects how the compiler resolves short class names; see [Importing Packages](GOBJ.md#GOBJ_packages_importing).

  This option, if specified, is either the name of a single package or is a comma-separated list of multiple packages, enclosed in parentheses.

  If *import_package_list* is null, do not add the `Import` line at the start of the class definition.

> [!NOTE]
> If a class imports any packages, that class does *not* automatically import the `User` package.

  Imported packages are inherited from all superclasses. If a subclass specifies one or more import packages, those are added to any import packages defined by the superclasses.

- *include_code* (optional) specifies InterSystems IRIS include (`.inc`) files used when compiling this class.

  This option, if specified, is either the name of a single include file (without the `.inc` extension) or is a comma-separated list of multiple include files, enclosed in parentheses.

  If *include_code* is null, omit the `Include` line at the start of the class definition.

  For an introduction to include files, see [Macros and Include Files](GCOS.md#GCOS_macros).

  Include files are inherited from all superclasses. If a subclass specifies one or more include files, those are added to any include files defined by the superclasses.

- *include_generator_code* (optional) specifies InterSystems IRIS include (`.inc`) files used when compiling the generator methods for this class. For information on generator methods, see [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators).

  For general comments, see the previous item.

  If *include_generator_code* is null, do not add the `IncludeGenerator` line at the start of the class definition.

- *description* (optional) is intended for display in the Class Reference. A description may consist of multiple lines and may include HTML formatting tags and additional tags such as `<class>` and `<method>`. For limitations and details, see [Creating Class Documentation](GOBJ.md#GOBJ_classdoc). The description is blank by default.
- *package* (required) is a valid package name, as described in [Package Names](GOBJ.md#GOBJ_packages_names).
- *shortclassname* (required) is a valid class name. Together, *package* and *shortclassname* form the complete class name, which is subject to a length restriction. See [Naming Conventions](GOBJ.md#GOBJ_classes_namingconventions).
- *superclass_list* (optional) specifies the class or classes from which this class inherits. This option, if specified, is either the name of a single class (without the `.cls` extension) or is a comma-separated list of classes, enclosed in parentheses.

  The first such class is referred to as the *primary superclass*; any additional classes are secondary superclasses. For information, see [Inheritance](GOBJ.md#GOBJ_classes_inheritance).

  If *superclass_list* is null, omit the word `Extends` from the class definition.

- *class_keyword_list* (optional) is a comma-separated list of keywords that (in most cases) affect how the compiler generates code for this class definition.

  See [Class Keywords](#ROBJ_class) for a complete keyword list.

  If this list is omitted, also omit the square brackets.

- *Class_members* is zero or more definitions of class members.

  For an introduction, see [Kinds of Class Members](GOBJ.md#GOBJ_classes_members). See the following sections in this reference for details on class members:

  - [Foreign Key Syntax and Keywords](#ROBJ_foreignkey)
  - [Index Syntax and Keywords](#ROBJ_index)
  - [Method Syntax and Keywords](#ROBJ_method)
  - [Parameter Syntax and Keywords](#ROBJ_parameter)
  - [Projection Syntax and Keywords](#ROBJ_projection)
  - [Property Syntax and Keywords](#ROBJ_property)
  - [Query Syntax and Keywords](#ROBJ_query)
  - [Storage Keywords](#ROBJ_storage)
  - [Trigger Syntax and Keywords](#ROBJ_trigger)
  - [XData Blocks Syntax and Keywords](#ROBJ_xdata)

**See Also**

- [Basic Ideas in Class Programming](GOBJ.md#GOBJ_intro)
- [Basic Contents of a Class Definition](GORIENT.md#GORIENT_class_basic)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Class Definitions and Types](GOBJ.md#GOBJ_intro_classdefs)
- [Class Limits](RCOS.md#RCOS_appx_limits_classmem)
- [Class Definitions](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=GSTUDIO_Int_Class_Def)

<a id="ROBJ_class_abstract"></a>

### Abstract (Class Keyword)

Specifies whether this is an *abstract* class.

**Usage**

To mark a class as abstract, use the following syntax:

```
Class MyApp.MyClass [ Abstract ]  {
 //class members
}
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

If an object class is Abstract, you cannot create instances of it.

An Abstract class is meant to be the superclass for one or more concrete (non-abstract) classes. An application could contain an abstract Person class, containing attributes, methods, and properties common to all Persons. The non-abstract Employee and Customer classes could inherit from Person, and contain additional methods and properties specific to each.

An Abstract class can also contain abstract methods with a signature only and no code. The subclasses inherit those methods. A developer must then provide code for the method specific to the subclass.

**Effect on Subclasses**

This keyword is not inherited.

**Default**

If you omit this keyword, the class is not abstract.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_classtype"></a>

### ClassType (Class Keyword)

Specifies the *type* (or behavior) of this class.

**Usage**

To specify the type of class (if needed), use the following syntax:

```
Class MyApp.MyClass [ ClassType = classtype ]  {
 //class members
}
```

Where *classtype* is one of the following:

- `datatype` — the class is a data type class and is used to represent a literal value.
- `dynamic` — the class is a dynamic class, such as `%DynamicAbstractObject`, `%DynamicArray`, or `%DynamicObject`.
- `index` — the class is an index class, a specialized class that defines an index interface. For details, see `%Library.FunctionalIndex` in the class reference.
- `persistent` — the class represents data to be stored in the database.
- `serial` — the class represents data to be stored (in its serialized state) in another persistent object.
- `stream` — the class represents streaming data.
- `view` — the class is used to define an SQL view (see the [ViewQuery](#ROBJ_class_viewquery) keyword).
- An empty string, which indicates that this class has no specific type. [Abstract](#ROBJ_class_abstract) classes typically do not specify a class type.

If this keyword is not specified, the class type is inherited from the primary superclass, if there is one.

Note that ClassType is specified for system classes such as `%RegisteredObject`, `%SerialObject`, `%Persistent`, `%DynamicAbstractObject`, and data type classes, so you do not generally need to specify this keyword if you subclass those classes.

**Details**

This keyword specifies how this class is to be used. The class compiler uses the ClassType keyword to determine how to compile a class. For example, if ClassType is `persistent`, the class compiler additionally invokes the storage compiler to generate persistence code for a class. Unless explicitly defined, the value of ClassType is either the default value or it is inherited from the primary superclass.

For persistent classes, an explicit ClassType statement is only required when standard persistence behavior is being overridden. If a class definition includes such a statement, it is either because a developer has specified it or because the class originated in code developed with an older version of InterSystems IRIS.

**Effect on Subclasses**

This keyword is inherited from the [primary superclass](GOBJ.md#GOBJ_classes_inheritance_primary_super). The subclass can override the value of the keyword.

**Default**

If you omit this keyword, the class type is inherited from the primary superclass, if there is one.

> [!NOTE]
> The ClassType for sharded classes cannot have any value other than `persistent`.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_clientdatatype"></a>

### ClientDataType (Class Keyword)

Specifies the client data type used when this data type is projected to client technologies. Applies only to data type classes.

**Usage**

To specify the client data type to use when this data type is projected to client technologies, use the following syntax:

```
Class MyApp.MyString [ ClientDataType = clienttype ]  {
 //class members
}
```

Where *clienttype* is one of the following:

- `BIGINT`
- `BINARY`
- `BINARYSTREAM`
- `BOOLEAN`
- `CHARACTERSTREAM`
- `CURRENCY`
- `DATE`
- `DECIMAL`
- `DOUBLE`
- `FDATE`
- `FTIMESTAMP`
- `HANDLE`
- `INTEGER`
- `LIST`
- `LONGVARCHAR`
- `NUMERIC`
- `STATUS`
- `TIME`
- `TIMESTAMP`
- `VARCHAR` (default)

**Details**

This keyword specifies the client data type used when this class is projected to client technologies. Every data type class must specify a client data type.

**Effect on Subclasses**

This keyword is inherited from the [primary superclass](GOBJ.md#GOBJ_classes_inheritance_primary_super). The subclass can override the value of the keyword.

**Default**

The default client data type is `VARCHAR`.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Data Type Classes](GOBJ.md#GOBJ_datatypes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_clientname"></a>

### ClientName (Class Keyword)

Enables you to override the default class name used in client projections of this class.

**Usage**

To override the default name for a class when it is projected to a client, use the following syntax:

```
Class MyApp.MyClass [ ClientName = clientclassname ]  {
 //class members
}
```

Where *clientclassname* is an unquoted string to be used as the client name, instead of the class name.

**Details**

This keyword lets you define an alternate name for a class when it is projected to a client (such as when using the InterSystems IRIS Java binding).

**Effect on Subclasses**

This keyword is not inherited.

**Default**

If you omit this keyword, the actual class name is used on the client.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_compileafter"></a>

### CompileAfter (Class Keyword)

Specifies that this class should be compiled after other (specified) classes. In contrast to [DependsOn](#ROBJ_class_dependson), this keyword does not require the other classes to be runnable.

**Usage**

To indicate that the class compiler should compile this class after other classes, use the following syntax:

```
Class MyApp.MyClass [ CompileAfter = classlist ]  {
 //class members
}
```

Where *classlist* is one of the following:

- A class name. For example:

  ```
  [ CompileAfter = MyApp.Class1 ]
  ```

- A comma-separated list of class names, enclosed in parentheses. For example:

  ```
  [ CompileAfter = (MyApp.Class1,MyApp.Class2,MyApp.Class3) ]
  ```

**Details**

This keyword specifies that the class compiler should compile this class after compiling the specified classes. This keyword does not ensure the specified classes are runnable before compiling this class. Also, the CompileAfter keyword affects only classes with common values for the [System](#ROBJ_class_system) keyword.

> [!NOTE]
> To ensure that a class is compiled after other classes are runnable, instead use the [DependsOn](#ROBJ_class_dependson) keyword. For example, if class A refers to a class query defined in class B, class B must be runnable before class A can be compiled; in this case, use the [DependsOn](#ROBJ_class_dependson) keyword.

This keyword does not affect runtime behavior.

**Effect on Subclasses**

This keyword is inherited from all superclasses. If the subclass specifies a value for the keyword, that value specifies *additional* classes that must be compiled before the subclass can be compiled.

**Default**

By default, this keyword is not specified.

**See Also**

- [System](#ROBJ_class_system) keyword
- [DependsOn](#ROBJ_class_dependson) keyword
- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_ddlallowed"></a>

### DdlAllowed (Class Keyword)

Specifies whether DDL statements can be used to alter or delete the class definition. Applies only to persistent classes.

**Usage**

To make it possible to modify a class via DDL, use the following syntax:

```objectscript
Class MyApp.Person Extends %Persistent [ DdlAllowed ]  {
 //class members
}
```

Otherwise, omit this keyword or use the following syntax:

```objectscript
Class MyApp.Person Extends %Persistent [ Not DdlAllowed ]  {
 //class members
}
```

**Details**

This keyword specifies whether DDL statements (such as DROP TABLE, ALTER TABLE, DROP INDEX, and so on) can be used to alter or delete the class definition.

Typically it is undesirable to enable SQL users to modify classes using DDL statements.

**Effect on Subclasses**

This keyword is not inherited.

**Default**

If you omit this keyword, DDL statements cannot be used to affect the class definition.

**Note**

If you create a class by executing a DDL [CREATE TABLE](RSQL.md#RSQL_createtable) statement, the DdlAllowed keyword will initially be set to true for that class.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_dependson"></a>

### DependsOn (Class Keyword)

Specifies that this class should be compiled after the compiler has made other (specified) classes runnable.

**Usage**

To indicate that the class compiler should compile this class after other classes are runnable, use the following syntax:

```
Class MyApp.MyClass [ DependsOn = classlist ]  {
 //class members
}
```

Where *classlist* is one of the following:

- A class name. For example:

  ```
  [ DependsOn = MyApp.Class1 ]
  ```

- A comma-separated list of class names, enclosed in parentheses. For example:

  ```
  [ DependsOn = (MyApp.Class1,MyApp.Class2,...) ]
  ```

**Details**

This keyword specifies that the class compiler should compile this class after making the specified classes runnable. For example, if class A refers to a class query defined in class B, class B must be runnable before class A can be compiled; in this case, class A depends on class B.

This keyword is useful if compilation of this class uses these other classes in the method generator logic. It is also useful if the class contains initial expressions that invoke other classes.

This keyword does not affect runtime behavior.

> [!NOTE]
> The DependsOn keyword affects only classes with common values for the [System](#ROBJ_class_system) keyword.

Also, if a class has `DependsOn=ClassA`, it is redundant for it to have `CompileAfter=ClassA` as well. See the [CompileAfter](#ROBJ_class_compileafter) keyword.

**Effect on Subclasses**

This keyword is inherited from all superclasses. If the subclass specifies a value for the keyword, that value specifies *additional* classes that must be runnable before the subclass can be compiled.

**Default**

By default, this keyword is not specified.

**See Also**

- [System](#ROBJ_class_system) keyword
- [CompileAfter](#ROBJ_class_compileafter) keyword
- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_deprecated"></a>

### Deprecated (Class Keyword)

Specifies that this class is deprecated. This keyword is ignored by the class compiler and merely provides a human-readable indicator that the class is deprecated.

**Usage**

To mark a class as deprecated, use the following syntax:

```
Class MyApp.MyClass [ Deprecated ]  {
 //class members
}
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)

<a id="ROBJ_class_final"></a>

### Final (Class Keyword)

Specifies whether this class is final (cannot have subclasses).

**Usage**

To specify that a class is final, use the following syntax:

```
Class MyApp.Exam As %Persistent [ Final ]  {
 //class members
}
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

If a class is *final*, it cannot have subclasses.

Also, if a class is final, the class compiler may take advantage of certain code generation optimizations (related to the fact that instances of a final class cannot be used polymorphically).

**Default**

If you omit this keyword, the class definition is not final.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_generatedby"></a>

### GeneratedBy (Class Keyword)

Indicates that this class was generated by code in another class and thus should not be edited.

**Usage**

The following syntax indicates that this class was generated by code in another class:

```
Class MyApp.MyClass [ GeneratedBy = MyApp.Generator.cls ] {
 //class members
}
```

Where *MyApp.Generator* is a fully qualified class name.

**Details**

If this keyword is specified, [your IDE](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=PAGE_ides) may display the class differently to indicate that it should not be edited. For example, VS Code shows a gear icon in the tab title and in the file tree for a generated class.

**Effect on Subclasses**

This keyword is not inherited.

**Default**

If you omit this keyword, your IDE displays the class normally.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_hidden"></a>

### Hidden (Class Keyword)

Specifies whether this class is hidden (not listed in the class reference).

**Usage**

To make a class hidden, use the following syntax:

```
Class MyApp.Person [ Hidden ]  {
//class members
}
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

If a class is *hidden*, it is not listed in the class reference, nor in the ObjectScript Explorer pane when using [InterSystems ObjectScript extension](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=PAGE_ides) for VS Code. (It is still possible, however, to open the class if you have saved it to your local VS Code workspace.)

**Effect on Subclasses**

This keyword is not inherited.

**Default**

If you omit this keyword, the class is not hidden.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_inheritance"></a>

### Inheritance (Class Keyword)

Specifies the inheritance order for the superclasses of this class.

**Usage**

To specify the inheritance order for the superclasses of this class, use the following syntax:

```objectscript
Class MyApp.MyClass Extends (MySuperClass1, MySuperClass2) [ Inheritance = inheritancedirection ] {
 //class members
}
```

Where *inheritancedirection* is `left` or `right`. You can also omit this keyword; in this case, InterSystems IRIS uses the default inheritance direction (`left`).

InterSystems recommends using left inheritance in all new programming.

**Details**

The Inheritance keyword specifies inheritance order for a class with multiple inheritance. A value of `left` for *inheritancedirection* specifies left-to-right inheritance and a value of `right` specifies right-to-left inheritance.

For example, consider class `X`, which inherits from classes `A`, `B`, and `C` as follows:

```objectscript
Class X Extends (A, B, C)
{
}
```

The default inheritance order for the class compiler is from left to right, which means that differences in member definitions among superclasses are resolved in favor of the leftmost superclass (in this case, `A` superseding `B` and `C`, and `B` superseding `C`.)

Specifically, for class `X`, the values of the class parameter values, properties, and methods are inherited from class `A` (the first superclass listed), then from class `B`, and, finally, from class `C`. `X` also inherits any class members from `B` that `A` has not defined, and any class members from `C` that neither `A` nor `B` has defined. If class `B` has a class member with the same name as a member already inherited from `A`, then `X` uses the value from `A`; similarly, if `C` has a member with the same name as one inherited from either `A` or `B`, the order of precedence is `A`, then `B`, then `C`.

To specify right-to-left inheritance among superclasses, use the Inheritance keyword with a value of `right`:

```objectscript
Class X Extends (A, B, C) [ Inheritance = right ]
{
}
```

With right-to-left inheritance, if multiple superclasses have members with the same name, the superclass to the right takes precedence.

**Notes on Right Inheritance**

Even with right-to-left inheritance, the leftmost superclass (sometimes known as the *first superclass*) is still the primary superclass. This means that the subclass inherits only the class keyword values of its leftmost superclass — there is no override for this behavior.

Also with right-to-left inheritance, when you modify and recompile a superclass, it is necessary to manually recompile the subclasses.

**Effect on Subclasses**

This keyword is not inherited.

**Default**

If you omit this keyword, the inheritance order is `left`.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Multiple Inheritance](GOBJ.md#GOBJ_model_inheritance_mult) in [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_language"></a>

### Language (Class Keyword)

Specifies the default language used to implement methods for this class.

**Usage**

To specify the default language used to implement methods in this class, use the following syntax:

```
Class MyApp.MyClass [ Language = language ] {
 //class members
}
```

Where *language* is one of the following:

- `objectscript` — ObjectScript (the default)
- `tsql` — Transact-SQL

Or omit this keyword. In this case, InterSystems IRIS uses the default language (ObjectScript).

**Details**

This keyword specifies the default language used to implement methods for this class. Individual methods can override this value using the method’s [Language](#ROBJ_method_language) keyword.

**Effect on Subclasses**

This keyword is not inherited.

**Default**

If you omit this keyword, the language is ObjectScript.

> [!NOTE]
> You cannot specify `Language = ispl` or `Language = python` at the class level; you can only use these values for methods.

> [!NOTE]
> The default language for methods of a sharded class cannot be any language other than ObjectScript.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_legacyinstancecontext"></a>

### LegacyInstanceContext (Class Keyword)

Specifies whether instance methods in this class can use the now-obsolete *%this* variable.

**Usage**

To enable instance methods in the class to use *%this*, use the following syntax:

```
Class MyApp.MyClass [ LegacyInstanceContext ]  {
 //class members
}
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

If this keyword is true, instance methods in this class can use the *%this* variable, which is now obsolete (replaced by [$this](RCOS.md#RCOS_vthis)). If this keyword is false, instance methods cannot refer to *%this*.

**Effect on Subclasses**

This keyword is not inherited.

**Default**

If you omit this keyword, instance methods *cannot* refer to *%this*.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_noextent"></a>

### NoExtent (Class Keyword)

Specifies whether the compiler is prevented from generating a storage definition and methods to save/load object from disk and to disk.

**Usage**

To prevent the compiler from generating a storage definition and methods to save/load object from disk and to disk, use the following syntax:

```
Class MyApp.MyClass [ NoExtent ]  {
 //class members
}
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

If this keyword is true, the compiler does not generate a storage definition and methods to save/load object from disk and to disk. You cannot save instances of such a class. Frequently, such classes extend or override the standard persistent interface inherited from `%Library.Persistent`.

**Effect on Subclasses**

This keyword is not inherited.

**Default**

If you omit this keyword, the class compiler will generate a storage definition and methods to save/load object from disk and to disk (if applicable).

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_odbctype"></a>

### OdbcType (Class Keyword)

Specifies the type used when this data type is exposed via ODBC or JDBC. Every data type class must specify an ODBC type. This keyword applies only to data type classes.

**Usage**

To specify the type to use when this data type is projected via ODBC or JDBC, use the following syntax:

```
Class MyApp.MyString [ ClassType = DataType, OdbcType = odbctype ]  {
 //class members
}
```

Where *odbctype* is one of the following:

- `BIGINT`
- `BIT`
- `DATE`
- `DOUBLE`
- `INTEGER`
- `LONGVARBINARY`
- `LONGVARCHAR`
- `NUMERIC`
- `RESULTSET`
- `SMALLINT`
- `STRUCT`
- `TIME`
- `TIMESTAMP`
- `TINYINT`
- `VARBINARY`
- `VARCHAR` (default)

**Details**

This keyword specifies the type used when exposed via ODBC or JDBC.

Every data type class must specify an ODBC type.

**Effect on Subclasses**

This keyword is inherited from the [primary superclass](GOBJ.md#GOBJ_classes_inheritance_primary_super). The subclass can override the value of the keyword.

**Default**

If you omit this keyword, the ODBC type is `VARCHAR`.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Data Type Classes](GOBJ.md#GOBJ_datatypes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_owner"></a>

### Owner (Class Keyword)

Specifies the owner of this class and its corresponding table. Applies only to persistent classes.

**Usage**

To specify the owner of this class and its corresponding table, use the following syntax:

```objectscript
Class MyApp.Person Extends %Persistent [ Owner = {"username"} ]  {
 //class members
}
```

Where *username* is an InterSystems IRIS user name.

**Details**

This keyword specifies the owner of the class and its corresponding table.

**Effect on Subclasses**

This keyword is inherited from the [primary superclass](GOBJ.md#GOBJ_classes_inheritance_primary_super). The subclass can override the value of the keyword.

**Default**

If you omit this keyword, this class and its table are owned by the _SYSTEM user.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_procedureblock"></a>

### ProcedureBlock (Class Keyword)

Specifies whether each ObjectScript method in this class is a procedure block by default.

**Usage**

To cause the ObjectScript methods in this class to be procedure blocks by default, either *omit this keyword* or use the following syntax:

```
Class MyApp.MyClass [ ProcedureBlock ]  {
 //class members
}
```

Otherwise, use the following syntax:

```
Class MyApp.MyClass [ Not ProcedureBlock ] {
 //class members
}
```

**Details**

This keyword specifies whether ObjectScript methods in this class are procedure blocks by default. You can override this for an individual methods by setting the [ProcedureBlock](#ROBJ_method_procedureblock) keyword for the method.

This keyword is ignored for methods written in other languages.

Within ObjectScript, methods can be implemented as procedure blocks or not. Procedure blocks enforce variable scoping: methods cannot see variables defined by their caller. New applications use procedure blocks; non-procedure blocks exist for backwards compatibility.

**Effect on Subclasses**

This keyword is not inherited.

**Default**

If you omit this keyword, each ObjectScript method in this class is a procedure block (unless you override that for individual methods).

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_propertyclass"></a>

### PropertyClass (Class Keyword)

Adds property parameters to this class.

**Usage**

To add property parameters to this class, use the following syntax:

```objectscript
Class PropClass.MyClass Extends %RegisteredObject [ PropertyClass = PropClass.MyPropertyClass ] {
 //class members
}
```

Where *propertyclasslist* is one of the following:

- A [fully qualified class name](GOBJ.md#GOBJ_classes_intro). For example:

  ```
  [ PropertyClass = PropClass.MyPropertyClass ]
  ```

- A comma-separated list of fully qualified class names, enclosed in parentheses.

**Details**

If you need to add custom property parameters, do the following:

1. Define and compile a class that defines one or more class parameters. For example:

  ```objectscript
  Class PropClass.MyPropertyClass
  {
  Parameter MYPARAM As %String = "XYZ";
  }
  ```

  These class parameters become property parameters in the next step.

2. In the class that defines the properties, specify the PropertyClass keyword.

**Effect on Subclasses**

Subclasses inherit the custom behavior added by this keyword. If the subclass specifies a value for the keyword, that value specifies an *additional* class or classes that specify parameters for properties of this class.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_serveronly"></a>

### ServerOnly (Class Keyword)

Specifies whether this class is projected to Java clients.

**Usage**

To override the default way that the class would be projected to Java clients, use the following syntax:

```
Class Sample.NewClass1  [ ServerOnly = serveronlyvalue ] {
 //class members
}
```

Where *serveronlyvalue* is one of the following:

- `0` means that this class can be projected.
- `1` means that this class will not be projected.

**Details**

If this keyword is 1, the class will not be projected to a Java client. If this keyword is 0, the class will be projected.

**Effect on Subclasses**

This keyword is not inherited.

**Default**

If this keyword is omitted, this class is projected if it is *not* a stub (but is not projected if it is a stub).

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_sharded"></a>

### Sharded (Class Keyword)

Specifies whether this class is *sharded*. Applies only to persistent classes in an environment containing a sharded cluster.

**Usage**

To define a class as sharded, use the following syntax:

```objectscript
Class MyApp.MyClass Extends %Persistent [ Sharded = 1 ]  {
 //class members
}
```

Otherwise, omit this keyword.

**Details**

Sharding is a mechanism for horizontally scaling data storage. If a class is *sharded*, instances of the class are distributed across any defined data nodes in the sharded cluster.

If you have a sharded environment and you define a class as not being sharded, the instances of that class are stored on the first data node only, though the data is visible to all of the nodes.

**Effect on Subclasses**

This keyword is inherited.

**Default**

If you omit this keyword, the class is not sharded.

**See Also**

- [Horizontally Scaling for Data Volume with Sharding](GSCALE.md#GSCALE_sharding)
- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_soapbindingstyle"></a>

### SoapBindingStyle (Class Keyword)

Specifies the binding style or SOAP invocation mechanism used by any web methods defined in this class. Applies only in a class that is defined as a web service or web client.

**Usage**

To specify the binding style used by any web methods defined in this class, use the following syntax:

```
Class MyApp.MyClass [ SoapBindingStyle = soapbindingstyle ]  {
 //class members
}
```

Where *soapbindingstyle* is one of the following:

- `document` (default) — Web methods in this class use document-style binding by default.

  With this binding style, the SOAP messages are formatted as documents and typically have only one part.

  In the SOAP messages, the `<Body>` element typically contains a single child element. Each child of the `<Body>` element corresponds to a message part.

- `rpc` — Web methods in this class use RPC (remote procedure call)-style binding by default.

  With this binding style, the SOAP messages are formatted as messages with multiple parts.

  In the SOAP messages, the `<Body>` element contains a single child element whose name is taken from the corresponding operation name. This element is a generated wrapper element, and it contains one child element for each argument in the argument list of the method.

If SoapBindingStyle is `document` and if *ARGUMENTSTYLE* is `message`, then the message style is very similar to RPC; see [Creating Web Services and Web Clients](GSOAP.md).

> [!IMPORTANT]
> For a web service that you create manually, the default value of this keyword is usually suitable. When you generate a web client or service from a WSDL, InterSystems IRIS sets this keyword as appropriate for that WSDL; if you modify the value, your web client or service may no longer work.

**Details**

This keyword lets you specify the default binding style used by any web methods defined in this class. It affects the format of the SOAP body (but not any SOAP headers).

You can override the binding style for individual methods, by using the [SoapBindingStyle](#ROBJ_method_soapbindingstyle) method keyword or the [SoapBindingStyle](#ROBJ_query_soapbindingstyle) query keyword.

**Effect on Subclasses**

This keyword is not inherited.

**Default**

The default value is `document`. (Chapter 7 of the [SOAP standard v1.1](https://www.w3.org/TR/2000/NOTE-SOAP-20000508/), Using SOAP for RPC, specifies that web methods should use RPC-style binding. However, most SOAP clients, including .NET, use document-style binding.)

**Relationship to WSDL**

The SoapBindingStyle class keyword specifies the value of the `style` attribute of `<soap:binding>` element within the `<binding>` section of the WSDL. For example, if SoapBindingStyle is `document`, the WSDL could look as follows:

```
...
<binding ...>
    <soap:binding ... style="document"/>
    <operation ...>
        <soap:operation ... style="document"/>
...
```

As shown here, the SoapBindingStyle class keyword also specifies the default value of the `style` attribute of the `<soap:operation>` element, within the `<binding>` section of the WSDL; this attribute is further controlled by the SoapBindingStyle method keyword.

In contrast, if SoapBindingStyle is `rpc`, the WSDL could instead be as follows:

```
...
<binding ...>
    <soap:binding ... style="rpc"/>
    <operation ...>
        <soap:operation ... style="rpc"/>
...
```

The binding style also affects the `<message>` elements, as follows:

- If the binding style is `document`, a message has only one part by default. For example:

  ```xml
  <message name="AddSoapIn">
      <part name="parameters" .../>
  </message>
  ```

  If the *ARGUMENTSTYLE* parameter is `message`, then a message can have multiple parts. For example:

  ```xml
  <message name="AddSoapIn">
     <part name="a" .../>
     <part name="b" .../>
  </message>
  ```

- If the binding style is `rpc`, a message can have multiple parts. For example:

  ```xml
  <message name="AddSoapIn">
      <part name="a" .../>
      <part name="b" .../>
  </message>
  ```

**Effect on SOAP Messages**

The primary effect on SOAP messages is to control whether the SOAP body can contain multiple subelements.

For a web method that uses a RPC-style binding and encoded-style messages, the following shows an example of the body of a possible request message:

```xml
<SOAP-ENV:Body SOAP-ENV:encodingStyle='http://schemas.xmlsoap.org/soap/encoding/'>
   <types:Add>
      <a href="#id1" /><b href="#id2" />
   </types:Add>
   <types:ComplexNumber id="id1" xsi:type="types:ComplexNumber">
      <Real xsi:type="s:double">10</Real>
      <Imaginary xsi:type="s:double">5</Imaginary>
   </types:ComplexNumber>
   <types:ComplexNumber id="id2" xsi:type="types:ComplexNumber">
      <Real xsi:type="s:double">17</Real>
      <Imaginary xsi:type="s:double">2</Imaginary>
   </types:ComplexNumber>
</SOAP-ENV:Body>
```

In contrast, the following shows an example of the body of a possible request message for a web method that uses literal binding and encoded-style messages:

```xml
<SOAP-ENV:Body>
   <tns:Add>
      <tns:a xsi:type="tns:ComplexNumber">
         <Real xsi:type="s:double">10</Real>
         <Imaginary xsi:type="s:double">5</Imaginary>
      </tns:a>
      <tns:b xsi:type="tns:ComplexNumber">
         <Real xsi:type="s:double">17</Real>
         <Imaginary xsi:type="s:double">2</Imaginary>
      </tns:b>
      </tns:Add>
</SOAP-ENV:Body>
```

In this case, the SOAP body has a single subelement.

**Use With %XML.DataSet**

For objects of type `%XML.DataSet`, not all permutations of the SoapBindingStyle and [SoapBodyUse](#ROBJ_class_soapbodyuse) keywords are permitted, as the following table summarizes:

|  | SoapBodyUse=literal (default) | SoapBodyUse=encoded |
| --- | --- | --- |
| SoapBindingStyle=document(default) | supported | not supported |
| SoapBindingStyle=rpc | supported | supported |

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Creating Web Services and Web Clients](GSOAP.md)

<a id="ROBJ_class_soapbodyuse"></a>

### SoapBodyUse (Class Keyword)

Specifies the encoding for any web methods defined in this class. This keyword applies only to web service and web client classes.

**Usage**

To specify the encoding used by the inputs and outputs of the web methods of this class, use the following syntax:

```
Class MyApp.MyClass [ SoapBodyUse = soapbodyuse ]  {
 //class members
}
```

Where *soapbodyuse* is one of the following:

- `literal` (default) — Web methods in this class use literal data by default. That is, the XML within the `<Body>` of the SOAP message exactly matches the schema given in the WSDL.
- `encoded` — Web methods in this class use SOAP-encoded data by default. That is, the XML within the `<Body>` of the SOAP message uses SOAP encoding as appropriate for the SOAP version being used, as required by the following specifications:
  - SOAP 1.1 ([https://www.w3.org/TR/2000/NOTE-SOAP-20000508/](https://www.w3.org/TR/2000/NOTE-SOAP-20000508/))
  - SOAP 1.2 ([https://www.w3.org/TR/soap12-part2/](https://www.w3.org/TR/soap12-part2/))

> [!IMPORTANT]
> For a web service that you create manually, the default value of this keyword is usually suitable. When you generate a web client or service from a WSDL, InterSystems IRIS sets this keyword as appropriate for that WSDL; if you modify the value, your web client or service may no longer work.

**Details**

This keyword specifies the default encoding used by any web methods defined in this class. It also controls the default values for the *ELEMENTQUALIFIED* and *XMLELEMENT* parameters for this class, as discussed in a subsection of this topic.

You can override this keyword for individual methods, by using the [SoapBodyUse](#ROBJ_method_soapbodyuse) method keyword or the [SoapBodyUse](#ROBJ_query_soapbodyuse) query keyword.

**Effect on Subclasses**

This keyword is not inherited.

**Default**

The default value is `literal`. (The SOAP standard v1.1 ([Chapter 5](https://www.w3.org/TR/SOAP/)) specifies that web methods should use SOAP encoding. However, most SOAP clients, including .NET, use literal style.)

**Relationship to WSDL**

The SoapBodyUse keyword specifies the value of the `use` attribute of the `<soap:body>` element within the `<binding>` section of the WSDL. For example, if SoapBodyUse is `literal`, the WSDL could look as follows:

```
...
<binding name="MyServiceNameSoap"
 ...
    <soap:binding ...
    <operation name="Add">
        <soap:operation ...>
        <input>
            <soap:body use="literal"/>
        </input>
        <output>
            <soap:body use="literal"/>
        </output>
    </operation>
</binding>
...
```

In contrast, if SoapBodyUse is `encoded`, the WSDL could instead be as follows:

```
...
<binding name="MyServiceNameSoap" ...
    <soap:binding ...
    <operation name="Add">
        <soap:operation .../>
        <input>
            <soap:body use="encoded" namespace="http://www.mynamespace.org"
                       encodingStyle="http://schemas.xmlsoap.org/soap/encoding/"/>
        </input>
        <output>
            <soap:body use="encoded" namespace="http://www.mynamespace.org"
                       encodingStyle="http://schemas.xmlsoap.org/soap/encoding/"/>
        </output>
    </operation>
</binding>
...
```

For SOAP 1.2, the `encodingStyle` attribute is as follows instead:

```
encodingStyle="http://www.w3.org/2003/05/soap-encoding"
```

The SoapBodyUse keyword also determines the contents of a `<part>` element of a `<message>` element for each web method:

- If SoapBodyUse is `literal`, each `<part>` element includes an `element` attribute. For example:

  ```
  <part name="parameters" element="s0:Add"/>
  ```

  For another example:

  ```
  <part name="b" element="s0:b"/>
  ```

- If SoapBodyUse is `encoded`, each `<part>` element includes a `type` attribute rather than an `element` attribute. For example:

  ```
  <part name="a" type="s0:ComplexNumber"/>
  ```

Note that SoapBodyUse also controls the default values for the *ELEMENTQUALIFIED* and *XMLELEMENT* parameters, which also affect the WSDL.

**Effect on SOAP Messages**

For a web method that uses a document-style message, the web service sends a response message like the following:

```
<?xml version="1.0" encoding="UTF-8" ?>
<SOAP-ENV:Envelope xmlns:SOAP-ENV='http://schemas.xmlsoap.org/soap/envelope/'
                   xmlns:xsi='http://www.w3.org/2001/XMLSchema-instance'
                   xmlns:s='http://www.w3.org/2001/XMLSchema'>
   <SOAP-ENV:Body>
      <AddResponse ...>
...
```

In contrast, for a web service that uses an encoded-style message, the response message would be as follows:

```
<?xml version="1.0" encoding="UTF-8" ?>
<SOAP-ENV:Envelope xmlns:SOAP-ENV='http://schemas.xmlsoap.org/soap/envelope/'
                   xmlns:xsi='http://www.w3.org/2001/XMLSchema-instance'
                   xmlns:s='http://www.w3.org/2001/XMLSchema'
                   xmlns:SOAP-ENC='http://schemas.xmlsoap.org/soap/encoding/'
                   xmlns:tns='http://www.mynamespace.org'
                   xmlns:types='http://www.mynamespace.org'>
   <SOAP-ENV:Body SOAP-ENV:encodingStyle='http://schemas.xmlsoap.org/soap/encoding/'>
      <types:AddResponse>
...
```

***Effect on Default for Parameters of the Web Service or Web Client***

The default value for the *ELEMENTQUALIFIED* parameter depends on the [SoapBodyUse](#ROBJ_method_soapbodyuse) keyword:

| Value of<br>SoapBodyUse | Default for ELEMENTQUALIFIED | Notes |
| --- | --- | --- |
| literal | 1 | elementFormDefault="qualified" |
| encoded | 0 | elementFormDefault="unqualified" |

The default value for the *XMLELEMENT* parameter also depends on the [SoapBodyUse](#ROBJ_method_soapbodyuse) keyword:

| Value of<br>SoapBodyUse | Default for XMLELEMENT | Notes |
| --- | --- | --- |
| literal | 1 | Message parts have the element attribute |
| encoded | 0 | Message parts have the type attribute |

For details on the *ELEMENTQUALIFIED* and *XMLELEMENT* parameters, see [Projecting Objects to XML](GXMLPROJ.md).

**Use with %XML.DataSet**

For objects of type `%XML.DataSet`, not all permutations of the [SoapBindingStyle](#ROBJ_class_soapbindingstyle) and SoapBodyUse keywords are permitted. See the entry for the [SoapBindingStyle](#ROBJ_class_soapbindingstyle) class keyword.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Creating Web Services and Web Clients](GSOAP.md)

<a id="ROBJ_class_sqlcategory"></a>

### SqlCategory (Class Keyword)

Specifies the type to use for calculations in SQL. Applies only to data type classes.

**Usage**

To specify the type to use for calculations in SQL, use the following syntax:

```
Class MyApp.MyString [ ClassType = DataType, SQLCategory = STRING ]  {
 //class members
}
```

Where *sqlcategory* is one of the following:

- `DATE`
- `DOUBLE`
- `FMDATE`
- `FMTIMESTAMP`
- `INTEGER`
- `MVDATE`
- `NAME`
- `NUMERIC`
- `STRING` (default)
- `TIME`
- `TIMESTAMP`

**Details**

This keyword specifies the type to use for this class in SQL calculations.

Every data type class must specify an SQL category.

When creating a new data type class, use the SQL category value that most closely matches the data type you are creating, or, better still, subclass an existing data type class and inherit its SQL category.

**Effect on Subclasses**

This keyword is inherited from the [primary superclass](GOBJ.md#GOBJ_classes_inheritance_primary_super). The subclass can override the value of the keyword.

**Default**

The default SQL category is `STRING`.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Data Type Classes](GOBJ.md#GOBJ_datatypes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_sqlrowidname"></a>

### SqlRowIdName (Class Keyword)

Overrides the default SQL field name for the ID column for this class. Applies only to persistent classes.

**Usage**

To override the default SQL field name for the ID column of this class, use the following syntax:

```
Class MyApp.MyClass [ SqlRowIdName = MyId ]  {
 //class members
}
```

Where *MyId* is an SQL identifier.

**Details**

This keyword overrides the default SQL field name used for the ID column.

When a persistent class is projected as an SQL table, the Object Identity value for each object is projected as an SQL column — the Row ID column. By default, the Row ID column is called `ID`. If the class has another field named `ID`, then `ID1` is used (and so on). The SqlRowIdName keyword lets you set the name of the Row ID column directly.

**Effect on Subclasses**

This keyword is inherited from the [primary superclass](GOBJ.md#GOBJ_classes_inheritance_primary_super). The subclass can override the value of the keyword.

**Default**

If you omit this keyword, the SQL field name for the ID column for this class is `ID`

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_sqlrowidprivate"></a>

### SqlRowIdPrivate (Class Keyword)

Specifies whether the ID column for this class is a hidden field when projected to ODBC and JDBC. Applies only to persistent classes.

**Usage**

To hide the ID column when projecting the table to ODBC and JDBC, use the following syntax:

```
Class MyApp.MyClass [ SqlRowIdPrivate ]  {
 //class members
}
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

If this keyword is true, the ID column is a hidden field when the table is projected to ODBC and JDBC.

When a persistent class is projected as an SQL table, the Object Identity value for each object is projected as an SQL column — the Row ID column. The SqlRowIdPrivate keyword lets you specify whether this Row ID column should be hidden from ODBC and JDBC-based queries. If the row ID column is hidden:

- It is not reported as a column by the various catalog queries
- It is not included in the `SELECT *` query.

An ODBC or JDBC client *can* select this column if the query explicitly lists the column within the SELECT clause. (Note that by definition, you cannot use a Row ID column in an UPDATE or INSERT statement because the value of the Row ID cannot be modified or directly set).

Typically you use this keyword for cases where you are dealing with legacy relational data and do not want the Row ID column to be seen by reporting tools.

**Effect on Subclasses**

This keyword is not inherited.

**Default**

If you omit this keyword, the ID column is visible normally when the table is projected to ODBC and JDBC.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_sqltablename"></a>

### SqlTableName (Class Keyword)

Specifies the name of the SQL table to which this class is projected. Applies only to persistent classes.

**Usage**

To override the default name of the SQL table to which this class is projected, use the following syntax:

```objectscript
Class MyApp.Person Extends %Persistent [ SqlTableName = DBTable ]  {
 //class members
}
```

Where *DBTable* is a valid SQL identifier.

Note that the schema or package name is still prepended to the name of the table specified **SqlTableName** In the example above, the table would be identified as `MyApp.DBTable`.

**Details**

This keyword specifies the name of the SQL table to which this class is projected. By default, the SQL table name is the same as the class name.

Typically you use this keyword when the class name is a SQL reserved word (not uncommon) or if you want the SQL table to contain characters not supported by class names (such as the _ character).

**Effect on Subclasses**

This keyword is not inherited.

**Default**

If you omit this keyword, the class name is used as the SQL table name.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_storagestrategy"></a>

### StorageStrategy (Class Keyword)

Specifies which storage definition controls persistence for this class. Applies only to persistent and serial classes.

**Usage**

To specify which storage definition the class uses, use syntax like the following:

```objectscript
Class MyApp.MyClass Extends %Persistent [ StorageStrategy = MyStorage ] {
 //class members
}
```

Where *MyStorage* is the name of a storage definition in this class.

**Details**

This keyword specifies which storage definition is used to define the storage structure used by this class.

Typically you do not worry about this keyword or about storage structures; the class compiler will automatically define a storage structure named Default and maintain it (add new fields as appropriate) for you. It is possible to create more than one storage definition for a class. In this case, this keyword is used to specify which storage definition the class compiler should use.

**Effect on Subclasses**

This keyword is inherited from the [primary superclass](GOBJ.md#GOBJ_classes_inheritance_primary_super). The subclass can override the value of the keyword.

**Default**

If you omit this keyword, the persistence for this class is defined by the default storage definition, named `Default`.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_system"></a>

### System (Class Keyword)

Influences the compilation order for this class.

**Usage**

To influence the compilation order for a class, use syntax like the following:

```objectscript
Class MyApp.Person Extends %Persistent [ System = n ]  {
 //class members
}
```

Where *n* is an integer ranging from 0 to 4, where classes with the lower positive values are compiled before classes with higher positive values. Classes with values of 0 (zero) are compiled last.

**Details**

This keyword establishes groups of classes, each associated with a different value and priority, where the full class compilation process occurs for each priority level before moving on to the subsequent priority level. From highest priority to lowest priority, the levels are:

- 1
- 2
- 3
- 4
- 0 (the default)

Class compilation has two steps:

1. Resolving the globals.
2. Compiling the routines.

All classes with the same value of the System keyword have their globals resolved before routine compilation. With classes of varying levels, those of higher priority have both resolved globals and compiled routines before those of lower priority have their globals resolved.

The [CompileAfter](#ROBJ_class_compileafter) and [DependsOn](#ROBJ_class_dependson) keywords work within the classes with a common System value to determine the order of global resolution. Once all classes with a common System value have had their globals resolved, then routine compilation proceeds for all of them.

Hence, if class B needs to run a method of class A in class B’s method generator (that is, during compilation of B), then A must have a higher priority than B. This means that the value for A’s System keyword must be a non-zero integer that is lower than the value for B. To obtain this behavior, CompileAfter or DependsOn do not work.

**Effect on Subclasses**

This keyword is not inherited.

**Default**

The default value is 0 (zero).

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_class_viewquery"></a>

### ViewQuery (Class Keyword)

Specifies the SQL query for this class. Applies only to view definition classes.

**Usage**

To specify the SQL query for this class, use the following syntax:

```
ViewQuery = { statement }
```

Where *statement* is an SQL SELECT statement, enclosed in curly braces.

**Details**

When you define an SQL view (using the DDL [CREATE VIEW](RSQL.md#RSQL_createview) statement or using the Management Portal), the system automatically creates a class definition to hold the view definition. For this class definition, [ClassType](#ROBJ_class_classtype) is `view`, and ViewQuery equals the SQL statement on which the view is based.

This mechanism is internal; users are not expected to create view classes nor to modify the ViewQuery keyword. Instead, use the normal mechanisms (DDL or the Management Portal) for managing views.

This keyword is ignored for all non-view classes.

**Default**

The default value is an empty string.

**See Also**

- [Class Definitions](#ROBJ_classdef_class)
- [Defining Classes](GOBJ.md#GOBJ_classes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_foreignkey"></a>

## Foreign Key Syntax and Keywords

This reference describes the syntax and keywords that apply to a foreign key.

<a id="ROBJ_foreignkey_syntax"></a>

### Syntax of Foreign Keys in Class Definitions

Describes the structure of a foreign key definition.

**Introduction**

A foreign key defines a referential integrity constraint. When a table containing a foreign key constraint is modified, the foreign key constraints are checked.

You can add foreign key definitions to persistent classes. They are not meaningful in other kinds of classes.

Note that you can also enforce reference integrity by defining relationship properties that connect the classes.

**Details**

A foreign key definition has the following structure:

```
/// description
ForeignKey name(key_props) References referenced_class(ref_index) [ keyword_list ];
```

Where:

- *description* (optional) is intended for display in the Class Reference. The description is blank by default. See [Creating Class Documentation](GOBJ.md#GOBJ_classdoc).
- *name* (required) is the name of the foreign key. This must be a [valid class member name](RCOS.md#RCOS_appx_identifiers_class_members), and must not conflict with any other class member names.
- *key_props* (required) specifies the property or properties that are constrained by this foreign key. Specifically this property or properties must match the referenced value in the foreign table.

  This is a comma-separated list of property names.

  These properties must be in the same class that defines the foreign key.

- *referenced_class* (required) specifies the foreign table (that is, the class to which the foreign key points).
- *ref_index* (optional) specifies the unique index name within *referenced_class*.

  If you omit *ref_index*, then the system uses the IDKEY index in *referenced_class*.

- *keyword_list* (optional) is a comma-separated list of keywords that further define the foreign key.

  See [Foreign Key Syntax and Keywords](#ROBJ_foreignkey) for a complete keyword list.

  If this list is omitted, also omit the square brackets.

**Example**

```
ForeignKey EmpKey(EmpId) References MyApp.Employee(EmpIDX) [ OnDelete = cascade ];
```

In this example, `EmpIDX` is the unique index name in the class `MyApp.Employee`.

**See Also**

- [Using Foreign Keys](GSQL.md#GSQL_foreignkeys)
- [Class Limits](RCOS.md#RCOS_appx_limits_classmem)

<a id="ROBJ_foreignkey_internal"></a>

### Internal (Foreign Key Keyword)

Specifies whether this [foreign key](#ROBJ_foreignkey_syntax) definition is internal (not displayed in the class documentation).

**Usage**

To mark this foreign key definition as internal, use the following syntax:

```
ForeignKey keyname(key_props) References pkg.class(ref_index) [ Internal ];
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

*Internal* class members are not displayed in the class documentation. This keyword is useful if you want users to see a class but not see all its members.

**Default**

If you omit this keyword, this foreign key definition is displayed in the class documentation.

**See Also**

- [Using Foreign Keys](GSQL.md#GSQL_foreignkeys)
- [Defining a Foreign Key](GSQL.md#GSQL_foreignkeys_defining)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_foreignkey_nocheck"></a>

### NoCheck (Foreign Key Keyword)

Specifies whether InterSystems IRIS should check this [foreign key](#ROBJ_foreignkey_syntax) constraint.

**Usage**

To prevent InterSystems IRIS from checking the constraint defined by this foreign key, use the following syntax:

```
ForeignKey keyname(key_props) References pkg.class(ref_index) [ NoCheck ];
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

The NoCheck keyword suppresses the checking of the foreign key constraint (in other words, it specifies that the foreign key constraint never be checked).

**Default**

If you omit this keyword, InterSystems IRIS does check the foreign key constraint.

**See Also**

- [Using Foreign Keys](GSQL.md#GSQL_foreignkeys)
- [Defining a Foreign Key](GSQL.md#GSQL_foreignkeys_defining)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_foreignkey_ondelete"></a>

### OnDelete (Foreign Key Keyword)

Specifies the action that this [foreign key](#ROBJ_foreignkey_syntax) should cause in the current table when a record deleted in the foreign table is referenced by a record in the current table.

**Usage**

To specify what happens in the current table when a referenced record is deleted in the foreign table, use the following syntax:

```
ForeignKey keyname(key_props) References pkg.class(ref_index) [ OnDelete = ondelete ];
```

Where *ondelete* is one of the following:

- `noaction` (default) — When an attempt is made to delete a referenced record in the foreign table, the attempt fails.
- `cascade` — When a referenced record is deleted in the foreign table, the referencing record in this table is also deleted.
- `setdefault` — When a referenced record is deleted in the foreign table, the reference to the foreign table in the referencing record is set to its default value.
- `setnull` — When a referenced record is deleted in the foreign table, the reference to the foreign table in the referencing record is set to null.

**Description**

When a row is deleted in the foreign table, all referencing tables with a foreign key constraint on the foreign table are checked to see if any row references the row being deleted. If any such references are found, the OnDelete action takes effect.

**Default**

The default is `noaction`.

**See Also**

- [Using Foreign Keys](GSQL.md#GSQL_foreignkeys)
- [Defining a Foreign Key](GSQL.md#GSQL_foreignkeys_defining)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Defining a Foreign Key](RSQL.md#RSQL_createtable_desc_fkey) in the *InterSystems SQL Reference*

<a id="ROBJ_foreignkey_onupdate"></a>

### OnUpdate (Foreign Key Keyword)

Specifies the action that this [foreign key](#ROBJ_foreignkey_syntax) should cause in the current table when the key value of a record in the foreign table is updated and that record is referenced by a record in the current table.

**Usage**

To specify what happens in the current table when the key value of a referenced record is updated in the foreign table, use the following syntax:

```
ForeignKey keyname(key_props) References pkg.class(ref_index) [ OnUpdate = onupdate ];
```

Where *onupdate* is one of the following:

- `noaction` (default) — When an attempt is made to update the key value of a referenced record in the foreign table, the attempt fails.
- `cascade` — When the key value of a referenced record is updated in the foreign table, the reference to the foreign table in the referencing record is also updated.
- `setdefault` — When the key value of a referenced record is updated in the foreign table, the reference to the foreign table in the referencing record is set to its default value.
- `setnull` — When the key value of a referenced record is updated in the foreign table, the reference to the foreign table in the referencing record is set to null.

**Details**

When the key value of a row in the foreign table is updated, all referencing tables with a foreign key constraint on the foreign table are checked to see if any row references the row being updated. If any such references are found, the OnUpdate action takes effect.

**Default**

The default is `noaction`.

**See Also**

- [Using Foreign Keys](GSQL.md#GSQL_foreignkeys)
- [Defining a Foreign Key](GSQL.md#GSQL_foreignkeys_defining)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Defining a Foreign Key](RSQL.md#RSQL_createtable_desc_fkey) in the *InterSystems SQL Reference*

<a id="ROBJ_foreignkey_sqlname"></a>

### SqlName (Foreign Key Keyword)

Specifies an SQL alias for the [foreign key](#ROBJ_foreignkey_syntax).

**Usage**

To override the default SQL name for this foreign key, use the following syntax:

```
ForeignKey keyname(key_props) References pkg.class(ref_index) [ SqlName = alternate_name ];
```

Where *alternate_name* is an SQL identifier.

**Details**

This keyword lets you define an alternate name for this foreign key when referred to via SQL.

**Default**

If you omit this keyword, the SQL name for the foreign key is *keyname* as specified in the foreign key definition.

**See Also**

- [Using Foreign Keys](GSQL.md#GSQL_foreignkeys)
- [Defining a Foreign Key](GSQL.md#GSQL_foreignkeys_defining)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_index"></a>

## Index Syntax and Keywords

This reference describes the syntax and keywords that apply to an index, which you can define in persistent classes.

<a id="ROBJ_index_syntax"></a>

### Syntax of Indexes in Class Definitions

Describes the structure of an index definition.

**Introduction**

An index is a structure maintained by a persistent class that is intended to be used to optimize queries and other functions. These indexes are automatically maintained whenever INSERT, UPDATE, or DELETE SQL-based operations are carried out against the database; likewise for object-based actions. The SQL Query Processor makes use of available indexes when preparing and executing SQL queries.

You can add index definitions to persistent classes. They are not meaningful in other kinds of classes.

**Details**

An index definition has the following structure:

```
/// description
Index name On property_expression_list [ keyword_list ];
```

Where:

- *description* (optional) is intended for display in the Class Reference. The description is blank by default. See [Creating Class Documentation](GOBJ.md#GOBJ_classdoc).
- *name* (required) is the name of the index. The name must follow property naming conventions and be unique within this class or table.

  This name is used for database administrative purposes (reporting, index building, dropping indexes, and so on). For information on property naming conventions, see [Class Members](RCOS.md#RCOS_appx_identifiers_class_members). For information on the relationship between an index name in a class definition and the corresponding SQL index name, see [CREATE INDEX](RSQL.md#RSQL_createindex).

> [!TIP]
> It is useful to follow a naming convention so that indexes can be easily distinguished from properties. For example, you could include `IDX` at the end of all index names.

- *property_expression_list* (required) specifies the property or properties on which the index is based and may also include a collation specification for each property. This option is either a single property expression or a comma-separated list of property expressions, enclosed in parentheses.

  A given property expression consists of:

  - The name of the property to be indexed.
  - An optional `(ELEMENTS)` or `(KEYS)` expression, which provides a means of indexing on collection subvalues.
  - An optional collation expression.

For more details, see [Define and Build Indexes](GSOD.md#GSOD_indexes).

- *keyword_list* (optional) is a comma-separated list of keywords that further define the index.

  See [Index Syntax and Keywords](#ROBJ_index) for a complete keyword list.

  If this list is omitted, also omit the square brackets.

For example, the following class definition defines two properties and an index based on each of them:

```objectscript
Class MyApp.Student Extends %Persistent
{
Property Name As %String;
Property GPA As %Double;
Index NameIDX On Name;
Index GPAIDX On GPA;
}
```

**See Also**

- [Define and Build Indexes](GSOD.md#GSOD_indexes)
- [Class Limits](RCOS.md#RCOS_appx_limits_classmem)

<a id="ROBJ_index_abstract"></a>

### Abstract (Index Keyword)

Specifies that an [index](#ROBJ_index_syntax) is abstract.

**Usage**

To specify that an index is abstract, use the following syntax:

```
Index name [ Abstract ];
```

Where *name* is the name of the index. It is useful to follow a naming convention so that indexes can be easily distinguished from properties. For example, you could include `IDX` at the end of all index names.

> [!NOTE]
> When you create a sharded table, an abstract shard key index is generated automatically and there is no need to define one.

**Details**

Abstract indexes are intended for use only with sharded tables. They contain no data and thus have no storage (no index global). A sharded table has exactly one abstract index, called the *shard key index*. The purpose of a shard key index is to serve as the key that determines the shard in which a row resides.

If an index is defined as abstract, the index is not accessible or usable via methods or via SQL. If you also try to mark this index as unique or try to use it within a primary key, those constraints are ignored.

You cannot define an IdKey index as abstract. If you attempt to do so, a class compilation error will result.

You can use this keyword on an existing index to make it abstract. This will not delete any existing data in the index.

**Default**

The default for the Abstract keyword is false.

**See Also**

- [Define and Build Indexes](GSOD.md#GSOD_indexes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_index_condition"></a>

### Condition (Index Keyword)

Defines a conditional [index](#ROBJ_index_syntax) and specifies the condition that must be met for a record to be included in the index.

**Usage**

This keyword is for migrating existing applications to InterSystems SQL and is not for use in new applications.

**See Also**

- [Define and Build Indexes](GSOD.md#GSOD_indexes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_index_coshardwith"></a>

### CoshardWith (Index Keyword)

Adds an [index](#ROBJ_index_syntax) that specifies the name of the class with which this class is cosharded.

**Usage**

Until sharded classes are fully implemented, InterSystems recommends creating sharded tables from SQL, not from the object side. However, if you look at a class generated by creating a sharded table, you may see code such as the following:

```
/// ShardKey index for Sharded table, auto-generated by DDL CREATE TABLE statement
Index ShardKey On DeptNum [ Abstract, CoshardWith = User.Department, ShardKey, SqlName = %ShardKey ];
```

In this example, the current class is cosharded with the `User.Department` class.

**See Also**

- [Horizontally Scaling InterSystems IRIS for Data Volume with Sharding](GSCALE.md#GSCALE_sharding)
- [Define and Build Indexes](GSOD.md#GSOD_indexes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_index_data"></a>

### Data (Index Keyword)

Specifies a list of properties whose values are to be stored within this [index](#ROBJ_index_syntax).

**Usage**

To store values of properties within an index, use the following syntax:

```
Index name On property_expression_list [ Data = stored_property_list ];
```

Where:

- *name* is the name of the index. It is useful to follow a naming convention so that indexes can be easily distinguished from properties. For example, you could include `IDX` at the end of all index names.
- *stored_property_list* is either a single property name or a comma-separated list of properties, enclosed in parentheses.

**Details**

This keyword specifies a list of properties whose values are to be stored within this index.

You cannot use this keyword with a bitmap index.

Refer to the documentation on [indexes](GSOD.md#GSOD_indexes) for more details.

**Default**

If you omit this keyword, values of properties are not stored within the index.

**Example**

```
Index NameIDX On Name [ Data = Name ];
Index ZipIDX On ZipCode [ Data = (City,State) ];
```

**See Also**

- [Define and Build Indexes](GSOD.md#GSOD_indexes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_index_deferred"></a>

### Deferred (Index Keyword)

Defines an [index](#ROBJ_index_syntax) for which filing is [deferred](AGSOO_table_deferred.md).

**Usage**

To specify that filing should be deferred for an index, use the following syntax:

```
Index name On property_expression_list [ Deferred ];
```

Where *name* is the name of the index. It is useful to follow a naming convention so that indexes can be easily distinguished from properties. For example, you could include `IDX` at the end of all index names.

**Details**

An index which specifies the `Deferred` keyword [is not updated automatically](GSQL.md#GSQL_modify_deferred) when a new record is inserted or updated, but is instead flagged as requiring additional work at a later time, during a future backfilling operation. To execute this operation, call the `%BuildDeferred()` method or issue the [**BUILD DEFERRED**](RSQL.md#RSQL_builddeferred) command.

To have InterSystems IRIS perform backfilling automatically, set the `DEFERREDBACKFILLINTERVAL` parameter for the class, specifying the period (in seconds) at which you would like InterSystems IRIS to queue a recurring backfilling operation. The default value (`0`) disables automatic backfilling.

> [!IMPORTANT]
> Take care when you are deciding whether to use a deferred index: while the use of a deferred index may improve the performance of your application by enabling you to postpone time-consuming insertion operations to a less critical time, it introduces the risk that queries may use stale index data.

**Default**

The default for the Deferred keyword is false.

**Requirements**

In order to declare a deferred index, the associated table must have a bitmap-compatible ID. The index must also meet the following conditions:

- It cannot specify [IdKey](#ROBJ_index_idkey)=1, [PrimaryKey](#ROBJ_index_primarykey)=1, or [Unique](#ROBJ_index_unique)=1, as those keywords imply integrity rules that cannot be deferred.
- It cannot be a bitslice, columnar, collatedkey, or key index (see [Type](#ROBJ_index_type)), or an [extent](#ROBJ_index_extent) index.
- It cannot be a functional index unless the index’s type class specifies SUPPORTSDEFERRED=1.

> [!NOTE]
> [HNSW indexes](GSQL.md#GSQL_vecsearch_index_hnsw) specify SUPPORTSDEFERRED=1, and therefore support deferred filing.

- It cannot be part of a temporary, sharded, or partitioned table.

If an index is based on a property that is marked as [Deferred](#ROBJ_property_deferred), the index must also be marked as deferred.

**See Also**

- [Deferred Filing](AGSOO_table_deferred.md)
- [Deferred (Property Keyword)](#ROBJ_property_deferred)
- [Define and Build Indexes](GSOD.md#GSOD_indexes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_index_extent"></a>

### Extent (Index Keyword)

Defines an extent [index](#ROBJ_index_syntax).

**Usage**

To specify that this is an extent index, use the following syntax:

```
Index name [ Extent ];
```

Where *name* is the name of the index. It is useful to follow a naming convention so that indexes can be easily distinguished from properties. For example, you could include `IDX` at the end of all index names.

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

> [!NOTE]
> If you are using bitmap indexes, then an extent index is automatically added and there is no need to define one.

**Details**

An extent index is used to keep track of which object instances belong to a subclass.

**Default**

The default for the Extent keyword is false.

**See Also**

- [Define and Build Indexes](GSOD.md#GSOD_indexes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_index_idkey"></a>

### IdKey (Index Keyword)

Specifies whether this [index](#ROBJ_index_syntax) defines the Object Identity values for the table.

**Usage**

To specify that the Object Identity values for this table should be formed from the property or properties on which this index is based, use the following syntax:

```
Index name On property_expression_list [ IdKey ];
```

Where:

- *name* is the name of the index. It is useful to follow a naming convention so that indexes can be easily distinguished from properties. For example, you could include `IDX` at the end of all index names.
- *property_expression_list* is either a single property name or a comma-separated list of properties, enclosed in parentheses.

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

This keyword specifies that the property or properties on which this index is based will be used to form the Object Identity value for this object.

Note that creating a custom IdKey index impacts how data is physically stored and may limit the availability of other index options. See [RowID Field](GSQL.md#GSQL_tables_idfield) an[d Master Map](GSOD.md#GSOD_indexes_mastermap).

> [!IMPORTANT]
> There must not be a sequential pair of vertical bars (`||`) within the values of any property used by an IDKEY index, unless that property is a valid reference to an instance of a persistent class. This restriction is imposed by the way in which the InterSystems SQL mechanism works. The use of `||` in IDKey properties can result in unpredictable behavior.

The Object Identity value is used to uniquely locate persistent object instances. Once an object using IdKey has been saved, you cannot modify the values of any of the properties that make up the IdKey.

An IdKey index also behaves like a [unique](#ROBJ_index_unique) index. That is, for the property (or the combination of properties) that you use in this index, InterSystems IRIS enforces uniqueness. It is permitted, but redundant, to specify the Unique keyword as true in this index definition.

For an IdKey index, InterSystems IRIS generates methods that you can use to open objects, check existence of objects, and delete objects; see [Open, Exists, and Delete Methods](GSOD.md#GSOD_indexes_openexistsdelete).

**Default**

The default for the IdKey keyword is false.

**See Also**

- [Define and Build Indexes](GSOD.md#GSOD_indexes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Open, Exists, and Delete Methods](GSOD.md#GSOD_indexes_openexistsdelete)

<a id="ROBJ_index_internal"></a>

### Internal (Index Keyword)

Specifies whether this [index](#ROBJ_index_syntax) definition is internal (not displayed in the class documentation).

**Usage**

To specify that this index definition is internal, use the following syntax:

```
Index name On property_expression_list [ Internal ];
```

Where:

- *name* is the name of the index. It is useful to follow a naming convention so that indexes can be easily distinguished from properties. For example, you could include `IDX` at the end of all index names.
- *property_expression_list* is either a single property name or a comma-separated list of properties, enclosed in parentheses.

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

*Internal* class members are not displayed in the class documentation. This keyword is useful if you want users to see a class but not see all its members.

**Default**

If you omit this keyword, this index is displayed in the class documentation.

**See Also**

- [Define and Build Indexes](GSOD.md#GSOD_indexes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_index_primarykey"></a>

### PrimaryKey (Index Keyword)

Specifies whether this [index](#ROBJ_index_syntax) defines the primary key for the table.

**Usage**

To specify that the primary key for this table is formed by the properties on which this index is based, use the following syntax:

```
Index name On property_expression_list [ PrimaryKey ];
```

Where:

- *name* is the name of the index. It is useful to follow a naming convention so that indexes can be easily distinguished from properties. For example, you could include `IDX` at the end of all index names.
- *property_expression_list* is either a single property name or a comma-separated list of properties, enclosed in parentheses.

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

This keyword specifies that this index should be reported, via SQL, as being the *primary key* for this class (table).

A PrimaryKey index also behaves like a [unique](#ROBJ_index_unique) index. That is, for the property (or the combination of properties) that you use in this index, InterSystems IRIS enforces uniqueness. It is permitted, but redundant, to specify the Unique keyword as true in this index definition.

For a primary key index, InterSystems IRIS generates methods that you can use to open objects, check existence of objects, and delete objects; see [Open, Exists, and Delete Methods](GSOD.md#GSOD_indexes_openexistsdelete).

**Example**

```objectscript
Index EmpIDX On EmployeeID [ PrimaryKey] ;
```

**Default**

If you omit this keyword, the primary key for this table is *not* formed by the properties on which this index is based.

**See Also**

- [Define and Build Indexes](GSOD.md#GSOD_indexes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Open, Exists, and Delete Methods](GSOD.md#GSOD_indexes_openexistsdelete)

<a id="ROBJ_index_shardkey"></a>

### ShardKey (Index Keyword)

Defines an [index](#ROBJ_index_syntax) that specifies the shard key for this class.

**Usage**

Until sharded classes are fully implemented, InterSystems recommends creating sharded tables from SQL, not from the object side. However, if you look at a class generated by creating a sharded table, you may see code such as the following:

```
/// ShardKey index for Sharded table, auto-generated by DDL CREATE TABLE statement
Index ShardKey On DeptNum [ Abstract, CoshardWith = User.Department, ShardKey, SqlName = %ShardKey ];
```

In this example, the `DeptNum` property is the shard key of the current class.

**See Also**

- [Horizontally Scaling InterSystems IRIS for Data Volume with Sharding](GSCALE.md#GSCALE_sharding)
- [Define and Build Indexes](GSOD.md#GSOD_indexes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_index_sqlname"></a>

### SqlName (Index Keyword)

Specifies an SQL alias for the [index](#ROBJ_index_syntax).

**Usage**

To override the default name for this index when referred to via SQL, use the following syntax:

```
Index name On property_expression_list [ SqlName = sqlindexname];
```

Where:

- *name* is the name of the index. It is useful to follow a naming convention so that indexes can be easily distinguished from properties. For example, you could include `IDX` at the end of all index names.
- *property_expression_list* is either a single property name or a comma-separated list of properties, enclosed in parentheses.
- *sqlindexname* is an [SQL identifier](GSQL.md#GSQL_identifiers).

**Details**

This keyword lets you define an alternate name for this index when referred to via SQL.

**Default**

If you omit this keyword, the SQL name of the index is *indexname* as given in the index definition.

**See Also**

- [Define and Build Indexes](GSOD.md#GSOD_indexes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_index_type"></a>

### Type (Index Keyword)

Specifies the type of [index](#ROBJ_index_syntax).

**Usage**

To specify the type of the index, use the following syntax:

```
Index name On property_expression_list [ Type = indextype ];
```

Where:

- *name* is the name of the index. It is useful to follow a naming convention so that indexes can be easily distinguished from properties. For example, you could include `IDX` at the end of all index names.
- *property_expression_list* is either a single property name or a comma-separated list of properties, enclosed in parentheses.
- *indextype* is one of the following:
  - `bitmap` — a bitmap index
  - `bitslice` — a bitslice index
  - `collatedkey` — an index on the given property, using the collation of that property
  - `columnar` — a columnar index
  - `index` — a standard index (default)
  - `key` — deprecated

**Details**

This keyword specifies the type of the index, specifically whether the index is implemented as standard index or one of several special indexes.

A bitmap index cannot be marked as [unique](#ROBJ_index_unique).

**Default**

If you omit this keyword, the index is a standard index.

**See Also**

- [Define and Build Indexes](GSOD.md#GSOD_indexes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_index_unique"></a>

### Unique (Index Keyword)

Specifies whether the [index](#ROBJ_index_syntax) should enforce uniqueness.

**Usage**

To specify that InterSystems IRIS should enforce uniqueness for the properties on which this index is based, use the following syntax:

```
Index name On property_expression_list [ Unique ];
```

Where:

- *name* is the name of the index. It is useful to follow a naming convention so that indexes can be easily distinguished from properties. For example, you could include `IDX` at the end of all index names.
- *property_expression_list* is either a single property name or a comma-separated list of properties, enclosed in parentheses.

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

The Unique keyword, if present, indicates that this is a *unique* index.

The property (or properties) indexed by a unique index are constrained to have unique values (that is, no two instances can have the same collated value) within the extent (set of all objects) of the class (table) that defines the index.

A unique index cannot also be a [bitmap](#ROBJ_index_type) index.

For a unique index, InterSystems IRIS generates methods that you can use to open objects, check existence of objects, and delete objects; see [Open, Exists, and Delete Methods](GSOD.md#GSOD_indexes_openexistsdelete).

**Example**

```objectscript
Index SSNIdx On SSN [ Unique ] ;
```

**Default**

If you omit this keyword, InterSystems IRIS does *not* enforce uniqueness for the properties on which this index is based.

**See Also**

- [Define and Build Indexes](GSOD.md#GSOD_indexes)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Open, Exists, and Delete Methods](GSOD.md#GSOD_indexes_openexistsdelete)

<a id="ROBJ_method"></a>

## Method Syntax and Keywords

This reference describes the syntax and keywords that apply to a method.

<a id="ROBJ_method_syntax"></a>

### Syntax of Methods in Class Definitions

Describes the structure of a method definition.

**Introduction**

In most cases, a method definition defines the runtime behavior of the method. InterSystems IRIS supports also method generators, which are a special kind of method that generate the code that is used at runtime.

**Details**

A method definition has the following structure:

```objectscript
/// description
Method name(formal_spec) As returnclass [ keyword_list ]
{ implementation }
```

Or (for a class method):

```objectscript
/// description
ClassMethod name(formal_spec) As returnclass [ keyword_list ]
{ implementation }
```

Or (for a client method):

```
/// description
ClientMethod name(formal_spec) As returnclass [ keyword_list ]
{ implementation }
```

Where:

- *description* (optional) is intended for display in the Class Reference. The description is blank by default. See [Creating Class Documentation](GOBJ.md#GOBJ_classdoc).
- *name* (required) is the name of the method. This must be a [valid class member name](RCOS.md#RCOS_appx_identifiers_class_members), and must not conflict with any other class member names.
- *formal_spec* (optional) specifies the list of arguments that are passed to or from the method.

  For details on possible forms of this list, see [Invoking Code and Passing Arguments](GCOS.md#GCOS_invoking).

- *returnclass* (optional) specifies the type of value returned by this method, if any. If you omit *returnclass*, also omit the word `As`
- *keyword_list* (optional) is a comma-separated list of keywords that further define the method.

  See [Method Syntax and Keywords](#ROBJ_method_syntax) for a complete keyword list.

  If this list is omitted, also omit the square brackets.

- *implementation* (optional) is zero or more lines of code that define what the method does.

  To specify the programming language used, use the class-level [Language](#ROBJ_class_language) or method-level [Language](#ROBJ_method_language) keyword.

**Parameter Values**

For *formal_spec* and *returnclass*, you can specify optional parameter values after the class names. If the method is used as an [SQL stored procedure](#ROBJ_method_sqlproc), then these parameter values are used to provide additional information to an ODBC or JDBC client. These parameters are ignored in all other cases. For example:

```objectscript
ClassMethod MyProc(data As %String(MAXLEN = 85)) As %Integer [ SQLProc ]
{
  Quit 22
}
```

For another example:

```objectscript
ClassMethod GetName() As %String(MAXLEN=222) [ SQLProc ]
{
  Quit "Mo"
}
```

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Class Limits](RCOS.md#RCOS_appx_limits_classmem)

<a id="ROBJ_method_abstract"></a>

### Abstract (Method Keyword)

Specifies whether this is an *abstract* [method](#ROBJ_method_syntax).

**Usage**

To specify that this method is abstract, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ Abstract ] {    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

An *abstract* method has no implementation and has no executable code generated for it. Abstract methods exist solely for the purpose of defining a method signature (or interface) that can be overridden and implemented within one or more subclasses. Some examples of abstract methods are the various callback methods defined, but not implemented by, in the InterSystems IRIS class library.

**Default**

If you omit this keyword, the method is not abstract.

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_clientname"></a>

### ClientName (Method Keyword)

Overrides the default name for the [method](#ROBJ_method_syntax) in client projections.

**Usage**

To override the default name for this method when the class is projected to a client language, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ ClientName = clientname ]
{    //implementation }
```

Where *clientname* is the name to use in the client language.

**Details**

This keyword lets you define an alternate name for a method when it is projected to a client language. This is especially useful if the method name contains characters that are not allowed in the client language.

**Default**

If you omit this keyword, the method name is used as the client name.

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_codemode"></a>

### CodeMode (Method Keyword)

Specifies how this [method](#ROBJ_method_syntax) is implemented.

**Usage**

To specify how the method is implemented, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ CodeMode=codemode ]
{    //implementation }
```

Where *codemode* is one of the following:

- `call` — this method is an alias for a routine call (used for wrapping legacy code).
- `code` (default) — this method is implemented as lines of code.
- `expression` — this method is implemented as an expression.
- `objectgenerator` — this method is a method generator.

> [!NOTE]
> There is an older value for this keyword (`generator`), which indicates that the older, non-object-based method generator should be used. This is only present for compatibility with older versions. Newer applications should use `objectgenerator`.

**Details**

This keyword specifies how a given method is implemented.

Typically, a method is implemented using one or more lines of code. This is indicated by the default CodeMode value of `code`. In this case, the method implementation is one or more lines of code.

Certain simple methods can be implemented as [expression methods](GOBJ.md#GOBJ_methods_expressionmethods). In this case, the method implementation is a simple expression (with no **Quit** or **Return** statement).

A [call method](GOBJ.md#GOBJ_methods_callmethods) is a wrapper for a routine. In this case, the method implementation is the name of a routine and tag name.

[Method generators](GOBJ.md#GOBJ_generators) are programs, invoked by the class compiler when a class is compiled, that generate the actual implementation for the given method. In this case, the method implementation is the code for the method generator.

**Default**

The default value for the CodeMode keyword is `code`. In the default case, you can omit the CodeMode keyword entirely. For example:

```objectscript
Method name(formal_spec) As returnclass
{    //implementation }
```

**Examples**

```objectscript
/// An expression method
Method Double(val As %Integer) As %Integer [ CodeMode = expression ]
{
  val * 2
}
/// A Method generator
Method GetClassName() As %String [ CodeMode = objectgenerator ]
{
   Do %code.WriteLine(" Quit """ _ %class.Name _ """")
   Quit $$$OK
}
```

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_deprecated"></a>

### Deprecated (Method Keyword)

Specifies that this [method](#ROBJ_method_syntax) is deprecated. This keyword is ignored by the class compiler and merely provides a human-readable indicator that the method is deprecated.

**Usage**

To specify that this method is deprecated, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ Deprecated ]
{    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

<a id="ROBJ_method_externalprocname"></a>

### ExternalProcName (Method Keyword)

Specifies the name of this [method](#ROBJ_method_syntax) when it is used as a stored procedure in a foreign database. Applies only if the method is projected as a stored procedure.

**Usage**

To override the default name of the method when it is used as a stored procedure in a foreign database, use the following syntax:

```objectscript
ClassMethod name(formal_spec) As returnclass [ SqlProc, ExternalProcName = MyProcedure ]
{    //implementation }
```

Where *MyProcedure* is an unquoted string.

**Details**

This keyword lets you define the name to use for this method when it is used as a stored procedure in a foreign database.

**Default**

If you omit this keyword, the method name is used as the stored procedure name.

**See Also**

- [SqlProc](#ROBJ_method_sqlproc) keyword
- [Defining and Using Stored Procedures](GSQL.md#GSQL_procedures)
- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_final"></a>

### Final (Method Keyword)

Specifies whether this [method](#ROBJ_method_syntax) is final (cannot be overridden in subclasses).

**Usage**

To specify that a method is final, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ Final ]
{    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

A class member that is marked as *final* cannot be overridden in subclasses.

**Default**

If you omit this keyword, the method is not final.

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_forcegenerate"></a>

### ForceGenerate (Method Keyword)

Specifies whether the [method](#ROBJ_method_syntax) should be compiled in every subclass. Applies only if the method is a method generator.

**Usage**

To specify that the method (a method generator) should be compiled in every subclass, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ CodeMode = ObjectGenerator, ForceGenerate ]
{    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

In the case of a method generator method, specifies that the method should be compiled in every subclass. This keyword is useful when you need to ensure that each subclass has its version of the method. InterSystems IRIS does not recompile a method in a subclass if the generated code looks the same as the superclass generated code. This logic does not consider whether the include files are the same for both classes. If the method uses a macro that is defined in an include file and if the subclass uses a different include file, InterSystems IRIS would not recompile the method in the subclass. In such a scenario, specify ForceGenerate for the method generator.

**Default**

If you omit this keyword, the method is not compiled in every subclass.

**See Also**

- [CodeMode](#ROBJ_method_codemode) keyword
- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_generateafter"></a>

### GenerateAfter (Method Keyword)

Specifies when to generate this [method](#ROBJ_method_syntax). Applies only if the method is a method generator.

**Usage**

To specify that the generator for this method should be invoked after other methods are generated, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ CodeMode = ObjectGenerator, GenerateAfter = methodlist ]
{    //implementation }
```

Where *methodlist* is either a single method name or a comma-separated list of method names, enclosed in parentheses.

**Details**

In the case of a method generator method, specifies that the generator should be invoked after the listed methods are generated. This keyword is useful when you need to control the order in which your method generators are invoked.

**See Also**

- [CodeMode](#ROBJ_method_codemode) keyword
- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_internal"></a>

### Internal (Method Keyword)

Specifies whether this [method](#ROBJ_method_syntax) definition is internal (not displayed in the class documentation).

**Usage**

To specify that this method is internal, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ Internal ]
{    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

*Internal* class members are not displayed in the class documentation. This keyword is useful if you want users to see a class but not see all its members.

**Default**

If you omit this keyword, this method is displayed in the class documentation.

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_language"></a>

### Language (Method Keyword)

Specifies the language used to implement this [method](#ROBJ_method_syntax).

**Usage**

To specify the language used to implement the method, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ Language = language ]
{    //implementation }
```

Where *language* is one of the following:

- `objectscript` (the default) — ObjectScript
- `python` — Embedded Python
- `tsql` — Transact-SQL
- `ispl` — Informix Stored Procedure Language

**Details**

This keyword specifies the language used to implement this method.

The values `ispl` and `tsql` are only supported for class methods.

If you specify a value of `ispl`, the body of the method is limited to a single **CREATE PROCEDURE** statement.

**Default**

If you omit this keyword, the language specified by the class-level [Language](#ROBJ_class_language) keyword is used.

> [!NOTE]
> You cannot specify `Language = ispl` or `Language = python` at the class level; you can only use these values for methods.

> [!NOTE]
> Methods for sharded classes cannot be implemented using any language other than ObjectScript.

**Examples**

```objectscript
Class User.Person Extends %Persistent
{
```

```objectscript
Property Name As %String;
Property Gender As %String;
/// An ObjectScript instance method that writes the name and gender of a person
Method Write() [ Language = objectscript ]
{
   write !, ..Name, " is a ", ..Gender, !
}
/// An Embedded Python instance method that prints the name and gender of a person
Method Print() [ Language = python ]
{
   print('\n' + self.Name + ' is a ' + self.Gender)
}
/// A TSQL class method that inserts a row into the Person table
ClassMethod TSQLTest() [ Language = tsql ]
{
   INSERT INTO Person (Name, Gender) VALUES ('Manon', 'Female')
}
/// An ISPL class method that creates a stored procedure named IsplSp
ClassMethod ISPLTest() [ Language = ispl ]
{
   CREATE PROCEDURE IsplSp()
      INSERT INTO Person (Name, Gender) VALUES ('Nikolai', 'Male')
   END PROCEDURE
}
}
```

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_notinheritable"></a>

### NotInheritable (Method Keyword)

Specifies whether this [method](#ROBJ_method_syntax) can be inherited in subclasses.

**Usage**

To specify that this method cannot be inherited in subclasses, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ NotInheritable ]
{    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

This keyword specifies that this method cannot be inherited in subclasses.

> [!IMPORTANT]
> While having a member not be inheritable by its subclasses can be very useful in some cases, the keyword should be used rarely and judiciously, as it breaks the inheritance contract.

**Default**

If you omit this keyword, this method is inheritable.

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_placeafter"></a>

### PlaceAfter (Method Keyword)

Specifies the order of this [method](#ROBJ_method_syntax), relative to other methods, in the routine that is generated for the class.

**Usage**

To specify that the class compiler should place this method after the listed methods in the routine it creates for the class, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ PlaceAfter = methodlist ]
{    //implementation }
```

Where *methodlist* is either a single method name or a comma-separated list of method names, enclosed in parentheses.

**Details**

This keyword specifies that the class compiler should place this method after the listed methods in the routine it creates for the class. This keyword is for rare cases where you need to control the order in which the class compiler generates code for your method.

**Default**

If you omit this keyword, the class compiler uses its normal logic to determine the order of the methods in the routine that it generates.

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_private"></a>

### Private (Method Keyword)

Specifies whether this [method](#ROBJ_method_syntax) is private (can be invoked only by methods of this class or its subclasses).

**Usage**

To specify that the method is private, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ Private ]
{    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

Private class members can be used only by other members of the same class (or its subclasses). Note that other languages often use the word *protected* to describe this kind of visibility and use the word *private* to mean invisibility from subclasses.

This keyword is inherited but you can change its value in subclasses.

**Default**

If you omit this keyword, this method is not private.

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_procedureblock"></a>

### ProcedureBlock (Method Keyword)

Specifies whether this [method](#ROBJ_method_syntax) is a procedure block. Applies only if the method is written in ObjectScript.

**Usage**

The class definition specifies whether methods in the class are procedure blocks by default. To override that default, and specify that a given method is a procedure block, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ ProcedureBlock ]
{    //implementation }
```

Or (equivalently):

```objectscript
Method name(formal_spec) As returnclass [ ProcedureBlock=1 ]
{    //implementation }
```

Otherwise, to specify that a given method is not a procedure block, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ ProcedureBlock=0 ]
{    //implementation }
```

**Details**

This keyword specifies that an ObjectScript method is a procedure block.

Within ObjectScript, methods can be implemented as procedure blocks or not. Procedure blocks enforce variable scoping: methods cannot see variables defined by their caller. New applications use procedure blocks; non-procedure blocks exist for backwards compatibility.

**Default**

If you omit this keyword, the value of the class-level [ProcedureBlock](#ROBJ_class_procedureblock) keyword is used.

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_publiclist"></a>

### PublicList (Method Keyword)

Specifies the public variables for this [method](#ROBJ_method_syntax). Applies only if the method is written in ObjectScript and is a procedure block.

**Usage**

To specify the list of public variables for the method, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ PublicList = variablelist ]
{    //implementation }
```

Where *publiclist* is either a single variable name or a comma-separated list of variable names, enclosed in parentheses.

**Details**

This keyword is used only if method is written in ObjectScript and is a procedure block. In ObjectScript, the public list specifies a list of variables that are scoped as *public* variables. Public variables are visible to any methods invoked from the method defining the public list.

**Default**

If you omit this keyword, the method has no public variables.

**Example**

The following shows an example:

```objectscript
ClassMethod MyMethod(argA, argB) As %Status [ PublicList = (varname1, varname2, varname3)] {
// method implementation
}
```

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Variables](GCOS.md#GCOS_variables)

<a id="ROBJ_method_requires"></a>

### Requires (Method Keyword)

Specifies a list of privileges a user or process must have to call this [method](#ROBJ_method_syntax).

**Usage**

To specify that this method should be restricted to users or processes that have the specified privileges, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ Requires = privilegelist ]
{    //implementation }
```

Where *privilegelist* is either a single privilege or a comma-separated list of privileges, enclosed in quotation marks. Each privilege takes the form *resource*:*permission*, where *permission* is `Use`, `Read`, or `Write` (or the single-letter abbreviations `U`, `R`, or `W`). For example:

```
Requires="%DB_USER:R"
```

```
Requires="%DB_USER:READ"
```

To specify multiple permissions for one resource, concatenate the permissions (in either form) in any order. For example:

```
Requires="%DB_USER:RW"
```

```
Requires="%DB_USER:RWRITE"
```

```
Requires="%DB_USER:WR"
```

```
Requires="%DB_USER:WRITEREAD"
```

**Details**

The user or process must have all of the privileges in the list of privileges in order to call the method. Calling the method without the specified privileges results in a <PROTECT> error.

If a method inherits the Requires keyword from a superclass, you can add to the list of required privileges by setting a new value for the keyword. You cannot remove required privileges in this manner.

**Default**

If you omit this keyword, no special privileges are required to call this method.

**Examples**

The method below requires Read permission to the Sales database and Write permission to the Marketing database. (Note that if a database has Write permission, it automatically has Read permission.)

```objectscript
ClassMethod UpdateTotalSales() [ Requires = "%DB_SALES: Read, %DB_MARKETING: Write" ]
{
   set newSales = ^["SALES"]Orders
   set totalSales = ^["MARKETING"]Orders
   set totalSales = totalSales + newSales
   set ^["MARKETING"]Orders = totalSales
}
```

To specify multiple permissions for one resource, use the single-letter abbreviations. The two methods below are functionally equivalent:

```objectscript
ClassMethod TestMethod() [ Requires = "MyResource: RW" ]
{
   write "You have permission to run this method"
}
ClassMethod TestMethodTwo() [ Requires = "MyResource: Read, MyResource: Write" ]
{
   write "You have permission to run this method"
}
```

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Privileges and Permissions](GSA.md#GSA_config_privs) in *Authorization Guide*
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_returnresultsets"></a>

### ReturnResultsets (Method Keyword)

Specifies whether this [method](#ROBJ_method_syntax) returns result sets (so that ODBC and JDBC clients can retrieve them).

**Usage**

To specify that the method returns at least one result set, use the following syntax:

```objectscript
ClassMethod name(formal_spec) As returnclass [ ReturnResultsets, SqlName = CustomSets, SqlProc ]
{    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

This keyword specifies that the method returns at least one result set. Set this keyword to true if the method might return one or more result sets. If you do not, then the result sets cannot be retrieved by database drivers, such as JDBC.

For a [stored function](GSQL.md#GSQL_procedures_using_storedfncs), either specify `Not ReturnResultsets` or do not specify this keyword.

**Default**

If you omit this keyword, result sets cannot be retrieved by database drivers.

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining and Using Stored Procedures](GSQL.md#GSQL_procedures)
- [Stored Functions](GSQL.md#GSQL_procedures_using_storedfncs)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_serveronly"></a>

### ServerOnly (Method Keyword)

Specifies whether this [method](#ROBJ_method_syntax) will be projected to a Java client.

**Usage**

To override how InterSystems IRIS projects the method to a Java client, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ ServerOnly=n ]
{    //implementation }
```

Where *n* is one of the following:

- 0 means that this method can be projected.
- 1 means that this method will not be projected.

**Details**

This keyword specifies that a method will not be projected to a Java client.

**Tip**

To see which methods of a class are server-only, use the following utility in the Terminal:

```objectscript
do dumpMethods^%occLGUtil("Sample.Person")
```

The argument is the [fully qualified class name](GOBJ.md#GOBJ_classes_intro). This utility produces a report that indicates basic information about each method: whether the method is a stub, whether the method is server-only, and (if the method is derived from a property) the property from which it is derived.

**Default**

If you omit this keyword, this method will not be projected if it is a stub method (but will be projected if it is not a stub method).

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_soapaction"></a>

### SoapAction (Method Keyword)

Specifies the SOAP action to use in the HTTP header when invoking this [method](#ROBJ_method_syntax) as a web method via HTTP. Applies only in a class that is defined as a web service or web client.

**Usage**

To specify the SOAP action to use in the HTTP header when using this method as a web method, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ WebMethod, SoapAction = soapaction ]
{    //implementation }
```

Where *soapaction* is one of the following:

- `"[ default ]"` — This causes InterSystems IRIS to use the default value for the SOAP action, which is *NAMESPACE*/*Package.Class.Method*
- `"customValue"` — This causes InterSystems IRIS to use `customValue` as the SOAP action. The value should be a URI that identifies the intent of the SOAP request.

  If you specify a custom value, either it must be unique within for each web method in the web service or you must specify the [SoapRequestMessage](#ROBJ_method_soaprequestmessage) keyword for each web method (and use unique values for that keyword).

- `""` — This causes InterSystems IRIS to use an empty value as the SOAP action. This scenario is rare.

**Details**

The SOAP action for a web method is generally used to route the request SOAP message. For example, a firewall could use it to appropriately filter SOAP request messages. An InterSystems IRIS web service service uses the SOAP action, in combination with the message itself, to determine how to process the request message.

This keyword lets you specify the HTTP SOAP action to use when invoking this method as a web method. For SOAP 1.1, the SOAP action is included as the `SOAPAction` HTTP header. For SOAP 1.2, it is included within the `Content-Type` HTTP header.

**Default**

If you omit the SoapAction keyword, the SOAP action is formed as follows:

```
NAMESPACE/Package.Class.Method
```

Where *NAMESPACE* is the value of the *NAMESPACE* parameter for the web service, *Package.Class* is the name of the web service class, and *Method* is the name of the web method.

**Relationship to WSDL**

The SoapAction keyword affects the `<binding>` section of the WSDL for the web service. For example, consider the following web method:

```objectscript
Method Add(a as %Numeric,b as %Numeric) As %Numeric [ SoapAction = MySoapAction,WebMethod ]
{
    Quit a + b
}
```

For this web service, the `<binding>` section of the WSDL is as follows:

```xml
<binding name="MyServiceNameSoap" type="s0:MyServiceNameSoap">
    <soap:binding transport="http://schemas.xmlsoap.org/soap/http" style="document"/>
    <operation name="Add">
        <soap:operation soapAction="MySoapAction" style="document"/>
        <input>
            <soap:body use="literal"/>
        </input>
        <output>
            <soap:body use="literal"/>
        </output>
    </operation>
</binding>
```

By default, if the method did not specify the SoapAction keyword, the `<soap:operation>` element might instead be like the following:

```xml
<soap:operation soapAction="http://www.mynamespace.org/ROBJDemo.BasicWS.Add" style="document"/>
```

If you generate an InterSystems IRIS web service or client from a WSDL, InterSystems IRIS sets this keyword as appropriate for that WSDL.

**Effect on the Message**

For the web method shown previously, the web service expects a request message of the following form (for SOAP 1.1):

```
POST /csp/gsop/ROBJDemo.BasicWS.cls HTTP/1.1
User-Agent: Mozilla/4.0 (compatible; InterSystems IRIS;)
Host: localhost:8080
Connection: Close
Accept-Encoding: gzip
SOAPAction: MySoapAction
Content-Length: 379
Content-Type: text/xml; charset=UTF-8
<?xml version="1.0" encoding="UTF-8" ?>
<SOAP-ENV:Envelope >...
```

By default, if the method did not specify the SoapAction keyword, the `SOAPAction` line might instead be like the following:

```
SOAPAction: http://www.mynamespace.org/ROBJDemo.BasicWS.Add
```

Note that for SOAP 1.2, the details are slightly different. In this case, the web service expects a request message of the following form:

```
POST /csp/gsop/ROBJDemo.BasicWS.cls HTTP/1.1
User-Agent: Mozilla/4.0 (compatible; InterSystems IRIS;)
Host: localhost:8080
Connection: Close
Accept-Encoding: gzip
Content-Length: 377
Content-Type: application/soap+xml; charset=UTF-8; action="MySoapAction"
<?xml version="1.0" encoding="UTF-8" ?>
<SOAP-ENV:Envelope >...
```

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Creating Web Services and Web Clients](GSOAP.md)

<a id="ROBJ_method_soapbindingstyle"></a>

### SoapBindingStyle (Method Keyword)

Specifies the binding style or SOAP invocation mechanism used by this [method](#ROBJ_method_syntax), when it is used as a web method. Applies only in a class that is defined as a web service or web client.

**Usage**

To override the default binding style used by the method (when it is used as a web method), use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ WebMethod, SoapBindingStyle = soapbindingstyle ]
{    //implementation }
```

Where *soapbindingstyle* is one of the following:

- `document` (default) — This web method uses document-style invocation.

  With this binding style, the SOAP messages are formatted as documents and typically have only one part.

  In the SOAP messages, the `<Body>` element typically contains a single child element. Each child of the `<Body>` element corresponds to a message part.

- `rpc` — This web method uses RPC (remote procedure call)-style invocation.

  With this binding style, the SOAP messages are formatted as messages with multiple parts.

  In the SOAP messages, the `<Body>` element contains a single child element whose name is taken from the corresponding operation name. This element is a generated wrapper element, and it contains one child element for each argument in the argument list of the method.

> [!IMPORTANT]
> For a web service that you create manually, the default value of this keyword is usually suitable. When you generate a web client or service from a WSDL, InterSystems IRIS sets this keyword as appropriate for that WSDL; if you modify the value, your web client or service may no longer work.

**Details**

This keyword lets you specify the binding style used by a web method. It affects the format of the SOAP body (but not any SOAP headers).

For a given method, this keyword overrides the [SoapBindingStyle](#ROBJ_class_soapbindingstyle) class keyword.

**Default**

If you omit this keyword, the `style` attribute of `<soap:operation>` element is determined instead by the value for the [SoapBindingStyle](#ROBJ_class_soapbindingstyle) class keyword instead.

**Relationship to WSDL**

The SoapBindingStyle method keyword specifies the value of the `style` attribute of `<soap:operation>` element within the `<binding>` section of the WSDL. For example, if the SoapBindingStyle method keyword is `document`, the WSDL could look as follows:

```
...
<binding ...>
 ...
    <operation ...>
        <soap:operation ... style="document"/>
...
```

In contrast, if SoapBindingStyle is `rpc`, the WSDL could instead be as follows:

```
...
<binding ...>
 ...
    <operation ...>
        <soap:operation ... style="rpc"/>
...
```

The binding style also affects the request and response `<message>` elements for the web method, as follows:

- If the binding style is `document`, each message has only one part by default. For example:

  ```xml
  <message name="AddSoapIn">
      <part name="parameters" .../>
  </message>
  ```

  If the *ARGUMENTSTYLE* parameter is `message`, then a message can have multiple parts. For example:

  ```xml
  <message name="AddSoapIn">
     <part name="a" .../>
     <part name="b" .../>
  </message>
  ```

- If the binding style is `rpc`, a message can have multiple parts. For example:

  ```xml
  <message name="AddSoapIn">
      <part name="a" .../>
      <part name="b" .../>
  </message>
  ```

**Effect on SOAP Messages**

For information, see the entry for the [SoapBindingStyle](#ROBJ_class_soapbindingstyle) class keyword.

**Use with %XML.DataSet**

If you use this keyword with a method that uses an object of type `%XML.DataSet` as input or output, some limitations apply. See the entry for the [SoapBindingStyle](#ROBJ_class_soapbindingstyle) class keyword.

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Creating Web Services and Web Clients](GSOAP.md)

<a id="ROBJ_method_soapbodyuse"></a>

### SoapBodyUse (Method Keyword)

Specifies the encoding used by the inputs and outputs of this [method](#ROBJ_method_syntax), when it is used as a web method. Applies only in a class that is defined as a web service or web client.

**Usage**

To override the default encoding used by the inputs and outputs of the method (when it is used as a web method), use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ WebMethod, SoapBodyUse = soapbodyuse ]
{    //implementation }
```

Where *soapbodyuse* is one of the following:

- `literal` (default) — This web method uses literal data. That is, the XML within the `<Body>` of the SOAP message exactly matches the schema given in the WSDL.
- `encoded` — This web method uses SOAP-encoded data. That is, the XML within the `<Body>` of the SOAP message uses SOAP encoding as appropriate for the SOAP version being used, as required by the following specifications:
  - SOAP 1.1 ([https://www.w3.org/TR/2000/NOTE-SOAP-20000508/](https://www.w3.org/TR/2000/NOTE-SOAP-20000508/))
  - SOAP 1.2 ([https://www.w3.org/TR/soap12-part2/](https://www.w3.org/TR/soap12-part2/))

> [!IMPORTANT]
> For a web service that you create manually, the default value of this keyword is usually suitable. When you generate a web client or service from a WSDL, InterSystems IRIS sets this keyword as appropriate for that WSDL; if you modify the value, your web client or service may no longer work.

**Details**

This keyword specifies the encoding for the inputs and outputs of a web method.

For a given web method, this keyword overrides the [SoapBodyUse](#ROBJ_class_soapbodyuse) class keyword.

**Default**

If you omit this keyword, the value for the [SoapBodyUse](#ROBJ_class_soapbodyuse) class keyword is used instead.

**Relationship to WSDL and Effect on SOAP Messages**

For information, see the entry for the [SoapBodyUse](#ROBJ_class_soapbodyuse) class keyword.

**Use with %XML.DataSet**

If you use this keyword with a method that uses an object of type `%XML.DataSet` as input or output, some limitations apply. See the entry for the [SoapBindingStyle](#ROBJ_class_soapbindingstyle) class keyword.

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Creating Web Services and Web Clients](GSOAP.md)

<a id="ROBJ_method_soapmessagename"></a>

### SoapMessageName (Method Keyword)

Specifies the name attribute of the <part> element of the response message for this web [method](#ROBJ_method_syntax). Applies only in a class that is defined as a web service or web client.

**Usage**

To override the default name of the <part> element of the response message, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ WebMethod, SoapMessageName = MyResponse ]
{    //implementation }
```

Where *soapmessagename* is any identifier that is valid in XML.

**Details**

> [!NOTE]
> This keyword has an effect only for a web method that uses [SoapBindingStyle](#ROBJ_method_soapbindingstyle) equal to `document` (which is the default).

This keyword specifies the name of the child element of the body of the response message.

**Default**

If you omit this keyword, the message name is the name of the web method with `Response` appended to the end.

The name of the web method is taken from the web method definition in the web service; this can be changed only by renaming that method.

**Relationship to WSDL**

The SoapMessageName keyword affects the `<messages>` and `<types>` sections of the WSDL for the web service. For example, consider the following web method:

```objectscript
Method Add(a as %Numeric,b as %Numeric) As %Numeric [ SoapMessageName=MyResponseMessage,WebMethod ]
{
    Quit a + b
}
```

For this web service, the `<types>` and `<messages>` sections of the WSDL are as follows:

```xml
<types>
    <s:schema elementFormDefault="qualified" targetNamespace="http://www.mynamespace.org">
        <s:element name="Add">
            <s:complexType>
                <s:sequence>
                    <s:element minOccurs="0" name="a" type="s:decimal"/>
                    <s:element minOccurs="0" name="b" type="s:decimal"/>
                </s:sequence>
            </s:complexType>
        </s:element>
        <s:element name="MyResponseMessage">
            <s:complexType>
                <s:sequence>
                    <s:element name="AddResult" type="s:decimal"/>
                </s:sequence>
            </s:complexType>
        </s:element>
    </s:schema>
</types>
<message name="AddSoapIn">
    <part name="parameters" element="s0:Add"/>
</message>
<message name="AddSoapOut">
    <part name="parameters" element="s0:MyResponseMessage"/>
</message>
```

By default, if the method did not specify the SoapMessageName keyword, the AddSoapOut message would have included an element named `AddResponse` instead of `MyResponseMessage`.

Notice that the SoapMessageName does not affect the child element (for example, `AddResult`) of the response message.

If you generate a web service or client from a WSDL, InterSystems IRIS sets this keyword as appropriate for that WSDL.

**Effect on SOAP Messages**

The web service might send a response message like the following:

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<SOAP-ENV:Body>
   <MyResponseMessage xmlns="http://www.mynamespace.org">
       <AddResult>42</AddResult>
   </MyResponseMessage>
</SOAP-ENV:Body>
```

By default, if the method did not specify the SoapMessageName keyword, the `<MyResponseMessage>` element would have been `<AddResponse>` instead.

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Creating Web Services and Web Clients](GSOAP.md)

<a id="ROBJ_method_soapnamespace"></a>

### SoapNameSpace (Method Keyword)

Specifies the XML namespace used by a web [method](#ROBJ_method_syntax). Applies only in a class that is defined as a web service or web client.

**Usage**

To override the default XML namespace used by a method (when the method is used as a web method), use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ SoapNameSpace = "soapnamespace", WebMethod ]
{    //implementation }
```

Where *soapnamespace* is a namespace URI. Note that if the URI includes a colon (`:`), the string must be quoted. That is, you can use the following:

```objectscript
Method MyMethod() [ SoapNameSpace = "http://www.mynamespace.org", WebMethod ]
```

Or the following:

```objectscript
Method MyMethod() [ SoapNameSpace = othervalue, WebMethod ]
```

But not the following:

```objectscript
Method MyMethod() [ SoapNameSpace = http://www.mynamespace.org, WebMethod ]
```

> [!IMPORTANT]
> For a web service that you create manually, the default value of this keyword is usually suitable. When you generate a web client or service from a WSDL, InterSystems IRIS sets this keyword as appropriate for that WSDL; if you modify the value, your web client or service may no longer work.

**Details**

This keyword specifies the XML namespace used by this web method. For details, see [Creating Web Services and Web Clients](GSOAP.md).

> [!NOTE]
> This keyword has an effect only if the method uses RPC-style binding. That is, the method (or the class that contains it) must be marked with [SoapBindingStyle](ROBJ.md#ROBJ_method_SoapBindingStyle) equal to `rpc`. (If you specify this keyword for a method that uses document-style binding, the WSDL will not be self-consistent.)

**Default**

If you omit this keyword, the method is in the namespace specified by the *NAMESPACE* parameter of the web service or client class.

**Relationship to WSDL**

For an InterSystems IRIS web service service, the SoapNameSpace keyword affects the namespace declarations within the `<definitions>` element. The namespace that you specify (for example, `http://www.customtypes.org`) is added here. For example:

```
...
xmlns:ns2="http://www.customtypes.org"
xmlns:s0="http://www.wsns.org"
...
targetNamespace="http://www.wsns.org"
```

The `http://www.customtypes.org` namespace is assigned to the prefix `ns2` in this example.

Notice that the WSDL also declares, as usual, the namespace of the web service (`http://www.wsns.org`). This namespace is assigned to the prefix `s0` in this example and is also used as the target namespace.

**Effect on SOAP Messages**

A possible SOAP message might look as follows (with line breaks and spaces added for readability):

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<SOAP-ENV:Envelope xmlns:SOAP-ENV='http://schemas.xmlsoap.org/soap/envelope/'
                   xmlns:xsi='http://www.w3.org/2001/XMLSchema-instance'
                   xmlns:s='http://www.w3.org/2001/XMLSchema'
                   xmlns:SOAP-ENC='http://schemas.xmlsoap.org/soap/encoding/'
                   xmlns:tns='http://www.customtypes.org' >
   <SOAP-ENV:Body SOAP-ENV:encodingStyle='http://schemas.xmlsoap.org/soap/encoding/'>
      <tns:AddResponse>
         <AddResult>42</AddResult>
      </tns:AddResponse>
   </SOAP-ENV:Body>
</SOAP-ENV:Envelope>
```

Notice that the `<AddResponse>` element is in the `http://www.webservicetypesns.org` namespace.

In contrast, if we did not specify the SoapNameSpace keyword, the message would be as follows instead:

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<SOAP-ENV:Envelope xmlns:SOAP-ENV='http://schemas.xmlsoap.org/soap/envelope/'
                   xmlns:xsi='http://www.w3.org/2001/XMLSchema-instance'
                   xmlns:s='http://www.w3.org/2001/XMLSchema'
                   xmlns:SOAP-ENC='http://schemas.xmlsoap.org/soap/encoding/'
                   xmlns:tns='http://www.wsns.org' >
   <SOAP-ENV:Body SOAP-ENV:encodingStyle='http://schemas.xmlsoap.org/soap/encoding/'>
      <tns:AddResponse>
         <AddResult>42</AddResult>
      </tns:AddResponse>
   </SOAP-ENV:Body>
</SOAP-ENV:Envelope>
```

In this case, the `<AddResponse>` element is in the namespace `http://www.wsns.org`, the namespace of the web service.

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Creating Web Services and Web Clients](GSOAP.md)

<a id="ROBJ_method_soaprequestmessage"></a>

### SoapRequestMessage (Method Keyword)

Use this when multiple web [methods](#ROBJ_method_syntax) have the same SoapAction. This keyword specifies the name of the top element in the SOAP body of the request message, in the default scenario. Applies only in a class that is defined as a web service or web client.

**Usage**

To specify the name of the top element in the SOAP body of the request message, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ WebMethod, SoapAction = "MyAct",
SoapRequestMessage="MyReqMessage" ]
{    //implementation }
```

Where *soaprequestmessage* is a valid XML identifier.

**Details**

> [!NOTE]
> This keyword has an effect only for wrapped document/literal messages.

This keyword specifies the name of the top element in the SOAP body of the request message, for wrapped document/literal messages. (Wrapped document/literal messages are the default. For information, see [Examples of SOAP Message Variations](GSOAP.md#GSOAP_soapmsgvar).)

Specify this keyword if you use the same value for [SoapAction](#ROBJ_method_soapaction) for multiple web methods in the same web service. Otherwise, this keyword is not generally needed.

**Relationship to WSDL**

The SoapRequestMessage keyword affects the `<message>` sections of the WSDL for the web service. For example, consider the following web method:

```objectscript
Method Add(a as %Numeric,b as %Numeric) As %Numeric [ SoapAction = MyAct,SoapRequestMessage=MyReqMessage,
 WebMethod ]
{
    Quit a + b
}
```

For this web service, the WSDL includes the following:

```xml
<message name="AddSoapIn">
   <part name="parameters" element="s0:MyReqMessage"/>
</message>
<message name="AddSoapOut">
   <part name="parameters" element="s0:AddResponse"/>
</message>
```

These elements are correspondingly defined in the `<types>` section.

By default, if the method did not specify the SoapRequestMessage keyword, the `<message>` sections would instead be like the following:

```xml
<message name="AddSoapIn">
   <part name="parameters" element="s0:Add"/>
</message>
<message name="AddSoapOut">
   <part name="parameters" element="s0:AddResponse"/>
</message>
```

If you generate an InterSystems IRIS web service or client from a WSDL, InterSystems IRIS sets this keyword as appropriate for that WSDL.

**Effect on the Message**

For the web method shown previously, the web service expects a request message of the following form:

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<SOAP-ENV:Envelope xmlns:SOAP-ENV='http://schemas.xmlsoap.org/soap/envelope/'
 xmlns:xsi='http://www.w3.org/2001/XMLSchema-instance' xmlns:s='http://www.w3.org/2001/XMLSchema'>
  <SOAP-ENV:Body>
    <MyReqMessage xmlns="http://www.myapp.org"><a>1</a><b>2</b></MyReqMessage>
   </SOAP-ENV:Body>
</SOAP-ENV:Envelope>
```

In contrast, if the method did not specify the SoapRequestMessage keyword, the message would instead be like the following:

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<SOAP-ENV:Envelope xmlns:SOAP-ENV='http://schemas.xmlsoap.org/soap/envelope/'
 xmlns:xsi='http://www.w3.org/2001/XMLSchema-instance' xmlns:s='http://www.w3.org/2001/XMLSchema'>
  <SOAP-ENV:Body>
    <Add xmlns="http://www.myapp.org"><a>1</a><b>2</b></Add>
   </SOAP-ENV:Body>
</SOAP-ENV:Envelope>
```

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Creating Web Services and Web Clients](GSOAP.md)

<a id="ROBJ_method_soaptypenamespace"></a>

### SoapTypeNameSpace (Method Keyword)

Specifies the XML namespace for the types used by this web [method](#ROBJ_method_syntax). Applies only in a class that is defined as a web service or web client.

**Usage**

To override the default XML namespace for the types (when the method is used as a web method), use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ SoapTypeNameSpace = "soapnamespace", SoapBindingStyle =
document, WebMethod ]
{    //implementation }
```

Where *soapnamespace* is a namespace URI. Note that if the URI includes a colon (`:`), the string must be quoted. That is, you can use the following:

```objectscript
Method MyMethod() [ SoapTypeNameSpace = "http://www.mynamespace.org", SoapBindingStyle = document,
WebMethod ]
```

Or the following:

```objectscript
Method MyMethod() [ SoapTypeNameSpace = othervalue, SoapBindingStyle = document, WebMethod ]
```

But not the following:

```objectscript
Method MyMethod() [ SoapTypeNameSpace = http://www.mynamespace.org, SoapBindingStyle = document,
WebMethod ]
```

> [!IMPORTANT]
> For a web service that you create manually, the default value of this keyword is usually suitable. When you generate a web client or a service from a WSDL, InterSystems IRIS sets this keyword as appropriate for that WSDL; if you modify the value, your web client or service may no longer work.

**Details**

This keyword specifies the XML namespace for the types used by this web method. For details, see [Creating Web Services and Web Clients](GSOAP.md).

> [!NOTE]
> This keyword has an effect only if the method uses document-style binding. That is, the method (or the class that contains it) must be marked with [SoapBindingStyle](ROBJ.md#ROBJ_method_SoapBindingStyle) equal to `document`. (It is meaningless to specify this keyword for a method that uses rpc-style binding.)

**Default**

If you omit this keyword, the types for this method are in the namespace specified by the *TYPENAMESPACE* parameter of the web service or client class. If *TYPENAMESPACE* is not specified, the types are instead in the namespace specified by the *NAMESPACE* parameter of the web service or client.

**Relationship to WSDL**

The SoapTypeNameSpace keyword affects the following parts of the WSDL:

- The namespace declarations within the `<definitions>` element. The namespace that you specify (for example, `http://www.customtypes.org`) is added here. For example:

  ```
  ...
  xmlns:ns2="http://www.customtypes.org"
  xmlns:s0="http://www.wbns.org"
  xmlns:s1="http://webservicetypesns.org"
  ...
  targetNamespace="http://www.wbns.org"
  ```

  The `http://www.customtypes.org` namespace is assigned to the prefix `ns2` in this example.

  Notice that the WSDL also declares the following namespaces as usual:

  - The namespace of the Web service (`http://www.wsns.org`), which is assigned to the prefix `s0` in this example and which is also used as the target namespace for the Web service.
  - The types namespace of the Web service (`http://www.webservicetypesns.org`), which is assigned to the prefix `s1` in this example.

    If no types namespace is specified in the web service class, this namespace is not included in the WSDL.

- The `<types>` element, which includes a `<schema>` element whose `targetNamespace` attribute equals the namespace you specified for SoapTypeNameSpace:

  ```xml
  <types>
  ...
  <s:schema elementFormDefault="qualified" targetNamespace="http://www.customtypes.org">
      <s:element name="Add">
          <s:complexType>
              <s:sequence>
                  <s:element minOccurs="0" name="a" type="s:decimal"/>
                  <s:element minOccurs="0" name="b" type="s:decimal"/>
              </s:sequence>
          </s:complexType>
      </s:element>
      <s:element name="AddResponse">
          <s:complexType>
              <s:sequence>
                  <s:element name="AddResult" type="s:decimal"/>
              </s:sequence>
          </s:complexType>
      </s:element>
  </s:schema>
  ...
  </types>
  ```

  In contrast, if you did not specify SoapTypeNameSpace, this part of the WSDL would be as follows instead. Notice that the `targetNamespace` for the `<schema>` element is the namespace of the types for the web service:

  ```xml
  <types>
  ...
  <s:schema elementFormDefault="qualified" targetNamespace="http://www.webservicetypesns.org">
      <s:element name="Add">
          <s:complexType>
              <s:sequence>
                  <s:element minOccurs="0" name="a" type="s:decimal"/>
                  <s:element minOccurs="0" name="b" type="s:decimal"/>
              </s:sequence>
          </s:complexType>
      </s:element>
      <s:element name="AddResponse">
          <s:complexType>
              <s:sequence>
                  <s:element name="AddResult" type="s:decimal"/>
              </s:sequence>
          </s:complexType>
      </s:element>
  </s:schema>
  ...
  </types>
  ```

  (Also, if no types namespace is specified in the web service class, the `targetNamespace` would instead be the namespace of the web service.)

**Effect on Messages**

A possible SOAP message might look as follows (with line breaks and spaces added for readability):

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<SOAP-ENV:Envelope xmlns:SOAP-ENV='http://schemas.xmlsoap.org/soap/envelope/'
                   xmlns:xsi='http://www.w3.org/2001/XMLSchema-instance'
                   xmlns:s='http://www.w3.org/2001/XMLSchema'>
   <SOAP-ENV:Body>
      <AddResponse xmlns="http://www.customtypes.org">
         <AddResult>3</AddResult>
      </AddResponse>
   </SOAP-ENV:Body>
</SOAP-ENV:Envelope>
```

Notice that the `<AddResponse>` element is in the `"http://www.customtypes.org"` namespace.

In contrast, if we did not specify the SoapTypeNameSpace keyword, the message could be as follows instead:

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<SOAP-ENV:Envelope xmlns:SOAP-ENV='http://schemas.xmlsoap.org/soap/envelope/'
                   xmlns:xsi='http://www.w3.org/2001/XMLSchema-instance'
                   xmlns:s='http://www.w3.org/2001/XMLSchema'>
   <SOAP-ENV:Body>
      <AddResponse xmlns="http://www.webservicetypesns.org">
         <AddResult>3</AddResult>
      </AddResponse>
   </SOAP-ENV:Body>
</SOAP-ENV:Envelope>
```

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Creating Web Services and Web Clients](GSOAP.md)

<a id="ROBJ_method_sqlname"></a>

### SqlName (Method Keyword)

Overrides the default name of the projected SQL stored procedure. Applies only if this [method](#ROBJ_method_syntax) is projected as an SQL stored procedure.

**Usage**

To override the default name used when the method is projected as an SQL stored procedure, use the following syntax:

```objectscript
ClassMethod name(formal_spec) As returnclass [ SqlProc, SqlName = sqlname ]
{    //implementation }
```

Where *sqlname* is an SQL identifier.

**Details**

If this method is projected as an SQL stored procedure, then this name is used as the name of the stored procedure.

**Default**

If you omit this keyword, InterSystems IRIS determines the SQL name as follows:

```
CLASSNAME_METHODNAME
```

This default uses uppercase letters. You can use any case when you invoke the stored procedure, however, because SQL is case-insensitive.

Thus, in the following example, the default SQL name value is `TEST1_PROC1`. This default value is specified in the **SELECT** statement:

```objectscript
Class User.Test1 Extends %Persistent
{
ClassMethod Proc1(BO,SUM) As %INTEGER [ SqlProc ]
{
   ///definition not shown
}
Query Q1(KD As %String,P1 As %String,P2 As %String) As %SqlQuery
{
  SELECT SUM(SQLUser.TEST1_PROC1(1,2)) AS Sumd
  FROM SQLUser.Test1
}
}
```

**See Also**

- [SqlProc](#ROBJ_method_sqlproc) keyword
- [Defining and Using Stored Procedures](GSQL.md#GSQL_procedures)
- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_sqlproc"></a>

### SqlProc (Method Keyword)

Specifies whether the [method](#ROBJ_method_syntax) can be invoked as an SQL stored procedure. Only class methods (not instance methods) can be called as SQL stored procedures.

**Usage**

To specify that the method can be invoked as an SQL stored procedure, use the following syntax:

```objectscript
ClassMethod name(formal_spec) As returnclass [ SqlProc ]
{    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

This keyword specifies that the method can be invoked as an SQL stored procedure. Only class methods (not instance methods) can be called as SQL stored procedures.

Stored procedures are inherited by subclasses.

**Default**

If you omit this keyword, the method is not available as an SQL stored procedure.

**See Also**

- [Defining and Using Stored Procedures](GSQL.md#GSQL_procedures)
- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_method_webmethod"></a>

### WebMethod (Method Keyword)

Specifies whether this [method](#ROBJ_method_syntax) is a web method. Applies only in a class that is defined as a web service or web client.

**Usage**

To specify that this method is a web method, use the following syntax:

```objectscript
Method name(formal_spec) As returnclass [ WebMethod ]
{    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

This keyword specifies that this method is available as a web method and can be invoked via the SOAP protocol.

> [!IMPORTANT]
> In most cases, web methods should be instance methods, rather than class methods. For details and for other requirements for a web method, see [Creating Web Services and Web Clients](GSOAP.md).

**Default**

If you omit this keyword, the method is not available as a web method.

**Generated Class**

When you add this keyword to a method and compile the class, the class compiler generates an additional class: *Package.OriginalClass.MethodName*, where *Package.OriginalClass* is the class that contains the web method, and *MethodName* is the name of web method.

For example, suppose that you start with the class `ROBJDemo.DocLiteralWS` and you add a method to it named `Add`. When you add the WebMethod keyword to that method and compile, the class compiler generates the class `ROBJDemo.DocLiteralWS.Add`.

Do not modify or directly use this generated class; it is intended only for internal use.

**Relationship to WSDL**

For a web service, this keyword also affects the generated WSDL, which now contains the additional elements needed to represent this web method.

**See Also**

- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Creating Web Services and Web Clients](GSOAP.md)

<a id="ROBJ_parameter"></a>

## Parameter Syntax and Keywords

This reference describes the syntax and keywords that apply to a class parameter.

<a id="ROBJ_parameter_syntax"></a>

### Syntax of Parameters in Class Definitions

Describes the structure of a parameter definition.

**Introduction**

A parameter definition defines a constant value available to all objects of a given class. When you create a class definition (or at any point before compilation), you can set the values for its class parameters. By default, the value of each parameter is the null string, but you can specify a non-null value as part of the parameter definition. At compile-time, the value of the parameter is established for all instances of a class. With rare exceptions, this value cannot be altered at runtime.

**Details**

A parameter definition has the following structure:

```objectscript
/// description
Parameter name As parameter_type [ keyword_list ] = value ;
```

Where:

- *description* (optional) is intended for display in the Class Reference. The description is blank by default. See [Creating Class Documentation](GOBJ.md#GOBJ_classdoc).
- *name* (required) is the name of the parameter. This must be a [valid class member name](RCOS.md#RCOS_appx_identifiers_class_members), and must not conflict with any other class member names.
- *parameter_type* (optional) specifies the user interface type of the parameter and can be used by [IDEs](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=PAGE_ides) to provide input validation for the parameter.

  This is not a class name; see the next section. In most cases, the compiler ignores this keyword.

  If you omit *parameter_type*, also omit the word `As`

- *value* (optional) specifies the value of the parameter. If you omit *value*, also omit the equals sign `=`
- *keyword_list* (optional) is a comma-separated list of keywords that further define the parameter.

  See [Parameter Syntax and Keywords](#ROBJ_parameter) for a complete keyword list.

  If this list is omitted, also omit the square brackets.

**Allowed Types for Parameters**

The *parameter_type* option can be one of the following values:

- `BOOLEAN` — A true (1) or false (0) value.
- `CLASSNAME` — A valid class name.
- `COSCODE` — ObjectScript code.
- `COSEXPRESSION` — A valid ObjectScript expression.

  If a parameter is of type `COSEXPRESSION`, the expression is evaluated at runtime.

  Unlike most other values of the parameter Type keyword, this value affects the compiler.

- `COSIDENTIFIER` — A valid ObjectScript identifier.
- `INTEGER` — An integer value.
- `SQL` — An SQL statement.
- `SQLIDENTIFIER` — A valid SQL identifier.
- `STRING` — A string value.
- `TEXT` — A multi-line text value.
- `CONFIGVALUE` — A parameter that can be modified outside of the class definition. Unlike most other values of the parameter Type keyword, this value affects the compiler. If a parameter is of type `CONFIGVALUE`, then you can modify the parameter via the `$SYSTEM.OBJ.UpdateConfigParam()`. For example, the following changes the value of the parameter *MYPARAM* (in the class `MyApp.MyClass` so that its new value is 42:

  ```objectscript
  set sc=$system.OBJ.UpdateConfigParam("MyApp.MyClass","MYPARAM",42)
  ```

  Note that `$SYSTEM.OBJ.UpdateConfigParam()` affects the generated class descriptor as used by any new processes, but does not affect the class definition. If you recompile the class, InterSystems IRIS regenerates the class descriptor, which will now use the value of this parameter as contained in the class definition (thus overwriting the change made via `$SYSTEM.OBJ.UpdateConfigParam()`).

You also can omit *parameter_type*.

**Example**

```objectscript
/// This is the name of our web service.
Parameter SERVICENAME = "SOAPDemo" ;
```

**See Also**

- [Defining and Referring to Class Parameters](GOBJ.md#GOBJ_parameters)
- [Class Limits](RCOS.md#RCOS_appx_limits_classmem)

<a id="ROBJ_parameter_abstract"></a>

### Abstract (Parameter Keyword)

Specifies whether this is an abstract [parameter](#ROBJ_parameter_syntax).

**Usage**

To specify that this parameter is abstract, use the following syntax:

```objectscript
Parameter name As parameter_type [ Abstract ] = value ;
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

An abstract parameter simply behaves as if it were not defined. However, users can define an abstract parameter for documentation purposes and in order to enforce the signature of this parameter to be defined in the subclasses.

**Default**

If you omit this keyword, the parameter is not abstract.

**See Also**

- [Parameter Definitions](#ROBJ_parameter_syntax)
- [Defining and Referring to Class Parameters](GOBJ.md#GOBJ_parameters)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_parameter_constraint"></a>

### Constraint (Parameter Keyword)

Specifies a user interface constraint in [IDEs](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=PAGE_ides) for this parameter.

**Usage**

To specify a user interface constraint for this parameter, use the following syntax:

```objectscript
Parameter name As parameter_type [ Constraint = "constraint" ]  = value ;
```

Where *constraint* is a string used by the [IDE](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=PAGE_ides).

**Details**

The constraint value can be used by [IDEs](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=PAGE_ides) to provide input validation for the parameter. Its value is not used nor enforced by the class compiler.

This keyword works in conjunction with the [Flags](#ROBJ_parameter_flags) keyword. For example, if Flags is set to ENUM, then Constraint should be a comma-separated list of possible parameter values.

**Example**

```objectscript
Parameter MYPARAM [ Constraint = "X,Y,Z", Flags = ENUM ] = "X";
```

**See Also**

- [Parameter Definitions](#ROBJ_parameter_syntax)
- [Defining and Referring to Class Parameters](GOBJ.md#GOBJ_parameters)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_parameter_deprecated"></a>

### Deprecated (Parameter Keyword)

Specifies that this [parameter](#ROBJ_parameter_syntax) is deprecated. This keyword is ignored by the class compiler and merely provides a human-readable indicator that the parameter is deprecated.

**Usage**

To specify that this parameter is deprecated, use the following syntax:

```objectscript
Parameter name As parameter_type  [ Deprecated ] = value;
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**See Also**

- [Parameter Definitions](#ROBJ_parameter_syntax)

<a id="ROBJ_parameter_final"></a>

### Final (Parameter Keyword)

Specifies whether this [parameter](#ROBJ_parameter_syntax) is final (cannot be overridden in subclasses)

**Usage**

To specify that a parameter is final, use the following syntax:

```objectscript
Parameter name As parameter_type  [ Final ] = value;
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

A class member that is marked as *final* cannot be overridden in subclasses.

**Default**

If you omit this keyword, the parameter is not final.

**See Also**

- [Parameter Definitions](#ROBJ_parameter_syntax)
- [Defining and Referring to Class Parameters](GOBJ.md#GOBJ_parameters)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_parameter_flags"></a>

### Flags (Parameter Keyword)

Modifies the user interface type (in [IDEs](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=PAGE_ides)) for this parameter.

**Usage**

To modify the user interface type (in [IDEs](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=PAGE_ides)) for this parameter, use the following syntax:

```objectscript
Parameter name As parameter_type  [ Flags = flags ] = value;
```

Where *flags* is one of the following:

- `ENUM` — The parameter is one of the values specified by the [Constraint](#ROBJ_parameter_constraint) keyword (a comma-separated list).
- `LIST` — The parameter value is a string consisting of a comma-separated list of items.

Note that `EDIT`, `EMPTY`, and `SYS` are not used.

**Details**

Modifies the user interface type (in IDEs) for the parameter. The class compiler ignores this keyword.

**See Also**

- [Parameter Definitions](#ROBJ_parameter_syntax)
- [Defining and Referring to Class Parameters](GOBJ.md#GOBJ_parameters)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_parameter_internal"></a>

### Internal (Parameter Keyword)

Specifies whether this [parameter](#ROBJ_parameter_syntax) definition is internal (not displayed in the class documentation).

**Usage**

To specify that this parameter is internal, use the following syntax:

```objectscript
Parameter name As parameter_type  [ Internal ] = value;
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

*Internal* class members are not displayed in the class documentation. This keyword is useful if you want users to see a class but not see all its members.

**Default**

If you omit this keyword, this parameter is displayed in the class documentation.

**See Also**

- [Parameter Definitions](#ROBJ_parameter_syntax)
- [Defining and Referring to Class Parameters](GOBJ.md#GOBJ_parameters)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_projection"></a>

## Projection Syntax and Keywords

This reference describes the syntax and keywords that apply to a class projection.

<a id="ROBJ_projection_syntax"></a>

### Syntax of Projections in Class Definitions

Describes the structure of a projection definition.

**Introduction**

A projection definition instructs the class compiler to perform specified operations when a class definition is compiled or removed. A projection defines the name of a projection class (derived from the `%Projection.AbstractProjection` class) that implements methods that are called when the compilation of a class is complete and when a class definition is removed (either because it is being deleted or because the class is about to be recompiled).

**Details**

A projection definition has the following structure:

```
/// description
Projection name As projection_class (parameter_list) [ keyword_list ] ;
```

Where:

- *description* (optional) is intended for display in the Class Reference (but note that projections are not currently shown in the Class Reference). The description is blank by default. See [Creating Class Documentation](GOBJ.md#GOBJ_classdoc).
- *name* (required) is the name of the projection. This must be a [valid class member name](RCOS.md#RCOS_appx_identifiers_class_members), and must not conflict with any other class member names.
- *projection_class* (required) is the name of the projection class, which is a subclass of `%Projection.AbstractProjection`.
- *parameter_list* (optional) is a comma-separated list of parameters and their values. If specified, these should be parameters used by *projection_class*.

  If this list is omitted, also omit the parentheses.

- *keyword_list* (optional) is a comma-separated list of keywords that further define the projection.

  See [Projection Syntax and Keywords](#ROBJ_projection) for a complete keyword list.

  If this list is omitted, also omit the square brackets.

**See Also**

- [Defining Class Projections](GOBJ.md#GOBJ_projections)
- [Class Limits](RCOS.md#RCOS_appx_limits_classmem)

<a id="ROBJ_projection_internal"></a>

### Internal (Projection Keyword)

Specifies whether this [projection](#ROBJ_projection_syntax) definition is internal (not displayed in the class documentation). Note that the class documentation does not currently display projections at all.

**Usage**

To specify that this projection is internal, use the following syntax:

```
Projection projectionname As class [ Internal ];
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

*Internal* class members are not displayed in the class documentation. This keyword is useful if you want users to see a class but not see all its members.

Note that the class documentation does not currently display projections at all.

**Default**

If you omit this keyword, the projection is not internal.

**See Also**

- [Defining Class Projections](GOBJ.md#GOBJ_projections)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property"></a>

## Property Syntax and Keywords

This reference describes the syntax and keywords that apply to a property, which you can define in object classes.

<a id="ROBJ_property_syntax"></a>

### Syntax of Properties in Class Definitions

Describes the structure of a property definition. Note that a relationship is a property.

**Introduction**

A property contains information relevant to an instance of a class. You can add property definitions to object classes. They are not meaningful in other kinds of classes.

**Details**

A property definition has the following structure:

```objectscript
/// description
Property name As classname (parameter_list) [ keyword_list ] ;
```

Or (to use the default class, which is `%String`):

```
/// description
Property name (parameter_list) [ keyword_list ] ;
```

Or (for a list property):

```objectscript
/// description
Property name As List Of classname (parameter_list) [ keyword_list ] ;
```

Or (for an array property):

```objectscript
/// description
Property name As Array Of classname (parameter_list) [ keyword_list ] ;
```

Or (for a relationship property):

```
/// description
Relationship name As classname [ keyword_list ] ;
```

Where:

- *description* (optional) is intended for display in the Class Reference. The description is blank by default. See [Creating Class Documentation](GOBJ.md#GOBJ_classdoc).
- *name* (required) is the name of the property. This must be a [valid class member name](RCOS.md#RCOS_appx_identifiers_class_members), and must not conflict with any other class member names.
- *classname* (optional) is the name of the class on which this property is based.
- *parameter_list* (optional) is a comma-separated list of parameters and their values. If specified, these should be either parameters used by *classname* or parameters that are available to all properties.

  If this list is omitted, also omit the parentheses.

- *keyword_list* (required for a relationship property but otherwise optional ) is a comma-separated list of keywords that further define the property.

  See [Property Syntax and Keywords](#ROBJ_property) for a complete keyword list.

  If this list is omitted, also omit the square brackets.

> [!NOTE]
> Relationships are not supported for sharded classes.

**Example**

```objectscript
/// Person's Social Security number.
Property SSN As %String(PATTERN = "3N1""-""2N1""-""4N") [ Required  ];
```

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Class Limits](RCOS.md#RCOS_appx_limits_classmem)

<a id="ROBJ_property_aliases"></a>

### Aliases (Property Keyword)

Specifies additional names for this [property](#ROBJ_property_syntax) for use via object access.

**Usage**

To specify additional names for the property, use the following syntax:

```objectscript
Property name As classname [ Aliases=othernames ];
```

Where *othernames* is a comma-separated list of valid property names, enclosed in curly braces.

**Details**

If you specify the Aliases keyword, the compiler creates the given alias or aliases, which point to the same underlying data that the original property points to. For example, suppose we redefine the `Name` property of `Sample.Person` as follows:

```objectscript
Property Name As %String(POPSPEC = "Name()") [ Aliases = {Alternate}, Required ];
```

Then your code can then work with either the `Name` property or the equivalent `Alternate` property, as shown in the following Terminal session:

```objectscript
SAMPLES>set p=##class(Sample.Person).%OpenId(1)
SAMPLES>w p.Name
Fripp,Charles Z.
SAMPLES>w p.Alternate
Fripp,Charles Z.
SAMPLES>set p.Alternate="Anderson,Neville J."
SAMPLES>w p.Name
Anderson,Neville J.
```

Any property methods associated with the original property are also defined for each alias property, so in this example `AlternateIsValid()` is callable and returns the same result as `NameIsValid()` method does. Also if you override a property method (for example, writing a custom `NameGet()` method), then that override automatically applies to the alias property or properties.

> [!NOTE]
> This keyword has no effect on the SQL projection of the property.

**Default**

By default, this keyword is null and a property has no aliases.

**Example**

```objectscript
Property PropA As %String [ Aliases={OtherName,OtherName2} ];
```

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_calculated"></a>

### Calculated (Property Keyword)

Specifies that this [property](#ROBJ_property_syntax) has no in-memory storage allocated for it when the object containing it is instantiated.

**Usage**

To specify that the property has no in-memory storage allocated for it, use the following syntax:

```objectscript
Property name As classname [ Calculated ];
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

This keyword specifies that the property has no in-memory storage allocated for it when the object containing it is instantiated.

Use this keyword when you are defining a property that does not need any in-memory storage. There are two ways to specify a value for this property:

- Define a **Get** (and possibly a **Set**) method for the property. For example, for an `Age` property, you could provide an **AgeGet** method that determines a person’s current age based on the current time and the value of their `DateOfBirth` property. See [Using and Overriding Property Methods](GOBJ.md#GOBJ_propmethods).
- Define this property as a computed property; this uses the [SqlComputed](#ROBJ_property_sqlcomputed) keyword and related keywords. See [Defining a Computed Property](GOBJ.md#GOBJ_proplit_computed).

Subclasses inherit the Calculated keyword and cannot override it.

To include a property with the Calculated keyword in an index for a SQL table, you must also specify the [SqlComputed](#ROBJ_property_sqlcomputed) and [SqlComputeCode](#ROBJ_property_sqlcomputecode) keywords as well. If you try to compile the class with an index on a Calculated property, without also specifying the SqlComputed and SqlComputeCode keywords on the property, the system returns the following error message:

```
ERROR #5414: Invalid index attribute: <classname>::<indexname>::<propertyname>
ERROR #5030: An error occurred while compiling class <classname>
```

**Default**

The default value for the Calculated keyword is false.

**Example**

```
Property Age as %Integer [ Calculated ];
```

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_cardinality"></a>

### Cardinality (Property Keyword)

Specifies the cardinality of this relationship [property](#ROBJ_property_syntax). Required for relationship properties. Not used for other properties.

**Usage**

To specify the cardinality of a relationship property, use the following syntax:

```
Relationship relname As classname [ Cardinality = cardinality; inverse = inverse ];
```

Where *cardinality* is one of the following:

- `one`
- `many`
- `parent`
- `children`

**Details**

This keyword specifies the cardinality of a relationship property.

The Cardinality keyword is required for relationship properties. It is ignored by non-relationship properties.

For more information on relationships, see [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)

**Default**

There is no default. When you define a relationship, you must specify the Cardinality keyword.

**Example**

```
Relationship Entries As Sample.CalendarEntry [ Cardinality = many; inverse = Sample.Calendar ];
```

**See Also**

- [Inverse](#ROBJ_property_inverse) keyword
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_clientname"></a>

### ClientName (Property Keyword)

Specifies an alias used by client projections of this [property](#ROBJ_property_syntax).

**Usage**

To override the default name for this property when the class is projected to a client language, use the following syntax:

```objectscript
Property name As classname [ ClientName = clientname ];
```

Where *clientname* is the name to use in the client language.

**Details**

This keyword lets you define an alternate name for a property when it is projected to a client language. This is especially useful if the property name contains characters that are not allowed in the client language.

**Default**

If you omit this keyword, the property name is used as the client name.

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_collection"></a>

### Collection (Property Keyword)

Deprecated means of specifying the collection type of a collection [property](#ROBJ_property_syntax). Do not use.

**Details**

This keyword has been replaced by the “As” syntax, described in [Working with Collections](GOBJ.md#GOBJ_propcoll).

**See Also**

- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_computelocalonly"></a>

### ComputeLocalOnly (Property Keyword)

Controls whether a [SqlComputed](#ROBJ_property_sqlcomputed) field is computed only on the local server for federated and sharded tables.

**Details**

When the value is 1, the [SqlComputeCode](#ROBJ_property_sqlcomputecode) is only executed only on the server where the data exists. As a result, in a sharded or federated environment, computed data is only returned from the system that the query was issued from. The SqlComputeCode is not computed on the other shards.

When the value is 0, the SqlComputeCode can be executed on any server.

**Default**

The default is 0.

**See Also**

- [SqlComputeCode](#ROBJ_property_sqlcomputecode)
- [SqlComputed](#ROBJ_property_sqlcomputed)
- [Defining a Computed Property](GOBJ.md#GOBJ_proplit_computed)

<a id="ROBJ_property_deferred"></a>

### Deferred (Property Keyword)

Specifies that filing for a computed property is [deferred](AGSOO_table_deferred.md).

**Usage**

To specify that filing for a computed property should be deferred, use the following syntax:

```objectscript
Property name As classname [ Deferred ];
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

A computed property which specifies the `Deferred` keyword [is not immediately filed](GSQL.md#GSQL_modify_deferred) (that is, computed) when a new record is inserted or updated. Instead, the old computed value is discarded, and the record is flagged as having deferred filing work to complete until a backfilling operation can recompute the value at a later time. To execute this backfilling operation, call the `%BuildDeferred()` method or issue the [**BUILD DEFERRED**](RSQL.md#RSQL_builddeferred) command.

`%ValidateObject()` does not validate the value of a deferred property. If a property has uncompleted filing work and the property is explicitly retrieved, its value is calculated on demand.

> [!IMPORTANT]
> An object’s deferred properties are calculated automatically when you open the object, but not when you execute a SQL query on any class table that contains it. (For SQL queries, the value of deferred properties which have not yet been filed is NULL.) In either case, the [deferred index](#ROBJ_index_deferred) that is associated with the property remains unfiled. Therefore, take care when you use a deferred property: queries that involve a deferred field may return inaccurate information if you have run insert or update operations without subsequently performing the backfilling operation.

To have InterSystems IRIS perform backfilling automatically, set the `DEFERREDBACKFILLINTERVAL` parameter for the class, specifying the period (in seconds) at which you would like InterSystems IRIS to queue a recurring backfilling operation. The default value (`0`) disables automatic backfilling.

**Default**

The default for the Deferred keyword is false.

**Requirements**

In order to declare a deferred property, the associated table must have a bitmap-compatible ID. The property must also meet the following conditions:

- It must be a computed field—that is, it must specify [SqlComputed](#ROBJ_property_sqlcomputed)=1. However, it cannot specify either [Calculated](#ROBJ_property_calculated)=1, [Transient](#ROBJ_property_transient)=1, or [MultiDimensional](#ROBJ_property_multidimensional)=1.
- No other computed property can include the property as part of its [SqlComputeCode](#ROBJ_property_sqlcomputecode).
- No other computed property can specify the property as its [SqlComputeOnChange](#ROBJ_property_sqlcomputeonchange) trigger. Similarly, the property cannot be referenced by an INSERT or UPDATE row or object [trigger](GSQL.md#GSQL_triggers).
- It cannot be a property that requires validation. This includes properties which:
  - specify [Identity](#ROBJ_property_identity)=1.
  - specify [Required](#ROBJ_property_required)=1
  - are referenced in an index that specifies [IdKey](#ROBJ_index_idkey)=1, [PrimaryKey](#ROBJ_index_primarykey)=1, or [Unique](#ROBJ_index_unique)=1.
  - are referenced in a [foreign key](#ROBJ_classdef_foreignkey).
- It cannot specify [ReadOnly](#ROBJ_property_readonly)=1
- It cannot have any of the following types: %Library.RowVersion, %Library.Counter, %Library.AutoIncrement.
- It cannot be part of a temporary, sharded, or partitioned table.

**See Also**

- [Deferred Filing](AGSOO_table_deferred.md)
- [BUILD DEFERRED](RSQL.md#RSQL_builddeferred)
- [Defining a Computed Property](GOBJ.md#GOBJ_proplit_computed)
- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_deprecated"></a>

### Deprecated (Property Keyword)

Specifies that this [property](#ROBJ_property_syntax) is deprecated. This keyword is ignored by the class compiler and merely provides a human-readable indicator that the property is deprecated.

**Usage**

To specify that this property is deprecated, use the following syntax:

```objectscript
Property name As classname [ Deprecated ];
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

<a id="ROBJ_property_final"></a>

### Final (Property Keyword)

Specifies whether this [property](#ROBJ_property_syntax) is final (cannot be overridden in subclasses).

**Usage**

To specify that a property is final, use the following syntax:

```objectscript
Property name As classname [ Final ];
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

A class member that is marked as *final* cannot be overridden in subclasses.

**Default**

If you omit this keyword, the property is not final.

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_identity"></a>

### Identity (Property Keyword)

Specifies whether this [property](#ROBJ_property_syntax) corresponds to the identity column in the corresponding SQL table. Applies to persistent classes.

**Usage**

To specify that this property corresponds to the identity column in the corresponding SQL table, use the following syntax:

```objectscript
Property name As %Integer [ Identity ];
```

> [!NOTE]
> The type of the property can be any integer type, for example, `%BigInt`, `%Integer`, `%SmallInt`, or `%TinyInt`.

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

For a persistent object, this keyword specifies that a property corresponds to an identity column in the corresponding SQL table (that is, a column that is marked with the SQL IDENTITY keyword). This keyword is useful particularly for tables that are created through DDL statements. When creating a table using DDL, make sure that any IDENTITY field is defined with `MINVAL=1`, if possible, to allow the creation of a bitmap extent index. See [CREATE TABLE](RSQL.md#RSQL_createtable).

> [!IMPORTANT]
> If a property is tagged as the identity column, the value of this property cannot be edited after the object has been saved.

**Default**

If you omit this keyword, this property is not used as the identity column.

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_initialexpression"></a>

### InitialExpression (Property Keyword)

Specifies an initial value for this [property](#ROBJ_property_syntax).

**Usage**

To specify an initial value for this property, use the following syntax:

```objectscript
Property name As classname [ InitialExpression = initialexpression ];
```

Where *initialexpression* is a constant or an ObjectScript expression enclosed in curly braces.

**Details**

This keyword specifies an initial value for the property. This value is assigned by the `%New()` method of the class when a new instance is created. (If a property is transient, then its initial value is determined either by code invoked by `%New()` when the instance is created or by code invoked by `%OpenId()` when the instance is loaded from disk into memory.)

The value of the initial expression must be suitable for the given property type.

The expression can be arbitrarily complex, with the following limitations:

- The initial expression cannot refer to other properties. That is, an expression such as `{..otherpropertyname}` is not valid.
- The initial expression cannot instantiate an object and cannot include an object reference.
- The initial expression cannot invoke an instance method (only class methods).
- The initial expression must be specified in ObjectScript.
- The code executed by the expression should not report errors. InterSystems IRIS does not provide a way to handle errors returned by the expression.
- If the code executed by the expression causes other processing to occur, InterSystems IRIS does not provide a way to handle results of that processing.

Subclasses inherit the value of the InitialExpression keyword and can override it.

**Default**

The default value for the InitialExpression keyword is null.

**Examples**

The following shows several examples that use ObjectScript expressions:

```objectscript
Property DateTime As %Date [ InitialExpression = {$zdateh("1966-10-28",3)} ];
Property MyString As %String [ InitialExpression = {$char(0)} ];
/// this one is initialized with the value of a parameter
Property MyProp As %String [ InitialExpression = {..#MYPARAM} ];
/// this one is initialized by a class method
Property MyProp2 As %Numeric [ InitialExpression = {..Initialize()} ];
```

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_internal"></a>

### Internal (Property Keyword)

Specifies whether this [property](#ROBJ_property_syntax) definition is internal (not displayed in the class documentation). .

**Usage**

To specify that this property is internal, use the following syntax:

```objectscript
Property propertyname As classname [ Internal ];
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

*Internal* class members are not displayed in the class documentation. This keyword is useful if you want users to see a class but not see all its members.

**Default**

If you omit this keyword, this property is displayed in the class documentation.

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_inverse"></a>

### Inverse (Property Keyword)

Specifies the inverse side of this relationship. Required for relationship [properties](#ROBJ_property_syntax). Not used for other properties.

**Usage**

To specify the relationship property in the related class that is the inverse of this relationship property, use the following syntax:

```
Relationship Entries As Sample.CalendarEntry [ Cardinality = cardinality; Inverse = inverse ];
```

Where *inverse* is the name of the property in the related class.

**Details**

This keyword specifies the name of the inverse side of a relationship — that is, the name of the corresponding relationship property in the related class. The inverse property must exist in the related class and have the correct Cardinality value.

The Inverse keyword is required for relationship properties. It is ignored by non-relationship properties.

For more information, see [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)

**Default**

There is no default. When you define a relationship, you must specify the Inverse keyword.

**Example**

```
Relationship Entries As Sample.CalendarEntry [ Cardinality = many; inverse = Sample.Calendar ];
```

**See Also**

- [Cardinality](#ROBJ_property_cardinality) keyword
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_multidimensional"></a>

### MultiDimensional (Property Keyword)

Specifies that this [property](#ROBJ_property_syntax) has the characteristics of a multidimensional array.

**Usage**

To specify that this property has the characteristics of a multidimensional array, use the following syntax:

```
Property Data [ Multidimensional ];
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

A multidimensional property is different from other properties as follows:

- InterSystems IRIS does not provide property methods for it (for information on property methods, see [Defining and Using Classes](GOBJ.md)).
- It is ignored when the object is validated or saved.
- It is not saved to disk, unless your application includes code to save it specifically.

  That is, the property is also automatically [Transient](#ROBJ_property_transient).

- It cannot be exposed to Java or other clients.
- It cannot be stored in or exposed through SQL tables.

Multidimensional properties are rare but provide a useful way to temporarily contain information about the state of an object.

**Default**

If this keyword is omitted, the property is not multidimensional.

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_ondelete"></a>

### OnDelete (Property Keyword)

Specifies the action to take in the current table when a related object is deleted. This keyword applies only to a relationship [property](#ROBJ_property_syntax) that specifies [Cardinality](#ROBJ_property_cardinality) as `Parent` or `One`. Its use is invalid in all other contexts.

**Usage**

To specify the action to take in the current table when a related object is deleted, use the following syntax:

```
Relationship relname As classname [ Cardinality = cardinality, Inverse = inverse, OnDelete = ondelete
 ];
```

Where *ondelete* is one of the following values. In this discussion, *related record* is a record or object belonging to the other side of the relationship, and *referencing record* is the record or object in this side of the relationship.

- `cascade` — When a related record is deleted, the referencing record in this table is also deleted.
- `noaction` — When an attempt is made to delete a related record, the attempt fails.
- `setdefault` — When a related record is deleted, the referencing record in this table is set to its default value.
- `setnull` — When a related record is deleted, the referencing record in this table is set to null.

**Details**

This keyword defines the referential action that occurs when a record is deleted on the other side of a relationship.

**Default**

If you omit this keyword, then:

- For a relationship with [Cardinality](#ROBJ_property_cardinality) as `Parent`, OnDelete is `cascade`. That is, when you delete the parent record, by default, the associated child records are deleted.
- For a relationship with [Cardinality](#ROBJ_property_cardinality) as `One`, OnDelete is `noaction`. That is, when you attempt to delete the one record, by default, the attempt fails if the other table has any records that point to it.

**Example**

```objectscript
Class MyApp.Employee Extends %Persistent {
...
Relationship Employer As MyApp.Company [ Cardinality = one, Inverse = Employees, OnDelete = cascade ];
}
```

This example shows a one-to-many relationship between a company and its employees. As shown here, the [Cardinality](#ROBJ_property_cardinality) signifies that company is the “one” side of the relationship, while OnDelete indicates the effect of deleting the company on its employees. As the value of OnDelete is `cascade`, when a company is deleted, its effect cascades and the employees are also deleted.

If the value of OnDelete is `noaction` (the default for one-to-many relationships), deleting a company is not permitted if any employee has the company as its employer.

If the value of OnDelete is `setnull` or `setdefault`, deleting a company sets the employer of any of its employees to null.

**See Also**

- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_private"></a>

### Private (Property Keyword)

Specifies whether the [property](#ROBJ_property_syntax) is private (can be used only by methods of this class or its subclasses).

**Usage**

To specify that the property is private, use the following syntax:

```objectscript
Property name As classname [ Private ];
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

A private class member can only be used by methods of this class (or its subclasses).

A private property is not displayed in the catalog information (accessed by using `%Library.SQLCatalog`) and is not returned by a SELECT * query. However, you can explicitly refer to and use a private property in an SQL query.

Subclasses inherit the value of the Private keyword and cannot override it.

In InterSystems IRIS, private properties are always inherited and visible to subclasses of the class that defines the property; other languages often call these protected properties.

**Default**

If you omit this keyword, this property is not private.

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_readonly"></a>

### ReadOnly (Property Keyword)

Specifies that a [property](#ROBJ_property_syntax) is read-only, which limits the number of ways its value can be set.

**Usage**

To specify that the property is read-only, use the following syntax:

```objectscript
Property name As classname [ ReadOnly ];
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

> [!IMPORTANT]
> Do not use the ReadOnly keyword with collection properties.

**Details**

This keyword specifies that you cannot set the value of that property by using an object reference. If you attempt to set the value of a read-only property using an object reference, such as:

```objectscript
set oref.Name = "newvalue"
```

then there is a <CANNOT SET THIS PROPERTY> error at runtime.

Similarly, when a property is defined as read-only, the field in the corresponding SQL table is also defined as read-only. You cannot explicitly insert or update a read-only field via SQL statements. An attempt to do so results in an SQL error with an SQLCODE of -138.

You can specify the value of a read-only property in the following ways:

- Via the [InitialExpression](#ROBJ_property_initialexpression) keyword.
- Via the [SQLComputeCode](#ROBJ_property_sqlcomputecode) keyword.
- Within a property method as described in [Using and Overriding Property Methods](GOBJ.md#GOBJ_propmethods).

Note that each of these techniques has specific limitations.

**Notes**

If a property is marked as both read-only and [required](#ROBJ_property_required), note the following difference in behavior between object access and SQL access:

- When you save the object, InterSystems IRIS does not validate the property. This means that InterSystems IRIS ignores the [Required](#ROBJ_property_required) keyword for that property.
- When you insert or update a record, InterSystems IRIS does consider the [Required](#ROBJ_property_required) keyword for the property.

**Default**

If you omit this keyword, the property is not read-only.

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_required"></a>

### Required (Property Keyword)

Specifies that the [property](#ROBJ_property_syntax) must contain a value. For an XML-enabled class, specifies that the element to which the property is mapped is required.

**Usage**

To specify that the property is required, use the following syntax:

```objectscript
Property name As classname [ Required ];
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

For any class, this keyword specifies that the property must contain a value.

For a persistent class, this keyword specifies that the property must be given a value before the containing object can be stored to disk; an error occurs if the property does not have a value.

If a property is of type `%Stream`, the stream cannot be a null stream. That is, the stream property is considered to have a value if the `%IsNull()` method returns 0.

For a class that extends `%XML.Adaptor`, this keyword affects the corresponding XML schema. If a property is marked Required, then the corresponding element in the schema does not have `minOccurs="0"` and is thus considered required. See [Projecting Objects to XML](GXMLPROJ.md). Note that in this case, the class does not have to be a persistent class. XML schema validation occurs when InterSystems IRIS reads an XML document; see [Using XML Tools](GXML.md).

In a subclass, you can mark an optional property as required, but you cannot do the reverse.

**Notes**

If a property is marked as both [read-only](#ROBJ_property_readonly) and required, note the following difference in behavior between object access and SQL access:

- When you save the object, InterSystems IRIS does not validate the property. This means that InterSystems IRIS ignores the Required keyword for that property.
- When you insert or update a record, InterSystems IRIS does consider the Required keyword for the property.

**Default**

If you omit this keyword, the property is not required.

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_serveronly"></a>

### ServerOnly (Property Keyword)

Specifies whether this [property](#ROBJ_property_syntax) is projected to a Java client.

**Usage**

To specify whether the property is projected to a Java client, use the following syntax:

```objectscript
Property name As classname [ ServerOnly = n ];
```

Where *n* is one of the following:

- 0 means that this property is projected.
- 1 means that this property is not projected.

**Details**

This keyword specifies whether a property is projected to a Java client.

**Default**

If you omit this keyword, the property is projected.

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_sqlcolumnnumber"></a>

### SqlColumnNumber (Property Keyword)

Specifies the SQL column number for this [property](#ROBJ_property_syntax). Applies only to persistent classes.

**Usage**

To specify the SQL column number for the property, use the following syntax:

```objectscript
Property name As classname [ SqlColumnNumber = 4 ];
```

Where *n* is a number between 2 and 4096, inclusive.

**Details**

This keyword lets you explicitly set the SQL column order for this property. The SQL column order is used when querying the table through a *SELECT ** statement, or using an *INSERT* or *LOAD DATA* command without specifying the column order explicitly.

Setting this property keyword enables you to decouple the order implied by your class definition from the SQL projection of this class as a table.

**Default**

The default is an empty string.

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_sqlcomputecode"></a>

### SqlComputeCode (Property Keyword)

Specifies code that sets the value of this [property](#ROBJ_property_syntax).

**Usage**

To specify how the property is computed, use the following syntax:

```objectscript
Property name As classname [ SqlComputeCode = { Set {FieldName} = Expression }, SqlComputed ];
```

Where:

- *FieldName* — The SQL field name of the property being defined.
- *Expression* — ObjectScript expression that specifies the value of the property.

**Details**

If this keyword is specified (and if [SqlComputed](#ROBJ_property_sqlcomputed) is true), then this property is a computed property. See [Defining a Computed Property](GOBJ.md#GOBJ_proplit_computed).

For the value of this keyword, specify (in curly braces) a line of ObjectScript code that sets the value of the property, according to the following rules:

- To refer to *this* property, use `{*}`

  Or if the SqlFieldName keyword is *not* specified for the property, use `{propertyname}` where *propertyname* is the property name. If the SqlFieldName keyword *is* specified for the property, use `{sqlfieldnamevalue}` where *sqlfieldnamevalue* is the value of that keyword.

  Note that SqlFieldName is available for all object classes, although it is useful only for persistent classes.

  For further information on field names in ObjectScript code, see [Controlling the SQL Projection of Literal Properties](GOBJ.md#GOBJ_proplit_sqlproj) or see [CREATE TRIGGER](RSQL.md#RSQL_createtrigger).

- Similarly, to refer to another property, if the SqlFieldName keyword is *not* specified for the property, use `{propertyname}` where *propertyname* is the property name. If the SqlFieldName keyword *is* specified for the property, use `{sqlfieldnamevalue}` where *sqlfieldnamevalue* is the value of that keyword.

  You cannot use arrow syntax or relative dot syntax within `{propertyname}`. For example, the following kinds of expressions are not supported: `{objectprop.propA}` and `{objectprop->propA}`

- The code can include multiple **Set** commands, if necessary. Blank spaces are permitted before or after the equal sign, though each entire **Set** statement must appear on a single line.
- The code can refer to class methods (not instance methods), routines, or subroutines via the usual full syntax. Similarly, it can use ObjectScript functions and operators.
- The code can include embedded SQL.
- The code can include the following pseudo-field reference variables, which are translated into specific values at class compilation time:
  - {%%CLASSNAME} and {%%CLASSNAMEQ} both translate to the name of the class which projected the SQL table definition. {%%CLASSNAME} returns an unquoted string and {%%CLASSNAMEQ} returns a quoted string.
  - {%%TABLENAME} translates to the [fully qualified name of the table](GSQL.md#GSQL_tables_names), returned as a quoted string.
  - {%%ID} translates to the [RowID name](GSQL.md#GSQL_tables_idfield). This reference is useful when you do not know the name of the RowID field.

These names are not case-sensitive.

- The compute code must be written in ObjectScript. To specify code in other languages, such as Python, specify a `PropertyComputation` class method instead. `PropertyComputation` is the name of the property being computed. For more details, see [Computed Values](GSQL.md#GSQL_tables_class_datavalues_computed).

  If you specify both `SqlComputeCode` and a `PropertyComputation` method, `SqlComputeCode` overrides `PropertyComputation`.

- The code *cannot* use syntax of the form `..`*propertyname* or `..`*methodname()*

For example:

```objectscript
Property TestProp As %String [ SqlComputeCode = {set {*} = {OtherField}}, SqlComputed ];
```

For another example:

```objectscript
Property FullName As %String [ SqlComputeCode = {set {*}={FirstName}_" "_{LastName}}, SqlComputed ];
```

The code is called with a **Do** command.

> [!IMPORTANT]
> **•** If you intend to index this field, use [deterministic code](https://en.wikipedia.org/wiki/Deterministic_algorithm), rather than nondeterministic code. InterSystems

IRIS cannot maintain an index on the results of nondeterministic code because it is not possible to reliably remove stale index key values. (Deterministic code returns the same value every time when passed the same arguments. So for example, code that returns $h is nondeterministic, because $h is modified outside of the control of the function.)

- Any user variables used in the SqlComputeCode should be **New**'d before they are used. This prevents any conflict with variables of the same name elsewhere in related code.

**Default**

The default is an empty string.

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_sqlcomputed"></a>

### SqlComputed (Property Keyword)

Specifies whether that this is a computed [property](#ROBJ_property_syntax).

**Usage**

To specify that this property is computed, use the following syntax:

```objectscript
Property name As classname [ SqlComputeCode = sqlcomputecode, SqlComputed ];
```

Where *sqlcomputecode* specifies the code used the compute the property, as described in [SqlComputeCode](#ROBJ_property_sqlcomputecode). If the compute code is defined in a `PropertyComputation` method, omit `SqlComputeCode`. For more details, see [Computed Values](GSQL.md#GSQL_tables_class_datavalues_computed).

If the property is not computed, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

If this keyword is true (and if the property also specifies [SqlComputeCode](#ROBJ_property_sqlcomputecode)), then this property is a computed property. For options and other details, see [Defining a Computed Property](GOBJ.md#GOBJ_proplit_computed).

If a property has a value for the SqlComputed keyword, InterSystems IRIS uses that value to compute the property. Specifically, a new class method, **<property>Compute**, is generated from SqlComputeCode. This method is called from the property’s **<property>Get** method. If the property also has [SqlComputeOnChange](#ROBJ_property_sqlcomputeonchange) keyword specified, then the **<property>Compute** method is called at the specified times.

This functionality is implemented in the **<property>Get** and **<property>Set** methods. If you override either of those methods, then property computations do not work unless there are provisions in the overridden method implementations to trigger computations.

**Default**

If you omit this keyword, this property is not computed.

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_sqlcomputeonchange"></a>

### SqlComputeOnChange (Property Keyword)

This keyword controls when the [property](#ROBJ_property_syntax) is recomputed. Applies only to triggered computed properties.

**Usage**

To specify when a property is recomputed, use the following syntax:

```objectscript
Property name As classname [ SqlComputed, SqlComputeCode=sqlcomputecode, SqlComputeOnChange =
propertynames ];
```

Where:

- *sqlcomputecode* specifies the code used the compute the property, as described in [SqlComputeCode](#ROBJ_property_sqlcomputecode). If the compute code is defined in a `PropertyComputation` method instead, omit `SqlComputeCode`. For more details, see [Computed Values](GSQL.md#GSQL_tables_class_datavalues_computed).
- *propertynames* is either a single property name or a comma-separated list of property names. This value can also include the values `%%INSERT` or `%%UPDATE`. Note that you must use the actual property names, rather than the values given by SqlFieldname.

**Details**

This keyword applies only to triggered computed properties; it is ignored for other properties. (A triggered computed property is a property for which [SqlComputed](#ROBJ_property_sqlcomputed) is true and [SqlComputeCode](#ROBJ_property_sqlcomputecode) is specified, but for which [Calculated](#ROBJ_property_calculated) and [Transient](#ROBJ_property_transient) are both false. See [Defining a Computed Property](GOBJ.md#GOBJ_proplit_computed).)

This keyword controls the conditions under which this property is recomputed. Recomputation can result from:

- The modification of any specified properties.
- The occurrence of a triggering event.

If the keyword has a value of `%%INSERT` or `%%UPDATE`, then **INSERT** or **UPDATE** calls, respectively, specify event-triggered computation of the value of the field (property).

- With `%%INSERT`, InterSystems IRIS computes the field value when a row is inserted into the table. InterSystems IRIS invokes the code specified in the [SQLComputeCode](#ROBJ_property_sqlcomputecode) keyword to set the value. If [SQLComputeCode](#ROBJ_property_sqlcomputecode) uses the same field as an input value, then InterSystems IRIS uses the value explicitly provided for that field; if no value is given, InterSystems IRIS uses the [InitialExpression](#ROBJ_property_initialexpression) (if this is specified) or null (if InitialExpression is not specified).
- With `%%UPDATE`, InterSystems IRIS computes the field value when a row is inserted into the table and recomputes it when a row is updated. In both cases, InterSystems IRIS invokes the code specified in the [SQLComputeCode](#ROBJ_property_sqlcomputecode) keyword to set the value. If [SQLComputeCode](#ROBJ_property_sqlcomputecode) uses the same field as an input value, then InterSystems IRIS uses the value explicitly provided for that field; if no value is given, InterSystems IRIS uses the previous field value.

Any event-triggered computation occurs immediately before validation and normalization (which themselves are followed by writing the value to the database).

In this example, property `LastUpdate` is updated with the current date and time when a row is inserted or updated:

```objectscript
Property LastUpdate As %TimeStamp [ SqlComputeCode = {set {*}=$ZDATETIME($HOROLOG,3)}, SqlComputed,
SqlComputeOnChange = (%%INSERT, %%UPDATE) ];
```

> [!NOTE]
> Event-triggered computation of a field’s value may override any explicitly specified value for the property, depending on the code that computes the property’s value.

**Default**

The default value for the SqlComputeOnChange keyword is an empty string.

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_sqlfieldname"></a>

### SqlFieldName (Property Keyword)

Specifies the field name to use for this [property](#ROBJ_property_syntax) in the SQL projection. Applies to persistent classes.

**Usage**

To override the default name for this property when the table is projected to SQL, use the following syntax:

```objectscript
Property name As classname [ SqlFieldName = sqlfieldname ];
```

Where *sqlfieldname* is an SQL identifier.

**Details**

This keyword specifies the column name used to identify the property in its SQL projection.

**Default**

If you omit this keyword, the property name is used as the SQL column name.

**See Also**

- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_sqllistdelimiter"></a>

### SqlListDelimiter (Property Keyword)

Specifies the delimiter character used within SQL for lists. Applies to list [properties](#ROBJ_property_syntax) in persistent classes. For use only by legacy applications.

**Usage**

To specify the delimiter character used within SQL for this list property, use the following sytnax:

```objectscript
Property Name As List Of Classname [ SqlListDelimiter = """delimiter""", SqlListType = DELIMITED ];
```

Where *delimiter* is a delimiter character.

**Details**

This keyword specifies the delimiter character used within SQL for this property if it is a list and if [SqlListType](#ROBJ_property_sqllisttype) is `DELIMITED` or `SUBNODE`. This keyword is provided to support legacy applications.

**Default**

The default value for the SqlListDelimiter keyword is an empty string.

**Example**

```objectscript
Property Things As list Of %String [ SqlListDelimiter = """,""", SqlListType = DELIMITED ];
```

**See Also**

- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_sqllisttype"></a>

### SqlListType (Property Keyword)

Specifies the values of this field are represented in memory in SQL and stored on disk. Applies only to list [properties](#ROBJ_property_syntax) in persistent classes. For use only by legacy applications.

**Usage**

```objectscript
Property Name As List Of Classname [ SqlListType = sqllisttype ];
```

Where *sqllisttype* is one of the following:

- `LIST` — the list is stored in $List() format in memory and on disk. This is the default.
- `DELIMITED` — the list is stored as a delimited string in memory and on disk. The delimiter is specified by [SqlListDelimiter](#ROBJ_property_sqllistdelimiter) keyword.
- `SUBNODE` — the list is stored in subnodes on disk; that is, each list element in a separate global node. The in-memory value of the field is $List format if [SqlListDelimiter](#ROBJ_property_sqllistdelimiter) is not specified. If [SqlListDelimiter](#ROBJ_property_sqllistdelimiter) is specified, the in-memory format is a delimited string.

**Details**

SqlListType controls how the values of a field are represented in memory in SQL, and how they stored on disk.

This keyword is provided to support legacy applications.

**Default**

The default is `LIST`.

**See Also**

- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_property_transient"></a>

### Transient (Property Keyword)

Specifies whether the [property](#ROBJ_property_syntax) is stored in the database. Applies only to persistent classes.

**Usage**

To specify that the property is not stored in the database, use the following syntax:

```objectscript
Property name As classname [ Transient ];
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

In the case of a persistent class, specifies that the property is not stored in the database.

Note that InterSystems IRIS validates transient properties in the same way as other properties. For example, when you try to save the object, the system validates all its properties, including any transient properties.

**Default**

If this keyword is omitted, the property is not transient.

**See Also**

- [Defining a Computed Property](GOBJ.md#GOBJ_proplit_computed)
- [Defining and Using Literal Properties](GOBJ.md#GOBJ_proplit)
- [Working with Collections](GOBJ.md#GOBJ_propcoll)
- [Working with Streams](GOBJ.md#GOBJ_propstream)
- [Defining and Using Object-Valued Properties](GOBJ.md#GOBJ_propobj)
- [Defining and Using Relationships](GOBJ.md#GOBJ_relationships)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_query"></a>

## Query Syntax and Keywords

This reference describes the syntax and keywords that apply to a class query.

<a id="ROBJ_query_syntax"></a>

### Syntax of Queries in Class Definitions

Describes the structure of a query definition.

**Introduction**

A class query is a named query that is part of a class structure and that can be accessed via dynamic SQL.

You can define class queries within any class; there is no requirement to contain them within persistent classes.

**Details**

A query definition has the following structure:

```
/// description
Query name(formal_spec) As classname [ keyword_list ]
{ implementation }
```

Where:

- *description* (optional) is intended for display in the Class Reference. The description is blank by default. See [Creating Class Documentation](GOBJ.md#GOBJ_classdoc).
- *name* (required) is the name of the query. This must be a [valid class member name](RCOS.md#RCOS_appx_identifiers_class_members), and must not conflict with any other class member names.
- *formal_spec* (optional) specifies the list of arguments that are passed to the query.

  Specifically, this is the list of arguments that are passed to the query via the `Execute()` method of the associated query class.

  See the comments for *formal_spec* in [Syntax of Methods in Class Definitions](#ROBJ_method_syntax).

- *classname* (required) specifies the query class used by this query.

  This is typically `%SQLQuery` for SQL-based queries and `%Query` for custom queries. See [Class Queries](GOBJ.md#GOBJ_queries).

> [!NOTE]
> Custom class queries are not supported for sharded classes.

- *keyword_list* (optional) is a comma-separated list of keywords that further define the query.

  See [Query Syntax and Keywords](#ROBJ_query) for a complete keyword list.

  If this list is omitted, also omit the square brackets.

- *implementation* (optional) is zero or more lines of code that define the query.

**See Also**

- [Defining and Using Class Queries](GOBJ.md#GOBJ_queries)
- [Defining and Calling Methods](GOBJ.md#GOBJ_methods)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Class Limits](RCOS.md#RCOS_appx_limits_classmem)

<a id="ROBJ_query_clientname"></a>

### ClientName (Query Keyword)

An alias used by client projections of this [query](#ROBJ_query_syntax).

**Usage**

To override the default name for the query when it is projected to a client language, use the following syntax:

```
Query name(formal_spec) As classname [ ClientName = clientname ] {    //implementation }
```

Where *clientname* is the name to use in the client language.

**Details**

This keyword lets you define an alternate name for a query when it is projected to a client language. This is especially useful if the query name contains characters that are not allowed in the client language.

**Default**

If you omit this keyword, the query name is used as the client name.

**See Also**

- [Defining and Using Class Queries](GOBJ.md#GOBJ_queries)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_query_final"></a>

### Final (Query Keyword)

Specifies whether this [query](#ROBJ_query_syntax) is final (cannot be overridden in subclasses).

**Usage**

To specify that a query is final, use the following syntax:

```
Query name(formal_spec) As classname [ Final ] {    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

A class member that is marked as *final* cannot be overridden in subclasses.

**Default**

If you omit this keyword, the query is not final.

**See Also**

- [Defining and Using Class Queries](GOBJ.md#GOBJ_queries)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_query_internal"></a>

### Internal (Query Keyword)

Specifies whether this [query](#ROBJ_query_syntax) definition is internal (not displayed in the class documentation).

**Usage**

To specify that this query definition is internal, use the following syntax:

```
Query name(formal_spec) As classname [ Internal ] {    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Default**

*Internal* class members are not displayed in the class documentation. This keyword is useful if you want users to see a class but not see all its members.

**Default**

If you omit this keyword, this query is displayed in the class documentation.

**See Also**

- [Defining and Using Class Queries](GOBJ.md#GOBJ_queries)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_query_private"></a>

### Private (Query Keyword)

Specifies whether the [query](#ROBJ_query_syntax) is private.

**Usage**

To specify this query is private, use the following syntax:

```
Query name(formal_spec) As classname [ Private ] {    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

Private class members can be used only by other members of the same class (or its subclasses). Note that other languages often use the word *protected* to describe this kind of visibility and use the word *private* to mean invisibility from subclasses.

**Default**

If you omit this keyword, this query is not private.

**See Also**

- [Defining and Using Class Queries](GOBJ.md#GOBJ_queries)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_query_requires"></a>

### Requires (Query Keyword)

Specifies a list of privileges a user or process must have to call this query.

**Usage**

To specify that this query should be restricted to users or processes that have the specified privileges, use the following syntax:

```
Query name(formal_spec) As classname [  Requires = privilegelist  ] {    //implementation }
```

Where *privilegelist* is either a single privilege or a comma-separated list of privileges, enclosed in quotation marks. Each privilege takes the form *resource*:*permission*, where *permission* is `Use`, `Read`, or `Write` (or the single-letter abbreviations `U`, `R`, or `W`). For example:

```
Requires="%DB_USER:R"
```

```
Requires="%DB_USER:READ"
```

To specify multiple permissions for one resource, concatenate the permissions (in either form) in any order. For example:

```
Requires="%DB_USER:RW"
```

```
Requires="%DB_USER:RWRITE"
```

```
Requires="%DB_USER:WR"
```

```
Requires="%DB_USER:WRITEREAD"
```

**Details**

The user or process must have all of the privileges in the list of privileges in order to call the query. Calling the query without the specified privileges results in a <PROTECT> error.

If a query inherits the Requires keyword from a superclass, you can add to the list of required privileges by setting a new value for the keyword. You cannot remove required privileges in this manner.

**Default**

If you omit this keyword, no special privileges are required to call this query.

**See Also**

- [Query Definitions](#ROBJ_classdef_query)
- [Defining and Using Class Queries](GOBJ.md#GOBJ_queries)
- [Privileges and Permissions](GSA.md#GSA_config_privs)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_query_soapbindingstyle"></a>

### SoapBindingStyle (Query Keyword)

Specifies the binding style or SOAP invocation mechanism used by this [query](#ROBJ_query_syntax), when it is used as a web method. Applies only in a class that is defined as a web service or web client.

**Usage**

To override the default binding style used by the query (when it is used as a web method), use the following syntax:

```
Query name(formal_spec) As classname [ WebMethod, SoapBindingStyle = soapbindingstyle ] {
//implementation }
```

Where *soapbindingstyle* is one of the following values:

- `document` — This web method uses document-style invocation.

  With this binding style, the SOAP messages are formatted as documents and typically have only one part.

  In the SOAP messages, the `<Body>` element typically contains a single child element. Each child of the `<Body>` element corresponds to a message part.

- `rpc` — This web method uses RPC (Remote Procedure Call)-style invocation.

  With this binding style, the SOAP messages are formatted as messages with multiple parts.

  In the SOAP messages, the `<Body>` element contains a single child element whose name is taken from the corresponding operation name. This element is a generated wrapper element, and it contains one child element for each argument in the argument list of the method.

> [!IMPORTANT]
> For a web service that you create manually, the default value of this keyword is usually suitable. When you generate a web client or service from a WSDL, InterSystems IRIS sets this keyword as appropriate for that WSDL; if you modify the value, your web client or service may no longer work.

**Details**

This keyword lets you specify the binding style used by this query when it is invoked as a web method.

For a given query, this keyword overrides the [SoapBindingStyle](#ROBJ_class_soapbindingstyle) class keyword.

**Default**

If you omit this keyword, the `style` attribute of `<soap:operation>` element is determined instead by the value for the [SoapBindingStyle](#ROBJ_class_soapbindingstyle) class keyword instead.

**Relationship to WSDL**

For information, see the entry for the [SoapBindingStyle](#ROBJ_method_soapbindingstyle) method keyword. (Note that the class keyword of the same name affects more parts of the WSDL than the method keyword and query keyword do.)

**Effect on SOAP Messages**

For information, see the entry for the [SoapBindingStyle](#ROBJ_class_soapbindingstyle) class keyword.

**See Also**

- [Defining and Using Class Queries](GOBJ.md#GOBJ_queries)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Creating Web Services and Web Clients](GSOAP.md)

<a id="ROBJ_query_soapbodyuse"></a>

### SoapBodyUse (Query Keyword)

Specifies the encoding used by the inputs and outputs of this [query](#ROBJ_query_syntax), when it is used as a web method. Applies only in a class that is defined as a web service or web client.

**Usage**

To override the default encoding used by the inputs and outputs of the query (when it is used as a web method), use the following syntax:

```
Query name(formal_spec) As classname [ WebMethod, SoapBodyUse = encoded ] {    //implementation }
```

Where *soapbodyuse* is one of the following values:

- `literal` — This web method uses literal data. That is, the XML within the `<Body>` of the SOAP message exactly matches the schema given in the WSDL.
- `encoded` — This web method uses SOAP-encoded data. That is, the XML within the `<Body>` of the SOAP message uses SOAP encoding as appropriate for the SOAP version being used, as required by the following specifications:
  - SOAP 1.1 ([https://www.w3.org/TR/2000/NOTE-SOAP-20000508/](https://www.w3.org/TR/2000/NOTE-SOAP-20000508/))
  - SOAP 1.2 ([https://www.w3.org/TR/soap12-part2/](https://www.w3.org/TR/soap12-part2/))

> [!IMPORTANT]
> For a web service that you create manually, the default value of this keyword is usually suitable. When you generate a web client or service from a WSDL, InterSystems IRIS sets this keyword as appropriate for that WSDL; if you modify the value, your web client or service may no longer work.

**Details**

This keyword lets you specify the encoding for the inputs and outputs of this query when it is invoked as a web method.

For a given query, this keyword overrides the [SoapBodyUse](#ROBJ_class_soapbodyuse) class keyword.

**Default**

If you omit this keyword, the value for the [SoapBodyUse](#ROBJ_class_soapbodyuse) class keyword is used instead.

**Relationship to WSDL and Effect on SOAP Messages**

For information, see the entry for the [SoapBodyUse](#ROBJ_class_soapbodyuse) class keyword.

**See Also**

- [Defining and Using Class Queries](GOBJ.md#GOBJ_queries)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Creating Web Services and Web Clients](GSOAP.md)

<a id="ROBJ_query_soapnamespace"></a>

### SoapNameSpace (Query Keyword)

Specifies the namespace at the binding operation level in the WSDL for this [query](#ROBJ_query_syntax). Applies only in a class that is defined as a web service or web client.

**Usage**

To override the default namespace at the binding operation level (when the query is used as a web method), use the following syntax:

```
Query name(formal_spec) As classname [ SoapNameSpace = "soapnamespace", WebMethod ] {    //implementation
 }
```

Where *soapnamespace* is a namespace URI. Note that if the URI includes a colon (`:`), the string must be quoted. That is, you can use the following:

```
Query MyQuery() [ SoapNameSpace = "http://www.mynamespace.org", WebMethod ]
```

Or the following:

```
Query MyQuery() [ SoapNameSpace = othervalue, WebMethod ]
```

But not the following:

```
Query MyQuery() [ SoapNameSpace = http://www.mynamespace.org, WebMethod ]
```

> [!IMPORTANT]
> For a web service that you create manually, the default value of this keyword is usually suitable. When you generate a web client or service from a WSDL, InterSystems IRIS sets this keyword as appropriate for that WSDL; if you modify the value, your web client or service may no longer work.

**Details**

This keyword lets you specify the XML namespace used by this query when it is invoked as a web method.

> [!NOTE]
> This keyword has an effect only if the query uses RPC-style binding. That is, the query (or the class that contains it) must be marked with [SoapBindingStyle](ROBJ.md#ROBJ_method_SoapBindingStyle) equal to `rpc`. (If you specify this keyword for a query that uses document-style binding, the WSDL will not be self-consistent.)

For details, see [Creating Web Services and Web Clients](GSOAP.md)

**Default**

If you omit this keyword, the web method is in the namespace specified by the *NAMESPACE* parameter of the web service or client class.

**Relationship to WSDL and Effect on SOAP Messages**

For information, see the entry for the [SoapNameSpace](#ROBJ_method_soapnamespace) method keyword.

**See Also**

- [Defining and Using Class Queries](GOBJ.md#GOBJ_queries)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Creating Web Services and Web Clients](GSOAP.md)

<a id="ROBJ_query_sqlname"></a>

### SqlName (Query Keyword)

Overrides the default name of the projected SQL stored procedure. Applies only if this [query](#ROBJ_query_syntax) is projected as an SQL stored procedure.

**Usage**

To override the default name used when the query is projected as an SQL stored procedure, use the following syntax:

```
Query name(formal_spec) As classname [ SqlProc, SqlName = sqlname ] {    //implementation }
```

Where *sqlname* is an SQL identifier.

**Details**

If this query is projected as an SQL stored procedure, then this name is used as the name of the stored procedure.

**Default**

If you omit this keyword, the query name is used as the SQL procedure name.

**See Also**

- [Defining and Using Class Queries](GOBJ.md#GOBJ_queries)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Defining and Using Stored Procedures](GSQL.md#GSQL_procedures)

<a id="ROBJ_query_sqlproc"></a>

### SqlProc (Query Keyword)

Specifies whether the query can be invoked as an SQL stored procedure.

**Usage**

To specify that the query can be invoked as an SQL stored procedure, use the following syntax:

```
Query name(formal_spec) As classname [ SqlProc ] {    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

This keyword specifies whether the query can be invoked as an SQL stored procedure. In this case, the query is visible via the `INFORMATION_SCHEMA.Routines` and `INFORMATION_SCHEMA.Parameters` tables.

**Default**

If you omit this keyword, the query cannot be invoked as an SQL stored procedure and the query is not visible in the `INFORMATION_SCHEMA.Routines` and `INFORMATION_SCHEMA.Parameters` tables.

**See Also**

- [Defining and Using Class Queries](GOBJ.md#GOBJ_queries)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Defining and Using Stored Procedures](GSQL.md#GSQL_procedures)

<a id="ROBJ_query_sqlview"></a>

### SqlView (Query Keyword)

Specifies whether to project this [query](#ROBJ_query_syntax) as an SQL view.

**Usage**

To specify that the query is projected as an SQL view, use the following syntax:

```
Query name(formal_spec) As classname [SqlView]  {    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

This keyword specifies whether InterSystems IRIS projects this query as an SQL view.

**Default**

If this keyword is omitted, InterSystems IRIS does not project this query as an SQL view.

**See Also**

- [Defining and Using Class Queries](GOBJ.md#GOBJ_queries)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Defining and Using Views](GSQL.md#GSQL_views)

<a id="ROBJ_query_sqlviewname"></a>

### SqlViewName (Query Keyword)

Overrides the default name of the projected SQL view. Applies only if this [query](#ROBJ_query_syntax) is projected as an SQL view.

**Usage**

To override the default name used when the query is projected as an SQL view, use the following syntax:

```
Query name(formal_spec) As classname [ SqlView, SqlViewName = "_Q1" ] {    //implementation }
```

Where *sqlviewname* is an SQL identifier.

**Details**

This keyword provides an SQL alias for the view projected from this query.

**Default**

If you omit this keyword, the SQL view name is the query name.

**See Also**

- [Defining and Using Class Queries](GOBJ.md#GOBJ_queries)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Defining and Using Views](GSQL.md#GSQL_views)

<a id="ROBJ_query_webmethod"></a>

### WebMethod (Query Keyword)

Specifies whether this [query](#ROBJ_query_syntax) is a web method. Applies only in a class that is defined as a web service or web client.

**Usage**

To specify that this query is a web method, use the following syntax:

```
Query name(formal_spec) As classname [ WebMethod ] {    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

This keyword specifies whether this class query is a web method and can be invoked via the SOAP protocol.

For requirements for a web method, see [Creating Web Services and Web Clients](GSOAP.md).

**Default**

If you omit this keyword, the query cannot be invoked as a web method.

**Generated Class**

When you add this keyword to a class query and compile the class, the class compiler generates two additional classes:

- *Package.OriginalClass.QueryName*
- *Package.OriginalClass.QueryName*`.DS`

Where *Package.OriginalClass* is the class that contains the web method, and *QueryName* is the name of class query.

For example, suppose that you start with the class `ROBJDemo.QueryWS` and you add a class query to it named `MyQuery`. When you add the WebMethod keyword to that class query and compile it, the class compiler generates the following additional classes:

- `ROBJDemo.QueryWS.MyQuery`
- `ROBJDemo.QueryWS.MyQuery.DS`

Do not modify or directly use these generated classes; they are is intended only for internal use.

**Relationship to WSDL**

For a web service, this keyword also affects the generated WSDL, which now contains the additional elements needed to represent this web method.

**See Also**

- [Defining and Using Class Queries](GOBJ.md#GOBJ_queries)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)
- [Creating Web Services and Web Clients](GSOAP.md)

<a id="ROBJ_trigger"></a>

## Trigger Syntax and Keywords

This reference describes the syntax and keywords that apply to an SQL trigger, which you can define in persistent classes.

<a id="ROBJ_trigger_syntax"></a>

### Syntax of Triggers in Class Definitions

Describes the structure of a trigger definition.

**Introduction**

Triggers are code segments executed when specific events occur in InterSystems SQL. InterSystems IRIS supports triggers based on the execution of INSERT, UPDATE, and DELETE commands. The specified code will be executed either immediately before or immediately after the relevant command is executed, depending on the trigger definition. Each event can have multiple triggers as long as they are assigned an execution order.

You can add trigger definitions to persistent classes. They are not meaningful in other kinds of classes.

**Details**

A trigger definition has the following structure:

```
/// description
Trigger name [ keyword_list ]
{ implementation }
```

Where:

- *description* (optional) is intended for display in the Class Reference. The description is blank by default. See [Creating Class Documentation](GOBJ.md#GOBJ_classdoc).
- *name* (required) is the name of the trigger. This must be a [valid class member name](RCOS.md#RCOS_appx_identifiers_class_members), and must not conflict with any other class member names.
- *keyword_list* (required) is a comma-separated list of keywords that further define the trigger.

  See [Trigger Syntax and Keywords](#ROBJ_trigger) for a complete keyword list.

- *implementation* (required) is zero or more lines of code that define the code that is to be executed when the trigger is fired.

**Example**

```objectscript
/// This trigger updates the LogTable after every insert
Trigger LogEvent [ Event = INSERT, Time = AFTER ]
{
    // get row id of inserted row
    NEW id
    SET id = {ID}
    // INSERT value into Log table
    &sql(INSERT INTO LogTable (TableName, IDValue) VALUES ('MyApp.Person', :id))
}
```

**See Also**

- [Using Triggers](GSQL.md#GSQL_triggers)
- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Class Limits](RCOS.md#RCOS_appx_limits_classmem)

<a id="ROBJ_trigger_codemode"></a>

### CodeMode (Trigger Keyword)

Specifies how this [trigger](#ROBJ_trigger_syntax) is implemented.

**Usage**

To specify how a trigger is implemented, use the following syntax:

```
Trigger name [ Event = sqlevent, CodeMode = codemode ]  {    //implementation }
```

Where *codemode* is one of the following:

- `code` — this trigger is implemented as lines of code (the default).
- `objectgenerator` — this trigger is a trigger generator.

> [!NOTE]
> There is an older value for this keyword (`generator`), which is only present for compatibility reasons. Newer applications should use `objectgenerator`.

**Details**

This keyword specifies how a given trigger is implemented.

By default, the trigger code consists of one or more lines of code to be executed when the trigger is fired.

If CodeMode is `objectgenerator`, however, the trigger is actually a trigger generator. A trigger generator is a program invoked by the class compiler that generates the actual implementation for the given trigger. In this case, the trigger code is responsible for the generated code. The logic is similar to that for method generators; see [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators).

**Default**

The default value is `code`. That is, by default, a trigger is not a trigger generator.

**See Also**

- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Using Triggers](GSQL.md#GSQL_triggers)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_trigger_event"></a>

### Event (Trigger Keyword)

Specifies the SQL events that will fire this [trigger](#ROBJ_trigger_syntax). Required (no default).

**Usage**

To specify the SQL events that will fire the trigger, use the following syntax:

```
Trigger name [ Event = sqlevent, Time = AFTER ] {    //implementation }
```

Where *sqlevent* is one of the following values:

- `DELETE` — this trigger is fired during an SQL DELETE operation.
- `INSERT` — this trigger is fired during an SQL INSERT operation.
- `UPDATE` — this trigger is fired during an SQL UPDATE operation.
- `INSERT/UPDATE` — this trigger is fired during an SQL Insert operation or an SQL UPDATE operation.
- `INSERT/DELETE` — this trigger is fired during an SQL Insert operation or an SQL DELETE operation.
- `UPDATE/DELETE` — this trigger is fired during an SQL Update operation or an SQL DELETE operation.
- `INSERT/UPDATE/DELETE` — this trigger is fired during an SQL INSERT operation, an SQL UPDATE operation, or an SQL DELETE operation.

**Details**

This keyword specifies the SQL events that will fire the trigger.

**Default**

There is no default. When you define a trigger, you must specify a value for this keyword.

**See Also**

- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Using Triggers](GSQL.md#GSQL_triggers)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_trigger_final"></a>

### Final (Trigger Keyword)

Specifies whether this [trigger](#ROBJ_trigger_syntax) is final (cannot be overridden in subclasses).

**Usage**

To specify that a trigger is final, use the following syntax:

```
Trigger name [ Event = sqlevent, Final ] {    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

A class member that is marked as *final* cannot be overridden in subclasses.

**Default**

If you omit this keyword, the trigger is not final.

**See Also**

- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Using Triggers](GSQL.md#GSQL_triggers)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_trigger_foreach"></a>

### Foreach (Trigger Keyword)

Controls when the [trigger](#ROBJ_trigger_syntax) is fired.

**Usage**

To specify when the trigger is fired, use the following syntax:

```
Trigger name [ Event = sqlevent, Foreach = foreach ]  {    //implementation }
```

Where *foreach* is one of the following values:

- `row` — This trigger is fired by each row affected by the triggering statement. For row-level triggers, you can set the [Language](#ROBJ_trigger_language) keyword to `objectscript` or `python`.
- `row/object` — This trigger is fired by each row affected by the triggering statement or by changes via object access. For row-level triggers, you can set the [Language](#ROBJ_trigger_language) keyword to `objectscript` or `python`.

  This option defines a *unified trigger*, so called because it is fired by data changes that occur via SQL or object access. In contrast, with other triggers, if you want to use the same logic when changes occur via object access, it is necessary to implement callbacks such as `%OnDelete()`.

- `statement` — This trigger is fired once for the whole statement. For statement-level triggers, you can set the [Language](#ROBJ_trigger_language) keyword to `objectscript` or `tsql`.

**Details**

Controls when the trigger is fired.

**Default**

If you omit this keyword, the trigger is a row-level trigger.

**Exception**

Row-level triggers are not supported for TSQL.

Statement-level triggers are not supported for Python.

**See Also**

- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Using Triggers](GSQL.md#GSQL_triggers)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_trigger_internal"></a>

### Internal (Trigger Keyword)

Specifies whether this [trigger](#ROBJ_trigger_syntax) definition is internal (not displayed in the class documentation).

**Usage**

To specify that this trigger definition is internal, use the following syntax:

```
Trigger name [ Event = sqlevent, Internal ] {    //implementation }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

*Internal* class members are not displayed in the class documentation. This keyword is useful if you want users to see a class but not see all its members.

**Default**

If you omit this keyword, this trigger is displayed in the class documentation.

**See Also**

- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Using Triggers](GSQL.md#GSQL_triggers)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_trigger_language"></a>

### Language (Trigger Keyword)

Specifies the language in which the [trigger](#ROBJ_trigger_syntax) is written.

**Usage**

To specify language in which the trigger is written, use the following syntax:

```
Trigger NewTrigger1 [ Event = sqlevent, Language = language ] {    //implementation }
```

Where *language* is one of the following values:

- `objectscript` — this trigger is written in ObjectScript (default).
- `python` — this trigger is written in Python.
- `tsql` — this trigger is written in TSQL. If you use this value, the trigger must be a statement-level trigger; that is, the setting of the [Foreach](#ROBJ_trigger_foreach) keyword must be `statement`.

**Details**

This keyword specifies the language in which the trigger is written.

**Default**

If you omit this keyword, the language is ObjectScript.

**See Also**

- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Using Triggers](GSQL.md#GSQL_triggers)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_trigger_newtable"></a>

### NewTable (Trigger Keyword)

Specifies the name of the transition table that stores the new values of the row or statement affected by the event for this [trigger](#ROBJ_trigger_syntax).

**Usage**

To specify the name of the transition table that stores the new values, use the following syntax:

```
Trigger name [ Event = sqlevent, OldTable = oldtable, NewTable = newtable ] {    //implementation }
```

Where *newtable* is the name of an SQL table in this namespace.

**Details**

Each trigger has access to the old and new values of the row or statement affected by the event, by means of transition tables (specified by the OldTable and NewTable keywords).

**Default**

The default value for the NewTable keyword is null.

**See Also**

- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Using Triggers](GSQL.md#GSQL_triggers)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_trigger_oldtable"></a>

### OldTable (Trigger Keyword)

Specifies the name of the transition table that stores the old values of the row or statement affected by the event for this [trigger](#ROBJ_trigger_syntax).

**Usage**

To specify the name of the transition table that stores the old values, use the following syntax:

```
Trigger name [ Event = sqlevent, OldTable = oldtable, NewTable = newtable ] {    //implementation }
```

Where *oldtable* is the name of an SQL table in this namespace.

**Details**

Each trigger has access to the old and new values of the row or statement affected by the event, by means of transition tables (specified by the OldTable and NewTable keywords).

**Default**

The default is an empty string.

**See Also**

- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Using Triggers](GSQL.md#GSQL_triggers)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_trigger_order"></a>

### Order (Trigger Keyword)

In the case of multiple [triggers](#ROBJ_trigger_syntax) for the same EVENT and TIME, specifies the order in which the triggers should be fired.

**Usage**

To specify the order in which this trigger is fired, relative to other triggers with the same EVENT and TIME, use the following syntax:

```
Trigger name [ Event = sqlevent, Order = n, Time = time ] {    //implementation }
```

Where *n* is an integer.

**Details**

In the case of multiple triggers for the same [EVENT](#ROBJ_trigger_event) and [TIME](#ROBJ_trigger_time), this keyword specifies the order in which the triggers should be fired.

**Default**

The default value is 0.

**See Also**

- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Using Triggers](GSQL.md#GSQL_triggers)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_trigger_sqlname"></a>

### SqlName (Trigger Keyword)

Specifies the SQL name to use for this [trigger](#ROBJ_trigger_syntax).

**Usage**

To override the default SQL name of this trigger, use the following syntax:

```
Trigger name [ Event = sqlevent, SqlName = sqlname, Time = time ] {    //implementation }
```

Where *sqlname* is an SQL identifier.

**Details**

If this trigger is projected to SQL, then this name is used as the SQL trigger.

**Default**

If you omit this keyword, the SQL trigger name is *triggername*, as specified in the trigger definition.

**See Also**

- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Using Triggers](GSQL.md#GSQL_triggers)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_trigger_time"></a>

### Time (Trigger Keyword)

Specifies whether the [trigger](#ROBJ_trigger_syntax) is fired before or after the event.

**Usage**

To specify whether the trigger is fired before or after the event, use the following syntax:

```
Trigger name [ Event = sqlevent, Time = time ] {    //implementation }
```

Where *time* is one of the following:

- `AFTER` — this trigger is fired after an event.
- `BEFORE` — this trigger is fired before an event.

**Details**

This keyword specifies whether the trigger is fired before or after the event.

**Default**

The default value is `BEFORE`.

**See Also**

- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Using Triggers](GSQL.md#GSQL_triggers)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_trigger_updatecolumnlist"></a>

### UpdateColumnList (Trigger Keyword)

Specifies one or more columns whose modification causes the [trigger](#ROBJ_trigger_syntax) to be fired by SQL. Available only for TSQL.

**Usage**

To specify the columns whose modification fires the trigger, use the following syntax:

```
Trigger name [ Event = sqlevent, UpdateColumnList = updatecolumnlist ]  {    //implementation }
```

Where *updatecolumnlist* is either a column name or comma-separated list of column names, enclosed in parentheses.

**Details**

This keyword specifies one or more columns whose modification causes the trigger to be fired. Note that this keyword is only available for TSQL.

**See Also**

- [Defining Method and Trigger Generators](GOBJ.md#GOBJ_generators)
- [Using Triggers](GSQL.md#GSQL_triggers)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_xdata"></a>

## XData Syntax and Keywords

This reference describes the syntax and keywords that apply to an XData block. Keywords (also known as *class attributes*) generally affect the compiler.

<a id="ROBJ_xdata_syntax"></a>

### Syntax of XData Blocks in Class Definitions

Describes the structure of an XData block.

**Introduction**

An XData block is a named unit of data that you include in a class definition, typically for use by a method in the class. Most frequently, it is a well-formed XML document, but it could consist of other forms of data, such as JSON or YAML.

**Details**

An XData block has the following structure:

```
/// description
XData name [ keyword_list ]
{
data
}
```

Where:

- *description* (optional) is intended for display in the Class Reference. The description is blank by default. See [Creating Class Documentation](GOBJ.md#GOBJ_classdoc).
- *name* (required) is the name of the XData block. This must be a [valid class member name](RCOS.md#RCOS_appx_identifiers_class_members), and must not conflict with any other class member names.
- *data* (optional) contains the payload of the XData block. If XML, it must be a well-formed document (with a single root element), without the XML declaration at its start.
- *keyword_list* (optional) is a comma-separated list of keywords that further define the XData block.

  See [XData Syntax and Keywords](#ROBJ_xdata) for a complete keyword list.

  If this list is omitted, also omit the square brackets.

**Example**

```objectscript
Class Demo.CoffeeMakerRESTServer Extends %CSP.REST
 {
  Parameter HandleCorsRequest = 1
  XData UrlMap [ XMLNamespace = "http://www.intersystems.com/urlmap" ]
  {
    <Routes>
      <Route Url="/test" Method="GET" Call="test"/>
      <Route Url="/coffeemakers" Method="GET" Call="GetAll" />
      <Route Url="/coffeemaker/:id" Method="GET" Call="GetCoffeeMakerInfo" />
      <Route Url="/newcoffeemaker" Method="POST" Call="NewMaker" />
      <Route Url="/coffeemaker/:id" Method="PUT" Call="EditMaker" />
      <Route Url="/coffeemaker/:id" Method="DELETE" Call="RemoveCoffeemaker"/>
   </Routes>
  }
```

**See Also**

- [Defining and Using XData Blocks](GOBJ.md#GOBJ_xdata)
- [Class Limits](RCOS.md#RCOS_appx_limits_classmem)

<a id="ROBJ_xdata_internal"></a>

### Internal (XData Keyword)

Specifies whether this [XData block](#ROBJ_xdata_syntax) is internal (not displayed in the class documentation). Note that the class documentation does not currently display XData at all.

**Usage**

To specify that this XData block is internal, use the following syntax:

```
XData name [ Internal ]  { }
```

Otherwise, omit this keyword or place the word `Not` immediately before the keyword.

**Details**

*Internal* class members are not displayed in the class documentation. This keyword is useful if you want users to see a class but not see all its members.

Note that the class documentation does not currently display XData blocks at all.

**See Also**

- [Defining and Using XData Blocks](GOBJ.md#GOBJ_xdata)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_xdata_mimetype"></a>

### MimeType (XData Keyword)

Specifies the MIME type of the [XData block](#ROBJ_xdata_syntax).

**Usage**

To specify the MIME type of an XData block, use syntax like the following:

```
XData name [ MimeType = mimetype ] { }
```

Where *mimetype* is a valid MIME type (more formally, the [Internet media type](https://en.wikipedia.org/wiki/Internet_media_type)).

**Details**

This keyword specifies the MIME type of the contents of the XData block. The Visual Studio Code [ObjectScript extension](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=GVSCO) provides colorization for the following MIME types:

- application/json
- text/html
- text/javascript
- text/css
- application/sql
- text/x-java-source
- application/python
- text/x-python
- text/xml
- application/xml

Other MIME types are not colorized.

**Default**

The default MIME type is `text/xml`

**See Also**

- [Defining and Using XData Blocks](GOBJ.md#GOBJ_xdata)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_xdata_schemaspec"></a>

### SchemaSpec (XData Keyword)

Specifies the XML schema against which this [XData block](#ROBJ_xdata_syntax) can be validated.

**Usage**

To specify an XML schema against which this XData block can be validated, use syntax like the following:

```
XData name [ SchemaSpec = "schemanamespaceURL schemaURL" ] { }
```

Where:

- *schemanamespaceURL* is the URI of the namespace to which the schema belongs
- *schemaURL* is the URL of the schema document

Note that there is a space character between these items. Also note the use of double quotes.

**Details**

This keyword specifies the XML schema against which this XData block can be validated.

**Default**

If you omit this keyword, the XData block does not provide an XML schema you can use to validate its contents.

**Example**

```
XData MyXData [ SchemaSpec = "http:///www.person.com http://www.MyCompany.com/schemas/person.xsd" ]
{
}
```

**See Also**

- [Defining and Using XData Blocks](GOBJ.md#GOBJ_xdata)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_xdata_xmlnamespace"></a>

### XMLNamespace (XData Keyword)

Specifies the XML namespace to which an [XData block](#ROBJ_xdata_syntax) belongs.

**Usage**

To specify the XML namespace to which an XData block belongs, use syntax like the following:

```
XData name [ XMLNamespace = "namespaceURL" ] { }
```

Where *namespaceURL* is the URI of the XML namespace. Note that this item is enclosed in double quotes.

**Details**

This keyword specifies the XML namespace to which an XData block belongs.

**Default**

If you omit this keyword, the contents of this XData block do not belong to any namespace.

**Example**

```
XData MyXData [ XMLNamespace = "http://www.mynamespace.org" ]
{
}
```

**See Also**

- [Defining and Using XData Blocks](GOBJ.md#GOBJ_xdata)
- [Introduction to Compiler Keywords](GOBJ.md#GOBJ_classes_keywords)

<a id="ROBJ_storage"></a>

## Storage Keywords

This reference describes the keywords that apply to the storage section of a class definition.

> [!NOTE]
> This reference does not formally introduce the syntax of storage definitions. For an introduction to storage definitions, see [Storage](GORIENT.md#GORIENT_persistence_storage). Also see [Storage Definitions and Storage Classes](GOBJ.md#GOBJ_storage).

<a id="ROBJ_storage_datalocation"></a>

### DataLocation (Storage Keyword)

Specifies where data is stored for this class.

**Synopsis**

```xml
<DataLocation>^Sample.PersonD</DataLocation>
```

**Value**

The value of element is a global name with optional leading subscripts.

**Description**

An expression that is the location where data is stored for this class. Normally this would be a global reference such as `^User.PersonD`. The global reference can also include one or more leading subscripts. For example, `^User.Data("Person")`.

It is also valid to use {%%PARENT} in the place of a global or local variable name in dependent classes (child classes within a parent-child relationship). For example, `{%%PARENT}(ChildData)`. *%%PARENT* evaluates to the parent’s ID qualified data location (data location plus parent’s ID subscript).

**Default Value**

The default value for the <DataLocation> element is an empty string in which case the default data location, `^MyApp.MyClassD`, is used (where `MyApp.MyClass` is the class name).

<a id="ROBJ_storage_defaultdata"></a>

### DefaultData (Storage Keyword)

Specifies the default data storage definition.

**Synopsis**

```xml
<DefaultData>MyData</DefaultData>
```

**Value**

The value of this element is the name of a data storage node within the current storage definition.

**Description**

Specifies the name of the DATA definition that the class compiler data structure generator uses to place any previously unstored properties. A property is unstored if it is storable but is not listed in any DATA definition.

If you add a new, non-transient, property to a persistent class definition, and do not explicitly define a storage location for it, then the class compiler will automatically find a storage location for the property within the storage node specified by the <DefaultData> element.

**Default Value**

The default value for the <DefaultData> element is an empty string.

<a id="ROBJ_storage_final"></a>

### Final (Storage Keyword)

Specifies that the storage definition cannot be modified by subclasses.

**Synopsis**

```xml
<Final>1</Final>
```

**Value**

The value of this element is boolean value.

**Description**

Specifies that the storage definition cannot be modified by subclasses.

**Default Value**

The default value for the <Final> element is false.

<a id="ROBJ_storage_idfunction"></a>

### IdFunction (Storage Keyword)

Specifies the system function to be used to assign new ID values for a persistent class using default storage.

**Synopsis**

```xml
<IdFunction>increment</IdFunction>
```

**Value**

The value of this element can be either `increment` (to use the `$increment` function) or `sequence` (to use the `$sequence` function).

**Description**

If a persistent class does not use an IdKey to determine object ID values, this element lets you specify the function used to assign ID values (either the [$increment](RCOS.md#RCOS_fincrement) function or the [$sequence](RCOS.md#RCOS_fsequence) function).

If the class uses the `$increment` function, new IDs are created by incrementing the value stored at the global location defined in the <IdLocation> element.

If the class uses the `$sequence` function, it may reserve blocks of IDs for greater speed in cases of rapid data ingestion. If not all of the reserved IDs are used, gaps in the ID numbers may result. These gaps may or may not be filled in when subsequent data is ingested. A side effect is that an instance of the class that has a higher ID is not necessarily newer than an instance of the class with a lower ID. In addition, the value at the global location defined in the <IdLocation> element is not directly related to any of the currently allocated IDs.

**Default Value**

The default value for the <IdFunction> element is `increment` for classes created using a class definition.

The default value for the <IdFunction> element is `sequence` for classes created using a DDL `CREATE TABLE` statement.

<a id="ROBJ_storage_idlocation"></a>

### IdLocation (Storage Keyword)

Specifies location of the ID counter.

**Synopsis**

```xml
<IdLocation>^Sample.PersonD</IdLocation>
```

**Value**

The value of this element is a global name with optional leading subscripts.

**Description**

This element lets you specify the global node that contains the counter used to assign object ID values.

By default, in a persistent class definition using default storage, this global location contains the highest assigned ID for an instance of the class. However this applies only if the <IdFunction> element is set to `increment` and the class does not use an IdKey. The value stored at this global location is not meaningful if the <IdFunction> element is set to `sequence`, and the location is not assigned a value if the class uses an IdKey.

**Default Value**

If not specified, a value for the <IdLocation> element is generated by the class compiler. Often, the value is *^MyApp.MyClassD* (where `MyApp.MyClass` is the class name), however, it may vary based on a number of factors. For more information on global names for persistent classes, see [Globals](GOBJ.md#GOBJ_storageglobals).

<a id="ROBJ_storage_indexlocation"></a>

### IndexLocation (Storage Keyword)

Specifies the default storage location for indexes.

**Synopsis**

```xml
<IndexLocation>^Sample.PersonI</IndexLocation>
```

**Value**

The value of this element is a global name with optional leading subscripts.

**Description**

This element lets you specify the global used for indexes for this class. If not specified, the index location is *^MyApp.MyClassI* (where `MyApp.MyClass` is the classn ame).

Note that you can also specify the storage of each index individually.

**Default Value**

The default value for the <IndexLocation> element is an empty string.

<a id="ROBJ_storage_sqlrowidname"></a>

### SqlRowIdName (Storage Keyword)

Specifies the name used for the row ID within SQL.

**Synopsis**

```xml
<SqlRowIdName>IdName</SqlRowIdName>
```

**Value**

The value of this element is an SQL identifier.

**Description**

This element lets you directly specify the name of the row (object) ID column projected to SQL.

**Default Value**

The default value for the <SqlRowIdName> element is an empty string.

<a id="ROBJ_storage_sqlrowidproperty"></a>

### SqlRowIdProperty (Storage Keyword)

Specifies the SQL RowId property.

**Synopsis**

```xml
<SqlRowIdProperty>prop</SqlRowIdProperty>
```

**Value**

The value of this element is an SQL identifier.

**Description**

This element is only used by classes that have been migrated from earlier InterSystems products.

**Default Value**

The default value for the <SqlRowIdProperty> element is an empty string.

<a id="ROBJ_storage_sqltablenumber"></a>

### SqlTableNumber (Storage Keyword)

Specifies the internal SQL table number.

**Synopsis**

```xml
<SqlTableNumber>123</SqlTableNumber>
```

**Value**

The value of this element is a table number.

**Description**

This element is only used by classes that have been migrated from earlier InterSystems products.

**Default Value**

The default value for the <SqlTableNumber> element is an empty string.

<a id="ROBJ_storage_state"></a>

### State (Storage Keyword)

Specifies the data definition used for a serial object.

**Synopsis**

```xml
<State>state</State>
```

**Value**

The value of this element is the name of a data definition within this storage definition.

**Description**

For a serial (embedded) class, this keyword indicates which data definition is used to define the serialized state of the object (how the object’s properties are arranged when they are serialized). This is also the default DATA definition to which the default structure generator will add unstored properties.

**Default Value**

The default value for the <State> element is an empty string.

<a id="ROBJ_storage_streamlocation"></a>

### StreamLocation (Storage Keyword)

Specifies the default storage location for stream properties.

**Synopsis**

```xml
<StreamLocation>^Sample.PersonS</StreamLocation>
```

**Value**

The value of this element is a global name with optional leading subscripts.

**Description**

This element lets you specify the default global used to store any stream properties within a persistent class. The value stored at the root location of this global is a counter that is incremented each time a stream value is stored for this class.

Note that you can also specify the storage of each stream property individually; see [Declaring Stream Properties](GOBJ.md#GOBJ_propstream_declaring).

**Default Value**

If not specified, a value for the <StreamLocation> element is generated by the class compiler. Often, the value is *^MyApp.MyClassS* (where `MyApp.MyClass` is the class name), however, it may vary based on a number of factors. For more information on global names for persistent classes, see [Globals](GOBJ.md#GOBJ_storageglobals).

<a id="ROBJ_storage_type"></a>

### Type (Storage Keyword)

Storage class used to provide persistence.

**Synopsis**

```xml
<Type>%Storage.Persistent</Type>
```

**Value**

The value of this element is a class name.

**Description**

This element specifies the storage class that provides persistence for this class.

The `%Storage.Persistent` class is the default storage class and provides the default storage structure.

The `%Storage.SQL` class is used for mapping classes to legacy data structures.

For serial (embedded) classes, this must be set to `%Storage.Serial` (which is set automatically by your IDE).

**Default Value**

The default value for the <Type> element is `%Storage.Persistent`.
