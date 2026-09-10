---
id: BXCI
title: Using the Callin API
product: IRISForHealth
version: 2026.2
release: Version 2026.2
doc_date: 2026-09-09
pages: 132
source_pdf: PDF/pdfs.zip!pdfs/pdfs/BXCI.pdf
source_url: "https://docs.intersystems.com/irisforhealth20262/csp/docbook/DocBook.UI.Page.cls?KEY=BXCI"
generated_by: pdf2md.py 1.0.0
---

# Using the Callin API

## Contents

- [About This Book](#BXCI_preface)
- [1 The Callin Interface](#1-the-callin-interface)
  - [1.1 Setup](#BXCI_callin_setup)
  - [1.2 The iris-callin.h Header File](#BXCI_callin_funcs)
  - [1.3 8-bit and Unicode String Handling](#BXCI_callin_strings)
    - [1.3.1 8-bit String Data Types](#BXCI_callin_asciidatatypes)
    - [1.3.2 2–byte Unicode Data Types](#BXCI_callin_unicodedatatypes)
    - [1.3.3 4–byte Unicode Data Types](#BXCI_callin_longunicodedatatypes)
    - [1.3.4 System-neutral Symbol Definitions](#BXCI_callin_systemneutral)
  - [1.4 Using InterSystems Security Functions](#BXCI_callin_security)
  - [1.5 Using Callin with Multithreading](#BXCI_callin_multithreading)
    - [1.5.1 Threads and UNIX® Signal Handling](#151-threads-and-unix-signal-handling)
  - [1.6 Callin Programming Tips](#BXCI_callin_tips)
    - [1.6.1 Tips for All Callin Programs](#BXCI_callin_tips_general)
    - [1.6.2 Tips for Windows](#BXCI_callin_tips_wintips)
    - [1.6.3 Tips for UNIX® and Linux](#163-tips-for-unix-and-linux)
- [2 Using the Callin Functions](#2-using-the-callin-functions)
  - [2.1 Process Control](#BXCI_using_process-control)
    - [2.1.1 Session Control](#BXCI_using_session-control)
    - [2.1.2 Running ObjectScript](#BXCI_using_running-objectscript)
  - [2.2 Functions and Routines](#BXCI_using_routines)
  - [2.3 Transactions and Locking](#BXCI_using_transactions)
    - [2.3.1 Transactions](#BXCI_using_transactions_commands)
    - [2.3.2 Locking](#BXCI_using_locking_commands)
  - [2.4 Managing Objects](#BXCI_using_objects)
    - [2.4.1 Orefs](#BXCI_using_orefs)
    - [2.4.2 Methods](#BXCI_using_methods)
    - [2.4.3 Properties](#BXCI_using_properties)
  - [2.5 Managing Globals](#GENSYM__8)
  - [2.6 Managing Strings](#BXCI_using_string-handling)
  - [2.7 Managing Other Datatypes](#BXCI_using_datatypes)
- [3 Callin Function Reference](#3-callin-function-reference)
  - [3.1 Alphabetical Function List](#BXCI_functions_list)
  - [3.2 IrisAbort](#BXCI_functions_iris-abort)
  - [3.3 IrisAcquireLock](#BXCI_functions_iris-acquire-lock)
  - [3.4 IrisBitFind](#BXCI_functions_iris-bit-find)
  - [3.5 IrisBitFindB](#BXCI_functions_iris-bit-find-b)
  - [3.6 IrisCallExecuteFunc](#BXCI_functions_iris-call-execute-func)
  - [3.7 IrisChangePasswordA](#BXCI_functions_iris-change-password-a)
  - [3.8 IrisChangePasswordH](#BXCI_functions_iris-change-password-h)
  - [3.9 IrisChangePasswordW](#BXCI_functions_iris-change-password-w)
  - [3.10 IrisCloseOref](#BXCI_functions_iris-close-oref)
  - [3.11 IrisContext](#BXCI_functions_iris-context)
  - [3.12 IrisConvert](#BXCI_functions_iris-convert)
  - [3.13 IrisCtrl](#BXCI_functions_iris-ctrl)
  - [3.14 IrisCvtExStrInA](#BXCI_functions_iris-cvt-exstr-in-a)
  - [3.15 IrisCvtExStrInW](#BXCI_functions_iris-cvt-exstr-in-w)
  - [3.16 IrisCvtExStrInH](#BXCI_functions_iris-cvt-exstr-in-h)
  - [3.17 IrisCvtExStrOutA](#BXCI_functions_iris-cvt-exstr-out-a)
  - [3.18 IrisCvtExStrOutW](#BXCI_functions_iris-cvt-exstr-out-w)
  - [3.19 IrisCvtExStrOutH](#BXCI_functions_iris-cvt-exstr-out-h)
  - [3.20 IrisCvtInA](#BXCI_functions_iris-cvt-in-a)
  - [3.21 IrisCvtInW](#BXCI_functions_iris-cvt-in-w)
  - [3.22 IrisCvtInH](#BXCI_functions_iris-cvt-in-h)
  - [3.23 IrisCvtOutA](#BXCI_functions_iris-cvt-out-a)
  - [3.24 IrisCvtOutW](#BXCI_functions_iris-cvt-out-w)
  - [3.25 IrisCvtOutH](#BXCI_functions_iris-cvt-out-h)
  - [3.26 IrisDoFun](#BXCI_functions_iris-do-fun)
  - [3.27 IrisDoRtn](#BXCI_functions_iris-do-rtn)
  - [3.28 IrisEnd](#BXCI_functions_iris-end)
  - [3.29 IrisEndAll](#BXCI_functions_iris-end-all)
  - [3.30 IrisErrorA](#BXCI_functions_iris-error-a)
  - [3.31 IrisErrorH](#BXCI_functions_iris-error-h)
  - [3.32 IrisErrorW](#BXCI_functions_iris-error-w)
  - [3.33 IrisErrxlateA](#BXCI_functions_iris-errxlate-a)
  - [3.34 IrisErrxlateH](#BXCI_functions_iris-errxlate-h)
  - [3.35 IrisErrxlateW](#BXCI_functions_iris-errxlate-w)
  - [3.36 IrisEvalA](#BXCI_functions_iris-eval-a)
  - [3.37 IrisEvalH](#BXCI_functions_iris-eval-h)
  - [3.38 IrisEvalW](#BXCI_functions_iris-eval-w)
  - [3.39 IrisExecuteA](#BXCI_functions_iris-execute-a)
  - [3.40 IrisExecuteH](#BXCI_functions_iris-execute-h)
  - [3.41 IrisExecuteW](#BXCI_functions_iris-execute-w)
  - [3.42 IrisExecuteArgs](#BXCI_functions_iris-execute-args)
  - [3.43 IrisExStrKill](#BXCI_functions_iris-exstr-kill)
  - [3.44 IrisExStrNew](#BXCI_functions_iris-exstr-new)
  - [3.45 IrisExStrNewW](#BXCI_functions_iris-exstr-new-w)
  - [3.46 IrisExStrNewH](#BXCI_functions_iris-exstr-new-h)
  - [3.47 IrisExtFun](#BXCI_functions_iris-ext-fun)
  - [3.48 IrisGetProperty](#BXCI_functions_iris-get-property)
  - [3.49 IrisGlobalData](#BXCI_functions_iris-global-data)
  - [3.50 IrisGlobalGet](#BXCI_functions_iris-global-get)
  - [3.51 IrisGlobalGetBinary](#BXCI_functions_iris-global-get-binary)
  - [3.52 IrisGlobalIncrement](#BXCI_functions_iris-global-increment)
  - [3.53 IrisGlobalKill](#BXCI_functions_iris-global-kill)
  - [3.54 IrisGlobalOrder](#BXCI_functions_iris-global-order)
  - [3.55 IrisGlobalQuery](#BXCI_functions_iris-global-query)
  - [3.56 IrisGlobalRelease](#BXCI_functions_iris-global-release)
  - [3.57 IrisGlobalSet](#BXCI_functions_iris-global-set)
  - [3.58 IrisIncrementCountOref](#BXCI_functions_iris-increment-count-oref)
  - [3.59 IrisInvokeClassMethod](#BXCI_functions_iris-invoke-class-method)
  - [3.60 IrisInvokeMethod](#BXCI_functions_iris-invoke-method)
  - [3.61 IrisOflush](#BXCI_functions_iris-oflush)
  - [3.62 IrisPop](#BXCI_functions_iris-pop)
  - [3.63 IrisPopCvtW](#BXCI_functions_iris-pop-cvt-w)
  - [3.64 IrisPopCvtH](#BXCI_functions_iris-pop-cvt-h)
  - [3.65 IrisPopDbl](#BXCI_functions_iris-pop-dbl)
  - [3.66 IrisPopExStr](#BXCI_functions_iris-pop-exstr)
  - [3.67 IrisPopExStrW](#BXCI_functions_iris-pop-exstr-w)
  - [3.68 IrisPopExStrH](#BXCI_functions_iris-pop-exstr-h)
  - [3.69 IrisPopExStrCvtW](#BXCI_functions_iris-pop-exstr-cvt-w)
  - [3.70 IrisPopExStrCvtH](#BXCI_functions_iris-pop-exstr-cvt-h)
  - [3.71 IrisPopInt](#BXCI_functions_iris-pop-int)
  - [3.72 IrisPopInt64](#BXCI_functions_iris-pop-int64)
  - [3.73 IrisPopList](#BXCI_functions_iris-pop-list)
  - [3.74 IrisPopOref](#BXCI_functions_iris-pop-oref)
  - [3.75 IrisPopPtr](#BXCI_functions_iris-pop-ptr)
  - [3.76 IrisPopStr](#BXCI_functions_iris-pop-str)
  - [3.77 IrisPopStrW](#BXCI_functions_iris-pop-str-w)
  - [3.78 IrisPopStrH](#BXCI_functions_iris-pop-str-h)
  - [3.79 IrisPromptA](#BXCI_functions_iris-prompt-a)
  - [3.80 IrisPromptH](#BXCI_functions_iris-prompt-h)
  - [3.81 IrisPromptW](#BXCI_functions_iris-prompt-w)
  - [3.82 IrisPushClassMethod](#BXCI_functions_iris-push-class-method)
  - [3.83 IrisPushClassMethodH](#BXCI_functions_iris-push-class-method-h)
  - [3.84 IrisPushClassMethodW](#BXCI_functions_iris-push-class-method-w)
  - [3.85 IrisPushCvtW](#BXCI_functions_iris-push-cvt-w)
  - [3.86 IrisPushCvtH](#BXCI_functions_iris-push-cvt-h)
  - [3.87 IrisPushDbl](#BXCI_functions_iris-push-dbl)
  - [3.88 IrisPushExecuteFuncA](#BXCI_functions_iris-push-execute-func-a)
  - [3.89 IrisPushExecuteFuncW](#BXCI_functions_iris-push-execute-func-w)
  - [3.90 IrisPushExecuteFuncH](#BXCI_functions_iris-push-execute-func-h)
  - [3.91 IrisPushExStr](#BXCI_functions_iris-push-exstr)
  - [3.92 IrisPushExStrW](#BXCI_functions_iris-push-exstr-w)
  - [3.93 IrisPushExStrH](#BXCI_functions_iris-push-exstr-h)
  - [3.94 IrisPushExStrCvtW](#BXCI_functions_iris-push-exstr-cvt-w)
  - [3.95 IrisPushExStrCvtH](#BXCI_functions_iris-push-exstr-cvt-h)
  - [3.96 IrisPushFunc](#BXCI_functions_iris-push-func)
  - [3.97 IrisPushFuncH](#BXCI_functions_iris-push-func-h)
  - [3.98 IrisPushFuncW](#BXCI_functions_iris-push-func-w)
  - [3.99 IrisPushFuncX](#BXCI_functions_iris-push-func-x)
  - [3.100 IrisPushFuncXH](#BXCI_functions_iris-push-func-x-h)
  - [3.101 IrisPushFuncXW](#BXCI_functions_iris-push-func-x-w)
  - [3.102 IrisPushGlobal](#BXCI_functions_iris-push-global)
  - [3.103 IrisPushGlobalH](#BXCI_functions_iris-push-global-h)
  - [3.104 IrisPushGlobalW](#BXCI_functions_iris-push-global-w)
  - [3.105 IrisPushGlobalX](#BXCI_functions_iris-push-global-x)
  - [3.106 IrisPushGlobalXH](#BXCI_functions_iris-push-global-x-h)
  - [3.107 IrisPushGlobalXW](#BXCI_functions_iris-push-global-x-w)
  - [3.108 IrisPushIEEEDbl](#BXCI_functions_iris-push-ieee-dbl)
  - [3.109 IrisPushInt](#BXCI_functions_iris-push-int)
  - [3.110 IrisPushInt64](#BXCI_functions_iris-push-int64)
  - [3.111 IrisPushList](#BXCI_functions_iris-push-list)
  - [3.112 IrisPushLock](#BXCI_functions_iris-push-lock)
  - [3.113 IrisPushLockH](#BXCI_functions_iris-push-lock-h)
  - [3.114 IrisPushLockW](#BXCI_functions_iris-push-lock-w)
  - [3.115 IrisPushLockX](#BXCI_functions_iris-push-lock-x)
  - [3.116 IrisPushLockXH](#BXCI_functions_iris-push-lock-x-h)
  - [3.117 IrisPushLockXW](#BXCI_functions_iris-push-lock-x-w)
  - [3.118 IrisPushMethod](#BXCI_functions_iris-push-method)
  - [3.119 IrisPushMethodH](#BXCI_functions_iris-push-method-h)
  - [3.120 IrisPushMethodW](#BXCI_functions_iris-push-method-w)
  - [3.121 IrisPushOref](#BXCI_functions_iris-push-oref)
  - [3.122 IrisPushProperty](#BXCI_functions_iris-push-property)
  - [3.123 IrisPushPropertyH](#BXCI_functions_iris-push-property-h)
  - [3.124 IrisPushPropertyW](#BXCI_functions_iris-push-property-w)
  - [3.125 IrisPushPtr](#BXCI_functions_iris-push-ptr)
  - [3.126 IrisPushRtn](#BXCI_functions_iris-push-rtn)
  - [3.127 IrisPushRtnH](#BXCI_functions_iris-push-rtn-h)
  - [3.128 IrisPushRtnW](#BXCI_functions_iris-push-rtn-w)
  - [3.129 IrisPushRtnX](#BXCI_functions_iris-push-rtn-x)
  - [3.130 IrisPushRtnXH](#BXCI_functions_iris-push-rtn-x-h)
  - [3.131 IrisPushRtnXW](#BXCI_functions_iris-push-rtn-x-w)
  - [3.132 IrisPushStr](#BXCI_functions_iris-push-str)
  - [3.133 IrisPushStrW](#BXCI_functions_iris-push-str-w)
  - [3.134 IrisPushStrH](#BXCI_functions_iris-push-str-h)
  - [3.135 IrisPushUndef](#BXCI_functions_iris-push-undef)
  - [3.136 IrisReleaseAllLocks](#BXCI_functions_iris-release-all-locks)
  - [3.137 IrisReleaseLock](#BXCI_functions_iris-release-lock)
  - [3.138 IrisSecureStartA](#BXCI_functions_iris-secure-start-a)
  - [3.139 IrisSecureStartH](#BXCI_functions_iris-secure-start-h)
  - [3.140 IrisSecureStartW](#BXCI_functions_iris-secure-start-w)
  - [3.141 IrisSetDir](#BXCI_functions_iris-set-dir)
  - [3.142 IrisSetProperty](#BXCI_functions_iris-set-property)
  - [3.143 IrisSignal](#BXCI_functions_iris-signal)
  - [3.144 IrisSPCReceive](#BXCI_functions_iris-spc-receive)
  - [3.145 IrisSPCSend](#BXCI_functions_iris-spc-send)
  - [3.146 IrisStartA](#BXCI_functions_iris-start-a)
  - [3.147 IrisStartH](#BXCI_functions_iris-start-h)
  - [3.148 IrisStartW](#BXCI_functions_iris-start-w)
  - [3.149 IrisTCommit](#BXCI_functions_iris-tcommit)
  - [3.150 IrisTLevel](#BXCI_functions_iris-tlevel)
  - [3.151 IrisTRollback](#BXCI_functions_iris-trollback)
  - [3.152 IrisTStart](#BXCI_functions_iris-tstart)
  - [3.153 IrisType](#BXCI_functions_iris-type)
  - [3.154 IrisUnPop](#BXCI_functions_iris-un-pop)

<a id="BXCI_preface"></a>

## About This Book

This book describes how to use the InterSystems Callin API, which offers an interface that you can use from within C or C++ programs to execute InterSystems IRIS® commands and evaluate ObjectScript expressions.

In order to use this book, you should be reasonably familiar with your operating system, and have significant experience with C, C++, or another language that can use the C/C++ calling standard for your operating system.

This book is organized as follows:

- The chapter “[The Callin Interface](#BXCI_callin)” describes the Callin interface, which you can use from within C programs to execute InterSystems IRIS commands and evaluate ObjectScript expressions.
- The chapter “[Using the Callin Functions](#BXCI_using)” provides a quick summary of the Callin functions (with links to the full description of each function) categorized according to the tasks they perform.
- The chapter “[Callin Function Reference](#BXCI_functions)” contains detailed descriptions of all InterSystems Callin functions, arranged in alphabetical order.

The Callin functions provide a very low-level programming interface. In many cases, you will be able to accomplish your objectives much more easily by using one of the standard InterSystems IRIS connectivity options. For details, see the following sources:

- “[InterSystems Java Connectivity Options](BJAVA.md#BJAVA_intro)” in [*Using Java with InterSystems Software*](BJAVA.md)
- [*Using the InterSystems Managed Provider for .NET*](BNET.md)

The InterSystems Callout Gateway is a programming interface that allows you to create a shared library with functions that can be invoked from InterSystems IRIS. Callout code is usually written in C or C++, but can be written in any language that supports C/C++ calling conventions.

- [*Using the Callout Gateway*](BGCL.md)

<a id="BXCI_callin"></a>

## 1 The Callin Interface

InterSystems IRIS® offers a Callin interface you can use from within C programs to execute InterSystems IRIS commands and evaluate ObjectScript expressions.

The Callin interface permits a wide variety of applications. For example, you can use it to make ObjectScript available from an integrated menu or GUI. If you gather information from an external device, such as an Automatic Teller Machine or piece of laboratory equipment, the Callin interface lets you store this data in an InterSystems IRIS database. Although InterSystems IRIS currently supports only C and C++ programs, any language that uses the calling standard for that platform can invoke the Callin functions.

See [Using the Callin Functions](#BXCI_using) for a quick review of Callin functions. For detailed reference material on each Callin function, see the [Callin Function Reference](#BXCI_functions).

<a id="BXCI_callin_setup"></a>

### 1.1 Setup

The Callin development environment should include the following options:

- *The* `Development` *installation package*

  Your system should include the components installed by the `Development` installation option. Existing instances of InterSystems IRIS can be updated by running the installer again:

  - In Windows, select the `Setup Type: Development` option during installation.
  - In UNIX® and related operating systems, select the `1) Development - Install InterSystems IRIS`

    `server and all language bindings` option during installation (see “Standard InterSystems IRIS Installation Procedure” in the UNIX® and Linux section of the *Installation Guide*).

- *The* `%Service_CallIn` *service*

  If InterSystems IRIS has been installed with security option 2 (normal), open the Management Portal and go to `System` `Administration > Security > Services`, select `%Service_CallIn`, and make sure the `Service Enabled` box is checked.

  If you installed InterSystems IRIS with security option 1 (minimal) it should already be checked.

<a id="BXCI_callin_funcs"></a>

### 1.2 The iris-callin.h Header File

The `iris-callin.h` header file defines prototypes for these functions, which allows your C compiler to test for valid parameter data types when you call these functions within your program. You can add this file to the list of #include statements in your C program:

```
#include "iris-callin.h"
```

The `iris-callin.h` file also contains definitions of parameter values you use in your calls, and includes various `#define`s that may be of use. These include operating-system–specific values, error codes, and values that determine how InterSystems IRIS behaves.

You can translate the distributed header file, `iris-callin.h`. However, `iris-callin.h` is subject to change and you must track any changes if you create a translated version of this file. InterSystems Worldwide Support Center does not handle calls about unsupported languages.

**Return values and error codes**

Most Callin functions return values of type `int`, where the return value does not exceed the capacity of a 16-bit integer. Returned values can be `IRIS_SUCCESS`, an InterSystems IRIS error, or a Callin interface error.

There are two types of errors:

- InterSystems IRIS errors — The return value of an InterSystems IRIS error is a positive integer.
- Interface errors — The return value of an interface error is 0 or a negative integer.

`iris-callin.h` defines symbols for all system and interface errors, including `IRIS_SUCCESS` (`0`) and `IRIS_FAILURE` (`-1`). You can translate InterSystems IRIS errors (positive integers) by making a call to the Callin function **IrisErrxlate**.

<a id="BXCI_callin_strings"></a>

### 1.3 8-bit and Unicode String Handling

InterSystems Callin functions that operate on strings have both 8-bit and Unicode versions. These functions use a suffix character to indicate the type of string that they handle:

- Names with an “A” suffix or no suffix at all (for example,[**IrisEvalA**](#BXCI_functions_iris-eval-a) or [**IrisPopExStr**](#BXCI_functions_iris-pop-exstr)) are versions for 8-bit character strings.
- Names with a “W” suffix (for example,[**IrisEvalW**](#BXCI_functions_iris-eval-w) or [**IrisPopExStrW**](#BXCI_functions_iris-pop-exstr-w)) are versions for Unicode character strings on platforms that use 2–byte Unicode characters.
- Names with an “H” suffix (for example,[**IrisEvalH**](#BXCI_functions_iris-eval-h) or [**IrisPopExStrH**](#BXCI_functions_iris-pop-exstr-h)) are versions for Unicode character strings on platforms that use 4–byte Unicode characters.

For best performance, use the kind of string native to your installed version of InterSystems IRIS.

<a id="BXCI_callin_asciidatatypes"></a>

#### 1.3.1 8-bit String Data Types

InterSystems IRIS supports the following data types that use local 8-bit string encoding:

- `IRIS_ASTR` — counted string of 8-bit characters
- `IRIS_ASTRP` — Pointer to an 8-bit counted string

The type definition for these is:

```
#define IRIS_MAXSTRLEN 32767
typedef struct {
   unsigned short  len;
   Callin_char_t   str[IRIS_MAXSTRLEN];
} IRIS_ASTR, *IRIS_ASTRP;
```

The `IRIS_ASTR` and `IRIS_ASTRP` structures contain two elements:

- `len` — An integer. When used as input, this element specifies the actual length of the string whose value is supplied in the `str` element. When used as output, this element specifies the maximum allowable length for the `str` element; upon return, this is replaced by the actual length of `str`.
- `str` — A input or output string.

`IRIS_MAXSTRLEN` is the maximum length of a string that is accepted or returned. A parameter string need not be of length `IRIS_MAXSTRLEN` nor does that much space have to be allocated in the program.

<a id="BXCI_callin_unicodedatatypes"></a>

#### 1.3.2 2–byte Unicode Data Types

InterSystems IRIS supports the following Unicode-related data types on platforms that use 2–byte Unicode characters:

- `IRISWSTR` — Unicode counted string
- `IRISWSTRP` — Pointer to Unicode counted string

The type definition for these is:

```
typedef struct {
   unsigned short len;
   unsigned short str[IRIS_MAXSTRLEN];
} IRISWSTR, *IRISWSTRP;
```

The `IRISWSTR` and `IRISWSTRP` structures contain two elements:

- `len` — An integer. When used as input, this element specifies the actual length of the string whose value is supplied in the `str` element. When used as output, this element specifies the maximum allowable length for the `str` element; upon return, this is replaced by the actual length of `str`.
- `str` — A input or output string.

`IRIS_MAXSTRLEN` is the maximum length of a string that is accepted or returned. A parameter string need not be of length `IRIS_MAXSTRLEN` nor does that much space have to be allocated in the program.

On Unicode-enabled versions of InterSystems IRIS, there is also the data type `IRIS_WSTRING`, which represents the native string type on 2–byte platforms. **IrisType** returns this type. Also, **IrisConvert** can specify `IRIS_WSTRING` as the data type for the return value; if this type is requested, the result is passed back as a counted Unicode string in a `IRISWSTR` buffer.

<a id="BXCI_callin_longunicodedatatypes"></a>

#### 1.3.3 4–byte Unicode Data Types

InterSystems IRIS supports the following Unicode-related data types on platforms that use 4–byte Unicode characters:

- `IRISHSTR` — Extended Unicode counted string
- `IRISHSTRP` — Pointer to Extended Unicode counted string

The type definition for these is:

```
typedef struct {
   unsigned int len;
   wchar_t str[IRIS_MAXSTRLEN];
} IRISHSTR, *IRISHSTRP;
```

The `IRISHSTR` and `IRISHSTRP` structures contain two elements:

- `len` — An integer. When used as input, this element specifies the actual length of the string whose value is supplied in the `str` element. When used as output, this element specifies the maximum allowable length for the `str` element; upon return, this is replaced by the actual length of `str`.
- `str` — A input or output string.

`IRIS_MAXSTRLEN` is the maximum length of a string that is accepted or returned. A parameter string need not be of length `IRIS_MAXSTRLEN` nor does that much space have to be allocated in the program.

On Unicode-enabled versions of InterSystems IRIS, there is also the data type `IRIS_HSTRING`, which represents the native string type on 4–byte platforms. **IrisType** returns this type. Also, **IrisConvert** can specify `IRIS_HSTRING` as the data type for the return value; if this type is requested, the result is passed back as a counted Unicode string in a `IRISHSTR` buffer.

Because Unicode-enabled InterSystems IRIS uses only 2-byte characters, these strings are converted to UTF-16 when coming into InterSystems IRIS and from UTF-16 to 4-byte Unicode when going out from InterSystems IRIS. The $W family of functions (for example, $WASCII() and $WCHAR()) can be used in InterSystems IRIS code to work with these strings.

<a id="BXCI_callin_systemneutral"></a>

#### 1.3.4 System-neutral Symbol Definitions

The allowed inputs and outputs of some functions vary depending on whether they are running on an 8-bit system or a Unicode system. For many of the “A” (ASCII) functions, the arguments are defined as accepting a `IRISSTR`, `IRIS_STR`, `IRISSTRP`, or `IRIS_STRP` type. These symbol definitions (without the “A” , “W”, or “H”) can conditionally be associated with either the 8-bit or Unicode names, depending on whether the symbols `IRIS_UNICODE` and `IRIS_WCHART` are defined at compile time. This way, you can write source code with neutral symbols that works with either local 8-bit or Unicode encodings.

The following excerpt from `iris-callin.h` illustrates the concept:

```
#if defined(IRIS_UNICODE) /* Unicode character strings */
#define   IRISSTR      IRISWSTR
#define   IRIS_STR     IRISWSTR
#define   IRISSTRP     IRISWSTRP
#define   IRIS_STRP    IRISWSTRP
#define   IRIS_STRING  IRIS_WSTRING
#elif defined(IRIS_WCHART)  /* wchar_t character strings */
#define   IRISSTR      IRISHSTR
#define   IRIS_STR     IRISHSTR
#define   IRISSTRP     IRISHSTRP
#define   IRIS_STRP    IRISHSTRP
#define   IRIS_STRING  IRIS_HSTRING
#else                  /* 8-bit character strings */
#define   IRISSTR      IRIS_ASTR
#define   IRIS_STR     IRIS_ASTR
#define   IRISSTRP     IRIS_ASTRP
#define   IRIS_STRP    IRIS_ASTRP
#define   IRIS_STRING  IRIS_ASTRING
#endif
```

<a id="BXCI_callin_security"></a>

### 1.4 Using InterSystems Security Functions

Two functions are provided for working with InterSystems IRIS passwords:

- [**IrisSecureStart**](#BXCI_functions_iris-secure-start-a) — Similar to [**IrisStart**](#BXCI_functions_iris-start-a), but with additional parameters for password authentication. The **IrisStart** function is now deprecated. If used, it will behave as if **IrisSecureStart** has been called with NULL for Username, Password, and ExeName. You cannot use **IrisStart** if you need to use some form of password authentication.
- [**IrisChangePassword**](#BXCI_functions_iris-change-password-a) — This function will change the user's password if they are using InterSystems authentication (it is not valid for LDAP/DELEGATED/Kerberos etc.). It must be called before a Callin session is initialized.

There are **IrisSecureStart** and **IrisChangePassword** functions for ASCII "A", Unicode "W", and Unicode "H" installs. The new functions either narrow, widen or "use as is" the passed in parameters, store them in the new Callin data area, then eventually call the **IrisStart** entry point.

**IrisStart** and **IrisSecureStart** *pin* and *pout* parameters can be passed as NULL, which indicates that the platform's default input and output device should be used.

<a id="BXCI_callin_multithreading"></a>

### 1.5 Using Callin with Multithreading

InterSystems IRIS has been enhanced so that Callin can be used by threaded programs running under some versions of Windows and UNIX® (see “Other Supported Features” in the *InterSystems Supported Platforms* document for this release for a list). A threaded application must link against `libirisdbt.so` or `irisdbt.lib`.

A program can spawn multiple threads (pthreads in a UNIX® environment) and each thread can establish a separate connection to InterSystems IRIS by calling **IrisSecureStart**. Threads may not share a single connection to InterSystems IRIS; each thread which wants to use InterSystems IRIS must call **IrisSecureStart**. If a thread attempts to use a Callin function and it has not called **IrisSecureStart**, a `IRIS_NOCON` error is returned.

If **IrisSecureStart** is being used to specify credentials as part of the login, each thread must call **IrisSecureStart** and provide the correct username/password for the connection, since credentials are not shared between the threads. There is a performance penalty within InterSystems IRIS using threads because of the extra code the C compiler has to generate to access thread local storage (which uses direct memory references in non-threaded builds).

<a id="BXCI_callin_multithreading_signals"></a>

**® Signal Handling**

#### 1.5.1 Threads and UNIX® Signal Handling

On UNIX®, InterSystems IRIS uses a number of signals. If your application uses the same signals, you should be aware of how InterSystems IRIS deals with them. All signals have a default action specified by the OS. Applications may choose to leave the default action, or can choose to handle or ignore the signal. If the signal is handled, the application may further select which threads will block the signal and which threads will receive the signal. Some signals cannot be blocked, ignored, or handled. Since the default action for many signals is to halt the process, leaving the default action in place is not an option. The following signals cannot be caught or ignored, and terminate the process:

| SIGNAL | DISPOSITION |
| --- | --- |
| SIGKILL | terminate process immediately |
| SIGSTOP | stop process for later resumption |

The actions that an application establishes for each signal are process-wide. Whether or not the signal can be delivered to each thread is thread-specific. Each thread may specify how it will deal with signals, independently of other threads. One thread may block all signals, while another thread may allow all signals to be sent to that thread. What happens when a signal is sent to the thread depends on the process-wide handling established for that signal.

**1.5.1.1 Signal Processing**

InterSystems IRIS integrates with application signal handling by saving application handlers and signal masks, then restoring them at the appropriate time. Signals are processed in the following ways:

**Generated signals**

InterSystems IRIS installs its own signal handler for all generated signals. It saves the current (application) signal handler. If the thread catches a generated signal, the signal handler disconnects the thread from InterSystems IRIS, calls the applications signal handling function (if any), then does `pthread_exit`.

Since signal handlers are process-wide, threads not connected to InterSystems IRIS will also go into the signal handler. If InterSystems IRIS detects that the thread is not connected, it calls the application handler and then does `pthread_exit`.

**Synchronous Signals**

InterSystems IRIS establishes signal handlers for all synchronous signals, and unblocks these signals for each thread when the thread connects to InterSystems IRIS (see “[Synchronous Signals](#BXCI_callin_multithreading_signals_sync)” for details).

**Asynchronous Signals**

InterSystems IRIS handles all asynchronous signals that would terminate the process (see “[Asynchronous Signals](#BXCI_callin_multithreading_signals_async)” for details).

**Save/Restore Handlers**

The system saves the signal state when the first thread connects to it. When the last thread disconnects, InterSystems IRIS restores the signal state for every signal that it has handled.

**Save/Restore Thread Signal Mask**

The thread signal mask is saved on connect, and restored when the thread disconnects.

<a id="BXCI_callin_multithreading_signals_sync"></a>

**1.5.1.2 Synchronous Signals**

Synchronous signals are generated by the application itself (for example, `SIGSEGV`). InterSystems IRIS establishes signal handlers for all synchronous signals, and unblocks these signals for each thread when it connects to InterSystems IRIS.

Synchronous signals are caught by the thread that generated the signal. If the application has not specified a handler for a signal it has generated (for example, `SIGSEGV`), or if the thread has blocked the signal, then the OS will halt the entire process. If the thread enters the signal handler, that thread may exit cleanly (via `pthread_exit`) with no impact to any other thread. If a thread attempts to return from the handler, the OS will halt the entire process. The following signals cause thread termination:

| SIGNAL | DISPOSITION |
| --- | --- |
| SIGABRT | process abort signal |
| SIGBUS | bus error |
| SIGEMT | EMT instruction |
| SIGFPE | floating point exception |
| SIGILL | illegal instruction |
| SIGSEGV | access violation |
| SIGSYS | bad argument to system call |
| SIGTRAP | trace trap |
| SIGXCPU | CPU time limit exceeded (setrlimit) |

<a id="BXCI_callin_multithreading_signals_async"></a>

**1.5.1.3 Asynchronous signals**

Asynchronous signals are generated outside the application (for example, `SIGALRM`, `SIGINT`, and `SIGTERM`). InterSystems IRIS handles all asynchronous signals that would terminate the process.

Asynchronous signals may be caught by any thread that has not blocked the signal. The system chooses which thread to use. Any signal whose default action is to cause the process to exit must be handled, with at least one thread eligible to receive it, or else it must be specifically ignored.

The application must establish a signal handler for those signals it wants to handle, and must start a thread that does not block those signals. That thread will then be the only one eligible to receive the signal and handle it. Both the handler and the eligible thread must exist before the application makes its first call to **IrisStart**. On the first call to **IrisStart**, the following actions are performed for all asynchronous signals that would terminate the process:

- InterSystems IRIS looks for a handler for these signals. If a handler is found, InterSystems IRIS leaves it in place. Otherwise, it sets the signal to `SIG_IGN` (ignore the signal).
- InterSystems IRIS blocks all of these signals for connected threads, whether or not a signal has a handler. Thus, if there is a handler, only a thread that is not connected to InterSystems IRIS can catch the signal.

The following signals are affected by this process:

| SIGNAL | DISPOSITION |
| --- | --- |
| SIGALRM | timer |
| SIGCHLD | blocked by threads |
| SIGDANGER | ignore if unhandled |
| SIGHUP | ignore if unhandled |
| SIGINT | ignore if unhandled |
| SIGPIPE | ignore if unhandled |
| SIGQUIT | ignore if unhandled |
| SIGTERM | If SIGTERM is unhandled, InterSystems IRIS will handle it. On receipt of a SIGTERM signal,<br>the InterSystems IRIS handler will disconnect all threads and no new connections will be<br>permitted. Handlers for SIGTERM are not stacked. |
| SIGUSR1 | inter-process communication |
| SIGUSR2 | inter-process communication |
| SIGVTALRM | virtual timer |
| SIGXFSZ | InterSystems IRIS asynchronous thread rundown |

<a id="BXCI_callin_tips"></a>

### 1.6 Callin Programming Tips

Topics in this section include:

- [Tips for All Callin Programs](#BXCI_callin_tips_general)
- [Tips for Windows](#BXCI_callin_tips_wintips)
- [Tips for UNIX and Linux](#BXCI_callin_tips_unixtips)

<a id="BXCI_callin_tips_general"></a>

#### 1.6.1 Tips for All Callin Programs

Your external program must follow certain rules to avoid corrupting InterSystems IRIS data structures, which can cause a system hang.

- *Limits on the number of open files*

  Your program must ensure that it does not open so many files that it prevents InterSystems IRIS from opening the number of databases or other files it expects to be able to. Normally, InterSystems IRIS looks up the user's open file quota and reserves a certain number of files for opening databases, allocating the rest for the **Open** command. Depending on the quota, InterSystems IRIS expects to have between 6 and 30 InterSystems IRIS database files open simultaneously, and from 0 to 36 files open with the **Open** command.

- *Maximum Directory Length for Callin Applications*

  The directory containing any Callin application must have a full path that uses fewer than 232 characters. For example, if an application is in the `C:\IrisApps\Accounting\AccountsPayable\` directory, this has 40 characters in it and is therefore valid.

- *Call IrisEnd after IrisStart before halting*

  If your connection was established by a call to **IrisStart**, then you must call **IrisEnd** when you are done with the connection. You can make as many Callin function calls in between as you wish.

  You must call **IrisEnd** even if the connection was broken. The connection can be broken by a call to **IrisAbort** with the **RESJOB** parameter.

  **IrisEnd** performs cleanup operations which are necessary to prepare for another call to **IrisStart**. Calling **IrisStart** again without calling **IrisEnd** (assuming a broken connection) will return the code IRIS_CONBROKEN.

- *Wait until ObjectScript is done before exiting*

  If you are going to exit your program, you must be certain ObjectScript has completed any outstanding request. Use the Callin function **IrisContext** to determine whether you are within ObjectScript. This call is particularly important in exit handlers and **Ctrl-C** or **Ctrl-Y** handlers. If **IrisContext** returns a non-zero value, you can invoke **IrisAbort**.

- *Maintaining Margins in Callin Sessions* While you can set the margin within a Callin session, the margin setting is only maintained for the rest of the current command line. If a program (as with direct mode) includes the line:

  ```
  :Use 0:10 Write x
  ```

  the margin of 10 is established for the duration of the command line.

  Certain calls affect the command line and therefore its margin. These are the calls are annotated as "calls into InterSystems IRIS" in the function descriptions.

- *Avoid signal handling when using IrisStart()*

  **IrisStart** sets handlers for various signals, which may conflict with signal handlers set by the calling application.

<a id="BXCI_callin_tips_wintips"></a>

#### 1.6.2 Tips for Windows

These tips apply only to Windows.

- *Limitations on building Callin applications using the iris shared library (irisdb.dll)*

  When Callin applications are built using the shared library `irisdb.dll`, users who have large global buffer pools may see the Callin fail to initialize (in IrisStart) with an error:

  `<InterSystems IRIS Startup Error: Mapping shared memory (203)>`

  The explanation for this lies in the behavior of system DLLs loading in Windows. Applications coded in the Win 32 API or with the Microsoft Foundation Classes (the chief libraries that support Microsoft Visual C++ development) need to have the OS load the DLLs for that Windows code as soon as they initialize. These DLLs get loaded from the top of virtual storage (higher addresses), reducing the amount of space left for the heap. On most systems, there are also a number of other DLLs (for example, DLLs supporting the display graphics) that load automatically with each Windows process at locations well above the bottom of the virtual storage. These DLLs have a tendency to request a specific address space, most commonly 0X10000000 (256MB), chopping off a few hundred megabytes of contiguous memory at the bottom of virtual memory. The result may be that there is insufficient virtual memory space in the Callin executable in which to map the InterSystems IRIS shared memory segment.

<a id="BXCI_callin_tips_unixtips"></a>

**® and Linux**

#### 1.6.3 Tips for UNIX® and Linux

These tips apply only to UNIX® and Linux.

- *Do not disable interrupt delivery on UNIX®*

  UNIX® uses interrupts. Do not prevent delivery of interrupts.

- *Avoid using reserved signals*

  On UNIX®, InterSystems IRIS uses a number of signals. If possible, application programs linked with InterSystems IRIS should avoid using the following reserved signals:

  SIGABRT SIGDANGER SIGILL SIGQUIT SIGTERM SIGVTALRM

  SIGALRM SIGEMT SIGINT SIGSTOP SIGTRAP SIGXCPU

  SIGBUS SIGFPE SIGKILL SIGSEGV SIGUSR1 SIGXFSZ

  SIGCHLD SIGHUP SIGPIPE SIGSYS SIGUSR2

  If your application uses these signals, you should be aware of how InterSystems IRIS deals with them. See [Threads and UNIX Signal Handling](#BXCI_callin_multithreading_signals) for details.

**®**

**1.6.3.1 Setting Permissions for Callin Executables on UNIX**

InterSystems IRIS executables, files, and resources such as shared memory and operating system messages, are owned by a user selected at installation time (the installation owner) and a group with a default name of `irisusr` (you can choose a different name at installation time). These files and resources are only accessible to processes that either have this user ID or belong to this group. Otherwise, attempting to connect to InterSystems IRIS results in protection errors from the operating system (usually specifying that access is denied); this occurs prior to establishing any connection with InterSystems IRIS.

A Callin program can only run if its effective group ID is `irisusr`. To meet this condition, one of the following must be true:

- The program is run by a user in the `irisusr` group (or an alternate run-as group if it was changed from `irisusr` to something else).
- The program sets its effective user or group by manipulating its uid or gid file permissions (using the UNIX® **chgrp**

  and **chmod** commands).

<a id="BXCI_using"></a>

## 2 Using the Callin Functions

This section provides a quick summary of the Callin functions, with links to the full description of each function. The following categories are discussed:

- [Process Control](#BXCI_using_process-control)

  These functions start and stop a Callin session, and control various settings associated with the session.

- [Functions and Routines](#BXCI_using_routines)

  These functions execute function or routine calls. Stack functions are provided for pushing function or routine references.

- [Transactions and Locking](#BXCI_using_transactions)

  These functions execute the standard InterSystems IRIS® transaction commands (TSTART, TCOMMIT, and TROLLBACK) and the LOCK command.

- [Managing Objects](#BXCI_using_objects)

  These functions manipulate the Oref counter, perform method calls, and get or set property values. Stack functions are also included for Orefs, method references, and property names.

- [Managing Globals](#BXCI_using_globals)

  These functions call into InterSystems IRIS to manipulate globals. Functions are provided to push globals onto the argument stack.

- [Managing Strings](#BXCI_using_string-handling)

  These functions translate strings from one form to another, and push or pop string arguments.

- [Managing Simple Datatypes](#BXCI_using_datatypes)

  These stack functions are used to push and pop arguments that have `int`, `double`, `$list`, or `pointer` values.

The following sections discuss the individual functions in more detail.

<a id="BXCI_using_process-control"></a>

### 2.1 Process Control

These functions start and stop a Callin session, control various settings associated with the session, and provide a high-level interface for executing ObjectScript commands and expressions.

<a id="BXCI_using_session-control"></a>

#### 2.1.1 Session Control

These functions start and stop a Callin session, and control various settings associated with the session.

<a id="GENSYM__1"></a>

**Table 2–1: Session control functions**

| IrisAbort | Tells InterSystems IRIS to terminate the current request. |
| --- | --- |
| IrisChangePasswordA[W][H] | Changes the user's password if InterSystems authentication is used. Must<br>be called before a Callin session is initialized. |
| IrisContext | Returns an integer indicating whether you are in a $ZF callback session,<br>in the InterSystems IRIS side of a Callin call, or in the user program side. |
| IrisCtrl | Determines whether or not InterSystems IRIS ignores CTRL-C. |
| IrisEnd | Terminates an InterSystems IRIS session and, if necessary, cleans up a<br>broken connection. (Calls into InterSystems IRIS). |
| IrisEndAll | Disconnects all Callin threads and waits until they terminate. |
| IrisOflush | Flushes any pending output. |
| IrisPromptA[W][H] | Returns a string that would be the Terminal. |
| IrisSetDir | Dynamically sets the name of the manager's directory (IrisSys\Mgr) at<br>runtime. On Windows, the shared library version of InterSystems IRIS<br>requires this function. |
| IrisSignal | Reports a signal detected by the user program to InterSystems IRIS for<br>handling. |
| IrisSecureStartA[W][H] | Initiates an InterSystems IRIS process. |
| IrisStartA[W][H] | (Deprecated. Use IrisSecureStart instead) Initiates an InterSystems IRIS<br>process. |

<a id="BXCI_using_running-objectscript"></a><a id="GENSYM__2"></a>

#### 2.1.2 Running ObjectScript

These functions provide a high-level interface for executing ObjectScript commands and expressions.

**Table 2–2: ObjectScript command functions**

| IrisExecuteA[W][H] | Executes an ObjectScript command. (Calls into InterSystems IRIS). |
| --- | --- |
| IrisEvalA[W][H] | Evaluates an ObjectScript expression. (Calls into InterSystems IRIS). |
| IrisConvert | Returns the value of the InterSystems IRIS expression returned by IrisEval. |
| IrisType | Returns the datatype of an item returned by IrisEval. |
| IrisErrorA[W][H] | Returns the most recent error message, its associated source string, and<br>the offset to where in the source string the error occurred. |
| IrisErrxlateA[W][H] | Returns the InterSystems IRIS error string associated with error number<br>returned from a Callin function. |

<a id="BXCI_using_routines"></a>

### 2.2 Functions and Routines

These functions call into InterSystems IRIS to perform function or routine calls. Functions are provided to push function or routine references onto the argument stack.

<a id="GENSYM__3"></a>

***Table 2–3: Functions for performing function and routine calls***

| IrisDoFun | Perform a routine call (special case). (Calls into InterSystems IRIS). |
| --- | --- |
| IrisDoRtn | Perform a routine call. (Calls into InterSystems IRIS). |
| IrisExtFun | Perform an extrinsic function call. (Calls into InterSystems IRIS). |
| IrisPop | Pops a value off argument stack. |
| IrisUnPop | Restores the stack entry from IrisPop |
| IrisPushFunc[W][H] | Pushes an extrinsic function reference onto the argument stack. |
| IrisPushFuncX[W][H] | Push an extended function reference onto argument stack |
| IrisPushRtn[W][H] | Push a routine reference onto argument stack |
| IrisPushRtnX[W][H] | Push an extended routine reference onto argument stack |

<a id="BXCI_using_transactions"></a>

### 2.3 Transactions and Locking

These functions execute the standard InterSystems IRIS transaction commands (TSTART, TCOMMIT, and TROLLBACK) and the LOCK command.

<a id="BXCI_using_transactions_commands"></a><a id="GENSYM__4"></a>

#### 2.3.1 Transactions

The following functions execute the standard InterSystems IRIS transaction commands.

**Table 2–4:Transaction functions**

| IrisTCommit | Executes a TCommit command. |
| --- | --- |
| IrisTLevel | Returns the current nesting level ($TLEVEL) for transaction processing. |
| IrisTRollback | Executes a TRollback command. |
| IrisTStart | Executes a TStart command. |

<a id="BXCI_using_locking_commands"></a>

#### 2.3.2 Locking

These functions execute various forms of the InterSystems IRIS LOCK command. Functions are provided to push lock names onto the argument stack for use by the IrisAcquireLock function.

<a id="GENSYM__5"></a>

**Table 2–5: Locking functions**

| IrisAcquireLock | Executes a LOCK command. |
| --- | --- |
| IrisReleaseAllLocks | Performs an argumentless InterSystems IRIS LOCK command to remove<br>all locks currently held by the process. |
| IrisReleaseLock | Executes an InterSystems IRIS LOCK — command to decrement the lock<br>count for the specified lock name. |
| IrisPushLock[W][H] | Initializes a IrisAcquireLock command by pushing the lock name on the<br>argument stack. |
| IrisPushLockX[W][H] | Initializes a IrisAcquireLock command by pushing the lock name and an<br>environment string on the argument stack. |

<a id="BXCI_using_objects"></a>

### 2.4 Managing Objects

These functions call into InterSystems IRIS to manipulate the Oref counter, perform method calls, and get or set property values. Stack functions are also included for Orefs, method references, and property names.

<a id="BXCI_using_orefs"></a><a id="GENSYM__6"></a>

#### 2.4.1 Orefs

**Table 2–6: Oref functions**

| IrisCloseOref | Decrement the reference counter for an OREF. (Calls into InterSystems<br>IRIS). |
| --- | --- |
| IrisIncrementCountOref | Increment the reference counter for an OREF |
| IrisPopOref | Pop an OREF off argument stack |
| IrisPushOref | Push an OREF onto argument stack |

<a id="BXCI_using_methods"></a><a id="GENSYM__7"></a>

#### 2.4.2 Methods

**Table 2–7: Method functions**

| IrisInvokeMethod | Perform an instance method call. (Calls into InterSystems IRIS). |
| --- | --- |
| IrisPushMethod[W][H] | Push an instance method reference onto argument stack |
| IrisInvokeClassMethod | Perform a class method call. (Calls into InterSystems IRIS). |
| IrisPushClassMethod[W][H] | Push a class method reference onto argument stack |

<a id="BXCI_using_properties"></a>

#### 2.4.3 Properties

**Table 2–8: Property functions**

| IrisGetProperty | Obtain the value for a property. (Calls into InterSystems IRIS). |
| --- | --- |
| IrisSetProperty | Store the value for a property. (Calls into InterSystems IRIS). |
| IrisPushProperty[W][H] | Push a property name onto argument stack |

<a id="GENSYM__8"></a><a id="BXCI_using_globals"></a>

### 2.5 Managing Globals

These functions call into InterSystems IRIS to manipulate globals. Functions are provided to push globals onto the argument stack.

<a id="GENSYM__9"></a>

**Table 2–9: Functions for managing globals**

| IrisGlobalGet | Obtains the value of the global reference defined by IrisPushGlobal[W][H]<br>and any subscripts. The node value is pushed onto the argument stack. |
| --- | --- |
| IrisGlobalGetBinary | Obtains the value of the global reference like IrisGlobalGet, and also tests<br>to make sure that the result is a binary string that will fit in the provided<br>buffer. |
| IrisGlobalSet | Stores the value of the global reference. The node value must be pushed<br>onto the argument stack before this call. |
| IrisGlobalData | Performs a $Data on the specified global. |
| IrisGlobalIncrement | Performs a $Increment and returns the result on top of the stack. |
| IrisGlobalKill | Performs a ZKILL on a global node or tree. |
| IrisGlobalOrder | Performs a $Order on the specified global. |
| IrisGlobalQuery | Performs a $Query on the specified global. |
| IrisGlobalRelease | Releases ownership of a retained global buffer, if one exists. |
| IrisPushGlobal[W][H] | Pushes a global name onto argument stack |
| IrisPushGlobalX[W][H] | Pushes an extended global name onto argument stack |

<a id="BXCI_using_string-handling"></a>

### 2.6 Managing Strings

These functions translate strings from one form to another, and push or pop string arguments. These string functions may be used for both standard strings and legacy short strings. Functions are provided for local 8-bit encoding, 2–byte Unicode, and 4–byte Unicode.

<a id="GENSYM__10"></a>

**Table 2–10: String functions**

| IrisCvtExStrInA[W][H] | Translates a string with specified external character set encoding to the<br>character string encoding used internally by InterSystems IRIS. |
| --- | --- |
| IrisCvtExStrOutA[W][H] | Translates a string from the character string encoding used internally in<br>InterSystems IRIS to a string with the specified external character set<br>encoding. |
| IrisExStrKill | Releases the storage associated with a string. |
| IrisExStrNew[W][H] | Allocates the requested amount of storage for a string, and fills in the<br>EXSTR structure with the length and a pointer to the value field of the<br>structure. |
| IrisPopExStr[W][H] | Pops a value off argument stack and converts it to a string of the desired<br>type. |
| IrisPushExStr[W][H] | Pushes a string onto the argument stack |

<a id="BXCI_using_datatypes"></a>

### 2.7 Managing Other Datatypes

<a id="GENSYM__11"></a>

These functions are used to push and pop argument values with datatypes such as `int`, `double`, `$list`, or `pointer`, and to return the position of specified bit values within a bitstring.

**Table 2–11: Other datatype functions**

| IrisPushInt | Push an integer onto argument stack |
| --- | --- |
| IrisPopInt | Pop a value off argument stack and convert it to an integer |
| IrisPushInt64 | Push a 64–bit (long long) value onto argument stack |
| IrisPopInt64 | Pop a value off argument stack and convert it to a 64–bit (long long) value |
| IrisPushDbl | Push a double onto argument stack |
| IrisPushIEEEDbl | Push an IEEE double onto argument stack. |
| IrisPopDbl | Pops value off argument stack and converts it to a double |
| IrisPushList | Translates and pushes a $LIST object onto argument stack |
| IrisPopList | Pops a $LIST object off argument stack and translates it |
| IrisPushPtr | Pushes a pointer value onto argument stack |
| IrisPopPtr | Pops a pointer value off argument stack |
| IrisPushUndef | Pushes an Undefined value that is interpreted as an omitted function<br>argument. |
| IrisBitFind[B] | Returns the position of specified bit values within a bitstring. Similar to<br>InterSystems IRIS $BITFIND. |

<a id="BXCI_functions"></a>

## 3 Callin Function Reference

This reference chapter contains detailed descriptions of all InterSystems Callin functions, arranged in alphabetical order. For an introduction to the Callin functions organized by function, see [Using the Callin Functions](#BXCI_using).

> [!NOTE]
> InterSystems Callin functions that operate on strings have both 8-bit and Unicode versions. These functions use a suffix character to indicate the type of string that they handle:

- Names with an “A” suffix or no suffix at all (for example, [**IrisEvalA**](#BXCI_functions_iris-eval-a) or [**IrisPopExStr**](#BXCI_functions_iris-pop-exstr)) are versions for 8- bit character strings.
- Names with a “W” suffix (for example, [**IrisEvalW**](#BXCI_functions_iris-eval-w) or [**IrisPopExStrW**](#BXCI_functions_iris-pop-exstr-w)) are versions for Unicode character strings on platforms that use 2–byte Unicode characters.
- Names with an “H” suffix (for example, [**IrisEvalH**](#BXCI_functions_iris-eval-h) or [**IrisPopExStrH**](#BXCI_functions_iris-pop-exstr-h)) are versions for Unicode character strings on platforms that use 4–byte Unicode characters.

  For convenience, the different versions of each function are listed together here. For example, [**IrisEvalA**](#BXCI_functions_iris-eval-a)[[**W**](#BXCI_functions_iris-eval-w)][[**H**](#BXCI_functions_iris-eval-h)] or [**IrisPopExStr**](#BXCI_functions_iris-pop-exstr)[[**W**](#BXCI_functions_iris-pop-exstr-w)][[**H**](#BXCI_functions_iris-pop-exstr-h)] .

<a id="BXCI_functions_list"></a>

### 3.1 Alphabetical Function List

This section contains an alphabetical list of all Callin functions with a brief description of each function and links to detailed descriptions.

- [**IrisAbort**](#BXCI_functions_iris-abort) — Tells InterSystems IRIS® to cancel the current request being processed on the InterSystems IRIS side,

  when it is convenient to do so.

- [**IrisAcquireLock**](#BXCI_functions_iris-acquire-lock) — Executes an InterSystems IRIS LOCK command. The lock reference should already be set up with [**IrisPushLockX**](#BXCI_functions_iris-push-lock-x)[[**W**](#BXCI_functions_iris-push-lock-x-w)][[**H**](#BXCI_functions_iris-push-lock-x-h)].
- [**IrisCallExecuteFunc**](#BXCI_functions_iris-call-execute-func) — Performs the $Xecute() function after the command string has been pushed onto the stack by [**IrisPushExecuteFuncA**](#BXCI_functions_iris-push-execute-func-a)**[**[**W**](#BXCI_functions_iris-push-execute-func-w)**][**[**H**](#BXCI_functions_iris-push-execute-func-h)**]**.
- [**IrisChangePasswordA**](#BXCI_functions_iris-change-password-a)[[**W**](#BXCI_functions_iris-change-password-w)][[**H**](#BXCI_functions_iris-change-password-h)] — Changes the user's password if InterSystems authentication is used (not valid for other forms of authentication).
- [**IrisBitFind**](#BXCI_functions_iris-bit-find)[[**B**](#BXCI_functions_iris-bit-find-b)] — Returns the position of specified bit values within a bitstring (similar to InterSystems IRIS $BITFIND).
- [**IrisCloseOref**](#BXCI_functions_iris-close-oref) — Decrements the system reference counter for an OREF.
- [**IrisContext**](#BXCI_functions_iris-context) — Returns `true` if there is a request currently being processed on the InterSystems IRIS side of the connection when using an external Callin program.
- [**IrisConvert**](#BXCI_functions_iris-convert) — Converts the value returned by [**IrisEvalA**](#BXCI_functions_iris-eval-a)**[**[**W**](#BXCI_functions_iris-eval-w)**][**[**H**](#BXCI_functions_iris-eval-h)**]** into proper format and places in address specified in its return value.
- [**IrisCtrl**](#BXCI_functions_iris-ctrl) — Determines whether or not InterSystems IRIS ignores **CTRL-C**.
- [**IrisCvtExStrInA**](#BXCI_functions_iris-cvt-exstr-in-a)[[**W**](#BXCI_functions_iris-cvt-exstr-in-w)][[**H**](#BXCI_functions_iris-cvt-exstr-in-h)] — Translates a string with specified external character set encoding to the local 8-bit character string encoding used internally only in 8-bit versions of InterSystems IRIS.
- [**IrisCvtExStrOutA**](#BXCI_functions_iris-cvt-exstr-out-a)[[**W**](#BXCI_functions_iris-cvt-exstr-out-w)][[**H**](#BXCI_functions_iris-cvt-exstr-out-h)] — Translates a string from the local 8-bit character string encoding used internally in the InterSystems IRIS 8-bit product to a string with the specified external character set encoding. (This is only available with 8-bit versions of InterSystems IRIS.)
- [**IrisCvtInA**](#BXCI_functions_iris-cvt-in-a)[[**W**](#BXCI_functions_iris-cvt-in-w)][[**H**](#BXCI_functions_iris-cvt-in-h)] — Translates string with specified external character set encoding to the local 8-bit character string encoding (used internally only in 8-bit versions of InterSystems IRIS) or the Unicode character string encoding (used internally in Unicode versions of InterSystems IRIS).
- [**IrisCvtOutA**](#BXCI_functions_iris-cvt-out-a)[[**W**](#BXCI_functions_iris-cvt-out-w)][[**H**](#BXCI_functions_iris-cvt-out-h)] — Translates a string from the local 8-bit character string encoding used internally in the InterSystems IRIS 8-bit product to a string with the specified external character set encoding. (This is only available with 8-bit versions of InterSystems IRIS.)
- [**IrisDoFun**](#BXCI_functions_iris-do-fun) — Performs a routine call (special case).
- [**IrisDoRtn**](#BXCI_functions_iris-do-rtn) — Performs a routine call.
- [**IrisEnd**](#BXCI_functions_iris-end) — Terminates an InterSystems IRIS process. If there is a broken connection, it also performs clean-up operations.
- [**IrisEndAll**](#BXCI_functions_iris-end-all) — Disconnects all Callin threads and waits until they terminate.
- [**IrisErrorA**](#BXCI_functions_iris-error-a)[[**W**](#BXCI_functions_iris-error-w)][[**H**](#BXCI_functions_iris-error-h)] — Returns the most recent error message, its associated source string, and the offset to where in the source string the error occurred.
- [**IrisErrxlateA**](#BXCI_functions_iris-errxlate-a)[[**W**](#BXCI_functions_iris-errxlate-w)][[**H**](#BXCI_functions_iris-errxlate-h)] — Translates an integer error code into an InterSystems IRIS error string.
- [**IrisEvalA**](#BXCI_functions_iris-eval-a)[[**W**](#BXCI_functions_iris-eval-w)][[**H**](#BXCI_functions_iris-eval-h)] — Evaluates a string as if it were an InterSystems IRIS expression and places the return value in memory for further processing by [**IrisType**](#BXCI_functions_iris-type) and [**IrisConvert**](#BXCI_functions_iris-convert).
- [**IrisExecuteA**](#BXCI_functions_iris-execute-a)[[**W**](#BXCI_functions_iris-execute-w)][[**H**](#BXCI_functions_iris-execute-h)] — Executes a command string as if it were typed in the Terminal.
- [**IrisExecuteArgs**](#BXCI_functions_iris-execute-args) — Executes a command string with arguments.
- [**IrisExStrKill**](#BXCI_functions_iris-exstr-kill) — Releases the storage associated with an EXSTR string.
- [**IrisExStrNew**](#BXCI_functions_iris-exstr-new)[[**W**](#BXCI_functions_iris-exstr-new-w)][[**H**](#BXCI_functions_iris-exstr-new-h)] — Allocates the requested amount of storage for a string, and fills in the EXSTR structure with the length and a pointer to the value field of the structure.
- [**IrisExtFun**](#BXCI_functions_iris-ext-fun) — Performs an extrinsic function call where the return value is pushed onto the argument stack.
- [**IrisGetProperty**](#BXCI_functions_iris-get-property) — Obtains the value of the property defined by [**IrisPushProperty**](#BXCI_functions_iris-push-property)[[**W**](#BXCI_functions_iris-push-property-w)][[**H**](#BXCI_functions_iris-push-property-h)]. The value is pushed onto the argument stack.
- [**IrisGlobalData**](#BXCI_functions_iris-global-data) — Performs a $Data on the specified global.
- [**IrisGlobalGet**](#BXCI_functions_iris-global-get) — Obtains the value of the global reference defined by [**IrisPushGlobal**](#BXCI_functions_iris-push-global)[[**W**](#BXCI_functions_iris-push-global-w)][[**H**](#BXCI_functions_iris-push-global-h)] and any subscripts. The node value is pushed onto the argument stack.
- [**IrisGlobalIncrement**](#BXCI_functions_iris-global-increment) — Performs a $INCREMENT and returns the result on top of the stack.
- [**IrisGlobalKill**](#BXCI_functions_iris-global-kill) — Performs a ZKILL on a global node or tree.
- [**IrisGlobalOrder**](#BXCI_functions_iris-global-order) — Performs a $Order on the specified global.
- [**IrisGlobalQuery**](#BXCI_functions_iris-global-query) — Performs a $Query on the specified global.
- [**IrisGlobalRelease**](#BXCI_functions_iris-global-release) — Release ownership of a retained global buffer, if one exists.
- [**IrisGlobalSet**](#BXCI_functions_iris-global-set) — Stores the value of the global reference defined by [**IrisPushGlobal**](#BXCI_functions_iris-push-global)[[**W**](#BXCI_functions_iris-push-global-w)][[**H**](#BXCI_functions_iris-push-global-h)] and any subscripts. The node value must be pushed onto the argument stack before this call.
- [**IrisIncrementCountOref**](#BXCI_functions_iris-increment-count-oref) — Increments the system reference counter for an OREF.
- [**IrisInvokeClassMethod**](#BXCI_functions_iris-invoke-class-method) — Executes the class method call defined by [**IrisPushClassMethod**](#BXCI_functions_iris-push-class-method)[[**W**](#BXCI_functions_iris-push-class-method-w)][[**H**](#BXCI_functions_iris-push-class-method-h)] and any arguments. The return value is pushed onto the argument stack.
- [**IrisInvokeMethod**](#BXCI_functions_iris-invoke-method) — Executes the instance method call defined by [**IrisPushMethod**](#BXCI_functions_iris-push-method)[[**W**](#BXCI_functions_iris-push-method-w)][[**H**](#BXCI_functions_iris-push-method-h)] and any arguments pushed onto the argument stack.
- [**IrisOflush**](#BXCI_functions_iris-oflush) — Flushes any pending output.
- [**IrisPop**](#BXCI_functions_iris-pop) — Pops a value off argument stack.
- [**IrisPopCvtW**](#BXCI_functions_iris-pop-cvt-w)[[**H**](#BXCI_functions_iris-pop-cvt-h)] — Pops a local 8-bit string off argument stack and translates it to Unicode. Identical to [**IrisPopStr**](#BXCI_functions_iris-pop-str)[[**W**](#BXCI_functions_iris-pop-str-w)][[**H**](#BXCI_functions_iris-pop-str-h)] for Unicode versions.
- [**IrisPopDbl**](#BXCI_functions_iris-pop-dbl) — Pops a value off argument stack and converts it to a double.
- [**IrisPopExStr**](#BXCI_functions_iris-pop-exstr)[[**W**](#BXCI_functions_iris-pop-exstr-w)][[**H**](#BXCI_functions_iris-pop-exstr-h)] — Pops a value off argument stack and converts it to a string.
- [**IrisPopExStrCvtW**](#BXCI_functions_iris-pop-exstr-cvt-w)[[**H**](#BXCI_functions_iris-pop-exstr-cvt-h)] — Pops a value off argument stack and converts it to a long Unicode string.
- [**IrisPopInt**](#BXCI_functions_iris-pop-int) — Pops a value off argument stack and converts it to an integer.
- [**IrisPopInt64**](#BXCI_functions_iris-pop-int64) — Pops a value off argument stack and converts it to a 64-bit (long long) number.
- [**IrisPopList**](#BXCI_functions_iris-pop-list) — Pops a $LIST object off argument stack and converts it.
- [**IrisPopOref**](#BXCI_functions_iris-pop-oref) — Pops an OREF off argument stack.
- [**IrisPopPtr**](#BXCI_functions_iris-pop-ptr) — Pops a pointer off argument stack in internal format.
- [**IrisPopStr**](#BXCI_functions_iris-pop-str)[[**W**](#BXCI_functions_iris-pop-str-w)][[**H**](#BXCI_functions_iris-pop-str-h)] — Pops a value off argument stack and converts it to a string.
- [**IrisPromptA**](#BXCI_functions_iris-prompt-a)[[**W**](#BXCI_functions_iris-prompt-w)][[**H**](#BXCI_functions_iris-prompt-h)] — Returns a string that would be the Terminal.
- [**IrisPushClassMethod**](#BXCI_functions_iris-push-class-method)[[**W**](#BXCI_functions_iris-push-class-method-w)][[**H**](#BXCI_functions_iris-push-class-method-h)] — Pushes a class method reference onto the argument stack.
- [**IrisPushCvtW**](#BXCI_functions_iris-push-cvt-w)[[**H**](#BXCI_functions_iris-push-cvt-h)] — Translates a Unicode string to local 8-bit and pushes it onto the argument stack. Identical to [**IrisPushStr**](#BXCI_functions_iris-push-str)[[**W**](#BXCI_functions_iris-push-str-w)][[**H**](#BXCI_functions_iris-push-str-h)] for Unicode versions.
- [**IrisPushDbl**](#BXCI_functions_iris-push-dbl) — Pushes a double onto the argument stack.
- [**IrisPushExecuteFuncA**](#BXCI_functions_iris-push-execute-func-a)**[**[**W**](#BXCI_functions_iris-push-execute-func-w)**][**[**H**](#BXCI_functions_iris-push-execute-func-h)**]** — Pushes the $Xecute() command string onto the stack in preparation for a call by [**IrisCallExecuteFunc**](#BXCI_functions_iris-call-execute-func).
- [**IrisPushExStr**](#BXCI_functions_iris-push-exstr)[[**W**](#BXCI_functions_iris-push-exstr-w)][[**H**](#BXCI_functions_iris-push-exstr-h)] — Pushes a string onto the argument stack.
- [**IrisPushExStrCvtW**](#BXCI_functions_iris-push-exstr-cvt-w)[[**H**](#BXCI_functions_iris-push-exstr-cvt-h)] — Converts a Unicode string to local 8–bit encoding and pushes it onto the argument stack.
- [**IrisPushFunc**](#BXCI_functions_iris-push-func)[[**W**](#BXCI_functions_iris-push-func-w)][[**H**](#BXCI_functions_iris-push-func-h)] — Pushes an extrinsic function reference onto the argument stack.
- [**IrisPushFuncX**](#BXCI_functions_iris-push-func-x)[[**W**](#BXCI_functions_iris-push-func-x-w)][[**H**](#BXCI_functions_iris-push-func-x-h)] — Pushes an extended extrinsic function reference onto the argument stack.
- [**IrisPushGlobal**](#BXCI_functions_iris-push-global)[[**W**](#BXCI_functions_iris-push-global-w)][[**H**](#BXCI_functions_iris-push-global-h)] — Pushes a global reference onto the argument stack.
- [**IrisPushGlobalX**](#BXCI_functions_iris-push-global-x)[[**W**](#BXCI_functions_iris-push-global-x-w)][[**H**](#BXCI_functions_iris-push-global-x-h)] — Pushes an extended global reference onto the argument stack.
- [**IrisPushIEEEDbl**](#BXCI_functions_iris-push-ieee-dbl) — Pushes an IEEE double onto the argument stack.
- [**IrisPushInt**](#BXCI_functions_iris-push-int) — Pushes an integer onto the argument stack.
- [**IrisPushInt64**](#BXCI_functions_iris-push-int64) — Pushes a 64-bit (long long) number onto the argument stack.
- [**IrisPushList**](#BXCI_functions_iris-push-list) — Converts a $LIST object and pushes it onto the argument stack.
- [**IrisPushLock**](#BXCI_functions_iris-push-lock)[[**W**](#BXCI_functions_iris-push-lock-w)][[**H**](#BXCI_functions_iris-push-lock-h)] — Initializes a [**IrisAcquireLock**](#BXCI_functions_iris-acquire-lock) command by pushing the lock name on the argument stack.
- [**IrisPushLockX**](#BXCI_functions_iris-push-lock-x)[[**W**](#BXCI_functions_iris-push-lock-x-w)][[**H**](#BXCI_functions_iris-push-lock-x-h)] — Initializes a [**IrisAcquireLock**](#BXCI_functions_iris-acquire-lock) command by pushing the lock name and an environment string on the argument stack.
- [**IrisPushMethod**](#BXCI_functions_iris-push-method)[[**W**](#BXCI_functions_iris-push-method-w)][[**H**](#BXCI_functions_iris-push-method-h)] — Pushes an instance method reference onto the argument stack.
- [**IrisPushOref**](#BXCI_functions_iris-push-oref) — Pushes an OREF onto the argument stack.
- [**IrisPushProperty**](#BXCI_functions_iris-push-property)[[**W**](#BXCI_functions_iris-push-property-w)][[**H**](#BXCI_functions_iris-push-property-h)] — Pushes a property reference onto the argument stack.
- [**IrisPushPtr**](#BXCI_functions_iris-push-ptr) — Pushes a pointer onto the argument stack in internal format.
- [**IrisPushRtn**](#BXCI_functions_iris-push-rtn)[[**W**](#BXCI_functions_iris-push-rtn-w)][[**H**](#BXCI_functions_iris-push-rtn-h)] — Pushes a routine reference onto the argument stack.
- [**IrisPushRtnX**](#BXCI_functions_iris-push-rtn-x)[[**W**](#BXCI_functions_iris-push-rtn-x-w)][[**H**](#BXCI_functions_iris-push-rtn-x-h)] — Pushes an extended routine reference onto the argument stack.
- [**IrisPushStr**](#BXCI_functions_iris-push-str)[[**W**](#BXCI_functions_iris-push-str-w)][[**H**](#BXCI_functions_iris-push-str-h)] — Pushes a byte string onto the argument stack.
- [**IrisPushUndef**](#BXCI_functions_iris-push-undef) — pushes an Undefined value that is interpreted as an omitted function argument.
- [**IrisReleaseAllLocks**](#BXCI_functions_iris-release-all-locks) — Performs an argumentless InterSystems IRIS LOCK command to remove all locks currently held by the process.
- [**IrisReleaseLock**](#BXCI_functions_iris-release-lock) — Executes an InterSystems IRIS LOCK command to decrement the lock count for the specified lock name. This command will only release one incremental lock at a time.
- [**IrisSecureStartA**](#BXCI_functions_iris-secure-start-a)[[**W**](#BXCI_functions_iris-secure-start-w)][[**H**](#BXCI_functions_iris-secure-start-h)] — Calls into InterSystems IRIS to set up a process.
- [**IrisSetDir**](#BXCI_functions_iris-set-dir) — Dynamically sets the name of the manager's directory at runtime.
- [**IrisSetProperty**](#BXCI_functions_iris-set-property) — Stores the value of the property defined by [**IrisPushProperty**](#BXCI_functions_iris-push-property)[[**W**](#BXCI_functions_iris-push-property-w)][[**H**](#BXCI_functions_iris-push-property-h)].
- [**IrisSignal**](#BXCI_functions_iris-signal) — Passes on signals caught by user's program to InterSystems IRIS.
- [**IrisSPCReceive**](#BXCI_functions_iris-spc-receive) — Receive single-process-communication message.
- [**IrisSPCSend**](#BXCI_functions_iris-spc-send) — Send a single-process-communication message.
- [**IrisStartA**](#BXCI_functions_iris-start-a)[[**W**](#BXCI_functions_iris-start-w)][[**H**](#BXCI_functions_iris-start-h)] — Calls into InterSystems IRIS to set up an InterSystems IRIS process.
- [**IrisTCommit**](#BXCI_functions_iris-tcommit) — Executes an InterSystems IRIS TCommit command.
- [**IrisTLevel**](#BXCI_functions_iris-tlevel) — Returns the current nesting level ($TLEVEL) for transaction processing.
- [**IrisTRollback**](#BXCI_functions_iris-trollback) — Executes an InterSystems IRIS TRollback command.
- [**IrisTStart**](#BXCI_functions_iris-tstart) — Executes an InterSystems IRIS TStart command.
- [**IrisType**](#BXCI_functions_iris-type) — Returns the native type of the item returned by [**IrisEvalA**](#BXCI_functions_iris-eval-a)[[**W**](#BXCI_functions_iris-eval-w)][[**H**](#BXCI_functions_iris-eval-h)], as the function value.
- [**IrisUnPop**](#BXCI_functions_iris-un-pop) — Restores the stack entry from [**IrisPop**](#BXCI_functions_iris-pop).

<a id="BXCI_functions_iris-abort"></a>

### 3.2 IrisAbort

```
int IrisAbort(unsigned long type)
```

**Arguments**

*type* Either of the following predefined values that specify how the termination occurs:

- `IRIS_CTRLC` — Interrupts the InterSystems IRIS processing as if a **CTRL-C** had been processed (regardless of whether **CTRL-C** has been enabled with **IrisCtrl**). A connection to InterSystems IRIS remains.
- `IRIS_RESJOB` — Terminates the Callin connection.You must then call **IrisEnd** and then **IrisStart** to reconnect to InterSystems IRIS.

**Description**

Tells InterSystems IRIS to cancel the current request being processed on the InterSystems IRIS side, when it is convenient to do so. This function is for use if you detect some critical event in an AST (asynchronous trap) or thread running on the Callin side. (You can use **IrisContext** to determine if there is an InterSystems IRIS request currently being processed.) Note that this only applies to Callin programs that use an AST or separate thread.

**Return Values for IrisAbort**

| IRIS BADARG<br>_ | The termination type is invalid. |
| --- | --- |
| IRIS CONBROKEN<br>_ | Connection has been broken. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS NOTINCACHE<br>_ | The Callin partner is not in InterSystems IRIS at this time. |
| IRIS SUCCESS<br>_ | Connection formed. |

**Example**

```
rc = IrisAbort(IRIS_CTRLC);
```

<a id="BXCI_functions_iris-acquire-lock"></a>

### 3.3 IrisAcquireLock

```
int IrisAcquireLock(int nsub, int flg, int tout, int * rval)
```

**Arguments**

| nsub | Number of subscripts in the lock reference. |
| --- | --- |
| flg | Modifiers to the lock command. Valid values are one or both of IRIS INCREMENTAL LOCK<br>_ _<br>and IRIS SHARED LOCK.<br>_ _ |
| tout | Number of seconds to wait for the lock command to complete. Negative for no timeout. 0 means<br>return immediately if the lock is not available, although a minimum timeout may be applied if the<br>lock is mapped to a remote system. |
| rval | Optional pointer to an int return value: success = 1, failure = 0. |

**Description**

Executes an InterSystems IRIS LOCK command. The lock reference should already be set up with **IrisPushLock**.

**Return Values for IrisAcquireLock**

| IRIS FAILURE<br>_ | An unexpected error has occurred. |
| --- | --- |
| IRIS SUCCESS<br>_ | Successfully called the LOCK command (but the rval parameter must be<br>examined to determine if the lock succeeded). |
| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |

<a id="BXCI_functions_iris-bit-find"></a>

### 3.4 IrisBitFind

```
int IrisBitFind(int strlen, unsigned short *bitstr, int newlen, int srch, int revflg)
```

**Arguments**

| strlen | Data length of the bitstring. |
| --- | --- |
| bitstr | Pointer to a Unicode bitstring. |
| newlen | 0 to start at the beginning, otherwise 1–based starting position |
| srch | The bit value (0 or 1) to search for within the bitstring. |
| revflg | Specifies the search direction:<br>1 — Search forward (left to right) from the position indicated by newlen.<br>0 — Search backward from the position indicated by newlen. |

**Description**

Returns the bit position (1-based) of the next bit within bitstring *bitstr* that has the value specified by *srch*. The direction of the search is indicated by *revflg*. Returns `0` if there are no more bits of the specified value in the specified direction.

This function is similar to InterSystems IRIS $BITFIND (also see “General Information on Bitstring Functions”).

**Return Values for IrisBitFind**

IRIS_SUCCESS The operation was successful.

<a id="BXCI_functions_iris-bit-find-b"></a>

### 3.5 IrisBitFindB

```
int IrisBitFindB(int strlen, unsigned char *bitstr, int newlen, int srch, int revflg)
```

**Arguments**

| strlen | Data length of the bitstring. |
| --- | --- |
| bitstr | Pointer to a bitstring. |
| newlen | 0 to start at the beginning, otherwise 1–based starting position. |
| srch | The bit value (0 or 1) to search for within the bitstring. |
| revflg | Specifies the search direction:<br>1 — Search forward (left to right) from the position indicated by newlen.<br>0 — Search backward from the position indicated by newlen. |

**Description**

Returns the bit position (1-based) of the next bit within bitstring *bitstr* that has the value specified by *srch*. The direction of the search is indicated by *revflg*. Returns `0` if there are no more bits of the specified value in the specified direction.

This function is similar to InterSystems IRIS $BITFIND (also see “General Information on Bitstring Functions”).

**Return Values for IrisBitFindB**

IRIS_SUCCESS The operation was successful.

<a id="BXCI_functions_iris-call-execute-func"></a>

### 3.6 IrisCallExecuteFunc

```
int IrisCallExecuteFunc(int numargs)
```

**Arguments**

*numargs* Number of arguments pushed onto the stack.

**Description**

Calls the $Xecute() function with arguments. The function command string must have been pushed onto the argument stack by [**IrisPushExecuteFuncA**](#BXCI_functions_iris-push-execute-func-a)**[**[**W**](#BXCI_functions_iris-push-execute-func-w)**][**[**H**](#BXCI_functions_iris-push-execute-func-h)**]**, followed by pushing the arguments. The number of arguments may be 0. The result of the function will be left on the argument stack.

**Return Values for IrisCallExecuteFunc**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS BADARG<br>_ | Invalid call argument. |
| IRIS STRTOOLONG<br>_ | String is too long. |
| IRIS ERPARAMETER<br>_ | Xecute string is not expecting arguments |
| IRIS SUCCESS<br>_ | The operation was successful. |
| IRIS FAILURE<br>_ | An unexpected error has occurred. |

<a id="BXCI_functions_iris-change-password-a"></a>

### 3.7 IrisChangePasswordA

Variants: [**IrisChangePasswordW**](#BXCI_functions_iris-change-password-w), [**IrisChangePasswordH**](#BXCI_functions_iris-change-password-h)

```
int IrisChangePasswordA(IRIS_ASTRP username, IRIS_ASTRP oldpassword, IRIS_ASTRP newpassword)
```

**Arguments**

| username | Username of the user whose password must be changed. |
| --- | --- |
| oldpassword | User's old password. |
| newpassword | New password. |

**Description**

This function can change the user's password if InterSystems authentication or delegated authentication is used. It is not valid for LDAP, Kerberos, or other forms of authentication. It must be called before a Callin session is initialized. A typical use would be to handle a `IRIS_CHANGEPASSWORD` error from **IrisSecureStart**. In such a case **IrisChangePassword** would be called to change the password, then **IrisSecureStart** would be called again.

**Return Values for IrisChangePasswordA**

| IRIS FAILURE<br>_ | An unexpected error has occurred. |
| --- | --- |
| IRIS SUCCESS<br>_ | Password changed. |

<a id="BXCI_functions_iris-change-password-h"></a>

### 3.8 IrisChangePasswordH

Variants: [**IrisChangePasswordA**](#BXCI_functions_iris-change-password-a), [**IrisChangePasswordW**](#BXCI_functions_iris-change-password-w)

```
int IrisChangePasswordH(IRISHSTRP username, IRISHSTRP oldpassword, IRISHSTRP newpassword)
```

**Arguments**

| username | Username of the user whose password must be changed. |
| --- | --- |
| oldpassword | User's old password. |
| newpassword | New password. |

**Description**

This function can change the user's password if InterSystems authentication or delegated authentication is used. It is not valid for LDAP, Kerberos, or other forms of authentication. It must be called before a Callin session is initialized. A typical use would be to handle a `IRIS_CHANGEPASSWORD` error from **IrisSecureStart**. In such a case **IrisChangePassword** would be called to change the password, then **IrisSecureStart** would be called again.

**Return Values for IrisChangePasswordH**

| IRIS FAILURE<br>_ | An unexpected error has occurred. |
| --- | --- |
| IRIS SUCCESS<br>_ | Password changed. |

<a id="BXCI_functions_iris-change-password-w"></a>

### 3.9 IrisChangePasswordW

Variants: [**IrisChangePasswordA**](#BXCI_functions_iris-change-password-a), [**IrisChangePasswordH**](#BXCI_functions_iris-change-password-h)

```
int IrisChangePasswordW(IRISWSTRP username, IRISWSTRP oldpassword, IRISWSTRP newpassword)
```

**Arguments**

| username | Username of the user whose password must be changed. |
| --- | --- |
| oldpassword | User's old password. |
| newpassword | New password. |

**Description**

This function can change the user's password if InterSystems authentication or delegated authentication is used. It is not valid for LDAP, Kerberos, or other forms of authentication. It must be called before a Callin session is initialized. A typical use would be to handle a `IRIS_CHANGEPASSWORD` error from **IrisSecureStart**. In such a case **IrisChangePassword** would be called to change the password, then **IrisSecureStart** would be called again.

**Return Values for IrisChangePasswordW**

| IRIS FAILURE<br>_ | An unexpected error has occurred. |
| --- | --- |
| IRIS SUCCESS<br>_ | Password changed. |

<a id="BXCI_functions_iris-close-oref"></a>

### 3.10 IrisCloseOref

```
int IrisCloseOref(unsigned int oref)
```

**Arguments**

*oref* Object reference.

**Description**

Decrements the system reference counter for an OREF.

**Return Values for IrisCloseOref**

| IRIS ERBADOREF<br>_ | Invalid OREF. |
| --- | --- |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-context"></a>

### 3.11 IrisContext

```
int IrisContext()
```

**Description**

Returns an integer as the function value.

If you are using an external Callin program (as opposed to a module that was called from a `$ZF` function) and your program employs an AST or separate thread, then **IrisContext** tells you if there is a request currently being processed on the InterSystems IRIS side of the connection. This information is needed to decide if you must return to InterSystems IRIS to allow processing to complete.

**Return Values for IrisContext**

| -1 | Created in InterSystems IRIS via a $ZF callback. |
| --- | --- |
| 0 | No connection or not in InterSystems IRIS at the moment. |
| 1 | In InterSystems IRIS via an external (i.e., not $ZF) connection. An asynchronous trap (AST), such<br>as an exit-handler, would need to return to InterSystems IRIS to allow processing to complete. |

> [!NOTE]
> The information about whether you are in a `$ZF` function from a program or an AST is needed because, if you are in an AST, then you need to return to InterSystems IRIS to allow processing to complete.

**Example**

```
rc = IrisContext();
```

<a id="BXCI_functions_iris-convert"></a>

### 3.12 IrisConvert

```
int IrisConvert(unsigned long type, void * rbuf)
```

**Arguments**

| type | The #define'd type, with valid values listed below. |
| --- | --- |
| rbuf | Address of a data area of the proper size for the data type. If the type is IRIS ASTRING, rbuf<br>_<br>should be the address of a IRIS ASTR structure that will contain the result, and the len element<br>_<br>in the structure should be filled in to represent the maximum size of the string to be returned (in<br>characters). Similarly, if the type is IRIS WSTRING, rbuf should be the address of a IRISWSTR<br>_<br>structure whose len element has been filled in to represent the maximum size (in characters). |

**Description**

Converts the value returned by **IrisEval** into proper format and places in address specified in its return value (listed below as *rbuf*).

Valid values of *type* are:

- IRIS_ASTRING — 8-bit character string.
- IRIS_CHAR — 8-bit signed integer.
- IRIS_DOUBLE — 64-bit floating point.
- IRIS_FLOAT — 32-bit floating point.
- IRIS_INT — 32-bit signed integer.
- IRIS_INT2 — 16-bit signed integer.
- IRIS_INT4 — 32-bit signed integer.
- IRIS_INT8 — 64-bit signed integer.
- IRIS_UCHAR — 8-bit unsigned integer.
- IRIS_UINT — 32-bit unsigned integer.
- IRIS_UINT2 — 16-bit unsigned integer.
- IRIS_UINT4 — 32-bit unsigned integer.
- IRIS_UINT8 — 64-bit unsigned integer.
- IRIS_WSTRING — Unicode character string.

**Return Values for IrisConvert**

| IRIS BADARG<br>_ | Type is invalid. |
| --- | --- |
| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| IRIS ERSYSTEM<br>_ | Either ObjectScript generated a <SYSTEM> error, or if called from a $ZF<br>function, an internal counter may be out of sync. |
| IRIS FAILURE<br>_ | An unexpected error has occurred. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS NORES<br>_ | No result whose type can be returned (no call to IrisEvalA preceded this<br>call). |
| IRIS RETTRUNC<br>_ | Success, but the type IRIS ASTRING, IRIS INT8, IRIS UINT8 and<br>_ _ _<br>IRIS WSTRING resulted in a value that would not fit in the space allocated<br>_<br>in retval. For IRIS INT8 and IRIS UINT8, this means that the expression<br>_ _<br>resulted in a floating point number that could not be normalized to fit within<br>64 bits. |
| IRIS STRTOOLONG<br>_ | String is too long. |
| IRIS SUCCESS<br>_ | Value returned by last IrisEval converted successfully. |

> [!NOTE]
> InterSystems IRIS may perform division when calculating the return value for floating point types, IRIS_FLOAT and IRIS_DOUBLE, which have decimal parts (including negative exponents), as well as the 64-bit integer types (IRIS_INT8 and IRIS_UINT8). Therefore, the returned result may not be identical in value to the original. IRIS_ASTRING, IRIS_INT8, IRIS_UINT8 and IRIS_WSTRING can return the status IRIS_RETTRUNC.

**Example**

```
IRIS_ASTR retval;
/* define variable retval */
retval.len = 20;
/* maximum return length of string */
rc = IrisConvert(IRIS_ASTRING,&retval);
```

<a id="BXCI_functions_iris-ctrl"></a>

### 3.13 IrisCtrl

```
int IrisCtrl(unsigned long flags)
```

**Arguments**

*flags* Either of two #define'd values specifying how InterSystems IRIS handles certain keystrokes.

**Description**

Determines whether or not InterSystems IRIS ignores `CTRL-C`. *flags* can have bit state values of

- `IRIS_DISACTRLC` — InterSystems IRIS ignores `CTRL-C`.
- `IRIS_ENABCTRLC` — Default if function is not called, unless overridden by a **BREAK** or an **OPEN** command. In InterSystems IRIS, `CTRL-C` generates an <INTERRUPT>.

**Return Values for IrisCtrl**

| IRIS FAILURE<br>_ | Returns if called from a $ZF function (rather than from within a Callin exe-<br>cutable). |
| --- | --- |
| IRIS SUCCESS<br>_ | Control function performed. |

**Example**

```
rc = IrisCtrl(IRIS_ENABCTRLC);
```

<a id="BXCI_functions_iris-cvt-exstr-in-a"></a>

### 3.14 IrisCvtExStrInA

Variants: [**IrisCvtExStrInW**](#BXCI_functions_iris-cvt-exstr-in-w), [**IrisCvtExStrInH**](#BXCI_functions_iris-cvt-exstr-in-h)

```
int IrisCvtExStrInA(IRIS_EXSTRP src, IRIS_ASTRP tbl, IRIS_EXSTRP res)
```

**Arguments**

| src | Address of a IRIS EXSTRP variable that contains the string to be converted.<br>_ |
| --- | --- |
| tbl | The name of the I/O translation table to use to perform the translation (a null string indicates that<br>the default process I/O translation table name should be used). |
| res | Address of a IRIS EXSTRP variable that will contain the result.<br>_ |

**Description**

Translates a string with specified external character set encoding to the local 8-bit character string encoding used internally.

**Return Values for IrisCvtExStrInA**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS ERRUNIMPLEMENTED<br>_ | Not available for Unicode. |
| IRIS ERVALUE<br>_ | The specified I/O translation table name was undefined or did not have<br>an input component. |
| IRIS ERXLATE<br>_ | Input string could not be translated using the specified I/O translation<br>table. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTRUNC<br>_ | Result was truncated because result buffer was too small. |
| IRIS FAILURE<br>_ | Error encountered while trying to build translation data structures (prob-<br>ably not enough partition memory). |
| IRIS SUCCESS<br>_ | Translation completed successfully. |

<a id="BXCI_functions_iris-cvt-exstr-in-w"></a>

### 3.15 IrisCvtExStrInW

Variants: [**IrisCvtExStrInA**](#BXCI_functions_iris-cvt-exstr-in-a), [**IrisCvtExStrInH**](#BXCI_functions_iris-cvt-exstr-in-h)

```
int IrisCvtExStrInW(IRIS_EXSTRP src, IRISWSTRP tbl, IRIS_EXSTRP res)
```

**Arguments**

| src | Address of a IRIS EXSTRP variable that contains the string to be converted.<br>_ |
| --- | --- |
| tbl | The name of the I/O translation table to use to perform the translation (a null string indicates that<br>the default process I/O translation table name should be used). |
| res | Address of a IRIS EXSTRP variable that will contain the result.<br>_ |

**Description**

Translates a string with specified external character set encoding to the 2–byte Unicode character string encoding used internally in InterSystems IRIS.

**Return Values for IrisCvtExStrInW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS ERRUNIMPLEMENTED<br>_ | Not available for 8–bit systems. |
| IRIS ERVALUE<br>_ | The specified I/O translation table name was undefined or did not have<br>an input component. |
| IRIS ERXLATE<br>_ | Input string could not be translated using the specified I/O translation<br>table. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTRUNC<br>_ | Result was truncated because result buffer was too small. |
| IRIS FAILURE<br>_ | Error encountered while trying to build translation data structures (prob-<br>ably not enough partition memory). |
| IRIS SUCCESS<br>_ | Translation completed successfully. |

<a id="BXCI_functions_iris-cvt-exstr-in-h"></a>

### 3.16 IrisCvtExStrInH

Variants: [**IrisCvtExStrInA**](#BXCI_functions_iris-cvt-exstr-in-a), [**IrisCvtExStrInW**](#BXCI_functions_iris-cvt-exstr-in-w)

```
int IrisCvtExStrInH(IRIS_EXSTRP src, IRISWSTRP tbl, IRIS_EXSTRP res)
```

**Arguments**

| src | Address of a IRIS EXSTRP variable that contains the string to be converted.<br>_ |
| --- | --- |
| tbl | The name of the I/O translation table to use to perform the translation (a null string indicates that<br>the default process I/O translation table name should be used). |
| res | Address of a IRIS EXSTRP variable that will contain the result.<br>_ |

**Description**

Translates a string with specified external character set encoding to the 4–byte Unicode character string encoding used internally in InterSystems IRIS.

**Return Values for IrisCvtExStrInH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS ERRUNIMPLEMENTED<br>_ | Not available for 8–bit systems. |
| IRIS ERVALUE<br>_ | The specified I/O translation table name was undefined or did not have<br>an input component. |
| IRIS ERXLATE<br>_ | Input string could not be translated using the specified I/O translation<br>table. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTRUNC<br>_ | Result was truncated because result buffer was too small. |
| IRIS FAILURE<br>_ | Error encountered while trying to build translation data structures (prob-<br>ably not enough partition memory). |
| IRIS SUCCESS<br>_ | Translation completed successfully. |

<a id="BXCI_functions_iris-cvt-exstr-out-a"></a>

### 3.17 IrisCvtExStrOutA

Variants: [**IrisCvtExStrOutW**](#BXCI_functions_iris-cvt-exstr-out-w), [**IrisCvtExStrOutH**](#BXCI_functions_iris-cvt-exstr-out-h)

```
int IrisCvtExStrOutA(IRIS_EXSTRP src, IRIS_ASTRP tbl, IRIS_EXSTRP res)
```

**Arguments**

| src | Address of a IRIS EXSTRP variable that contains the string to be converted.<br>_ |
| --- | --- |
| tbl | The name of the I/O translation table to use to perform the translation (a null string indicates that<br>the default process I/O translation table name should be used). |
| res | Address of a IRIS EXSTRP variable that will contain the result.<br>_ |

**Description**

Translates a string from the 8-bit character string encoding used internally in an older InterSystems 8-bit product to a string with the specified external character set encoding.

**Return Values for IrisCvtExStrOutA**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS ERRUNIMPLEMENTED<br>_ | Not available for Unicode. |
| IRIS ERVALUE<br>_ | The specified I/O translation table name was undefined or did not have<br>an input component. |
| IRIS ERXLATE<br>_ | Input string could not be translated using the specified I/O translation<br>table. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTRUNC<br>_ | Result was truncated because result buffer was too small. |
| IRIS FAILURE<br>_ | Error encountered while trying to build translation data structures (prob-<br>ably not enough partition memory). |
| IRIS SUCCESS<br>_ | Translation completed successfully. |

<a id="BXCI_functions_iris-cvt-exstr-out-w"></a>

### 3.18 IrisCvtExStrOutW

Variants: [**IrisCvtExStrOutA**](#BXCI_functions_iris-cvt-exstr-out-a), [**IrisCvtExStrOutH**](#BXCI_functions_iris-cvt-exstr-out-h)

```
int IrisCvtExStrOutW(IRIS_EXSTRP src, IRISWSTRP tbl, IRIS_EXSTRP res)
```

**Arguments**

| src | Address of a IRIS EXSTRP variable that contains the string to be converted.<br>_ |
| --- | --- |
| tbl | The name of the I/O translation table to use to perform the translation (a null string indicates that<br>the default process I/O translation table name should be used). |
| res | Address of a IRIS EXSTRP variable that will contain the result.<br>_ |

**Description**

Translates a string from the 2–byte Unicode character string encoding used internally in InterSystems IRIS to a string with the specified external character set encoding.

**Return Values for IrisCvtExStrOutW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS ERRUNIMPLEMENTED<br>_ | Not available for 8–bit systems. |
| IRIS ERVALUE<br>_ | The specified I/O translation table name was undefined or did not have<br>an input component. |
| IRIS ERXLATE<br>_ | Input string could not be translated using the specified I/O translation<br>table. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTRUNC<br>_ | Result was truncated because result buffer was too small. |
| IRIS FAILURE<br>_ | Error encountered while trying to build translation data structures (prob-<br>ably not enough partition memory). |
| IRIS SUCCESS<br>_ | Translation completed successfully. |

<a id="BXCI_functions_iris-cvt-exstr-out-h"></a>

### 3.19 IrisCvtExStrOutH

Variants: [**IrisCvtExStrOutA**](#BXCI_functions_iris-cvt-exstr-out-a), [**IrisCvtExStrOutW**](#BXCI_functions_iris-cvt-exstr-out-w)

```
int IrisCvtExStrOutH(IRIS_EXSTRP src, IRISWSTRP tbl, IRIS_EXSTRP res)
```

**Arguments**

| src | Address of a IRIS EXSTRP variable that contains the string to be converted.<br>_ |
| --- | --- |
| tbl | The name of the I/O translation table to use to perform the translation (a null string indicates that<br>the default process I/O translation table name should be used). |
| res | Address of a IRIS EXSTRP variable that will contain the result.<br>_ |

**Description**

Translates a string from the 4–byte Unicode character string encoding used internally in InterSystems IRIS to a string with the specified external character set encoding.

**Return Values for IrisCvtExStrOutH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS ERRUNIMPLEMENTED<br>_ | Not available for 8–bit systems. |
| IRIS ERVALUE<br>_ | The specified I/O translation table name was undefined or did not have<br>an input component. |
| IRIS ERXLATE<br>_ | Input string could not be translated using the specified I/O translation<br>table. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTRUNC<br>_ | Result was truncated because result buffer was too small. |
| IRIS FAILURE<br>_ | Error encountered while trying to build translation data structures (prob-<br>ably not enough partition memory). |
| IRIS SUCCESS<br>_ | Translation completed successfully. |

<a id="BXCI_functions_iris-cvt-in-a"></a>

### 3.20 IrisCvtInA

Variants: [**IrisCvtInW**](#BXCI_functions_iris-cvt-in-w), [**IrisCvtInH**](#BXCI_functions_iris-cvt-in-h)

```
int IrisCvtInA(IRIS_ASTRP src, IRIS_ASTRP tbl, IRIS_ASTRP res)
```

**Arguments**

| src | The string in an external character set encoding to be translated (described using a counted<br>character string buffer). The string should be initialized, for example, by setting the value to the<br>number of blanks representing the maximum number of characters expected as output. |
| --- | --- |
| tbl | The name of the I/O translation table to use to perform the translation (a null string indicates that<br>the default process I/O translation table name should be used). |
| res | Address of a IRIS ASTR variable that will contain the counted 8-bit string result.<br>_ |

**Description**

Translates string with specified external character set encoding to the local 8-bit character string encoding used internally only in 8-bit versions of InterSystems IRIS.

**Return Values for IrisCvtInA**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS ERRUNIMPLEMENTED<br>_ | Not available for Unicode. |
| IRIS ERVALUE<br>_ | The specified I/O translation table name was undefined or did not have<br>an input component. |
| IRIS ERXLATE<br>_ | Input string could not be translated using the specified I/O translation<br>table. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTRUNC<br>_ | Result was truncated because result buffer was too small. |
| IRIS FAILURE<br>_ | Error encountered while trying to build translation data structures (prob-<br>ably not enough partition memory). |
| IRIS SUCCESS<br>_ | Translation completed successfully. |

<a id="BXCI_functions_iris-cvt-in-w"></a>

### 3.21 IrisCvtInW

Variants: [**IrisCvtInA**](#BXCI_functions_iris-cvt-in-a), [**IrisCvtInH**](#BXCI_functions_iris-cvt-in-h)

```
int IrisCvtInW(IRIS_ASTRP src, IRISWSTRP tbl, IRISWSTRP res)
```

**Arguments**

| src | The string in an external character set encoding to be translated (described using the number<br>of bytes required to hold the Unicode string). |
| --- | --- |
| tbl | The name of the I/O translation table to use to perform the translation (a null string indicates that<br>the default process I/O translation table name should be used). |
| res | Address of a IRISWSTR variable that will contain the counted Unicode string result. |

**Description**

Translates string with specified external character set encoding to the Unicode character string encoding used internally in Unicode versions of InterSystems IRIS.

**Return Values for IrisCvtInW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS ERRUNIMPLEMENTED<br>_ | Not available for 8–bit systems. |
| IRIS ERVALUE<br>_ | The specified I/O translation table name was undefined or did not have<br>an input component. |
| IRIS ERXLATE<br>_ | Input string could not be translated using the specified I/O translation<br>table. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTRUNC<br>_ | Result was truncated because result buffer was too small. |
| IRIS FAILURE<br>_ | Error encountered while trying to build translation data structures (prob-<br>ably not enough partition memory). |
| IRIS SUCCESS<br>_ | Translation completed successfully. |

<a id="BXCI_functions_iris-cvt-in-h"></a>

### 3.22 IrisCvtInH

Variants: [**IrisCvtInA**](#BXCI_functions_iris-cvt-in-a), [**IrisCvtInW**](#BXCI_functions_iris-cvt-in-w)

```
int IrisCvtInH(IRIS_ASTRP src, IRISHSTRP tbl, IRISHSTRP res)
```

**Arguments**

| src | The string in an external character set encoding to be translated (described using the number<br>of bytes required to hold the Unicode string). |
| --- | --- |
| tbl | The name of the I/O translation table to use to perform the translation (a null string indicates that<br>the default process I/O translation table name should be used). |
| res | Address of a IRISHSTRP variable that will contain the counted Unicode string result. |

**Description**

Translates string with specified external character set encoding to the Unicode character string encoding used internally in Unicode versions of InterSystems IRIS.

**Return Values for IrisCvtInH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS ERRUNIMPLEMENTED<br>_ | Not available for 8–bit systems. |
| IRIS ERVALUE<br>_ | The specified I/O translation table name was undefined or did not have<br>an input component. |
| IRIS ERXLATE<br>_ | Input string could not be translated using the specified I/O translation<br>table. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTRUNC<br>_ | Result was truncated because result buffer was too small. |
| IRIS FAILURE<br>_ | Error encountered while trying to build translation data structures (prob-<br>ably not enough partition memory). |
| IRIS SUCCESS<br>_ | Translation completed successfully. |

<a id="BXCI_functions_iris-cvt-out-a"></a>

### 3.23 IrisCvtOutA

Variants: [**IrisCvtOutW**](#BXCI_functions_iris-cvt-out-w), [**IrisCvtOutH**](#BXCI_functions_iris-cvt-out-h)

```
int IrisCvtOutA(IRIS_ASTRP src, IRIS_ASTRP tbl, IRIS_ASTRP res)
```

**Arguments**

| src | The string in the local 8-bit character string encoding used internally in the InterSystems IRIS 8-<br>bit product (if a NULL pointer is passed, InterSystems IRIS will use the result from the last call<br>to IrisEvalA or IrisEvalW). |
| --- | --- |
| tbl | The name of the I/O translation table to use to perform the translation (a null string indicates that<br>the default process I/O translation table name should be used). |
| res | Address of a IRIS ASTR variable that will contain the result in the target external character set<br>_<br>encoding (described using a counted 8-bit character string buffer). |

**Description**

Translates a string from the local 8-bit character string encoding used internally in the InterSystems IRIS 8-bit product to a string with the specified external character set encoding. (This is only available with 8-bit versions of InterSystems IRIS.)

**Return Values for IrisCvtOutA**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS ERRUNIMPLEMENTED<br>_ | Not available for Unicode. |
| IRIS ERVALUE<br>_ | The specified I/O translation table name was undefined or did not have<br>an input component. |
| IRIS ERXLATE<br>_ | Input string could not be translated using the specified I/O translation<br>table. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTRUNC<br>_ | Result was truncated because result buffer was too small. |
| IRIS FAILURE<br>_ | Error encountered while trying to build translation data structures (prob-<br>ably not enough partition memory). |
| IRIS SUCCESS<br>_ | Translation completed successfully. |

<a id="BXCI_functions_iris-cvt-out-w"></a>

### 3.24 IrisCvtOutW

Variants: [**IrisCvtOutA**](#BXCI_functions_iris-cvt-out-a), [**IrisCvtOutH**](#BXCI_functions_iris-cvt-out-h)

```
int IrisCvtOutW(IRISWSTRP src, IRISWSTRP tbl, IRIS_ASTRP res)
```

**Arguments**

| src | The string in the Unicode character string encoding used internally in the InterSystems IRIS<br>Unicode product (if a NULL pointer is passed, InterSystems IRIS will use the result from the last<br>call to IrisEvalA or IrisEvalW). |
| --- | --- |
| tbl | The name of the I/O translation table to use to perform the translation (a null string indicates that<br>the default process I/O translation table name should be used). |
| res | Address of a IRIS ASTR variable that will contain the result in the target external character set<br>_<br>encoding (described using a counted 8-bit character string buffer). |

**Description**

Translates a string from the Unicode character string encoding used internally in Unicode versions of InterSystems IRIS to a string with the specified external character set encoding. (This is only available with Unicode versions of InterSystems IRIS.)

**Return Values for IrisCvtOutW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS ERRUNIMPLEMENTED<br>_ | Not available for 8–bit systems. |
| IRIS ERVALUE<br>_ | The specified I/O translation table name was undefined or did not have<br>an input component. |
| IRIS ERXLATE<br>_ | Input string could not be translated using the specified I/O translation<br>table. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTRUNC<br>_ | Result was truncated because result buffer was too small. |
| IRIS FAILURE<br>_ | Error encountered while trying to build translation data structures (prob-<br>ably not enough partition memory). |
| IRIS SUCCESS<br>_ | Translation completed successfully. |

<a id="BXCI_functions_iris-cvt-out-h"></a>

### 3.25 IrisCvtOutH

Variants: [**IrisCvtOutA**](#BXCI_functions_iris-cvt-out-a), [**IrisCvtOutW**](#BXCI_functions_iris-cvt-out-w)

```
int IrisCvtOutH(IRISHSTRP src, IRISHSTRP tbl, IRIS_ASTRP res)
```

**Arguments**

| src | The string in the Unicode character string encoding used internally in the InterSystems IRIS<br>Unicode product (if a NULL pointer is passed, InterSystems IRIS will use the result from the last<br>call to IrisEvalA or IrisEvalW). |
| --- | --- |
| tbl | The name of the I/O translation table to use to perform the translation (a null string indicates that<br>the default process I/O translation table name should be used). |
| res | Address of a IRIS ASTR variable that will contain the result in the target external character set<br>_<br>encoding (described using a counted 8-bit character string buffer). |

**Description**

Translates a string from the Unicode character string encoding used internally in Unicode versions of InterSystems IRIS to a string with the specified external character set encoding. (This is only available with Unicode versions of InterSystems IRIS.)

**Return Values for IrisCvtOutH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS ERRUNIMPLEMENTED<br>_ | Not available for 8–bit systems. |
| IRIS ERVALUE<br>_ | The specified I/O translation table name was undefined or did not have<br>an input component. |
| IRIS ERXLATE<br>_ | Input string could not be translated using the specified I/O translation<br>table. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTRUNC<br>_ | Result was truncated because result buffer was too small. |
| IRIS FAILURE<br>_ | Error encountered while trying to build translation data structures (prob-<br>ably not enough partition memory). |
| IRIS SUCCESS<br>_ | Translation completed successfully. |

<a id="BXCI_functions_iris-do-fun"></a>

### 3.26 IrisDoFun

```
int IrisDoFun(unsigned int flags, int narg)
```

**Arguments**

| flags | Routine flags from IrisPushRtn[XW] |
| --- | --- |
| narg | Number of call arguments pushed onto the argument stack.Target must have a (possibly empty)<br>formal parameter list. |

**Description**

Performs a routine call (special case).

**Return Values for IrisDoFun**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS FAILURE<br>_ | Internal consistency error. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-do-rtn"></a>

### 3.27 IrisDoRtn

```
int IrisDoRtn(unsigned int flags, int narg)
```

**Arguments**

| flags | Routine flags from IrisPushRtn[XW] |
| --- | --- |
| narg | Number of call arguments pushed onto the argument stack. If zero, target must not have a formal<br>parameter list. |

**Description**

Performs a routine call.

**Return Values for IrisDoRtn**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS FAILURE<br>_ | Internal consistency error. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-end"></a>

### 3.28 IrisEnd

```
int IrisEnd()
```

**Description**

Terminates an InterSystems IRIS process. If there is a broken connection, it also performs clean-up operations.

**Return Values for IrisEnd**

| IRIS FAILURE<br>_ | Returns if called from a $ZF function (rather than from within a Callin exe-<br>cutable). |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS SUCCESS<br>_ | InterSystems IRIS session terminated/cleaned up. |

**IrisEnd** can also return any of the InterSystems IRIS error codes.

**Example**

```
rc = IrisEnd();
```

<a id="BXCI_functions_iris-end-all"></a>

### 3.29 IrisEndAll

```
int IrisEndAll()
```

**Description**

Disconnects all threads in a threaded Callin environment, then schedules the threads for termination and waits until they are done.

**Return Values for IrisEndAll**

IRIS_SUCCESS InterSystems IRIS session terminated/cleaned up.

**Example**

```
rc = IrisEndAll();
```

<a id="BXCI_functions_iris-error-a"></a>

### 3.30 IrisErrorA

Variants: [**IrisErrorW**](#BXCI_functions_iris-error-w), [**IrisErrorH**](#BXCI_functions_iris-error-h)

```
int IrisErrorA(IRIS_ASTRP msg, IRIS_ASTRP src, int * offp)
```

**Arguments**

| msg | The error message or the address of a variable to receive the error message. |
| --- | --- |
| src | The source string for the error or the address of a variable to receive the source string the error<br>message. |
| offp | An integer that specifies the offset to location in errsrc or the address of an integer to receive<br>the offset to the source string the error message. |

**Description**

Returns the most recent error message, its associated source string, and the offset to where in the source string the error occurred.

**Return Values for IrisErrorA**

| IRIS CONBROKEN<br>_ | Connection has been broken. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTOOSMALL<br>_ | The length of the return value for either errmsg or errsrc was not of the<br>valid size. |
| IRIS SUCCESS<br>_ | Connection formed. |

**Example**

```
IRIS_ASTR errmsg;
IRIS_ASTR srcline;
int offset;
errmsg.len = 50;
srcline.len = 100;
if ((rc = IrisErrorA(&errmsg, &srcline, &offset)) != IRIS_SUCCESS)
printf("\r\nfailed to display error - rc = %d",rc);
```

<a id="BXCI_functions_iris-error-h"></a>

### 3.31 IrisErrorH

Variants: [**IrisErrorA**](#BXCI_functions_iris-error-a), [**IrisErrorW**](#BXCI_functions_iris-error-w)

```
int IrisErrorH(IRISHSTRP msg, IRISHSTRP src, int * offp)
```

**Arguments**

| msg | The error message or the address of a variable to receive the error message. |
| --- | --- |
| src | The source string for the error or the address of a variable to receive the source string the error<br>message. |
| offp | The offset to location in errsrc or the address of an integer to receive the offset to the source<br>string the error message. |

**Description**

Returns the most recent error message, its associated source string, and the offset to where in the source string the error occurred.

**Return Values for IrisErrorH**

| IRIS CONBROKEN<br>_ | Connection has been broken. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTOOSMALL<br>_ | The length of the return value for either errmsg or errsrc was not of the<br>valid size. |
| IRIS SUCCESS<br>_ | Connection formed. |

**Example**

```
IRISHSTRP errmsg;
IRISHSTRP srcline;
int offset;
errmsg.len = 50;
srcline.len = 100;
if ((rc = IrisErrorH(&errmsg, &srcline, &offset)) != IRIS_SUCCESS)
printf("\r\nfailed to display error - rc = %d",rc);
```

<a id="BXCI_functions_iris-error-w"></a>

### 3.32 IrisErrorW

Variants: [**IrisErrorA**](#BXCI_functions_iris-error-a), [**IrisErrorH**](#BXCI_functions_iris-error-h)

```
int IrisErrorW(IRISWSTRP msg, IRISWSTRP src, int * offp)
```

**Arguments**

| msg | The error message or the address of a variable to receive the error message. |
| --- | --- |
| src | The source string for the error or the address of a variable to receive the source string the error<br>message. |
| offp | The offset to location in errsrc or the address of an integer to receive the offset to the source<br>string the error message. |

**Description**

Returns the most recent error message, its associated source string, and the offset to where in the source string the error occurred.

**Return Values for IrisErrorW**

| IRIS CONBROKEN<br>_ | Connection has been broken. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTOOSMALL<br>_ | The length of the return value for either errmsg or errsrc was not of the<br>valid size. |
| IRIS SUCCESS<br>_ | Connection formed. |

**Example**

```
IRISWSTRP errmsg;
IRISWSTRP srcline;
int offset;
errmsg.len = 50;
srcline.len = 100;
if ((rc = IrisErrorW(&errmsg, &srcline, &offset)) != IRIS_SUCCESS)
printf("\r\nfailed to display error - rc = %d",rc);
```

<a id="BXCI_functions_iris-errxlate-a"></a>

### 3.33 IrisErrxlateA

Variants: [**IrisErrxlateW**](#BXCI_functions_iris-errxlate-w), [**IrisErrxlateH**](#BXCI_functions_iris-errxlate-h)

```
int IrisErrxlateA(int code, IRIS_ASTRP rbuf)
```

**Arguments**

| code | The error code. |
| --- | --- |
| rbuf | Address of a IRIS ASTR variable to contain the InterSystems IRIS error string. The len field<br>_<br>should be loaded with the maximum string size that can be returned. |

**Description**

Translates error code *code* into an InterSystems IRIS error string, and writes that string into the structure pointed to by *rbuf*

**Return Values for IrisErrxlateA**

| IRIS ERUNKNOWN<br>_ | The specified code is less than 1 (in the range of the Callin interface errors)<br>or is above the largest InterSystems IRIS error number. |
| --- | --- |
| IRIS RETTRUNC<br>_ | The associated error string was truncated to fit in the allocated area. |
| IRIS SUCCESS<br>_ | Connection formed. |

**Example**

```
IRIS_ASTR retval; /* define variable retval */
retval.len = 30; /* maximum return length of string */
rc = IrisErrxlateA(IRIS_ERSTORE,&retval);
```

<a id="BXCI_functions_iris-errxlate-h"></a>

### 3.34 IrisErrxlateH

Variants: [**IrisErrxlateA**](#BXCI_functions_iris-errxlate-a), [**IrisErrxlateW**](#BXCI_functions_iris-errxlate-w)

```
int IrisErrxlateH(int code, IRISHSTRP rbuf)
```

**Arguments**

| code | The error code. |
| --- | --- |
| rbuf | Address of a IRISHSTRP variable to contain the InterSystems IRIS error string. The len field<br>should be loaded with the maximum string size that can be returned. |

**Description**

Translates error code *code* into an InterSystems IRIS error string, and writes that string into the structure pointed to by *rbuf*

**Return Values for IrisErrxlateH**

| IRIS ERUNKNOWN<br>_ | The specified code is less than 1 (in the range of the Callin interface errors)<br>or is above the largest InterSystems IRIS error number. |
| --- | --- |
| IRIS RETTRUNC<br>_ | The associated error string was truncated to fit in the allocated area. |
| IRIS SUCCESS<br>_ | Connection formed. |

**Example**

```
IRISHSTR retval; /* define variable retval */
retval.len = 30; /* maximum return length of string */
rc = IrisErrxlateH(IRIS_ERSTORE,&retval);
```

<a id="BXCI_functions_iris-errxlate-w"></a>

### 3.35 IrisErrxlateW

Variants: [**IrisErrxlateA**](#BXCI_functions_iris-errxlate-a), [**IrisErrxlateH**](#BXCI_functions_iris-errxlate-h)

```
int IrisErrxlateW(int code, IRISWSTRP rbuf)
```

**Arguments**

| code | The error code. |
| --- | --- |
| rbuf | Address of a IRISWSTR variable to contain the InterSystems IRIS error string. The len field<br>should be loaded with the maximum string size that can be returned. |

**Description**

Translates error code *code* into an InterSystems IRIS error string, and writes that string into the structure pointed to by *rbuf*

**Return Values for IrisErrxlateW**

| IRIS ERUNKNOWN<br>_ | The specified code is less than 1 (in the range of the Callin interface errors)<br>or is above the largest InterSystems IRIS error number. |
| --- | --- |
| IRIS RETTRUNC<br>_ | The associated error string was truncated to fit in the allocated area. |
| IRIS SUCCESS<br>_ | Connection formed. |

**Example**

```
IRISWSTR retval; /* define variable retval */
retval.len = 30; /* maximum return length of string */
rc = IrisErrxlateW(IRIS_ERSTORE,&retval);
```

<a id="BXCI_functions_iris-eval-a"></a>

### 3.36 IrisEvalA

Variants: [**IrisEvalW**](#BXCI_functions_iris-eval-w), [**IrisEvalH**](#BXCI_functions_iris-eval-h)

```
int IrisEvalA(IRIS_ASTRP volatile expr)
```

**Arguments**

*expr* The address of a IRIS_ASTR variable.

**Description**

Evaluates a string as if it were an InterSystems IRIS expression and places the return value in memory for further processing by **IrisType** and **IrisConvert**.

If **IrisEvalA** completes successfully, it sets a flag that allows calls to **IrisType** and **IrisConvert** to complete. These functions are used to process the item returned from **IrisEvalA**.

> [!CAUTION]
> The next call to **IrisEvalA**, **IrisExecuteA**, or **IrisEnd** will overwrite the existing return value.

**Return Values for IrisEvalA**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error condition or RESJOB. |
| --- | --- |
| IRIS ERSYSTEM<br>_ | Either InterSystems IRIS generated a <SYSTEM> error, or if called from<br>a $ZF function, an internal counter may be out of sync. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS STRTOOLONG<br>_ | String is too long. |
| IRIS SUCCESS<br>_ | String evaluated successfully. |

IrisEvalA can also return any of the InterSystems IRIS error codes.

**Example**

```
int rc;
IRIS_ASTR retval;
IRIS_ASTR expr;
strcpy(expr.str, "\"Record\"_^Recnum_\" = \"_$$^GetRec(^Recnum)");
expr.len = strlen(expr.str);
rc = IrisEvalA(&expr);
if (rc == IRIS_SUCCESS)
    rc = IrisConvert(IRIS_ASTRING,&retval);
```

<a id="BXCI_functions_iris-eval-h"></a>

### 3.37 IrisEvalH

Variants: [**IrisEvalA**](#BXCI_functions_iris-eval-a), [**IrisEvalW**](#BXCI_functions_iris-eval-w)

```
int IrisEvalH(IRISHSTRP volatile expr)
```

**Arguments**

*expr* The address of a IRISHSTRP variable.

**Description**

Evaluates a string as if it were an InterSystems IRIS expression and places the return value in memory for further processing by **IrisType** and **IrisConvert**.

If **IrisEvalH** completes successfully, it sets a flag that allows calls to **IrisType** and **IrisConvert** to complete. These functions are used to process the item returned from **IrisEvalA**.

> [!CAUTION]
> The next call to **IrisEvalH**, **IrisExecuteH**, or **IrisEnd** will overwrite the existing return value.

**Return Values for IrisEvalH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error condition or RESJOB. |
| --- | --- |
| IRISW ERSYSTEM<br>_ | Either InterSystems IRIS generated a <SYSTEM> error, or if called from<br>a $ZF function, an internal counter may be out of sync. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS STRTOOLONG<br>_ | String is too long. |
| IRIS SUCCESS<br>_ | String evaluated successfully. |

IrisEvalH can also return any of the InterSystems IRIS error codes.

**Example**

```
int rc;
IRISHSTRP retval;
IRISHSTRP expr;
strcpy(expr.str, "\"Record\"_^Recnum_\" = \"_$$^GetRec(^Recnum)");
expr.len = strlen(expr.str);
rc = IrisEvalH(&expr);
if (rc == IRIS_SUCCESS)
    rc = IrisConvert(ING,&retval);
```

<a id="BXCI_functions_iris-eval-w"></a>

### 3.38 IrisEvalW

Variants: [**IrisEvalA**](#BXCI_functions_iris-eval-a), [**IrisEvalH**](#BXCI_functions_iris-eval-h)

```
int IrisEvalW(IRISWSTRP volatile expr)
```

**Arguments**

*expr* The address of a IRISWSTR variable.

**Description**

Evaluates a string as if it were an InterSystems IRIS expression and places the return value in memory for further processing by **IrisType** and **IrisConvert**.

If **IrisEvalW** completes successfully, it sets a flag that allows calls to **IrisType** and **IrisConvert** to complete. These functions are used to process the item returned from **IrisEvalA**.

> [!CAUTION]
> The next call to **IrisEvalW**, **IrisExecuteW**, or **IrisEnd** will overwrite the existing return value.

**Return Values for IrisEvalW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error condition or RESJOB. |
| --- | --- |
| IRISHW ERSYSTEM<br>_ | Either InterSystems IRIS generated a <SYSTEM> error, or if called from<br>a $ZF function, an internal counter may be out of sync. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS STRTOOLONG<br>_ | String is too long. |
| IRIS SUCCESS<br>_ | String evaluated successfully. |

IrisEvalW can also return any of the InterSystems IRIS error codes.

**Example**

```
int rc;
IRISWSTR retval;
IRISWSTR expr;
```

```
strcpy(expr.str, "\"Record\"_^Recnum_\" = \"_$$^GetRec(^Recnum)");
expr.len = strlen(expr.str);
rc = IrisEvalW(&expr);
if (rc == IRIS_SUCCESS)
    rc = IrisConvert(ING,&retval);
```

<a id="BXCI_functions_iris-execute-a"></a>

### 3.39 IrisExecuteA

Variants: [**IrisExecuteW**](#BXCI_functions_iris-execute-w), [**IrisExecuteH**](#BXCI_functions_iris-execute-h)

```
int IrisExecuteA(IRIS_ASTRP volatile cmd)
```

**Arguments**

*cmd* The address of a IRIS_ASTR variable.

**Description**

Executes the command *string* as if it were typed in the Terminal.

> [!CAUTION]
> The next call to **IrisEvalA**, **IrisExecuteA**, or **IrisEnd** will overwrite the existing return value.

**Return Values for IrisExecuteA**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error condition or RESJOB. |
| --- | --- |
| IRIS ERSYSTEM<br>_ | Either ObjectScript generated a <SYSTEM> error, or if called from a $ZF<br>function, an internal counter may be out of sync. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS STRTOOLONG<br>_ | String is too long. |
| IRIS SUCCESS<br>_ | String executed successfully. |

IrisExecuteA can also return any of the InterSystems IRIS error codes.

**Example**

```
int rc;
IRIS_ASTR command;
sprintf(command.str,"set $namespace = \"USER\""); /* changes namespace */
command.len = strlen(command.str);
rc = IrisExecuteA(&command);
```

<a id="BXCI_functions_iris-execute-h"></a>

### 3.40 IrisExecuteH

Variants: [**IrisExecuteA**](#BXCI_functions_iris-execute-a), [**IrisExecuteW**](#BXCI_functions_iris-execute-w)

```
int IrisExecuteH(IRISHSTRP volatile cmd)
```

**Arguments**

*cmd* The address of a IRIS_ASTR variable.

**Description**

Executes the command *string* as if it were typed in the Terminal.

If **IrisExecuteH** completes successfully, it sets a flag that allows calls to **IrisType** and **IrisConvert** to complete. These functions are used to process the item returned from **IrisEvalH**.

> [!CAUTION]
> The next call to **IrisEvalH**, **IrisExecuteH**, or **IrisEnd** will overwrite the existing return value.

**Return Values for IrisExecuteH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error condition or RESJOB. |
| --- | --- |
| IRIS ERSYSTEM<br>_ | Either ObjectScript generated a <SYSTEM> error, or if called from a $ZF<br>function, an internal counter may be out of sync. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS STRTOOLONG<br>_ | String is too long. |
| IRIS SUCCESS<br>_ | String executed successfully. |

IrisExecuteH can also return any of the InterSystems IRIS error codes.

**Example**

```
int rc;
unsigned short zname[] = {'Z','N',' ','"','U','S','E','R','"'};
IRISHSTRP pcommand;
pcommand.str = zname;
pcommand.len = sizeof(zname) / sizeof(unsigned short);
rc = IrisExecuteH(pcommand);
```

<a id="BXCI_functions_iris-execute-w"></a>

### 3.41 IrisExecuteW

Variants: [**IrisExecuteA**](#BXCI_functions_iris-execute-a), [**IrisExecuteH**](#BXCI_functions_iris-execute-h)

```
int IrisExecuteW(IRISWSTRP volatile cmd)
```

**Arguments**

*cmd* The address of a IRIS_ASTR variable.

**Description**

Executes the command *string* as if it were typed in the Terminal.

If **IrisExecuteW** completes successfully, it sets a flag that allows calls to **IrisType** and **IrisConvert** to complete. These functions are used to process the item returned from **IrisEvalW**.

> [!CAUTION]
> The next call to **IrisEvalW**, **IrisExecuteW**, or **IrisEnd** will overwrite the existing return value.

**Return Values for IrisExecuteW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error condition or RESJOB. |
| --- | --- |
| IRIS ERSYSTEM<br>_ | Either ObjectScript generated a <SYSTEM> error, or if called from a $ZF<br>function, an internal counter may be out of sync. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS STRTOOLONG<br>_ | String is too long. |
| IRIS SUCCESS<br>_ | String executed successfully. |

IrisExecuteW can also return any of the InterSystems IRIS error codes.

**Example**

```
int rc;
unsigned short zname[] = {'Z','N',' ','"','U','S','E','R','"'};
IRISWSTRP pcommand;
pcommand.str = zname;
pcommand.len = sizeof(zname) / sizeof(unsigned short);
rc = IrisExecuteW(pcommand);
```

<a id="BXCI_functions_iris-execute-args"></a>

### 3.42 IrisExecuteArgs

```
int IrisExecuteArgs(int numargs)
```

**Arguments**

*numargs* Number of arguments pushed onto the stack.

**Description**

Executes a command string with arguments. The command string must have been pushed onto the argument stack with normal push string functions, followed by pushing the arguments. The number of arguments may be 0.

**Return Values for IrisExecuteArgs**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS BADARG<br>_ | Invalid call argument. |
| IRIS STRTOOLONG<br>_ | String is too long. |
| IRIS FAILURE<br>_ | An unexpected error has occurred. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-exstr-kill"></a>

### 3.43 IrisExStrKill

```
int IrisExStrKill(IRIS_EXSTRP obj)
```

**Arguments**

*obj* Pointer to the string.

**Description**

Releases the storage associated with an EXSTR string.

**Return Values for IrisExStrKill**

| IRIS ERUNIMPLEMENTED<br>_ | String is undefined. |
| --- | --- |
| IRIS SUCCESS<br>_ | String storage has been released. |

<a id="BXCI_functions_iris-exstr-new"></a>

### 3.44 IrisExStrNew

Variants: [**IrisExStrNewW**](#BXCI_functions_iris-exstr-new-w), [**IrisExStrNewH**](#BXCI_functions_iris-exstr-new-h)

```
unsigned char * IrisExStrNew(IRIS_EXSTRP zstr, int size)
```

**Arguments**

| zstr | Pointer to a IRIS EXSTR string descriptor.<br>_ |
| --- | --- |
| size | Number of 8–bit characters to allocate. |

**Description**

Allocates the requested amount of storage for a string, and fills in the EXSTR structure with the length and a pointer to the value field of the structure.

**Return Values for IrisExStrNew**

Returns a pointer to the allocated string, or NULL if no string was allocated.

<a id="BXCI_functions_iris-exstr-new-w"></a>

### 3.45 IrisExStrNewW

Variants: [**IrisExStrNew**](#BXCI_functions_iris-exstr-new), [**IrisExStrNewH**](#BXCI_functions_iris-exstr-new-h)

```
unsigned short * IrisExStrNewW(IRIS_EXSTRP zstr, int size)
```

**Arguments**

| zstr | Pointer to a IRIS EXSTR string descriptor.<br>_ |
| --- | --- |
| size | Number of 2–byte characters to allocate. |

**Description**

Allocates the requested amount of storage for a string, and fills in the EXSTR structure with the length and a pointer to the value field of the structure.

**Return Values for IrisExStrNewW**

Returns a pointer to the allocated string, or NULL if no string was allocated.

<a id="BXCI_functions_iris-exstr-new-h"></a>

### 3.46 IrisExStrNewH

Variants: [**IrisExStrNew**](#BXCI_functions_iris-exstr-new), [**IrisExStrNewW**](#BXCI_functions_iris-exstr-new-w)

```
unsigned short * IrisExStrNewH(IRIS_EXSTRP zstr, int size)
```

**Arguments**

| zstr | Pointer to a IRIS EXSTR string descriptor.<br>_ |
| --- | --- |
| size | Number of 4–byte characters to allocate. |

**Description**

Allocates the requested amount of storage for a string, and fills in the EXSTR structure with the length and a pointer to the value field of the structure.

**Return Values for IrisExStrNewH**

Returns a pointer to the allocated string, or NULL if no string was allocated.

<a id="BXCI_functions_iris-ext-fun"></a>

### 3.47 IrisExtFun

```
int IrisExtFun(unsigned int flags, int narg)
```

**Arguments**

| flags | Routine flags from IrisPushFunc[XW]. |
| --- | --- |
| narg | Number of call arguments pushed onto the argument stack. |

**Description**

Performs an extrinsic function call where the return value is pushed onto the argument stack.

**Return Values for IrisExtFun**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS FAILURE<br>_ | Internal consistency error. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-get-property"></a>

### 3.48 IrisGetProperty

```
int IrisGetProperty()
```

**Description**

Obtains the value of the property defined by **IrisPushProperty**. The value is pushed onto the argument stack.

**Return Values for IrisGetProperty**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-global-data"></a>

### 3.49 IrisGlobalData

```
int IrisGlobalData(int narg, int valueflag)
```

**Arguments**

| narg | Number of call arguments pushed onto the argument stack. |
| --- | --- |
| valueflag | Indicates whether the data value, if there is one, should be returned. |

**Description**

Performs a $Data on the specified global.

**Return Values for IrisGlobalData**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS ERPROTECT<br>_ | Protection violation. |
| IRIS ERUNDEF<br>_ | Node has no associated value. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-global-get"></a>

### 3.50 IrisGlobalGet

```
int IrisGlobalGet(int narg, int flag)
```

**Arguments**

| narg | Number of subscript expressions pushed onto the argument stack. |
| --- | --- |
| flag | Indicates behavior when global reference is undefined:<br>• 0 — returns IRIS ERUNDEF<br>_<br>• 1 — returns IRIS SUCCESS but the return value is an empty string.<br>_ |

**Description**

Obtains the value of the global reference defined by **IrisPushGlobal** and any subscripts. The node value is pushed onto the argument stack.

**Return Values for IrisGlobalGet**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS ERPROTECT<br>_ | Protection violation. |
| IRIS ERUNDEF<br>_ | Node has no associated value. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-global-get-binary"></a>

### 3.51 IrisGlobalGetBinary

```
int IrisGlobalGetBinary(int numsub, int flag, int *plen, Callin_char_t **pbuf)
```

**Arguments**

| numsub | Number of subscript expressions pushed onto the argument stack. |
| --- | --- |
| flag | Indicates behavior when global reference is undefined:<br>• 0 — returns IRIS ERUNDEF<br>_<br>• 1 — returns IRIS SUCCESS but the return value is an empty string.<br>_ |
| plen | Pointer to length of buffer. |
| pbuf | Pointer to buffer pointer. |

**Description**

Obtains the value of the global reference defined by [**IrisPushGlobal**](#BXCI_functions_iris-push-global)[[**W**](#BXCI_functions_iris-push-global-w)][[**H**](#BXCI_functions_iris-push-global-h)] and any subscripts, and also tests to make sure that the result is a binary string that will fit in the provided buffer. The node value is pushed onto the argument stack.

**Return Values for IrisGlobalGetBinary**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS ERPROTECT<br>_ | Protection violation. |
| IRIS ERUNDEF<br>_ | Node has no associated value. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-global-increment"></a>

### 3.52 IrisGlobalIncrement

```
int IrisGlobalIncrement(int narg)
```

**Arguments**

*narg* Number of call arguments pushed onto the argument stack.

**Description**

Performs a $INCREMENT and returns the result on top of the stack.

**Return Values for IrisGlobalIncrement**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS ERPROTECT<br>_ | Protection violation. |
| IRIS ERUNDEF<br>_ | Node has no associated value. |
| IRIS ERMAXINCR<br>_ | MAXINCREMENT system error |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-global-kill"></a>

### 3.53 IrisGlobalKill

```
int IrisGlobalKill(int narg, int nodeonly)
```

**Arguments**

| narg | Number of call arguments pushed onto the argument stack. |
| --- | --- |
| nodeonly | A value of 1 indicates that only the specified node should be killed. When the value is 0, the<br>entire specified global tree is killed. |

**Description**

Performs a ZKILL on a global node or tree.

**Return Values for IrisGlobalKill**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS ERPROTECT<br>_ | Protection violation. |
| IRIS ERUNDEF<br>_ | Node has no associated value. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-global-order"></a>

### 3.54 IrisGlobalOrder

```
int IrisGlobalOrder(int narg, int dir, int valueflag)
```

**Arguments**

| narg | Number of call arguments pushed onto the argument stack. |
| --- | --- |
| dir | Direction for the $Order is 1 for forward, -1 for reverse. |
| valueflag | Indicates whether the data value, if there is one, should be returned. |

**Description**

Performs a $Order on the specified global.

**Return Values for IrisGlobalOrder**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS ERPROTECT<br>_ | Protection violation. |
| IRIS ERUNDEF<br>_ | Node has no associated value. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-global-query"></a>

### 3.55 IrisGlobalQuery

```
int IrisGlobalQuery(int narg, int dir, int valueflag)
```

**Arguments**

| narg | Number of call arguments pushed onto the argument stack. |
| --- | --- |
| dir | Direction for the $Query is 1 for forward, -1 for reverse. |
| valueflag | Indicates whether the data value, if there is one, should be returned. |

**Description**

Performs a $Query on the specified global.

**Return Values for IrisGlobalQuery**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS ERPROTECT<br>_ | Protection violation. |
| IRIS ERUNDEF<br>_ | Node has no associated value. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-global-release"></a>

### 3.56 IrisGlobalRelease

```
int IrisGlobalRelease( )
```

**Description**

Release ownership of a retained global buffer, if one exists.

**Return Values for IrisGlobalRelease**

IRIS_SUCCESS The operation was successful.

<a id="BXCI_functions_iris-global-set"></a>

### 3.57 IrisGlobalSet

```
int IrisGlobalSet(int narg)
```

**Arguments**

*narg* Number of subscript expressions pushed onto the argument stack.

**Description**

Stores the value of the global reference defined by **IrisPushGlobal** and any subscripts. The node value must be pushed onto the argument stack before this call.

**Return Values for IrisGlobalSet**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-increment-count-oref"></a>

### 3.58 IrisIncrementCountOref

```
int IrisIncrementCountOref(unsigned int oref)
```

**Arguments**

*oref* Object reference.

**Description**

Increments the system reference counter for an OREF.

**Return Values for IrisIncrementCountOref**

| IRIS ERBADOREF<br>_ | Invalid OREF. |
| --- | --- |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-invoke-class-method"></a>

### 3.59 IrisInvokeClassMethod

```
int IrisInvokeClassMethod(int narg)
```

**Arguments**

*narg* Number of call arguments pushed onto the argument stack.

**Description**

Executes the class method call defined by **IrisPushClassMethod[W]** and any arguments. The return value is pushed onto the argument stack.

**Return Values for IrisInvokeClassMethod**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-invoke-method"></a>

### 3.60 IrisInvokeMethod

```
int IrisInvokeMethod(int narg)
```

**Arguments**

*narg* Number of call arguments pushed onto the argument stack.

**Description**

Executes the instance method call defined by **IrisPushMethod[W]** and any arguments pushed onto the argument stack.

**Return Values for IrisInvokeMethod**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-oflush"></a>

### 3.61 IrisOflush

```
int IrisOflush()
```

**Description**

Flushes any pending output.

**Return Values for IrisOflush**

| IRIS FAILURE<br>_ | Returns if called from a $ZF function (rather than from within a Callin exe-<br>cutable). |
| --- | --- |
| IRIS SUCCESS<br>_ | Control function performed. |

<a id="BXCI_functions_iris-pop"></a>

### 3.62 IrisPop

```
int IrisPop(void ** arg)
```

**Arguments**

*arg* Pointer to argument stack entry.

**Description**

Pops a value off argument stack.

**Return Values for IrisPop**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-pop-cvt-w"></a>

### 3.63 IrisPopCvtW

Variants: [**IrisPopCvtH**](#BXCI_functions_iris-pop-cvt-h)

```
int IrisPopCvtW(int * lenp, unsigned short ** strp)
```

**Arguments**

| lenp | Pointer to length of string. |
| --- | --- |
| strp | Pointer to string pointer. |

**Description**

*Deprecated:* The long string function [**IrisPopExStrCvtW**](#BXCI_functions_iris-pop-exstr-cvt-w) should be used for all strings.

Pops a local 8-bit string off argument stack and translates it to 2–byte Unicode. Identical to **IrisPopStrW** in Unicode environments.

**Return Values for IrisPopCvtW**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-pop-cvt-h"></a>

### 3.64 IrisPopCvtH

Variants: [**IrisPopCvtW**](#BXCI_functions_iris-pop-cvt-w)

```
int IrisPopCvtH(int * lenp, wchar_t ** strp)
```

**Arguments**

| lenp | Pointer to length of string. |
| --- | --- |
| strp | Pointer to string pointer. |

**Description**

Pops a local 8-bit string off argument stack and translates it to 4–byte Unicode. Identical to **IrisPopStrH** in Unicode environments.

**Return Values for IrisPopCvtH**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-pop-dbl"></a>

### 3.65 IrisPopDbl

```
int IrisPopDbl(double * nump)
```

**Arguments**

*nump* Pointer to double value.

**Description**

Pops a value off argument stack and converts it to a double.

**Return Values for IrisPopDbl**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-pop-exstr"></a>

### 3.66 IrisPopExStr

Variants: [**IrisPopExStrW**](#BXCI_functions_iris-pop-exstr-w), [**IrisPopExStrH**](#BXCI_functions_iris-pop-exstr-h)

```
int IrisPopExStr(IRIS_EXSTRP sstrp)
```

**Arguments**

*sstrp* Pointer to standard string pointer.

**Description**

Pops a value off argument stack and converts it to a string in local 8–bit encoding.

**Return Values for IrisPopExStr**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS SUCCESS<br>_ | The operation was successful. |
| IRIS EXSTR INUSE<br>_ _ | Returned if sstrp has not been initialized to NULL. |

<a id="BXCI_functions_iris-pop-exstr-w"></a>

### 3.67 IrisPopExStrW

Variants: [**IrisPopExStr**](#BXCI_functions_iris-pop-exstr), [**IrisPopExStrH**](#BXCI_functions_iris-pop-exstr-h)

```
int IrisPopExStrW(IRIS_EXSTRP sstrp)
```

**Arguments**

*sstrp* Pointer to standard string pointer.

**Description**

Pops a value off argument stack and converts it to a 2–byte Unicode string.

**Return Values for IrisPopExStrW**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| IRIS EXSTR INUSE<br>_ _ | Returned if sstrp has not been initialized to NULL. |

<a id="BXCI_functions_iris-pop-exstr-h"></a>

### 3.68 IrisPopExStrH

Variants: [**IrisPopExStr**](#BXCI_functions_iris-pop-exstr), [**IrisPopExStrW**](#BXCI_functions_iris-pop-exstr-w)

```
int IrisPopExStrH(IRIS_EXSTRP sstrp)
```

**Arguments**

*sstrp* Pointer to standard string pointer.

**Description**

Pops a value off argument stack and converts it to a 4–byte Unicode string.

**Return Values for IrisPopExStrH**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| IRIS EXSTR INUSE<br>_ _ | Returned if sstrp has not been initialized to NULL. |

<a id="BXCI_functions_iris-pop-exstr-cvt-w"></a>

### 3.69 IrisPopExStrCvtW

Variants: [**IrisPopExStrCvtH**](#BXCI_functions_iris-pop-exstr-cvt-h)

```
int IrisPopExStrCvtW(IRIS_EXSTRP sstr)
```

**Arguments**

*sstr* Pointer to long string pointer.

**Description**

Pops a local 8-bit string off the argument stack and translates it to a 2–byte Unicode string. On Unicode systems, this is the same as [IrisPopExStrW](#BXCI_functions_iris-pop-exstr-w).

**Return Values for IrisPopExStrCvtW**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-pop-exstr-cvt-h"></a>

### 3.70 IrisPopExStrCvtH

Variants: [**IrisPopExStrCvtW**](#BXCI_functions_iris-pop-exstr-cvt-w)

```
int IrisPopExStrCvtW(IRIS_EXSTRP sstr)
```

**Arguments**

*sstr* Pointer to long string pointer.

**Description**

Pops a local 8-bit string off argument stack and translates it to a 4–byte Unicode string. On Unicode systems, this is the same as [IrisPopExStrH](#BXCI_functions_iris-pop-exstr-h).

**Return Values for IrisPopExStrCvtH**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-pop-int"></a>

### 3.71 IrisPopInt

```
int IrisPopInt(int* nump)
```

**Arguments**

*nump* Pointer to integer value.

**Description**

Pops a value off argument stack and converts it to an integer.

**Return Values for IrisPopInt**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-pop-int64"></a>

### 3.72 IrisPopInt64

```
int IrisPopInt64(long long * nump)
```

**Arguments**

*nump* Pointer to long long value.

**Description**

Pops a value off argument stack and converts it to a 64–bit (long long) value.

**Return Values for IrisPopInt64**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-pop-list"></a>

### 3.73 IrisPopList

```
int IrisPopList(int * lenp, Callin_char_t ** strp)
```

**Arguments**

| lenp | Pointer to length of string. |
| --- | --- |
| strp | Pointer to string pointer. |

**Description**

Pops a $LIST object off argument stack and converts it.

**Return Values for IrisPopList**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-pop-oref"></a>

### 3.74 IrisPopOref

```
int IrisPopOref(unsigned int * orefp)
```

**Arguments**

*orefp* Pointer to OREF value.

**Description**

Pops an OREF off argument stack.

**Return Values for IrisPopOref**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS ERNOOREF<br>_ | Result is not an OREF. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-pop-ptr"></a>

### 3.75 IrisPopPtr

```
int IrisPopPtr(void ** ptrp)
```

**Arguments**

*ptrp* Pointer to generic pointer.

**Description**

Pops a pointer off argument stack in internal format.

**Return Values for IrisPopPtr**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS BADARG<br>_ | The entry is not a valid pointer. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-pop-str"></a>

### 3.76 IrisPopStr

Variants: [**IrisPopStrW**](#BXCI_functions_iris-pop-str-w), [**IrisPopStrH**](#BXCI_functions_iris-pop-str-h)

```
int IrisPopStr(int * lenp, Callin_char_t ** strp)
```

**Arguments**

| lenp | Pointer to length of string. |
| --- | --- |
| strp | Pointer to string pointer. |

**Description**

Pops a value off argument stack and converts it to a string.

**Return Values for IrisPopStr**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-pop-str-w"></a>

### 3.77 IrisPopStrW

Variants: [**IrisPopStr**](#BXCI_functions_iris-pop-str), [**IrisPopStrH**](#BXCI_functions_iris-pop-str-h)

```
int IrisPopStrW(int * lenp, unsigned short ** strp)
```

**Arguments**

| lenp | Pointer to length of string. |
| --- | --- |
| strp | Pointer to string pointer. |

**Description**

Pops a value off argument stack and converts it to a 2-byte Unicode string.

**Return Values for IrisPopStrW**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-pop-str-h"></a>

### 3.78 IrisPopStrH

Variants: [**IrisPopStr**](#BXCI_functions_iris-pop-str), [**IrisPopStrW**](#BXCI_functions_iris-pop-str-w)

```
int IrisPopStrH(int * lenp, wchar_t ** strp)
```

**Arguments**

| lenp | Pointer to length of string. |
| --- | --- |
| strp | Pointer to string pointer. |

**Description**

Pops a value off argument stack and converts it to a 4-byte Unicode string.

**Return Values for IrisPopStrH**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-prompt-a"></a>

### 3.79 IrisPromptA

Variants: [**IrisPromptW**](#BXCI_functions_iris-prompt-w), [**IrisPromptH**](#BXCI_functions_iris-prompt-h)

```
int IrisPromptA(IRIS_ASTRP rbuf)
```

**Arguments**

*rbuf* The prompt string. The minimum length of the returned string is five characters.

**Description**

Returns a string that would be the Terminal (without the “>”).

**Return Values for IrisPromptA**

| IRIS CONBROKEN<br>_ | Connection has been broken. |
| --- | --- |
| IRIS ERSYSTEM<br>_ | Either ObjectScript generated a <SYSTEM> error, or if called from a $ZF<br>function, an internal counter may be out of sync. |
| IRIS FAILURE<br>_ | An unexpected error has occurred. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTOOSMALL<br>_ | rbuf must have a length of at least five. |
| IRIS SUCCESS<br>_ | Connection formed. |

**Example**

```
IRIS_ASTR retval;      /* define variable retval */
retval.len = 5;         /* maximum return length of string */
rc = IrisPromptA(&retval);
```

<a id="BXCI_functions_iris-prompt-h"></a>

### 3.80 IrisPromptH

Variants: [**IrisPromptA**](#BXCI_functions_iris-prompt-a), [**IrisPromptW**](#BXCI_functions_iris-prompt-w)

```
int IrisPromptH(IRISHSTRP rbuf)
```

**Arguments**

*rbuf* The prompt string. The minimum length of the returned string is five characters.

**Description**

Returns a string that would be the Terminal (without the “>”).

**Return Values for IrisPromptH**

| IRIS CONBROKEN<br>_ | Connection has been broken. |
| --- | --- |
| IRIS ERSYSTEM<br>_ | Either ObjectScript generated a <SYSTEM> error, or if called from a $ZF<br>function, an internal counter may be out of sync. |
| IRIS FAILURE<br>_ | Request failed. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTOOSMALL<br>_ | rbuf must have a length of at least five. |
| IRIS SUCCESS<br>_ | Connection formed. |

**Example**

```
IRISHSTRP retval; /* define variable retval */
retval.len = 5; /* maximum return length of string */
rc = IrisPromptH( &retval);
```

<a id="BXCI_functions_iris-prompt-w"></a>

### 3.81 IrisPromptW

Variants: [**IrisPromptA**](#BXCI_functions_iris-prompt-a), [**IrisPromptH**](#BXCI_functions_iris-prompt-h)

```
int IrisPromptW(IRISWSTRP rbuf)
```

**Arguments**

*rbuf* The prompt string. The minimum length of the returned string is five characters.

**Description**

Returns a string that would be the Terminal (without the “>”).

**Return Values for IrisPromptW**

| IRIS CONBROKEN<br>_ | Connection has been broken. |
| --- | --- |
| IRIS ERSYSTEM<br>_ | Either ObjectScript generated a <SYSTEM> error, or if called from a $ZF<br>function, an internal counter may be out of sync. |
| IRIS FAILURE<br>_ | Request failed. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS RETTOOSMALL<br>_ | rbuf must have a length of at least five. |
| IRIS SUCCESS<br>_ | Connection formed. |

**Example**

```
IRISWSTR retval; /* define variable retval */
retval.len = 5; /* maximum return length of string */
rc = IrisConvertW( &retval);
```

<a id="BXCI_functions_iris-push-class-method"></a>

### 3.82 IrisPushClassMethod

Variants: [**IrisPushClassMethodW**](#BXCI_functions_iris-push-class-method-w), [**IrisPushClassMethodH**](#BXCI_functions_iris-push-class-method-h)

```
int IrisPushClassMethod(int clen, const Callin_char_t * cptr,
                         int mlen, const Callin_char_t * mptr, int flg)
```

**Arguments**

| clen | Class name length (characters). |
| --- | --- |
| cptr | Pointer to class name. |
| mlen | Method name length (characters). |
| mptr | Pointer to method name. |
| flg | Specifies whether the method will return a value. If the method returns a value, this flag must<br>be set to 1 in order to retrieve it.The method must return a value via Quit with an argument. Set<br>this parameter to 0 if no value will be returned. |

**Description**

Pushes a class method reference onto the argument stack.

**Return Values for IrisPushClassMethod**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS BADARG<br>_ | Invalid call argument. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-class-method-h"></a>

### 3.83 IrisPushClassMethodH

Variants: [**IrisPushClassMethod**](#BXCI_functions_iris-push-class-method), [**IrisPushClassMethodW**](#BXCI_functions_iris-push-class-method-w)

```
int IrisPushClassMethodH(int clen, const wchar_t * cptr,
                          int mlen, const wchar_t * mptr, int flg)
```

**Arguments**

| clen | Class name length (characters). |
| --- | --- |
| cptr | Pointer to class name. |
| mlen | Method name length (characters). |
| mptr | Pointer to method name. |
| flg | Specifies whether the method will return a value. If the method returns a value, this flag must<br>be set to 1 in order to retrieve it.The method must return a value via Quit with an argument. Set<br>this parameter to 0 if no value will be returned. |

**Description**

Pushes a 4-byte Unicode class method reference onto the argument stack.

**Return Values for IrisPushClassMethodH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS BADARG<br>_ | Invalid call argument. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-class-method-w"></a>

### 3.84 IrisPushClassMethodW

Variants: [**IrisPushClassMethod**](#BXCI_functions_iris-push-class-method), [**IrisPushClassMethodH**](#BXCI_functions_iris-push-class-method-h)

```
int IrisPushClassMethodW(int clen, const unsigned short * cptr,
                          int mlen, const unsigned short * mptr, int flg)
```

**Arguments**

| clen | Class name length (characters). |
| --- | --- |
| cptr | Pointer to class name. |
| mlen | Method name length (characters). |
| mptr | Pointer to method name. |
| flg | Specifies whether the method will return a value. If the method returns a value, this flag must<br>be set to 1 in order to retrieve it.The method must return a value via Quit with an argument. Set<br>this parameter to 0 if no value will be returned. |

**Description**

Pushes a 2-byte Unicode class method reference onto the argument stack.

**Return Values for IrisPushClassMethodW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS BADARG<br>_ | Invalid call argument. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-cvt-w"></a>

### 3.85 IrisPushCvtW

Variants: [**IrisPushCvtH**](#BXCI_functions_iris-push-cvt-h)

```
int IrisPushCvtW(int len, const unsigned short * ptr)
```

**Arguments**

| len | Number of characters in string. |
| --- | --- |
| ptr | Pointer to string. |

**Description**

*Deprecated:* The long string function [**IrisPushExStrCvtW**](#BXCI_functions_iris-push-exstr-cvt-w) should be used for all strings.

Translates a Unicode string to local 8-bit and pushes it onto the argument stack. Identical to **IrisPushStrW** for Unicode versions.

**Return Values for IrisPushCvtW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the InterSystems IRIS engine generated a <SYSTEM> error, or<br>Callin detected an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating the string. |

<a id="BXCI_functions_iris-push-cvt-h"></a>

### 3.86 IrisPushCvtH

Variants: [**IrisPushCvtW**](#BXCI_functions_iris-push-cvt-w)

```
int IrisPushCvtH(int len, const wchar_t * ptr)
```

**Arguments**

| len | Number of characters in string. |
| --- | --- |
| ptr | Pointer to string. |

**Description**

Translates a Unicode string to local 8-bit and pushes it onto the argument stack. Identical to **IrisPushStrH** for Unicode versions.

**Return Values for IrisPushCvtH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the InterSystems IRIS engine generated a <SYSTEM> error, or<br>Callin detected an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating the string. |

<a id="BXCI_functions_iris-push-dbl"></a>

### 3.87 IrisPushDbl

```
int IrisPushDbl(double num)
```

**Arguments**

*num* Double value.

**Description**

Pushes a double onto the argument stack.

**Return Values for IrisPushDbl**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-execute-func-a"></a>

### 3.88 IrisPushExecuteFuncA

Variants: [**IrisPushExecuteFuncW**](#BXCI_functions_iris-push-execute-func-w), [**IrisPushExecuteFuncH**](#BXCI_functions_iris-push-execute-func-h)

```
int IrisPushExecuteFuncA(int len, const unsigned char *ptr)
```

**Arguments**

| len | Length of command string |
| --- | --- |
| ptr | Pointer to command string |

**Description**

Pushes the $Xecute() command string onto the argument stack to prepare for a call by [IrisCallExecuteFunc()](#BXCI_functions_iris-call-execute-func).

**Return Values for IrisPushExecuteFuncA**

| IRIS STRTOOLONG<br>_ | String is too long. |
| --- | --- |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-execute-func-w"></a>

### 3.89 IrisPushExecuteFuncW

Variants: [**IrisPushExecuteFuncA**](#BXCI_functions_iris-push-execute-func-a), [**IrisPushExecuteFuncH**](#BXCI_functions_iris-push-execute-func-h)

```
int IrisPushExecuteFuncW(int len, const unsigned short *ptr)
```

**Arguments**

| len | Length of command string |
| --- | --- |
| ptr | Pointer to command string |

**Description**

Pushes the $Xecute() command string onto the argument stack to prepare for a call by [IrisCallExecuteFunc()](#BXCI_functions_iris-call-execute-func).

**Return Values for IrisPushExecuteFuncW**

| IRIS STRTOOLONG<br>_ | String is too long. |
| --- | --- |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-execute-func-h"></a>

### 3.90 IrisPushExecuteFuncH

Variants: [**IrisPushExecuteFuncA**](#BXCI_functions_iris-push-execute-func-a), [**IrisPushExecuteFuncW**](#BXCI_functions_iris-push-execute-func-w)

```
int IrisPushExecuteFuncH(int len, const wchar_t *ptr)
```

**Arguments**

| len | Length of command string |
| --- | --- |
| ptr | Pointer to command string |

**Description**

Pushes the $Xecute() command string onto the argument stack to prepare for a call by [IrisCallExecuteFunc()](#BXCI_functions_iris-call-execute-func).

**Return Values for IrisPushExecuteFuncH**

| IRIS STRTOOLONG<br>_ | String is too long. |
| --- | --- |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-exstr"></a>

### 3.91 IrisPushExStr

Variants: [**IrisPushExStrW**](#BXCI_functions_iris-push-exstr-w), [**IrisPushExStrH**](#BXCI_functions_iris-push-exstr-h)

```
int IrisPushExStr(IRIS_EXSTRP sptr)
```

**Arguments**

*sptr* Pointer to the argument value.

**Description**

Pushes a string onto the argument stack.

**Return Values for IrisPushExStr**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-exstr-w"></a>

### 3.92 IrisPushExStrW

Variants: [**IrisPushExStr**](#BXCI_functions_iris-push-exstr), [**IrisPushExStrH**](#BXCI_functions_iris-push-exstr-h)

```
int IrisPushExStrW(IRIS_EXSTRP sptr)
```

**Arguments**

*sptr* Pointer to the argument value.

**Description**

Pushes a Unicode string onto the argument stack.

**Return Values for IrisPushExStrW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-exstr-h"></a>

### 3.93 IrisPushExStrH

Variants: [**IrisPushExStr**](#BXCI_functions_iris-push-exstr), [**IrisPushExStrW**](#BXCI_functions_iris-push-exstr-w)

```
int IrisPushExStrH(IRIS_EXSTRP sptr)
```

**Arguments**

*sptr* Pointer to the argument value.

**Description**

Pushes a 4–byte Unicode string onto the argument stack.

**Return Values for IrisPushExStrH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-exstr-cvt-w"></a>

### 3.94 IrisPushExStrCvtW

Variants: [**IrisPushExStrCvtH**](#BXCI_functions_iris-push-exstr-cvt-h)

```
int IrisPushExStrCvtW(IRIS_EXSTRP sptr)
```

**Arguments**

*sptr* Pointer to the argument value.

**Description**

Translates a Unicode string to local 8-bit and pushes it onto the argument stack.

**Return Values for IrisPushExStrCvtW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the InterSystems IRIS engine generated a <SYSTEM> error, or<br>Callin detected an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating the string. |

<a id="BXCI_functions_iris-push-exstr-cvt-h"></a>

### 3.95 IrisPushExStrCvtH

Variants: [**IrisPushExStrCvtW**](#BXCI_functions_iris-push-exstr-cvt-w)

```
int IrisPushExStrCvtH(IRIS_EXSTRP sptr)
```

**Arguments**

*sptr* Pointer to the argument value.

**Description**

Translates a 4–byte Unicode string to local 8-bit and pushes it onto the argument stack.

**Return Values for IrisPushExStrCvtH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the InterSystems IRIS engine generated a <SYSTEM> error, or<br>Callin detected an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating the string. |

<a id="BXCI_functions_iris-push-func"></a>

### 3.96 IrisPushFunc

Variants: [**IrisPushFuncW**](#BXCI_functions_iris-push-func-w), [**IrisPushFuncH**](#BXCI_functions_iris-push-func-h)

```
int IrisPushFunc(unsigned int * rflag, int tlen, const Callin_char_t * tptr,
                  int nlen, const Callin_char_t * nptr)
```

**Arguments**

| rflag | Routine flags for use by IrisExtFun. |
| --- | --- |
| tlen | Tag name length (characters), where 0 means that the tag name is null (""). |
| tptr | Pointer to a tag name. If tlen == 0, then tagptr is unused and (void *) 0 may be used as the<br>pointer value. |
| nlen | Routine name length (characters), where 0 means that the routine name is null ("") and the current<br>routine name is used. |
| nptr | Pointer to routine name. If nlen == 0, then nptr is unused and (void *) 0 may be used as the<br>pointer value. |

**Description**

Pushes an extrinsic function reference onto the argument stack.

**Return Values for IrisPushFunc**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-func-h"></a>

### 3.97 IrisPushFuncH

Variants: [**IrisPushFunc**](#BXCI_functions_iris-push-func), [**IrisPushFuncW**](#BXCI_functions_iris-push-func-w)

```
int IrisPushFuncH(unsigned int * rflag, int tlen, const wchar_t * tptr,
                   int nlen, const wchar_t * nptr)
```

**Arguments**

| rflag | Routine flags for use by IrisExtFun. |
| --- | --- |
| tlen | Tag name length (characters), where 0 means that the tag name is null (""). |
| tptr | Pointer to a tag name. If tlen == 0, then tptr is unused and (void *) 0 may be used as the<br>pointer value. |
| nlen | Routine name length (characters), where 0 means that the routine name is null ("") and the current<br>routine name is used. |
| nptr | Pointer to routine name. If nlen == 0, then nptr is unused and (void *) 0 may be used as the<br>pointer value. |

**Description**

Pushes a 4-byte Unicode extrinsic function reference onto the argument stack.

**Return Values for IrisPushFuncH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-func-w"></a>

### 3.98 IrisPushFuncW

Variants: [**IrisPushFunc**](#BXCI_functions_iris-push-func), [**IrisPushFuncH**](#BXCI_functions_iris-push-func-h)

```
int IrisPushFuncW(unsigned int * rflag, int tlen, const unsigned short * tptr,
                   int nlen, const unsigned short * nptr)
```

**Arguments**

| rflag | Routine flags for use by IrisExtFun. |
| --- | --- |
| tlen | Tag name length (characters), where 0 means that the tag name is null (""). |
| tptr | Pointer to a tag name. If tlen == 0, then tptr is unused and (void *) 0 may be used as the<br>pointer value. |
| nlen | Routine name length (characters), where 0 means that the routine name is null ("") and the current<br>routine name is used. |
| nptr | Pointer to routine name. If nlen == 0, then nptr is unused and (void *) 0 may be used as the<br>pointer value. |

**Description**

Pushes a 2-byte Unicode extrinsic function reference onto the argument stack.

**Return Values for IrisPushFuncW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-func-x"></a>

### 3.99 IrisPushFuncX

Variants: [**IrisPushFuncXW**](#BXCI_functions_iris-push-func-x-w), [**IrisPushFuncXH**](#BXCI_functions_iris-push-func-x-h)

```
int IrisPushFuncX(unsigned int * rflag, int tlen, const Callin_char_t * tptr, int off,
                   int elen, const Callin_char_t * eptr,
                   int nlen, const Callin_char_t * nptr)
```

**Arguments**

| rflag | Routine flags for use by IrisExtFun. |
| --- | --- |
| tlen | Tag name length (characters), where 0 means that the tag name is null (""). |
| tptr | Pointer to a tag name. If tlen == 0, then tptr is unused and (void *) 0 may be used as the<br>pointer value. |
| off | Line offset from specified tag, where 0 means that there is no offset. |
| elen | Environment name length (characters), where 0 means that there is no environment specified<br>and that the function uses the current environment. |
| eptr | Pointer to environment name. If elen == 0, then eptr is unused and (void *) 0 may be used<br>as the pointer value. |
| nlen | Routine name length (characters), where 0 means that the routine name is null ("") and the current<br>routine name is used. |
| nptr | Pointer to routine name. If nlen == 0, then nptr is unused and (void *) 0 may be used as the<br>pointer value. |

**Description**

Pushes an extended extrinsic function reference onto the argument stack.

**Return Values for IrisPushFuncX**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-func-x-h"></a>

### 3.100 IrisPushFuncXH

Variants: [**IrisPushFuncX**](#BXCI_functions_iris-push-func-x), [**IrisPushFuncXW**](#BXCI_functions_iris-push-func-x-w)

```
int IrisPushFuncXH(unsigned int * rflag, int tlen, const wchar_t * tptr, int off,
                    int elen, const wchar_t * eptr, int nlen, const wchar_t * nptr)
```

**Arguments**

| rflag | Routine flags for use by IrisExtFun. |
| --- | --- |
| tlen | Tag name length (characters), where 0 means that the tag name is null (""). |
| tptr | Pointer to a tag name. If tlen == 0, then tptr is unused and (void *) 0 may be used as the<br>pointer value. |
| off | Line offset from specified tag, where 0 means that there is no offset. |
| elen | Environment name length (characters), where 0 means that there is no environment specified<br>and that the function uses the current environment. |
| eptr | Pointer to environment name. If elen == 0, then eptr is unused and (void *) 0 may be used<br>as the pointer value. |
| nlen | Routine name length (characters), where 0 means that the routine name is null ("") and the current<br>routine name is used. |
| nptr | Pointer to routine name. If nlen == 0, then nptr is unused and (void *) 0 may be used as the<br>pointer value. |

**Description**

Pushes a 4-byte Unicode extended function routine reference onto the argument stack.

**Return Values for IrisPushFuncXH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-func-x-w"></a>

### 3.101 IrisPushFuncXW

Variants: [**IrisPushFuncX**](#BXCI_functions_iris-push-func-x), [**IrisPushFuncXH**](#BXCI_functions_iris-push-func-x-h)

```
int IrisPushFuncXW(unsigned int * rflag, int tlen, const unsigned short * tptr, int off,
                    int elen, const unsigned short * eptr,
                    int nlen, const unsigned short * nptr)
```

**Arguments**

| rflag | Routine flags for use by IrisExtFun. |
| --- | --- |
| tlen | Tag name length (characters), where 0 means that the tag name is null (""). |
| tptr | Pointer to a tag name. If tlen == 0, then tptr is unused and (void *) 0 may be used as the<br>pointer value. |
| off | Line offset from specified tag, where 0 means that there is no offset. |
| elen | Environment name length (characters), where 0 means that there is no environment specified<br>and that the function uses the current environment. |
| eptr | Pointer to environment name. If elen == 0, then eptr is unused and (void *) 0 may be used<br>as the pointer value. |
| nlen | Routine name length (characters), where 0 means that the routine name is null ("") and the current<br>routine name is used. |
| nptr | Pointer to routine name. If nlen == 0, then nptr is unused and (void *) 0 may be used as the<br>pointer value. |

**Description**

Pushes a 2-byte Unicode extended function routine reference onto the argument stack.

**Return Values for IrisPushFuncXW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-global"></a>

### 3.102 IrisPushGlobal

Variants: [**IrisPushGlobalW**](#BXCI_functions_iris-push-global-w), [**IrisPushGlobalH**](#BXCI_functions_iris-push-global-h)

```
int IrisPushGlobal(int nlen, const Callin_char_t * nptr)
```

**Arguments**

| nlen | Global name length (characters). |
| --- | --- |
| nptr | Pointer to global name. |

**Description**

Pushes a global reference onto the argument stack.

**Return Values for IrisPushGlobal**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-global-h"></a>

### 3.103 IrisPushGlobalH

Variants: [**IrisPushGlobal**](#BXCI_functions_iris-push-global), [**IrisPushGlobalW**](#BXCI_functions_iris-push-global-w)

```
intIrisPushGlobalH(int nlen, const wchar_t * nptr)
```

**Arguments**

| nlen | Global name length (characters). |
| --- | --- |
| nptr | Pointer to global name. |

**Description**

Pushes a 4-byte Unicode global reference onto the argument stack.

**Return Values for IrisPushGlobalH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-global-w"></a>

### 3.104 IrisPushGlobalW

Variants: [**IrisPushGlobal**](#BXCI_functions_iris-push-global), [**IrisPushGlobalH**](#BXCI_functions_iris-push-global-h)

```
int IrisPushGlobalW(int nlen, const unsigned short * nptr)
```

**Arguments**

| nlen | Global name length (characters). |
| --- | --- |
| nptr | Pointer to global name. |

**Description**

Pushes a 2-byte Unicode global reference onto the argument stack.

**Return Values for IrisPushGlobalW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-global-x"></a>

### 3.105 IrisPushGlobalX

Variants: [**IrisPushGlobalXW**](#BXCI_functions_iris-push-global-x-w), [**IrisPushGlobalXH**](#BXCI_functions_iris-push-global-x-h)

```
int IrisPushGlobalX(int nlen, const Callin_char_t * nptr,
                     int elen, const Callin_char_t * eptr)
```

**Arguments**

| nlen | Global name length (characters). |
| --- | --- |
| nptr | Pointer to global name. |
| elen | Environment name length (characters), where 0 means that there is no environment specified<br>and that the function uses the current environment. |
| eptr | Pointer to environment name. If elen == 0, then eptr is unused and (void *) 0 may be used<br>as the pointer value. |

**Description**

Pushes an extended global reference onto the argument stack.

**Return Values for IrisPushGlobalX**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-global-x-h"></a>

### 3.106 IrisPushGlobalXH

Variants: [**IrisPushGlobalX**](#BXCI_functions_iris-push-global-x), [**IrisPushGlobalXW**](#BXCI_functions_iris-push-global-x-w)

```
int IrisPushGlobalXH(int nlen, const wchar_t * nptr, int elen, const wchar_t * eptr)
```

**Arguments**

| nlen | Global name length (characters). |
| --- | --- |
| nptr | Pointer to global name. |
| elen | Environment name length (characters), where 0 means that there is no environment specified<br>and that the function uses the current environment. |
| eptr | Pointer to environment name. If elen == 0, then eptr is unused and (void *) 0 may be used<br>as the pointer value. |

**Description**

Pushes a 4-byte Unicode extended global reference onto the argument stack.

**Return Values for IrisPushGlobalXH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTAC<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-global-x-w"></a>

### 3.107 IrisPushGlobalXW

Variants: [**IrisPushGlobalX**](#BXCI_functions_iris-push-global-x), [**IrisPushGlobalXH**](#BXCI_functions_iris-push-global-x-h)

```
int IrisPushGlobalXW(int nlen, const unsigned short * nptr,
                      int elen, const unsigned short * eptr)
```

**Arguments**

| nlen | Global name length (characters). |
| --- | --- |
| nptr | Pointer to global name. |
| elen | Environment name length (characters), where 0 means that there is no environment specified<br>and that the function uses the current environment. |
| eptr | Pointer to environment name. If elen == 0, then eptr is unused and (void *) 0 may be used<br>as the pointer value. |

**Description**

Pushes a 2-byte Unicode extended global reference onto the argument stack.

**Return Values for IrisPushGlobalXW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTAC<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-ieee-dbl"></a>

### 3.108 IrisPushIEEEDbl

```
int IrisPushIEEEDbl(double num)
```

**Arguments**

*num* Double value.

**Description**

Pushes an IEEE double onto the argument stack.

**Return Values for IrisPushIEEEDbl**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-int"></a>

### 3.109 IrisPushInt

```
int IrisPushInt(int num)
```

**Arguments**

*num* Integer value.

**Description**

Pushes an integer onto the argument stack.

**Return Values for IrisPushInt**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-int64"></a>

### 3.110 IrisPushInt64

```
int IrisPushInt64(long long num)
```

**Arguments**

*num* long long value.

**Description**

Pushes a 64–bit (long long) value onto the argument stack.

**Return Values for IrisPushInt64**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-list"></a>

### 3.111 IrisPushList

```
int IrisPushList(int len, const Callin_char_t * ptr)
```

**Arguments**

| len | Number of characters in string. |
| --- | --- |
| ptr | Pointer to string. |

**Description**

Converts a $LIST object and pushes it onto the argument stack.

**Return Values for IrisPushList**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a string element. |

<a id="BXCI_functions_iris-push-lock"></a>

### 3.112 IrisPushLock

Variants: [**IrisPushLockW**](#BXCI_functions_iris-push-lock-w), [**IrisPushLockH**](#BXCI_functions_iris-push-lock-h)

```
int IrisPushLock(int nlen, const Callin_char_t * nptr)
```

**Arguments**

| nlen | Length (in bytes) of lock name. |
| --- | --- |
| nptr | Pointer to lock name. |

**Description**

Initializes a [**IrisAcquireLock**](#BXCI_functions_iris-acquire-lock) command by pushing the lock name on the argument stack.

**Return Values for IrisPushLock**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-lock-h"></a>

### 3.113 IrisPushLockH

Variants: [**IrisPushLock**](#BXCI_functions_iris-push-lock), [**IrisPushLockW**](#BXCI_functions_iris-push-lock-w)

```
int IrisPushLockH(int nlen, const wchar_t * nptr)
```

**Arguments**

| nlen | Length (number of 2–byte or 4–byte characters) of lock name. |
| --- | --- |
| nptr | Pointer to lock name. |

**Description**

Initializes a [**IrisAcquireLock**](#BXCI_functions_iris-acquire-lock) command by pushing the lock name on the argument stack.

**Return Values for IrisPushLockH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-lock-w"></a>

### 3.114 IrisPushLockW

Variants: [**IrisPushLock**](#BXCI_functions_iris-push-lock), [**IrisPushLockH**](#BXCI_functions_iris-push-lock-h)

```
int IrisPushLockW(int nlen, const unsigned short * nptr)
```

**Arguments**

| nlen | Length (number of 2–byte characters) of lock name. |
| --- | --- |
| nptr | Pointer to lock name. |

**Description**

Initializes a [**IrisAcquireLock**](#BXCI_functions_iris-acquire-lock) command by pushing the lock name on the argument stack.

**Return Values for IrisPushLockW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-lock-x"></a>

### 3.115 IrisPushLockX

Variants: [**IrisPushLockXW**](#BXCI_functions_iris-push-lock-x-w), [**IrisPushLockXH**](#BXCI_functions_iris-push-lock-x-h)

```
int IrisPushLockX(int nlen, const Callin_char_t * nptr, int elen, const Callin_char_t * eptr)
```

**Arguments**

| nlen | Length (number of 8–bit characters) of lock name. |
| --- | --- |
| nptr | Pointer to lock name. |
| elen | Environment name length (characters), where 0 means that there is no environment specified<br>and that the function uses the current environment. Name must be of the form<br><Namespace>^[<system>]^<directory> |
| eptr | Pointer to environment name. If elen == 0, then eptr is unused and (void *) 0 may be used<br>as the pointer value. |

**Description**

Initializes a [**IrisAcquireLock**](#BXCI_functions_iris-acquire-lock) command by pushing the lock name and an environment string on the argument stack.

**Return Values for IrisPushLockX**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-lock-x-h"></a>

### 3.116 IrisPushLockXH

Variants: [**IrisPushLockX**](#BXCI_functions_iris-push-lock-x), [**IrisPushLockXW**](#BXCI_functions_iris-push-lock-x-w)

```
int IrisPushLockXH(int nlen, const wchar_t * nptr, int elen, const wchar_t * eptr)
```

**Arguments**

| nlen | Length (number of 2–byte or 4–byte characters) of lock name. |
| --- | --- |
| nptr | Pointer to lock name. |
| elen | Environment name length (characters), where 0 means that there is no environment specified<br>and that the function uses the current environment. Name must be of the form<br><Namespace>^[<system>]^<directory> |
| eptr | Pointer to environment name. If elen == 0, then eptr is unused and (void *) 0 may be used<br>as the pointer value. |

**Description**

Initializes a [**IrisAcquireLock**](#BXCI_functions_iris-acquire-lock) command by pushing the lock name and an environment string on the argument stack.

**Return Values for IrisPushLockXH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-lock-x-w"></a>

### 3.117 IrisPushLockXW

Variants: [**IrisPushLockX**](#BXCI_functions_iris-push-lock-x), [**IrisPushLockXH**](#BXCI_functions_iris-push-lock-x-h)

```
int IrisPushLockXW(int nlen, const unsigned short * nptr, int elen, const unsigned short * eptr)
```

**Arguments**

| nlen | Length (number of 2–byte characters) of lock name. |
| --- | --- |
| nptr | Pointer to lock name. |
| elen | Environment name length (characters), where 0 means that there is no environment specified<br>and that the function uses the current environment. Name must be of the form<br><Namespace>^[<system>]^<directory> |
| eptr | Pointer to environment name. If elen == 0, then eptr is unused and (void *) 0 may be used<br>as the pointer value. |

**Description**

Initializes a [**IrisAcquireLock**](#BXCI_functions_iris-acquire-lock) command by pushing the lock name and an environment string on the argument stack.

**Return Values for IrisPushLockXW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-method"></a>

### 3.118 IrisPushMethod

Variants: [**IrisPushMethodW**](#BXCI_functions_iris-push-method-w), [**IrisPushMethodH**](#BXCI_functions_iris-push-method-h)

```
int IrisPushMethod(unsigned int oref, int mlen, const Callin_char_t * mptr, int flg)
```

**Arguments**

| oref | Object reference. |
| --- | --- |
| mlen | Method name length (characters). |
| mptr | Pointer to method name. |
| flg | Specifies whether the method will return a value. If the method returns a value, this flag must<br>be set to 1 in order to retrieve it.The method must return a value via Quit with an argument. Set<br>this parameter to 0 if no value will be returned. |

**Description**

Pushes an instance method reference onto the argument stack.

**Return Values for IrisPushMethod**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS BADARG<br>_ | Invalid call argument. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-method-h"></a>

### 3.119 IrisPushMethodH

Variants: [**IrisPushMethod**](#BXCI_functions_iris-push-method), [**IrisPushMethodW**](#BXCI_functions_iris-push-method-w)

```
int IrisPushMethodH(unsigned int oref, int mlen, const wchar_t * mptr, int flg)
```

**Arguments**

| oref | Object reference. |
| --- | --- |
| mlen | Method name length (characters). |
| mptr | Pointer to method name. |
| flg | Specifies whether the method will return a value. If the method returns a value, this flag must<br>be set to 1 in order to retrieve it.The method must return a value via Quit with an argument. Set<br>this parameter to 0 if no value will be returned. |

**Description**

Pushes a 4-byte Unicode instance method reference onto the argument stack.

**Return Values for IrisPushMethodH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS BADARG<br>_ | Invalid call argument. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-method-w"></a>

### 3.120 IrisPushMethodW

Variants: [**IrisPushMethod**](#BXCI_functions_iris-push-method), [**IrisPushMethodH**](#BXCI_functions_iris-push-method-h)

```
int IrisPushMethodW(unsigned int oref, int mlen, const unsigned short * mptr, int flg)
```

**Arguments**

| oref | Object reference. |
| --- | --- |
| mlen | Method name length (characters). |
| mptr | Pointer to method name. |
| flg | Specifies whether the method will return a value. If the method returns a value, this flag must<br>be set to 1 in order to retrieve it.The method must return a value via Quit with an argument. Set<br>this parameter to 0 if no value will be returned. |

**Description**

Pushes a 2-byte Unicode instance method reference onto the argument stack.

**Return Values for IrisPushMethodW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS BADARG<br>_ | Invalid call argument. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-oref"></a>

### 3.121 IrisPushOref

```
int IrisPushOref(unsigned int oref)
```

**Arguments**

*oref* Object reference.

**Description**

Pushes an OREF onto the argument stack.

**Return Values for IrisPushOref**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERBADOREF<br>_ | Invalid OREF. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-property"></a>

### 3.122 IrisPushProperty

Variants: [**IrisPushPropertyW**](#BXCI_functions_iris-push-property-w), [**IrisPushPropertyH**](#BXCI_functions_iris-push-property-h)

```
int IrisPushProperty(unsigned int oref, int plen, const Callin_char_t * pptr)
```

**Arguments**

| oref | Object reference. |
| --- | --- |
| plen | Property name length (characters). |
| pptr | Pointer to property name. |

**Description**

Pushes a property reference onto the argument stack.

**Return Values for IrisPushProperty**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS BADARG<br>_ | Invalid call argument. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-property-h"></a>

### 3.123 IrisPushPropertyH

Variants: [**IrisPushProperty**](#BXCI_functions_iris-push-property), [**IrisPushPropertyW**](#BXCI_functions_iris-push-property-w)

```
int IrisPushPropertyH(unsigned int oref, int plen, const wchar_t * pptr)
```

**Arguments**

| oref | Object reference. |
| --- | --- |
| plen | Property name length (characters). |
| pptr | Pointer to property name. |

**Description**

Pushes a 4-byte Unicode property reference onto the argument stack.

**Return Values for IrisPushPropertyH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS BADARG<br>_ | Invalid call argument. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-property-w"></a>

### 3.124 IrisPushPropertyW

Variants: [**IrisPushProperty**](#BXCI_functions_iris-push-property), [**IrisPushPropertyH**](#BXCI_functions_iris-push-property-h)

```
int IrisPushPropertyW(unsigned int oref, int plen, const unsigned short * pptr)
```

**Arguments**

| oref | Object reference. |
| --- | --- |
| plen | Property name length (characters). |
| pptr | Pointer to property name. |

**Description**

Pushes a 2-byte Unicode property reference onto the argument stack.

**Return Values for IrisPushPropertyW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS BADARG<br>_ | Invalid call argument. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-ptr"></a>

### 3.125 IrisPushPtr

```
int IrisPushPtr(void * ptr)
```

**Arguments**

*ptr* Generic pointer.

**Description**

Pushes a pointer onto the argument stack in internal format.

**Return Values for IrisPushPtr**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-rtn"></a>

### 3.126 IrisPushRtn

Variants: [**IrisPushRtnW**](#BXCI_functions_iris-push-rtn-w), [**IrisPushRtnH**](#BXCI_functions_iris-push-rtn-h)

```
int IrisPushRtn(unsigned int * rflag, int tlen, const Callin_char_t * tptr,
                 int nlen, const Callin_char_t * nptr)
```

**Arguments**

| rflag | Routine flags for use by IrisDoRtn |
| --- | --- |
| tlen | Tag name length (characters), where 0 means that the tag name is null (""). |
| tptr | Pointer to a tag name. If tlen == 0, then tptr is unused and (void *) 0 may be used as the<br>pointer value. |
| nlen | Routine name length (characters), where 0 means that the routine name is null ("") and the current<br>routine name is used. |
| nptr | Pointer to routine name. If nlen == 0, then nptr is unused and (void *) 0 may be used as the<br>pointer value. |

**Description**

Pushes a routine reference onto the argument stack. See [IrisPushRtnX](#BXCI_functions_iris-push-rtn-x) for a version that takes all arguments. This is a short form that only takes a tag name and a routine name.

**Return Values for IrisPushRtn**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-rtn-h"></a>

### 3.127 IrisPushRtnH

Variants: [**IrisPushRtn**](#BXCI_functions_iris-push-rtn), [**IrisPushRtnW**](#BXCI_functions_iris-push-rtn-w)

```
int IrisPushRtnH(unsigned int * rflag, int tlen, const wchar_t * tptr,
                  int nlen, const wchar_t * nptr)
```

**Arguments**

| rflag | Routine flags for use by IrisDoRtn |
| --- | --- |
| tlen | Tag name length (characters), where 0 means that the tag name is null (""). |
| tptr | Pointer to a tag name. If tlen == 0, then tptr is unused and (void *) 0 may be used as the<br>pointer value. |
| nlen | Routine name length (characters), where 0 means that the routine name is null ("") and the current<br>routine name is used. |
| nptr | Pointer to routine name. If nlen == 0, then nptr is unused and (void *) 0 may be used as the<br>pointer value. |

**Description**

Pushes a 4–byte Unicode routine reference onto the argument stack. See [IrisPushRtnXH](#BXCI_functions_iris-push-rtn-x-h) for a version that takes all arguments. This is a short form that only takes a tag name and a routine name.

**Return Values for IrisPushRtnH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-rtn-w"></a>

### 3.128 IrisPushRtnW

Variants: [**IrisPushRtn**](#BXCI_functions_iris-push-rtn), [**IrisPushRtnH**](#BXCI_functions_iris-push-rtn-h)

```
int IrisPushRtnW(unsigned int * rflag, int tlen, const unsigned short * tptr,
                  int nlen, const unsigned short * nptr)
```

**Arguments**

| rflag | Routine flags for use by IrisDoRtn |
| --- | --- |
| tlen | Tag name length (characters), where 0 means that the tag name is null (""). |
| tptr | Pointer to a tag name. If tlen == 0, then tptr is unused and (void *) 0 may be used as the<br>pointer value. |
| nlen | Routine name length (characters), where 0 means that the routine name is null ("") and the current<br>routine name is used. |
| nptr | Pointer to routine name. If nlen == 0, then nptr is unused and (void *) 0 may be used as the<br>pointer value. |

**Description**

Pushes a 2–byte Unicode routine reference onto the argument stack. See [IrisPushRtnXW](#BXCI_functions_iris-push-rtn-x-w) for a version that takes all arguments. This is a short form that only takes a tag name and a routine name.

**Return Values for IrisPushRtnW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-rtn-x"></a>

### 3.129 IrisPushRtnX

Variants: [**IrisPushRtnXW**](#BXCI_functions_iris-push-rtn-x-w), [**IrisPushRtnXH**](#BXCI_functions_iris-push-rtn-x-h)

```
int IrisPushRtnX(unsigned int * rflag, int tlen, const Callin_char_t * tptr,
                  int off, int elen, const Callin_char_t * eptr,
                  int nlen, const Callin_char_t * nptr)
```

**Arguments**

| rflag | Routine flags for use by IrisDoRtn |
| --- | --- |
| tlen | Tag name length (characters), where 0 means that the tag name is null (""). |
| tptr | Pointer to a tag name. If tlen == 0, then tptr is unused and (void *) 0 may be used as the<br>pointer value. |
| off | Line offset from specified tag, where 0 means that there is no offset. |
| elen | Environment name length (characters), where 0 means that there is no environment specified<br>and that the function uses the current environment. |
| eptr | Pointer to environment name. If elen == 0, then eptr is unused and (void *) 0 may be used<br>as the pointer value. |
| nlen | Routine name length (characters), where 0 means that the routine name is null ("") and the current<br>routine name is used. |
| nptr | Pointer to routine name. If nlen == 0, then nptr is unused and (void *) 0 may be used as the<br>pointer value. |

**Description**

Pushes an extended routine reference onto the argument stack. See [IrisPushRtn](#BXCI_functions_iris-push-rtn) for a short form that only takes a tag name and a routine name.

**Return Values for IrisPushRtnX**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-rtn-x-h"></a>

### 3.130 IrisPushRtnXH

Variants: [**IrisPushRtnX**](#BXCI_functions_iris-push-rtn-x), [**IrisPushRtnXW**](#BXCI_functions_iris-push-rtn-x-w)

```
int IrisPushRtnXH(unsigned int * rflag, int tlen, const wchar_t * tptr,
                   int off, int elen, const wchar_t * eptr,
                   int nlen, const wchar_t * nptr)
```

**Arguments**

| rflag | Routine flags for use by IrisDoRtn |
| --- | --- |
| tlen | Tag name length (characters), where 0 means that the tag name is null (""). |
| tptr | Pointer to a tag name. If tlen == 0, then tptr is unused and (void *) 0 may be used as the<br>pointer value. |
| off | Line offset from specified tag, where 0 means that there is no offset. |
| elen | Environment name length (characters), where 0 means that there is no environment specified<br>and that the function uses the current environment. |
| eptr | Pointer to environment name. If elen == 0, then eptr is unused and (void *) 0 may be used<br>as the pointer value. |
| nlen | Routine name length (characters), where 0 means that the routine name is null ("") and the current<br>routine name is used. |
| nptr | Pointer to routine name. If nlen == 0, then nptr is unused and (void *) 0 may be used as the<br>pointer value. |

**Description**

Pushes a 4–byte Unicode extended routine reference onto the argument stack. See [IrisPushRtnH](#BXCI_functions_iris-push-rtn-h) for a short form that only takes a tag name and a routine name.

**Return Values for IrisPushRtnXH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-rtn-x-w"></a>

### 3.131 IrisPushRtnXW

Variants: [**IrisPushRtnX**](#BXCI_functions_iris-push-rtn-x), [**IrisPushRtnXH**](#BXCI_functions_iris-push-rtn-x-h)

```
int IrisPushRtnXW(unsigned int * rflag, int tlen, const unsigned short * tptr,
                   int off, int elen, const unsigned short * eptr,
                   int nlen, const unsigned short * nptr)
```

**Arguments**

| rflag | Routine flags for use by IrisDoRtn |
| --- | --- |
| tlen | Tag name length (characters), where 0 means that the tag name is null (""). |
| tptr | Pointer to a tag name. If tlen == 0, then tptr is unused and (void *) 0 may be used as the<br>pointer value. |
| off | Line offset from specified tag, where 0 means that there is no offset. |
| elen | Environment name length (characters), where 0 means that there is no environment specified<br>and that the function uses the current environment. |
| eptr | Pointer to environment name. If elen == 0, then eptr is unused and (void *) 0 may be used<br>as the pointer value. |
| nlen | Routine name length (characters), where 0 means that the routine name is null ("") and the current<br>routine name is used. |
| nptr | Pointer to routine name. If nlen == 0, then nptr is unused and (void *) 0 may be used as the<br>pointer value. |

**Description**

Pushes a 2–byte Unicode extended routine reference onto the argument stack. See [IrisPushRtnW](#BXCI_functions_iris-push-rtn-w) for a short form that only takes a tag name and a routine name.

**Return Values for IrisPushRtnXW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-push-str"></a>

### 3.132 IrisPushStr

Variants: [**IrisPushStrW**](#BXCI_functions_iris-push-str-w), [**IrisPushStrH**](#BXCI_functions_iris-push-str-h)

```
int IrisPushStr(int len, const Callin_char_t * ptr)
```

**Arguments**

| len | Number of characters in string. |
| --- | --- |
| ptr | Pointer to string. |

**Description**

Pushes a byte string onto the argument stack.

**Return Values for IrisPushStr**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the InterSystems IRIS engine generated a <SYSTEM> error, or<br>Callin detected an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-str-w"></a>

### 3.133 IrisPushStrW

Variants: [**IrisPushStr**](#BXCI_functions_iris-push-str), [**IrisPushStrH**](#BXCI_functions_iris-push-str-h)

```
int IrisPushStrW(int len, const unsigned short * ptr)
```

**Arguments**

| len | Number of characters in string. |
| --- | --- |
| ptr | Pointer to string. |

**Description**

Pushes a 2-byte Unicode string onto the argument stack.

**Return Values for IrisPushStrW**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the InterSystems IRIS engine generated a <SYSTEM> error, or<br>Callin detected an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-str-h"></a>

### 3.134 IrisPushStrH

Variants: [**IrisPushStr**](#BXCI_functions_iris-push-str), [**IrisPushStrW**](#BXCI_functions_iris-push-str-w)

```
int IrisPushStrH(int len, const wchar_t * ptr)
```

**Arguments**

| len | Number of characters in string. |
| --- | --- |
| ptr | Pointer to string. |

**Description**

Pushes a 4-byte Unicode string onto the argument stack.

**Return Values for IrisPushStrH**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the InterSystems IRIS engine generated a <SYSTEM> error, or<br>Callin detected an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-push-undef"></a>

### 3.135 IrisPushUndef

```
int IrisPushUndef()
```

**Description**

Pushes an Undefined value on the argument stack. The value is interpreted as an omitted function argument.

**Return Values for IrisPushUndef**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-release-all-locks"></a>

### 3.136 IrisReleaseAllLocks

```
int IrisReleaseAllLocks( )
```

**Description**

Performs an argumentless InterSystems IRIS LOCK command to remove all locks currently held by the process.

**Return Values for IrisReleaseAllLocks**

IRIS_SUCCESS The operation was successful.

<a id="BXCI_functions_iris-release-lock"></a>

### 3.137 IrisReleaseLock

```
int IrisReleaseLock(int nsub, int flg)
```

**Arguments**

| nsub | Number of subscripts in the lock reference. |
| --- | --- |
| flg | Modifiers to the lock command. Valid values are one or both of IRIS IMMEDIATE RELEASE<br>_ _<br>and IRIS SHARED LOCK.<br>_ _ |

**Description**

Executes an InterSystems IRIS LOCK command to decrement the lock count for the specified lock name. This command will only release one incremental lock at a time.

**Return Values for IrisReleaseLock**

| IRIS FAILURE<br>_ | An unexpected error has occurred. |
| --- | --- |
| IRIS SUCCESS<br>_ | Successful lock. |

<a id="BXCI_functions_iris-secure-start-a"></a>

### 3.138 IrisSecureStartA

Variants: [**IrisSecureStartW**](#BXCI_functions_iris-secure-start-w), [**IrisSecureStartH**](#BXCI_functions_iris-secure-start-h)

```
int IrisSecureStartA(IRIS_ASTRP username, IRIS_ASTRP password, IRIS_ASTRP exename,
                      unsigned long flags, int tout, IRIS_ASTRP prinp, IRIS_ASTRP prout)
```

**Arguments**

| username | Username to authenticate. Use NULL to authenticate as UnknownUseror OS authentication or<br>kerberos credentials cache. |
| --- | --- |
| password | Password to authenticate with. Use NULL to authenticate as UnknownUser or OS authentication<br>or kerberos credentials cache. |
| exename | Callin executable name (or other process identifier). This user-defined string will show up in<br>JOBEXAM and in audit records. NULL is a valid value. |
| flags | One or more of the terminal settings listed below. |
| tout | The timeout specified in seconds. Default is 0. If 0 is specified, the timeout will never expire.The<br>timeout applies only to waiting for an available partition, not the time associated with initializing<br>the partition, waiting for internal resources, opening the principal input and output devices, etc. |
| prinp | String that defines the principal input device for InterSystems IRIS. An empty string (prinp.len<br>== 0) implies using the standard input device for the process. A NULL pointer ((void *) 0)<br>implies using the NULL device. |
| prout | String that defines the principal output device for InterSystems IRIS. An empty string (prout.len<br>== 0) implies using the standard output device for the process. A NULL pointer ((void *) 0)<br>implies using the NULL device. |

**Description**

Calls into InterSystems IRIS to set up a process..

The input and output devices (*prinp* and *prout*) are opened when this command is executed, not deferred until the first I/O operation. By contrast, normally when you initiate a connection, InterSystems IRIS does not open the principal input or output device until it is first used.

Valid values for the *flags* variable are:

- IRIS_PROGMODE — InterSystems IRIS should treat the connection as one in Programmer mode, rather than the Application mode. This means that distinct errors are reported to the calling function and the connection remains active. (By default, a Callin connection is like execution of a routine in application mode. Any runtime error detected by InterSystems IRIS results in closing the connection and returning error IRIS_CONBROKEN for both the current operation and any subsequent attempts to use Callin without establishing a new connection.)
- IRIS_TTALL — Default. InterSystems IRIS should initialize the terminal's settings and restore them across each call into, and return from, the interface.
- IRIS_TTCALLIN — InterSystems IRIS should initialize the terminal each time it is called but should restore it only when [**IrisEnd**](#BXCI_functions_iris-end) is called or the connection is broken.
- IRIS_TTSTART — InterSystems IRIS should initialize the terminal when the connection is formed and reset it when the connection is terminated.
- IRIS_TTNEVER — InterSystems IRIS should not alter the terminal's settings.
- IRIS_TTNONE — InterSystems IRIS should not do any output or input from the principal input/output devices. This is equivalent to specifying the null device for principal input and principal output. **Read** commands from principal input generate an <ENDOFFILE> error and **Write** command to principal output are ignored.
- IRIS_TTNOUSE — This flag is allowed with IRIS_TTALL, IRIS_TTCALLIN, and IRIS_TTSTART. It is implicitly set by the flags IRIS_TTNEVER and IRIS_TTNONE. It indicates that InterSystems IRIS **Open** and **Use** commands are not allowed to alter the terminal, subsequent to the initial open of principal input and principal output.

**Return Values for IrisSecureStartA**

| IRIS ACCESSDENIED<br>_ | Authentication has failed. Check the audit log for the real authentication<br>error. |
| --- | --- |
| IRIS ALREADYCON<br>_ | Connection already existed. Returned if you call IrisSecureStartH from<br>a $ZF function. |
| IRIS CHANGEPASSWORD<br>_ | Password change required. This return value is only returned if you are<br>using InterSystems authentication. |
| IRIS CONBROKEN<br>_ | Connection was formed and then broken, and IrisEnd has not been<br>called to clean up. |
| IRIS FAILURE<br>_ | An unexpected error has occurred. |
| IRIS STRTOOLONG<br>_ | prinp or prout is too long. |
| IRIS SUCCESS<br>_ | Connection formed. |

The flags parameter(s) convey information about how your C program will behave and how you want InterSystems IRIS to set terminal characteristics. The safest, but slowest, route is to have InterSystems IRIS set and restore terminal settings for each call into ObjectScript. However, you can save ObjectScript overhead by handling more of that yourself, and collecting only information that matters to your program. The parameter IRIS_TTNEVER requires the least overhead.

<a id="BXCI_functions_iris-secure-start-h"></a>

### 3.139 IrisSecureStartH

Variants: [**IrisSecureStartA**](#BXCI_functions_iris-secure-start-a), [**IrisSecureStartW**](#BXCI_functions_iris-secure-start-w)

```
int IrisSecureStartH(IRISHSTRP username, IRISHSTRP password, IRISHSTRP exename,
                      unsigned long flags, int tout, IRISHSTRP prinp, IRISHSTRP prout)
```

**Arguments**

| username | Username to authenticate. Use NULL to authenticate as UnknownUseror OS authentication or<br>kerberos credentials cache. |
| --- | --- |
| password | Password to authenticate with. Use NULL to authenticate as UnknownUser or OS authentication<br>or kerberos credentials cache. |
| exename | Callin executable name (or other process identifier). This user-defined string will show up in<br>JOBEXAM and in audit records. NULL is a valid value. |
| flags | One or more of the terminal settings listed below. |
| tout | The timeout specified in seconds. Default is 0. If 0 is specified, the timeout will never expire.The<br>timeout applies only to waiting for an available partition, not the time associated with initializing<br>the partition, waiting for internal resources, opening the principal input and output devices, etc. |
| prinp | String that defines the principal input device for InterSystems IRIS. An empty string (prinp.len<br>== 0) implies using the standard input device for the process. A NULL pointer ((void *) 0)<br>implies using the NULL device. |
| prout | String that defines the principal output device for InterSystems IRIS. An empty string (prout.len<br>== 0) implies using the standard output device for the process. A NULL pointer ((void *) 0)<br>implies using the NULL device. |

**Description**

Calls into InterSystems IRIS to set up a process..

The input and output devices (*prinp* and *prout*) are opened when this command is executed, not deferred until the first I/O operation. By contrast, normally when you initiate a connection, InterSystems IRIS does not open the principal input or output device until it is first used.

Valid values for the *flags* variable are:

- IRIS_PROGMODE — InterSystems IRIS should treat the connection as one in Programmer mode, rather than the Application mode. This means that distinct errors are reported to the calling function and the connection remains active. (By default, a Callin connection is like execution of a routine in application mode. Any runtime error detected by InterSystems IRIS results in closing the connection and returning error IRIS_CONBROKEN for both the current operation and any subsequent attempts to use Callin without establishing a new connection.)
- IRIS_TTALL — Default. InterSystems IRIS should initialize the terminal's settings and restore them across each call into, and return from, the interface.
- IRIS_TTCALLIN — InterSystems IRIS should initialize the terminal each time it is called but should restore it only when [**IrisEnd**](#BXCI_functions_iris-end) is called or the connection is broken.
- IRIS_TTSTART — InterSystems IRIS should initialize the terminal when the connection is formed and reset it when the connection is terminated.
- IRIS_TTNEVER — InterSystems IRIS should not alter the terminal's settings.
- IRIS_TTNONE — InterSystems IRIS should not do any output or input from the principal input/output devices. This is equivalent to specifying the null device for principal input and principal output. **Read** commands from principal input generate an <ENDOFFILE> error and **Write** command to principal output are ignored.
- IRIS_TTNOUSE — This flag is allowed with IRIS_TTALL, IRIS_TTCALLIN, and IRIS_TTSTART. It is implicitly set by the flags IRIS_TTNEVER and IRIS_TTNONE. It indicates that InterSystems IRIS **Open** and **Use** commands are not allowed to alter the terminal, subsequent to the initial open of principal input and principal output.

**Return Values for IrisSecureStartH**

| IRIS ACCESSDENIED<br>_ | Authentication has failed. Check the audit log for the real authentication<br>error. |
| --- | --- |
| IRIS ALREADYCON<br>_ | Connection already existed. Returned if you call IrisSecureStartH from<br>a $ZF function. |
| IRIS CHANGEPASSWORD<br>_ | Password change required. This return value is only returned if you are<br>using InterSystems authentication. |
| IRIS CONBROKEN<br>_ | Connection was formed and then broken, and IrisEnd has not been<br>called to clean up. |
| IRIS FAILURE<br>_ | An unexpected error has occurred. |
| IRIS STRTOOLONG<br>_ | prinp or prout is too long. |
| IRIS SUCCESS<br>_ | Connection formed. |

The flags parameter(s) convey information about how your C program will behave and how you want InterSystems IRIS to set terminal characteristics. The safest, but slowest, route is to have InterSystems IRIS set and restore terminal settings for each call into ObjectScript. However, you can save ObjectScript overhead by handling more of that yourself, and collecting only information that matters to your program. The parameter IRIS_TTNEVER requires the least overhead.

<a id="BXCI_functions_iris-secure-start-w"></a>

### 3.140 IrisSecureStartW

Variants: [**IrisSecureStartA**](#BXCI_functions_iris-secure-start-a), [**IrisSecureStartH**](#BXCI_functions_iris-secure-start-h)

```
int IrisSecureStartW(IRISWSTRP username, IRISWSTRP password, IRISWSTRP exename,
                      unsigned long flags, int tout, IRISWSTRP prinp, IRISWSTRP prout)
```

**Arguments**

| username | Username to authenticate. Use NULL to authenticate as UnknownUseror OS authentication or<br>kerberos credentials cache. |
| --- | --- |
| password | Password to authenticate with. Use NULL to authenticate as UnknownUser or OS authentication<br>or kerberos credentials cache. |
| exename | Callin executable name (or other process identifier). This user-defined string will show up in<br>JOBEXAM and in audit records. NULL is a valid value. |
| flags | One or more of the terminal settings listed below. |
| tout | The timeout specified in seconds. Default is 0. If 0 is specified, the timeout will never expire.The<br>timeout applies only to waiting for an available partition, not the time associated with initializing<br>the partition, waiting for internal resources, opening the principal input and output devices, etc. |
| prinp | String that defines the principal input device for InterSystems IRIS. An empty string (prinp.len<br>== 0) implies using the standard input device for the process. A NULL pointer ((void *) 0)<br>implies using the NULL device. |
| prout | String that defines the principal output device for InterSystems IRIS. An empty string (prout.len<br>== 0) implies using the standard output device for the process. A NULL pointer ((void *) 0)<br>implies using the NULL device. |

**Description**

Calls into InterSystems IRIS to set up a process..

The input and output devices (*prinp* and *prout*) are opened when this command is executed, not deferred until the first I/O operation. By contrast, normally when you initiate a connection, InterSystems IRIS does not open the principal input or output device until it is first used.

Valid values for the *flags* variable are:

- IRIS_PROGMODE — InterSystems IRIS should treat the connection as one in Programmer mode, rather than the Application mode. This means that distinct errors are reported to the calling function and the connection remains active. (By default, a Callin connection is like execution of a routine in application mode. Any runtime error detected by InterSystems IRIS results in closing the connection and returning error IRIS_CONBROKEN for both the current operation and any subsequent attempts to use Callin without establishing a new connection.)
- IRIS_TTALL — Default. InterSystems IRIS should initialize the terminal's settings and restore them across each call into, and return from, the interface.
- IRIS_TTCALLIN — InterSystems IRIS should initialize the terminal each time it is called but should restore it only when [**IrisEnd**](#BXCI_functions_iris-end) is called or the connection is broken.
- IRIS_TTSTART — InterSystems IRIS should initialize the terminal when the connection is formed and reset it when the connection is terminated.
- IRIS_TTNEVER — InterSystems IRIS should not alter the terminal's settings.
- IRIS_TTNONE — InterSystems IRIS should not do any output or input from the principal input/output devices. This is equivalent to specifying the null device for principal input and principal output. **Read** commands from principal input generate an <ENDOFFILE> error and **Write** command to principal output are ignored.
- IRIS_TTNOUSE — This flag is allowed with IRIS_TTALL, IRIS_TTCALLIN, and IRIS_TTSTART. It is implicitly set by the flags IRIS_TTNEVER and IRIS_TTNONE. It indicates that InterSystems IRIS **Open** and **Use** commands are not allowed to alter the terminal, subsequent to the initial open of principal input and principal output.

**Return Values for IrisSecureStartW**

| IRIS ACCESSDENIED<br>_ | Authentication has failed. Check the audit log for the real authentication<br>error. |
| --- | --- |
| IRIS ALREADYCON<br>_ | Connection already existed. Returned if you call IrisSecureStartH from<br>a $ZF function. |
| IRIS CHANGEPASSWORD<br>_ | Password change required. This return value is only returned if you are<br>using InterSystems authentication. |
| IRIS CONBROKEN<br>_ | Connection was formed and then broken, and IrisEnd has not been<br>called to clean up. |
| IRIS FAILURE<br>_ | An unexpected error has occurred. |
| IRIS STRTOOLONG<br>_ | prinp or prout is too long. |
| IRIS SUCCESS<br>_ | Connection formed. |

The flags parameter(s) convey information about how your C program will behave and how you want InterSystems IRIS to set terminal characteristics. The safest, but slowest, route is to have InterSystems IRIS set and restore terminal settings for each call into ObjectScript. However, you can save ObjectScript overhead by handling more of that yourself, and collecting only information that matters to your program. The parameter IRIS_TTNEVER requires the least overhead.

<a id="BXCI_functions_iris-set-dir"></a>

### 3.141 IrisSetDir

```
int IrisSetDir(char * dir)
```

**Arguments**

*dir* Pointer to the directory name string.

**Description**

Dynamically sets the name of the manager's directory (IrisSys\Mgr) at runtime. On Windows, the shared library version of InterSystems IRIS requires the use of this function to identify the managers directory for the installation.

**Return Values for IrisSetDir**

| IRIS FAILURE<br>_ | Returns if called from a $ZF function (rather than from within a Callin exe-<br>cutable). |
| --- | --- |
| IRIS SUCCESS<br>_ | Control function performed. |

<a id="BXCI_functions_iris-set-property"></a>

### 3.142 IrisSetProperty

```
int IrisSetProperty( )
```

**Description**

Stores the value of the property defined by **IrisPushProperty**. The value must be pushed onto the argument stack before this call.

**Return Values for IrisSetProperty**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-signal"></a>

### 3.143 IrisSignal

```
int IrisSignal(int signal)
```

**Arguments**

*signal* The operating system's signal value.

**Description**

Passes on signals caught by user's program to InterSystems IRIS.

This function is very similar to **IrisAbort**, but allows passing of any known signal value from a thread or user side of the connection to the InterSystems IRIS side, for whatever action might be appropriate. For example, this could be used to pass signals intercepted in a user-defined signal handler on to InterSystems IRIS.

**Example**

```
rc = IrisSignal(CTRL_C_EVENT); // Windows response to Ctrl-C
rc = IrisSignal(CTRL_C_EVENT); // UNIX response to Ctrl-C
```

**Return Values for IrisSignal**

| IRIS CONBROKEN<br>_ | Connection has been broken. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS NOTINIRIS<br>_ | The Callin partner is not in InterSystems IRIS at this time. |
| IRIS SUCCESS<br>_ | Connection formed. |

<a id="BXCI_functions_iris-spc-receive"></a>

### 3.144 IrisSPCReceive

```
int IrisSPCReceive(int * lenp, Callin_char_t * ptr)
```

**Arguments**

| lenp | Maximum length to receive. Modified on return to indicate number of bytes actually received. |
| --- | --- |
| ptr | Pointer to buffer that will receive message. Must be at least lenp bytes. |

**Description**

Receive single-process-communication message. The current device must be a TCP device opened in SPC mode, or IRIS_ERFUNCTION will be returned.

**Return Values for IrisSPCReceive**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERFUNCTION<br>_ | Current device is not TCP device or is not connected. |
| IRIS SUCCESS<br>_ | The operation was successful. |

<a id="BXCI_functions_iris-spc-send"></a>

### 3.145 IrisSPCSend

```
int IrisSPCSend(int len, const Callin_char_t * ptr)
```

**Arguments**

| len | Length of message in bytes. |
| --- | --- |
| ptr | Pointer to string containing message. |

**Description**

Send a single-process-communication message. The current device must be a TCP device opened in SPC mode, or IRIS_ERFUNCTION will be returned.

**Return Values for IrisSPCSend**

| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error. |
| --- | --- |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS ERSYSTEM<br>_ | Either the database engine generated a <SYSTEM> error, or Callin detected<br>an internal data inconsistency. |
| IRIS ERFUNCTION<br>_ | Current device is not TCP device or is not connected. |
| IRIS ERARGSTACK<br>_ | Argument stack overflow. |
| IRIS ERSTRINGSTACK<br>_ | String stack overflow. |
| IRIS SUCCESS<br>_ | The operation was successful. |
| Any InterSystems IRIS error | From translating a name. |

<a id="BXCI_functions_iris-start-a"></a>

### 3.146 IrisStartA

Variants: [**IrisStartW**](#BXCI_functions_iris-start-w), [**IrisStartH**](#BXCI_functions_iris-start-h)

```
int IrisStartA(unsigned long flags, int tout, IRIS_ASTRP prinp, IRIS_ASTRP prout)
```

**Arguments**

| flags | One or more of the values listed in the description below. |
| --- | --- |
| tout | The timeout specified in seconds. Default is 0. If 0 is specified, the timeout will never expire.The<br>timeout applies only to waiting for an available partition, not the time associated with initializing<br>the partition, waiting for internal resources, opening the principal input and output devices, etc. |
| prinp | String that defines the principal input device for InterSystems IRIS. An empty string (prinp.len<br>== 0) implies using the principal device for the process. A NULL pointer ((void *) 0) implies<br>using the NULL device. |
| prout | String that defines the principal output device for InterSystems IRIS. An empty string (prout.len<br>== 0) implies using the principal device for the process. A NULL pointer ((void *) 0) implies<br>using the NULL device. |

**Description**

Calls into InterSystems IRIS to set up an InterSystems IRIS process.

The input and output devices (*prinp* and *prout*) are opened when this command is executed, not deferred until the first I/O operation. By contrast, normally when you initiate a connection, InterSystems IRIS does not open the principal input or output device until it is first used.

Valid values for the *flags* variable are:

- IRIS_PROGMODE — InterSystems IRIS should treat the connection as one in Programmer mode, rather than the Application mode. This means that distinct errors are reported to the calling function and the connection remains active. (By default, a Callin connection is like execution of a routine in application mode. Any runtime error detected by InterSystems IRIS results in closing the connection and returning error IRIS_CONBROKEN for both the current operation and any subsequent attempts to use Callin without establishing a new connection.)
- IRIS_TTALL — Default. InterSystems IRIS should initialize the terminal's settings and restore them across each call into, and return from, the interface.
- IRIS_TTCALLIN — InterSystems IRIS should initialize the terminal each time it is called but should restore it only when **IrisEnd** is called or the connection is broken.
- IRIS_TTSTART — InterSystems IRIS should initialize the terminal when the connection is formed and reset it when the connection is terminated.
- IRIS_TTNEVER — InterSystems IRIS should not alter the terminal's settings.
- IRIS_TTNONE — InterSystems IRIS should not do any output or input from the principal input/output devices. This is equivalent to specifying the null device for principal input and principal output. **Read** commands from principal input generate an <ENDOFFILE> error and **Write** command to principal output are ignored.
- IRIS_TTNOUSE — This flag is allowed with IRIS_TTALL, IRIS_TTCALLIN, and IRIS_TTSTART. It is implicitly set by the flags IRIS_TTNEVER and IRIS_TTNONE. It indicates that InterSystems IRIS **Open** and **Use** commands are not allowed to alter the terminal, subsequent to the initial open of principal input and principal output.

**Return Values for IrisStartA**

| IRIS ALREADYCON<br>_ | Connection already existed. Returned if you call IrisStartA from a $ZF<br>function. |
| --- | --- |
| IRIS CONBROKEN<br>_ | Connection was formed and then broken, and IrisEndA has not been called<br>to clean up. |
| IRIS FAILURE<br>_ | An unexpected error has occurred. |
| IRIS STRTOOLONG<br>_ | prinp or prout is too long. |
| IRIS SUCCESS<br>_ | Connection formed. |

The flags parameter(s) convey information about how your C program will behave and how you want InterSystems IRIS to set terminal characteristics. The safest, but slowest, route is to have InterSystems IRIS set and restore terminal settings for each call into ObjectScript. However, you can save ObjectScript overhead by handling more of that yourself, and collecting only information that matters to your program. The parameter IRIS_TTNEVER requires the least overhead.

**Example**

An InterSystems IRIS process is started. The terminal is reset after each interface Callin function. The start fails if a partition is not allocated within 20 seconds. The file `dobackup` is used for input. It contains an ObjectScript script for an InterSystems IRIS backup. Output appears on the terminal.

```
IRIS_ASTR inpdev;
IRIS_ASTR outdev;
int rc;
strcpy(inpdev.str, "[BATCHDIR]dobackup");
inpdev.len = strlen(inpdev.str);
strcpy(outdev.str,"");
outdev.len = strlen(outdev.str);
rc = IrisStartA(IRIS_TTALL|IRIS_TTNOUSE,0,inpdev,outdev);
```

<a id="BXCI_functions_iris-start-h"></a>

### 3.147 IrisStartH

Variants: [**IrisStartA**](#BXCI_functions_iris-start-a), [**IrisStartW**](#BXCI_functions_iris-start-w)

```
int IrisStartH(unsigned long flags,int tout,IRISHSTRP prinp,IRISHSTRP prout)
```

**Arguments**

| flags | One or more of the values listed in the description below. |
| --- | --- |
| tout | The timeout specified in seconds. Default is 0. If 0 is specified, the timeout will never expire.The<br>timeout applies only to waiting for an available partition, not the time associated with initializing<br>the partition, waiting for internal resources, opening the principal input and output devices, etc. |
| prinp | String that defines the principal input device for InterSystems IRIS. An empty string (prinp.len<br>== 0) implies using the principal device for the process. A NULL pointer ((void *) 0) implies<br>using the NULL device. |
| prout | String that defines the principal output device for InterSystems IRIS. An empty string (prout.len<br>== 0) implies using the principal device for the process. A NULL pointer ((void *) 0) implies<br>using the NULL device. |

**Description**

Calls into InterSystems IRIS to set up an InterSystems IRIS process.

The input and output devices (*prinp* and *prout*) are opened when this command is executed, not deferred until the first I/O operation. By contrast, normally when you initiate a connection, InterSystems IRIS does not open the principal input or output device until it is first used.

Valid values for the *flags* variable are:

- IRIS_PROGMODE — InterSystems IRIS should treat the connection as one in Programmer mode, rather than the Application mode. This means that distinct errors are reported to the calling function and the connection remains active. (By default, a Callin connection is like execution of a routine in application mode. Any runtime error detected by InterSystems IRIS results in closing the connection and returning error IRIS_CONBROKEN for both the current operation and any subsequent attempts to use Callin without establishing a new connection.)
- IRIS_TTALL — Default. InterSystems IRIS should initialize the terminal's settings and restore them across each call into, and return from, the interface.
- IRIS_TTCALLIN — InterSystems IRIS should initialize the terminal each time it is called but should restore it only when **IrisEnd** is called or the connection is broken.
- IRIS_TTSTART — InterSystems IRIS should initialize the terminal when the connection is formed and reset it when the connection is terminated.
- IRIS_TTNEVER — InterSystems IRIS should not alter the terminal's settings.
- IRIS_TTNONE — InterSystems IRIS should not do any output or input from the principal input/output devices. This is equivalent to specifying the null device for principal input and principal output. **Read** commands from principal input generate an <ENDOFFILE> error and **Write** command to principal output are ignored.
- IRIS_TTNOUSE — This flag is allowed with IRIS_TTALL, IRIS_TTCALLIN, and IRIS_TTSTART. It is implicitly set by the flags IRIS_TTNEVER and IRIS_TTNONE. It indicates that InterSystems IRIS **Open** and **Use** commands are not allowed to alter the terminal, subsequent to the initial open of principal input and principal output.

**Return Values for IrisStartH**

| IRIS ALREADYCON<br>_ | Connection already existed. Returned if you call IrisStartH from a $ZF<br>function. |
| --- | --- |
| IRIS CONBROKEN<br>_ | Connection was formed and then broken, and IrisEndH has not been called<br>to clean up. |
| IRIS FAILURE<br>_ | An unexpected error has occurred. |
| IRIS STRTOOLONG<br>_ | prinp or prout is too long. |
| IRIS SUCCESS<br>_ | Connection formed. |

The flags parameter(s) convey information about how your C program will behave and how you want InterSystems IRIS to set terminal characteristics. The safest, but slowest, route is to have InterSystems IRIS set and restore terminal settings for each call into ObjectScript. However, you can save ObjectScript overhead by handling more of that yourself, and collecting only information that matters to your program. The parameter IRIS_TTNEVER requires the least overhead.

**Example**

An InterSystems IRIS process is started. The terminal is reset after each interface Callin function. The start fails if a partition is not allocated within 20 seconds. The file `dobackup` is used for input. It contains an ObjectScript script for an InterSystems IRIS backup. Output appears on the terminal.

```
inpdev;
outdev;
int rc;
strcpy(inpdev.str, "[BATCHDIR]dobackup");
inpdev.len = strlen(inpdev.str);
strcpy(outdev.str,"");
outdev.len = strlen(outdev.str);
rc = IrisStartH(IRIS_TTALL|IRIS_TTNOUSE,0,inpdev,outdev);
```

<a id="BXCI_functions_iris-start-w"></a>

### 3.148 IrisStartW

Variants: [**IrisStartA**](#BXCI_functions_iris-start-a), [**IrisStartH**](#BXCI_functions_iris-start-h)

```
int IrisStartW(unsigned long flags,int tout,IRISWSTRP prinp,IRISWSTRP prout)
```

**Arguments**

| flags | One or more of the values listed in the description below. |
| --- | --- |
| tout | The timeout specified in seconds. Default is 0. If 0 is specified, the timeout will never expire.The<br>timeout applies only to waiting for an available partition, not the time associated with initializing<br>the partition, waiting for internal resources, opening the principal input and output devices, etc. |
| prinp | String that defines the principal input device for InterSystems IRIS. An empty string (prinp.len<br>== 0) implies using the principal device for the process. A NULL pointer ((void *) 0) implies<br>using the NULL device. |
| prout | String that defines the principal output device for InterSystems IRIS. An empty string (prout.len<br>== 0) implies using the principal device for the process. A NULL pointer ((void *) 0) implies<br>using the NULL device. |

**Description**

Calls into InterSystems IRIS to set up an InterSystems IRIS process.

The input and output devices (*prinp* and *prout*) are opened when this command is executed, not deferred until the first I/O operation. By contrast, normally when you initiate a connection, InterSystems IRIS does not open the principal input or output device until it is first used.

Valid values for the *flags* variable are:

- IRIS_PROGMODE — InterSystems IRIS should treat the connection as one in Programmer mode, rather than the Application mode. This means that distinct errors are reported to the calling function and the connection remains active. (By default, a Callin connection is like execution of a routine in application mode. Any runtime error detected by InterSystems IRIS results in closing the connection and returning error IRIS_CONBROKEN for both the current operation and any subsequent attempts to use Callin without establishing a new connection.)
- IRIS_TTALL — Default. InterSystems IRIS should initialize the terminal's settings and restore them across each call into, and return from, the interface.
- IRIS_TTCALLIN — InterSystems IRIS should initialize the terminal each time it is called but should restore it only when [**IrisEnd**](#BXCI_functions_iris-end) is called or the connection is broken.
- IRIS_TTSTART — InterSystems IRIS should initialize the terminal when the connection is formed and reset it when the connection is terminated.
- IRIS_TTNEVER — InterSystems IRIS should not alter the terminal's settings.
- IRIS_TTNONE — InterSystems IRIS should not do any output or input from the principal input/output devices. This is equivalent to specifying the null device for principal input and principal output. **Read** commands from principal input generate an <ENDOFFILE> error and **Write** command to principal output are ignored.
- IRIS_TTNOUSE — This flag is allowed with IRIS_TTALL, IRIS_TTCALLIN, and IRIS_TTSTART. It is implicitly set by the flags IRIS_TTNEVER and IRIS_TTNONE. It indicates that InterSystems IRIS **Open** and **Use** commands are not allowed to alter the terminal, subsequent to the initial open of principal input and principal output.

**Return Values for IrisStartW**

| IRIS ALREADYCON<br>_ | Connection already existed. Returned if you call IrisStartW from a $ZF<br>function. |
| --- | --- |
| IRIS CONBROKEN<br>_ | Connection was formed and then broken, and IrisEndW has not been<br>called to clean up. |
| IRIS FAILURE<br>_ | An unexpected error has occurred. |
| IRIS STRTOOLONG<br>_ | prinp or prout is too long. |
| IRIS SUCCESS<br>_ | Connection formed. |

The flags parameter(s) convey information about how your C program will behave and how you want InterSystems IRIS to set terminal characteristics. The safest, but slowest, route is to have InterSystems IRIS set and restore terminal settings for each call into ObjectScript. However, you can save ObjectScript overhead by handling more of that yourself, and collecting only information that matters to your program. The parameter IRIS_TTNEVER requires the least overhead.

**Example**

An InterSystems IRIS process is started. The terminal is reset after each interface Callin function. The start fails if a partition is not allocated within 20 seconds. The file `dobackup` is used for input. It contains an ObjectScript script for an InterSystems IRIS backup. Output appears on the terminal.

```
inpdev;
outdev;
int rc;
strcpy(inpdev.str, "[BATCHDIR]dobackup");
inpdev.len = strlen(inpdev.str);
strcpy(outdev.str,"");
outdev.len = strlen(outdev.str);
rc = IrisStartW(IRIS_TTALL|IRIS_TTNOUSE,0,inpdev,outdev);
```

<a id="BXCI_functions_iris-tcommit"></a>

### 3.149 IrisTCommit

```
int IrisTCommit( )
```

**Description**

Executes an InterSystems IRIS TCommit command.

**Return Values for IrisTCommit**

IRIS_SUCCESS TCommit was successful.

<a id="BXCI_functions_iris-tlevel"></a>

### 3.150 IrisTLevel

```
int IrisTLevel( )
```

**Description**

Returns the current nesting level ($TLEVEL) for transaction processing.

**Return Values for IrisTLevel**

IRIS_SUCCESS TLevel was successful.

<a id="BXCI_functions_iris-trollback"></a>

### 3.151 IrisTRollback

```
int IrisTRollback(int nlev)
```

**Arguments**

*nlev* Determines how many levels to roll back, (all levels if 0, one level if 1).

**Description**

Executes an InterSystems IRIS TRollback command. If *nlev* is 0, rolls back all transactions in progress (no matter how many levels of TSTART were issued) and resets $TLEVEL to 0. If *nlev* is 1, rolls back the current level of nested transactions (the one initiated by the most recent TSTART) and decrements $TLEVEL by 1.

**Return Values for IrisTRollback**

IRIS_SUCCESS TStart was successful.

<a id="BXCI_functions_iris-tstart"></a>

### 3.152 IrisTStart

```
int IrisTStart( )
```

**Description**

Executes an InterSystems IRIS TStart command.

**Return Values for IrisTStart**

IRIS_SUCCESS TStart was successful.

<a id="BXCI_functions_iris-type"></a>

### 3.153 IrisType

```
int IrisType( )
```

**Description**

Returns the native type of the item returned by **IrisEvalA**, **IrisEvalW**, or **IrisEvalH** as the function value.

**Return Values for IrisType**

| IRIS ASTRING<br>_ | 8-bit string. |
| --- | --- |
| IRIS CONBROKEN<br>_ | Connection has been closed due to a serious error condition or RESJOB. |
| IRIS DOUBLE<br>_ | 64-bit floating point. |
| IRIS ERSYSTEM<br>_ | Either ObjectScript generated a <SYSTEM> error, or if called from a $ZF<br>function, an internal counter may be out of sync. |
| IRIS IEEE DBL<br>_ _ | 64-bit IEEE floating point. |
| IRIS INT<br>_ | 32-bit integer. |
| IRIS NOCON<br>_ | No connection has been established. |
| IRIS NORES<br>_ | No result whose type can be returned (no call to IrisEvalA or IrisEvalW<br>preceded this call). |
| IRIS OREF<br>_ | InterSystems IRIS object reference. |
| IRIS WSTRING<br>_ | Unicode string. |

**Example**

```
rc = IrisType();
```

<a id="BXCI_functions_iris-un-pop"></a>

### 3.154 IrisUnPop

```
int IrisUnPop( )
```

**Description**

Restores the stack entry from **IrisPop**.

**Return Values for IrisUnPop**

| IRIS NORES<br>_ | No result whose type can be returned has preceded this call. |
| --- | --- |
| IRIS SUCCESS<br>_ | The operation was successful. |
