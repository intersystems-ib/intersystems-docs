---
id: GWORK
title: Using the Work Queue Manager
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 30
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GWORK.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=GWORK"
generated_by: pdf2md.py 1.0.0
---

# Using the Work Queue Manager

## Contents

- [1 Introduction to the Work Queue Manager](#1-introduction-to-the-work-queue-manager)
  - [1.1 Introduction](#GWORK_intro_intro)
  - [1.2 Code Requirements](#GWORK_requirements)
  - [1.3 Basics](#GWORK_basics)
  - [1.4 Example](#GWORK_basic_ex)
  - [1.5 Methods for Creating Work Queues](#GWORK_basic_methods)
  - [1.6 Properties of Work Queues](#GWORK_properties)
  - [1.7 Returning Information](#GWORK_returninfo)
- [2 Managing Categories](#2-managing-categories)
  - [2.1 System Categories](#GWORK_categories_system)
  - [2.2 Category Properties](#GWORK_categories_props)
  - [2.3 Creating, Modifying, and Deleting Categories](#GWORK_categories_manage)
- [3 Using Callbacks](#3-using-callbacks)
  - [3.1 Including Callbacks for Work Items](#GWORK_workitem_callbacks)
  - [3.2 Including Callbacks to Determine Completion](#GWORK_wait)
- [4 Deferring Work Items](#4-deferring-work-items)
  - [4.1 Deferring and Activating Work Items](#GWORK_deferred_workitems)
  - [4.2 Usage Notes for Deferred Work Items](#GWORK_deferred_usage)
  - [4.3 Example](#GWORK_deferred_example)
- [5 Controlling Output to the Current Device](#5-controlling-output-to-the-current-device)
- [6 Pausing and Resuming a Work Queue](#6-pausing-and-resuming-a-work-queue)
  - [6.1 Pausing Work](#GWORK_pause)
  - [6.2 Resuming Work](#GWORK_resume)
- [7 Detaching and Attaching a Work Queue](#7-detaching-and-attaching-a-work-queue)
  - [7.1 Detaching a Work Queue](#GWORK_detach)
  - [7.2 Attaching a Work Queue](#GWORK_attach)
  - [7.3 Example](#GWORK_detach_attach_example)
- [8 Stopping a Work Queue and Removing Work Items](#8-stopping-a-work-queue-and-removing-work-items)
- [9 Specifying Setup and Teardown Processing](#9-specifying-setup-and-teardown-processing)
  - [9.1 Setup](#GWORK_setupcode)
  - [9.2 Teardown](#GWORK_teardowncode)
- [10 About Worker Jobs](#10-about-worker-jobs)

<a id="GWORK_intro"></a>

## 1 Introduction to the Work Queue Manager

<a id="GWORK_intro_intro"></a>

### 1.1 Introduction

The Work Queue Manager is a feature of InterSystems IRIS® data platform that enables you to improve performance by distributing work to multiple concurrent processes programmatically. It provides an efficient and straightforward API that enables you to off-load process management.

InterSystems code uses the Work Queue Manager internally in several places. Wherever you have [code that meets the requirements](#GWORK_requirements), you can [use the Work Queue Manager](#GWORK_basics) to perform parallel processing.

In addition to reducing the time needed to process large workloads, the Work Queue Manager provides you with a high level of control over how the CPU resources on your system are used. For example, you can create [categories](#GWORK_categories) of work and define the number of [worker jobs](#GWORK_jobs) assigned to the categories. Additionally, the Work Queue Manager provides work load metrics so that you can monitor the load on your system in real time.

The following pages provide details on [using](#GWORK_basics) this feature. Also see `%SYSTEM.WorkMgr` and `%SYSTEM.ShardWorkMgr`, and `%SYSTEM.AbstractWorkMgr` in the class reference.

<a id="GWORK_requirements"></a>

### 1.2 Code Requirements

The [Work Queue Manager](#GWORK_intro) processes *units of work* (also called *work items*), which are ObjectScript class methods or subroutines that meet the following requirements:

- The class method or subroutine can be processed independently. For example, a unit of work cannot rely on output from a different unit of work. Independence is required because units of work may be processed in any order. (However, you can use callbacks to execute work sequentially if needed. For more information, see [Using Callbacks](#GWORK_using_callbacks).)
- The class method or subroutine is on the order of thousands of lines of ObjectScript code in size. This requirement ensures that the overhead of the framework is not a significant factor.

  Furthermore, it is preferable to use a large number (for example, 100) of smaller units of work rather than a small number of very large units of work (for example, 4). Distributing the work in such a way permits the system to scale up when more CPU cores are available.

- The code returns a `%Status` value to indicate success or failure so that the `Sync()` method can return a `%Status` value to indicate overall success or failure. Alternatively, the unit of work can throw an exception that is trapped, converted to a `%Status` value, and returned in the master process.
- If the code changes the same global as a different unit of work, you must employ a locking strategy to ensure that one worker job cannot change the global while another worker is reading it.
- The code does not include exclusive NEWs, KILLs, or unLOCKs since these interfere with the framework.
- If the code includes process-private globals for storing data, these process-private globals are not accessed from the master process or from any other chunk. This requirement is necessary since multiple jobs process each chunk.
- Any logic called as part of the class method or subroutine is correctly cleaned up such that no variables, locks, process-private globals, or other artifacts remain in the partition. This requirement is important since the same process will be used to subsequently process completely separate work items.

<a id="GWORK_basics"></a>

### 1.3 Basics

This section discusses `%SYSTEM.WorkMgr` specifically. Also see `%SYSTEM.ShardWorkMgr` in the class reference; both classes share a common API.

To use the [Work Queue Manager](#GWORK_intro) to perform parallel processing:

1. Identify the ObjectScript code that you want to process in parallel. See [Code Requirements](#GWORK_requirements).
2. Divide your code into *units of work*.
3. Create a *work queue*, which is an instance of the `%SYSTEM.WorkMgr` class. To do so, call the `%New()` method of the `%SYSTEM.WorkMgr` class. The method returns a work queue.

  You can specify the number of parallel [worker jobs](#GWORK_jobs) to use, or you can use the default, which depends on your machine and operating system. Additionally, if you have created [categories](#GWORK_categories), you can specify the category that the jobs should be taken from.

  When you create a work queue, the Work Queue Manager creates the following artifacts:

  - A global that contains information about the work queue such as what namespace the work queue runs in
  - A location and an event queue for the serialized units of work that the work queue must process
  - A location and an event queue for completion events that are created as the work queue finishes processing units of work
4. Add units of work (also called work items) to the work queue. To do so, you can call the `Queue()`, `QueueCallback()`, or `QueueDeferred()` method. As arguments, you pass the name of a class method (or subroutine) and any corresponding arguments.

  Items added to the queue are immediately available to begin processing unless they were added using the `QueueDeferred()` method in which case they are not available for processing until `ActivateDeferred()` is called. Processing begins immediately starting with the first work items in the queue.

  If there are more items in the queue than there are worker jobs available to the queue, then the jobs compete to empty the queue. For example, if there are 100 items and four jobs, each job removes an item from the head of the queue, processes it, and then returns to the head of the queue to remove and process another item. This pattern continues until the queue is empty.

  The Work Queue Manager uses the security context of the caller when running a work item.

  When you queue work items, the Work Queue Manager performs the following tasks:

  - Serializes the arguments, security context, and class method or subroutine that comprises the unit of work, and then inserts the serialized data into the global that lists the units of work associated with the work queue.
  - Signals an event on the work queue.
  - If additional worker jobs are required and available to process the units of work, causes a worker job to attach to the work queue and decrements the number of available worker jobs.
5. Wait for the work to be completed. To do so, you can call the `Sync()` method of the work queue.

  The Work Queue Manager then performs the following tasks:

  - Waits for a completion event. Note: Units of work added with `QueueDeferred()` must also be activated and completed, otherwise `Sync()` will hang until these units complete.
  - Displays output such as workload metrics to the terminal
  - Collects any errors related to the unit of work
  - If you added units of work to the work queue using the `QueueCallback()` method, runs the callback code
6. Continue processing as appropriate for your application.

<a id="GWORK_basic_ex"></a>

### 1.4 Example

The following example shows these basic steps:

```objectscript
    Set queue=##class(%SYSTEM.WorkMgr).%New()
    For i = 1:1:filelist.Count() {
        Set sc=queue.Queue("..Load",filelist.GetAt(i))
        If $$$ISERR(sc) {
            Return sc
        }
    }
    Set sc=queue.Sync()
    If $$$ISERR(sc) {
        Return sc
    }
```

The code initializes the Work Queue Manager and then iterates through a list of files. For each file, the code adds a work queue item that loads a file. After adding all the work queue items, the code waits for the work to be completed.

> [!NOTE]
> The `%SYSTEM.WorkMgr` class supports more complex workflows with the methods described in other topics.

<a id="GWORK_basic_methods"></a>

### 1.5 Methods for Creating Work Queues

To create work queues, add items, and check for completion, use the following methods of the `%SYSTEM.WorkMgr` class:

**%New()**

```
classmethod %New(qspec As %String = "", numberjobs As %Integer, category) as WorkMgr
```

Creates, initializes, and returns a *work queue*, which is an instance of the `%SYSTEM.WorkMgr` class that you can use to perform parallel processing. The method accepts the following arguments:

**qspec**

A string of compiler flags and qualifiers that affect code running within this work queue. See [Flags and Qualifiers](RCOS.md#RCOS_vsystem_flags_qualifiers).

**numberjobs**

The maximum number of parallel worker jobs to use in this work queue. The default depends on the characteristics of the machine and operating system.

**category**

The name of the category that supplies the worker jobs to use in this work queue. For more information, see [Managing Categories](#GWORK_categories).

The system does not allocate any worker jobs to the queue upon creation. Worker jobs are allocated only after you add a unit of work to the work queue.

**Queue()**

```
method Queue(work As %String, args... As %String) as %Status
```

Adds a unit of work to a work queue. The method accepts the following arguments:

**work**

The code to execute. In general, the code should return a `%Status` value to indicate success or failure.

If the code returns a `%Status` value, you can use the following syntax:

- `##class(Classname).ClassMethod` for a class method, where *Classname* is the [fully qualified name](GOBJ.md#GOBJ_classes_intro) of the class and *ClassMethod* is the name of the method.

  If the method is in the same class, you can use the syntax `..ClassMethod` as shown in the example.

- `$$entry^rtn` for a subroutine, where *entry* is the name of the subroutine and *rtn* is the name of the routine.

  If the code does not return a `%Status` value, use the following syntax instead:

- `=##class(Classname).ClassMethod` for a class method (or `=..ClassMethod` if the method is in the same class)
- `entry^rtn` for a subroutine

  See [About Units of Work](#GWORK_requirements) for information about the requirements for units of work.

**args**

  A comma-separated list of arguments for the class method or subroutine. To pass a multidimensional array as an argument, precede that argument with a period as usual so that it is passed by reference.

  The size of the data passed in these arguments should be relatively small to make the most of the framework. To pass a large amount of information, use a global instead of an argument.

  As you queue units of work, the system allocates worker jobs one at a time up to the *numberjobs* value that you specified when you created the work queue or up to the default value. Additionally, the security context of the caller is recorded, and each work item runs within that security context.

**QueueCallback()**

  ```
  method QueueCallback(work As %String, callback As %String, args... As %String) as %Status
  ```

  Adds a unit of work to a work queue and executes code after the work item completes. See [Using Callbacks](#GWORK_using_callbacks) for details.

**QueueDeferred()**

  ```
  method QueueDeferred(Output dtoken AS %String, work As %String, args... As %String) as %Status
  ```

  Adds a *deferred* unit of work to a work queue. This unit of work is not available for processing until `ActivateDeferred()` is called with the corresponding *dtoken*. See [Deferring Work Items](#GWORK_deferred) for details.

**ActivateDeferred()**

  ```
  method ActivateDeferred(dtoken As %String) as %Status
  ```

  Makes a deferred unit of work available for a worker to process using its corresponding *dtoken*. See [Deferring Work Items](#GWORK_deferred) for details.

**Sync()**

  ```
  method Sync(qspec As %String, errorlog As %String) as %Status
  ```

  Waits for all work items to be finished processing (including *deferred* work items), then returns a `%Status` value to indicate success or failure. If any *deferred* work items are not activated, the `Sync()` method hangs until those items are activated and finished processing. The `%Status` value contains information from all `%Status` values returned by the work items.

  The method accepts the following arguments:

**qspec**

  A string of compiler flags and qualifiers. See [Compiler Flags and Qualifiers](RCOS.md#RCOS_vsystem_flags_qualifiers).

**errorlog**

  A string of any error information, which is returned as output.

<a id="GWORK_properties"></a>

### 1.6 Properties of Work Queues

Each work queue (or instance of `%SYSTEM.WorkMgr`) has the following properties:

**NumWorkers**

The number of worker jobs assigned to the work queue.

**NumActiveWorkers**

The number of currently active workers.

<a id="GWORK_returninfo"></a>

### 1.7 Returning Information

The work units can return information (other than status), which is helpful especially in shard queue manager situations where communication with the parent process may not be simple. To do this, the work units can write to the public *%result* multidimensional array. The caller can access this array in either of two ways:

- This array is returned by reference in the `WaitOne()` method.
- The variable *%result* is available within the `QueueCallback()` method.

<a id="GWORK_categories"></a>

## 2 Managing Categories

A *category* is an independent pool of [worker jobs](#GWORK_jobs) for the [Work Queue Manager](#GWORK_intro). When you initialize a set of worker jobs, you can specify the category that supplies the workers. If any of the worker jobs in the set request additional worker jobs while executing work items, then the new worker jobs are from the same category.

Each work category always has at least one worker job available to immediately process work items. The category also has a maximum number of additional worker jobs that can be simultaneously working.

For example, suppose that you assign a maximum of eight workers to the SQL category supplied by the system. Then, suppose that you create a category for processes related to building Business Intelligence cubes, and assign a maximum of four workers to that category. Then whatever processing is occurring in the SQL category, the workers in the BusinessIntelligence category are available to process their work items immediately.

<a id="GWORK_categories_system"></a>

### 2.1 System Categories

The system includes three categories that you cannot delete:

- The `SQL` category is used for SQL query processing performed by the system, including parallel processing of queries.
- The `Default` category supplies worker jobs when you initialize a set of worker jobs without specifying a category.
- The `Utility` category supplies worker jobs for tasks related to tuning tables and schemas and building and validating indices.

<a id="GWORK_categories_props"></a>

### 2.2 Category Properties

Each category has properties that affect the behavior of each work queue in the category. These properties are:

**DefaultWorkers**

When a work queue in this category is created and no worker job count is specified, this becomes the number of worker jobs in the work queue. The default value for this property is the number of cores.

**MaxActiveWorkers**

Maximum number of active worker jobs kept in the pool of jobs servicing requests in this category (in addition to the one job that is always available). Idle jobs are detected and new jobs are started automatically to keep the maximum active job number around this limit. The Work Queue Manager considers blocked workers, such as ones waiting for I/O or for a LOCK, as workers that are not active. For example, if **MaxActiveWorkers** is 10 and there are 5 active jobs and 5 blocked jobs, the Work Queue Manager starts up to 5 additional workers to try to have 10 active workers.

The default value is twice the number of cores.

**MaxWorkers**

Maximum number of workers jobs for a work queue in this category. If you specify a larger number of worker jobs when creating the work queue, this limit is used instead. The default is twice the number of cores.

**MaxTotalWorkers**

If specified, this is the maximum number of workers that the Work Queue Manager will start for this category.

For I/O intensive workloads, the **MaxActiveWorkers** setting does not make sense as the workers will mostly be idle waiting for the I/O to complete. In such cases, it makes more sense to limit the maximum total number of workers that can be started.

If **MaxTotalWorkers** is specified, this value is used in addition to the **MaxActiveWorkers**. The Work Queue Manager first calculates the number of workers based on the **MaxActiveWorkers** setting and then limits the number of workers based on the **MaxTotalWorkers** setting.

This setting is available only via the `Config.WorkQueues` API.

**AlwaysQueue**

Controls whether a newly created group immediately receives at least one worker. By default, when a worker group is created in a category, it immediately receives at least one worker, even if that requires the Work Queue Manager to start a new worker. If **AlwaysQueue** is true for a category, then when a worker group is created in a category, if all workers are currently busy, the new group does not receive a worker until another worker has become free.

This setting is available only via the `Config.WorkQueues` API.

**Partition size**

*Optional*

Specifies the maximum partition size, [`$ZSTORAGE`](RCOS.md#RCOS_vzstorage), for workers of this category. If **Partition size** is specified and nonzero, workers of this category use this value as their maximum partition size. If **Partition size** is set to `0` or left empty, workers of this category use the maximum `$ZSTORAGE` value, 2,147,483,647 (KB). This fallback mechanism allows you to specify the workers’ maximum partition size per category or use the maximum `$ZSTORAGE` value.

When the value of **Partition size** is changed, the new value of **Partition size** applies to worker jobs that start after the change is saved.

**Timeout**

*Optional*

Specifies, in seconds, how long a worker job in this category waits if no work is available before being removed.

The timeout does not apply while a worker is processing a work item.

A longer timeout period avoids repeatedly starting new processes for intermittent workloads; while a shorter timeout period frees process resources sooner. If **Timeout** is set to `0` or left empty, workers of this category use the default timeout of 600 seconds. This fallback mechanism allows you to specify the workers’ timeout per category or use the default timeout value.

When the value of **Timeout** is changed, the new value of **Timeout** applies to worker jobs that start after the change is saved.

<a id="GWORK_categories_manage"></a>

### 2.3 Creating, Modifying, and Deleting Categories

You can create categories, adjust category properties, and delete custom categories in the Management Portal. See [Configuring Work Queue Manager Categories](GSA.md#GSA_config_wqm).

If you prefer, you can also work with categories using the `Config.WorkQueues` APIs.

<a id="GWORK_using_callbacks"></a>

## 3 Using Callbacks

A callback is code that the [Work Queue Manager](#GWORK_intro) must execute after completing a work item. You can use callbacks for two reasons:

- To perform work that is dependent on the completion of a work item
- To signal that all queued work is completed if you choose to complete work items asynchronously

<a id="GWORK_workitem_callbacks"></a>

### 3.1 Including Callbacks for Work Items

To add a callback, you call the `QueueCallback()` method instead of the `Queue()` method when adding work items to the work queue:

```
method QueueCallback(work As %String, callback As %String, args... As %String) as %Status
```

The *work* and *args* methods are the same as for the `Queue()` method. However, the *callback* argument specifies the callback code to execute using the following syntax:

- `##class(Classname).ClassMethod` for a class method
- `$$entry^rtn` for a subroutine

The class method or subroutine must accept the same arguments, in the same order, as the main work item. The master process passes the same arguments to the main work item and to the callback code.

The callback code can access the following public variables:

- *%job*, which contains the [job ID](RCOS.md#RCOS_vjob) of the [process](#GWORK_jobs) that actually did the work
- *%status*, which contains the `%Status` value returned by the unit of work
- *%workqueue*, which is the OREF of the work queue instance

These public variables are available within the callbacks but not within the work items.

<a id="GWORK_wait"></a>

### 3.2 Including Callbacks to Determine Completion

Instead of using the `Sync()` method to wait for all the queued work in a work queue to be completed before returning to the master process, you can poll the Work Queue Manager to determine completion as follows:

- Use the `QueueCallback()` method instead of the `Queue()` method to add work items to the work queue as described in the previous section.
- When the work is completed for all work items, set the public variable *%exit* to 1 in the [callback code](#GWORK_workitem_callbacks).
- Use the `Wait()` method instead of the `Sync()` method:

  ```
  method Wait(qspec As %String, byRef AtEnd As %Boolean) as %Status
  ```

The `Wait()` method waits for a signal from a callback to exit back to the caller. Specifically, it waits for the callback code to set the public variable *%exit* equal to 1. `Wait()` returns *AtEnd* by reference. When *AtEnd* is 1, all the work is completed. Alternatively, if *AtEnd* is 0, one or more work items are not completed.

<a id="GWORK_deferred"></a>

## 4 Deferring Work Items

A *deferred* work item is a unit of work that is added to a work queue in the [Work Queue Manager](#GWORK_intro), but is not available to be processed until it is activated. This functionality allows you to schedule work that cannot begin processing immediately, for example because required data is not yet available.

<a id="GWORK_deferred_workitems"></a>

### 4.1 Deferring and Activating Work Items

To add a deferred unit of work, you call the `QueueDeferred()` method instead of the `Queue()` method when adding work items to the work queue:

```
method QueueDeferred(Output dtoken AS %String, work As %String, args... As %String) as %Status
```

The *work* and *args* methods are the same as for the `Queue()` method. However, the unit of work is not available for processing until the `ActivateDeferred()` method is called using the *dtoken* output variable.

To activate a deferred unit of work, you call the `ActivateDeferred()` method:

```
method ActivateDeferred(dtoken As %String) as %Status
```

When this method is called, the corresponding unit of work moves out of its *deferred* state and is made available for processing.

<a id="GWORK_deferred_usage"></a>

### 4.2 Usage Notes for Deferred Work Items

Keep the following notes in mind when using deferred work items:

- The deferred work item can be activated later within the same process or you can pass the corresponding *dtoken* to another process and activate the work item from that process.
- A work queue can include both *active* work items (those queued by the `Queue()` or `QueueCallback()` methods) and *deferred* work items.
- If you use the `QueueDeferred()` method to defer work, then you must ensure that you have called `ActivateDeferred()` on all of the *dtokens* before calling `Sync()`. Otherwise, `Sync()` will hang waiting for all of the *deferred* items to be activated and finished processing.

<a id="GWORK_deferred_example"></a>

### 4.3 Example

The following shows a simple example of using deferred work items:

```objectscript
 Set queue=##class(%SYSTEM.WorkMgr).%New()
 For i=1:1:filelist.Count() {
    Set filename=filelist.GetAt(i)
    Set sc=queue.QueueDeferred(.dtoken,"..Load",filename)
    If $$$ISERR(sc) {
       Return sc
    }
    Set dtokens($i(dtokens))=dtoken
 }
 Set waited=0
 While '$Get(^MyApp.BatchReady(batchId)) {
    Hang 5
    Set waited=waited+5
    If waited'<180 {
       Return $$$ERROR($$$GeneralError,"Timed out waiting for data to be ready")
    }
 }
 For i = 1:1:dtokens {
    Set sc=queue.ActivateDeferred(dtokens(i))
    If $$$ISERR(sc) {
       Return sc
    }
 }
 Set sc=queue.Sync()
 If $$$ISERR(sc) {
    Return sc
 }
 Return sc
```

The example initializes the Work Queue Manager, creates a queue, then iterates through a list of files. For each file, the code adds a *deferred* work item that will load the file. The code then checks a global node every five seconds for a flag indicating that the files are ready to be loaded. Once this flag is true, it iterates through each *dtoken* and activates the corresponding work item using the `ActivateDeferred()` method. This makes the *deferred* work items available for processing. Once each work item is activated, the `Sync()` method is called which will return status information once each work item is finished processing.

<a id="GWORK_output"></a>

## 5 Controlling Output to the Current Device

This page describes how the [Work Queue Manager](#GWORK_intro) handles output written to the current device. By default, if work items generate output (`WRITE` statements) to the current device, the work queue saves the output in a buffer until the end of `Sync()` or `Wait()`. If you want a work item to generate output earlier, have that work item call the `Flush()` class method of the `%SYSTEM.WorkMgr` class, for example:

```objectscript
set sc = $system.WorkMgr.Flush()
```

When the work item calls this method, that causes the parent work queue to write all saved output for the work item, up to the [maximum string limit](RCOS.md#RCOS_appx_limits_string_length).

Additionally, you can use the `-d` flag to suppress all output to the current device. In this case, the `Flush()` method does nothing, because there is no output.

<a id="GWORK_pause_resume"></a>

## 6 Pausing and Resuming a Work Queue

For use with the [Work Queue Manager](#GWORK_intro), the `%SYSTEM.WorkMgr` class provides methods you can use to [pause](#GWORK_pause) and [resume](#GWORK_resume) work within a work queue.

For information on halting work completely, see [Stopping a Work Queue and Removing Work Items](#GWORK_halt).

<a id="GWORK_pause"></a>

### 6.1 Pausing Work

```
method Pause(timeout As %Integer, ByRef completed As %Boolean = 0) as %Status
```

Prevents the [worker jobs](#GWORK_jobs) associated with this work queue from accepting *additional* items from this work queue.

The *timeout* argument represents the amount of time in seconds that the method waits before stopping work items that are in progress. After the timeout period, the method returns the *completed* value, which indicates whether the work items that were in progress when you called the `Pause()` method were completed. Consequently, you can pass in a *timeout* value of `0` to know immediately whether the worker jobs completed all the work items in the work queue.

<a id="GWORK_resume"></a>

### 6.2 Resuming Work

```
method Resume() as %Status
```

Resumes work in this work queue, if it had previously been paused using the `Pause()` method. Specifically, this method enables the work queue processes to accept and start any additional items in the work queue.

<a id="GWORK_detach_attach"></a>

## 7 Detaching and Attaching a Work Queue

Typically, when using the [Work Queue Manager](#GWORK_intro), you initialize a set of [worker jobs](#GWORK_jobs), queue work items, and then wait for the worker jobs to complete the work items. However, you may encounter situations where worker jobs are taking longer than expected to complete work items or you cannot dedicate a single process to waiting. Consequently, the Work Queue Manager enables you to detach a work queue from a process and subsequently attach the work queue to the same process or to a different process.

For example, suppose that `queue` references a work queue that you initialized. Also suppose that you added several work items to the work queue. Before calling the `Wait()` or `Sync()` to determine the status of the work being processed, you could employ the following methods.

<a id="GWORK_detach"></a>

### 7.1 Detaching a Work Queue

```
method Detach(ByRef token As %String, timeout As %Integer=86400) as Status
```

Detaches the work queue object from the object reference that you created when you initialized the work queue. The `Detach()` method enables any work in progress to continue and preserves the current state of the work queue.

The *token* argument represents a secure token that you can use to subsequently attach the work queue to another process. The *timeout* argument is optional and indicates the amount of time in seconds that the system retains the detached work queue object. After the timeout period has elapsed, the system removes any worker jobs and information associated with the work queue. The default value of *timeout* is one day.

After you call the `Detach()` method, most calls on the detached object reference return errors.

<a id="GWORK_attach"></a>

### 7.2 Attaching a Work Queue

```
method Attach(token, ByRef sc As %Status) as WorkMgr
```

Attaches a new object reference to a previously detached work queue object if the work queue object is still in memory. The `Attach()` method returns a new instance of the Work Queue Manager associated with the work queue. You can subsequently call methods on the work queue. For example, you can call the `Wait()` method with a *timeout* value of `0` to determine whether the queue had completed any work items before being detached.

The *token* argument represents the secure token returned by the `Detach()` method that you previously called on the work queue.

<a id="GWORK_detach_attach_example"></a>

### 7.3 Example

For example, you could detach and then attach a work queue as follows:

```objectscript
Set sc=queue.Detach(.token,60)
If $$$ISERR(sc) {
       Return sc
    }
Set queue=$system.WorkMgr.Attach(token,.sc)
If $$$ISERR(sc) {
       Return sc
    }
```

<a id="GWORK_halt"></a>

## 8 Stopping a Work Queue and Removing Work Items

When using the [Work Queue Manager](#GWORK_intro), you can stop a work queue, interrupting any work items in progress and removing any queued work items. To do so, call the `Clear()` method of the work queue.

```
method Clear(timeout As %Integer = 5) as %Status
```

This method waits for the [worker jobs](#GWORK_jobs) to finish their current tasks (allowing up to *timeout* seconds for this) and then kills the jobs. The system removes and then recreates the work queue, without any work items attached. Afterword, the system returns immediately from `Wait()` or `Sync()`.

<a id="GWORK_setup_teardown"></a>

## 9 Specifying Setup and Teardown Processing

For the [Work Queue Manager](#GWORK_intro), each work queue typically has multiple [worker jobs](#GWORK_jobs). If there are more work items than worker jobs, then a worker job will perform multiple work items, one at a time. It is useful to identify any setup steps needed before these work items start, and invoke all such logic before adding the work items to the queue.

The `%SYSTEM.WorkMgr` class provides methods, `Setup()` and `TearDown()`, that you can use to define the setup activity and the cleanup activity for the worker jobs. For example, use `Setup()` to set public variables for use within the worker job, and use `TearDown()` to kill those variables. You can also use `Setup()` to take out locks and to set process-private globals, and you would use `TearDown()` to release those locks and remove those globals.

In either case, you must call `Setup()`, `TearDown()`, or both before calling `Queue()` or `QueueCallback()`. The `Setup()` and `TearDown()` methods save information in internal globals used only by the Work Queue Manager. When any worker job starts its first work item from this queue, that worker job first checks the work manager queue globals to see if there is any setup logic. If so, the worker job executes that logic and then starts the work item. The worker job does not execute the setup logic again. Similarly, after any worker job finishes its last work item from the queue, that worker job checks to see if there is any teardown logic. If so, the worker job executes that logic.

<a id="GWORK_setupcode"></a>

### 9.1 Setup

```
method Setup(work As %String, args... As %String) as %Status
```

Specifies the code for a worker process to call before processing its first item from the queue. If you use this method, you must call it before calling the `Queue()` or **QueueCallback** method. `Setup()` accepts the following arguments:

**work**

The setup code to execute. The supported syntax for this argument is the same as the supported syntax for the *work* argument of the `Queue()` method, which is described in a [previous section](#GWORK_basic_methods).

**args**

A comma-separated list of arguments for this code. To pass a multidimensional array as an argument, you can precede that argument with a period so that it is passed by reference.

You should keep the size of the data passed in these arguments relatively small. To provide a large amount of information, you can use a global instead of passing arguments.

<a id="GWORK_teardowncode"></a>

### 9.2 Teardown

```
method TearDown(work As %String, args... As %String) as %Status
```

Specifies the code for a worker process to call to restore the process to its previous state, after processing its last item from a queue. If you use this method, you must call it before calling the `Queue()` or **QueueCallback** method.

`TearDown()` accepts the same arguments as the `Setup()` method. However, the *work* argument specifies the teardown code to execute.

<a id="GWORK_jobs"></a>

## 10 About Worker Jobs

This page provides more information on *worker jobs*, the processes that complete units of work for the [Work Queue Manager](#GWORK_intro). You can view, manage, and monitor worker jobs like other processes by using the `%SYSTEM.Process` class. If you need to need to know whether a given process is a worker job, you can call `$system.WorkMgr.IsWorkerJob()` from within the process; that is, you can call the `IsWorkerJob()` method of the `%SYSTEM.WorkMgr` class.

The Work Queue Manager directs worker jobs using the controller process, which is a dedicated process that performs the several operations:

- Starts up worker jobs
- Manages the number of worker jobs
- Detects and report on halted worker jobs
- Records workload metrics
- Detects inactive work queues
- Deletes work queues

A worker job can be in any of the following states:

- Waiting to attach to a work queue.
- Waiting for units of work. A worker job can remain in this state for up to the category’s [`Timeout`](#GWORK_categories_props) period before it is removed.
- Active. A worker job is active only when it is making forward process while executing a unit of work.
- Blocked by a lock or event while processing a unit of work. A worker job that is blocked is not active. If a worker becomes blocked and there is additional work in the work queue, the Work Queue Manager may activate a retired worker or start up a new worker. When a worker job is no longer blocked, the number of active workers may exceed the maximum number of active workers specified for the work queue. If this occurs, the controller process retires the next worker that completes a unit of work. Consequently, there may be short periods of time when the active number of worker jobs exceeds the maximum number of worker jobs specified for a given work queue.
- Retired. A retired worker job is available to be activated rapidly. A retired worker job that is not reactivated within the category’s [`Timeout`](#GWORK_categories_props) period is removed.

Unused worker jobs remain available for use by other work queues in the same category for a period of time controlled by the category’s [`Timeout`](#GWORK_categories_props) property. After the timeout period expires, the worker is removed.

If a worker job is actively processing a work item for a queue that has been deleted or cleared, the system waits a very short period of time before issuing an `EXTERNAL INTERRUPT` error. If the worker job continues processing after the error, the system waits for the number of seconds specified in the `DeleteTimeout` property before forcibly terminating the worker and starting up a new worker to process the unit of work.

The superserver starts the worker jobs, which means that they run under the name of the operating system user used by the superserver process. This username may be different from the currently logged-in operating system user.
