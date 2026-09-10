---
id: APYPROD
title: InterSystems Python Productions
product: IRISForHealth
version: 2026.2
release: Version 2026.2
doc_date: 2026-09-09
pages: 8
source_pdf: PDF/pdfs.zip!pdfs/pdfs/APYPROD.pdf
source_url: "https://docs.intersystems.com/irisforhealth20262/csp/docbook/DocBook.UI.Page.cls?KEY=APYPROD"
generated_by: pdf2md.py 1.0.0
---

# InterSystems Python Productions

## Contents

- [1 Supported Elements](#APYPROD_supported)
- [2 Installation and Setup](#APYPROD_install)
- [3 Defining Production Elements](#APYPROD_defining)
- [4 Loading Components into InterSystems IRIS](#APYPROD_loading)
- [5 See Also](#APYPROD_seealso)

The `intersystems_pyprod` Python library is an [open-source library](https://pypi.org/project/intersystems-pyprod/) provided by InterSystems. You can use it to create production elements entirely in Python, which you can then use within existing or new productions. The library supports a hybrid approach: you can seamlessly mix new Python-based components with existing ObjectScript-based ones, along with components written in other languages.

This page introduces the `intersystems_pyprod` Python library and provides an overview of how to use it. This page assumes familiarity with interoperability productions.

<a id="APYPROD_supported"></a>

## 1 Supported Elements

The `intersystems_pyprod` Python library enables you to create any of the following classes for use in productions. In general, you subclass these classes:

- Production classes
- Message classes
- Business services (also known as inbound hosts)
- Business process (also known as process hosts)
- Business operations (also known as outbound hosts)
- Inbound and outbound adapters

The library also provides the following helper elements needed to follow the code patterns used in interoperability productions:

- The `Status` class for use in returning status values.
- The `IRISLog` class for use in adding log entries (of different types) to the Production Log Viewer.
- The `IRISProperty` class, which enables you to define user-configurable settings. A variable defined via `IRISProperty` becomes a property in an InterSystems IRIS class definition.
- The `IRISParameter` class, which enables you to define the InterSystems IRIS class parameters. You use this to define *ADAPTER* parameter needed to connect a business host class to an adapter class.

<a id="APYPROD_install"></a>

## 2 Installation and Setup

At a high level, the installation and setup process is as follows:

1. Create a Python virtual environment and use `pip install` to install `intersystems_pyprod` into it.
2. Use `pip install` to install `intersystems_pyprod` into the directory structure accessible by InterSystems IRIS.

  In particular, it should go into *<install-dir>*`/mgr/python`

3. In the InterSystems IRIS instance, [enable the service](GSA.md#GSA_manage_services) named `%Service_Callin`.
4. Also in the InterSystems IRIS instance, if you do not yet have a production, [create a new namespace](GSA.md#GSA_config_namespace) that is interoperability-enabled.
5. Define [environment variables](https://github.com/intersystems/pyprod/blob/main/docs/installing.md#4-set-required-environment-variables) for use by `intersystems_pyprod`; these include information needed to connect to the InterSystems IRIS namespace that you plan to use.

For complete installation instructions, see [pyprod - Installing](https://github.com/intersystems/pyprod/blob/main/docs/installing.md) on GitHub (but do not use `ENSLIB` as the globals or routines database for the namespace; the `ENSLIB` database is replaced upon upgrade).

<a id="APYPROD_defining"></a>

## 3 Defining Production Elements

To define production elements in Python, use the following overall process:

1. To start, review the contents of the [API reference](https://github.com/intersystems/pyprod/blob/main/docs/apireference.md) page, which you will need to consult for all details mentioned here.
2. In a Python script, import the elements needed from `intersystems_pyprod`, as well as any other elements you need for other purposes.
3. Also set the [`iris_package_name`](https://github.com/intersystems/pyprod/blob/main/docs/apireference.md#-package-name-project-organization-) variable in this script. This variable specifies the name of the package to create in the InterSystems IRIS namespace, to contain the classes that will be generated from your Python classes.

  You can specify this variable at the module level or at the class level as needed.

4. For each production element that you want to define:
  a. Choose the appropriate class from `intersystems_pyprod` and create a subclass.

    For example, to create a business service, subclass `BusinessService`.

    The [API reference](https://github.com/intersystems/pyprod/blob/main/docs/apireference.md) page lists the class needed in each case.

  b. In your subclass, implement any required callback or callbacks, using the method signatures provided in the [API reference](https://github.com/intersystems/pyprod/blob/main/docs/apireference.md).

    Message classes do not include callbacks, but the other production elements do.

  c. To define custom settings, use the following technique:
    - Use [`IRISProperty`](https://github.com/intersystems/pyprod/blob/main/docs/apireference.md#-irisproperty-) to define a variable whose name will be used as the setting. With `IRISProperty`, you can specify the default value of the setting. You can also specify a description and a SETTINGS string, which controls how the Production Configuration page displays the setting.
    - Within your implementation of the callback, use the variable defined by `IRISProperty`.
  d. To connect a business host class to an adapter class, use the following technique:
    - In the business host class, use [`IRISParameter`](https://github.com/intersystems/pyprod/blob/main/docs/apireference.md#-irisparameter-) to define a variable named ADAPTER (case-sensitive). You must specify a value, which must exactly match the name of the InterSystems IRIS adapter class, including the package (determined by the `iris_package_name` variable).
    - Within your implementation of the callback, use properties or methods of the adapter class as needed.
  e. Use [`IRISLog`](https://github.com/intersystems/pyprod/blob/main/docs/apireference.md#-irislog-) to add logging information that is automatically visible within the Management Portal.

<a id="APYPROD_loading"></a>

## 4 Loading Components into InterSystems IRIS

After defining the elements in Python, you load them into a namespace in InterSystems IRIS and add them to your production.

The process is as follows:

1. Make sure that the [environment variables](https://github.com/intersystems/pyprod/blob/main/docs/installing.md#4-set-required-environment-variables) specify the desired namespace.
2. From a command line session where you configured the environment variables, run the `intersystems_pyprod` command and provide the path to your Python script as an argument. For example:

  ```text
  $ intersystems_pyprod /full/path/to/HelloWorld.py
      Loading HelloWorldBP to IRIS...
      ...
      ...
      Load finished successfully.
  ```

  This process uses your Python script to generate InterSystems IRIS class definitions that you can then use within interoperability productions.

3. Create a new production or open an existing one, in the same namespace. Then add your new Python-based business hosts to this production in the same way that you would any other business hosts.
4. Run the production in the same way you would run any other production.

<a id="APYPROD_seealso"></a>

## 5 See Also

- [InterSystems PyProd](https://pypi.org/project/intersystems-pyprod/) project landing page
- [pyprod: Pure Python IRIS Interoperability](https://community.intersystems.com/post/pyprod-pure-python-iris-interoperability) on the Developer Community (an introductory article)
- [intersystems_pyprod README page](https://github.com/intersystems/pyprod/blob/main/README.md) on GitHub
- [Documentation on GitHub](https://github.com/intersystems/pyprod/tree/main/docs), which includes a [quick start guide](https://github.com/intersystems/pyprod/blob/main/docs/quickstart.md) and the [API reference](https://github.com/intersystems/pyprod/blob/main/docs/apireference.md)
