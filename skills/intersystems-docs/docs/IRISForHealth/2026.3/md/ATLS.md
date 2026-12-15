---
id: ATLS
title: About TLS
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 8
source_pdf: PDF/pdfs.zip!pdfs/pdfs/ATLS.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=ATLS"
generated_by: pdf2md.py 1.0.0
---

# About TLS

## Contents

- [1 InterSystems IRIS Support for TLS](#ATLS_about_support)
- [2 Which TLS Versions Does My Instance of InterSystems IRIS Support?](#2-which-tls-versions-does-my-instance-of-intersystems-iris-support)
  - [2.1 Red Hat Linux 8 TLS Notes](#ATLS_about_osbased_rh8)
  - [2.2 Ubuntu Linux TLS Notes](#ATLS_about_osbased_ubuntu2004)
  - [2.3 Windows TLS Notes](#ATLS_about_osbased_windows)

Transport Layer Security (TLS) provides strong protection for communication between pairs of entities. It allows you to perform authentication, data integrity protection, and data encryption. It is the successor to the secure sockets layer (SSL).

InterSystems recommends using the latest available version of TLS compatible with InterSystems IRIS.

> [!NOTE]
> In InterSystems documentation, the terms SSL/TLS and SSL are equivalent to TLS.

A TLS connection uses a client/server model; two entities establish a TLS connection through a *TLS handshake*. When two entities complete the handshake, this means that:

- The client has authenticated the server.
- If the server requires client authentication, this has happened. (If the client and the server have both authenticated each other, this is known as mutual authentication.)
- The client and server have agreed upon session keys. (*Session keys* are the keys for use with a symmetric-key algorithm that allow the entities to protect data during subsequent communications.)
- Subsequent communication can be encrypted.
- The integrity of subsequent communication can be verified.

The *cipher suites* of the client and server specify how these activities occur as part of the handshake or are supported for a protected connection. Specifically, a peer’s cipher suites specify what features and algorithms it supports. The client proposes a set of possible ciphers for use; from among those proposed, the server selects one. (If there are no common ciphers between the client and server, the handshake fails.)

To perform the handshake, TLS typically uses public-key cryptography (though it can use other means, such as the DiffieHellman protocol). With public-key cryptography, each peer (either the client or the server) has a public key and a private key. The private key is a sensitive secret value and the public key is a widely published value; typically, the public key is encapsulated in a certificate, which also contains identifying information about the holder, such as a name, organization, location, issuer validity, and so on. For InterSystems IRIS, a TLS *configuration* (described in [About Configurations](GSA.md#GSA_config_tls)) specifies a named set of TLS-related values, including a certificate file, a private key file, and an optional set of cipher suites.

If successful, the handshake creates session keys that are used to protect subsequent communications.

While InterSystems IRIS and applications require various interactions with TLS, the end-user typically has no such direct interactions. For example, a browser uses TLS to establish a secure connection with a specified web site by requiring that the site (the server, in this case) authenticate itself to the browser (which occurs unbeknownst to the browser’s user) and the lock icon that appears in the browser is designed to indicate that TLS is protecting the connection.

<a id="ATLS_about_support"></a>

## 1 InterSystems IRIS Support for TLS

InterSystems IRIS supports TLS to secure several types of connections:

- From various client applications that interact with the [InterSystems IRIS superserver](ROARS.md#ROARS_tls_superserver) (including ODBC and JDBC).
- From Telnet clients that interact with the [Telnet server](ROARS.md#ROARS_tls_telnet).
- For use with [TCP connections](ROARS.md#ROARS_tls_directuse) where an InterSystems IRIS instance is the client or server (or an InterSystems IRIS instance is at each end).
- With the Enterprise Cache Protocol (ECP). For information on using TLS with ECP, see [Securing Application Server Connections to a Data Server with TLS](GSCALE.md#GSCALE_ecp_deploy_portal_ssltls).

As a server, InterSystems IRIS accepts connections and establishes the use of TLS; as a client, InterSystems IRIS is able to connect to servers that require the use of TLS. In all cases, InterSystems IRIS uses what is called a TLS *configuration*, which specifies the various characteristics of an InterSystems IRIS instance as part of an TLS connection. To learn more about how to configure TLS, see [Configuring TLS](GSA.md#GSA_config_tls).

<a id="ATLS_about_osbased"></a>

## 2 Which TLS Versions Does My Instance of InterSystems IRIS Support?

The versions of TLS that are available for an InterSystems IRIS instance depend on several factors:

1. The major version of the OpenSSL libraries available for the operating system (OS) version. These libraries determine the possible versions of the TLS protocol that the operating system supports.
2. Any further restrictions that the operating system vendor has placed on supported versions of the protocol, such as those on Ubuntu 20.04.
3. The minimum supported version of TLS for this version of InterSystems IRIS. For this release, it is TLS v1.0.

For containers, the supported versions of TLS depend on the operating system and version of the container host.

> [!IMPORTANT]
> Because the protocols vary by operating system version, two instances of the same version of InterSystems IRIS may not support the same versions of the TLS protocol. Note that TLSv1.2 is the only version of the protocol that is supported on all platforms.

| OS | Version | OpenSSL<br>Version | TLS Version | Notes |
| --- | --- | --- | --- | --- |
| AIX | 7.2 | 3.x | 1.0, 1.1, 1.2 | See AIX 7.2 TLS Notes below. |
| AIX | 7.3 | 3.0 | 1.2, 1.3 |  |
| Red Hat<br>Linux | 8 | 1.1.1 | 1.0, 1.1, 1.2,<br>1.3 | See Red Hat Linux 8 TLS Notes below. |
| Red Hat<br>Linux | 9 | 3.0 | 1.2, 1.3 |  |
| SUSE<br>Linux | All | 1.1.1 | 1.0, 1.1, 1.2,<br>1.3 |  |
| Ubuntu<br>Linux | 22.04 | 3.0 | 1.2, 1.3 | See Ubuntu Linux TLS Notes below. |
| Ubuntu<br>Linux | 24.04 | 3.0 | 1.2, 1.3 |  |
| Windows | All | 3.1.4 | 1.2, 1.3 | See Windows TLS Notes below. |

> [!NOTE]
> For information on versions of Oracle Linux, see the analogous version of Red Hat Linux.

<a id="ATLS_about_osbased_rh8"></a>

### 2.1 Red Hat Linux 8 TLS Notes

In [FIPS mode](ROARS.md#ROARS_encrypt_fips), Red Hat Linux 8 supports only TLSv1.2 and TLSv1.3.

<a id="ATLS_about_osbased_ubuntu2004"></a>

### 2.2 Ubuntu Linux TLS Notes

Ubuntu 22.04 and above support only TLSv1.2 and TLSv1.3 and prohibit the use of TLSv1.0 and TLSv1.1.

<a id="ATLS_about_osbased_windows"></a>

### 2.3 Windows TLS Notes

Windows does not use OpenSSL, so InterSystems ships the OpenSSL 3.1.4 libraries as part of the InterSystems IRIS distribution. Hence, there is support for TLSv1.2 through TLSv1.3.
