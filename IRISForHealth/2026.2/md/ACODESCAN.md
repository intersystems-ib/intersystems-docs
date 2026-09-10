---
id: ACODESCAN
title: Using the Code Scanner
product: IRISForHealth
version: 2026.2
release: Version 2026.2
doc_date: 2026-09-09
pages: 8
source_pdf: PDF/pdfs.zip!pdfs/pdfs/ACODESCAN.pdf
source_url: "https://docs.intersystems.com/irisforhealth20262/csp/docbook/DocBook.UI.Page.cls?KEY=ACODESCAN"
generated_by: pdf2md.py 1.0.0
---

# Using the Code Scanner

## Contents

- [1 ScanDocuments Query](#ACODESCAN_scandocuments)
- [2 ScanDocument Query](#ACODESCAN_scandocument)
- [3 Example](#ACODESCAN_examples)
- [4 Scanning Mapped Code](#ACODESCAN_mapped)
- [5 ModifiedSystemDocuments Query](#ACODESCAN_modifiedsystemdocuments)
- [6 See Also](#ACODESCAN_seealso)

The class `%SYSTEM.CodeScanner` enables you to quickly find code that refers to deprecated classes and deprecated class members. It also provides an way to find any system code that was changed after installation (such as the installation of patch ad hocs).

<a id="ACODESCAN_scandocuments"></a>

## 1 ScanDocuments Query

The **ScanDocuments** class query returns a result set that contains the following fields:

- `Document` identifies the class or routine that contains the reference. For example:

  ```
  ResearchXForms.BasicDemo.cls
  ```

- `Location` identifies the location of the reference, within the given class or routine. For example:

  ```
  ClassMethod CreateOne Implementation+4
  ```

- `Message` explains what is deprecated. For example:

  ```
  Class '%Library.FileBinaryStream' is deprecated.
  ```

By default, the query scans only classes and routines in the default routine database for the current namespace, although you can pass a parameter to [include mapped code](#ACODESCAN_mapped). Also, the query ignores classes and routines that have names starting with `%`, as well as any classes that are marked as [deprecated](ROBJ.md#ROBJ_class_deprecated).

The query is projected to SQL as the `%SYSTEM.ScanDocuments` stored procedure.

<a id="ACODESCAN_scandocument"></a>

## 2 ScanDocument Query

The **ScanDocument** class query takes one argument *document*, which is the name of a class, MAC routine, or INT routine. This argument includes the file extension, for example: `MyPkg.MyClass.cls`

This query returns a result set that contains the following fields:

- `Location` indicates the line number or class keyword describing where the deprecated reference is, within the given code item.
- `Message` string describing the deprecated reference.

<a id="ACODESCAN_examples"></a>

## 3 Example

For example, you could write code as follows:

```objectscript
ClassMethod Check()
{
    set stmt = ##class(%SQL.Statement).%New()
    set status = stmt.%PrepareClassQuery("%SYSTEM.CodeScanner","ScanDocuments")
    if $$$ISERR(status) {quit}
    set rset = stmt.%Execute()
    if rset.%SQLCODE<0 {quit}
    while rset.%Next() {
        set Document=rset.%Get("Document")
        set Location=rset.%Get("Location")
        set Message=rset.%Get("Message")
        write !, Document_" "_Location_" "_Message
    }
}
```

The following shows example output:

```
ResearchXForms.BasicDemo.cls Property BinStream Type Class '%Library.GlobalBinaryStream' is deprecated.
ResearchXForms.BasicDemo.cls Property CharStream1 Type Class '%Library.GlobalCharacterStream' is
deprecated.
ResearchXForms.BasicDemo.cls Property CharStream2 Type Class '%Library.GlobalCharacterStream' is
deprecated.
ResearchXForms.BasicDemo.cls Property CharStream3 Type Class '%Library.GlobalCharacterStream' is
deprecated.
ResearchXForms.BasicDemo.cls ClassMethod CreateOne Implementation+4 Class '%Library.FileBinaryStream'
 is deprecated.
ResearchXForms.BasicDemo.cls ClassMethod RoundTripBin Implementation+1 Class '%Library.FileBinaryStream'
 is deprecated.
```

<a id="ACODESCAN_mapped"></a>

## 4 Scanning Mapped Code

By default, the query scans only classes and routines in the default routine database for the current namespace. To include classes and routines from mapped databases, specify the query argument as 1, by passing that argument when executing the class query. For example:

```objectscript
ClassMethod Check()
{
    set stmt = ##class(%SQL.Statement).%New()
    set status = stmt.%PrepareClassQuery("%SYSTEM.CodeScanner","ScanDocuments")
    if $$$ISERR(status) {quit}
    set rset = stmt.%Execute(1)
    if rset.%SQLCODE<0 {quit}
    while rset.%Next() {
        set Document=rset.%Get("Document")
        set Location=rset.%Get("Location")
        set Message=rset.%Get("Message")
        write !, Document_" "_Location_" "_Message
    }
}
```

<a id="ACODESCAN_modifiedsystemdocuments"></a>

## 5 ModifiedSystemDocuments Query

`%SYSTEM.CodeScanner` also provides the **ModifiedSystemDocuments** query, which enables you to identify any system code that was changed after installation (such as the installation of patch ad hocs). To run this query, you must hold the `%Admin_Manage:USE` privilege.

For example:

```objectscript
 set x = ##class(%SQL.Statement).%New()
 do x.%PrepareClassQuery("%SYSTEM.CodeScanner","ModifiedSystemDocuments")
 do x.%Execute().%Display()
```

This displays a report listing all the routines and classes that were modified after installation. For each modified document, the utility reports the corresponding modification timestamp. When a document was modified by some ad-hoc patches, the number of the last applicable patch is also included.

<a id="ACODESCAN_seealso"></a>

## 6 See Also

- `%SYSTEM.CodeScanner`
