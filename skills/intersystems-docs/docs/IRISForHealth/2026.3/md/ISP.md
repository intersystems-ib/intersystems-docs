---
id: ISP
title: InterSystems Supported Platforms
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 24
source_pdf: PDF/pdfs.zip!pdfs/pdfs/ISP.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=ISP"
generated_by: pdf2md.py 1.0.0
---

# InterSystems Supported Platforms

## Contents

- [1 Supported Technologies](#1-supported-technologies)
  - [1.1 Supported Platforms](#ISP_platforms)
    - [1.1.1 Operating System Patches and Service Packs](#ISP_platforms_patches)
    - [1.1.2 Distribution Kits and Operating System Versions](#ISP_select_the_correct_kit)
    - [1.1.3 Server Platforms](#ISP_platforms_server)
    - [1.1.4 Container Platforms](#ISP_platforms_container)
    - [1.1.5 Cloud Platforms](#ISP_platforms_cloud)
    - [1.1.6 Development Platforms](#ISP_platforms_devonly)
    - [1.1.7 Hardware Considerations](#ISP_platforms_hardware)
  - [1.2 Supported File Systems](#ISP_filesystems)
  - [1.3 Supported Web Servers](#ISP_webservers)
  - [1.4 Supported Web Browsers](#ISP_webbrowsers)
  - [1.5 ODBC Support](#ISP_odbc)
  - [1.6 Node.js Support](#ISP_nodejs)
  - [1.7 Platform Endianness](#ISP_endianness)
  - [1.8 Supported SQL Gateway Databases](#ISP_relgatewaydbs)
  - [1.9 Supported .NET Frameworks](#ISP_net)
  - [1.10 Supported Java Technologies](#ISP_ejb)
  - [1.11 Embedded Python Support](#ISP_ep)
  - [1.12 Other Supported Technologies](#ISP_other_technologies)
  - [1.13 Other Supported Features](#ISP_other)
- [2 Supported Languages](#2-supported-languages)
  - [2.1 InterSystems IRIS](#ISP_nls)
  - [2.2 NLP](#ISP_iknow)
- [3 Supported Version Compatibility](#3-supported-version-compatibility)
  - [3.1 ODBC and JDBC Compatibility](#ISP_interop_xdbc)
  - [3.2 Web Gateway Compatibility](#ISP_interop_gateway)
  - [3.3 Backup Restore Compatibility](#ISP_interop_backup)
  - [3.4 Journal Restore Compatibility (Upgrade Implications)](#ISP_interop_journal)
  - [3.5 Mirror Compatibility](#ISP_interop_mirror)
  - [3.6 Mirror Arbiter (ISCAgent) Compatibility](#ISP_interop_MirrorArbiter)
  - [3.7 ECP Compatibility](#ISP_interop_ecp)
- [4 Cross-Product Technology Matrix](#4-cross-product-technology-matrix)

<a id="ISP_technologies"></a>

## 1 Supported Technologies

This page lists the technologies that InterSystems products support.

<a id="ISP_platforms"></a>

### 1.1 Supported Platforms

This release supports the listed server platforms and operating system releases on the indicated InterSystems products.

- [Server Platforms](#ISP_platforms_server)
- [Container Platforms](#ISP_platforms_container)
- [Cloud Platforms](#ISP_platforms_cloud)
- [Development Platforms](#ISP_platforms_devonly)

For information on the features supported by a particular platform, see [Other Supported Technologies](#ISP_other).

<a id="ISP_platforms_patches"></a>

#### 1.1.1 Operating System Patches and Service Packs

Because InterSystems relies on the operating system vendor to ensure compatibility, InterSystems does not certify its products for specific operating system patches or service packs.

In the rare event that a specific patch or service pack (SP) is required to run InterSystems products, the appropriate table indicates the explicit requirement.

If a vendor introduces new features or functionality in a base version to create a new offering, InterSystems does not do additional testing but relies on the vendor to assure the quality of the base version.

<a id="ISP_select_the_correct_kit"></a>

#### 1.1.2 Distribution Kits and Operating System Versions

When selecting a distribution kit, be sure to choose the correct kit for the version of the Operating System that you are running. Some products provide a separate kit for each supported Operating System version.

When you upgrade your Operating System, verify whether your currently installed kit is still compatible with your new Operating System. If not, you will need to install a new kit that matches your new OS version, even though the product’s version has not changed.

<a id="ISP_platforms_server"></a>

#### 1.1.3 Server Platforms

| Platform | Notes |
| --- | --- |
| ®<br>IBM AIX 7.2, 7.3 for POWER<br>System-64 (POWER 8 and higher) | InterSystems IRIS supports OpenSSL 3.0 on AIX 7.2 and 7.3 via<br>the aixopenssl30 kit.This kit has, as prerequisites, the latest Tech<br>Level for either AIX 7.2 and 7.3.<br>InterSystems IRIS for AIX was compiled using the IBM XL C/C++<br>for AIX 16.1.x and 17.1.x compilers. If the system on which you<br>are installing InterSystems IRIS does not have both of these ver-<br>sions of the compiler or runtime already installed, you must install<br>them both. First install 16.1.x, then 17.1.x.<br>See https://www.ibm.com/support/pages/node/612497#171X for<br>more information. |
| Microsoft Windows:<br>• Server 2019, 2022, and 2025 for<br>x86–64<br>• Windows OS 11 for x86–64 |  |
| Oracle Linux 9 and 10 for x86–64 | Unmodified kernel. |
| Red Hat Enterprise Linux 9 and 10 for<br>x86-64 or ARM64 | To use Kerberos on the Red Hat platform, you must install the<br>krb5-devel package in addition to the krb5-libs package. See the<br>Red Hat Linux Platform Notes section of the “Preparing to Install<br>InterSystems IRIS” chapter of the Installation Guide for detailed<br>information on obtaining these components.<br>See Red Hat’s support lifecycle page for guidance on currently<br>supported minor versions. |
| SUSE Linux Enterprise Server 15 (SP6<br>and up) and 16 for x86-64 | See SUSE’s support lifecycle pagefor guidance on currently sup-<br>ported minor versions.<br>InterSystems IRIS requires OpenSSL 3, which is the default<br>starting with SP6. |
| Ubuntu 24.04 and 26.04 LTS for x86-64<br>or ARM64 | A default Ubuntu setting can result in semaphore deletion. See<br>the Ubuntu Platform Notes section of the “Preparing to Install<br>InterSystems IRIS” chapter of the Installation Guide for more<br>information. |

<a id="ISP_platforms_container"></a>

#### 1.1.4 Container Platforms

Container images from InterSystems comply with the [Open Container Initiative (OCI)](https://opencontainers.org/) specification and are built using the Docker Enterprise Edition engine, which fully supports the OCI standard. InterSystems containers therefore are supported on any OCI compliant runtime engine, both on-premises and in public clouds.

Container host systems are subject to the InterSystems Minimum Supported CPU policy.

InterSystems container images are built and tested using Ubuntu as their base operating system. These images are available for the CPU architectures shown below:

| Image Operating System | CPU Architecture |
| --- | --- |
| Ubuntu 24.04 | • Intel/AMD 64–bit<br>• ARM 64–bit |

<a id="ISP_platforms_cloud"></a>

#### 1.1.5 Cloud Platforms

InterSystems IRIS can be successfully deployed on cloud platforms that meet both of the following criteria:

- The operating system platform is in the supported [Server Platform](#ISP_platforms_server) list.
- The cloud platform provides support for their infrastructure.

Customers using mirroring on cloud virtual machines should note that the public clouds require IP addresses, as opposed to virtual IPs, for mirroring.

<a id="ISP_platforms_devonly"></a>

#### 1.1.6 Development Platforms

In addition to the listed [Server Platforms](#ISP_platforms_server), the following platforms are supported for development work:

| Platform | Notes |
| --- | --- |
| Apple macOS 13, 14, 15, and 26 for<br>ARM | Use the current version of OpenSSL.You can install this using<br>Homebrew: https://formulae.brew.sh/formula/openssl@3<br>InterSystems IRIS requires several dependencies to run on this<br>platform. See Installing Required Dependencies for more informa-<br>tion.<br>Key Management Interoperability Protocol (KMIP) is not supported<br>on macOS.<br>On the M1 platform, Shared Memory Connections (SHM) for Java<br>are not supported. |

Support for development platforms is subject to the following qualifications:

- Development platforms are to be used for application development only; they are not supported for deployment of applications.
- The results of comparative analysis will not be underwritten by InterSystems. No valid conclusions can be drawn from performance, sizing, or other measurements taken on supported development platforms versus other supported platforms.
- InterSystems will reevaluate its continued support for these platforms with each major release of InterSystems IRIS.

<a id="ISP_platforms_hardware"></a>

#### 1.1.7 Hardware Considerations

In most cases, this document focuses specifically on operating system versions, and only generally on the characteristics of the underlying hardware. This section is intended as a refinement of that approach, describing specific features of individual hardware offerings that InterSystems products recognize and use to their advantage.

**Minimum Supported CPU**

InterSystems IRIS running on Intel and AMD (amd64/x86_64) processors must include the AVX, AVX2, BMI, and BMI2 instructions.

<a id="ISP_filesystems"></a>

### 1.2 Supported File Systems

This release supports the following file systems on the specified platforms:

| Platform | Recommended File<br>System | Other Supported File Systems |
| --- | --- | --- |
| Apple macOS | HFS | APFS |
| ®<br>IBM AIX for POWER System-64 | 3,4<br>JFS2 |  |
| Microsoft Windows for x86-64 | NTFS |  |
| Oracle Linux for x86-64 | 4<br>XFS |  |
| Red Hat Enterprise Linux for x86-64 or<br>ARM64 | 4<br>XFS | 1 1,2,4<br>ext3 , ext4 , NFS |
| SUSE Linux Enterprise for x86-64 | 4<br>XFS | 4 1 1,2,4<br>Btrfs , ext3 , ext4 , NFS |
| Ubuntu for x86-64 or ARM64 | 4<br>XFS | 4 1 1,2,4<br>Btrfs , ext3 , ext4 , NFS |

1 The `data=journal` mount option for ext3/ext4 file systems is not supported.

2 For customers wishing to use ext4, InterSystems recommends it only be used for journal and WIJ volumes, and the XFS file system be used for data volumes.

3 For optimum journaling performance, the **cio** mount option is recommended for JFS2 file systems.

4 This file system enables faster database creation and expansion operations when compared with other options available.

Important: When running production systems, InterSystems recommends using only the file systems listed in the Recommended File System column.

<a id="ISP_webservers"></a>

### 1.3 Supported Web Servers

This release supports CSP technology on the following web servers for the indicated platforms. This does not necessarily mean that all InterSystems products run on these platforms, but rather that the InterSystems Web Gateway component does.

| Web Server | Platform |
| --- | --- |
| Apache 2.4 | • Apple macOS<br>• ® *<br>IBM AIX for POWER System-64<br>• **<br>Microsoft Windows<br>• Oracle Linux<br>• Red Hat Enterprise Linux<br>• SUSE Linux Enterprise<br>• Ubuntu |
| Microsoft IIS 7.0 and later | • Microsoft Windows |
| Nginx (Stable) | • Apple macOS<br>• ®<br>IBM AIX for POWER System-64<br>• Microsoft Windows<br>• Red Hat Enterprise Linux<br>• SUSE Linux Enterprise<br>• Ubuntu |

*Using Kerberos security and/or SSL for the Web Gateway on 64-bit UNIX® platforms requires 64-bit Apache.

**Requires manual configuration. See Install a Stand-Alone Web Gateway for details.

<a id="ISP_webbrowsers"></a>

### 1.4 Supported Web Browsers

InterSystems IRIS supports CSP on the web browsers listed in the following tables.

**Browser Platforms**

Newer versions of the browsers listed in the following table will be supported with the understanding that critical issues may be found that will have to be corrected in a major release of InterSystems IRIS. Those fixes will not be backported to earlier releases of InterSystems IRIS.

InterSystems also requires that browsers support the XML HTTP interface which limits support for some older browser versions.

| Platform | Supported Web Browsers |
| --- | --- |
| Windows | Chrome, Edge, Firefox, Opera |
| Linux | Firefox |
| Android | Chrome |
| iOS | Safari |
| macOS | Chrome, Firefox, Opera, Safari |

**Portals**

Support for the InterSystems IRIS Management Portal is limited to the browsers listed in the following table. Except where noted, this includes support for InterSystems IRIS® Business Intelligence functionality. New versions released by vendors are assumed to provide backward compatibility; they are supported as described in [Supported Web Browsers](#ISP_webbrowsers) and are tested as they become available.

| Web Browser (Platform) | Version |
| --- | --- |
| Chrome (Windows, macOS) | latest released |
| Edge (Windows)* | latest released |
| Firefox (Windows, macOS, Linux) | latest released |

*At this time, InterSystems does not fully support InterSystems IRIS® Business Intelligence functionality on Microsoft Edge.

<a id="ISP_odbc"></a>

### 1.5 ODBC Support

InterSystems products support multithreaded ODBC on most platforms.

The InterSystems ODBC driver on UNIX®-based systems supports the following driver managers:

- The iODBC driver manager (see [http://www.iodbc.org](https://www.iodbc.org/)) — for use with the Unicode and 8-bit ODBC APIs; works with the **select** executable and the following drivers:

| libirisodbc35.so | iODBC 3.5 driver |
| --- | --- |
| libirisodbciw35.so | iODBC 3.5 Unicode driver |

- The unixODBC driver manager (see [http://www.unixodbc.org](https://www.unixodbc.org)) — for use with the 8-bit ODBC API only; works with the **selectu** executable and the following driver:

| libirisodbcuw35.so | unixODBC 3.5 Unicode driver |
| --- | --- |
| libirisodbcur6435.so | unixODBC Real Mode built 3.5 driver |

<a id="ISP_nodejs"></a>

### 1.6 Node.js Support

This release supports Node.js clients on the platforms and operating system versions listed in the [Supported Server Platforms](#ISP_platforms) table. For information about installation and configuration, see Native SDK for Node.js.

<a id="ISP_endianness"></a>

### 1.7 Platform Endianness

When restoring a backup or transferring a database, the target system must be the same Endianness (Big-endian or Little-endian) as the source system; for example, if a backup was created on a Big-endian system, it cannot be restored to a Little-endian system. For information, see Using cvendian to Convert Between Big-endian and Little-endian Systems.

The following table identifies the Endianness of the supported server platforms for this release:

| Platform | Endianness |
| --- | --- |
| Apple macOS | Little-endian |
| ®<br>IBM AIX for POWER System-64 | Big-endian |
| Microsoft Windows for x86-64 | Little-endian |
| Oracle Linux for x86-64 | Little-endian |
| Red Hat Enterprise Linux for x86-64 or ARM64 | Little-endian |
| SUSE Linux Enterprise Server for x86-64 | Little-endian |
| Ubuntu for x86–64 or ARM64 | Little-endian |

<a id="ISP_relgatewaydbs"></a>

### 1.8 Supported SQL Gateway Databases

The InterSystems IRIS SQL Gateway supports access to external databases from InterSystems IRIS so long as:

- The external database is supported by its manufacturer. For example, InterSystems IRIS can support a connection to Oracle 10g as long as Oracle 10g is still in Oracle's extended maintenance window.
- The connecting driver is compliant with the appropriate protocol. InterSystems IRIS supports ODBC 3.0 through 3.7 as well as JDBC 4.0 through 4.3.

The SQL Gateway provides features for querying external databases using the InterSystems IRIS SQL dialect. InterSystems regularly tests these features against the latest versions of the following database systems:

- IBM Db2
- IBM Informix
- Microsoft SQL Server
- MySQL
- Oracle
- Sybase Adaptive Server Enterprise

<a id="ISP_net"></a>

### 1.9 Supported .NET Frameworks

InterSystems supports .NET on Windows, Linux, and macOS. Versions of the .NET Framework are supported only on Windows. All InterSystems assemblies for .NET are installed to the .NET GAC (Global Assembly Cache) when InterSystems IRIS is installed.

You can use any version of Visual Studio that is supported by Microsoft for your .NET development, with the following exception: Entity Framework (EF) development requires specific Visual Studio tools to be installed in order to work with newer versions of Visual Studio. The current EF Provider supports up to VS 2019 for InterSystems IRIS. VS 2022 is not supported.

> [!NOTE]
> The InterSystems IRIS installation procedure does not install or upgrade any version of .NET or .NET Framework. Your client system must have a supported version of .NET or .NET Framework installed in order to use these assemblies.

There is a separate version of the `IRISClient` assembly (`InterSystems.Data.IRISClient.dll`) for each supported version of .NET and .NET Framework. These files are located in the following subdirectories of `<iris-install-dir>\dev\dotnet` (see “Installation Directory” in the *Installation Guide* for the location of `<iris-install-dir>` on your system):

- .NET 8.0: `\dev\dotnet\bin\net8.0`
- .NET 9.0: `\dev\dotnet\bin\net9.0`
- .NET 10.0: `\dev\dotnet\bin\net10.0`

The current default version is .NET 10.0.

> [!NOTE]
> **Extra Requirements for XEP**

If your application uses both .NET Framework and XEP (see *Persisting .NET Objects with InterSystems XEP*), you must also declare the `InterSystems.Data.XEP.dll` assembly.

There is a separate version of this file for each of the following .NET Framework versions:

- .NET Framework 3.5: `\dev\dotnet\bin\v3.5`
- .NET Framework 4.6.2: `\dev\dotnet\bin\v4.6.2`

  XEP does not require a separate assembly if your application uses .NET 6.0 or higher.

In some applications, the .NET Framework assemblies may be used to load unmanaged code libraries. Both 32-bit and 64- bit assemblies are provided for each supported version, which makes it possible to create gateway applications for 64-bit Windows that can load 32-bit libraries.

If you wish to use a version other than the default for your system, some extra configuration will be required to set the path to your desired language platform.

> [!NOTE]
> InterSystems IRIS .NET clients do not support Kerberos because the .NET Framework does not include direct Kerberos support.

<a id="ISP_ejb"></a>

### 1.10 Supported Java Technologies

InterSystems Java products require a Java Development Kit (JDK) from Oracle (or a compatible JDK). This release supports the following JDKs:

| Development Kits | Versions |
| --- | --- |
| Java SE Development Kit (JDK) | 8 and higher |
| OpenJDK | 8 and higher |

Please contact InterSystems if you would like to take advantage of InterSystems product license sharing when running Java on Windows Terminal Servers.

<a id="ISP_ep"></a>

### 1.11 Embedded Python Support

The following table summarizes the versions of Python supported when using Embedded Python with InterSystems products. (Supported operating system versions are those listed in the [Supported Server Platforms](#ISP_platforms) table.)

The default version of Python supported for Embedded Python is the version that comes with your operating system.

The table also shows the additional versions of Python tested for Embedded Python by InterSystems for each operating system. Do not use a version of Python that is not supported by your operating system.

For more information, see Configure Embedded Python.

> [!IMPORTANT]
> InterSystems IRIS does not support free threading in Python when used with Embedded Python. Do not disable the global interpreter lock (GIL) if you are using Embedded Python. For more information, see [Python support for free threading](https://docs.python.org/3/howto/free-threading-python.html).

> [!NOTE]
> The limitations in the table below do not apply to code written in Python that interacts with the InterSystems IRIS kernel using a driver in an InterSystems IRIS software development kit (SDK).

| Platform | Default Version of Python<br>Supported for Embedded<br>Python | Other Versions of Python<br>Tested for Embedded Python |
| --- | --- | --- |
| Apple macOS | No default version | Python 3.11, 3.12, 3.13, and<br>3.14 (installed with Homebrew) |
| ®<br>IBM AIX for POWER System-64 | No default version | 1<br>Python 3.9.18+ , 3.12.13+, and<br>3.14.6+ (installed from the AIX<br>Toolbox for Open Source<br>Software) |
| Microsoft Windows for x86-64 | No default version | 2<br>Python 3.9 , Python 3.10, 3.11,<br>3.12, 3.13, and 3.14 |
| Oracle Linux for x86-64 | 1<br>Oracle Linux 9: Python 3.9<br>Oracle Linux 10: Python 3.12 | 3<br>Oracle Linux 9: Python 3.14<br>4<br>Oracle Linux 10: Python 3.14 |
| Red Hat Enterprise Linux for x86-64 or<br>ARM64 | 1<br>Red Hat 9: Python 3.9<br>Red Hat 10: Python 3.12 | Red Hat 9: Python 3.12 and<br>5<br>3.14<br>6<br>Red Hat 10: Python 3.14 |
| SUSE Linux Enterprise Server for x86-64 | 1<br>SUSE 15: Python 3.6<br>SUSE 16: Python 3.13 | 7<br>SUSE 15: Python 3.12 |
| Ubuntu for x86–64 or ARM64 | Ubuntu 24.04: Python 3.12<br>Ubuntu 26.04: Python 3.14 | None tested |

1 This version of Python is no longer supported by the Python Software Foundation, however, it continues to be supported

by the platform vendor.

2 This version of Python is no longer supported by the Python Software Foundation, however, it was tested for purposes

of backward compatibility.

3 Python 3.14 tested with Oracle Linux 9.8.

4 Python 3.14 tested with Oracle Linux 10.2.

5 Python 3.14 tested with Red Hat 9.8.

6 Python 3.14 tested with Red Hat 10.2.

7 Python 3.12 tested with SUSE 15.6.

<a id="ISP_other_technologies"></a>

### 1.12 Other Supported Technologies

This release supports other technologies as specified in the following tables:

| Supported Libraries | Version |
| --- | --- |
| ICU | 69.1 |
| Xerces | 3.2 |
| Xalan | *<br>1.12 |
| OpenSSL | Instance-specific; to determine the version in use by<br>the instance, call<br>$SYSTEM.Encryption.OpenSSLVersion() |

* New at this release.

| ODBC Driver Managers | Version |
| --- | --- |
| unixODBC | 2.3.4 |
| iODBC | 3.52.4 |

<a id="ISP_other"></a>

### 1.13 Other Supported Features

InterSystems products support the LDAP protocol, multithreaded callin, T-SQL programming extensions, the MQ Interface, and IntegratedML as indicated in the following table. (Supported operating system versions are those listed in the [Supported Server Platforms](#ISP_platforms) table.)

| Platform | Supported Features |
| --- | --- |
| Apple macOS | LDAP, T-SQL, IntegratedML, AI Hub |
| ®<br>IBM AIX for POWER System-64 | 1<br>LDAP, T-SQL, MQ Interface |
| Microsoft Windows for x86-64 | LDAP, Multithreaded Callin, T-SQL, MQ<br>1<br>Interface , IntegratedML, AI Hub |
| Oracle Linux for x86-64 | LDAP, Multithreaded Callin, T-SQL, MQ<br>1<br>Interface , AI Hub |
| Red Hat Enterprise Linux for x86-64 or ARM64 | LDAP, Multithreaded Callin, T-SQL, MQ<br>1<br>Interface , IntegratedML, AI Hub |
| SUSE Linux Enterprise for x86-64 | LDAP, Multithreaded Callin, T-SQL, MQ<br>1<br>Interface , IntegratedML, AI Hub |
| Ubuntu for x86–64 or ARM64 | LDAP, Multithreaded Callin, T-SQL, MQ<br>1<br>Interface , IntegratedML, AI Hub |

1 The minimum version supported by InterSystems IRIS is WebSphere MQ V7.0.

<a id="ISP_languages"></a>

## 2 Supported Languages

InterSystems IRIS provides National Language Support (NLS) for selected regions in one or more character sets. InterSystems IRIS also includes utility translations for some languages. These localizations exist for the languages as indicated in the following table.

InterSystems IRIS documentation is available in English and Japanese.

<a id="ISP_nls"></a>

### 2.1 InterSystems IRIS

The languages in the following table are supported by InterSystems IRIS in this release:

| Language | Character Sets | Utility<br>Translation |
| --- | --- | --- |
| Arabic | CP1256 (Arabic), Latin/Arabic, Unicode |  |
| Chinese (Simplified) | GB18030 (Chinese National Standard), Unicode |  |
| Chinese (Traditional) | Unicode |  |
| Chinese (Mandarin) | Unicode | Included |
| Czech | CP1250 (Central Europe), Latin-2, Unicode |  |
| Danish | Latin-1, Latin-9, CP1252 (Western Europe), Unicode |  |
| Dutch | Latin-1, Latin-9, CP1252 (Western Europe), Unicode | Included |
| English | †<br>ASCII , Latin-1, Latin-9, CP1252 (Western Europe), Unicode | Included |
| Finnish | Latin-1, Latin-9, CP1252 (Western Europe), Unicode |  |
| French | Latin-1, Latin-9, CP1252 (Western Europe), Unicode | Included |
| German | Latin-1, Latin-9, CP1252 (Western Europe), Unicode | Included |
| Greek | CP1253 (Greek), Latin-G, Unicode |  |
| Hebrew | CP1257 (Hebrew), Latin-H, Unicode |  |
| Hungarian | CP1250 (Central Europe), Latin-2, Unicode |  |
| Italian | Latin-1, Latin-9, CP1252 (Western Europe), Unicode | Included |
| Japanese | Unicode | Included |
| Korean | Unicode | Included |
| Lithuanian | CP1257 (Baltic), Latin-4, Latin-6, Latin-7, Unicode |  |
| Maltese | Latin-3, Unicode |  |
| Polish | CP1250 (Central Europe), Latin-2, Unicode |  |
| Portuguese (Brazil) | Latin-1, Latin-9, CP1252 (Western Europe), Unicode | Included |
| Russian | CP1251 (Cyrillic), Latin-C, Unicode | Included |
| Slovak | Unicode |  |
| Slovenian | Unicode |  |
| Spanish | Latin-1, Latin-9, CP1252 (Western Europe), Unicode | Included |
| Thai | CP874 (Thai), Latin-T, Unicode |  |
| Turkish | Unicode |  |
| Ukranian | Unicode | Included |

† US English only.

<a id="ISP_iknow"></a>

### 2.2 NLP

The following languages are supported by Natural Language Processing in this release:

- Dutch
- English
- French
- German
- Japanese
- Portuguese
- Russian
- Spanish
- Swedish
- Ukrainian

<a id="ISP_interop"></a>

## 3 Supported Version Compatibility

This page describes which components of InterSystems IRIS® data platform can be used across different release versions.

> [!NOTE]
> Throughout this page, “version 2026.2” refers to InterSystems IRIS version 2026.2.

For information about compatibility between InterSystems IRIS and other InterSystems software, see the *InterSystems IRIS Migration Guide* on the [WRC distribution site](https://wrc.intersystems.com/wrc/coDistDocs.csp) under **Docs**.

<a id="ISP_interop_xdbc"></a>

### 3.1 ODBC and JDBC Compatibility

While InterSystems IRIS ODBC and JDBC clients are forward- and backward-compatible with all versions of InterSystems IRIS, it is best practice to keep them updated to benefit from the latest bug fixes, client/server capabilities, and optimizations.

Customers are advised to upgrade their client libraries before upgrading their InterSystems IRIS server.

The following table describes the version interoperability between ODBC and JDBC clients, and servers.

| Client Version | IRIS Server Version |
| --- | --- |
| 2026.2 2018.1 through 2026.2<br>2026.1 2018.1 through 2026.1<br>2025.1 2018.1 through 2025.1<br>2024.3 2018.1 through 2024.3<br>2024.2 2018.1 through 2024.2<br>2024.1 2018.1 through 2024.1 |  |

<a id="ISP_interop_gateway"></a>

### 3.2 Web Gateway Compatibility

The InterSystems Web Gateway is backward-compatible with earlier versions of InterSystems IRIS. However, using an earlier version of the Web Gateway with a newer version of InterSystems IRIS is not supported.

Customers are advised to upgrade the Web Gateway before upgrading their InterSystems IRIS server.

The following table describes the version interoperability between the Web Gateway and InterSystems IRIS.

| Web Gateway Version | Compatible InterSystems IRIS Versions |
| --- | --- |
| 2026.1 2018.1 through 2026.1<br>2025.1 2018.1 through 2025.1<br>2024.3 2018.1 through 2024.3<br>2024.2 2018.1 through 2024.2<br>2024.1 2018.1 through 2024.1 |  |

<a id="ISP_interop_backup"></a>

### 3.3 Backup Restore Compatibility

Backups should always be restored on an InterSystems IRIS instance that is running the same, or a more recent version, than the instance that created the backup. This is because an older version of InterSystems IRIS may not be able to process newer features.

<a id="ISP_interop_journal"></a>

### 3.4 Journal Restore Compatibility (Upgrade Implications)

Journal file restores are guaranteed to be successful when restored on an InterSystems IRIS instance that is running the same, or a more recent version than the instance that created the journal file. More specifically, a journal file restore is guaranteed to be successful if the target instance uses the same version or a later version of the journal file format, relative to the journal file being used. On the other hand, journal file restores are *not* guaranteed to be successful when restoring to an older instance.

> [!IMPORTANT]
> InterSystems IRIS 2025.1 introduces a new journal file format that is incompatible with earlier versions. Journal files created by instances running InterSystems IRIS 2025.1 or later cannot be restored on instances running any version prior to InterSystems IRIS 2025.1.

As a consequence, for a mirrored system, when you upgrade to a version from one version to another that uses a different journal file format, you must take care to do the upgrades in the correct order. Specifically, always upgrade backup members *before* upgrading the primary.

InterSystems strongly recommends always upgrading to the most recent maintenance release available for your InterSystems IRIS version to ensure feature compatibility.

<a id="ISP_interop_mirror"></a>

### 3.5 Mirror Compatibility

All members of a mirror must run on the same version of InterSystems IRIS. There are two exceptions:

1. Mirror members may run on different versions for the duration of a mirror upgrade. See Upgrading a Mirror in the “Upgrading InterSystems IRIS” chapter of the *Installation Guide*. Once an upgraded mirror member becomes primary, you cannot allow the other failover member or any DR async members to become primary or access the application, until that member has been upgraded.
2. Async members may run on a different version than the other members of the mirror, for the following reasons:
  - DR async members may continue to run on an older version for an extended period of time, as part of a broader upgrade strategy. For example, to fall back to after upgrading the primary and backup members.
  - Reporting async members may run on a newer version to take advantage of a newer reporting features when upgrading the primary and backup members is not warranted.

Mirroring relies on journaling, hence the restrictions and recommendations described in the previous section also apply here.

<a id="ISP_interop_MirrorArbiter"></a>

### 3.6 Mirror Arbiter (ISCAgent) Compatibility

The ISCAgent serving as arbiter does not have to run the same version of InterSystems IRIS as the members of the mirror for which it is configured. We recommend that the arbiter always run a version greater than or equal to the highest version of the mirror members that connect to it. InterSystems recommends that you upgrade the arbiter when you upgrade the mirror members, so you can be sure to have the latest version of the ISCAgent.

<a id="ISP_interop_ecp"></a>

### 3.7 ECP Compatibility

ECP is backward and forward compatible between InterSystems IRIS versions. This includes compiled routines and class definitions, which can be passed over ECP and run on instances that are running a different version of InterSystems IRIS. However, application code on both ends of an ECP connection must be compatible. For example, if your code performs different business logic on different ECP servers, then your overall application behavior will be unpredictable.

Customers are advised to ensure that their feature usage is compatible with all of their versions of InterSystems IRIS that are connected via ECP. For example, InterSystems IRIS 2021.2 introduced transparent stream compression. If a newer server writes stream data via ECP to an older server, the stream data won’t be readable on servers running versions that don't support transparent stream compression. Such incompatibilities can exist and are typically addressed in Maintenance Releases. InterSystems strongly recommends always upgrading your ECP configurations to the most recent maintenance release available for your InterSystems IRIS version.

Once a database has been updated to the extended database format, it can be mounted only by instances of InterSystems IRIS 2026.1 or later and cannot be mounted or accessed via ECP by earlier instances (see Extended Database Size).

<a id="ISP_crossprod"></a>

## 4 Cross-Product Technology Matrix

In general, connectivity components of InterSystems IRIS are not compatible with older InterSystems products. However, there are certain exceptions. For information about cross-product compatibility, see “Coexistence & Compatibility” in the InterSystems IRIS Migration Guide. You can download this guide from the [WRC Document Distribution page](https://wrc.intersystems.com/wrc/coDistDocs.csp) (login required).
