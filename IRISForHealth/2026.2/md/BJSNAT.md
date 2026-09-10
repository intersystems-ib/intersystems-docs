---
id: BJSNAT
title: Using the Native SDK for Node.js
product: IRISForHealth
version: 2026.2
release: Version 2026.2
doc_date: 2026-09-09
pages: 48
source_pdf: PDF/pdfs.zip!pdfs/pdfs/BJSNAT.pdf
source_url: "https://docs.intersystems.com/irisforhealth20262/csp/docbook/DocBook.UI.Page.cls?KEY=BJSNAT"
generated_by: pdf2md.py 1.0.0
---

# Using the Native SDK for Node.js

## Contents

- [1 Introduction to the Native SDK for Node.js](#1-introduction-to-the-native-sdk-for-nodejs)
- [2 Calling Class Methods from Node.js](#2-calling-class-methods-from-nodejs)
  - [2.1 Calling Class Methods from Node.js](#BJSNAT_call_method)
  - [2.2 Passing Arguments by Reference](#BJSNAT_call_classlib)
- [3 Controlling Database Objects from Node.js](#3-controlling-database-objects-from-nodejs)
  - [3.1 Introducing the Node.js External Server](#BJSNAT_gateway_intro)
  - [3.2 Creating Node.js Inverse Proxy Objects](#BJSNAT_gateway_irisobject_create)
  - [3.3 Controlling Database Objects with IRISObject](#BJSNAT_gateway_irisobject_objmethods)
- [4 Accessing Global Arrays with Node.js](#4-accessing-global-arrays-with-nodejs)
  - [4.1 Introduction to Global Arrays](#BJSNAT_globals_intro)
    - [4.1.1 Glossary of Global Array Terms](#BJSNAT_globals_intro_gloss)
    - [4.1.2 Global Naming Rules](#BJSNAT_globals_intro_gloss_valueless-node)
  - [4.2 Fundamental Node Operations](#BJSNAT_globals_nodes)
  - [4.3 Managing Global Arrays](#BJSNAT_globals_iter)
    - [4.3.1 Iterating Over a Set of Child Nodes](#BJSNAT_globals_iter_intro)
    - [4.3.2 Iteration with next()](#BJSNAT_globals_iter_loops)
    - [4.3.3 Testing for Child Nodes and Node Values](#BJSNAT_globals_iter_testing)
- [5 Managing Transactions and Locking with Node.js](#5-managing-transactions-and-locking-with-nodejs)
  - [5.1 Processing Transactions in Node.js](#BJSNAT_trans_control)
  - [5.2 Concurrency Control with Node.js](#BJSNAT_trans_lock)
- [6 Native SDK for Node.js Quick Reference](#6-native-sdk-for-nodejs-quick-reference)
  - [6.1 createConnection()](#BJSNAT_refapi_iris-package)
    - [6.1.1 Creating a Connection in Node.js](#BJSNAT_refapi_iris-package_createconn)
  - [6.2 Class Connection](#BJSNAT_refapi_class-connection)
    - [6.2.1 Class Connection Method Details](#BJSNAT_refapi_class-connection_details)
  - [6.3 Class Iris](#BJSNAT_refapi_class-iris)
    - [6.3.1 Class Iris Method Details](#BJSNAT_refapi_class-iris_methods)
  - [6.4 Class IRISList](#BJSNAT_refapi_class-iris-list)
    - [6.4.1 IRISList Constructor](#BJSNAT_refapi_iris-list_constructor)
    - [6.4.2 IRISList Method Details](#BJSNAT_refapi_iris-list_methods)
  - [6.5 Class IRISObject](#BJSNAT_refapi_class-iris-object)
    - [6.5.1 IRISObject Method Details](#BJSNAT_refapi_iris-object_methods)
  - [6.6 Class IRISReference](#BJSNAT_refapi_class-iris-reference)
    - [6.6.1 IRISReference Constructor](#BJSNAT_refapi_iris-reference_constructor)
  - [6.7 Class IRISGlobalNode](#BJSNAT_refapi_class-iris-global-node)
    - [6.7.1 IRISGlobalNode Constructor](#BJSNAT_refapi_iris-global-node_constructor)
  - [6.8 Class Iterator](#BJSNAT_refapi_class-iterator)
    - [6.8.1 IRISIterator Constructor](#BJSNAT_refapi_iris-iterator_constructor)

<a id="BJSNAT"></a><a id="BJSNAT_about"></a>

## 1 Introduction to the Native SDK for Node.js

See the [Table of Contents](#BJSNAT) for a detailed listing of the subjects covered in this document. See the [Node.js Native SDK Quick Reference](#BJSNAT_refapi) for a brief description of Native SDK classes and methods.

The InterSystems *Native SDK for Node.js* is a lightweight interface to powerful InterSystems IRIS® resources that were once available only through ObjectScript:

- [Call ObjectScript Methods](#BJSNAT_call) — call any embedded language classmethod from your Node.js application as easily as you can call native Node.js methods.
- [Manipulate Databse Objects](#BJSNAT_gateway) — use Node.js proxy objects to control embedded language class instances. Call instance methods and get or set property values as if the proxy objects were native Node.js objects.
- [Work with Global Arrays](#BJSNAT_globals) — directly access globals, the tree-based sparse arrays used to implement the InterSystems multidimensional storage model.
- [Use InterSystems Transactions and Locking](#BJSNAT_trans) — use Native SDK implementations of embedded language transactions and locking methods to work with InterSystems databases.

> [!NOTE]
> **Support for Node.js Relational Access**

  InterSystems also supports Node.js relational access. The *node-odbc* open source Node.js module is supported on both Windows and UNIX® based systems. See “[Support for Node.js Relational Access](BNETODBC.md#BNETODBC_support_nodeodbc)” in *Using the InterSystems ODBC Driver* for details.

**Native SDKs for other languages**

Versions of the Native SDK are also available for Java, .NET, and Python:

- [*Using the Native SDK for Java*](BJAVNAT.md)
- [*Using the Native SDK for .NET*](BNETNAT.md)
- [*Using the Native SDK for Python*](BPYNAT.md)

**More information about globals**

The following topics are highly recommended for developers who want to master the full power of globals:

- *Working with Globals* — Describes how to use globals in ObjectScript.
- *Using Multidimensional Storage (Globals)* — Provides more information about how multidimensional storage is implemented on the server.

<a id="BJSNAT_call"></a>

## 2 Calling Class Methods from Node.js

This section describes methods of class [`Iris`](#BJSNAT_refapi_class-iris) that allow you to call ObjectScript class methods directly from your Node.js application. See the following sections for details and examples:

- [Calling Methods from Node.js](#BJSNAT_call_method) — demonstrates how to call methods of ObjectScript classes.
- [Passing Arguments by Reference](#BJSNAT_call_classlib) — demonstrates how to pass method arguments with the `IRISReference` class.

> [!NOTE]
> The examples in this chapter assume that an `Iris` object named *irisjs* already exists and is connected to the server. The following code was used to create and connect it:

  ```
  const IRISNative = require('intersystems-iris')
  // Open a connection to the server and create an Iris object
    let connectionInfo = {
      host: '127.0.0.1',
      port: 51773,
      ns: 'USER',
      user: 'username',
      pwd: 'password'
    };
  const conn = IRISNative.createConnection(connectionInfo);
  const irisjs = conn.createIris();
  ```

  For more information, see the [Quick Reference](#BJSNAT_refapi) entries for [`createConnection()`](#BJSNAT_refapi_iris-package_create-connect) and [`createIris()`](#BJSNAT_refapi_iris-package_create-iris).

<a id="BJSNAT_call_method"></a>

### 2.1 Calling Class Methods from Node.js

The [`classMethodValue()`](#BJSNAT_refapi_iris_class-method-value) and [`classMethodVoid()`](#BJSNAT_refapi_iris_class-method-void) methods will work for most purposes, but if a specific return type is needed, the following [`Iris.` typecast methods](#BJSNAT_refapi_iris_class-method-value-typecast) are also available: `classMethodBoolean()`, `classMethodBytes()`, `classMethodDecimal()`, `classMethodNumber()`, `classMethodIRISList()`, `classMethodBigInt()`, `classMethodObject()`, and `classMethodString()`.

These methods all take string arguments for *class_name* and *method_name*, plus `0` or more method arguments.

The code in the following example calls class methods of several datatypes from an ObjectScript test class named `User.NativeTest`. (see listing “[ObjectScript Class User.NativeTest](#BJSNAT_call_method_coscode)” at the end of this section).

**Node.js calls to ObjectScript class methods**

The code in this example calls class methods of each supported datatype from ObjectScript test class `User.NativeTest` (listed immediately after this example). Assume that variable *irisjs* is a previously defined instance of class [`Iris`](#BJSNAT_refapi_class-iris) and is currently connected to the server (see “[Creating a Connection in Node.js](#BJSNAT_refapi_iris-package_createconn)”).

```
  const className = 'User.NativeTest';
  let cmValue = "";
  let comment = "";
  comment = ".cmBoolean() tests whether arguments 2 and 3 are equal: "
  cmValue = irisjs.classMethodBoolean(className,'cmBoolean',2,3);
  console.log(className + comment + cmValue);
  comment = ".cmBytes() returns integer arguments 72,105,33 as a byte array (string value 'Hi!'):
 "
  cmValue = irisjs.classMethodBytes(className,'cmBytes',72,105,33); //ASCII 'Hi!'
  console.log(className + comment + cmValue);
  comment = ".cmString() concatenates 'Hello' with argument string 'World': "
  cmValue = irisjs.classMethodString(className,'cmString','World');
  console.log(className + comment + cmValue);
  comment = ".cmLong() returns the sum of arguments 7+8: "
  cmValue = irisjs.classMethodBigInt(className,'cmLong',7,8);
  console.log(className + comment + cmValue);
  comment = ".cmDouble() multiplies argument 4.5 by 1.5: "
  cmValue = irisjs.classMethodNumber(className,'cmDouble',4.5);
  console.log(className + comment + cmValue);
  comment = ".cmList() returns a $LIST containing arguments 'The answer is ' and 42: "
  cmValue = irisjs.classMethodIRISList(className,"cmList","The answer is ",42);
  console.log(className + comment+cmValue.get(1)+cmValue.get(2) )
  comment = ".cmVoid() assigns argument value 75 to global node ^cmGlobal: "
  try {
    irisjs.kill('cmGlobal') // delete old ^cmGlobal if it exists
    irisjs.classMethodVoid(className,'cmVoid',75);
    cmValue = irisjs.get("cmGlobal");  //get current value of ^cmGlobal
  }
  catch {cmValue = 'method failed.'}
  console.log(className + comment + cmValue);
```

<a id="BJSNAT_call_method_coscode"></a>

This example demonstrates the [classMethodValue() Typecast Methods](#BJSNAT_refapi_iris_class-method-value-typecast) for each supported type. It omits [`classMethodValue()`](#BJSNAT_refapi_iris_class-method-value) (which returns an untyped value) and `classMethodObject()` (which is demonstrated in “[Controlling Database Objects with Node.js](#BJSNAT_gateway)”).

**ObjectScript Class User.NativeTest**

To run the previous example, this ObjectScript class must be compiled and available on the server:

```objectscript
Class User.NativeTest Extends %Persistent
  {
  ClassMethod cmBoolean(cm1 As %Integer, cm2 As %Integer) As %Boolean
  {
     Quit (cm1=cm2)
  }
  ClassMethod cmBytes(cm1 As %Integer, cm2 As %Integer, cm3 As %Integer) As %Binary
  {
     Quit $CHAR(cm1,cm2,cm3)
  }
  ClassMethod cmString(cm1 As %String) As %String
  {
     Quit "Hello "_cm1
  }
  ClassMethod cmLong(cm1 As %Integer, cm2 As %Integer) As %Integer
  {
     Quit cm1+cm2
  }
  ClassMethod cmDouble(cm1 As %Double) As %Double
  {
     Quit cm1 * 1.5
  }
  ClassMethod cmVoid(cm1 As %Integer)
  {
     Set ^cmGlobal=cm1
     Quit
  }
  ClassMethod cmList(cm1 As %String, cm2 As %Integer)
  {
     Set list = $LISTBUILD(cm1,cm2)
     Quit list
  }
}
```

You can test these methods by calling them from the Terminal. For example:

```objectscript
USER>write ##class(User.NativeTest).cmString("World")
Hello World
```

> [!NOTE]
> **Functions and Procedures**

Earlier versions of the Native SDK provided methods that directly accessed ObjectScript functions and procedures. These methods have been removed due to security concerns, and will return server errors if called. Functions and procedures can still be called indirectly by making them available as methods in an ObjectScript wrapper class.

<a id="BJSNAT_call_classlib"></a>

### 2.2 Passing Arguments by Reference

Most of the classes in the InterSystems Class Library use a calling convention where methods only return a `%Status` value. The actual results are returned in arguments passed by reference. The Native SDK supports pass by reference for methods by assigning the argument value to an instance of class `IRISReference` and passing that instance as the argument:

```
  const IRISNative = require('intersystems-iris')
  var ref_object = new IRISNative.IRISReference(null) // set initial value to 0
  var status = irisjs.classMethodObject("%SomeClass","SomeMethod", arglist, ref_object);
  var returned_value = ref_object.getValue();  // get the method result
```

The following example calls a standard Class Library method:

**Using pass-by-reference arguments**

This example calls `%SYS.DatabaseQuery.GetDatabaseFreeSpace()` to get the amount of free space (in MB) available in the `iristemp` database.

```
  const IRISNative = require('intersystems-iris')
  var freeMB = new IRISNative.IRISReference(null) // set initial value to 0
  const dir = "C:/InterSystems/IRIS/mgr/iristemp" // directory to be tested
  var value = "error"
  var status = 0
  console.log("Type of freeMB = "+ (typeof freeMB) + ", value = " + freeMB.getValue())
  try{
    console.log("Calling %SYS.DatabaseQuery.GetDatabaseFreeSpace()... ")
    status = irisjs.classMethodObject("%SYS.DatabaseQuery","GetDatabaseFreeSpace",dir,freeMB)
    value = freeMB.getValue()
  } catch {
    console.log("Call to class method GetDatabaseFreeSpace() returned error:")
  }
  console.log("(status=" + status + ") Free space in " + dir + " = " + value + "MB\n")
}
```

prints:

```
Type of freeMB=str(type(freeMB)), value=null
Calling %SYS.DatabaseQuery.GetDatabaseFreeSpace()...
(status=1) Free space in C:/InterSystems/IRIS/mgr/iristemp = 10MB
```

<a id="BJSNAT_gateway"></a>

## 3 Controlling Database Objects from Node.js

The Native SDK works together with InterSystems [External Servers](BEXTSERV.md), allowing your external Node.js application to control instances of database classes written in either ObjectScript or Embedded Python. Native SDK *inverse proxy objects* can use External Server connections to create a target database object, call the target’s instance methods, and get or set property values as easily as if the target were a native Node.js object.

This section covers the following topics:

- [Introducing the Node.js External Server](#BJSNAT_gateway_intro) — provides a brief overview of External Servers.
- [Creating Node.js Inverse Proxy Objects](#BJSNAT_gateway_irisobject_create) — describes methods used to create inverse proxy objects.
- [Controlling Database Objects with IRISObject](#BJSNAT_gateway_irisobject_objmethods) — demonstrates how inverse proxy objects are used.

<a id="BJSNAT_gateway_intro"></a>

### 3.1 Introducing the Node.js External Server

The Node.js External Server allows InterSystems IRIS embedded language objects and Node.js Native SDK objects to interact freely, using the same connection and working together in the same context (database, session, and transaction).

<a id="GENSYM__1"></a>

External Server architecture is described in detail in [*Using InterSystems External Servers*](BEXTSERV.md), but for the purposes of this discussion you can think of it as a simple black box connecting proxy objects on one side to target objects on the other:

**Figure 3–1: Node.js External Server System**

> **Figure 1** — image omitted (see PDF page 11)

As the diagram shows, a *forward proxy* is a database object that controls an external Node.js target object. The corresponding Native SDK object is an *inverse proxy* that controls a database target object from an external Node.js application, inverting the normal flow of control.

<a id="BJSNAT_gateway_irisobject_create"></a>

### 3.2 Creating Node.js Inverse Proxy Objects

You can create an inverse proxy object by obtaining the OREF of a database class instance (for example, by calling the `%New()` method of an ObjectScript class). The [`Iris`](#BJSNAT_refapi_class-iris).`classMethodObject()` method will return an [`IRISObject`](#BJSNAT_refapi_class-iris-object) instance if the call obtains a valid OREF. The following example uses `Iris.classMethodObject()` to create an inverse proxy object:

**Creating an instance of IRISObject**

```
      var proxy = irisjs.classMethodObject("User.TestInverse","%New");
```

- `classMethodObject()` calls the `%New()` method of an ObjectScript class named `User.TestInverse`
- The call to `%New()` creates a database instance of `User.TestInverse`.
- `classMethodObject()` returns inverse proxy object *proxy*, which is an instance of `IRISObject` mapped to the database instance.

  This example assumes that *irisjs* is a connected instance of class [`Iris`](#BJSNAT_refapi_class-iris) (see “[Creating a Connection in Node.js](#BJSNAT_refapi_iris-package_createconn)”). See “[Calling Class Methods from Node.js](#BJSNAT_call)” for more information on how to call class methods.

The following section demonstrates how *proxy* can be used to access methods and properties of the ObjectScript `User.TestInverse` instance.

<a id="BJSNAT_gateway_irisobject_objmethods"></a>

### 3.3 Controlling Database Objects with IRISObject

The `iris.`[`IRISObject`](#BJSNAT_refapi_class-iris-object) class provides several methods to control the database target object: [`invoke()`](#BJSNAT_refapi_iris-object_invoke) and [`invokeVoid()`](#BJSNAT_refapi_iris-object_invoke-void) call an instance method with or without a return value, and accessors [`get()`](#BJSNAT_refapi_iris-object_get) and [`set()`](#BJSNAT_refapi_iris-object_set) get and set a property value. .

This example uses an ObjectScript class named `User.TestInverse`, which includes declarations for methods `initialize()` and `add()`, and property *name*:

**ObjectScript sample class TestInverse**

```objectscript
Class User.TestInverse Extends %Persistent {
  Method initialize(initialVal As %String = "no name") {
    set ..name = initialVal
    return 0
  }
  Method add(val1 As %Integer, val2 As %Integer) As %Integer {
   return val1 + val2
  }
  Property name As %String;
}
```

The first line of the following example creates a new instance of `User.TestInverse` and returns inverse proxy object *proxy*, which is mapped to the database instance. The rest of the code uses *proxy* to access the target instance. Assume that a connected instance of `IRIS` named *irisjs* already exists (see “[Creating a Connection in Node.js](#BJSNAT_refapi_iris-package_createconn)”).

**Using inverse proxy object methods in Node.js**

```
  // Create an instance of User.TestInverse and return an inverse proxy object for it
  var proxy = irisjs.classMethodObject("User.TestInverse","%New");
  // instance method proxy.initialize() is called with one argument, returning nothing.
  proxy.invokeVoid('initialize', 'George');
  console.log("Current name is "+ proxy.get("name"));   // display the initialized property
value
  // instance method proxy.add() is called with two arguments, returning an int value.
  console.log("Sum of 2 plus 3 is " + proxy.invoke("add",2,3));
  // The value of property proxy.name is displayed, changed, and displayed again.
  proxy.set("name", "Einstein, Albert");  // sets the property to "Einstein, Albert"
  console.log("New name is "+ proxy.get("name"));   // display the new property value
```

This example uses the following methods to access methods and properties of the `User.TestInverse` instance:

- `IRISObject.`[`invokeVoid()`](#BJSNAT_refapi_iris-object_invoke-void) invokes the `initialize()` instance method, which initializes a property but does not return a value.
- `IRISObject.`[`invoke()`](#BJSNAT_refapi_iris-object_invoke) invokes instance method `add()`, which accepts two integer arguments and returns the sum as an integer.
- `IRISObject.`[`set()`](#BJSNAT_refapi_iris-object_set) sets the *name* property to a new value.
- `IRISObject.`[`get()`](#BJSNAT_refapi_iris-object_get) returns the value of property *name*.

This example used the variant `get()`, and `invoke()` methods, but the `IRISObject` class also provides datatype-specific [Typecast Methods](#BJSNAT_refapi_typecast-methods) for supported datatypes:

**IRISObject get() typecast methods**

In addition to the variant [`get()`](#BJSNAT_refapi_iris-object_get) method, `IRISObject` provides the following [`IRISObject.` typecast methods](#BJSNAT_refapi_iris-object_get-typecast): `getBytes()`, **getDecimal() getNumber() getBigInt()**, `getString()`, `getIRISList()`, and `getObject()`.

**IRISObject invoke() typecast methods**

In addition to [`invoke()`](#BJSNAT_refapi_iris-object_invoke) and [`invokeVoid()`](#BJSNAT_refapi_iris-object_invoke-void), `IRISObject` provides the following [`IRISObject.` typecast methods](#BJSNAT_refapi_iris-object_invoke-typecast): `invokeBytes()`, `invokeDecimal()`, `invokeBigInt()`, `invokeString()`, `invokeIRISList()`, and `invokeObject()`.

All of the `invoke()` methods take a string argument for *methodName* plus `0` or more method arguments. The arguments may be either Node.js objects, or values of supported datatypes. Database proxies will be generated for arguments that are not supported types.

`invoke()` can only call instance methods of an `IRISObject` instance. See “[Calling Database Methods from Node.js](#BJSNAT_call)” for information on how to call class methods.

<a id="BJSNAT_globals"></a>

## 4 Accessing Global Arrays with Node.js

The *Native SDK for Node.js* provides mechanisms for working with global arrays. The following topics are covered here:

- [Introduction to Global Arrays](#BJSNAT_globals_intro) — introduces global array concepts and provides a simple demonstration of how the Native SDK is used.
- [Fundamental Node Operations](#BJSNAT_globals_nodes) — demonstrates how use `set()`, `get()`, and `kill()` to create, access, and delete nodes in a global array.
- [Managing Global Arrays](#BJSNAT_globals_iter) — describes how to create and iterate over complex global arrays.

> [!NOTE]
> The examples in this chapter assume that an `Iris` object named *irisjs* already exists and is connected to the server. The following code was used to create and connect it:

  ```
  const IRISNative = require('intersystems-iris')
  // Open a connection to the server and create an Iris object
    let connectionInfo = {
      host: '127.0.0.1',
      port: 51773,
      ns: 'USER',
      user: 'username',
      pwd: 'password'
    };
  const conn = IRISNative.createConnection(connectionInfo);
  const irisjs = conn.createIris();
  ```

  For more information, see the [Quick Reference](#BJSNAT_refapi) entries for [`createConnection()`](#BJSNAT_refapi_iris-package_create-connect) and [`createIris()`](#BJSNAT_refapi_iris-package_create-iris).

<a id="BJSNAT_globals_intro"></a>

### 4.1 Introduction to Global Arrays

A global array, like all sparse arrays, is a tree structure rather than a sequential list. The basic concept behind global arrays can be illustrated by analogy to a file structure. Each *directory* in the tree is uniquely identified by a *path* composed of a *root directory* identifier followed by a series of *subdirectory* identifiers, and any directory may or may not contain *data*.

Global arrays work the same way: each *node* in the tree is uniquely identified by a *node address* composed of a *global* *name* identifier and a series of *subscript* identifiers, and a node may or may not contain a *value*. For example, here is a global array consisting of six nodes, two of which contain values:

```
   root -->|--> foo --> SubFoo='A'
           |--> bar --> lowbar --> UnderBar=123
```

Values could be stored in the other possible node addresses (for example, `root` or `root->bar`), but no resources are wasted if those node addresses are *valueless*. Unlike a directory structure, all nodes in a global array *must* have either a value or a subnode with a value. In InterSystems ObjectScript globals notation, the two nodes with values would be:

```
   root('foo','SubFoo')
   root('bar','lowbar','UnderBar')
```

In this notation, the global name (`root`) is followed by a comma-delimited *subscript list* in parentheses. Together, they specify the entire *node address* of the node.

This global array could be created by two calls to the Native SDK `set()` method. The first argument is the value to be assigned, and the rest of the arguments specify the node address:

```
  irisjs.set('A', 'root', 'foo', 'SubFoo');
  irisjs.set(123, 'root', 'bar', 'lowbar', 'UnderBar');
```

Global array `root` is does not exist until the first call assigns value `'A'` to node *root('foo','SubFoo')*. Nodes can be created in any order, and with any set of subscripts. The same global array would be created if we reversed the order of these two calls. The valueless nodes are created automatically, and will be deleted automatically when no longer needed.

The Native SDK code to create this array is demonstrated in the following example. An `IRISConnection` object establishes a connection to the server. The connection will be used by an instance of class [`Iris`](#BJSNAT_refapi_class-iris) named *irisjs*. Native SDK methods are then used to create a global array, read the resulting persistent values from the database, and delete the global array.

**The NativeDemo Program**

```
// Import the Native SDK module
const IRISNative = require('intersystems-iris')
// Open a connection to the server and create an Iris object
  let connectionInfo = {
    host: '127.0.0.1',
    port: 51773,
    ns: 'USER',
    user: 'username',
    pwd: 'password'
  };
const conn = IRISNative.createConnection(connectionInfo);
const irisjs = conn.createIris();
// Create a global array in the USER namespace on the server
  irisjs.set('A', 'root', 'foo', 'SubFoo');
  irisjs.set(123, 'root', 'bar', 'lowbar', 'UnderBar');
// Read the values from the database and print them
  let subfoo = irisjs.get('root', 'foo', 'SubFoo')
  let underbar = irisjs.get('root', 'bar', 'lowbar', 'UnderBar')
  console.log('Created two values: ');
  console.log('   root("foo","SubFoo")=' + subfoo);
  console.log('   root("bar","lowbar","UnderBar")=' + underbar);
// Delete the global array and terminate
  irisjs.kill('root'); // delete entire global array
  conn.close();
```

`NativeDemo` prints the following lines:

```
  Created two values:
     root("foo","SubFoo")="A"
     root("bar","lowbar","UnderBar")=123
```

In this example, method [`createConnection()`](#BJSNAT_refapi_iris-package_create-connect) defines a `Connection` object named *conn* that provides a connection to the database associated with the `USER` namespace. Native SDK methods perform the following actions:

- `Connection.`[`createIRIS()`](#BJSNAT_refapi_iris-package_create-iris) creates a new instance of `Iris` named *irisjs*, which will access the database through server connection *conn*.
- `Iris.`[`set()`](#BJSNAT_refapi_iris_set) creates new persistent nodes in database namespace `USER`.
- `Iris.`[`get()`](#BJSNAT_refapi_iris_get) queries the database and returns the values of the specified nodes.
- `Iris.`[`kill()`](#BJSNAT_refapi_iris_kill) deletes the specified root node and all of its subnodes from the database.

The next chapter provides detailed explanations and examples for all of these methods.

<a id="BJSNAT_globals_intro_gloss"></a>

#### 4.1.1 Glossary of Global Array Terms

See the previous section for an overview of the concepts listed here. Examples in this glossary will refer to the global array structure listed below. The *Legs* global array has ten nodes and three node levels. Seven of the ten nodes contain values:

```
  Legs                       // root node, valueless, 3 child nodes
    fish = 0                 // level 1 node, value=0
    mammal                   // level 1 node, valueless
      human = 2              // level 2 node, value=2
      dog = 4                // level 2 node, value=4
    bug                      // level 1 node, valueless, 3 child nodes
      insect = 6             // level 2 node, value=6
      spider = 8             // level 2 node, value=8
      millipede = Diplopoda  // level 2 node, value='Diplopoda', 1 child node
        centipede = 100      // level 3 node, value=100
```

**Child node**

The nodes immediately under a given parent node. The address of a child node is specified by adding exactly one subscript to the end of the parent [subscript list](#BJSNAT_globals_intro_gloss_subscript). For example, parent node *Legs('mammal')* has child nodes

<a id="BJSNAT_globals_intro_gloss_global-name"></a>

*Legs('mammal','human')* and *Legs('mammal','dog')*.

**Global name**

The identifier for the root node is also the name of the entire global array. For example, root node identifier `Legs` is the global name of global array *Legs*. Unlike subscripts, global names can only consist of letters, numbers, and periods (see [Global Naming Rules](#BJSNAT_globals_intro_naming)).

**Node**

An element of a global array, uniquely identified by a namespace consisting of a global name and an arbitrary number of subscript identifiers. A node must either contain a [value](#BJSNAT_globals_intro_gloss_value), have child nodes, or both.

**Node level**

<a id="BJSNAT_globals_intro_gloss_node-address"></a>

The number of subscripts in the node address. A ‘level 2 node’ is just another way of saying ‘a node with two subscripts’. For example, *Legs('mammal','dog')* is a level 2 node. It is two levels under root node *Legs* and one level under *Legs('mammal')*.

**Node address**

The complete namespace of a node, consisting of the global name and all subscripts. For example, node address *Legs('fish')* consists of root node identifier `Legs` plus a list containing one subscript, `'fish'`. Depending on context, *Legs* (with no subscript list) can refer to either the root node address or the entire global array.

**Root node**

The unsubscripted node at the base of the global array tree. The identifier for a root node is its [global name](#BJSNAT_globals_intro_gloss_global-name) with no subscripts.

**Subnode**

All descendants of a given node are referred to as *subnodes* of that node. For example, node *Legs('bug')* has four different subnodes on two levels. All nine subscripted nodes are subnodes of root node *Legs*.

<a id="BJSNAT_globals_intro_gloss_subscript"></a>

**Subscript / Subscript list**

All nodes under the root node are addressed by specifying the global name and a list of one or more subscript identifiers. Subscripts can be strings or numbers. The global name plus the subscript list is the [node address](#BJSNAT_globals_intro_gloss_node-address).

**Target address**

Many Native SDK methods require you to specify a valid node address that does not necessarily point to an existing node. For example, the [`set()`](#BJSNAT_refapi_iris_set) method takes a *value* argument and a target address, and stores the value at that address. If no node exists at the target address, a new node is created at that address.

<a id="BJSNAT_globals_intro_gloss_value"></a>

**Value**

A node can contain a value of any supported type. A node with no child nodes must contain a value; a node that has child nodes can be [valueless](#BJSNAT_globals_intro_gloss_valueless-node).

**Valueless node**

A node must either contain data, have child nodes, or both. A node that has child nodes but does not contain data is called a valueless node. Valueless nodes only exist as pointers to lower level nodes.

<a id="BJSNAT_globals_intro_gloss_valueless-node"></a><a id="BJSNAT_globals_intro_naming"></a>

#### 4.1.2 Global Naming Rules

Global names and subscripts obey the following rules:

- The length of a [node address](#BJSNAT_globals_intro_gloss_node-address) (totaling the length of the global name and all subscripts) can be up to 511 characters. (Some typed characters may count as more than one encoded character for this limit. For more information, see “Maximum Length of a Global Reference” in *General System Limits*).
- A [global name](#BJSNAT_globals_intro_gloss_global-name) can include letters, numbers, and periods (`'.'`), and can have a length of up to 31 significant characters. It must begin with a letter, and must not end with a period.
- A [subscript](#BJSNAT_globals_intro_gloss_subscript) can be a string, an integer, or a number. String subscripts are case-sensitive, and can contain any character (including non-printing characters). Subscript length is restricted only by the maximum length of a node address.

<a id="BJSNAT_globals_nodes"></a>

### 4.2 Fundamental Node Operations

This section demonstrates how to use the [`set()`](#BJSNAT_refapi_iris_set), [`get()`](#BJSNAT_refapi_iris_get), and [`kill()`](#BJSNAT_refapi_iris_kill) methods to create, access, and delete nodes. These methods have the following signatures:

```objectscript
  set (value, globalName, subscripts)
  get (globalName, subscripts)
  kill (globalName, subscripts)
```

- *value* is the item to be stored.
- *globalName* can only include letters, numbers, and periods (`'.'`), must begin with a letter, and cannot end with a period.
- *subscripts* can be strings, integers, or floating point numbers. A string subscript is case-sensitive and can include non-printing characters.

All of the examples in this section assume that a connected instance of class [`Iris`](#BJSNAT_refapi_class-iris) named *irisjs* already exists (see “[Creating a Connection in Node.js](#BJSNAT_refapi_iris-package_createconn)”).

**Setting and changing node values**

`Iris.`[`set()`](#BJSNAT_refapi_iris_set) takes a *value* argument and stores the value at the specified address.

If no node exists at that address, a new one is created.

The `set()` method can assign values of any supported datatype. In the following example, the first call to `set()` creates a new node at subnode address *myGlobal('A')* and sets the value of the node to string `'first'`. The second call changes the value of the subnode, replacing it with integer `1`.

```
  irisjs.set('first', 'myGlobal', 'A');     // create node myGlobal('A') = 'first'
  irisjs.set(1, 'myGlobal', 'A');   // change value of myGlobal('A') to 1.
```

`set()` is a polymorphic accessor that can create and change values of any supported datatype, as demonstrated in this example.

**Retrieving node values with get()**

`Iris.`[`get()`](#BJSNAT_refapi_iris_get) takes *globalname* and **subscripts* arguments and returns the value stored at the specified node address, or `None` if there is no value at that address.

```
  irisjs.set(23,'myGlobal','A');
  value_of_A = irisjs.get('myGlobal','A')
```

The `get()` method returns an untyped value. To return a specific datatype, use one of the [IRIS.get() typecast methods](#BJSNAT_refapi_iris_get-typecast). The following methods are available: `getBoolean()`, `getBytes()`, **getDecimal() getNumber() getBigInt()**, `getString()`, `getIRISList()`, and `getObject()`.

**Deleting a node or group of nodes**

`Iris.`[`kill()`](#BJSNAT_refapi_iris_kill) — deletes the specified node and all of its subnodes. The entire global array will be deleted if the root node is deleted or if all nodes with values are deleted.

Global array *myGlobal* initially contains the following nodes:

```
   myGlobal = <valueless node>
     myGlobal('A') = 0
       myGlobal('A',1) = 0
       myGlobal('A',2) = 0
     myGlobal('B') = <valueless node>
       myGlobal('B',1) = 0
```

This example will delete the global array by calling `kill()` on two of its subnodes. The first call will delete node *myGlobal('A')* and both of its subnodes:

```
  irisjs.kill('myGlobal','A')    // also kills myGlobal('A',1) and myGlobal('A',2)
```

The second call deletes the last remaining subnode with a value, killing the entire global array:

```
  irisjs.kill('myGlobal','B',1)  // deletes last value in global array myGlobal
```

- The parent node, *myGlobal('B')*, is deleted because it is valueless and now has no subnodes.
- Root node *myGlobal* is valueless and now has no subnodes, so the entire global array is deleted from the database.

<a id="BJSNAT_globals_iter"></a>

### 4.3 Managing Global Arrays

The Native SDK provides ways to iterate over part or all of a global array. The following topics describe the various iteration methods:

- [Iterating Over a Set of Child Nodes](#BJSNAT_globals_iter_intro) — describes how to iterate over all child nodes under a given parent node.
- [Iteration with next()](#BJSNAT_globals_iter_loops) — describes methods that provide more control over iteration.
- [Testing for Child Nodes and Node Values](#BJSNAT_globals_iter_testing) — describes how to find all subnodes regardless of node level, and identify which nodes have values.

<a id="BJSNAT_globals_iter_intro"></a>

#### 4.3.1 Iterating Over a Set of Child Nodes

Child nodes are sets of nodes immediately under the same parent node. Any child node address can be defined by appending one subscript to the subscript list of the parent. For example, the following global array has four child nodes under parent

<a id="BJSNAT_globals_iter_views_herolist"></a>

node *heroes('dogs')*:

**The heroes global array**

This global array uses the names of several heroic dogs (plus a reckless boy and a pioneering sheep) as subscripts. The values are birth years.

```
heroes                               // root node, no value, 2 child nodes
  heroes('dogs')                            // level 1, no value, 4 child nodes
    heroes('dogs','Balto') = 1919              // level 2, value=1919
    heroes('dogs','Hachiko') = 1923            // level 2, value=1923
    heroes('dogs','Lassie') = 1940             // level 2, value=1940, 1 child
      heroes('dogs','Lassie','Timmy') = 1954      // level 3, value=1954
    heroes('dogs','Whitefang') = 1906          // level 2, value=1906
  heroes('sheep')                           // level 1, no value, 1 child
    heroes('sheep','Dolly') = 1996             // level 2, value=1996
```

The following methods are used to create an iterator, define the direction of iteration, and set the starting point of the search:

- `Iris.`[`iterator()`](#BJSNAT_refapi_iris_iterator) returns an instance of `Iterator` for the child nodes of the specified target node.
- `Iterator.`[`reversed()`](#BJSNAT_refapi_iterator_reversed) — toggles direction of iteration between forward and reverse collation order.
- `Iterator.`[`startFrom()`](#BJSNAT_refapi_iterator_start-from) sets the iterator's starting position to the specified subscript. The subscript is an arbitrary starting point, and does not have to address an existing node.

**Read child node values in reverse order**

  The following code iterates over child nodes of *heroes('dogs')* in reverse collation order, starting with subscript `V`:

  ```
  // Iterate in reverse, seeking nodes lower than heroes('dogs','V') in collation order
    let iterDogs = irisjs.iterator('heroes','dogs').reversed().startFrom('V');
    let output = '\nDog birth years: ';
    for ([key,value] of iterDogs) {
      output += key + ':' + value + '  ';
    };
    console.log(output);
  ```

  This code prints the following output:

  ```
    Dog birth years: Lassie:1940  Hachiko:1923  Balto:1919
  ```

  In this example, two subnodes of *heroes('dogs')* are ignored:

  - Child node *heroes('dogs','Whitefang')* will not be found because it is outside of the search range (`Whitefang` is higher than `V` in collation order).
  - Level 3 node *heroes('dogs','Lassie','Timmy')* will not be found because it is a child of `Lassie`, not `dogs`.

    See the last section in this chapter (“[Testing for Child Nodes and Node Values](#BJSNAT_globals_iter_testing)”) for a discussion of how to iterate over multiple node levels.

> [!NOTE]
> **Collation Order**

    The order in which nodes are retrieved depends on the *collation order* of the subscripts. When a node is created, it is automatically stored it in the collation order specified by the storage definition. In this example, the child nodes of *heroes('dogs')* would be stored in the order shown (`Balto`, `Hachiko`, `Lassie`, `Whitefang`) regardless of the order in which they were created. For more information, see “Collation of Global Nodes”.

<a id="BJSNAT_globals_iter_loops"></a>

#### 4.3.2 Iteration with next()

The Native SDK also supports the standard `next()` and return type iterator methods:

- `Iterator.`[`next()`](#BJSNAT_refapi_iterator_next) — positions the iterator at the next child node (if one exists) and returns an object containing properties `done` and `value`. [Per the standard JavaScript iterator protocol](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Iteration_protocols), the `done` property will be `false` if there are no more nodes. When an iterator is created, it defaults to the `entries()` return type.
- `Iterator.`[`entries()`](#BJSNAT_refapi_iterator_entries) — sets the return type of the value to an array containing both the key (the top level subscript of the child node) and the node value. For example, the returned value for node *heroes(,'dogs','Balto')* would be `['Balto',1919]`.
- `Iterator.`[`keys()`](#BJSNAT_refapi_iterator_keys) — sets the return type of the value to return only the key (the top level subscript).
- `Iterator.`[`values()`](#BJSNAT_refapi_iterator_values) — sets the return type of the value to return only the node value.

In the following example, each call to the [`next()`](#BJSNAT_refapi_iterator_next) method sets variable *iter* to an array containing the current values for the iterator `done` and `value` properties. Since the [`keys()`](#BJSNAT_refapi_iterator_keys) method was called when the iterator was created, the `value` property will contain only the key (top level subscript) for the current child node of *heroes('dogs')*.

**Use next() to list the subscripts under node heroes('dogs')**

```
// Get a list of child subscripts under node heroes('dogs')
  let iterDogs = irisjs.iterator('heroes','dogs').keys();
  let output = "\nSubscripts under node heroes('dogs'): ";
  let iter = iterDogs.next();
  while (!iter.done) {
    output += iter.value + ' ';
    iter = iterDogs.next();
  }
  console.log(output);
```

This code prints the following output:

```
  Subscripts under node heroes('dogs'): Balto Hachiko Lassie Whitefang
```

<a id="BJSNAT_globals_iter_testing"></a>

#### 4.3.3 Testing for Child Nodes and Node Values

In the previous examples, the scope of the search is restricted to child nodes of *heroes('dogs')*. The iterator fails to find two values in global array [heroes](#BJSNAT_globals_iter_views_herolist) because they are under different parents:

- Level 3 node *heroes('dogs','Lassie','Timmy')* will not be found because it is a child of `Lassie`, not `dogs`.
- Level 2 node *heroes('sheep','Dolly')* is not found because it is a child of `sheep`, not `dogs`.

To search the entire global array, we need to find all of the nodes that have child nodes, and create an iterator for each set of child nodes. The `isDefined()` method provides the necessary information:

- `Iris.`[`isDefined()`](#BJSNAT_refapi_iris_is-defined) — can be used to determine if a node has a value, a subnode, or both. It returns one of the following values:
  - `0` — the specified node does not exist
  - `1` — the node exists and has a value
  - `10` — the node is valueless but has a child node
  - `11` — the node has both a value and a child node

The returned value can be used to determine several useful boolean values:

```
   let exists = (irisjs.isDefined(root,subscript) > 0);      // returns 1, 10, or 11
   let hasValue = (irisjs.isDefined(root,subscript)%10 > 0); // returns 1 or 11
   let hasChild = (irisjs.isDefined(root,subscript) > 9);    // returns 10 or 11
```

The following example consists of two methods:

- `findAllHeroes()` iterates over child nodes of the current node, and calls `testNode()` for each node. Whenever `testNode()` indicates that the current node has child nodes, `findAllHeroes()` creates a new iterator for the next level of child nodes.
- `testNode()` will be called for each node in the *heroes* global array. It calls `isDefined()` on the current node, and returns a boolean value indicating whether the node has child nodes. It also prints node information for each node.

**Method findAllHeroes()**

  This example processes a known structure, and traverses the various levels with simple nested calls. In the less common case where a structure has an arbitrary number of levels, a recursive algorithm could be used.

  ```
    function findAllHeroes() {
      const root = 'heroes';
      console.log('List all subnodes of root node '+root+':\n'+root)
      let iterRoot = irisjs.iterator(root);
      let hasChild = false;
      // Iterate over children of root node heroes
      for ([sub1,value] of iterRoot) {
        hasChild = testNode(value,root,sub1);
        // Iterate over children of heroes(sub1)
        if (hasChild) {
          let iterOne = irisjs.iterator(root,sub1);
          for ([sub2,value] of iterOne) {
            hasChild = testNode(value,root,sub1,sub2);
            // Iterate over children of heroes(sub1,sub2)
            if (hasChild) {
              let iterTwo = irisjs.iterator(root,sub1,sub2);
              for ([sub3,value] of iterTwo) {
                testNode(value,root,sub1,sub2,sub3); //no child nodes below level 3
              }
            } //end level 2
          }
        } //end level 1
      } // end main loop
    } // end findAllHeroes()
  ```

**Method testNode()**

  ```
    function testNode(value, root, ...subs) {
    // Test for values and child nodes
      let state = irisjs.isDefined(root,...subs);
      let hasValue = (state%10 > 0); // has value if state is 1 or 11
      let hasChild = (state > 9);    // has child if state is 10 or 11
    // format the node address output string
      let subList = Array.from(subs);
      let level = subList.length-1;
      let indent = '  ' + String('      ').slice(0,(level*2));
      let address = indent + root+'(' + subList.join() + ')';
    // Add node value to string and note special cases
      if (hasValue) { // ignore valueless nodes
        address += ' = ' + value;
        for (name of ['Timmy','Dolly']) {
          if (name == subList[level]) {
            address += ' (not a dog!)'
          }
        }
      }
      console.log(address);
      return hasChild;
    }
  }
  ```

  This method will write the following lines:

  ```
  List all subnodes of root node heroes:
  heroes
    heroes(dogs)
      heroes(dogs,Balto) = 1919
      heroes(dogs,Hachiko) = 1923
      heroes(dogs,Lassie) = 1940
        heroes(dogs,Lassie,Timmy) = 1954  (not a dog!)
      heroes(dogs,Whitefang) = 1906
    heroes(sheep)
      heroes(sheep,Dolly) = 1996  (not a dog!)
  ```

  The output of `testNodes()` includes some nodes that were not found in previous examples because they are not child nodes of *heroes('dogs')*:

  - *heroes('dogs','Lassie','Timmy')* is a child of `Lassie`, not `dogs`.
  - *heroes('sheep','Dolly')* is a child of `sheep`, not `dogs`.

<a id="BJSNAT_trans"></a>

## 5 Managing Transactions and Locking with Node.js

The *Native SDK for Node.js* provides transaction and locking methods that use the InterSystems transaction model, as described in the following sections:

- [Processing Transactions](#BJSNAT_trans_control) — describes how transactions are started, nested, rolled back, and committed.
- [Concurrency Control](#BJSNAT_trans_lock) — describes how to use the various lock methods.

For information on the InterSystems transaction model, see “Transaction Processing” in *Developing InterSystems Applications*.

<a id="BJSNAT_trans_control"></a>

### 5.1 Processing Transactions in Node.js

The `Iris` class provides the following methods for transaction processing:

- `Iris.`[`tCommit()`](#BJSNAT_refapi_iris_t-commit) — commits one level of transaction.
- `Iris.`[`tStart()`](#BJSNAT_refapi_iris_t-start) — starts a transaction (which may be a nested transaction).
- `Iris.`[`getTLevel()`](#BJSNAT_refapi_iris_get-t-level) — returns an `int` value indicating the current transaction level (0 if not in a transaction).
- `Iris.`[`increment()`](#BJSNAT_refapi_iris_increment) — increments or decrements a node value without locking the node.
- `Iris.`[`tRollback()`](#BJSNAT_refapi_iris_t-rollback) — rolls back all open transactions in the session.
- `Iris.`[`tRollbackOne()`](#BJSNAT_refapi_iris_t-rollback-one) — rolls back the current level transaction only. If this is a nested transaction, any higher-level transactions will not be rolled back.

The following example starts three levels of nested transaction, storing a different global node value at each transaction level. All three nodes are printed to prove that they have values. The example then rolls back the second and third levels and commits the first level. All three nodes are printed again to prove that only the first node still has a value.

***Controlling Transactions*****: Creating and rolling back three levels of nested transaction**

Assume that *irisjs* is a connected instance of class [`Iris`](#BJSNAT_refapi_class-iris) (see “[Creating a Connection in Node.js](#BJSNAT_refapi_iris-package_createconn)”).

```
  const node = 'myGlobal';
  console.log('Set three values in three different transaction levels:');
  for (let i=1; i<4; i++) {
    irisjs.tStart();
    let lvl = irisjs.getTLevel()
    irisjs.set(('Value'+lvl), node, lvl);
    let val = '<valueless>'
    if (irisjs.isDefined(node,lvl)%10 > 0) val = irisjs.get(node,lvl);
    console.log('  ' + node + '(' + i + ') = ' + val + ' (tLevel is ' + lvl + ')');
  }
// Prints: Set three values in three different transaction levels:
//         myGlobal(1) = Value1 (tLevel is 1)
//         myGlobal(2) = Value2 (tLevel is 2)
//         myGlobal(3) = Value3 (tLevel is 3)
  console.log('Roll back two levels and commit the level 1 transaction:');
  let act = ['  tRollbackOne','  tRollbackOne','       tCommit'];
  for (let i=3; i>0; i--) {
    if (i>1) {irisjs.tRollbackOne();} else {irisjs.tCommit();}
    let val = '<valueless>'
    if (irisjs.isDefined(node,i)%10 > 0) val = irisjs.getString(node,i);
    console.log(act[3-i]+' (tLevel='+irisjs.getTLevel()+'): '+node+'('+i+') = '+val);
  }
// Prints: Roll back two levels and commit the level 1 transaction:
//           tRollbackOne (tLevel=2): myGlobal(3) = <valueless>
//           tRollbackOne (tLevel=1): myGlobal(2) = <valueless>
//                tCommit (tLevel=0): myGlobal(1) = Value1
```

> [!CAUTION]
> When a transaction that uses [`increment()`](#BJSNAT_refapi_iris_increment) is rolled back (with either [`tRollback()`](#BJSNAT_refapi_iris_t-rollback) or [`tRollbackOne()`](#BJSNAT_refapi_iris_t-rollback-one)), counter values are ignored. The counter variables are not decremented because the resulting counter value may not be valid. Such a rollback could be disastrous for other transactions that use the same counter.

<a id="BJSNAT_trans_lock"></a>

### 5.2 Concurrency Control with Node.js

Concurrency control is a vital feature of multi-process systems such as InterSystems IRIS. It provides the ability to lock specific elements of data, preventing the corruption that would result from different processes changing the same element at the same time. The Native SDK transaction model provides a set of locking methods that correspond to ObjectScript commands (see “LOCK” in the *ObjectScript Reference*).

The following methods of class [`Iris`](#BJSNAT_refapi_class-iris) are used to acquire and release locks:

- `Iris.`[`lock()`](#BJSNAT_refapi_iris_lock) — locks the node specified by the *lockReference* and **subscripts* arguments. This method will time out after a predefined interval if the lock cannot be acquired.
- `Iris.`[`unlock()`](#BJSNAT_refapi_iris_unlock) — releases the lock on the node specified by the *lockReference* and **subscripts* arguments.
- `Iris.`[`releaseAllLocks()`](#BJSNAT_refapi_iris_release-all-locks) — releases all locks currently held by this connection.

*parameters:*

```
   lock(lockMode, timeout, lockReference, ...subscript)
   unlock(lockMode, lockReference, ...subscript)
   releaseAllLocks()
```

- *lockMode* — string specifying how to handle any previously held locks. Valid arguments are, `S` for shared lock, `E` for escalating lock, or `SE` for shared and escalating. Default is empty string (exclusive and non-escalating).
- *timeout* — number of seconds to wait before timing out when attempting to acquire a lock.
- *lockReference* — string starting with a circumflex (`^`) followed by the global name (for example, `^myGlobal`, *not* just `myGlobal`).

  *Important:* the `lockReference` parameter *must* be prefixed by a circumflex, unlike the `globalName` parameter used by most methods. Only `lock()` and `unlock()` use `lockReference` instead of `globalName`.

- *subscripts* — zero or more subscripts specifying the node to be locked or unlocked.

In addition to these methods, the [`Connection.`](#BJSNAT_refapi_class-connection)[`close()`](#BJSNAT_refapi_connection_close) method will release all locks and other connection resources.

> [!TIP]
> You can use the Management Portal to examine locks. Go to `System Operation > View Locks` to see a list of the locked items on your system.

> [!NOTE]
> A detailed discussion of concurrency control is beyond the scope of this document. See the following articles for more information on this subject:

- “Transaction Processing” in *Developing InterSystems Applications*
- “Managing the Lock Table” in *Using ObjectScript*
- “Locking and Concurrency Control” in the *Developing InterSystems Applications*
- “LOCK” in the *ObjectScript Reference*

<a id="BJSNAT_refapi"></a>

## 6 Native SDK for Node.js Quick Reference

This is a quick reference for the InterSystems IRIS Native SDK for Node.js, providing information on the `intersystems-iris` module and its classes:

- [createConnection()](#BJSNAT_refapi_iris-package) — creates a `Connection` object.
- Class [`Connection`](#BJSNAT_refapi_class-connection) connects an `Iris` object to an InterSystems IRIS instance.
- Class [`Iris`](#BJSNAT_refapi_class-iris) is the main entry point for the Native SDK.
- Class [`IRISList`](#BJSNAT_refapi_class-iris-list) provides methods for interacting with InterSystems IRIS lists.
- Class [`IRISObject`](#BJSNAT_refapi_class-iris-object) provides methods for interacting with objects in InterSystems IRIS via proxy objects.
- Class [`IRISReference`](#BJSNAT_refapi_class-iris-reference) lets you pass arguments by reference to database class methods.

<a id="BJSNAT_refapi_typecast-methods"></a>

- Class [`IRISGlobalNode`](#BJSNAT_refapi_class-iris-global-node) provides an iterable interface for globals and their nodes.
- Class [`Iterator`](#BJSNAT_refapi_class-iterator) provides methods to navigate a global array.

**Typecast Methods and Supported Datatypes**

Many Native SDK methods have built-in support for typecasting. Each of these classes has a generic method that returns a default value, plus a set of `typecast methods` that work exactly like the generic method but also cast the return value to a supported datatype: `boolean`, `Bytes` (an `ArrayBuffer`), `Number` (plus casts to `BigInt`, `Number`, and `Decimal`), `string`, `Object`, and `IRISList`. For example, `Iris.`[`get()`](#BJSNAT_refapi_iris_get) has corresponding typecast methods `getBoolean()`, `getBytes()`, and so forth.

To avoid lengthening this quick reference with dozens of nearly identical listings, all typecast methods are listed collectively after the generic version (for example, `Iris.get()` is followed by a section listing “[Iris.get() Typecast Methods](#BJSNAT_refapi_iris_get-typecast)”).

Sets of typecast methods are available for `Iris.`[classMethodValue()](#BJSNAT_refapi_iris_class-method-value-typecast), `Iris.`[get()](#BJSNAT_refapi_iris_get-typecast), `IRISObject.`[get()](#BJSNAT_refapi_iris-object_get-typecast), and `IRISObject.`[invoke()](#BJSNAT_refapi_iris-object_invoke-typecast).

<a id="BJSNAT_refapi_iris-package"></a><a id="BJSNAT_refapi_iris-package_create-connect"></a>

### 6.1 createConnection()

**createConnection()**

`intersystems-iris createConnection()` returns a new [`Connection`](#BJSNAT_refapi_class-connection) object and attempts to create a new connection to the database. The object will be open if the connection was successful. This method throws a `ValueError` exception if the connection attempt fails.

```
   (static) createConnection(connectionInfo, callback)   {"intersystems-iris-native".Connection}
```

The *host*, *port*, *ns*, *timeout*, and *logfile* from the last successful connection attempt are saved as properties of the connection object.

*parameters:*

- `connectionInfo` — A `connectionInfo` object containing connection properties. Valid properties are:
  - `host` — (required) String, the address or hostname of the target machine.
  - `port` — (required) Integer, the superserver port.
  - `ns` — (required) String, the namespace to start in.
  - `user` — String, the name of the user to log in as.
  - `pwd` — String, the password of the user.
  - `logfile` — String, the full path and name of a log file for this connection. If not specified or set to `-` (dash), the driver will not log information about the session. Logging is fairly system-intensive and should only be enabled for debugging.

    You can add a prefix the path specified by `logfile` with certain characters to change logging behavior:

    - `+` — Overwrite existing content, if any, in the log file.
    - `-` — Disable logging.
  - `timeout` — Integer, the amount of time (in milliseconds) before the connection attempt times out (default: `10`).
  - `sharedmemory` — Boolean, whether to use shared memory, if available, to communicate with InterSystems IRIS (default: `true`). If shared memory isn't available, the driver falls back to TCP. Specify `false` to only use TCP to communicate with InterSystems IRIS.
  - `sslconfig` — String or boolean, how to handle SSL connections. If not specified or set to `false`, the connection will be insecure. The method for enabling secure connections depends on your platform. For details, see TLS with JavaScript Clients:
    - Windows — Create `SSLDefs.ini` and create a definition for the host and port used by your application, and then set `sslconfig` to `true`.
    - Linux/MacOS — Create `SSLDefs.ini` with a definition for your application, set the environment variable `ISC_SSLconfigurations` to the path of `SSLDefs.ini`, and then set `sslconfig` to the definition you created.

      For details on `SSLDefs.ini`, see TLS and Windows with .ini File.

- `callback(error, connection)` — (Optional) A `onConnectionCallback` function with the following parameters:
  - `error` — The connection error.
  - `connection` — The `Connection` object.

<a id="BJSNAT_refapi_iris-package_createconn"></a>

#### 6.1.1 Creating a Connection in Node.js

The following example sets all properties of *connectionInfo* and creates a `Connection` object named *conn*. The *host*, *port*, *ns*, *timeout*, and *logfile* from the last successful connection attempt are saved as properties of the connection object.

```
      const IRISNative = require('@intersystems/intersystems-iris-native')
      let connectionInfo = {
        host: '127.0.0.1',
        port: 1972,
        ns: 'USER',
        user: 'username',
        pwd: 'password',
        sharedmemory: true
        timeout: 5,
        logfile: 'C:\temp\mylogfile.log'
      };
      const conn = IRISNative.createConnection(connectionInfo);
      irisjs = conn.createIRIS()
```

The *conn* object is used to create an instance of class `Iris` named *irisjs*. Most examples in this document assume that a connected instance of *irisjs* already exists.

<a id="BJSNAT_refapi_class-connection"></a>

### 6.2 Class Connection

The `Connection` class encapsulates a connection to the server. Instances of `Connection` are created and connected to the server by `intersystems-iris` method [`createConnection()`](#BJSNAT_refapi_iris-package_create-connect). The *hostname*, *port*, *namespace*, *timeout*, and *logfile* from the last successful connection attempt are saved as properties of the connection object. See the previous section (“[Module intersystems-iris createConnection()](#BJSNAT_refapi_iris-package)”) for details and examples.

> [!NOTE]
> The Native SDK for Node.js does not support list compression. To connect to an InterSystems IRIS database, ListFormat must be set to 0.

<a id="BJSNAT_refapi_class-connection_details"></a><a id="BJSNAT_refapi_connection_close"></a>

#### 6.2.1 Class Connection Method Details

**close()**

<a id="BJSNAT_refapi_iris-package_create-iris"></a>

`Connection.close()` closes the connection if it is open. Does nothing if the connection is already closed.

```
   close()
```

**createIRIS()**

`Connection.createIris()` returns a new instance of [`Iris`](#BJSNAT_refapi_class-iris) that uses this `Connection`. Throws an exception if the connection is closed.

```
   createIris()   {"intersystems-iris".Iris}
```

**isClosed()**

`Connection.isClosed()` returns `true` if the connection was successful, or `false` otherwise.

```
   isClosed()   {Boolean}
```

**isUsingSharedMemory()**

`Connection.isUsingSharedMemory()` returns `true` if the connection is open and using shared memory to connect to the instance of InterSystems IRIS.

```
   isUsingSharedMemory()   {Boolean}
```

**toString()**

`Connection.toString()` returns the properties of the connection as a JSON string, including the host, port, namespace, timeout, and logfile.

```
   toString()   {String}
```

<a id="BJSNAT_refapi_class-iris"></a>

### 6.3 Class Iris

To use the Native SDK, your application must create an instance of `Iris` with a connection to the database. Instances of `Iris` are created by calling `Connection.`[`createIris()`](#BJSNAT_refapi_iris-package_create-iris).

<a id="BJSNAT_refapi_class-iris_methods"></a><a id="BJSNAT_refapi_iris_class-method-value"></a>

#### 6.3.1 Class Iris Method Details

**classMethodValue()**

`Iris.classMethodValue()` calls a class method, passing zero or more arguments and returning the value as a type corresponding to the datatype of the ObjectScript return value. See “[Calling Class Methods from Node.js](#BJSNAT_call_method)” for details and examples.

This method has a corresponding set of [typecast methods](#BJSNAT_refapi_typecast-methods) (listed below).

```
  classMethodValue(className, methodName, ...args)   {any}
```

*parameters:*

- `className` — fully qualified name of the class to which the called method belongs.
- `methodName` — name of the class method.
- `...args` — zero or more method arguments of the following types:
  - `boolean`
  - `Buffer`
  - `Decimal`
  - `number`
  - `BigInt`
  - `string`
  - `IRISList`
- `callback` — a callback function with the signature `callback(err: Error, returnValue: any)`.

  This method has a corresponding set of [typecast methods](#BJSNAT_refapi_typecast-methods) (listed below). Also see [`classMethodVoid()`](#BJSNAT_refapi_iris_class-method-void), which is used to call methods that do not return a value.

<a id="BJSNAT_refapi_iris_class-method-value-typecast"></a>

**Iris.classMethod Typecast Methods**

  All of the `Iris.classMethodValue()` [typecast methods](#BJSNAT_refapi_typecast-methods) listed below work exactly like `Iris.`[`classMethodValue()`](#BJSNAT_refapi_iris_class-method-value), but also cast the return value to a specific type. See “[Calling Class Methods from Node.js](#BJSNAT_call_method)” for details and examples.

  ```
    classMethodBigInt(className, methodName, ...args)   {BigInt}
    classMethodBoolean(className, methodName, ...args)   {Boolean}
    classMethodBytes(className, methodName, ...args)   {Buffer}
    classMethodDecimal(className, methodName, ...args)   {Decimal}
    classMethodIRISList(className, methodName, ...args)   {IRISList}
    classMethodNumber(className, methodName, ...args)   {Number}
    classMethodString(className, methodName, ...args)   {String}
    classMethodObject(className, methodName, ...args)   {Object}
  ```

  *parameters:*

- `className` — fully qualified name of the class to which the method belongs.
- `methodName` — name of the class method.
- `...args` — zero or more method arguments of the following types:
  - String
  - Number
  - Decimal
  - BigInt
  - Buffer
  - IRISList

<a id="BJSNAT_refapi_iris_class-method-void"></a>

  - Object

**classMethodVoid()**

    `Iris.classMethodVoid()` calls an ObjectScript class method with no return value, passing zero or more arguments. See “[Calling Class Methods from Node.js](#BJSNAT_call_method)” for details and examples.

    ```
      classMethodVoid(className, methodName, ...args)
    ```

    *parameters:*

- `className` — fully qualified name of the class to which the called method belongs.
- `methodName` — name of the class method.
- `...args` — zero or more method arguments of the following types:
  - String
  - Number
  - Decimal
  - BigInt
  - Buffer
  - IRISList

    This method assumes that there will be no return value, but can be used to call any class method. If you use `classMethodVoid()` to call a method that returns a value, the method will be executed but the return value will be ignored. Also see `Iris.`[`classMethodValue()`](#BJSNAT_refapi_iris_class-method-value).

<a id="BJSNAT_refapi_iris_get"></a>

**get()**

    `Iris.get()` returns the value of the global node as a type corresponding to the ObjectScript datatype of the property.

    This method has a corresponding set of [typecast methods](#BJSNAT_refapi_typecast-methods) (listed below).

    ```
      get(globalName, ...subscripts)   {any}
    ```

    *parameters:*

- `globalName` — global name
- `subscripts` — zero or more subscripts specifying the target node

<a id="BJSNAT_refapi_iris_get-typecast"></a>

**Iris.get() Typecast Methods**

  All of the `Iris.get()` [typecast methods](#BJSNAT_refapi_typecast-methods) listed below work exactly like `Iris.`[`get()`](#BJSNAT_refapi_iris_get), but also cast the return value to a specific type.

  ```
    getBigInt(globalName, ...subscripts)   {BigInt}
    getBoolean(globalName, ...subscripts)   {Boolean}
    getBytes(globalName, ...subscripts)   {Buffer}
    getDecimal(globalName, ...subscripts)   {Decimal}
    getIRISList(globalName, ...subscripts)   {IRISList}
    getList(globalName, ...subscripts)   {IRISList}
    getNumber(globalName, ...subscripts)   {Number}
    getObject(globalName, ...subscripts)   {any}
    getString(globalName, subscripts)   {String}
  ```

  The `getList()` method is retained for backward compatibility. It is identical to `getIRISList()`, which should be preferred.

  *parameters:*

- `globalName` — global name
- `subscripts` — zero or more subscripts specifying the target node

**getAPIVersion()**

  `Iris.getAPIVersion()` returns the version number as a string for the Native SDK.

  ```
    getAPIVersion()   {String}
  ```

**getServerVersion()**

<a id="BJSNAT_refapi_iris_get-t-level"></a>

  `Iris.getServerVersion()` returns the version string for the currently connected InterSystems IRIS server.

  ```
    getServerVersion()   {String}
  ```

**getTLevel()**

  `Iris.getTLevel()` returns the number of nested transactions currently open in the session (1 if the current transaction is not nested, and 0 if there are no transactions open). This is equivalent to fetching the value of the ObjectScript `$TLEVEL` special variable. See “[Processing Transactions in Node.js](#BJSNAT_trans_control)” for details and examples.

  ```
    getTLevel()   {Number}
  ```

<a id="BJSNAT_refapi_iris_increment"></a>

**increment()**

  `Iris.increment()` increments the global node with the *incrementBy* argument and returns the new value of the global node. If there is no existing node at the specified address, a new node is created with the specified value. This method uses a very fast, thread-safe atomic operation to change the value of the node, so the node is never locked. See “[Processing Transactions in Node.js](#BJSNAT_trans_control)” for details and examples.

  ```
    increment(incrementBy, globalName, ...subscripts)   {Number}
  ```

  *parameters:*

- `incrementBy` — numeric value to which to set this node (`null` value sets global to `0`, decimal value will be truncated to an integer).
- `globalName` — global name
- `subscripts` — zero or more subscripts specifying the target node

  Common usage for $INCREMENT is to increment a counter before adding a new entry to a database. $INCREMENT provides a way to do this very quickly, avoiding the use of the LOCK command. See “$INCREMENT

<a id="BJSNAT_refapi_iris_is-defined"></a>

  and Transaction Processing” in the *ObjectScript Reference*.

**isDefined()**

  `Iris.isDefined()` returns a value that indicates whether a node has a value, a child node, or both.

  ```
    isDefined(globalName, ...subscripts)   {Number}
  ```

  Returns one of the following integer values:

- `0` if the node does not exist.
- `1` if the node has a value but no child nodes.
- `10` if the node is valueless but has one or more child nodes.
- `11` if the node has a both a value and child nodes.

  *parameters:*

<a id="BJSNAT_refapi_iris_iterator"></a>

- `globalName` — global name
- `subscripts` — zero or more subscripts specifying the target node

**iterator()**

  `Iris.iterator()` returns an `Iterator` object for the specified node (see "[Class Iterator](#BJSNAT_refapi_class-iterator)").

  ```
    iterator(globalName, ...subscripts)   {"intersystems-iris".Iterator}
  ```

<a id="BJSNAT_refapi_iris_kill"></a>

  *parameters:*

- `globalName` — global name
- `subscripts` — zero or more subscripts specifying the target node

**kill()**

  `Iris.kill()` deletes the specified global node and all of its subnodes. If there is no node at the specified address, the command will do nothing. It will not throw an `<UNDEFINED>` exception.

  ```
    kill(globalName, ...subscripts)
  ```

  *parameters:*

- `globalName` — global name
- `subscripts` — zero or more subscripts specifying the target node

<a id="BJSNAT_refapi_iris_lock"></a>

**lock()**

  `Iris.lock()` locks the global. This method performs an incremental lock (you must call the [`releaseAllLocks()`](#BJSNAT_refapi_iris_release-all-locks) method first if you want to unlock all prior locks). Throws a `<TIMEOUT>` exception if the *timeout* value is reached waiting to acquire the lock. See “[Concurrency Control with Node.js](#BJSNAT_trans_lock)” for more information.

  ```
    lock(lockType, timeout, lockReference, ...subscript)   {Boolean}
  ```

  *parameters:*

- `lockType` — one of the following strings: `"S"` for shared lock, `"E"` for escalating lock, `"SE"` for both, or `""` (default) for non-shared and non-escalating.
- `timeout` — number of seconds to wait to acquire the lock
- `lockReference` — a string starting with a circumflex (`^`) followed by the global name (for example, `^myGlobal`, *not* just `myGlobal`).

  NOTE: Unlike the `globalName` parameter used by most methods, the `lockReference` parameter *must* be prefixed by a circumflex. Only `lock()` and [`unlock()`](#BJSNAT_refapi_iris_unlock) use `lockReference` instead of `globalName`.

- `subscripts` — zero or more subscripts specifying the target node

  See “LOCK” in the ObjectScript Reference for detailed information on locks.

**nextSubscript()**

  `Iris.nextSubscript()` accepts a node address and returns the subscript of the next sibling node in collation order. This method is similar to $ORDER in ObjectScript.

  ```
    nextSubscript(reversed,globalName, ...subscript)   {String|null}
  ```

  *parameters:*

- `reversed` — boolean true indicates that nodes should be traversed in reverse collation order.
- `globalName` — global name
- `subscripts` — zero or more subscripts specifying the target node

**node()**

  `Iris.node()` creates an instance of `IRISGlobalNode`.

  ```
    node(globalName, ...subscript)
  ```

  *parameters:*

- `globalName` — global name
- `subscripts` — zero or more subscripts specifying the target node

<a id="BJSNAT_refapi_iris_release-all-locks"></a>

**releaseAllLocks()**

  `Iris.releaseAllLocks()` releases all locks associated with the session. See “[Concurrency Control with Node.js](#BJSNAT_trans_lock)” for more information.

  ```
    releaseAllLocks()
  ```

<a id="BJSNAT_refapi_iris_set"></a>

**set()**

  `Iris.set()` assigns *value* as the current node value. The value must be one of the following types:

- `boolean`
- `Buffer`
- `Decimal`
- `number`
- `BigInt`
- `string`
- `IRISList`

  ```
    set(value, globalName, ...subscript)
  ```

  *parameters:*

- `value` — new value of the global node

<a id="BJSNAT_refapi_iris_t-commit"></a>

- `globalName` — global name
- `subscripts` — zero or more subscripts specifying the target node

**tCommit()**

<a id="BJSNAT_refapi_iris_t-rollback"></a>

  `Iris.tCommit()` commits the current transaction. See “[Processing Transactions in Node.js](#BJSNAT_trans_control)” for details and examples.

  ```objectscript
    tCommit ()
  ```

**tRollback()**

<a id="BJSNAT_refapi_iris_t-rollback-one"></a>

  `Iris.tRollback()` rolls back all open transactions in the session. See “[Processing Transactions in Node.js](#BJSNAT_trans_control)” for details and examples.

  ```
    tRollback ()
  ```

**tRollbackOne()**

  `Iris.tRollbackOne()` rolls back the current level transaction only. This is intended for nested transactions, when the caller only wants to roll back one level. If this is a nested transaction, any higher-level transactions will not

<a id="BJSNAT_refapi_iris_t-start"></a>

  be rolled back. See “[Processing Transactions in Node.js](#BJSNAT_trans_control)” for details and examples.

  ```
    tRollbackOne ()
  ```

**tStart()**

  `Iris.tStart()` starts or opens a transaction. See “[Processing Transactions in Node.js](#BJSNAT_trans_control)” for details and examples.

  ```objectscript
    tStart ()
  ```

<a id="BJSNAT_refapi_iris_unlock"></a>

**unlock()**

  `Iris.unlock()` decrements the lock count on the specified lock, and unlocks it if the lock count is 0. To remove a shared or escalating lock, you must specify the appropriate *lockType* used to lock it. See “[Concurrency Control with Node.js](#BJSNAT_trans_lock)” for more information.

  ```
    unlock(lockType, lockReference, ...subscript)
  ```

  *parameters:*

- `lockType` — A string specifying the characteristics of the lock to unlock. The `locktype` you specify for `unlock()` must have the same shared and escalating characteristics of the original call to `lock()`. For example, if you created a lock with `SE`, then you must unlock with `SE`, `SED`, or `SEI`.

  You can use any combination (excluding ones that use both `D` and `I`, which are mutually exclusive) of nonempty string values to define a lock with multiple characteristics. For example, `SE` refers to a shared escalating lock and `EI` refers to an escalating immediate lock:

  - empty string (default) — non-shared, non-escalating, non-deferred, non-immediate
  - `S` — shared
  - `E` — escalating
  - `D` — deferred
  - `I` — immediate
- `lockReference` — a string starting with a circumflex (`^`) followed by the global name (for example, `^myGlobal`, *not* just `myGlobal`).

  NOTE: Unlike the `globalName` parameter used by most methods, the `lock_reference` parameter *must* be prefixed by a circumflex. Only [`lock()`](#BJSNAT_refapi_iris_lock) and `unlock()` use `lockReference` instead of `globalName`.

- `subscripts` — zero or more subscripts specifying the target node

<a id="BJSNAT_refapi_class-iris-list"></a>

### 6.4 Class IRISList

Class `IRISList` lets you interact with InterSystems IRIS lists.

<a id="BJSNAT_refapi_iris-list_constructor"></a>

#### 6.4.1 IRISList Constructor

The `IRISList` constructor takes the following parameters:

```
  IRISList(list, options)
```

*parameters:*

- `list` — a IRISList or Buffer with which to initialize the object. If a Buffer is provided, it must be formatted as an InterSystems IRIS list.
- `options` — Object containing properties that define the format of the list:
  - `locale` — a string specifying the locale. (default: `'utf-16'`)
  - `isUnicode` — whether the list contains Unicode. This option is not synchronized with `locale` and, if set, should be set to `true` or `false` according to the value of `locale`. If `null`, this option is ignored in favor of `locale`. (default: `null`)
  - `compactDouble` — whether the list should try to compress Double values. (default: `false`)

The returned `IRISList` object has the following properties:

- `locale` — The locale used to interpret strings stored in the list.
- `isUnicode` — `true` if the locale is utf-16.
- `compactDouble` — `true` if the doubles stored in the list are compressed.

In general, these options should match the ones defined by the server. To view the server's settings programmatically, examine the `Connection`'s `serverLocale` and `compactDouble` properties.

<a id="BJSNAT_refapi_iris-list_methods"></a>

#### 6.4.2 IRISList Method Details

**add()**

`IRISList`.`add()` appends the specified value to the `IRISList`.

```
  add(value)   {IRISList}
```

*parameters:*

- `value` — the value to append.

**clear()**

  `IRISList`.`clear()` Deletes all elements in the `IRISLIST`.

  ```
    clear()   {IRISList}
  ```

**count()**

  `IRISList`.`count()` Returns the number of elements in the `IRISLIST`.

  ```
    count()   {Number}
  ```

**equals()**

  `IRISList`.`equals()` Checks if the current list is equal to another list. Two lists are equal if they have the same size and formatting (locale and compression, as specified by `locale` and `compactDouble`).

  ```
    equals(list)   {Boolean}
  ```

  *parameters:*

- `list` — The list to compare to.

**get()**

  `IRISList`.`get()` retrieves a non-list element at the specified position (1-indexed). To retrieve an element that itself is also a list, use `getList()` instead.

  This method has a corresponding set of [typecast methods](BJSNAT.md#BJSNAT_refapi_iris-list_get-typecast-methods) (listed below).

  ```
    get(index)   {any|null}
  ```

  *parameters:*

- `index` — the position of the element to retrieve.

**IRISList.get() Typecast Methods**

  All of the `IRISList.get()` [typecast methods](#BJSNAT_refapi_typecast-methods) listed below work exactly like `IRISList.`[`get()`](BJSNAT.md#BJSNAT_refapi_iris-iris-list_get), but also cast the return value to a specific type. They return `null` if the property does not exist.

  ```
    getBigInt(index)   {BigInt|null}
    getBoolean(index)   {Boolean|null}
    getBuffer(index)   {Buffer}
    getBytes(index)   {Buffer|null}
    getDecimal(index)   {Decimal|null}
    getNumber(index)   {Number|null}
    getString(index)   {String|null}
  ```

  *parameters:*

- `index` — the position of the element to retrieve.

**getList()**

  `IRISList`.`getList()` gets the `IRISList` at the specified position (1-indexed). `IRISList`.`getIRISList()` is an alias of this method.

  ```
    getList(index)   {IRISList}
  ```

  *parameters:*

- `index` — the position of the element to retrieve.

**remove()**

  `IRISList`.`remove()` Removes the list element at the specified position (1-indexed).

  ```
    remove(index)   {IRISList}
  ```

  *parameters:*

- `index` — the position of the element to remove.

**set()**

  `IRISList`.`set()` Sets the list element at the specified position to a new value. If the index is outside the range of the list, the list is automatically expanded and padded with `null` elements.

  ```
    set(index, value)   {IRISList}
  ```

  *parameters:*

- `index` — the position of the element to change.
- `value` — the new value.

**size()**

  `IRISList`.`size()` Returns the size (in bytes) of the `IRISList`.

  ```
    size()   {Number}
  ```

**toString()**

  `IRISList`.`toString()` Returns the `IRISList` as a string.

  ```
    toString()   {String}
  ```

<a id="BJSNAT_refapi_class-iris-object"></a>

### 6.5 Class IRISObject

Class `IRISObject` acts as a [proxy](#BJSNAT_gateway) for an object in the InterSystems IRIS instance, which you can access and manipulate with the following methods. Instances of [`IRISObject`](#BJSNAT_refapi_class-iris-object) are automatically instantiated when a method returns an object with a valid OREF. For example, `classMethodObject()` returns an instance of `IRISObject` that acts as a proxy for the InterSystems IRIS object by `%New()`.

Properties (all read-only):

- `closed` — Whether the object is closed.
- `oref` — The InterSystem IRIS object reference for this object.
- `connection` — The connection to the InterSystems IRIS instance.

<a id="BJSNAT_refapi_iris-object_methods"></a>

#### 6.5.1 IRISObject Method Details

**close()**

`IRISObject`.`close()` closes the `IRISObject` proxy object, disconnecting it from the object in InterSystems IRIS.

<a id="BJSNAT_refapi_iris-object_get"></a>

```
  close()
```

**get()**

`IRISObject`.`get()` fetches a property value of the proxy object. If the property contains an empty string, it returns null.

This method has a corresponding set of [typecast methods](#BJSNAT_refapi_typecast-methods) (listed below).

```
  get(propertyName)   {any|null}
```

<a id="BJSNAT_refapi_iris-object_get-typecast"></a>

*parameters:*

- `propertyName` — name of the property to be returned.

**IRISObject.get() Typecast Methods**

  All of the `IRISObject.get()` [typecast methods](#BJSNAT_refapi_typecast-methods) listed below work exactly like `IRISObject.`[`get()`](#BJSNAT_refapi_iris-object_get), but also cast the return value to a specific type. They return `null` if the property does not exist.

  ```
    getBigInt(propertyName)   {BigInt|null}
    getBoolean(propertyName)   {Boolean|null}
    getBytes(propertyName)   {Buffer|null}
    getDecimal(propertyName)   {Decimal|null}
    getIRISList(propertyName)   {IRISList|null}
    getNumber(propertyName)   {Number|null}
    getObject(propertyName)   {any|null}
    getString(propertyName)   {String|null}
  ```

<a id="BJSNAT_refapi_iris-object_invoke"></a>

  *parameters:*

- `propertyName` — name of the property to be returned.

**invoke()**

  `IRISObject`.`invoke()` invokes an instance method of the object, returning a variable of a type corresponding to the ObjectScript datatype of the property.

  This method has a corresponding set of [typecast methods](#BJSNAT_refapi_typecast-methods) (listed below).

  ```
    invoke(methodName, ...arguments)   {any}
  ```

  *parameters:*

- `methodName` — name of the instance method to be called.
- `...arguments` — zero or more arguments of supported types.

<a id="BJSNAT_refapi_iris-object_invoke-typecast"></a>

  Also see [`invokeVoid()`](#BJSNAT_refapi_iris-object_invoke-void), which is used to invoke methods that do not return a value.

**IRISObject.invoke() Typecast Methods**

  All of the `IRISObject.invoke()` [typecast methods](#BJSNAT_refapi_typecast-methods) listed below work exactly like `IRISObject.`[`invoke()`](#BJSNAT_refapi_iris-object_invoke), but also cast the return value to a specific type.

  ```
    invokeBigInt(methodName, ...arguments)   {BigInt|null}
    invokeBoolean(methodName, ...arguments)   {Boolean|null}
    invokeBytes(methodName, ...arguments)   {Buffer|null}
    invokeDecimal(methodName, ...arguments)   {Decimal|null}
    invokeIRISList(methodName, ...arguments)   {IRISList|null}
    invokeNumber(methodName, ...arguments)   {Number|null}
    invokeObject(methodName, ...arguments)   {any|null}
    invokeString(methodName, ...arguments)   {String|null}
  ```

  *parameters:*

- `methodName` — name of the instance method to be called.

<a id="BJSNAT_refapi_iris-object_invoke-void"></a>

- `...arguments` — zero or more arguments of supported types.

**invokeVoid()**

  `IRISObject`.`invokeVoid()` invokes an instance method of the object, but does not return a value.

  ```
    invokeVoid(methodName, ...arguments)
  ```

  *parameters:*

<a id="BJSNAT_refapi_iris-object_set"></a>

- `methodName` — name of the instance method to be called.
- `...arguments` — zero or more arguments of supported types.

**set()**

  `IRISObject`.`set()` sets a property of the IRISObject.

  ```objectscript
    set (propertyName, propertyValue)
  ```

  *parameters:*

- `propertyName` — name of the property to which *value* will be assigned.
- `propertyValue` — new value of the property. This can be any supported type.

<a id="BJSNAT_refapi_class-iris-reference"></a>

### 6.6 Class IRISReference

You can use `IRISReference` lets you pass arguments by reference to database class methods. As a best practice, class methods return a status code and returns results, if any, by modifying a reference passed in by the caller.

<a id="BJSNAT_refapi_iris-reference_constructor"></a>

#### 6.6.1 IRISReference Constructor

The `IRISReference` constructor takes the following parameters:

```
  IRISReference(value, type)
```

*parameters:*

- `value` — The value to pass by reference.
- `type` — optional Symbol type hint that describes the type of the value. If set to `IRISReference.Type.ANY`, InterSystems IRIS assumes the default database type for the `value`. (default: `IRISReference.Type.ANY`)
  - `IRISReference.Type.ANY`
  - `IRISReference.Type.BOOLEAN`
  - `IRISReference.Type.BYTES`
  - `IRISReference.Type.DECIMAL`
  - `IRISReference.Type.BIGINT`
  - `IRISReference.Type.NUMBER`
  - `IRISReference.Type.IRISLIST`
  - `IRISReference.Type.STRING`

**getValue()**

    `IRISReference`.`getValue()` returns the value of the `IRISReference` instance as the type corresponding to the value's type in the database.

    ```
      getValue()   {any}
    ```

**IRISObject.get() Typecast Methods**

    All of the `IRISReference.getValue()` [typecast methods](#BJSNAT_refapi_typecast-methods) listed below work exactly like `IRISREference.`[`getValue()`](BJSNAT.md#BJSNAT_refapi_iris-reference-get_value), but also cast the return value to a specific type.

    ```
      getBigInt()   {BigInt|null}
      getBoolean()   {Boolean|null}
      getBytes()   {Buffer|null}
      getDecimal()   {Decimal|null}
      getIRISList()   {IRISList|null}
      getNumber()   {Number|null}
      getObject()   {any|null}
      getString()   {String|null}
    ```

**getType()**

    `IRISReference`.`getType()` Gets the type hint of the IRISReference.

    ```
      getType()   {IRISReference.Type}
    ```

**setType()**

    `IRISReference`.`setType()` Sets the type hint of the IRISReference.

    ```
      setType(type)
    ```

    *parameters:*

    - `type` — type hint that describes the type of the value.
      - `IRISReference.Type.ANY`
      - `IRISReference.Type.BOOLEAN`
      - `IRISReference.Type.BYTES`
      - `IRISReference.Type.DECIMAL`
      - `IRISReference.Type.BIGINT`
      - `IRISReference.Type.NUMBER`
      - `IRISReference.Type.IRISLIST`
      - `IRISReference.Type.STRING`

<a id="BJSNAT_refapi_class-iris-global-node"></a>

### 6.7 Class IRISGlobalNode

`IRISGlobalNode` provides an iterable interface similar to a [Map](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map). It behaves like a virtual dictionary representing the immediate children of a global node, mapping subscripts (keys) to values. It is iterable, reversible, and indexable, with support for views and membership tests.

<a id="BJSNAT_refapi_iris-global-node_constructor"></a>

#### 6.7.1 IRISGlobalNode Constructor

The `IRISGlobalNode` constructor takes the following parameters and is equivalent to `Iris`.`IRISGlobalNode()`:

```
  IRISGlobalNode(globalName, subscripts)   IRISGlobalNode
```

*parameters:*

- `iris` — An object of type `Iris`, the InterSystems IRIS instance to communicate with.
- `globalName` — global name
- `subscripts` — zero or more subscripts specifying the target node

The returned `IRISGlobalNode` object has the following property:

- `size` — The number of subscript-value pairs in the object.

**clear()**

  `IRISGlobalNode`.`clear()` deletes the specified global from the InterSystems IRIS server.

  ```
    clear()
  ```

**delete()**

  `class`.`delete()` Removes the value at the specified subscript from the `IRISGlobalNode`.

  ```
    delete(subscript)
  ```

  *parameters:*

  - `subscript` — the location of the value to remove.

**entries()**

    `IRISGlobalName`.`entries()` returns an `Iterator` of the `IRISGlobalNode` that yields subscript-value pairs.

    ```
      entries()   {Iterator}
    ```

**foreach()**

    `IRISGlobalNode`.`foreach()` iterates over the `IRISGlobalNode` and executes the specified callback function.

    ```
      foreach(callback, thisArg)
    ```

    *parameters:*

  - `callback` — the callback function.
  - `thisArg` — the argument to use as `this` for the callback.

**get()**

    `IRISGlobalNode`.`get()` retrieves the value from the specified subscript.

    ```
      get(subscript, default_value)   {any}
    ```

    *parameters:*

  - `subscript` — the subscript to return.
  - `default_value` — the default value to return if the subscript does not exist.

**has()**

    `IRISGlobalNode`.`has()` whether a value exists at the specified subscript.

    ```
      has(subscript)   {Boolean}
    ```

    *parameters:*

  - `subscript` — the subscript to check.

**keys()**

    `IRISGlobalNode`.`keys()` returns an `Iterator` which, if iterated over, returns the node's subscripts.

    ```
      keys()   {Iterator}
    ```

**node()**

    `IRISGlobalNode`.`node()` returns an `IRISGlobalNode` that represents the subnode at the specified subscript.

    ```
      node(subscript)   {IRISGlobalNode}
    ```

    *parameters:*

  - `subscript` — the subscript of the node to return.

**nodeEntries()**

    `IRISGlobalNode`.`nodeEntries()` returns an `Iterator` for the subscript-subnode pairs of the `IRISGlobalNode`.

    ```
      node(subscript)   {IRISGlobalNode}
    ```

**nodes()**

    `IRISGlobalNode`.`nodeEntries()` returns an `Iterator` for the subnodes of the `IRISGlobalNode`.

    ```
      node(subscript)   {IRISGlobalNode}
    ```

**reversed()**

    `IRISGlobalNode`.`reversed()` returns an `Iterator` which, if iterated over, returns the node's subscript-value pairs in reverse order.

    ```
      reversed()   {Iterator}
    ```

**set()**

    `IRISGlobalNode`.`set()` adds or updates the value at the specified subscript.

    ```
      set(subscript, value)
    ```

    *parameters:*

  - `subscript` — the subscript to add or update.
  - `value` — the new value.

**subscripts()**

    `IRISGlobalNode`.`subscripts()` an alias for `IRISGlobalNode`.`keys()`.

    ```
      subscripts()   {Iterator}
    ```

<a id="BJSNAT_refapi_class-iterator"></a>

### 6.8 Class Iterator

Class `Iterator` follows the standard [JavaScript iterator protocol](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Iteration_protocols#the_iterator_protocol) and lets you iterate through an `IRISGlobalNode`. See “[Finding Nodes in a Global Array](#BJSNAT_globals_iter)” for more details and examples.

<a id="BJSNAT_refapi_iris-iterator_constructor"></a>

#### 6.8.1 IRISIterator Constructor

The `IRISIterator` constructor takes the following parameters:

```
  Iterator(node, view)   Iterator
```

*parameters:*

- `node` — an instance of `IRISGlobalNode`
- `view` — view

<a id="BJSNAT_refapi_iterator_next"></a>

**next()**

  `Iterator.next()` positions the iterator at the next sibling node in collation order and returns an object containing *done* and *value* properties. If the iterator is at end then *done* is `true`, otherwise it is `false`.

  ```
  next()   {any}
  ```

  When *done* is `false`, the return type of the *value* property can be set by any of the following methods:

  - [`entries()`](#BJSNAT_refapi_iterator_entries) causes *value* to return as an array where *value(0)* is the subscript and *value(1)* is the node value (this array is the default when the iterator is created).
  - [`nodeEntries()`](#BJSNAT_refapi_iterator_node-entries) causes *value* to return as an array where *value(0)* is the subscript and *value(1)* is a `IRISGlobalNode`.
  - [`nodes()`](#BJSNAT_refapi_iterator_nodes) causes *value* to return instances of `IRISGlobalNode`.
  - [`keys()`](#BJSNAT_refapi_iterator_keys) causes *value* to return only the current subscript.

<a id="BJSNAT_refapi_iterator_start-from"></a>

  - [`values()`](#BJSNAT_refapi_iterator_values) causes *value* to return only the value of the current node.

**startFrom()**

    `Iterator.startFrom()` sets the iterator's starting position to the specified subscript. The starting position does not have to be a valid subnode. Returns `this` for chaining.

    ```
    startFrom(subscript)   {external:"intersystems-iris-native".Iterator}
    ```

    *parameter:*

<a id="BJSNAT_refapi_iterator_reversed"></a>

  - `subscript` — the subscript to use as a starting point. Does not have to specify an existing node.

    The iterator will not point to a node until you call [`next()`](#BJSNAT_refapi_iterator_next) to advance to the next existing node in collating order.

**reversed()**

    `Iterator.reversed()` toggles iteration direction between forward and reverse collation order. By default, the iterator is set to forward iteration when it is defined. Returns `this` for chaining.

<a id="BJSNAT_refapi_iterator_entries"></a>

    ```
    reversed()   {external:"intersystems-iris-native".Iterator}
    ```

**entries()**

<a id="BJSNAT_refapi_iterator_node-entries"></a>

    `Iterator.entries()` specifies that [`next()`](#BJSNAT_refapi_iterator_next)*.value* should be an array containing the node subscript (*value(0)*) and node value (*value(1)*). Returns `this` for chaining.

    ```
    entries()   {external:"intersystems-iris-native".Iterator}
    ```

**nodeEntries()**

<a id="BJSNAT_refapi_iterator_nodes"></a>

    `Iterator.nodeEntries()` specifies that [`next()`](#BJSNAT_refapi_iterator_next)*.value* should be an array containing the node subscript (*value(0)*) and a `IRISGlobalNode` (*value(1)*). Returns `this` for chaining.

    ```
    entries()   {external:"intersystems-iris-native".Iterator}
    ```

**nodes()**

    `Iterator.nodes()` specifies that [`next()`](#BJSNAT_refapi_iterator_next)*.value* should be instances of `IRISGlobalNode`. Returns `this` for chaining.

    ```
    entries()   {external:"intersystems-iris-native".Iterator}
    ```

<a id="BJSNAT_refapi_iterator_keys"></a>

**keys()**

    `Iterator.keys()` specifies that [`next()`](#BJSNAT_refapi_iterator_next)*.value* should contain only the node subscript (key). Returns `this` for chaining.

    ```
    keys()   {external:"intersystems-iris-native".Iterator}
    ```

<a id="BJSNAT_refapi_iterator_values"></a>

**values()**

    `Iterator.values()` specifies that [`next()`](#BJSNAT_refapi_iterator_next)*.value* should contain only the node value. Returns `this` for chaining.

    ```
    values()   {external:"intersystems-iris-native".Iterator}
    ```
