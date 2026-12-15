---
id: GSTRLOC
title: String Localization and Message Dictionaries
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 16
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GSTRLOC.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=GSTRLOC"
generated_by: pdf2md.py 1.0.0
---

# String Localization and Message Dictionaries

## Contents

- [1 Introduction to String Localization](#1-introduction-to-string-localization)
  - [1.1 Localization Basics](#GSTRLOC_basics)
  - [1.2 Localization Macros](#GSTRLOC_macros)
  - [1.3 Macro Details](#GSTRLOC_macros_args)
  - [1.4 Message Arguments and $$$FormatText Macros](#GSTRLOC_macros_formattext)
  - [1.5 See Also](#GSTRLOC_intro_seealso)
- [2 Message Dictionaries](#2-message-dictionaries)
  - [2.1 Organization of a Message Dictionary](#GSTRLOC_msgdict_org)
  - [2.2 Message Dictionary Storage](#GSTRLOC_msgdict_global)
  - [2.3 See Also](#GSTRLOC_msgdict_seealso)
- [3 XML Message Files](#3-xml-message-files)
  - [3.1 <MsgFile> Element](#GSTRLOC_msgfile_element)
  - [3.2 <MsgDomain> Element](#GSTRLOC_msgfile_domain)
  - [3.3 <Message> Element](#GSTRLOC_msgfile_message)
  - [3.4 See Also](#GSTRLOC_msgfile_seealso)
- [4 Managing a Message Dictionary](#4-managing-a-message-dictionary)
  - [4.1 Importing Messages](#GSTRLOC_managing_import)
    - [4.1.1 Importing a Specific XML Message File](#GSTRLOC_managing_import_file)
    - [4.1.2 Importing All the XML Message Files in a Directory](#GSTRLOC_managing_import_directory)
  - [4.2 Exporting Messages](#GSTRLOC_managing_export)
    - [4.2.1 Exporting Specific Domains in One Language](#GSTRLOC_managing_export_onelang)
    - [4.2.2 Exporting All Domains in Specific Languages](#GSTRLOC_managing_export_alldomains)
  - [4.3 Deleting Messages](#GSTRLOC_managing_delete)
  - [4.4 Listing Languages](#GSTRLOC_managing_list)
  - [4.5 See Also](#GSTRLOC_managing_seealso)

<a id="GSTRLOC_intro"></a>

## 1 Introduction to String Localization

This page provides an overview of string localization in InterSystems products—a key part of the [localization support](GORIENT.md#GORIENT_localization).

<a id="GSTRLOC_basics"></a>

### 1.1 Localization Basics

When you *localize* the text for an application, you create an inventory of text strings in one language, then establish a convention for substituting translated versions of these messages in another language when the application locale is different. Accordingly, InterSystems products support the following process for localizing strings:

1. Developers include localizable strings within their code (within a web application or a Business Intelligence model).

  The mechanisms for this vary, but the most common mechanism is the `$$$Text` macro. In the place of a hardcoded literal string, the developer includes an instance of the `$$$Text` macro, providing values for the macro arguments as follows:

  - The default string
  - The domain to which this string belongs (localization is easier to manage when the strings are grouped into domains)
  - The language code of the default string

For example, instead of this:

```objectscript
 write "Hello world"
```

The developer includes this:

```objectscript
 write $$$Text("Hello world","sampledomain","en-us")
```

2. When the code is compiled, the compiler generates entries in the [message dictionary](#GSTRLOC_msgdict) for each unique instance of the `$$$Text` macro.

  The message dictionary is a global and so can be easily viewed (for example) in the Management Portal. There are class methods to [manage the data](#GSTRLOC_managing).

3. When development is complete, release engineers [export](#GSTRLOC_managing_export) the message dictionary for that domain or for all domains.

  The result is one or more [XML message file](#GSTRLOC_msgfile) that contain the text strings in the original language.

4. Release engineers send these files to translators, requesting translated versions.
5. Translators work with the files using any XML authoring tool they prefer. Essentially they translate text from the original language to a new language, without changing the surrounding XML.
6. Translators return a new file that has the same structure and that:
  - Identifies a new [RFC1766](https://www.ietf.org/rfc/rfc1766.txt) value for the *language* attribute of the `<MsgFile>` element.
  - Contains translated text in the identified language.
7. Release engineers [import](#GSTRLOC_managing_import) the translated XML message files into the same namespace from which the original was exported.

  Translated and original texts coexist in the message dictionary.

8. At runtime, the application chooses which text to display based on the browser default language.

<a id="GSTRLOC_macros"></a>

### 1.2 Localization Macros

This section gives details on the macros used for localization. These macros are contained in `%occMessages.inc`, which is included in `%occInclude.inc`):

- `$$$Text` returns a string
- `$$$TextJS` returns a string that is escaped for use in JavaScript
- `$$$TextHTML` returns a string that is escaped for use in HTML

Each of these macros takes three [arguments](#GSTRLOC_macros_args): the default string, the domain to which this string belongs, and the language code of the default string. When code is compiled, the compiler generates entries in the message dictionary for each unique set of values of the arguments.

<a id="GSTRLOC_macros_args"></a>

### 1.3 Macro Details

The `$$$Text`, `$$$TextJS`, and `$$$TextHTML` macros take the following arguments in order:

**text**

A non-empty literal string. The format used for *text* may be:

`"`*actualText*`"`

Or:

`"@`*textId*`@`*actualText*`"`

Where *textId* is a message ID and *actualText* is the text of the message.

The string *actualText* may consist of any of the following items, separately or in combination:

- Simple text, as permitted by the file format
- Substitution arguments *%1*, *%2*, *%3*, or *%4*
- HTML formatting
- An ObjectScript string expression

  If provided, the *textId* is used as the message ID. If `@`*textId*`@` is not specified, the system generates a new *textId* by calculating the 32–bit CRC (Cyclic Redundancy Check) of this text. If the *textId* is specified and a message already exists with this ID, the existing message is checked to see if it has the same text as *actualText*. If not, an error is reported.

**domain**

  (Optional) String specifying the domain for the new message. If not specified, *domain* defaults to the value of the *DOMAIN* class parameter at compile time and *%response.Domain* at runtime.

**language**

  (Optional) [RFC1766](https://datatracker.ietf.org/doc/rfc1766/) code specifying the language. InterSystems IRIS converts this string to all-lowercase. If not specified, *language* defaults as follows:

- At compile time: `$$$DefaultLanguage`.
- At runtime (within a [CSP-based](GCSP.md#GCSP_intro) web application), the default is *%response.Language*, or if no value is defined for *%response.Language* then `$$$DefaultLanguage`.
- At runtime (in other contexts) : `$$$DefaultLanguage`.

<a id="GSTRLOC_macros_formattext"></a>

### 1.4 Message Arguments and $$$FormatText Macros

If the message text contains arguments (*%1*, *%2*, *%3*, *%4*) you must specify the corresponding substitution text before displaying the text. Because `$$$Text` returns a string, you can use any string operation native to your coding language. For example, in JavaScript:

```objectscript
 var prompt = '#($$$TextHTML("Remove user %1 from this Role?"))#';
 prompt = prompt.replace(/%1/g,member.userName);
```

InterSystems provides additional macros that enable you to substitute text for message arguments:

- `$$$FormatText`
- `$$$FormatTextJS` (applies JavaScript escaping to the $$$FormatText result)
- `$$$FormatTextHTML` (applies HTML escaping to the $$$FormatText result)

These macros are in `%occMessages.inc`, which is included in `%occInclude.inc`. These macros take the following arguments in order:

**text**

The message text, a string. Use the value returned by [$$$Text](#GSTRLOC_macros).

**arg1, arg2, and so on**

Substitution text for the message arguments.

<a id="GSTRLOC_intro_seealso"></a>

### 1.5 See Also

- [Introduction to CSP-Based Web Applications](GCSP.md#GCSP_intro)
- [System Macros](RCOS.md#RCOS_appx_sysmacros)
- [Message Dictionaries](#GSTRLOC_msgdict)
- [XML Message Files](#GSTRLOC_msgfile)
- [Managing a Message Dictionary](#GSTRLOC_managing)

<a id="GSTRLOC_msgdict"></a>

## 2 Message Dictionaries

[String localization](#GSTRLOC_intro) uses message dictionaries.

<a id="GSTRLOC_msgdict_org"></a>

### 2.1 Organization of a Message Dictionary

The term *message dictionary* refers to a global (or part of a global) that stores localizable messages. Each namespace has a message dictionary. The global contains text strings organized by domain name, language name, and message ID.

- The *text* of each message is a string of up to 32K characters. The string may be longer if the database has long strings enabled, but the default maximum is 32K. A message may consist solely of text, or it may also contain one or more parameters specified by *%1*, *%2*, etc. You can replace these parameters with text (such as a file name within an error message) when the application page needs to display the message.
- A *domain* name is any arbitrary string. It identifies a group of related text items, such as all messages for a specific application or page. If you assign a domain to a set of messages, you can later perform a particular operation on all messages with the same domain.

  A domain name is case-sensitive and may contain upper- and lowercase characters. If a domain name begins with `%`, InterSystems considers all of the messages in that domain to be system messages that are visible in all namespaces. Otherwise, when you create a message it is visible only in the namespace in which it is defined.

- A *language* name is an all-lowercase language tag that conforms to [RFC1766](https://www.ietf.org/rfc/rfc1766.txt). It consists of one or more parts: a primary language tag (such as `en` or `ja`) optionally followed by a hyphen (-) and a secondary language tag (`en-gb` or `ja-jp`).
- A *message ID* is any arbitrary string; it uniquely identifies a message. The message ID only needs to be unique within a domain. You may assign a message ID or allow the compiler to assign one, depending on the conventions you use to create the message. A message ID is case-sensitive and may contain upper- and lowercase characters.

<a id="GSTRLOC_msgdict_global"></a>

### 2.2 Message Dictionary Storage

The *message dictionary* global is called *^IRIS.Msg*, and its subscripts are (in order) domain, language, and message ID. The value of each node is the text associated with that domain, language, and message ID.

To view *^IRIS.Msg* for a namespace:

1. Start the Management Portal.
2. Switch to the namespace of interest.
3. Click **System Explorer** > **Globals**.
4. In the `IRIS.Msg` row, click **View**.

For example:

```
^IRIS.Msg("mydomain")="en"
^IRIS.Msg("mydomain","en",338288369)="sample string"
^IRIS.Msg("mydomain","en",3486914925)="another sample string"
```

<a id="GSTRLOC_msgdict_seealso"></a>

### 2.3 See Also

- [Introduction to String Localization](#GSTRLOC_intro)
- [XML Message Files](#GSTRLOC_msgfile)
- [Managing a Message Dictionary](#GSTRLOC_managing)

<a id="GSTRLOC_msgfile"></a>

## 3 XML Message Files

An *XML message file* is an export of a [message dictionary](#GSTRLOC_msgdict), which is used in [string localization](#GSTRLOC_intro). This is also the required format for any messages that you wish to import. (For export and import instructions, see [Managing a Message Dictionary](#GSTRLOC_managing).)

Whenever possible, XML message files should use UTF-8 encoding. However, in certain cases a developer or translator might use local platform encodings, such as `shift-jis`, for ease of editing the XML message file. Whatever encoding is used for the XML file, it must be supported by the locale for the application, and it must be able to express the messages for the language.

An XML message file may contain messages for one language and multiple domains.

<a id="GSTRLOC_msgfile_element"></a>

### 3.1 <MsgFile> Element

The `<MsgFile>` element is the top-level container for the XML message file, and there is only one `<MsgFile>` element per file.

The `<MsgFile>` element has one required attribute, *Language*. The value of the `<MsgFile>` *Language* attribute is an all-lowercase [RFC1766](https://www.ietf.org/rfc/rfc1766.txt) code that identifies the language for the file. It consists of one or more parts: a primary language tag (such as `en` or `ja`) optionally followed by a hyphen (-) and a secondary language tag (`en-gb` or `ja-jp`).

In the following example, this language is `"en"` (English).

```xml
<?xml version="1.0" encoding="utf-8" ?>
<MsgFile Language="en">
    <MsgDomain Domain="sample">
        <Message Id="source">Source</Message>
        <Message Id="menu">Samples Menu</Message>
    </MsgDomain>
</MsgFile>
```

`<MsgFile>` must contain at least one `<MsgDomain>` element. It may contain more than one `<MsgDomain>`.

<a id="GSTRLOC_msgfile_domain"></a>

### 3.2 <MsgDomain> Element

The `<MsgDomain>` element has one required attribute, *Domain*. The value of the `<MsgDomain>` *Domain* attribute is one of the domain names that you are using to organize the messages in your application.

Any `<MsgDomain>` element may contain zero or more `<Message>` elements.

<a id="GSTRLOC_msgfile_message"></a>

### 3.3 <Message> Element

The `<Message>` element has one required attribute, *Id*. The value of the `<Message>` *Id* attribute is one of the message ID strings that you are using to organize the messages in your application.

Any `<Message>` element may contain a text string. The string may consist of any of the following items, separately or in combination:

- Simple text, as permitted by the file format
- Substitution arguments `%1`, `%2`, `%3`, or `%4`
- HTML formatting
- A string expression in ObjectScript format

The following example uses `%1`, `%2`, the HTML tag for bold formatting, and the ObjectScript string convention that two successive double quote characters indicate a single double quote:

```xml
<Message>
  The session $Username="&lt;b&gt;%1&lt;/b&gt;" $Roles="&lt;b>%2&lt;/b&gt;"
</Message>
```

<a id="GSTRLOC_msgfile_seealso"></a>

### 3.4 See Also

- [Introduction to String Localization](#GSTRLOC_intro)
- [Message Dictionaries](#GSTRLOC_msgdict)
- [Managing a Message Dictionary](#GSTRLOC_managing)

<a id="GSTRLOC_managing"></a>

## 4 Managing a Message Dictionary

This topic summarizes the `%Library.MessageDictionary` methods that are most commonly used when working with a [message dictionary](#GSTRLOC_msgdict), used in [string localization](#GSTRLOC_intro).

<a id="GSTRLOC_managing_import"></a>

### 4.1 Importing Messages

To import an XML [message file](#GSTRLOC_msgfile), open the Terminal and do the following:

1. Change to the namespace where you are developing the application:

  ```objectscript
   set $namespace = "myNamespace"
  ```

2. Run the import command. By default, each language is in a separate XML message file, with the locale name at the end of the filename. Thus:
  - You can import only those messages in a particular language:

    ```objectscript
     SET file="C:\myLocation\Messages_ja-jp.xml"
     DO ##class(%Library.MessageDictionary).Import(file)
    ```

  - Or, import several languages for the same application:

    ```objectscript
     SET myFiles="C:\myLocation"
     DO ##class(%Library.MessageDictionary).ImportDir(myFiles,"d")
    ```

3. Examine the *^IRIS.Msg* global in the same namespace to see the result.

The following topics summarize both import methods.

<a id="GSTRLOC_managing_import_file"></a>

#### 4.1.1 Importing a Specific XML Message File

The `%Library.MessageDictionary` class method `Import()` has the following signature:

```
classmethod Import(filepath As %String, flag As %String = "") returns %Status
```

Where:

- *filepath* specifies the full pathname of the message file.
- *flag* is an optional flag. If provided, the `d` flag (display) indicates that the Terminal console will display confirmation messages as files are imported. Otherwise, there is no confirmation.

<a id="GSTRLOC_managing_import_directory"></a>

#### 4.1.2 Importing All the XML Message Files in a Directory

The `%Library.MessageDictionary` class method `ImportDir()` has the following signature:

```
classmethod ImportDir(directory As %String, flag As %String = "") returns %Status
```

Where

- *filepath* specifies a directory file. Make sure that only XML message files are in the directory as other XML files generate errors.
- *flag* is an optional flag. If provided, the `d` flag (display) indicates that the Terminal console will display confirmation messages as files are imported. Otherwise, there is no confirmation.

<a id="GSTRLOC_managing_export"></a>

### 4.2 Exporting Messages

To export portions of a message dictionary to an XML message file, do the following within the Terminal:

1. Change to the namespace where you are developing the application:

  ```objectscript
   set $namespace = "myNamespace"
  ```

2. Identify the output file and its location:

  ```objectscript
   SET file="C:\myLocation\Messages.xml"
  ```

3. Run the export command:
  - It may be practical to export only those messages in a particular domain:

    ```objectscript
     DO ##class(%Library.MessageDictionary).ExportDomainList(file,"myDomain")
    ```

  - Or, to export all the messages in the namespace:

    ```objectscript
     DO ##class(%Library.MessageDictionary).Export(file)
    ```

The following topics summarize both export methods.

<a id="GSTRLOC_managing_export_onelang"></a>

#### 4.2.1 Exporting Specific Domains in One Language

The `%Library.MessageDictionary` class method `ExportDomainList()` has the following signature:

```
classmethod ExportDomainList(file As %String,
                             domainList As %String,
                             language As %String) returns %Status
```

Where:

- *file* is a template for the output filename in this format:

  *filepath*`.`*ext*

  The actual output file name appends the *language* value to the *filepath* with an extension of *ext*.

- *domainList* is an optional comma-separated list of domains to be exported.
- *language* is an all-lowercase [RFC1766](https://www.ietf.org/rfc/rfc1766.txt) code. If not provided, the value defaults to the system default language.

<a id="GSTRLOC_managing_export_alldomains"></a>

#### 4.2.2 Exporting All Domains in Specific Languages

The `%Library.MessageDictionary` class method `Export()` has the following signature:

```
classmethod Export(file As %String,
                   languages As %String = "",
                   flag As %String = "") returns %Status
```

Where:

- *file* is a template for the output filename in this format:

  *filepath*`.`*ext*

  The name of the output file is *filepathlanguage-code*`.`*ext*

  For example, if *file* is `c:/temp/mylang_.txt` and *languages* includes the language code `ja-jp`, then one of the output files is named `c:/temp/mylang_ja-jp.txt`

- *languages* is an optional comma-separated list of language codes. Each value in the list must be an all-lowercase [RFC1766](https://www.ietf.org/rfc/rfc1766.txt) code. If *languages* is not specified, or is empty, all languages in the database are exported. Each language is exported to a separate file using the conventions described for the *file* argument.
- *flag* is an optional flag. If provided, the `s` flag (system) indicates that system message dictionaries are to be exported in addition to application message dictionaries. Otherwise, only application message dictionaries are exported.

<a id="GSTRLOC_managing_delete"></a>

### 4.3 Deleting Messages

To delete messages use the following command:

```objectscript
 Set status = ##class(%MessageDictionary).Delete(languages,flag)
```

*languages* is an optional comma-separated list of languages. If *languages* is not specified, all languages are deleted. The default value is to delete application messages only. The `s` flag (system) is an optional flag indicating whether to also delete system messages. The message names associated with include files are always deleted, but not the include files. The `d` flag (display) is also supported.

<a id="GSTRLOC_managing_list"></a>

### 4.4 Listing Languages

To get the list of all languages that have messages loaded for a specified domain, use the `GetLanguages()` method:

```objectscript
 Set list = ##class(%MessageDictionary).GetLanguages(domain,flag)
```

`GetLanguages()` returns a `%ListOfDateTypes` format list of language codes in the standard [RFC1766](https://www.ietf.org/rfc/rfc1766.txt) format and all in lowercase. If *domain* is specified, then only languages that exist for the specified domain are included in the list. Otherwise, all languages are included in the list. The `s` flag (system) is an optional flag indicating whether languages supported by system or application messages are to be returned. The default value is to return the languages for application messages. The `d` flag (display) is also supported.

<a id="GSTRLOC_managing_seealso"></a>

### 4.5 See Also

- [Introduction to String Localization](#GSTRLOC_intro)
- [Message Dictionaries](#GSTRLOC_msgdict)
- [XML Message Files](#GSTRLOC_msgfile)
