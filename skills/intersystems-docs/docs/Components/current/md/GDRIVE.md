---
id: GDRIVE
title: Connecting Your Application to InterSystems Products
product: Components
version: current
release: ""
doc_date: 2026-12-16
pages: 40
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GDRIVE.pdf
source_url: "https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=GDRIVE"
generated_by: pdf2md.py 1.0.0
---

# Connecting Your Application to InterSystems Products

## Contents

- [1 Client SDKs and Drivers](#1-client-sdks-and-drivers)
  - [1.1 Python](#GDRIVE_intro_python)
  - [1.2 Java](#GDRIVE_intro_java)
  - [1.3 .NET](#GDRIVE_intro_dotnet)
  - [1.4 C/C++ and ODBC](#GDRIVE_intro_dotnet_binding)
  - [1.5 Node.js](#GDRIVE_intro_nodejs)
- [2 Connecting Your Application to InterSystems IRIS](#2-connecting-your-application-to-intersystems-iris)
  - [2.1 Connect from Python using DB-API](#GDRIVE_iris_python)
  - [2.2 Connect from Java using JDBC](#GDRIVE_iris_jdbc)
  - [2.3 Connect from .NET using ADO.NET](#GDRIVE_iris_dotnet)
  - [2.4 Connect from C++ using ODBC](#GDRIVE_iris_odbc)
- [3 Connecting Your Application to InterSystems IRIS Cloud Document](#3-connecting-your-application-to-intersystems-iris-cloud-document)
  - [3.1 Connect from Java](#GDRIVE_document_jdbc)
  - [3.2 Connect from .NET](#GDRIVE_document_dotnet)
- [4 Connecting Your Application to InterSystems IRIS Cloud SQL](#4-connecting-your-application-to-intersystems-iris-cloud-sql)
  - [4.1 Connect from Python using DB-API](#GDRIVE_cloudsql_python)
  - [4.2 Connect from Java using JDBC](#GDRIVE_cloudsql_jdbc)
  - [4.3 Connect from .NET using ADO.NET](#GDRIVE_cloudsql_dotnet)
  - [4.4 Connect from C++ using ODBC](#GDRIVE_cloudsql_odbc)

<a id="GDRIVE_intro"></a>

## 1 Client SDKs and Drivers

This section lists the client libraries and drivers InterSystems offers for connecting applications to InterSystems IRIS, organized by programming language, and describes how to install them or use them in your projects.

- [Python and DB-API](#GDRIVE_intro_python)
  - [Python Native SDK](#GDRIVE_intro_python_native) — direct Python access to InterSystems IRIS features such as class method calls, globals, and transactions.
  - [DB-API Interface](#GDRIVE_intro_python_dbapi) — a fully compliant implementation of the PEP 249 Python Database API specification.
  - [SQLAlchemy dialect](#GDRIVE_intro_python_sqlalchemy) — InterSystems IRIS interface to the Python SQL and object-relational mapping toolkit.
- [Java and JDBC](#GDRIVE_intro_java)
  - [JDBC driver](#GDRIVE_intro_java_jdbc) — a fully compliant implementation of the JDBC 4.2 standard.
  - [Native SDK for Java](#GDRIVE_intro_java_native) — direct Java access to InterSystems IRIS features such as class method calls, globals, and transactions.
  - [Java XEP](#GDRIVE_intro_java_xep) — allows high-speed persistence of Java objects to InterSystems IRIS.
  - [Java Persister](#GDRIVE_intro_java_persister) — high-speed data persistence engine (next generation successor to XEP).
  - [Java Cloud Document driver](#GDRIVE_intro_java_docapi) — Java support for the InterSystems IRIS Cloud Document service.
  - [Hibernate dialect](#GDRIVE_intro_java_hibernate)— InterSystems support for the Hibernate object-relational mapping framework..
  - [Legacy Java Binding](#GDRIVE_intro_java_binding) — used only for compatabity with older systems.
- [.NET and ADO.NET](#GDRIVE_intro_dotnet)
  - [ADO.NET managed provider](#GDRIVE_intro_dotnet_ado) — InterSystems implementation of the ADO.NET data access interface
  - .[Native SDK for .NET](#GDRIVE_intro_dotnet_native) — direct .NET access to InterSystems IRIS features such as class method calls, globals, and transactions.
  - [.NET XEP](#GDRIVE_intro_dotnet_xep) — high-speed persistence of .NET objects to InterSystems IRIS.
  - [.NET Cloud Document driver](#GDRIVE_intro_dotnet_docapi) — .NET support for the InterSystems IRIS Cloud Document service.
  - [Entity Framework Core](#GDRIVE_intro_dotnet_eframe) — InterSystems implementation of Entity Framework. .
  - [Legacy .NET Binding](#GDRIVE_intro_dotnet_binding) — used only for compatabity with older systems.
- [C/C++ and ODBC](#GDRIVE_intro_cplusplus)
  - [ODBC Driver](#GDRIVE_intro_cplusplus_odbc)— InterSystems implementation of the ODBC data access interface.
- [Node.js](#GDRIVE_intro_nodejs)
  - [Native SDK for Node.js](#GDRIVE_intro_nodejs_native) — direct Node.js access to InterSystems IRIS features such as class method calls, globals, and transactions.

> [!NOTE]
> Most of these client artifacts are currently still included in regular installations of InterSystems IRIS, in some subdirectory of `install-dir/dev/`, but this delivery model will be phased out by the end of 2027. From that point on, the client artifacts will only be available through the direct distribution channels described below.

<a id="GDRIVE_intro_python"></a>

### 1.1 Python

<a id="GDRIVE_intro_python_native"></a>

Python artifacts are published on [PyPI](https://pypi.org/) and install with [pip](https://pip.pypa.io/en/stable/installation/). The following packages are available:

**Native SDK for Python**

The Native SDK for Python gives Python applications direct access to InterSystems IRIS features such as class method calls, globals, and database transactions. The Native SDK driver also includes the InterSystems implementation of Python DB-API.

- See the [intersystems-irispython](https://pypi.org/project/intersystems-irispython/) PyPI page for information on the latest release.
- See [InterSystems Native SDK for Python](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=PAGE_python_native) for detailed documentation.

  Install the package with:.

<a id="GDRIVE_intro_python_dbapi"></a>

  ```
     pip install intersystems-irispython
  ```

  We recommend installing into a [virtual environment](https://docs.python.org/3/tutorial/venv.html).

**DB-API Interface**

  The InterSystems Python DB-API driver is a fully compliant implementation of the [PEP 249 version 2.0](https://www.python.org/dev/peps/pep-0249) Python Database API specification. It is implemented as a subclass of the Native SDK for Python, which must be installed

<a id="GDRIVE_intro_python_sqlalchemy"></a>

  to use DB-API. Once you have installed the Native SDK, no special setup is required to use DB-API.

- See [Using Python DB-API](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=BPYDBAPI) for detailed documentation.

**SQLAlchemy Dialect**

  SQLAlchemy is a powerful SQL toolkit and ORM tool built on top of DB-API. It provides a higher-level abstraction over SQL, allowing you to define tables as Python classes and interact with them using ORM. It is ideal for larger applications that require cleaner, more maintainable code and helps you avoid raw SQL when possible.

- See the [sqlalchemy-intersystems-iris](https://pypi.org/project/sqlalchemy-intersystems-iris/) PyPI page for information on the latest release.
- See [SQLAlchemy Dialect](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GPYDEV_sqlalchemy) for detailed documentation.

  Install the package with:.

  ```
     pip install sqlalchemy-intersystems-iris
  ```

  The InterSystems Python DB-API driver is a dependency and will be automatically installed or upgraded to a compatible version.

<a id="GDRIVE_intro_java"></a>

### 1.2 Java

Java client artifacts are published to Maven Central under the [com.intersystems](https://mvnrepository.com/artifact/com.intersystems) group ID. Apache Maven is a build tool that downloads dependencies for you. If you don't have it yet, see the following articles:

- [Download Maven](https://maven.apache.org/download.cgi)
- [Installation instructions](https://maven.apache.org/install.html)
- [Maven in 5 minutes](https://maven.apache.org/guides/getting-started/maven-in-five-minutes.html)

<a id="GDRIVE_intro_java_jdbc"></a>

**JDBC Driver**

  The InterSystems IRIS JDBC Driver is a fully compliant type 4 implementation of the JDBC 4.2 standard.

  - See the [InterSystems IRIS JDBC Driver](https://mvnrepository.com/artifact/com.intersystems/intersystems-jdbc) Maven repository page for information on the latest release.
  - See Using JDBC with InterSystems Software and [JDBC Driver Support](https://docs.intersystems.com/iris20221/csp/docbook/DocBook.UI.Page.cls?KEY=BTPI_jdbc) for detailed documentation.

    To add the artifact to your project, copy the following dependencies into the `<dependencies>` section of your `pom.xml`. Check the Maven Central pages linked above for the latest version of the artifact.

    ```xml
    <dependency>
        <groupId>com.intersystems</groupId>
        <artifactId>intersystems-jdbc</artifactId>
        <version>3.11.0</version>
    </dependency>
    ```

    To fetch a library as a plain jar file without setting up a project, use the Maven dependency plugin:

<a id="GDRIVE_intro_java_native"></a>

    ```
       mvn dependency:copy -Dartifact=com.intersystems:intersystems-jdbc:3.11.0 -DoutputDirectory=.
    ```

**Native SDK for Java**

    The Native SDK for Java gives Java applications direct access to InterSystems IRIS features such as class method calls, globals, and database transactions.

<a id="GDRIVE_intro_java_persister"></a>

  - The Native SDK for Java is packaged as a extension of the JDBC driver, and does not require separate installation.
  - See Native SDK for Java for detailed documentation.

**Java Persister**

    The InterSystems IRIS Persister for Java is a high speed data persistence engine, featuring a multi-threaded loader capable of ingesting and serializing nearly a million real time records per second. It uses a format based on [Apache Avro](https://avro.apache.org/), a robust open source data serialization framework. The Persister is the successor to InterSystems XEP. Compared to XEP, the Persister is faster, much easier to implement, and far more powerful.

<a id="GDRIVE_intro_java_docapi"></a>

  - This package is currently available in local instances of InterSystems IRIS, at `<install-dir>\dev\java\lib\1.8\intersystems-persister-1.1.0.jar`, and will be published to Maven in the near future.
  - See [The InterSystems Persister for Java](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=BJAVPER) for detailed documentation.

**Java Cloud Document Driver**

    Java support for the [InterSystems Cloud Document](https://docs.intersystems.com/services/csp/docbook/DocBook.UI.Page.cls?KEY=CDOCDRIVERS_intro) service

  - See the [Intersystems Document](https://mvnrepository.com/artifact/com.intersystems/intersystems-document) Maven repository page for information on the latest release.
  - See [Java Driver for InterSystems IRIS Cloud Document](https://docs.intersystems.com/services/csp/docbook/DocBook.UI.Page.cls?KEY=CDOCDRIVERS_intro) for detailed documentation.

    To add the artifact to your project, copy the following dependencies into the `<dependencies>` section of your `pom.xml`. Check the Maven Central pages linked above for the latest version of the artifact.

    ```xml
    <dependency>
        <groupId>com.intersystems</groupId>
        <artifactId>intersystems-document</artifactId>
        <version>1.0.3</version>
    </dependency>
    ```

    To fetch a library as a plain jar file without setting up a project, use the Maven dependency plugin:

    ```
       mvn dependency:copy -Dartifact=com.intersystems:intersystems-document:1.0.3 -DoutputDirectory=.
    ```

<a id="GDRIVE_intro_java_xep"></a>

**Java XEP**

    The Java XEP driver provides support for high-speed Java object storage and retrieval on the InterSystems IRIS data platform. XEP projects the data in Java objects as persistent events (database objects that mirror the data structures in Java objects) in the InterSystems IRIS database. The Java XEP driver is deprecated in favor of Java Persister.

  - This package is currently available in local instances of InterSystems IRIS, at `<install-dir>\dev\java\lib\1.8\intersystems-xep-3.3.0.jar`, and will be published to Maven in the near future.

<a id="GDRIVE_intro_java_hibernate"></a>

  - See [Using XEP with Java](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=BJAVXEP_preface) for detailed documentation.

**Hibernate Dialect**

<a id="GDRIVE_intro_java_binding"></a>

    [Hibernate ORM](https://github.com/hibernate/hibernate-orm/tree/7.4) is an open-source object-relational mapping (ORM) framework for Java. InterSystems IRIS is supported by Hibernate ORM starting with Hibernate 7.4. This support is part of Hibernate itself and is not available as a separate artifact. For more information, see [Hibernate](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=BTPI_hibernate) in the InterSystems documentation.

**Legacy Java Binding**

    The Java Binding option previously included with Caché and Ensemble is [discontinued](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features) on InterSystems IRIS. It is available for compatibility purposes only, with support on a best-effort basis.

  - This package is currently available in local instances of InterSystems IRIS, at `<install-dir>\dev\java\lib\1.8\intersystems-binding-3.2.2.jar`, and will be published to Maven in the near future.
  - [Documentation for the legacy Java binding](https://docs.intersystems.com/latest/csp/docbook/DocBook.UI.Page.cls?KEY=BLJV) is only available in the Caché and Ensemble documentation library.

<a id="GDRIVE_intro_dotnet"></a><a id="GDRIVE_intro_dotnet_ado"></a>

### 1.3 .NET

.NET artifacts are published on [NuGet](https://www.nuget.org/).

**ADO.NET Managed Provider**

An ADO.NET driver for InterSystems IRIS.

- See the [InterSystems.Data.IRISClient](https://www.nuget.org/packages/InterSystems.Data.IRISClient/) NuGet repository page for information on the latest release.
- See Using .NET with InterSystems Software for detailed documentation.

  Install the package with the [.NET CLI](https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-add-package):

  ```
     dotnet add package InterSystems.Data.IRISClient
  ```

  or from the Visual Studio Package Manager Console (powershell):

  ```
     Install-Package InterSystems.Data.IRISClient
  ```

<a id="GDRIVE_intro_dotnet_native"></a>

**Native SDK for .NET**

  The Native SDK for .NET gives .NET applications direct access to InterSystems IRIS features such as class method calls, globals, and database transactions.

- The Native SDK is packaged as an extension of the ADO.NET Managed Provider (`InterSystems.Data.IRISClient`) and does not require separate installation.

<a id="GDRIVE_intro_dotnet_docapi"></a>

- See [Native SDK for .NET](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=BNETNAT_about) for detailed documentation.

**.NET Cloud Document Driver**

  .NET support for the [InterSystems Cloud Document](https://docs.intersystems.com/services/csp/docbook/DocBook.UI.Page.cls?KEY=CDOCDRIVERS_intro) service.

- See the [InterSystems.Data.Document](https://www.nuget.org/packages/InterSystems.Data.Document/) NuGet repository page for information on the latest release.
- See [.NET Driver for InterSystems IRIS Cloud Document](https://docs.intersystems.com/services/csp/docbook/DocBook.UI.Page.cls?KEY=CDOCDRIVERS_dotnet) for detailed documentation.

  Install the package with the [.NET CLI](https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-add-package):

  ```
     dotnet add package InterSystems.Data.Document
  ```

<a id="GDRIVE_intro_dotnet_eframe"></a>

  or from the Visual Studio Package Manager Console (powershell):

  ```
     Install-Package InterSystems.Data.Document
  ```

**Entity Framework Core**

  Support for Entity Framework Core.

- See the [InterSystems.EntityFrameworkCore.Iris](https://www.nuget.org/packages/InterSystems.EntityFrameworkCore.Iris/) NuGet repository page for information on the latest release.
- See [Entity Framework Core](https://learn.microsoft.com/en-us/ef/) for detailed documentation.

  Install the package with the [.NET CLI](https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-add-package):

  ```
     dotnet add package InterSystems.EntityFrameworkCore.Iris
  ```

<a id="GDRIVE_intro_dotnet_xep"></a>

  or from the Visual Studio Package Manager Console (powershell):

  ```
     Install-Package InterSystems.EntityFrameworkCore.Iris
  ```

**.NET XEP**

  The XEP driver provides support for high-speed .NET object storage and retrieval on the InterSystems IRIS data platform. XEP projects the data in .NET objects as persistent events (database objects that mirror the data structures in .NET objects) in the InterSystems IRIS database.

- See the [InterSystems.Data.XEP](https://www.nuget.org/packages/InterSystems.Data.XEP/) NuGet repository page for information on the latest release.
- See [Introduction to XEP for .NET](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=BNETXEP_intro) for detailed documentation.

  Install the package with the [.NET CLI](https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-add-package):

  ```
     dotnet add package InterSystems.Data.XEP
  ```

  or from the Visual Studio Package Manager Console (powershell):

  ```
     Install-Package InterSystems.Data.XEP
  ```

**Legacy .NET Binding**

  The .NET Binding option previously included with Caché and Ensemble is [discontinued](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features) on InterSystems IRIS. It is available for compatibility purposes only, with support on a best-effort basis.

- See the [InterSystems.Data.Bindings](https://www.nuget.org/packages/InterSystems.Data.Bindings/) NuGet repository page for downloads and further information.
- [Documentation for the .NET binding](https://docs.intersystems.com/latest/csp/docbook/DocBook.UI.Page.cls?KEY=GBMP_proxy) is only available in the Caché and Ensemble documentation library.

<a id="GDRIVE_intro_dotnet_binding"></a><a id="GDRIVE_intro_cplusplus"></a>

### 1.4 C/C++ and ODBC

InterSystems does not currently provide any client drivers specifically for C/C++, but ODBC ([Open Database Connectivity](https://learn.microsoft.com/en-us/sql/odbc/microsoft-open-database-connectivity-odbc)) is a standard C-based API that natively fits C and C++ development. InterSystems recommends the InterSystems ODBC

<a id="GDRIVE_intro_cplusplus_odbc"></a>

driver as the primary database driver for C and C++ applications.

**ODBC Driver**

The InterSystems ODBC driver is a general-purpose, fully compliant ODBC 3.5 driver.

- There is no standard repository for distributing ODBC drivers. The InterSystems implementation is available to customers in the All Components section of the [InterSystems Software Distribution Platform](https://downloads.intersystems.com/components).
- See [Using the InterSystems ODBC Driver](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=BNETODBC) for detailed documentation.

<a id="GDRIVE_intro_nodejs"></a>

### 1.5 Node.js

[Node.js](https://nodejs.org/) is a JavaScript runtime environment that allows JavaScript to run outside of a web browser, giving it access to system-level features like file systems and networks. *npm* is the package manager that comes with Node.js. If you don't

<a id="GDRIVE_intro_nodejs_native"></a>

have it yet, see the following article:

- [Download and install Node.js and npm](https://docs.npmjs.com/downloading-and-installing-node-js-and-npm)

**Native Node.js**

  The Native SDK for Node.js gives Node.js applications direct access to InterSystems IRIS features such as class method calls, globals, and database transactions.

  - See the [@intersystems/intersystems-iris-native](https://www.npmjs.com/package/@intersystems/intersystems-iris-native) npm repository page for information on the latest release.
  - See [InterSystems Native SDK for Node.js](https://docs.intersystems.com/irislatest/csp/docbook/Doc.View.cls?KEY=BJSNAT) for detailed documentation.

    After installing Node.js and npm, you can install the Native Node.js driver with:

    ```
       npm install @intersystems/intersystems-iris-native
    ```

    Check your installation with `node -v` and `npm -v`.

<a id="GDRIVE_iris"></a>

## 2 Connecting Your Application to InterSystems IRIS

This document explains how to make programmatic connections to an InterSystems IRIS® Data Platform instance or cluster from applications written in Python, Java, .NET, and C++. Such connections encompass multiple options and can be coded in different ways; this document provides illustrative examples that can be quickly examined and understood. In addition to instructions for basic connection code, this document shows you how to protect connections with [TLS encryption](ATLS.md), using a self-signed certificate provided by the target. Each of the sections listed below contains a link to more comprehensive documentation.

[Connect from Python using DB-API](#GDRIVE_iris_python)

[Connect from Java using JDBC](#GDRIVE_iris_jdbc)

[Connect from .NET using ADO.NET](#GDRIVE_iris_dotnet)

[Connect from C++ using ODBC](#GDRIVE_iris_odbc)

Connecting your Python, Java, .NET, or C/C++ application to InterSystems IRIS involves just three simple steps:

1. [Download the InterSystems driver package](https://downloads.intersystems.com/components) for DB-API (Python), JDBC (Java), ADO.NET (.NET), or ODBC (C++).
2. Gather the [connection information](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_info) for the InterSystems IRIS target you want to connect to, which includes the host identifier (hostname or IP address) and superserver port of the target instance, credentials to authenticate to InterSystems IRIS with sufficient privileges to execute the desired actions, and the namespace to connect to. For InterSystems IRIS clusters and instances on various platforms, see [InterSystems IRIS Connection Information](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_info).
3. Add the needed code to your application, as explained in the following sections. You can copy the completed connection code from the listing at the end of each section.

For detailed online learning content about the use of some of these languages with InterSystems products, see [Connecting to InterSystems Products with External Languages](https://learning.intersystems.com/course/view.php?id=1944). For information about all of the connection tools available from InterSystems, see [Connection Tools](#GDRIVE_intro).

> [!IMPORTANT]
> One of the required parameters in the connection code shown in this document is *namespace* (with the value USER throughout). InterSystems IRIS makes the distinction between the physical *databases* that store data and the logical *namespaces* used to interact with them, and the relationships between namespaces and databases may differ from one InterSystems IRIS instance to the next. To interact with any given data, therefore, you must determine and specify the appropriate namespace.

Third-party tools and technologies you might use to connect to InterSystems products or services likewise interact with namespaces only, but most use the standard term *database* to refer to them.

<a id="GDRIVE_iris_python"></a>

### 2.1 Connect from Python using DB-API

Before using these instructions, you should make sure that:

- Your development system has the [Python IDE](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_python) of your choice installed and has network access to your InterSystems IRIS target.
- You have [installed](https://pypi.org/project/intersystems-irispython/) the InterSystems DB-API driver to your development system.
- You have gathered the [connection information](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_info) for the InterSystems IRIS target you want to connect to.
- You have defined an SSL configuration in an SSL Settings File. On [Windows](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_tls_windotinifile), the file is [`SSLDefs.ini`](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_tls_windotinifile#ROARS_tls_windotinifile_setup), stored in the your the installation directory of your instance. On Unix, the `ISC_SSLConfigurations` environment variable points to the file.

You can copy the completed connection code from the listing that follows the instructions, including the steps required to add TLS encryption to the connection.

To code a DB-API connection to InterSystems IRIS, follow these steps:

1. Import the `iris` module.
2. Use the connection information for your instance to define the connection string, in the form `host-identifier:superserver-port/namespace`. Specify the username and password.
3. Add the name of the SSL configuration you would like to use, as defined in your SSL Settings File.
4. Finally, create the connection by calling `iris.connect()`. Close the connection when you are finished with it.

  You can copy the template code used here from the listing below.

  ```python
  import iris
  def main():
      # enter your connection string, username, and password
      connection_string = "host-identifier:superserver-port/namespace"
      username = "username"    # optional if using accessToken parameter
      password = "password"    # optional if using accessToken parameter
      # specify the SSL configuration
      context = "ssl-config-name"
      # create the connection
      connection = iris.connect(connection_string, username, password, sslcontext=context)
      # your application code here
      # close the connection
      connection.close()
  if __name__ == "__main__":
      main()
  ```

For more information about using Python and DB-API with InterSystems IRIS, see [Python DB-API Support](https://docs.intersystems.com/irislatest/csp/docbook/Doc.View.cls?KEY=BTPI_pyapi).

> [!IMPORTANT]
> Before using this minimal TLS configuration in production, please consult [TLS/SSL wrapper for socket objects](https://docs.python.org/3/library/ssl.html) in the Python documentation.

<a id="GDRIVE_iris_jdbc"></a>

### 2.2 Connect from Java using JDBC

Before using these instructions, you should make sure that:

- Your development system has version 1.8 of the JDK and the [Java IDE](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_java) of your choice installed and has network access to your InterSystems IRIS target.
- You have [downloaded](https://downloads.intersystems.com/components) the InterSystems JDBC driver, `intersystems-jdbc-`*version*`.jar`, to your development system.

  If InterSystems IRIS is installed locally or in a container on your development system, you can also find the file in *install-dir*`\dev\java\lib\JDK18` or *install-dir*`/dev/java/lib/1.8`, where *install-dir* is the InterSystems IRIS installation directory (*install-dir* in a container is `/usr/irissys`).

- You have gathered the [connection information](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_info) for the InterSystems IRIS target you want to connect to.
- You have obtained or downloaded the self-signed X.509 certificate provided by the InterSystems IRIS target and have placed it in a secure location.

You can [copy the completed connection code](#GDRIVE_iris_jdbc_code) from the listing that follows the instructions, including the steps required to add TLS encryption to the connection.

To code a JDBC connection to InterSystems IRIS, follow these steps:

1. Add the InterSystems JDBC driver, `intersystems-jdbc-`*version*`.jar`, to your local *CLASSPATH*.
2. Create a main method and import the `com.intersystems.jdbc.*` libraries.

  ```python
  import com.intersystems.jdbc.*;
  import java.sql.Connection;
  public class JDBCConnection {
      public static void main (String[] args) throws Exception {
      }
  }
  ```

3. Use the connection information for the InterSystems IRIS target to define the connection string, in the form `host-identifier:superserver-port/namespace`, and the credentials:

  ```python
  import com.intersystems.jdbc.*;
  import java.sql.Connection;
  public class JDBCConnection {
      public static void main (String[] args) throws Exception {
  ```

  **String dbUrl = "jdbc:IRIS://127.0.0.1:1972/User"; //replace this with your connection string**

**String user = "Admin";**

**String pass = "------"**

  ```
  }
  }
  ```

4. On the operating system command line, issue the following command to add the X.509 certificate to your keystore, supplying a keystore password and confirming `Trust this certificate? [no]: yes` as requested:

  ```
  keytool -importcert -file path-to-cert/cert-file.pem
    -keystore keystore.jks
  ```

5. In the directory containing the Java file in which you are coding the connection, create a configuration file named `SSLConfig.properties` and including these properties:

  ```
  trustStore=path-to-keystore/keystore.jks
  trustStorePassword=keystore-password
  ```

6. Set a new data source using `IRISDataSource` (or the standard driver manager you may have used to connect to other databases). Set the `URL`, `User`, and `Password` using the connection string and credentials for your target. Also set the connection security level to 10 to specify TLS encryption.

  ```python
  import com.intersystems.jdbc.*;
  import java.sql.Connection;
  public class JDBCConnection {
      public static void main (String[] args) throws Exception {
          String dbUrl = "jdbc:IRIS://127.0.0.1:1972/User"; //replace this with your connection string
          String user = "Admin";
          String pass = "------"
  ```

**IRISDataSource ds = new IRISDataSource();**

**ds.setURL(dbUrl);**

**ds.setUser(user);**

**ds.setPassword(pass);**

**ds.setConnectionSecurityLevel(10);**

  ```
      }
  }
  ```

7. Finally, create the connection.

  ```python
  import com.intersystems.jdbc.*;
  import java.sql.Connection;
  public class JDBCConnection {
      public static void main (String[] args) throws Exception {
          String dbUrl = "jdbc:IRIS://127.0.0.1:1972/User"; //replace this with your connection string
          String user = "Admin";
          String pass = "------"
          IRISDataSource ds = new IRISDataSource();
          ds.setURL(dbUrl);
          ds.setUser(user);
          ds.setPassword(pass);
          ds.setConnectionSecurityLevel(10);
  ```

**Connection dbconnection = ds.getConnection();**

  **System.out.println("Connected to InterSystems IRIS via JDBC.");**

  ```
      }
  }
  ```

You can copy the template code used here from the listing below.

```python
import com.intersystems.jdbc*;
import java.sql.Connection;
public class JDBCConnection{
  public static void main (String[] args) throws Exception {
      String dbUrl =
        "jdbc:IRIS://host-identifier:superserver-port/namespace";
      String user = "username";
      String pass = "password";
      IRISDataSource ds = new IRISDataSource();
      ds.setURL(dbUrl);
      ds.setUser(user);
      ds.setPassword(pass);
      ds.setConnectionSecurityLevel(10);
      Connection dbconnection = ds.getConnection();
      System.out.println("Connected to InterSystems IRIS via JDBC.");
  }
}
```

For more information about using Java and JDBC with InterSystems IRIS, see [Using Java with InterSystems Software](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=BJAVA).

For detailed information about connecting with TLS from Java applications, see [Configuring Java Clients to Use TLS with InterSystems IRIS](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_tls_javacli).

<a id="GDRIVE_iris_dotnet"></a>

### 2.3 Connect from .NET using ADO.NET

Before using these instructions, you should make sure that:

- Your development system has the .NET framework and Visual Studio (or another [.NET IDE](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_dotnet) of your choice) installed, and has network access to your InterSystems IRIS target.
- You have [downloaded](https://intersystems-community.github.io/iris-driver-distribution/) the InterSystems ADO.NET client assembly, `InterSystems.Data.IRISClient.dll`, to your development system.

  If InterSystems IRIS is installed locally or in a container on your development system, you can also find the file in *install-dir*`\dev\dotnet\bin\net5.0` (or *install-dir*`/dev/dotnet/bin/net5.0` on UNIX®/Linux), where *install-dir* is the InterSystems IRIS installation directory (*install-dir* in a container is `/usr/irissys`).

- You have gathered the [connection information](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_info) for the InterSystems IRIS target you want to connect to.
- You have obtained or downloaded the self-signed X.509 certificate provided by the InterSystems IRIS target and have placed it in a secure location.

You can [copy the completed connection code](#GDRIVE_iris_dotnet_code_tls) from the listing that follows the instructions, including the steps required to add TLS encryption to the connection.

To code an ADO.NET connection to InterSystems IRIS, follow these steps:

1. Add the InterSystems ADO.Net client assembly, `InterSystems.Data.IRISClient.dll`, as a dependency and declare it in the application, then create a namespace with an internal class that has a main method.
2. Install the X.509 certificate using the instructions for your platform, below. (Both Windows and UNIX/Linux systems provide several ways to install certificates.)
  - On Windows, open a Command Prompt window and enter the following command to add the certificate to the **Trusted Root Certification Authorities\** store under **Current User**:

    ```
    certutil -user -addstore Root path-to-certificate\certificate-file.pem
    ```

  - On the UNIX or Linux command line, follow these steps:
    a. Enter the following command to install the Dotnet Certificate Tool, **dotnet-certificate-tool** (see [https://github.com/gsoft-inc/dotnet-certificate-tool](https://github.com/gsoft-inc/dotnet-certificate-tool)):

      ```
      dotnet tool install --global dotnet-certificate-tool
      ```

    b. Use the tool to add the certificate to the **Root** store under **CurrentUser** (be sure to include **--store-name Root** as shown):

      ```
      certificate-tool add --cert path-to-certificate\certificate-file.pem
        --store-name Root
      ```

> [!NOTE]
> If the certificate is not in PEM format, use the appropriate flag in place of **--cert**; if the certificate is password-protected, include the **--password** flag. For more information, see the README file on GitHub.

3. Use the connection information for the InterSystems IRIS target to define the connection string:

  ```
  using System;
  using InterSystems.Data.IRISClient;
  namespace ADODemo
  {
     internal class Program
     {
        static void Main(string[] args)
        {
  ```

  **string connectionString = "Server = localhost; " +**

**"Port = 1972; Namespace = User;" +**

  **"User ID = Admin; Password = -------------; SSL = true";**

  ```
        }
     }
  }
  ```

4. Finally, pass the connection string as an argument to the `IRISADOConnection` method and create the connection:

  ```
  using System;
  using InterSystems.Data.IRISClient;
  namespace ADODemo
  {
     internal class Program
     {
        static void Main(string[] args)
        {
           string connectionString = "Server = localhost; " +
             "Port = 1972; Namespace = User;" +
             "User ID = Admin; Password = -------------; SSL = true";
  ```

  **IRISADOConnection connection = new IRISADOConnection(connectionString);**

**connection.Open();**

  **// when finished, use the line below to close the connection**

**// connection.Close();**

  ```
        }
     }
  }
  ```

You can copy the code used here from the listing below.

> [!NOTE]
> Other references to this code in the InterSystems documentation may use the `IRISConnection` method instead of the `IRISADOConnection`; the former is simply an alias to the latter, identical in practice.

```
using System;
using InterSystems.Data.IRISClient;
namespace ADODemo
{
   internal class Program
   {
      static void Main(string[] args)
      {
         string connectionString = "Server = host-identifier; " +
           "Port = superserver-port; Namespace = namespace;" +
           "User ID = username; Password = password; SSL = true";
         IRISADOConnection connection = new IRISADOConnection(connectionString);
         connection.Open();
         // when finished, use the line below to close the connection
         // connection.Close();
      }
   }
}
```

For more information about using .NET and ADO.NET with InterSystems IRIS, see [Using .NET with InterSystems Software](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=BNET).

For more detailed information about connecting with TLS from .NET applications, see [Configuring .NET clients to Use TLS with InterSystems IRIS](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_tls_dotnetcli).

<a id="GDRIVE_iris_odbc"></a>

### 2.4 Connect from C++ using ODBC

Before using these instructions, you should make sure that:

- Your development system has Visual Studio (or another C++ development environment of your choice) installed, and has network access to your InterSystems IRIS target.
- You have [downloaded](https://downloads.intersystems.com/components) the platform-specific InterSystems ODBC driver to your development system. (If InterSystems IRIS is installed locally on your development system, the driver is already installed and you do not need to download it.)
- You have gathered the [connection information](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_info) for the InterSystems IRIS target you want to connect to.
- You have obtained or downloaded the self-signed X.509 certificate provided by the InterSystems IRIS target and have placed it in a secure location.

You can [copy the completed connection code](#GDRIVE_iris_odbc_code_tls) from the listing that follows the instructions.

> [!NOTE]
> The ODBC driver is also used to connect C applications to InterSystems IRIS.

To code an ODBC connection to InterSystems IRIS, follow these steps:

1. If InterSystems IRIS is not installed locally, install the InterSystems ODBC driver as follows:
  - On Windows, execute the downloaded installer, `ODBC-`*version*`-win_x64.exe`.
  - On Linux or MacOS:
    a. Create the directory in which you want to install the driver, for example `/usr/irisodbc`.
    b. Unpack the downloaded `.tar` file, `ODBC-`*version*`-`*platform*`.tar.gz`, in that directory.
    c. Execute the `ODBCinstall` script.
2. Choose a location and name for a connection and configuration definitions file and set the environment variable `ISC_SSLconfigurations` to the full path (including filename) of this file. The default name and location is `C:\Program Files (x86)\Common Files\InterSystems\IRIS\SSLDefs.ini` on Windows, however you can place the file where you like as long as you set the environment variable. On UNIX/Linux, you must set the environment variable so the driver can locate the file.
3. Create the definitions file with the following contents:

  ```
  [ConnectionName]
  Address=host-identifier
  Port=superserver-port
  SSLConfig=TLSConfigName
  [TLSConfigName]
  VerifyPeer=1
  VerifyHost=0
  CAfile=path-to-certificate\certificate-file.pem
  TLSMinVersion=minimum-supported-tls-version
  TLSMaxVersion=maximum-supported-tls-version
  ```

  The connection definition includes the host identifier and superserver port for the InterSystems IRIS target that appear in the connection string variable `connect_cmd` in the code above, as well as the name of the TLS configuration definition. In the TLS configuration definition, `VerifyPeer=1` and `VerifyHost=0` indicate that in order to establish an encrypted connection, the client will verify the server’s certificate — that is, the self-signed certificate provided by the InterSystems IRIS target, specified in `CAfile` — but will not verify that the `Common Name` or `subjectAlternativeName` fields of the certificate match the host name or IP address as specified in the connection definition. For information about the correct values for `TLSMinVersion` and `TLSMaxVersion`, see [Which TLS](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ATLS#ATLS_about_osbased)

  [Versions Does My Instance of InterSystems IRIS Support?](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ATLS#ATLS_about_osbased) For more detailed information about the definitions file and its contents, see [Connecting from a Windows Client Using a Settings File](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_tls_windotinifile_setup).

> [!IMPORTANT]
> Generally speaking, the best practice when using TLS encryption is to require peer verification, so that both server and client must verify the certificate of the other party before establishing an encrypted connection. However, in the limited case presented here, only the client’s certificate is verified.

4. Create a DSN entry defining the InterSystems IRIS target as an ODBC data source. This entry contains the connection information for the target, corresponding to the fields of the connection string in the code — host identifier (`Host`), superserver port (`Port`), namespace (`Database`), username (`UID`), and password (`PWD`) . The steps to follow depend on your platform:
  - On Windows:
    a. Open the ODBC Data Source Administrator from the Control Panel by selecting **Administrative Tools** and then **ODBC Data Sources** (32 bit or 64 bit, depending on your system).
    b. On the User DSN or System DSN tab, select **Add**, then on the Create New Data Source panel select **InterSystems** **IRIS ODBC35**.
    c. Create a name and description for the source, enter the connection information in the appropriate locations, set **Authentication Method** to **Password**, and enter the name of the TLS configuration in the definitions file you created in the previous step as **SSL/TLS Server Name**.

> **Figure 1** — image omitted (see PDF page 20)

> [!IMPORTANT]
> The **Password with SSL/TLS** setting for **Authentication Method** is not required when using a definitions file, such as `ssldefs.ini`, as described in this procedure; it is included for legacy purposes only. If the definitions file is properly configured, the connection should use SSL/TLS automatically with **Password** as the authentication mechanism. If there are problems with the definitions file, the connection attempt may proceed without using SSL/TLS; if the server allows unencrypted connections, the connection may succeed.

    d. Optionally test the connection information using the **Test Connection** button, then click **OK**.
  - On Linux:
    a. Using the file *extract-directory*`/dev/odbc/redist/ssl/irisodbc.ini.template` as a template and the connection information, create an ODBC initialization file (typically called `odbc.ini`) in a location available to the connection code with values as described for the Windows DSN above, as shown here:

      ```
      [ODBC Data Sources]
      IRIS-TLS = IRIS-TLS
      [IRIS-TLS]
      Driver = /home/guest/iris/bin/libirisodbc35.so
      Description = demo TLS connection
      Host = host-identifier
      Port = superserver-port
      Namespace = namespace
      UID = username
      Password = password
      Protocol = TCP
      Query Timeout = 1
      Static Cursors = 0
      Trace = off
      TraceFile = logfile.log
      Service Principal Name = iris/target-domain-name
      Authentication Method = 2
      Security Level = 10
      SSL Server Name = tls-config-in-definitions-file
      ```

> [!NOTE]
> You can find the template file in the same location under the installation directory of an installed instance, which is `/usr/irissys` in a container.

    b. Set the environment variable `ODBCINI` to the full path (including filename) of the ODBC initialization file.
  - On UNIX, follow the instructions in [Defining an ODBC Data Source on UNIX](https://docs.intersystems.com/iris20212/csp/docbook/Doc.View.cls?KEY=BNETODBC_unixodbc).
5. Import the required libraries and create a main method:

  ```
  #ifdef _WIN32
  #include <windows.h>
  #endif
  #include <sql.h>
  #include <sqlext.h>
  #include <stdio.h>
  #include <tchar.h>
  int main()
  {
  }
  ```

6. Initialize variables, and allocate the environment and connection handles:

  ```
  #ifdef _WIN32
  #include <windows.h>
  #endif
  #include <sql.h>
  #include <sqlext.h>
  #include <stdio.h>
  #include <tchar.h>
  int main()
  {
  ```

  **RETCODE rc;        /* Return code for ODBC function */**

**HENV henv = NULL;  /* Environment handle */**

**HDBC hdbc = NULL;  /* Connection handle */**

**SQLTCHAR szOutConn[600];**

**SQLSMALLINT* cbOutConn = 0;**

  **SQLAllocHandle(SQL_HANDLE_ENV, SQL_NULL_HANDLE, &henv);** **SQLSetEnvAttr(henv, SQL_ATTR_ODBC_VERSION, (SQLPOINTER*)SQL_OV_ODBC3, 0);**

**SQLAllocHandle(SQL_HANDLE_DBC, henv, &hdbc);**

  ```
  }
  ```

7. Define the connection string, with the DSN that you defined. Call the method that creates the connection, `SQLDriverConnect`, passing in arguments such as the handle variables and connection string.

  ```
  #ifdef _WIN32
  #include <windows.h>
  #endif
  #include <sql.h>
  #include <sqlext.h>
  #include <stdio.h>
  #include <tchar.h>
  int main()
  {
      RETCODE rc;        /* Return code for ODBC function */
      HENV henv = NULL;  /* Environment handle */
      HDBC hdbc = NULL;  /* Connection handle */
      SQLTCHAR szOutConn[600];
      SQLSMALLINT* cbOutConn = 0;
      SQLAllocHandle(SQL_HANDLE_ENV, SQL_NULL_HANDLE, &henv);
      SQLSetEnvAttr(henv, SQL_ATTR_ODBC_VERSION, (SQLPOINTER*)SQL_OV_ODBC3, 0);
      SQLAllocHandle(SQL_HANDLE_DBC, henv, &hdbc);
  ```

  **SQLTCHAR connect_cmd[255] = _T("DSN=IRIS-TLS;\0");**

  **rc = SQLDriverConnect(hdbc, NULL, (SQLCHAR*) connect_cmd, SQL_NTS, szOutConn, 600, cbOutConn, SQL_DRIVER_COMPLETE);**

**if (rc == SQL_SUCCESS)**

**{**

**printf("Successfully connected!!\n");**

**}**

**else**

**{**

**printf("Failed to connect to IRIS\n");**

**exit(1);**

**}**

**SQLDisconnect(hdbc);**

  **SQLFreeHandle(SQL_HANDLE_DBC, hdbc);    /* Free connection handle */** **SQLFreeHandle(SQL_HANDLE_ENV, henv);    /* Free environment handle */**

**return 0;**

  ```
  }
  ```

You can copy the code used here from the listing below.

```
#ifdef _WIN32
#include <windows.h>
#endif
#include <sql.h>
#include <sqlext.h>
#include <stdio.h>
#include <tchar.h>
int main()
{
     RETCODE rc;                        /* Return code for ODBC functions */
     HENV henv = NULL;                  /* Environment handle */
     HDBC hdbc = NULL;                 /* Connection handle */
     SQLTCHAR szoutConn[600]
     SQLSMALLINT *cbOutConn = 0;
     SQLAllocHandle(SQL_HANDLE_ENV, SQL_NULL_HANDLE, &henv);
     SQLSetEnvAttr(henv, SQL_ATTR_ODBC_VERSION, (SQLPOINTER*)SQL_OV_ODBC3, 0);
     SQLAllocHandle(SQL_HANDLE_DBC, henv, &hdbc);
     SQLTCHAR connect_cmd[255] = _T("DSN=IRIS-TLS;\0");
     rc = SQLDriverConnect(hdbc, NULL, (SQLCHAR*) connect_cmd, SQL_NTS,
       szOutConn, 600, cbOutConn, SQL_DRIVER_COMPLETE);
     if (rc == SQL_SUCCESS)
     {
                 printf("Successfully connected!!\n");
     }
     else
     {
                 printf("Failed to connect to IRIS\n");
                 exit(1);
     }
     SQLDisconnect(hdbc);
     SQLFreeHandle(SQL_HANDLE_DBC, hdbc);    /* Free connection handle */
     SQLFreeHandle(SQL_HANDLE_ENV, henv);    /* Free environment handle */
     return 0;
}
```

For more information about using C++ and ODBC with InterSystems IRIS, see [Using the InterSystems ODBC Driver](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=BNETODBC).

For more detailed information about connecting with TLS using ODBC, see [Connecting from a Windows Client Using a Settings File](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_tls_windotinifile).

<a id="GDRIVE_document"></a>

## 3 Connecting Your Application to InterSystems IRIS Cloud Document

This document explains how to make programmatic connections to InterSystems IRIS® Cloud Document from applications written in Java or .NET. Such connections encompass multiple options and can be coded in different ways; this document provides illustrative examples that can be quickly examined and understood. As part of the instructions for basic connection code, you must protect connections with [TLS encryption](ATLS.md), using a self-signed certificate provided by the target; this document details some ways in which you might do so. Each of the sections listed below contains a link to more comprehensive documentation.

[Connect from Java](#GDRIVE_document_jdbc)

[Connect from .NET](#GDRIVE_document_dotnet)

Connecting your Java or .NET application to Cloud Document involves just three simple steps:

1. Download the InterSystems document driver for [Java](https://central.sonatype.com/artifact/com.intersystems/intersystems-document) or [.NET](https://www.nuget.org/packages/InterSystems.Data.Document/) and their dependency, a supported version of JDBC (minimum 3.10.1) or ADO.NET (minimum 2.3.3).
2. Gather the [connection information](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_info) for the Cloud Document deployment you want to connect to, which includes the hostname and superserver port of the target deployment, credentials to authenticate to the deployment, and the namespace to connect to. You can find the connection information on your deployment’s Deployment Details page in the InterSystems Cloud Services Portal.
3. Add the needed code to your application, as explained in the following sections. You can copy the completed connection code from the listing at the end of each section.

For detailed online learning content about the use of some of these languages with InterSystems products, see [Connecting to InterSystems Products with External Languages](https://learning.intersystems.com/course/view.php?id=1944). For information about all of the connection tools available from InterSystems, see [Connection Tools](#GDRIVE_intro).

> [!IMPORTANT]
> One of the required parameters in the connection code shown in this document is *namespace* (with the value USER throughout). Cloud Document makes the distinction between the physical *databases* that store data and the logical *namespaces* used to interact with them, and the relationships between namespaces and databases may differ from one Cloud Document instance to the next. To interact with any given data, therefore, you must determine and specify the appropriate namespace.

Third-party tools and technologies you might use to connect to InterSystems products or services likewise interact with namespaces only, but most use the standard term *database* to refer to them.

<a id="GDRIVE_document_jdbc"></a>

### 3.1 Connect from Java

Before using these instructions, you should make sure that:

- Your development system has version 1.8 of the JDK and the [Java IDE](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_java) of your choice installed and has network access to your Cloud Document deployment.
- You have [downloaded](https://central.sonatype.com/artifact/com.intersystems/intersystems-document) the InterSystems JDBC driver, `intersystems-document-`*version*`.jar`, to your development system.
- You have gathered the [connection information](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_info) for the Cloud Document deployment you want to connect to. In particular, you have identified the hostname, port, namespace, username, and password for your deployment found in the **Making External Connections** table on the Deployment Overview page in the InterSystems Cloud Services Portal.
- You have obtained or downloaded the self-signed X.509 certificate provided by the Cloud Document deployment (found on the Deployment Overview page in the InterSystems Cloud Services Portal) and have placed it in a secure location.

You can [copy the completed connection code](#GDRIVE_document_jdbc_code) from the listing that follows the instructions, including the steps required to add TLS encryption to the connection.

To code a JDBC connection to Cloud Document, follow these steps:

1. Add the InterSystems Cloud Document driver, `intersystems-document-`*version*`.jar`, as a dependency to your project.
2. On the operating system command line, issue the following command to add the X.509 certificate to your keystore, supplying a keystore password and confirming `Trust this certificate? [no]: yes` as requested:

  ```
  keytool -importcert -file path-to-cert/cert-file.pem -keystore keystore.jks
  ```

  Then, in the directory containing the Java file in which you are coding the connection, create a configuration file named `SSLConfig.properties` and includes these properties:

  ```
  trustStore=path-to-keystore/keystore.jks
  trustStorePassword=keystore-password
  ```

3. Create a main method and import the `com.intersystems.document.*` libraries. Then, create a `DataSource` object and set its fields to the appropriate connection values as indicated in the example. Be sure to also set the connection security level to 10.

  After setting the parameters for the server connection, call `preStart()` to initialize a pool size, then call `getConnection()` to create the connections. Be sure to close the connection with `close()` when you are finished with it.

  You can copy the following template code below:

  ```python
  import com.intersystems.document.*;
  public class JDBCConnection {
      public static void main (String[] args) throws Exception {
          DataSource pool = DataSource.createDataSource();
          pool.setServerName("???");   // replace ??? with the hostname of your deployment
          pool.setPortNumber(???);     // replace ??? with the port number of your deployment
          pool.setDatabaseName("???"); // replace ??? with the namespace specified by your deployment
          pool.setUser("SQLAdmin");
          pool.setPassword("------");  // enter the password you created for the deployment
          pool.setConnectionSecurityLevel(10);
          pool.preStart(10);
          pool.getConnection();
          System.out.println("Connection created");
          // use the connection here
          pool.close()
      }
  }
  ```

For more information about using the Cloud Document driver, see Using the Java Driver for Cloud Document

For detailed information about connecting with TLS from Java applications, see [Configuring Java Clients to Use TLS with InterSystems IRIS](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_tls_javacli).

<a id="GDRIVE_document_dotnet"></a>

### 3.2 Connect from .NET

Before using these instructions, you should make sure that:

- Your development system has the .NET framework and Visual Studio (or another [.NET IDE](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_dotnet) of your choice) installed, and has network access to your Cloud Document deployment.
- You have [downloaded](https://www.nuget.org/packages/InterSystems.Data.Document/) the Cloud Document NuGet package, `InterSystems.Data.Document.`*version*`.nupkg`, to your development system.
- You have gathered the [connection information](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_info) for the Cloud Document deployment you want to connect to. In particular, you have identified the hostname, port, namespace, username, and password for your deployment found in the **Making External Connections** table on the Deployment Overview page in the InterSystems Cloud Service Portal.
- You have obtained or downloaded the self-signed X.509 certificate provided by the Cloud Document deployment (found on the Deployment Overview page in the InterSystems Cloud Services Portal) and have placed it in a secure location.

You can [copy the completed connection code](#GDRIVE_document_dotnet_code_tls) from the listing that follows the instructions, including the steps required to add TLS encryption to the connection.

To code a .NET connection to Cloud Document, follow these steps:

1. Add the Cloud Document NuGet package, `InterSystems.Data.Document.`*version*`.nupkg`, as a dependency to your project.
2. Install the X.509 certificate using the instructions for your platform, below. (Both Windows and UNIX/Linux systems provide several ways to install certificates.)
  - On Windows, open a Command Prompt window and enter the following command to add the certificate to the **Trusted Root Certification Authorities\** store under **Current User**:

    ```
    certutil -user -addstore Root path-to-certificate\certificate-file.pem
    ```

  - On the UNIX or Linux command line, follow these steps:
    a. Enter the following command to install the Dotnet Certificate Tool, **dotnet-certificate-tool** (see [https://github.com/gsoft-inc/dotnet-certificate-tool](https://github.com/gsoft-inc/dotnet-certificate-tool)):

      ```
      dotnet tool install --global dotnet-certificate-tool
      ```

    b. Use the tool to add the certificate to the **Root** store under **CurrentUser** (be sure to include **--store-name Root** as shown):

      ```
      certificate-tool add --cert path-to-certificate\certificate-file.pem --store-name Root
      ```

> [!NOTE]
> If the certificate is not in PEM format, use the appropriate flag in place of **--cert**; if the certificate is password-protected, include the **--password** flag. For more information, see the README file on GitHub.

3. Import the driver by specifying `using InterSystems.Document;` at the top of your file. Then, create a `DataSource` object and set its fields to the appropriate connection values as indicated in the example below. Finally, call `GetConnection()` to create the connection. Be sure to close the connection with `Close()` when you are finished with it.

  You can copy the following template code below:

  ```
  using InterSystems.Document;
  DataSource ds = DataSource.CreateDataSource();
  string server = "???";    // replace ??? with the hostname of your deployment
  string port = "???";      // replace ??? with the port number of your deployment
  string ns = "???";        // replace ??? with the namespace specified by your deployment
  string user = "SQLAdmin";
  string pwd = "----";      // enter the password you created for the deployment
  string connectionString = $"Server={server}; Port={port}; Namespace={ns}; User ID={user};
  Password={pwd}; SSL = true";
  try
  {
      ds.SetConnectionString(connectionString);
      Connection connection = ds.GetConnection();
      // use the connection here
      Console.WriteLine("Made connection");
      ds.Close();
  } catch (Exception e)
  {
      Console.WriteLine(e.Message);
  }
  ```

For more information about using .NET with Cloud Document, see Using the .NET Driver for Cloud Document

For more detailed information about connecting with TLS from .NET applications, see [Configuring .NET clients to Use TLS with InterSystems IRIS](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_tls_dotnetcli).

<a id="GDRIVE_cloudsql"></a>

## 4 Connecting Your Application to InterSystems IRIS Cloud SQL

This document explains how to make programmatic connections to an InterSystems IRIS® Cloud SQL deployment from applications written in Python, Java, .NET, and C++. Such connections encompass multiple options and can be coded in different ways; this document provides illustrative examples that can be quickly examined and understood. In addition to instructions for basic connection code, this document shows you how to protect connections with [TLS encryption](ATLS.md), using a self-signed certificate provided by the target. In order to properly connect an application to a cloud service, you must also protect the connections with TLS. Each of the sections listed below contains a link to more comprehensive documentation.

[Connect from Python using DB-API](#GDRIVE_cloudsql_python)

[Connect from Java using JDBC](#GDRIVE_cloudsql_jdbc)

[Connect from .NET using ADO.NET](#GDRIVE_cloudsql_dotnet)

[Connect from C++ using ODBC](#GDRIVE_cloudsql_odbc)

Connecting your Python, Java, .NET, or C/C++ application to your Cloud SQL deployment involves just three simple steps:

1. [Download the InterSystems driver package](https://intersystems-community.github.io/iris-driver-distribution/) for DB-API (Python), JDBC (Java), ADO.NET (.NET), or ODBC (C++).
2. Gather the [connection information](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_info) for the Cloud Document deployment you want to connect to, which includes the hostname and superserver port of the target deployment, credentials to authenticate to the deployment, and the namespace to connect to. You can find the connection information on your deployment’s Deployment Details page in the InterSystems Cloud Services Portal.
3. Add the needed code to your application, as explained in the following sections. You can copy the completed connection code from the listing at the end of each section.

For detailed online learning content about the use of some of these languages with InterSystems products, see [Connecting to InterSystems Products with External Languages](https://learning.intersystems.com/course/view.php?id=1944). For information about all of the connection tools available from InterSystems, see [Connection Tools](#GDRIVE_intro).

<a id="GDRIVE_cloudsql_python"></a>

### 4.1 Connect from Python using DB-API

Before using these instructions, you should make sure that:

- Your development system has the [Python IDE](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_python) of your choice installed and has network access to your deployment.
- You have [installed](https://pypi.org/project/intersystems-irispython/) the InterSystems DB-API driver to your development system.
- You have gathered the [connection information](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_info) for the Cloud Document deployment you want to connect to. In particular, you have identified the hostname, port, namespace, username, and password for your deployment found in the **Making External Connections** table on the Deployment Overview page in the InterSystems Cloud Services Portal.
- You have obtained or downloaded the self-signed X.509 certificate provided by the Cloud Document deployment (found on the Deployment Overview page in the InterSystems Cloud Services Portal) and have placed it in a secure location.

You can [copy the completed connection code](#GDRIVE_cloudsql_python_code_tls) from the listing that follows the instructions, including the steps required to add TLS encryption to the connection.

To code a DB-API connection to InterSystems IRIS, follow these steps:

1. Import the `iris` module.
2. Use the connection information for your Cloud SQL deployment to define the connection string, in the form `host-identifier:superserver-port/namespace`. Specify the username and password.
3. Identify the SSL context by identifying the path to the X.509 certificate.
4. Finally, create the connection by calling `iris.connect()`. Close the connection when you are finished with it.

  You can copy the template code used here from the listing below.

  ```python
  import iris
  def main():
      # enter your connection string, username, and password
      connection_string = "host-identifier:superserver-port/namespace"
      username = "username"    # optional if using accessToken parameter
      password = "password"    # optional if using accessToken parameter
      # specify the TLS context
      context = "X.509-certificate-path"
      # create the connection
      connection = iris.connect(connection_string, username, password, sslcontext=context)
      # your application code here
      # close the connection
      connection.close()
  if __name__ == "__main__":
      main()
  ```

For more information about using Python and DB-API with InterSystems IRIS, see [Python DB-API Support](https://docs.intersystems.com/irislatest/csp/docbook/Doc.View.cls?KEY=BTPI_pyapi).

> [!IMPORTANT]
> Before using this minimal TLS configuration in production, please consult [TLS/SSL wrapper for socket objects](https://docs.python.org/3/library/ssl.html) in the Python documentation.

<a id="GDRIVE_cloudsql_jdbc"></a>

### 4.2 Connect from Java using JDBC

Before using these instructions, you should make sure that:

- Your development system has version 1.8 of the JDK and the [Java IDE](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_java) of your choice installed and has network access to your InterSystems IRIS target.
- You have [downloaded](https://intersystems-community.github.io/iris-driver-distribution/) the InterSystems JDBC driver, `intersystems-jdbc-`*version*`.jar`, to your development system.
- You have gathered the [connection information](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_info) for the Cloud Document deployment you want to connect to. In particular, you have identified the hostname, port, namespace, username, and password for your deployment found in the **Making External Connections** table on the Deployment Overview page in the InterSystems Cloud Service Portal.
- You have obtained or downloaded the self-signed X.509 certificate provided by the Cloud Document deployment (found on the Deployment Overview page in the InterSystems Cloud Services Portal) and have placed it in a secure location.

You can [copy the completed connection code](#GDRIVE_cloudsql_jdbc_code) from the listing that follows the instructions, including the steps required to add TLS encryption to the connection.

To code a JDBC connection to InterSystems IRIS, follow these steps:

1. Add the InterSystems Cloud Document driver, `intersystems-document-`*version*`.jar`, as a dependency to your project.
2. On the operating system command line, issue the following command to add the X.509 certificate to your keystore, supplying a keystore password and confirming `Trust this certificate? [no]: yes` as requested:

  ```
  keytool -importcert -file path-to-cert/cert-file.pem
    -keystore keystore.jks
  ```

  Then, in the directory containing the Java file in which you are coding the connection, create a configuration file named `SSLConfig.properties` and includes these properties:

  ```
  trustStore=path-to-keystore/keystore.jks
  trustStorePassword=keystore-password
  ```

3. Create a main method and import the `com.intersystems.jdbc.*` libraries. Use the connection information for your Cloud SQL deployment to define the connection string, in the form `host-identifier:superserver-port/namespace` and define the credentials.

  Create an `IRISDataSource` object and set the connection parameters accordingly. Be sure to also set the connection security level to 10.

  Finally, call `getConnection()` to make the connection. Close the connection with `close()` when you are finished with it.

  You can copy the template code used here from the listing below.

  ```python
  import com.intersystems.jdbc*;
  import java.sql.Connection;
  ```

  ```
  public class JDBCConnection{
    public static void main (String[] args) throws Exception {
        // define the connection parameters
        String dbUrl =
          "jdbc:IRIS://host-identifier:superserver-port/namespace";
        String user = "username";
        String pass = "password";
        // create an IRISDataSource and set the parameters,
        //   including the connection security level
        IRISDataSource ds = new IRISDataSource();
        ds.setURL(dbUrl);
        ds.setUser(user);
        ds.setPassword(pass);
        ds.setConnectionSecurityLevel(10);
        // create the connection
        Connection dbconnection = ds.getConnection();
        System.out.println("Connected to InterSystems IRIS via JDBC.");
        // use the connection here
        // close the connection when you are done with it
        dbconnection.close()
    }
  }
  ```

For more information about using Java and JDBC with InterSystems IRIS, see [Using Java with InterSystems Software](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=BJAVA).

For detailed information about connecting with TLS from Java applications, see [Configuring Java Clients to Use TLS with InterSystems IRIS](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_tls_javacli).

<a id="GDRIVE_cloudsql_dotnet"></a>

### 4.3 Connect from .NET using ADO.NET

Before using these instructions, you should make sure that:

- Your development system has the .NET framework and Visual Studio (or another [.NET IDE](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_dotnet) of your choice) installed, and has network access to your InterSystems IRIS target.
- You have [downloaded](https://intersystems-community.github.io/iris-driver-distribution/) the InterSystems ADO.NET client assembly, `InterSystems.Data.IRISClient.dll`, to your development system.

  If InterSystems IRIS is installed locally or in a container on your development system, you can also find the file in *install-dir*`\dev\dotnet\bin\net5.0` (or *install-dir*`/dev/dotnet/bin/net5.0` on UNIX®/Linux), where *install-dir* is the InterSystems IRIS installation directory (*install-dir* in a container is `/usr/irissys`).

- You have gathered the [connection information](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_info) for the Cloud Document deployment you want to connect to. In particular, you have identified the hostname, port, namespace, username, and password for your deployment found in the **Making External Connections** table on the Deployment Overview page in the InterSystems Cloud Service Portal.
- You have obtained or downloaded the self-signed X.509 certificate provided by the Cloud Document deployment (found on the Deployment Overview page in the InterSystems Cloud Services Portal) and have placed it in a secure location.

You can [copy the completed connection code](#GDRIVE_cloudsql_dotnet_code_tls) from the listing that follows the instructions, including the steps required to add TLS encryption to the connection.

To code an ADO.NET connection to InterSystems IRIS, follow these steps:

1. Add the InterSystems ADO.Net client assembly, `InterSystems.Data.IRISClient.dll`, as a dependency and declare it in the application, then create a namespace with an internal class that has a main method.

> **Figure 2** — image omitted (see PDF page 33)

2. Install the X.509 certificate using the instructions for your platform, below. (Both Windows and UNIX/Linux systems provide several ways to install certificates.)
  - On Windows, open a Command Prompt window and enter the following command to add the certificate to the **Trusted Root Certification Authorities\** store under **Current User**:

    ```
    certutil -user -addstore Root path-to-certificate\certificate-file.pem
    ```

  - On the UNIX or Linux command line, follow these steps:
    a. Enter the following command to install the Dotnet Certificate Tool, **dotnet-certificate-tool** (see [https://github.com/gsoft-inc/dotnet-certificate-tool](https://github.com/gsoft-inc/dotnet-certificate-tool)):

      ```
      dotnet tool install --global dotnet-certificate-tool
      ```

    b. Use the tool to add the certificate to the **Root** store under **CurrentUser** (be sure to include **--store-name Root** as shown):

      ```
      certificate-tool add --cert path-to-certificate\certificate-file.pem
        --store-name Root
      ```

> [!NOTE]
> If the certificate is not in PEM format, use the appropriate flag in place of **--cert**; if the certificate is password-protected, include the **--password** flag. For more information, see the README file on GitHub.

3. Use the connection information for the InterSystems IRIS target to define the connection string:

  ```
  using System;
  using InterSystems.Data.IRISClient;
  namespace ADODemo
  {
     internal class Program
     {
        static void Main(string[] args)
        {
  ```

  **string connectionString = "Server = localhost; " +**

**"Port = 1972; Namespace = User;" +**

  **"User ID = Admin; Password = -------------; SSL = true";**

  ```
        }
     }
  }
  ```

4. Finally, pass the connection string as an argument to the `IRISADOConnection` method and create the connection:

  ```
  using System;
  using InterSystems.Data.IRISClient;
  namespace ADODemo
  {
     internal class Program
     {
        static void Main(string[] args)
        {
           string connectionString = "Server = localhost; " +
             "Port = 1972; Namespace = User;" +
             "User ID = Admin; Password = -------------; SSL = true";
  ```

  **IRISADOConnection connection = new IRISADOConnection(connectionString);**

**connection.Open();**

  **// when finished, use the line below to close the connection**

**// connection.Close();**

  ```
        }
     }
  }
  ```

You can copy the code used here from the listing below.

> [!NOTE]
> Other references to this code in the InterSystems documentation may use the `IRISConnection` method instead of the `IRISADOConnection`; the former is simply an alias to the latter, identical in practice.

```
using System;
using InterSystems.Data.IRISClient;
namespace ADODemo
{
   internal class Program
   {
      static void Main(string[] args)
      {
         string connectionString = "Server = host-identifier; " +
           "Port = superserver-port; Namespace = namespace;" +
           "User ID = username; Password = password; SSL = true";
         IRISADOConnection connection = new IRISADOConnection(connectionString);
         connection.Open();
         // when finished, use the line below to close the connection
         // connection.Close();
      }
   }
}
```

For more information about using .NET and ADO.NET with InterSystems IRIS, see [Using .NET with InterSystems Software](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=BNET).

For more detailed information about connecting with TLS from .NET applications, see [Configuring .NET clients to Use TLS with InterSystems IRIS](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_tls_dotnetcli).

<a id="GDRIVE_cloudsql_odbc"></a>

### 4.4 Connect from C++ using ODBC

Before using these instructions, you should make sure that:

- Your development system has Visual Studio (or another C++ development environment of your choice) installed, and has network access to your InterSystems IRIS target.
- You have [downloaded](https://intersystems-community.github.io/iris-driver-distribution/) the platform-specific InterSystems ODBC driver to your development system. (If InterSystems IRIS is installed locally on your development system, the driver is already installed and you do not need to download it.)
- You have gathered the [connection information](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup#AB_idesetup_info) for the Cloud Document deployment you want to connect to. In particular, you have identified the hostname, port, namespace, username, and password for your deployment found in the **Making External Connections** table on the Deployment Overview page in the InterSystems Cloud Service Portal.
- You have obtained or downloaded the self-signed X.509 certificate provided by the Cloud Document deployment (found on the Deployment Overview page in the InterSystems Cloud Services Portal) and have placed it in a secure location.

You can [copy the completed connection code](#GDRIVE_cloudsql_odbc_code_tls) from the listing that follows the instructions.

> [!NOTE]
> The ODBC driver is also used to connect C applications to InterSystems IRIS.

To code an ODBC connection to InterSystems IRIS, follow these steps:

1. If InterSystems IRIS is not installed locally, install the InterSystems ODBC driver as follows:
  - On Windows, execute the downloaded installer, `ODBC-`*version*`-win_x64.exe`.
  - On Linux or MacOS:
    a. Create the directory in which you want to install the driver, for example `/usr/irisodbc`.
    b. Unpack the downloaded `.tar` file, `ODBC-`*version*`-`*platform*`.tar.gz`, in that directory.
    c. Execute the `ODBCinstall` script.
2. Choose a location and name for a connection and configuration definitions file and set the environment variable `ISC_SSLconfigurations` to the full path (including filename) of this file. The default name and location is `C:\Program Files (x86)\Common Files\InterSystems\IRIS\SSLDefs.ini` on Windows, however you can place the file where you like as long as you set the environment variable. On UNIX/Linux, you must set the environment variable so the driver can locate the file.
3. Create the definitions file with the following contents:

  ```
  [ConnectionName]
  Address=host-identifier
  Port=superserver-port
  SSLConfig=TLSConfigName
  [TLSConfigName]
  VerifyPeer=1
  VerifyHost=0
  CAfile=path-to-certificate\certificate-file.pem
  TLSMinVersion=minimum-supported-tls-version
  TLSMaxVersion=maximum-supported-tls-version
  ```

  The connection definition includes the host identifier and superserver port for the InterSystems IRIS target that appear in the connection string variable `connect_cmd` in the code above, as well as the name of the TLS configuration definition. In the TLS configuration definition, `VerifyPeer=1` and `VerifyHost=0` indicate that in order to establish an encrypted connection, the client will verify the server’s certificate — that is, the self-signed certificate provided by the InterSystems IRIS target, specified in `CAfile` — but will not verify that the `Common Name` or `subjectAlternativeName` fields of the certificate match the host name or IP address as specified in the connection definition. For information about the correct values for `TLSMinVersion` and `TLSMaxVersion`, see [Which TLS Versions Does My Instance of InterSystems IRIS Support?](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ATLS#ATLS_about_osbased) For more detailed information about the definitions file and its contents, see [Connecting from a Windows Client Using a Settings File](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_tls_windotinifile_setup).

> [!IMPORTANT]
> Generally speaking, the best practice when using TLS encryption is to require peer verification, so that both server and client must verify the certificate of the other party before establishing an encrypted connection. However, in the limited case presented here, only the client’s certificate is verified.

4. Create a DSN entry defining the InterSystems IRIS target as an ODBC data source. This entry contains the connection information for the target, corresponding to the fields of the connection string in the code — host identifier (`Host`), superserver port (`Port`), namespace (`Database`), username (`UID`), and password (`PWD`) . The steps to follow depend on your platform:
  - On Windows:
    a. Open the ODBC Data Source Administrator from the Control Panel by selecting **Administrative Tools** and then **ODBC Data Sources** (32 bit or 64 bit, depending on your system).
    b. On the User DSN or System DSN tab, select **Add**, then on the Create New Data Source panel select **InterSystems** **IRIS ODBC35**.
    c. Create a name and description for the source, enter the connection information in the appropriate locations, set **Authentication Method** to **Password**, and enter the name of the TLS configuration in the definitions file you created in the previous step as **SSL/TLS Server Name**.

> **Figure 3** — image omitted (see PDF page 36)

> [!IMPORTANT]
> The **Password with SSL/TLS** setting for **Authentication Method** is not required when using a definitions file, such as `ssldefs.ini`, as described in this procedure; it is included for legacy purposes only. If the definitions file is properly configured, the connection should use SSL/TLS automatically with **Password** as the authentication mechanism. If there are problems with the definitions file, the connection attempt may proceed without using SSL/TLS; if the server allows unencrypted connections, the connection may succeed.

    d. Optionally test the connection information using the **Test Connection** button, then click **OK**.
  - On Linux:
    a. Using the file *extract-directory*`/dev/odbc/redist/ssl/irisodbc.ini.template` as a template and the connection information, create an ODBC initialization file (typically called `odbc.ini`) in a location available to the connection code with values as described for the Windows DSN above, as shown here:

      ```
      [ODBC Data Sources]
      IRIS-TLS = IRIS-TLS
      [IRIS-TLS]
      Driver = /home/guest/iris/bin/libirisodbc35.so
      Description = demo TLS connection
      Host = host-identifier
      Port = superserver-port
      Namespace = namespace
      UID = username
      Password = password
      Protocol = TCP
      Query Timeout = 1
      Static Cursors = 0
      Trace = off
      TraceFile = logfile.log
      Service Principal Name = iris/target-domain-name
      Authentication Method = 2
      Security Level = 10
      SSL Server Name = tls-config-in-definitions-file
      ```

    b. Set the environment variable `ODBCINI` to the full path (including filename) of the ODBC initialization file.
  - On UNIX, follow the instructions in [Defining an ODBC Data Source on UNIX](https://docs.intersystems.com/iris20212/csp/docbook/Doc.View.cls?KEY=BNETODBC_unixodbc).
5. Import the required libraries and create a main method:

  ```
  #ifdef _WIN32
  #include <windows.h>
  #endif
  #include <sql.h>
  #include <sqlext.h>
  #include <stdio.h>
  #include <tchar.h>
  int main()
  {
  }
  ```

6. Initialize variables, and allocate the environment and connection handles:

  ```
  #ifdef _WIN32
  #include <windows.h>
  #endif
  #include <sql.h>
  #include <sqlext.h>
  #include <stdio.h>
  #include <tchar.h>
  ```

  ```
  int main()
  {
  ```

  **RETCODE rc;        /* Return code for ODBC function */**

**HENV henv = NULL;  /* Environment handle */**

**HDBC hdbc = NULL;  /* Connection handle */**

**SQLTCHAR szOutConn[600];**

**SQLSMALLINT* cbOutConn = 0;**

  **SQLAllocHandle(SQL_HANDLE_ENV, SQL_NULL_HANDLE, &henv);** **SQLSetEnvAttr(henv, SQL_ATTR_ODBC_VERSION, (SQLPOINTER*)SQL_OV_ODBC3, 0);**

**SQLAllocHandle(SQL_HANDLE_DBC, henv, &hdbc);**

  ```
  }
  ```

7. Define the connection string, with the DSN that you defined. Call the method that creates the connection, `SQLDriverConnect`, passing in arguments such as the handle variables and connection string.

  ```
  #ifdef _WIN32
  #include <windows.h>
  #endif
  #include <sql.h>
  #include <sqlext.h>
  #include <stdio.h>
  #include <tchar.h>
  int main()
  {
      RETCODE rc;        /* Return code for ODBC function */
      HENV henv = NULL;  /* Environment handle */
      HDBC hdbc = NULL;  /* Connection handle */
      SQLTCHAR szOutConn[600];
      SQLSMALLINT* cbOutConn = 0;
      SQLAllocHandle(SQL_HANDLE_ENV, SQL_NULL_HANDLE, &henv);
      SQLSetEnvAttr(henv, SQL_ATTR_ODBC_VERSION, (SQLPOINTER*)SQL_OV_ODBC3, 0);
      SQLAllocHandle(SQL_HANDLE_DBC, henv, &hdbc);
  ```

  **SQLTCHAR connect_cmd[255] = _T("DSN=IRIS-TLS;\0");**

  **rc = SQLDriverConnect(hdbc, NULL, (SQLCHAR*) connect_cmd, SQL_NTS, szOutConn, 600, cbOutConn, SQL_DRIVER_COMPLETE);**

**if (rc == SQL_SUCCESS)**

**{**

**printf("Successfully connected!!\n");**

**}**

**else**

**{**

**printf("Failed to connect to IRIS\n");**

**exit(1);**

**}**

**SQLDisconnect(hdbc);**

  **SQLFreeHandle(SQL_HANDLE_DBC, hdbc);    /* Free connection handle */** **SQLFreeHandle(SQL_HANDLE_ENV, henv);    /* Free environment handle */**

**return 0;**

  ```
  }
  ```

You can copy the code used here from the listing below.

```
#ifdef _WIN32
#include <windows.h>
#endif
#include <sql.h>
#include <sqlext.h>
#include <stdio.h>
#include <tchar.h>
int main()
{
     RETCODE rc;                        /* Return code for ODBC functions */
     HENV henv = NULL;                  /* Environment handle */
     HDBC hdbc = NULL;                 /* Connection handle */
     SQLTCHAR szoutConn[600]
     SQLSMALLINT *cbOutConn = 0;
     SQLAllocHandle(SQL_HANDLE_ENV, SQL_NULL_HANDLE, &henv);
     SQLSetEnvAttr(henv, SQL_ATTR_ODBC_VERSION, (SQLPOINTER*)SQL_OV_ODBC3, 0);
     SQLAllocHandle(SQL_HANDLE_DBC, henv, &hdbc);
     SQLTCHAR connect_cmd[255] = _T("DSN=IRIS-TLS;\0");
     rc = SQLDriverConnect(hdbc, NULL, (SQLCHAR*) connect_cmd, SQL_NTS,
       szOutConn, 600, cbOutConn, SQL_DRIVER_COMPLETE);
     if (rc == SQL_SUCCESS)
     {
                 printf("Successfully connected!!\n");
     }
     else
     {
                 printf("Failed to connect to IRIS\n");
                 exit(1);
     }
     SQLDisconnect(hdbc);
     SQLFreeHandle(SQL_HANDLE_DBC, hdbc);    /* Free connection handle */
     SQLFreeHandle(SQL_HANDLE_ENV, henv);    /* Free environment handle */
     return 0;
}
```

For more information about using C++ and ODBC with InterSystems IRIS, see [Using the InterSystems ODBC Driver](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=BNETODBC).

For more detailed information about connecting with TLS using ODBC, see [Connecting from a Windows Client Using a Settings File](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=ROARS_tls_windotinifile).
