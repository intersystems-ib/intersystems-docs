---
id: GSQLSRCH
title: Using InterSystems SQL Search
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 22
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GSQLSRCH.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=GSQLSRCH"
generated_by: pdf2md.py 1.0.0
---

# Using InterSystems SQL Search

## Contents

- [1 SQL Search](#1-sql-search)
  - [1.1 Try it](#GSQLSRCH_sql_search_try)
  - [1.2 Read all about it](#GSQLSRCH_sql_search_full)
  - [1.3 Explore more](#GSQLSRCH_sql_search_seealso)
- [2 InterSystems IRIS Basics: SQL Search](#2-intersystems-iris-basics-sql-search)
  - [2.1 Why SQL Search Is Important](#GSQLSRCH_basics_why)
  - [2.2 How InterSystems IRIS Implements SQL Search](#GSQLSRCH_basics_how)
  - [2.3 Learn More About SQL Search](#GSQLSRCH_basics_more)
- [3 Using SQL Search](#3-using-sql-search)
  - [3.1 Before You Begin](#GSQLSRCH_txtsrch_prelim)
  - [3.2 Indexing Sources for SQL Search](#GSQLSRCH_txtsrch_indexing)
    - [3.2.1 Populating a Table](#GSQLSRCH_txtsrch_pop)
    - [3.2.2 Managing SQL Search Index Storage](#GSQLSRCH_txtsrch_indexing_storage)
    - [3.2.3 Advanced Index Types](#GSQLSRCH_txtsrch_indexing_adv)
  - [3.3 Performing SQL Search](#GSQLSRCH_txtsrch_select)
    - [3.3.1 SQL search_items Syntax](#GSQLSRCH_txtsrch_searchitems)
    - [3.3.2 Validating an SQL search-items String](#GSQLSRCH_txtsrch_validsearch)
    - [3.3.3 Fuzzy Search](#GSQLSRCH_txtsrch_fuzzy)
    - [3.3.4 Stemming and Decompounding](#GSQLSRCH_txtsrch_stemming)
    - [3.3.5 Languages Not Supported by the InterSystems IRIS Natural Language Processor](#335-languages-not-supported-by-the-intersystems-iris-natural-language-processor)
    - [3.3.6 Synonym Tables](#GSQLSRCH_txtsrch_synonym)
  - [3.4 Highlighting](#GSQLSRCH_txtsrch_highlighting)
  - [3.5 SQL Search Examples](#GSQLSRCH_txtsrch_examples)
    - [3.5.1 Basic Search Examples](#GSQLSRCH_txtsrch_examples_basic)
    - [3.5.2 Semantic Search Examples](#GSQLSRCH_txtsrch_examples_semantic)
- [4 SQL Search REST Interface](#4-sql-search-rest-interface)
  - [4.1 REST Syntax for SQL Search](#GSQLSRCH_rest_cmds)
  - [4.2 Search Parameters](#GSQLSRCH_rest_cmds_searchparams)

<a id="GSQLSRCH"></a><a id="GSQLSRCH_sql_search"></a>

## 1 SQL Search

The InterSystems IRIS® SQL Search tool integrates with the InterSystems IRIS Natural Language Processor (NLP) to perform context-aware text search operations on unstructured data, with capabilities such as fuzzy search, regular expressions, stemming, and decompounding. Searching is performed using a standard SQL query with a WHERE clause containing special InterSystems SQL Search syntax.

<a id="GSQLSRCH_sql_search_try"></a>

### 1.1 Try it

[Searching Unstructured Text Data](https://learning.intersystems.com/course/view.php?id=2173)

<a id="GSQLSRCH_sql_search_full"></a>

### 1.2 Read all about it

[InterSystems IRIS Basics: SQL Search](#GSQLSRCH_basics)

[Using InterSystems SQL Search](#GSQLSRCH_txtsrch)

[InterSystems SQL Overview](https://learning.intersystems.com/course/view.php?name=Cach%C3%A9%20SQL%20Overview)

<a id="GSQLSRCH_sql_search_seealso"></a>

### 1.3 Explore more

[Text Analytics (Natural Language Processing)](GIKNOW.md#GIKNOW_text_analytics)

[Using InterSystems SQL](GSQL.md#GSQL_intro)

<a id="GSQLSRCH_basics"></a>

## 2 InterSystems IRIS Basics: SQL Search

This topic introduces you to InterSystems IRIS® support for SQL text search, which provides semantic context searching of unstructured text data in a variety of languages. It covers the following topics:

To use SQL Search in a hands-on online exercise, see [Searching Unstructured Text Data](https://learning.intersystems.com/course/view.php?name=SQLSearch). For the full documentation on SQL Search, see the [Using SQL Search](#GSQLSRCH).

SQL Search presupposes that you know what you are looking for. As such, it is distinct from Natural Language Processing (NLP) analyses of unstructured text data, which often require no prior knowledge of the text contents.

<a id="GSQLSRCH_basics_why"></a>

### 2.1 Why SQL Search Is Important

> [!IMPORTANT]
> SQL Search features that require Semantic and Analytic indexes (entity- and language-aware search) use InterSystems IRIS Natural Language Processing (NLP), which InterSystems has deprecated. As a result, these features may be removed from future versions of InterSystems products. The following documentation is provided as reference for existing users only. Existing users who would like assistance identifying an alternative solution should contact the [WRC](https://wrc.intersystems.com/).

The ability to rapidly search unstructured text data is fundamental to accessing the content of the huge volume of text commonly stored by many companies and institutions. Any search facility for such data must have the following functionality:

- Fast search: InterSystems IRIS SQL Search can rapidly search large quantities of data because it is searching a generated optimized index to the data, rather than sequentially searching the data itself.
- Word-aware search: SQL Search is not a string search, it is a search based on semantic structures in the text. The most basic semantic structure for SQL Search is the word. This reduces the number of false positives that result when a string search finds a string embedded in another word, or when a string bridges two words.
- Entity-aware search: SQL Search takes into account multiple words that are grouped by semantic relationship to form entities. It can thus search for multiple words in a specified order (a positional phrase), words appearing within a specific proximity to each other (regardless of sequence), and words found at the beginning or at the end of an entity. This enables you to narrow a search to a word (or phrase) found in a specified context of other words.
- Language-aware search: identifying semantic relationships between words is language-specific. SQL Search contains semantic rules (language models) for ten natural languages. It also provides support for other languages. It does not require the creation or association of dictionaries or ontologies.
- Pattern matching: SQL Search provides both wildcard matching and regular expression (RegEx) matching to match character patterns.
- Fuzzy matching: SQL Search provides fuzzy search for near-matches that take into account a calculated degree of variation from the search string. This enables matching of spelling errors, among other things.
- Derived matching: SQL Search can use decompounding to match root words and component words. SQL Search can use synonym tables to match synonym words and phrases.

<a id="GSQLSRCH_basics_how"></a>

### 2.2 How InterSystems IRIS Implements SQL Search

> [!IMPORTANT]
> Semantic and Analytic SQL Search indexes use InterSystems IRIS Natural Language Processing (NLP), which InterSystems has deprecated. As a result, these features may be removed from future versions of InterSystems products. The following documentation is provided as reference for existing users only. Existing users who would like assistance identifying an alternative solution should contact the [WRC](https://wrc.intersystems.com/).

SQL Search can search text data found in a column in an SQL table. In order to do this, you must create an SQL Search index for the column containing the text data. InterSystems implements a table column as a property in a persistent class.

There are four levels of index available, each supporting additional features as well as all of the features of the lower levels: Minimal, Basic, Semantic, and Analytic:

- *Minimal* supports SQL word and phrase search, including the use of wildcards, regular expression (RegEx) matching, and [fuzzy search](#GSQLSRCH_txtsrch_fuzzy).
- *Basic* supports all of the Minimal functionality, and also supports positional phrase search and co-occurrence search.
- *Semantic* supports all of the Basic functionality, and also supports InterSystems IRIS Natural Language Processing (NLP) entities. It can search for entities, and words or phrases that begin an entity or end an entity. It recognizes NLP attributes, such as negation.
- *Analytic* supports all of the Semantic functionality, and also supports NLP paths. It can also search based on NLP dominance and proximity scores.

Populating the index. Like all SQL indexes, you can either build the index directly after the table has been populated with data, or have SQL automatically build the index entries as you insert records into an empty table. In either case, SQL automatically updates this index as part of subsequent insert, update, or delete operations.

You perform an SQL Search you write a SELECT query in which the WITH clause contains `%ID %FIND search_index()` syntax. The `search_index()` function parameters include the name of the SQL Search index and a search string. This search string can include wildcard, positional phrase, and entity syntax characters. The search string can also include AND, OR, and NOT logical operators.

<a id="GSQLSRCH_basics_more"></a>

### 2.3 Learn More About SQL Search

InterSystems has other resources to help you learn more about SQL Search, including:

- [Searching Unstructured Text Data](https://learning.intersystems.com/course/view.php?name=SQLSearch)
- [Using InterSystems SQL Search](#GSQLSRCH)

<a id="GSQLSRCH_txtsrch"></a>

## 3 Using SQL Search

This topic describes the InterSystems SQL Search facility, a tool for performing context-aware text search operations. To use InterSystems SQL Search you must define an [SQL Search index](#GSQLSRCH_txtsrch_indexing) for each column containing text that you wish to search. You can then search the text records using a standard SQL query with a WHERE clause containing InterSystems [SQL Search syntax](#GSQLSRCH_txtsrch_select). The query will return all records that contain the specified search item or items. You can also [highlight](#GSQLSRCH_txtsrch_highlighting) the matching text in the returned records.

<a id="GSQLSRCH_txtsrch_prelim"></a>

### 3.1 Before You Begin

Examples in this documentation use data from the Aviation.Event SQL table. If you wish to use this sample data, it is available at [https://github.com/intersystems/Samples-Aviation](https://github.com/intersystems/Samples-Aviation). (You do not need to know anything about GitHub or have a GitHub account.) Locate the contents of the `README.md` file, which appears below the filenames and directories included in the GitHub repository. Scroll to the “Setup instructions” section at the bottom of the `README.md` file and complete the steps.

<a id="GSQLSRCH_txtsrch_indexing"></a>

### 3.2 Indexing Sources for SQL Search

You can use SQL Search to search text in %String data type or %Stream.GlobalCharacter ([character stream](GSQL.md#GSQL_blobs)) data type.

To perform a SQL search, the column to be searched must have a defined SQL Search bitmap index. Multiple types of index are defined as nested subclasses, with each subsequent subclass adding additional properties. The two basic SQL Search index types are as follows:

- Minimal index (`%iFind.Index.Minimal`): supports SQL word and word phrase search with wildcards, fuzzy search, and regular expressions. It does not support co-occurrence or positional phrase searches or the highlighting of search results.
- Basic index (`%iFind.Index.Basic`): supports all the features provided by the Minimal index type (SQL word and word phrase search with wildcards), and adds support for co-occurrence, positional phrase searches, and highlighting of search results. The features of this index type are sufficient for the majority of common full text search scenarios.

An SQL Search index of any type includes support for the following parameters:

- IGNOREPUNCTUATION specifies whether or not to ignore punctuation characters. For `%iFind.Index.Minimal` the default is 1: punctuation is ignored. For all other SQL Search index types, the default is 0: punctuation affects search results; leading and trailing punctuation in the text must match the same punctuation in the search string.
- INDEXOPTION specifies whether or not to index to allow for stemming or decompounding. Because indexing to support these operations significantly increases the size of the index, it is recommended that you specify INDEXOPTION=0 unless stemming or decompounding will very likely be used. The default is 0.
- LANGUAGE specifies the language to use when indexing records. For example, `"en"` specifies English. Use `"*"` to enable [automatic language identification](GIKNOW.md#GIKNOW_languages). The default is `"en"`.
- LOWER specifies whether query search is case-sensitive. By default, InterSystems SQL Search indexing is not case-sensitive; SQL Search normalizes the text to lowercase before indexing it. The LOWER parameter determines whether or not to perform this lowercase normalization (LOWER=1, the default, normalizes to lowercase). Because language conventions commonly capitalize words at the beginning of a sentence or when used in a title, normalizing to lowercase is preferable in most applications. If you specify LOWER=0, the query *search_items* string is case-sensitive. For example, if you specify LOWER=0, the query *search_items* string ‘turkey’ will only match turkey and not Turkey. If you specify LOWER=1, the query *search_items* string ‘turkey’ will match both turkey and Turkey.
- USERDICTIONARY allows you to specify the name of a user-defined [UserDictionary](GIKNOW.md#GIKNOW_domain_udict) that is applied to the texts before indexing. This parameter is optional and is for advanced use only.

Unspecified parameters take default values. For a full list of supported parameters refer to `%iFind.Index.Basic` in the *InterSystems Class Reference*.

The following Class Definition example creates a table with a Semantic index on the Narrative property (column). The indexed property can be of data type %String or %Stream.GlobalCharacter:

```objectscript
   Class Aviation.TestSQLSrch Extends %Persistent [
      DdlAllowed,Owner={UnknownUser},SqlRowIdPrivate,
      SqlTableName=TestSQLSrch ]
  {
  Property UniqueNum As %Integer;
  Property CrashDate As %TimeStamp [ SqlColumnNumber=2 ];
  Property Narrative As %String(MAXLEN=100000) [ SqlColumnNumber=3 ];
  Index NarrBasicIdx On (Narrative) As %iFind.Index.Basic(INDEXOPTION=0,
     LANGUAGE="en",LOWER=1);
  Index UniqueNumIdx On UniqueNum [ Type=index,Unique ];
  }
```

<a id="GSQLSRCH_txtsrch_pop"></a>

#### 3.2.1 Populating a Table

Like any SQL index, a defined SQL Search index (by default) is built when you populate a new table, and maintained when you subsequently insert, update, or delete data. You can defer building of an index when populating a table using %NOINDEX, and then use the `%Build()` method to build the index. You can add an index to a table that is already populated with data and then build that index. Refer to [Defining and Building Indexes](GSOD.md#GSOD_indexes) for further details.

The following example populates the Aviation.TestSQLSrch table from the Aviation.Events table. Any defined SQL Search indexes will automatically be built. This example inserts a large amount of text, so running it may take a minute or so:

```sql
INSERT OR UPDATE INTO Aviation.TestSQLSrch (UniqueNum,CrashDate,Narrative)
    SELECT %ID,EventDate,NarrativeFull FROM Aviation.Event
```

This example uses **INSERT OR UPDATE** with a field defined with a unique key to prevent repeated execution from creating duplicate records.

<a id="GSQLSRCH_txtsrch_indexing_storage"></a>

#### 3.2.2 Managing SQL Search Index Storage

By default, InterSystems IRIS stores SQL Search indexes differently from other types of SQL index—a fact which has important implications for system administrators.

Data for other types of index are stored and managed within the extent of the index’s associated table, in globals specific to that table. By contrast, InterSystems IRIS optimizes the efficiency and performance of SQL Search by storing index data about all the tokens that it has ingested within a namespace as a single, shared set of globals, independent of any individual index or table. These globals begin with the prefix ^IRIS.IF*.

> [!IMPORTANT]
> Globals with the prefix ^IRIS* are intended *for internal use only*, and should not be accessed or modified directly in any way. In rare circumstances where it is necessary to drop ^IRIS.IF* globals, note the following:

- All ^IRIS.IF* globals should be dropped entirely, and at the same time.
- After dropping these globals, all SQL Search indexes in the namespace must be rebuilt.

The independence of ^IRIS.IF* global storage means that, if you intend to [map a table’s contents](GSA.md#GSA_config_namespace_addmap) from one namespace onto another and you would like the table’s SQL Search indexes to be available in the destination namespace as well, you must manually map the ^IRIS.IF* globals to the same namespace.

> [!NOTE]
> To further optimize the efficiency of this shared storage structure for SQL Search indexes, you may wish to map the ^IRIS.IF* globals across namespaces even if you do not intend to use an SQL Search index outside of the namespace in which it is located.

Should you choose to map these globals between namespaces, InterSystems strongly recommends mapping them to a database dedicated exclusively for that purpose (rather than the destination namespace’s default database, for example). All ^IRIS.IF* globals must be mapped to the same database. Once the mapping is created, you must rebuild all SQL Search indexes in the source namespace.

On the other hand, there may be situations where it is not desirable to share this data structure among indexes. For example: an SQL Search index which encompasses a small dataset would likely yield quicker results if it only needed to scan the set of tokens associated with that dataset, rather than a set of tokens which it shared with other indexes with larger, more diverse datasets. In such cases, simply assign the value `"INDEX"` to the `IFINDSHAREDDATALOCATION` parameter when you define the index.

<a id="GSQLSRCH_txtsrch_indexing_adv"></a>

#### 3.2.3 Advanced Index Types

If you are running an instance which is licensed to use InterSystems Natural Language Processor (NLP), you can create the following additional SQL Search index types:

- Semantic index (`%iFind.Index.Semantic`): supports all the features provided by the [Basic](#GSQLSRCH_txtsrch_indexing) index type, and adds support for SQL search of NLP [entities](GIKNOW.md#GIKNOW_intro_entities) and (optionally) the [negation attribute](GIKNOW.md#GIKNOW_attributes).
- Analytic index (`%iFind.Index.Analytic`): supports all of the features of the Semantic index type, as well as [path](GIKNOW.md#GIKNOW_intro_paths), [proximity](GIKNOW.md#GIKNOW_dominance_proximity), and [dominance](GIKNOW.md#GIKNOW_dominance_dominance) information.

You can view information about your instance’s license key from the Management Portal; select **System Administration** then **Licensing**.

> [!IMPORTANT]
> Semantic and Analytic SQL Search indexes use InterSystems NLP, which is [deprecated](https://docs.intersystems.com/irislatest/csp/docbook/DocBook.UI.Page.cls?KEY=GCRN_discontinued_features#GCRN_discontinued_advisory). InterSystems provides documentation about these index types for existing users only. If you would like assistance identifying an alternative solution, contact the [WRC](https://wrc.intersystems.com/).

In addition to the parameters available for the Minimal and Basic index types, Semantic and Analytic indexes support the following optional parameter:

- IFINDATTRIBUTES allows you to specify whether or not to identify negation in the text and store the [negation attribute](GIKNOW.md#GIKNOW_attributes). IFINDATTRIBUTES=1 identifies and indexes negation. The default is IFINDATTRIBUTES=0.

<a id="GSQLSRCH_txtsrch_select"></a>

### 3.3 Performing SQL Search

You use SQL Search syntax in an SQL query WHERE clause to perform a text search for one or more text items. These text items may be words or sequences of words (Basic index) or NLP semantic entities (Semantic index). Multiple text items are an implicit AND search; all of the specified items must appear in the text, in any order. The syntax for SQL Search is as follows:

```
WHERE %ID %FIND search_index(indexname,'search_items',search_option,'language','synonym_tables')
```

- *indexname* is the name of a [defined SQL Search index](#GSQLSRCH_txtsrch_indexing) for a specific column.
- *search_items* is the list of text items (either words or NLP entities) to search for, enclosed with quotes. Text items are separated by spaces. An item consists of an alphanumeric string and optional wildcard syntax characters. By default, text items are not case-sensitive (see the LOWER parameter). Available [search_items syntax](#GSQLSRCH_txtsrch_searchitems) is described below.
- *search_option* is the index option integer that specifies the type of search to perform. Available values include 0 (syntax search), 1 (syntax search with [stemming](#GSQLSRCH_txtsrch_stemming)), 2 (syntax search with [decompounding and stemming](#GSQLSRCH_txtsrch_stemming)), 3 (syntax search with [fuzzy search](#GSQLSRCH_txtsrch_fuzzy)), and 4 (syntax search with regular expressions). If *search_option*=4, *search_items* is assumed to contain a single Regular Expression string. For further details, see [Regular Expressions](RCOS.md#RCOS_regex). Note that for performance reasons, SQL Search does not support some of the more esoteric regular expression syntactic forms; these syntactic forms are supported by the [$LOCATE](RCOS.md#RCOS_flocate) ObjectScript function.
- *language* is the NLP-supported language model to apply, specified as a two-character string. For example, `'en'` specifies English. If you specify `'*'`, the query performs [automatic language identification](GIKNOW.md#GIKNOW_languages).
- *synonym_tables* is a string containing the name of a [synonym table](#GSQLSRCH_txtsrch_synonym), or a comma-separated list of synonym tables.

When performing an Basic index search, SQL Search identifies words by the presence of one or more space characters. Sentence punctuation (a period, comma, semicolon, or colon followed by a space) is ignored. SQL Search treats all other punctuation as literals. For example, SQL Search treats “touch-and-go” as a single word. Punctuation such as hyphens or a decimal point in a number are treated as literals. Quote characters and apostrophes must be specified. You specify a single quote character by doubling it.

Be default, text is normalized to lowercase letters (not case sensitive). Other language-specific normalizations, such as normalizing Japanese characters that differ only in character width, are also performed.

You can perform any Basic index search (word, co-occurrence, or positional phrase) with a Semantic index. Attempting to perform a Semantic index search with a Basic index results in an SQLCODE -149 error.

<a id="GSQLSRCH_txtsrch_searchitems"></a>

#### 3.3.1 SQL search_items Syntax

[Basic index](#GSQLSRCH_txtsrch_indexing) *search_items* can contain the following syntax:

Word Search:

| Argument | Description |
| --- | --- |
| word1 word2 word3 | Specifies that these exact words must appear (in any<br>order) somewhere in the text. (Logical AND).You can<br>specify a single word, or any number of words<br>separated by spaces. |
| word1 OR word2 NOT word3<br>word1 OR (word2 AND word3) | search items can contain AND, OR, and NOT logical<br>_<br>operators. AND is the same as separating words with<br>spaces (implicit AND). NOT is logically equivalent to<br>AND NOT. search items can also use parentheses<br>_<br>to group logical operators. Explicit AND is needed<br>when specifying multiple words in grouping<br>parentheses: (word2 AND word3). If the explicit AND<br>was omitted, (word2 word3) would be interpreted as<br>a positional phrase.You can use the \ escape<br>character to specify AND, OR, NOT as literals rather<br>than logical operators: \and |
| ?word<br>word?<br>w?rd<br>w??d | A question mark wildcard specifies exactly one<br>non-space character of any type. One or more ?<br>wildcards can be used as a prefix, suffix, or within a<br>word.You can combine ? and * wildcards.You can<br>use \ escape character to specify ? as a literal: \? |
| *word<br>word*<br>*word*<br>w*d | An asterisk wildcard specifies 0 or more non-space<br>characters of any type. An asterisk can be used as a<br>prefix, suffix, or within a word.You can use \ escape<br>character to specify * as a literal: \* |

Co-occurrence Word Search:

| Argument | Description |
| --- | --- |
| [word1,word2,...,range] | Co-occurrence search. Specifies that these exact<br>words must appear (in any order) within the proximity<br>window specified by range.You can specify any<br>number of words or multi-word phrases. A multi-word<br>phrase is specified as words separated by spaces<br>with no delimiting punctuation. Words (or positional<br>phrases) are separated by commas, the last comma-<br>separated element is an optional numeric range.<br>Words can specify asterisk wildcards.<br>A range can be specified as min–max or simply as<br>max with a default min of 1. For example, 1–5 or 5.<br>range is optional; if omitted, it defaults to 1–20. A<br>range count is inclusive of all of the specified words.<br>Co-occurrence search cannot be used with<br>search option=4 (Regular Expressions).<br>_ |

Positional Phrase Search:

> [!NOTE]
> You can use double quotes `"word1 word2 word3"` or parentheses `(word1 word2 word3)` to delimit a positional phrase. Because parentheses are also used to group logical operators, the use of double quotes is preferred.

| Argument | Description |
| --- | --- |
| "word1 word2 word3" | These exact words must appear sequentially in the<br>specified order.Words are separated by spaces. Note<br>that no semantic analysis is performed; for example,<br>the words in a “phrase” may be the final word of a<br>sentence and the beginning words of the next<br>sentence. Asterisk wildcards can be applied to<br>individual words in a phrase. A literal parentheses<br>character in the search items must be enclosed with<br>_<br>quotes. |
| "word1 ? word3"<br>"word1 ? ? ? word5" | A question mark indicates that exactly one word is<br>found between the specified words in a phrase.You<br>can specify multiple single question marks, each<br>separated by spaces. |
| "word1 ?? word6" | A double question mark (with no space between)<br>indicates that from 0 to 6 words are found between<br>the specified words in a phrase. |
| "word1 [1–3] word5" | Square brackets indicate an interval number of words<br>between the specified words in a phrase: min-max.<br>This interval is specified as a variable range, in this<br>case from 1 to 3 missing words. |

[Semantic index](#GSQLSRCH_txtsrch_indexing) *search_items* can contain the following [NLP entity](GIKNOW.md#GIKNOW_intro_entities) search syntax in addition to the Basic index syntax:

Full Entity and Partial Entity Search:

| Argument | Description |
| --- | --- |
| {entity} | Specifies the exact wording of a NLP entity. Asterisk<br>wildcards can be applied to individual words in an<br>entity. |
| <{entity} | A less-than sign prefix specifies an NLP entity ending<br>with the specified word(s).There must be one or more<br>words in the entity appearing before the specified<br>word(s). |
| {entity}> | A greater-than sign suffix specifies an NLP entity<br>beginning with the specified word(s). There must be<br>one or more words in the entity appearing after the<br>specified word(s). |

Multiple *search_items* can be specified, separated by spaces. This is an implicit AND test. For example:

```sql
SELECT Narrative FROM Aviation.TestSQLSrch WHERE %ID %FIND
search_index(NarrSemanticIdx,'<{plug electrode} "flight plan" instruct*',0,'en')
```

means that a Narrative text must include one or more SQL Search entities that end with “plug electrode”, AND the positional phrase “flight plan”, AND the word “instruct” with a wildcard suffix, allowing for “instructor”, “instructors”, “instruction”, “instructed”, etc. These items can appear in any order in the text.

<a id="GSQLSRCH_txtsrch_validsearch"></a>

#### 3.3.2 Validating an SQL search-items String

You can use the `%iFind.Utils.TestSearchString()` method to validate a *search_items* string. This method enables you to detect syntax errors and ambiguous use of logical operators. For example, `"word1 AND word2 OR word3"` fails validation because it is logically ambiguous. Adding parentheses clarifies this string to either `"word1 AND (word2 OR` `word3)"` or `"(word1 AND word2) OR word3"`.

The following example invokes this SQL Search utility as an SQL function:

```sql
SELECT %iFind.TestSearchString('orange AND (lemon OR lime)')
```

`TestSearchString()` returns a [%Status](GCOS.md#GCOS_status) value: A valid *search_items* string returns a status of 1. An invalid *search_items* string returns an object expression that begins with 0, followed by encoded error information.

<a id="GSQLSRCH_txtsrch_fuzzy"></a>

#### 3.3.3 Fuzzy Search

InterSystems SQL Search supports *fuzzy search* to match records containing elements (words or entities) that “almost” match the search string. Fuzzy search can be used to account for small variations in writing (color vs. colour), misspellings (collor vs color), and different grammatical forms (color vs. colors).

SQL Search evaluates fuzzy matches by comparing the Levenshtein distance between the two words. The Levenshtein distance is the minimum number of single-character edits (insertions, deletions or substitutions) required to change one word into the other. The maximum number of single-character edits required is know as the maximum edit distance. The InterSystems SQL Search maximum edit distance defaults to 2 characters. The maximum edit distance is separately applied to each element in the search string. For SQL Search [Basic index](#GSQLSRCH_txtsrch_indexing), it is applied to each word in the search string. For SQL Search [Semantic index](#GSQLSRCH_txtsrch_indexing), it is applied to each NLP entity in the search string. (The examples that follow assume an SQL Search Basic index.)

For example, the phrase “analyse programme behaviour” is a fuzzy search match for “analyze program behavior” when maximum edit distance=2, because each word in the search string differs by an edit distance of (at most) 2 characters: analyse=analyze (1 substitution), programme=program (2 deletions), behaviour=behavior (1 deletion).

A word with that is lesser than or equal to the maximum edit distance is a fuzzy search match for any word with an equal or lesser number of characters. For example, if the edit distance is 2, the word “ab” would match any two-letter word (2 substitutions), any one-letter word (1 substitution, 1 deletion), any three-letter word containing either “a” or “b” (1 substitution, 1 insertion), and any four-letter word containing both “a” and “b” in that order (2 insertions).

- Fuzzy search is supported on all SQL Search index types: Basic, Semantic, and Analytic. On a Basic index it performs fuzzy search on individual words. On a Semantic index it performs fuzzy search on individual NLP entities.
- Fuzzy search cannot be combined with wildcard search.

To activate fuzzy search for `search_index()` specify *search_option* as 3 for fuzzy search with the default edit distance of 2, or 3:n for fuzzy search with an edit distance specified as *n* characters. The following example shows SQL Search with fuzzy search with an edit distance of 4:

```sql
SELECT Narrative FROM Aviation.TestSQLSrch WHERE %ID %FIND
search_index(NarrBasicIdx,'"color code" program','3:4','en')
```

Setting 3:1 sets the edit distance=1, which in English is appropriate for matching most (but not all) singular and plural words. Setting 3:0 sets the edit distance=0, which is the same as SQL Search without fuzzy search.

To specify fuzzy search for SQL Search methods, set the pSearchOption = $$$IFSEARCHFUZZY.

<a id="GSQLSRCH_txtsrch_stemming"></a>

#### 3.3.4 Stemming and Decompounding

Basic index, Semantic index, and Analytic index can all support stemming and decompounding. Stemming and decompounding are word-based, not NLP entity-based operations. You must enable stemming and decompounding when you define an SQL Search index. To enable an index for stem-aware searches, specify INDEXOPTION=1; to enable both stem-aware searches and decompounding-aware searches, specify INDEXOPTION=2.

If an SQL Search index was defined to support stemming (1) or stemming and decompounding (2), you can use these facilities in a `search_index()` query by setting the *search_option* value.

**3.3.4.1 Stemming**

[Stemming](GIKNOW.md#GIKNOW_stemming) identifies the Stem Form of each word. The stem form unifies multiple grammatical forms of the same word. When using *search_option*=1 at query time, SQL Search performs search and match operations using the Stem Form of a word, rather than the actual text form. By using *search_option*=0, you can use the same index for regular (non-stemmed) searches.

If stemming is active, search and match is performed by determining the stem form of a search term and using that stem form to match words in the text. For example, the search word `doctors` is a match for either `doctor` or `doctors` in the text. When stemming is active you can match a search word with only its exact match in the text by enclosing a single word in the search list with quotation marks: the search word `"doctors"` is only a match for `doctors` in the text.

**3.3.4.2 Decompounding**

Decompounding divides up compound words into their constituent words. SQL Search always combines decompounding with stemming; once a word is divided into its constituent parts, each of these parts is automatically stemmed. When using a decompounding search (*search_option*=2), SQL Search compares the decompounding stems of the search term with the decompounded stems of the words in the indexed text field. SQL Search matches a decompounded word only when the stems of *any* of its constituent words match *all* constituent words of the search term.

For example, the search terms “thunder”, “storm”, or “storms” would all match the word “thunderstorms”. However, the search term “thunderstorms” would not match the word “thunder”, because its other constituent word (“storm”) is not matched.

The InterSystems SQL Search decompounding algorithm using a language-specific dictionary that identifies possible constituent words. This dictionary should be populated through the `%iKnow.Stemming.DecompoundingUtils` class. For example, by pointing it to a text column prior to indexing. You may also wish to exempt specific words from decompounding. You can exempt individual words, character sequences, and training data word lists from decompounding using `%iKnow.Stemming.DecompoundUtils`.

<a id="GSQLSRCH_txtsrch_nolang"></a>

#### 3.3.5 Languages Not Supported by the InterSystems IRIS Natural Language Processor

You can use SQL Search Basic indexes to index and search texts in languages for which there is no corresponding NLP language model.

Because stemming is not dependent on NLP semantic indexing, you can also perform Basic index word searches on stem forms of words, if a stemmer is available. You must specify INDEXOPTION=1 or INDEXOPTION=2 to perform stem searches. For example, Italian is not an NLP-supported language, but InterSystems IRIS provides a %Text stemmer for Italian.

The following limitations and caveats apply to SQL Search with languages not supported by NLP:

- An InterSystems IRIS Natural Language Processor license is required to use this feature.
- The language must separate words using spaces. Languages that do not uses word separators cannot be searched. However, Japanese (which does not uses word separators) can be searched because NLP provides a Japanese language model.
- Apostrophes do not separate words. NLP recognizes contractions (such as “can’t”) and abbreviated verb forms (such as “there’s”) and separates them into two words, while ignoring apostrophes used for other purposes, such as possession (“John’s”). Without NLP support, SQL Search cannot separate contractions and abbreviations into separate words. You can compensate for this by pre-processing your text, inserting a blank space before or after apostrophes as needed.
- A [UserDictionary](GIKNOW.md#GIKNOW_domain_udict) cannot be applied to the texts before SQL Search indexing.

For further details, refer to [Queries Invoking Free-text Search](GSQL.md#GSQL_queries_freetext).

<a id="GSQLSRCH_txtsrch_synonym"></a>

#### 3.3.6 Synonym Tables

To implement a synonym table, define the table as a persistent class that extends the `iFind.Synonym` abstract class.

This class defines two properties, FromTerm and ToTerm. A pair of FromTerm and ToTerm properties define ToTerm as a synonym for FromTerm. SQL Search would use ToTerm to expand the query if the query contains FromTerm.

The query uses the `GetMatch()` method of this class to search the synonyms in the synonym table against the query terms.

During query execution, SQL Search checks if any synonyms exist for a single word unit or a positional search phrase. For example, two synonym pairs ("persons","people") and ("walk","run") are defined in a synonym table. A SQL Search query is executed on the phrase "persons walk". If the synonym table is associated with the query, SQL Search returns not only documents matching the original query, it also returns documents matching any one of the queries: "persons run", "people walk" and "people run".

However, if the *search_items* string is `'"persons walk"'`, query expansion would not happen, because SQL Search does not expand any word in a positional phrase search. The positional phrase itself is the minimum unit for query expansion. If, however, you define a synonym pair like ("persons walk","persons walk and run"), SQL Search would expand the query `'"persons walk"'` to `'"persons walk and run"'`. SQL Search treats a ToTerm as a positional phrase if it contain multiple words. A ToTerm can be any valid positional phrase; it can contain * or ? wildcards.

> [!NOTE]
> Synonym tables cannot be used with Regular Expression search (*search_option*=4).

<a id="GSQLSRCH_txtsrch_highlighting"></a>

### 3.4 Highlighting

You can highlight words in a returned text using the *search_items* syntax. Highlighting syntax is:

```
(text,search_items,search_option)
```

*search_items*: Highlighting uses the same *search_items* syntax as searching. This allows you to use the same *search_items* value for both returning records and highlighting the strings within those records that caused them to be returned. This also allows you to use the `TestSearchString()` method to validate highlighting *search_items* syntax. However, because highlighting is applied to every instance of every match, highlighting ignores the *search_items* syntax AND, OR, and NOT logical operators in a *search_items* string.

*search_option*: The optional *search_option* can be 0 (the default) or 4 (Regular Expressions).

You can apply highlighting using either of the following:

- SELECT item highlighting:

  ```sql
  SELECT %iFind.Highlight(Narrative,'"visibility [1-4] mile*" AND "temp* ? degrees"')
  FROM Aviation.TestSQLSrch
  WHERE %ID %FIND search_index(NarrBasicIdx,'"visibility [1-4] mile*" AND "temp* ? degrees"',0,'en')
  ```

- Utility method highlighting:

  You can use the `%iFind.Utils.Highlight()` method to perform an SQL Search and apply highlighting to the results.

By default, highlighting inserts the <b> and </b> (bold) XML tags at the appropriate places in the string. By default, highlighting is not case sensitive.

Highlighting can be used with any *search_option*, including Regular Expression search (*search_option*=4), as shown in the following example:

```objectscript
  SET x="Time flies like an arrow. other stuff. Fruit flies like a banana."
  WRITE ##class(%iFind.Utils).Highlight(x,"\p{LU}(\p{L}|\s)+",4)
```

When used with Word Search, this method highlights separately each occurrence of each specified word.

When used with Positional Phrase Search, this method highlights each occurrence of the positional phrase.

<a id="GSQLSRCH_txtsrch_examples"></a>

### 3.5 SQL Search Examples

In the following examples, SQL Search Basic index syntax can be used with any type of SQL Search index. SQL Search Semantic index syntax requires a Semantic or Analytic index.

These examples require that you have created and populated the Aviation.TestSQLSrch table, as described in [Indexing Sources for SQL Search](#GSQLSRCH_txtsrch_indexing).

For simplicity of display, these examples return record counts rather than the record text itself. These counts are the number of records that match the search criteria, *not* the number of matches found in the records. A record may contain multiple matches, but is only counted once.

<a id="GSQLSRCH_txtsrch_examples_basic"></a>

#### 3.5.1 Basic Search Examples

The following examples uses Basic index search to search the Aviation.TestSQLSrch table.

Search for records that contain at least one instance of the words “electrode”, “plug”, and “spark” (in any order):

```sql
SELECT COUNT(Narrative) FROM Aviation.TestSQLSrch
WHERE %ID %FIND search_index(NarrBasicIdx,'electrode plug spark',0)
```

Note that this is word search, not string search. Therefore, the following example may return different results, and may actually return more results than the previous example:

```sql
SELECT COUNT(Narrative) FROM Aviation.TestSQLSrch
WHERE %ID %FIND search_index(NarrBasicIdx,'electrodes plug spark',0)
```

Search for records that contain at least one instance of a word beginning with “electrode” (electrode, electrodes), and the word phrase “spark plug” (in any order):

```sql
SELECT COUNT(Narrative) FROM Aviation.TestSQLSrch
WHERE %ID %FIND search_index(NarrBasicIdx,'electrode* "spark plug"',0)
```

Search for records that contain a word beginning with “electrode” (electrode, electrodes), and the word phrase “spark plug” (in any order) within a co-occurrence proximity window of 6 words. Note the punctuation used to specify words and word phrases in a co-occurrence search:

```sql
SELECT COUNT(Narrative) FROM Aviation.TestSQLSrch
WHERE %ID %FIND search_index(NarrBasicIdx,'[electrode*,spark plug,1-6]',0)
```

Search for records that contain the two different word phrases `normal wear` and `"normal" wear`:

```sql
SELECT COUNT(Narrative) FROM Aviation.TestSQLSrch
WHERE %ID %FIND search_index(NarrBasicIdx,'"normal wear"',0)
```

```sql
SELECT COUNT(Narrative) FROM Aviation.TestSQLSrch
WHERE %ID %FIND search_index(NarrBasicIdx,'"\"normal\" wear"',0)
```

Search for records that contain at least one word containing the string seal (seal, seals, unseal, sealant, sealed, previouslysealed), and the word phrase “spark plug”:

```sql
SELECT COUNT(Narrative) FROM Aviation.TestSQLSrch
WHERE %ID %FIND search_index(NarrBasicIdx,'*seal* "spark plug"',0)
```

Search for records that contain the wildcard phrase “wind from ? ? at ? knots.” Possible values might include “wind from the south at 25 knots” and “wind from 300 degrees at ten knots.” Note that if there is a space between two sequential question marks (`? ?`) the wildcard represents exactly two words; if there is no space between the two question marks (`??`) the wildcard represents from 0 to 6 words:

```sql
SELECT COUNT(Narrative) FROM Aviation.TestSQLSrch
WHERE %ID %FIND search_index(NarrBasicIdx,'"wind from ? ? at ? knots"',0)
```

The following example uses Basic index with Regular Expression search (with *n*=4). It searches records that contain occurrences of strings specifying dates between “January 10” and “January 29” inclusive:

```sql
SELECT COUNT(Narrative) FROM Aviation.TestSQLSrch
WHERE %ID %FIND search_index(NarrBasicIdx,'"January [1-2][0-9]"',4)
```

For further details, see [Regular Expressions](RCOS.md#RCOS_regex).

<a id="GSQLSRCH_txtsrch_examples_semantic"></a>

#### 3.5.2 Semantic Search Examples

The following examples use Semantic index search to search the Aviation.TestSQLSrch table.

Search for records that contain the NLP entity “spark plug electrodes”:

```sql
SELECT COUNT(Narrative) FROM Aviation.TestSQLSrch
WHERE %ID %FIND search_index(NarrSemanticIdx,'{spark plug electrodes}',0)
```

Search for records that contain an NLP entity ending with “spark plug” or “spark plugs”:

```sql
SELECT COUNT(Narrative) FROM Aviation.TestSQLSrch
WHERE %ID %FIND search_index(NarrSemanticIdx,'<{spark plug*}',0)
```

Search for records that contain both an NLP entity ending with “spark plugs” and the NLP entity “spark plugs”:

```sql
SELECT COUNT(Narrative) FROM Aviation.TestSQLSrch
WHERE %ID %FIND search_index(NarrSemanticIdx,'<{spark plugs} {spark plugs}',0)
```

<a id="GSQLSRCH_rest"></a>

## 4 SQL Search REST Interface

This topic describes the REST interface for InterSystems SQL Search.

<a id="GSQLSRCH_rest_cmds"></a>

### 4.1 REST Syntax for SQL Search

SQL Search provides the REST API to access SQL Search indexed results.

The endpoint syntax is `"/table/:TableName/search"` where TableName is a table which contains at least one SQL Search index.

A sample access path would be like `http://localhost:443/api/iKnow/v1/user/table/iFind.Table/search`.

You need to use "POST" to access the endpoint. You can put the search parameters as a JSON object in the body of the request.

<a id="GSQLSRCH_rest_cmds_searchparams"></a>

### 4.2 Search Parameters

The following are the supported parameters:

```json
{      "query":"string",
   "index":"string",
   "option": 0,
   "distance": "string",
   "language":"string",
   "includeText": 0,
   "columns": ["string"],
   "highlightSpec": {
      "tag": "<b>",
      "limit": 0,
      "name": "Highlighted"
      },
   "rankSpec": {
      "name": "Rank"
     }
 }
```

`"query"` specifies the SQL Search query.

`"index"` specifies which SQL Search index you would like to search. If you do not specify an index, SQL Search uses the first index found.

`"option"` is an integer that specifies the type of search to perform. Available values include 0 (syntax search), 1 (syntax search with [stemming](#GSQLSRCH_txtsrch_stemming)), 2 (syntax search with [decompounding and stemming](#GSQLSRCH_txtsrch_stemming)), 3 (syntax search with [fuzzy search](#GSQLSRCH_txtsrch_fuzzy)), and 4 (syntax search with [Regular Expressions](RCOS.md#RCOS_regex)).

`"language"` specifies a two-character string that specifies the language of the text. For example, `"en"` specifies English.

`"includeText"` and `"columns"` specify which columns you would like to return. When `"includeText"` is specified as 1, the field indexed by the SQL Search index is returned. You can use `"columns"` to specify other column names as a JSON array of strings.

`"highlightSpec {name}"` specifies the column alias name for the highlight column.

`"rankSpec {name}"` specifies the column alias name for the rank column.

The returned results format is a JSON object. The returned rows are formatted in a "rows" JSON array: `{` `"rows":[{},{},{}] }`.
