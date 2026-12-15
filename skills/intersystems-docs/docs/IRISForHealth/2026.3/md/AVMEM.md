---
id: AVMEM
title: Process Memory in InterSystems Products
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 8
source_pdf: PDF/pdfs.zip!pdfs/pdfs/AVMEM.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=AVMEM"
generated_by: pdf2md.py 1.0.0
---

# Process Memory in InterSystems Products

## Contents

- [1 Introduction](#AVMEM_introduction)
- [2 Managing The Process Space](#AVMEM_memory_management)
  - [2.1 $ZSTORAGE](#AVMEM_zstorage)
  - [2.2 Maximum Per-Process Memory](#AVMEM_bbsiz)
  - [2.3 $STORAGE](#AVMEM_storage)
- [3 <STORE> Errors](#AVMEM_store_errors)
  - [3.1 Special Considerations](#AVMEM_special_considerations)

This page is about memory usage for data storage in InterSystems IRIS® data platform.

<a id="AVMEM_introduction"></a>

## 1 Introduction

InterSystems IRIS® data platform allocates memory for data storage, in cases such as:

- Public and private variables

  These are assigned memory space when a value is first assigned to them. In the case of local arrays, the combination of the local variable name plus the values of all the subscripts references a single variable value.

  Variables take up space associated with [$STORAGE](RCOS.md#RCOS_vstorage).

- Object instances

  Whenever an object is instantiated, space is allocated to hold the current contents of the object and possibly the objects it references. That space is returned when the last object reference is removed.

- Local I/O buffers

  InterSystems IRIS stores the I/O buffers associated with the devices in use by this process in the process space. For details, see the ObjectScript [OPEN](RCOS.md#RCOS_copen) command and the [*I/O Device Guide*](GIOD.md).

<a id="AVMEM_memory_management"></a>

## 2 Managing The Process Space

A process begins with an initial pool of memory to use for the entities described above. As the application creates them, they consume memory from the pool; when the application removes them, their memory is returned to the pool. For example, when a routine begins executing it almost always creates local variables that consume some memory; when the routine returns and those variables go out of scope, the memory used by those variables is returned and becomes available for re-use.

When an application requires memory, and the process does not have a sufficiently large (contiguous) area of memory available in its pool to satisfy the demand, the process requests an additional chunk of memory from the underlying operating system to add to its pool. Later, if that memory chunk becomes entirely unused, it will be returned to the operating system. Since the order in which entities are assigned memory and the order in which those entities are removed from memory are not necessarily mirror images of one another, as execution proceeds, memory becomes fragmented to some degree. This can affect the allocation and deallocation of memory from the operating system described above.

<a id="AVMEM_zstorage"></a>

### 2.1 $ZSTORAGE

An InterSystems IRIS process may use up to 2TB of memory. To aid in managing memory usage, InterSystems IRIS provides a way for an administrator or application to set a smaller limit on memory consumption. This value is stored in the system variable, [$ZSTORAGE](RCOS.md#RCOS_vzstorage) of each process so that [$ZSTORAGE](RCOS.md#RCOS_vzstorage) always contains the maximum allowed size of process memory (in KB).

The value of [$ZSTORAGE](RCOS.md#RCOS_vzstorage) is specified in units of 1KB. The minimum value allowed is 256, that is, 256KB. The maximum value a process can set for [$ZSTORAGE](RCOS.md#RCOS_vzstorage) is 2TB (231 * 1KB) of memory. Attempts to set a value smaller than the minimum or larger than the maximum will default to the minimum or maximum, respectively.

<a id="AVMEM_bbsiz"></a>

### 2.2 Maximum Per-Process Memory

This value is set via the Management Portal. To access the relevant page, select **System Administration** > **Configuration** > **System Configuration** > **Memory and Startup**. On the page that comes up, set the value in `Maximum Per-Process` `Memory (KB)`.

In the configuration file (`iris.cpf)` this parameter is known as [bbsiz](RACS.md#RACS_bbsiz). This value is the initial value for [$ZSTORAGE](RCOS.md#RCOS_vzstorage) when a process starts.

> [!NOTE]
> The memory limit for a process can also be set when the process is started via the ObjectScript [JOB](RCOS.md#RCOS_cjob) command.

<a id="AVMEM_storage"></a>

### 2.3 $STORAGE

The system variable, [$STORAGE](RCOS.md#RCOS_vstorage), represents the amount of storage still available to the running process. It is given in bytes. When the process request for memory is larger than the value in [$STORAGE](RCOS.md#RCOS_vstorage) or the request to allocate memory from the operating system fails, it generates a <STORE> error.

<a id="AVMEM_store_errors"></a>

## 3 <STORE> Errors

When satisfying the process's request for memory would cause the value of [$STORAGE](RCOS.md#RCOS_vstorage) to become negative, or the request to allocate memory from the operating system fails, it generates a <STORE> error. With regard to handling <STORE> errors where [$STORAGE](RCOS.md#RCOS_vstorage) becomes negative, an InterSystems IRIS process can be thought of as being in one of two modes: normal mode and low-memory mode.

- Normal Mode

  When a process is in normal mode and makes a request for memory that would otherwise cause [$STORAGE](RCOS.md#RCOS_vstorage) to go negative, the process throws a <STORE> error and enters low-memory mode.

- Low-Memory Mode

  In low-memory mode, operations are allowed to push [$STORAGE](RCOS.md#RCOS_vstorage) negative, in order to allow some additional memory for the application to handle the error and clean up. When a process in low-memory mode frees memory such that the value of [$STORAGE](RCOS.md#RCOS_vstorage) rises to at least 256KB (or 25% of [$ZSTORAGE](RCOS.md#RCOS_vzstorage) if that is lower) the process returns to normal mode. In low memory mode a lower limit of approximately -1MB is placed on [$STORAGE](RCOS.md#RCOS_vstorage). Any operation that would otherwise cause [$STORAGE](RCOS.md#RCOS_vstorage) to fall below that limit results in a <STORE> error. The value of the lower limit is defined by the value of [$STORAGE](RCOS.md#RCOS_vstorage) upon entering low-memory mode, minus 1MB.

> [!NOTE]
> A process can set [$ZSTORAGE](RCOS.md#RCOS_vzstorage) to any value in its allowed range. If [$ZSTORAGE](RCOS.md#RCOS_vzstorage) is set to a value less than is currently in use, [$STORAGE](RCOS.md#RCOS_vstorage) will have a negative value. If this occurs while the process is in normal mode, the next operation that allocates memory will cause the process to get a <STORE> error and enter low memory mode with the lower limit equal to that value minus 1MB. If this occurs while the process is already in low memory mode, the lower limit remains unaltered.

For <STORE> errors which result from exceeding the -1MB low-memory-mode limit, or that result from a failure to allocate memory from the operating system, the behavior of the process is unpredictable because there is so little memory available.

The process may be able to handle the error normally, the error handler may get a <STORE> error, or the error handler may not be able to be invoked and the process may halt.

An error handler may address the <STORE> error using one or more of these approaches:

- Abort the computation that caused the memory request, possibly freeing up any storage that the computation had obtained up until the <STORE> error occurred.
- Attempt to generate more available memory itself by getting rid of unneeded data.
- Perform whatever cleanup is necessary (such as closing open files), and terminate the program.
- Set the value of [$ZSTORAGE](RCOS.md#RCOS_vzstorage) to a larger value allowing the process to continue and request more memory in the future.

> [!NOTE]
> An operating system may impose a maximum memory allocation cap on running applications. If your InterSystems IRIS instance is subject to such a cap, a process may be unable to obtain all of the memory specified by `$ZSTORAGE`, resulting in a <STORE> error.

<a id="AVMEM_special_considerations"></a>

### 3.1 Special Considerations

**3.1.1 Platforms**

Most InterSystems IRIS instances run on systems that have less than 2TB available to allocate per InterSystems IRIS process. On such systems, when an InterSystems IRIS process exhausts the available system memory (real physical memory plus available swap space), the underlying system may deal with this condition in a number of ways. Some examples are:

- On some platforms, the system sends a signal that causes the InterSystems IRIS process to terminate.
- On some platforms (for example Linux and AIX), the system uses a heuristic algorithm to kill the process that it deems to be the most offensive. This may be the InterSystems IRIS process, but it could also be another chosen process.
- Some systems deal with memory exhaustion by generating a kernel “panic” which crashes the underlying operating system.
- Some systems can handle the memory exhausted situation, but the recovery may result in access violations in the InterSystems IRIS process.

Good programming practice indicates that an InterSystems IRIS process should not depend on the error recovery algorithm used by the underlying platform. Instead, such processes should provide adequate design, testing, and logging to allow the process to estimate and manage its own resource requirements appropriately.
