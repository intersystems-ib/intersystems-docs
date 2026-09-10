---
id: ALEGROU
title: Legacy Forms of Subroutines
product: IRISForHealth
version: 2026.2
release: Version 2026.2
doc_date: 2026-09-09
pages: 10
source_pdf: PDF/pdfs.zip!pdfs/pdfs/ALEGROU.pdf
source_url: "https://docs.intersystems.com/irisforhealth20262/csp/docbook/DocBook.UI.Page.cls?KEY=ALEGROU"
generated_by: pdf2md.py 1.0.0
---

# Legacy Forms of Subroutines

## Contents

- [1 Recognizing Legacy Forms](#ALEGROU_guide)
- [2 Subroutines](#ALEGROU_subrs)
  - [2.1 Syntax](#21-syntax)
  - [2.2 Description](#ALEGROU_subrsdesc)
- [3 Functions](#ALEGROU_funcs)
  - [3.1 Syntax](#ALEGROU_funcssyntax)
  - [3.2 Description](#ALEGROU_funcsdesc)
- [4 Legacy Code and Labels](#ALEGROU_labels)

A routine can contain multiple subroutines, using the term *subroutine* in a generic sense. InterSystems recommends that in any new routines you may create, you define [procedures](GCOS.md#GCOS_syntax_routines). In existing code, you may see subroutines of other forms. This page describes these other forms and explains how to invoke them, if needed.

<a id="ALEGROU_guide"></a>

## 1 Recognizing Legacy Forms

Legacy forms of subroutines use labels but are not enclosed within curly braces. The following list shows the possible syntaxes with their formal names, for reference purposes. In all cases, *label* is the identifier for the unit of code, *args* is the argument list, and the optional *scopekeyword* is either `Public` or `Private`.

**subroutine**

Formally, a true subroutine (as opposed to a subroutine in a generic sense) is a unit of code of the following form:

```
label(args) scopekeyword
      //implementation
  QUIT
```

See [Subroutines](#ALEGROU_subrs).

**extrinsic function**

Formally, a true extrinsic function (as opposed to a system-defined ObjectScript intrinsic function) is a unit of code of the following form:

```objectscript
label(args) scopekeyword
      //implementation
  QUIT optionalreturnvalue
```

A function returns a value, unlike a subroutine. See [Functions](#ALEGROU_funcs).

In these legacy forms, variables defined within them are available after the subroutine or function finishes execution. Consequently, these legacy forms use different techniques to manage variable scope—specifically the NEW and KILL commands.

<a id="ALEGROU_subrs"></a><a id="ALEGROU_subrssyntax"></a>

## 2 Subroutines

### 2.1 Syntax

Subroutine syntax:

```
label [ ( param [ = default  ][ , ...] ) ]
code
   QUIT
```

Invoking syntax:

```objectscript
DO label [ ( param [ , ...]  ) ]
```

or

```
GOTO label
```

| Argument | Description |
| --- | --- |
| label | The name of the subroutine. A standard label. It must start in column one. The parameter<br>parentheses following the label are optional. If specified, the subroutine cannot be invoked<br>using a GOTO call. Parameter parentheses prevent code execution from “falling through”<br>into a subroutine from the execution of the code that immediately precedes it. When<br>InterSystems IRIS encounters a label with parameter parentheses (even if they are empty)<br>it performs an implicit QUIT, ending execution rather than continuing to the next line in the<br>routine. |
| param | The parameter value(s) passed from the calling program to the subroutine. A subroutine<br>invoked using the GOTO command cannot have param values, and must not have<br>parameter parentheses. A subroutine invoked using the DO command may or may not<br>have param values. If there are no param values, empty parameter parentheses may be<br>specified or omitted. Specify a param variable for each parameter expected by the<br>subroutine. The expected parameters are known as the formal parameter list.. There may<br>be none, one, or more than one param. Multiple param values are separated by commas.<br>InterSystems IRIS automatically invokes NEW on the referenced param variables.<br>Parameters may be passed by value or by reference. |
| default | An optional default value for the param preceding it.You can either provide or omit a default<br>value for each parameter. A default value is applied when no actual parameter is provided<br>for that formal parameter, or when an actual parameter is passed by reference and the<br>local variable in question does not have a value. This default value must be a literal: either<br>a number, or a string enclosed in quotation marks.You can specify a null string ("") as a<br>default value. This differs from specifying no default value, because a null string defines<br>the variable, whereas the variable for a parameter with no specified or default value would<br>remain undefined. If you specify a default value that is not a literal, InterSystems IRIS<br>issues a <PARAMETER> error. |
| code | A block of code. This block of code is normally accessed by invoking the label. However,<br>it can also be entered (or reentered) by calling another label within the code block or issuing<br>a label + offset GOTO command. A block of code can contain nested calls to other<br>subroutines, functions, or procedures. It is recommended that such nested calls be<br>performed using DO commands or function calls, rather than a linked series of GOTO<br>commands. This block of code is normally exited by an explicit QUIT command; this QUIT<br>command is not always required, but is a recommended coding practice.You can also exit<br>a subroutine by using a GOTO to an external label. |

<a id="ALEGROU_subrsdesc"></a>

### 2.2 Description

A subroutine is a block of code identified by a label found in the first column position of the first line of the subroutine. Execution of a subroutine most commonly completes by encountering an explicit **QUIT** statement.

A subroutine is invoked by either the **DO** command or the **GOTO** command.

- A **DO** command executes a subroutine and then resumes execution of the calling routine. Thus, when InterSystems IRIS encounters a **QUIT** command in the subroutine, it returns to the calling routine to execute the next line following the **DO** command.
- A **GOTO** command executes a subroutine but does not return control to the calling program. When InterSystems IRIS encounters a **QUIT** command in the subroutine, execution ceases.

You can pass parameters to a subroutine invoked by the **DO** command; you cannot pass parameters to a subroutine invoked by the **GOTO** command. You can pass parameters by value or by reference. See [Passing Arguments](GCOS.md#GCOS_invoking).

The same variables are available to a subroutine and its calling routine.

A subroutine does not return a value.

<a id="ALEGROU_funcs"></a>

## 3 Functions

A function, by default and recommendation, is a procedure. You can, however, define a function that is not a procedure. This section describes such functions.

<a id="ALEGROU_funcssyntax"></a>

### 3.1 Syntax

Non-procedure function syntax:

```objectscript
label ( [param [ = default  ]] [ , ...] )
code
   QUIT expression
```

Invoking syntax:

```
command $$label([param[ ,...]])
```

or

```objectscript
DO label([param[ ,...]])
```

| Argument | Description |
| --- | --- |
| label | The name of the function. A standard label. It must start in column one. The<br>parameter parentheses following the label are mandatory. |
| param | A variable for each parameter expected by the function. The expected parameters<br>are known as the formal parameter list .There may be none, one, or more than one<br>param. Multiple param values are separated by commas. InterSystems IRIS<br>automatically invokes NEW for the referenced param variables. Parameters may<br>be passed by value or by reference. |
| default | An optional default value for the param preceding it.You can either provide or omit<br>a default value for each parameter. A default value is applied when no actual<br>parameter is provided for that formal parameter, or when an actual parameter is<br>passed by reference and the local variable in question does not have a value. This<br>default value must be a literal: either a number, or a string enclosed in quotation<br>marks.You can specify a null string () as a default value.This differs from specifying<br>no default value, because a null string defines the variable, whereas the variable<br>for a parameter with no specified or default value would remain undefined. If you<br>specify a default value that is not a literal, InterSystems IRIS issues a<br><PARAMETER> error. |
| code | A block of code. This block of code can contain nested calls to other functions,<br>subroutines, or procedures. Such nested calls must be performed using DO<br>commands or function calls.You cannot exit a function’s code block by using a<br>GOTO command. This block of code can only be exited by an explicit QUIT<br>command with an expression. |
| expression | The function’s return value, specified using any valid ObjectScript expression. The<br>QUIT command with expression is a mandatory part of a user-defined function.The<br>value that results from expression is returned to the point of invocation as the result<br>of the function. |

<a id="ALEGROU_funcsdesc"></a>

### 3.2 Description

User-defined functions are described in this section. Calls to user-defined functions are identified by a `$$` prefix. (A user-defined function is also known as an *extrinsic function*.)

User-defined functions allow you to add functions to those supplied by InterSystems IRIS. Typically, you use a function to implement a generalized operation that can be invoked from any number of programs.

A function is always called from within an ObjectScript command. It is evaluated as an expression and returns a single value to the invoking command. For example:

```objectscript
 SET x=$$myfunc()
```

<a id="ALEGROU_labels"></a>

## 4 Legacy Code and Labels

A [procedure](GCOS.md#GCOS_syntax_routines) is defined by a label and curly braces, which encapsulate the implementation. In contrast, for the legacy forms of subroutines shown on this page, there is no automatic encapsulation of the code. That is, a label provides an entry point, but it does not define an encapsulated unit of code. This means that once the labelled code executes, execution continues into the next labelled unit of code unless execution is stopped or redirected elsewhere. There are three ways to stop execution of a unit of code:

- Execution encounters a [QUIT](RCOS.md#RCOS_cquit) or [RETURN](RCOS.md#RCOS_creturn).
- Execution encounters the closing curly brace (“}”) of a [TRY](RCOS.md#RCOS_ctry). When this occurs, execution continues with the next line of code following the associated **CATCH** block.
- Execution encounters the next procedure block (a label with parameter parentheses). Execution stops when encountering a label line with parentheses, even if there are no parameters within the parentheses.

In the following example, code execution continues from the code under label0 to that under label1:

```objectscript
  SET x = $RANDOM(2)
  IF x=0 {DO label0
           WRITE "Finished Routine0",! }
  ELSE {DO label1
           WRITE "Finished Routine1",! }
  QUIT
label0
  WRITE "In Routine0",!
  FOR i=1:1:5 {
      WRITE "x = ",x,!
      SET x = x+1 }
  WRITE "At the end of Routine0",!
label1
  WRITE "In Routine1",!
  FOR i=1:1:5 {
      WRITE "x = ",x,!
      SET x = x+1 }
  WRITE "At the end of Routine1",!
```

In the following example, the labeled code sections end with either a [QUIT](RCOS.md#RCOS_cquit) or [RETURN](RCOS.md#RCOS_creturn) command. This causes execution to stop. Note that **RETURN** always stops execution, **QUIT** stops execution of the current context:

```objectscript
  SET x = $RANDOM(2)
  IF x=0 {DO label0
           WRITE "Finished Routine0",! }
  ELSE {DO label1
           WRITE "Finished Routine1",! }
  QUIT
label0
  WRITE "In Routine0",!
  FOR i=1:1:5 {
      WRITE "x = ",x,!
      SET x = x+1
      QUIT }
  WRITE "Quit the FOR loop, not the routine",!
  WRITE "At the end of Routine0",!
  QUIT
  WRITE "This should never print"
label1
  WRITE "In Routine1",!
  FOR i=1:1:5 {
      WRITE "x = ",x,!
      SET x = x+1 }
  WRITE "At the end of Routine1",!
  RETURN
  WRITE "This should never print"
```

In the following example, the second and third labels identify procedure blocks (a label specified with parameter parentheses). Execution stops when encountering a procedure block label:

```objectscript
  SET x = $RANDOM(2)
  IF x=0 {DO label0
           WRITE "Finished Routine0",! }
  ELSE {DO label1
           WRITE "Finished Routine1",! }
  QUIT
label0
  WRITE "In Routine0",!
  FOR i=1:1:5 {
      WRITE "x = ",x,!
      SET x = x+1 }
  WRITE "At the end of Routine0",!
label1()
  WRITE "In Routine1",!
  FOR i=1:1:5 {
      WRITE "x = ",x,!
      SET x = x+1 }
  WRITE "At the end of Routine1",!
label2()
  WRITE "This should never print"
```
