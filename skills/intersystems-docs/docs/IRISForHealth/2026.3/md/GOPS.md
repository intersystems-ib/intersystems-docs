---
id: GOPS
title: Monitoring and Operations Guide
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 76
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GOPS.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=GOPS"
generated_by: pdf2md.py 1.0.0
---

# Monitoring and Operations Guide

## Contents

- [1 Defining a Monitoring and Operations Plan](#1-defining-a-monitoring-and-operations-plan)
- [2 Tasks by Category](#2-tasks-by-category)
  - [2.1 Disk and File System](#GOPS_category_disk)
  - [2.2 CPU and Memory Utilization](#GOPS_category_cpu)
  - [2.3 Network](#GOPS_category_network)
  - [2.4 Web Servers](#GOPS_category_server)
  - [2.5 InterSystems IRIS Instances](#GOPS_category_healthshare)
    - [2.5.1 Productions](#GOPS_category_healthshare_production)
    - [2.5.2 Configuration](#GOPS_category_healthshare_iris)
    - [2.5.3 Other](#GOPS_category_healthshare_other)
  - [2.6 See Also](#GOPS_category_seealso)
- [3 Tasks by Frequency of Performance](#3-tasks-by-frequency-of-performance)
  - [3.1 Constantly](#GOPS_frequency_constant)
  - [3.2 Hourly](#GOPS_frequency_hour)
  - [3.3 Daily](#GOPS_frequency_daily)
  - [3.4 Monthly](#GOPS_frequency_monthly)
  - [3.5 Biannually](#GOPS_frequency_biannually)
  - [3.6 Annually](#GOPS_frequency_annually)
  - [3.7 Variable](#GOPS_frequency_variable)
  - [3.8 See Also](#GOPS_frequency_seealso)
- [4 Tasks by Role](#4-tasks-by-role)
  - [4.1 OS Administrator](#GOPS_role_os)
  - [4.2 SAN Administrator](#GOPS_role_san)
  - [4.3 Network Administrator](#GOPS_role_network)
  - [4.4 IRIS Administrator](#GOPS_role_hs)
  - [4.5 Interface Administrator](#GOPS_role_interface)
  - [4.6 Database Administrator](#GOPS_role_database)
  - [4.7 See Also](#GOPS_role_seealso)
- [5 Troubleshooting Assistance](#5-troubleshooting-assistance)
  - [5.1 General Troubleshooting](#GOPS_troubleshoot_general)
  - [5.2 Troubleshooting Licensing](#GOPS_troubleshoot_license)
  - [5.3 Troubleshooting Mirroring](#GOPS_troubleshoot_mirror)
  - [5.4 Contact the WRC](#GOPS_troubleshoot_wrc)
- [Monitoring and Operations Task Reference](#monitoring-and-operations-task-reference)
  - [Check messages.log](#GOPS_messages)
  - [Check Ping](#GOPS_ping)
  - [Check Production Event Log](#GOPS_event_log)
  - [Check SSH](#GOPS_ssh)
  - [Check System File Permissions](#GOPS_filecheck)
  - [Create System Performance Report](#GOPS_system_performance)
  - [Determine if Auditing Namespace Needs More Audit Databases](#GOPS_audit)
  - [Ensure Tasks are Running Correctly](#GOPS_task_manager)
  - [Evaluate Global Buffer Size](#GOPS_global_buff)
  - [Evaluate Lock Table Size](#GOPS_locktable)
  - [Evaluate Maximum Memory per Process Size](#GOPS_bbsiz)
  - [Evaluate Routine Buffer Size](#GOPS_routine_buff)
  - [Evaluate Size of Shared Memory Heap](#GOPS_gmheap)
  - [Monitor Certificate Expiration Dates](#GOPS_certificates)
  - [Monitor CPU Utilization](#GOPS_cpu)
  - [Monitor Disk Fill Rate](#GOPS_disk_fill)
  - [Monitor Disk Space](#GOPS_disk_space)
  - [Monitor DNS Infrastructure](#GOPS_dns_lookup)
  - [Monitor Email](#GOPS_email)
  - [Monitor Endpoints](#GOPS_endpoints)
  - [Monitor Externally Mounted File Systems](#GOPS_mounts)
  - [Monitor for File System Errors](#GOPS_filesystem)
  - [Monitor for Errors Using the Health Monitor and Log Monitor](#GOPS_iris_errors)
  - [Monitor for Memory Swapping](#GOPS_mem_swap)
  - [Monitor for Mirror Differences](#GOPS_mirror_diff)
  - [Monitor for Network Packet DGOPS or Retransmissions](#GOPS_packet_drop)
  - [Monitor InterSystems IRIS License Status](#GOPS_license)
  - [Monitor InterSystems IRIS Productions](#GOPS_productions)
  - [Monitor InterSystems IRIS Queues](#GOPS_queue)
  - [Monitor Journal Purging](#GOPS_purge_journal)
  - [Monitor Journal Space](#GOPS_journal)
  - [Monitor License Usage](#GOPS_license_usage)
  - [Monitor Memory Utilization](#GOPS_mem)
  - [Monitor Mirror Health](#GOPS_mirror)
  - [Monitor Size of IRIS.DAT](#GOPS_db_size)
  - [Monitor System Clock Time](#GOPS_ntp_offset)
  - [Monitor Total Processes](#GOPS_process)
  - [Monitor Uptime](#GOPS_uptime)
  - [Monitor Web Servers](#GOPS_web_servers)
  - [Monitor Web Services](#GOPS_web_service)
  - [Review Application Error Log](#GOPS_application_error_log)
  - [Review Web Gateway Error Log](#GOPS_webgateway_error_log)
  - [Review Web Server Error Log](#GOPS_webserver_error_log)
  - [Run Database Backups](#GOPS_db_backup)
  - [Run DataCheck for Mirrored Systems](#GOPS_datacheck)
  - [Run Diagnostic Report](#GOPS_diagnosticreport)
  - [Run Integrity Checks](#GOPS_integrity_check)
  - [Run IRISHung](#GOPS_IRIShung)
  - [Run the Tune Table Utility on the ATNA Audit Database Tables](#GOPS_atna_tune)
  - [Verify Integrity of Database Backups](#GOPS_verify_integrity)

<a id="GOPS_intro"></a>

## 1 Defining a Monitoring and Operations Plan

Performing the relevant monitoring and operations tasks will help keep your systems running smoothly and without interruption.

This set of topics describes recommended day-to-day operations and monitoring tasks that InterSystems IRIS administrators can perform when administering InterSystems IRIS systems. You should review these tasks and include them in your own monitoring and operations plan, with appropriate role assignments and frequency, based on your systems and the needs of your organization. Depending on the needs of your organization and systems, you may need to perform other tasks not mentioned here.

To help you define your own monitoring and operations plan, these topics list the tasks by [category](#GOPS_category), [frequency of task performance](#GOPS_frequency), and [role of the task performer](#GOPS_role). You can find descriptions of the tasks and instructions for performing them in the [task reference](#GOPS_tasks).

Many of these tasks can be automated via tools that are natively available to InterSystems IRIS systems, such as the Health Monitor and the Log Monitor. In many cases, you may be able to use third-party system and infrastructure monitoring solutions to automate these tasks. Many UNIX® System Administrators use Nagios, which offers plug-ins to extend its functionality.

<a id="GOPS_category"></a>

## 2 Tasks by Category

This topic organizes the day-to-day [operations and monitoring tasks](#GOPS_tasks) by category.

<a id="GOPS_category_disk"></a>

### 2.1 Disk and File System

Performing operations and monitoring tasks related to your disks and file systems is a critical part of ensuring the integrity, consistency, and reliability of your data. For example, failure to monitor disk space can lead to a stopped system, which will halt your applications.

The following tasks fall under this category:

- [Monitor disk fill rate](#GOPS_disk_fill)
- [Monitor disk space](#GOPS_disk_space)
- [Monitor for file system errors](#GOPS_filesystem)
- [Monitor journal space](#GOPS_journal)
- [Monitor size of `IRIS.DAT`](#GOPS_db_size)
- [Run database backups](#GOPS_db_backup)
- [Run DataCheck for mirrored systems](#GOPS_datacheck)
- [Run integrity checks](#GOPS_integrity_check)
- [Verify integrity of database backups](#GOPS_verify_integrity)

<a id="GOPS_category_cpu"></a>

### 2.2 CPU and Memory Utilization

You should monitor various aspects of your CPU and memory utilization. For example, you should monitor the average CPU and memory load on your system so that you can issue alerts when CPU and memory usage pass certain thresholds. Failure to monitor CPU and memory usage can lead to slow or stopped systems.

The following tasks fall under this category:

- [Monitor CPU utilization](#GOPS_cpu)
- [Monitor for memory swapping](#GOPS_mem_swap)
- [Monitor memory utilization](#GOPS_mem)
- [Monitor total processes](#GOPS_process)

<a id="GOPS_category_network"></a>

### 2.3 Network

You should perform various monitoring and day-to-day operations tasks that are related to your system’s network.

The following tasks fall under this category:

- [Monitor DNS infrastructure](#GOPS_dns_lookup)
- [Monitor externally mounted file systems](#GOPS_mounts)
- [Monitor for network packet dGOPS or retransmissions](#GOPS_packet_drop)
- [Monitor system clock time](#GOPS_ntp_offset)

<a id="GOPS_category_server"></a>

### 2.4 Web Servers

You should perform various monitoring and day-to-day operations tasks that are related to your web servers.

The following tasks fall under this category:

- [Check ping](#GOPS_ping)
- [Check SSH](#GOPS_ssh)
- [Monitor uptime](#GOPS_uptime)
- [Monitor web servers](#GOPS_web_servers)
- [Review web server error log](#GOPS_webserver_error_log)

<a id="GOPS_category_healthshare"></a>

### 2.5 InterSystems IRIS Instances

You should perform various monitoring and day-to-day operations tasks that are related to your InterSystems IRIS instances. The tasks are divided into the following categories:

- [Production-related tasks](#GOPS_category_healthshare_production)
- [Configuration-related tasks](#GOPS_category_healthshare_iris)
- [Other tasks](#GOPS_category_healthshare_other)

<a id="GOPS_category_healthshare_production"></a>

#### 2.5.1 Productions

The following tasks are related to your InterSystems IRIS productions:

- [Check Production Event Log](#GOPS_event_log)
- [Monitor InterSystems IRIS productions](#GOPS_productions)
- [Monitor InterSystems IRIS queues](#GOPS_queue)

<a id="GOPS_category_healthshare_iris"></a>

#### 2.5.2 Configuration

The following tasks are related to your InterSystems IRIS configurations:

- [Check messages.log](#GOPS_messages)
- [Ensure tasks are running correctly](#GOPS_task_manager)
- [Evaluate global buffer size](#GOPS_global_buff)
- [Evaluate lock table size](#GOPS_locktable)
- [Evaluate maximum memory per process size](#GOPS_bbsiz)
- [Evaluate routine buffer size](#GOPS_routine_buff)
- [Evaluate size of shared memory heap](#GOPS_gmheap)
- [Monitor certificate expiration dates](#GOPS_certificates)
- [Monitor for errors using Health Monitor and Log Monitor](#GOPS_iris_errors)
- [Monitor for mirror differences](#GOPS_mirror_diff)
- [Monitor InterSystems IRIS license status](#GOPS_license)
- [Monitor journal purging](#GOPS_purge_journal)
- [Monitor license usage](#GOPS_license_usage)
- [Monitor mirror health](#GOPS_mirror)
- [Review Web Gateway error log](#GOPS_webgateway_error_log)

<a id="GOPS_category_healthshare_other"></a>

#### 2.5.3 Other

- [Check system file permissions](#GOPS_filecheck)
- [Create system performance report](#GOPS_system_performance)
- [Determine if auditing namespace needs more audit databases](#GOPS_audit)
- [Monitor email](#GOPS_email)
- [Monitor endpoints](#GOPS_endpoints)
- [Monitor web services](#GOPS_web_service)
- [Run the Tune Table utility on the ATNA audit database tables](#GOPS_atna_tune)

<a id="GOPS_category_seealso"></a>

### 2.6 See Also

- [Defining a Monitoring and Operations Plan](#GOPS_intro)
- [Monitoring and Operations Task Reference](#GOPS_tasks)

<a id="GOPS_frequency"></a>

## 3 Tasks by Frequency of Performance

This topic organizes the day-to-day [operations and monitoring tasks](#GOPS_tasks) by frequency of performance.

<a id="GOPS_frequency_constant"></a>

### 3.1 Constantly

<a id="GOPS_frequency_constant_table"></a>

The following table lists tasks that either require constant monitoring or should be performed more than once every five minutes:

**Table 3–1: Constantly**

| Task | Notes |
| --- | --- |
| Check ping |  |
| Check SSH |  |
| Monitor CPU utilization | Alert on high CPU utilization. |
| Monitor for errors using Health Monitor<br>and Log Monitor |  |
| Monitor for memory swapping |  |
| Monitor for mirror differences | Each time you make manual changes on a mirror member, you<br>should decide if you need to make the same changes on the other<br>mirror members. |
| Monitor for network packet dGOPS or<br>retransmissions | Alert when excessive rates of network packet dGOPS or<br>retransmissions occur. |
| Monitor InterSystems IRIS queues | Alert when memory swapping occurs. |
| Monitor memory utilization | Alert on high memory utilization. |
| Review Web Gateway error log | Alert on errors. |
| Review web server error logs | Alert on errors. |

<a id="GOPS_frequency_hour"></a>

### 3.2 Hourly

The following table lists tasks that should be performed hourly:

<a id="GOPS_frequency_hourly_table"></a>

**Table 3–2: Hourly**

| Task | Notes |
| --- | --- |
| Monitor any externally mounted file<br>systems |  |
| Monitor disk fill rate | Alert on sudden increase in disk fill rate. |
| Monitor DNS infrastructure |  |
| Monitor endpoints |  |
| Monitor InterSystems IRIS productions |  |
| Monitor journal space | Running out of space might cause an instance to become<br>unavailable. |
| Monitor license usage |  |
| Monitor system clock time |  |
| Monitor total processes | Alert on sudden increase in total processes. |
| Monitor web servers |  |
| Monitor web services |  |

<a id="GOPS_frequency_daily"></a>

### 3.3 Daily

<a id="GOPS_frequency_daily_table"></a>

The following table lists tasks that should be performed daily:

**Table 3–3: Daily**

| Task | Notes |
| --- | --- |
| Check messages.log |  |
| Check Production Event Log |  |
| Ensure tasks are running correctly |  |
| Monitor certificate expiration dates |  |
| Monitor disk space |  |
| Monitor email |  |
| Monitor for file system errors |  |
| Monitor InterSystems IRIS license<br>status |  |
| Monitor journal purging |  |
| Monitor mirror health |  |
| Monitor size of IRIS.DAT |  |
| Monitor uptime |  |
| Create system performance report |  |

<a id="GOPS_frequency_monthly"></a>

### 3.4 Monthly

<a id="GOPS_frequency_monthly_table"></a>

The following table lists tasks that should be performed monthly:

**Table 3–4: Monthly**

| Task | Notes |
| --- | --- |
| Determine if auditing namespace<br>needs more audit databases |  |
| Run DataCheck for mirrored systems |  |

<a id="GOPS_frequency_biannually"></a>

### 3.5 Biannually

<a id="GOPS_frequency_biannually_table"></a>

The following table lists tasks that should be performed biannually:

**Table 3–5: Biannually**

| Task | Notes |
| --- | --- |
| Evaluate global buffer size |  |
| Evaluate routine buffer size |  |

<a id="GOPS_frequency_annually"></a><a id="GOPS_frequency_annually_table"></a>

### 3.6 Annually

The following table lists tasks that should be performed annually:

**Table 3–6: Annually**

| Task | Notes |
| --- | --- |
| Evaluate lock table size |  |
| Evaluate maximum memory per<br>process size |  |
| Evaluate size of shared memory heap |  |

<a id="GOPS_frequency_variable"></a>

### 3.7 Variable

The following table lists tasks that should be performed as needed. Review them to determine appropriate timing based on your systems and the needs of your organization.

<a id="GOPS_frequency_variable_table"></a>

**Table 3–7:Variable**

| Task | Notes |
| --- | --- |
| Run database backups |  |
| Run integrity check |  |
| Verify integrity of database backups |  |
| Run the Tune Table utility on the<br>ATNA audit database tables | If you make a change to your system’s data ingestion, for example<br>adding IHE documents or DICOM data, run tune table after one<br>month of collecting the new data. |
| Check system file permissions |  |

<a id="GOPS_frequency_seealso"></a>

### 3.8 See Also

- [Defining a Monitoring and Operations Plan](#GOPS_intro)
- [Monitoring and Operations Task Reference](#GOPS_tasks)

<a id="GOPS_role"></a>

## 4 Tasks by Role

This topic organizes the day-to-day [operations and monitoring tasks](#GOPS_tasks) by the role of the administrator who is performing them. Note that these roles are examples and may not exactly match roles in your organization.

<a id="GOPS_role_os"></a>

### 4.1 OS Administrator

An operating system (OS) administrator should perform the following tasks:

- [Monitor email](#GOPS_email)
- [Monitor web servers](#GOPS_web_servers)
- [Review web server error logs](#GOPS_webserver_error_log)

<a id="GOPS_role_san"></a>

### 4.2 SAN Administrator

A storage area network (SAN) administrator should perform the following tasks:

- [Monitor CPU utilization](#GOPS_cpu)
- [Monitor disk fill rate](#GOPS_disk_fill)
- [Monitor disk space](#GOPS_disk_space)
- [Monitor for file system errors](#GOPS_filesystem)
- [Monitor for memory swapping](#GOPS_mem_swap)
- [Monitor memory utilization](#GOPS_mem)

<a id="GOPS_role_network"></a>

### 4.3 Network Administrator

A network administrator should perform the following tasks:

- [Check ping](#GOPS_ping)
- [Check SSH](#GOPS_ssh)
- [Monitor DNS infrastructure](#GOPS_dns_lookup)
- [Monitor endpoints](#GOPS_endpoints)
- [Monitor externally mounted file systems](#GOPS_mounts)
- [Monitor for network packet dGOPS or retransmissions](#GOPS_packet_drop)
- [Monitor system clock time](#GOPS_ntp_offset)
- [Monitor total processes](#GOPS_process)
- [Monitor uptime](#GOPS_uptime)

<a id="GOPS_role_hs"></a>

### 4.4 IRIS Administrator

An InterSystems IRIS administrator should perform the following tasks:

- [Check `messages.log`](#GOPS_messages)
- [Check system file permissions](#GOPS_filecheck)
- [Create System Performance report](#GOPS_system_performance)
- [Determine if auditing namespace needs more audit databases](#GOPS_audit)
- [Ensure tasks are running correctly](#GOPS_task_manager)
- [Evaluate global buffer size](#GOPS_global_buff)
- [Evaluate lock table size](#GOPS_locktable)
- [Evaluate maximum memory per process size](#GOPS_bbsiz)
- [Evaluate routine buffer size](#GOPS_routine_buff)
- [Evaluate size of shared memory heap](#GOPS_gmheap)
- [Monitor certificate expiration dates](#GOPS_certificates)
- [Monitor for errors using Health Monitor and Log Monitor](#GOPS_iris_errors)
- [Monitor for mirror differences](#GOPS_mirror_diff)
- [Monitor InterSystems IRIS license status](#GOPS_license)
- [Monitor journal purging](#GOPS_purge_journal)
- [Monitor license usage](#GOPS_license_usage)
- [Monitor mirror health](#GOPS_mirror)
- [Monitor web services](#GOPS_web_service)
- [Review Web Gateway error log](#GOPS_webgateway_error_log)
- [Run the Tune Table utility on the ATNA audit database tables](#GOPS_atna_tune)

<a id="GOPS_role_interface"></a>

### 4.5 Interface Administrator

An interface administrator should perform the following tasks:

- [Check Production Event Log](#GOPS_event_log)
- [Monitor InterSystems IRIS productions](#GOPS_productions)
- [Monitor InterSystems IRIS queues](#GOPS_queue)

<a id="GOPS_role_database"></a>

### 4.6 Database Administrator

A database administrator should perform the following tasks:

- [Monitor journal space](#GOPS_journal)
- [Monitor size of `IRIS.DAT`](#GOPS_db_size)
- [Run database backups](#GOPS_db_backup)
- [Run DataCheck for mirrored systems](#GOPS_datacheck)
- [Run integrity checks](#GOPS_integrity_check)
- [Verify integrity of database backups](#GOPS_verify_integrity)

<a id="GOPS_role_seealso"></a>

### 4.7 See Also

- [Defining a Monitoring and Operations Plan](#GOPS_intro)
- [Monitoring and Operations Task Reference](#GOPS_tasks)

<a id="GOPS_troubleshoot"></a>

## 5 Troubleshooting Assistance

This topic provides tasks and actions that may be useful when trying to troubleshooting an issue.

> [!IMPORTANT]
> If your problem requires urgent attention, [call the WRC](https://www.intersystems.com/support-learning/support/) for immediate help.

<a id="GOPS_troubleshoot_general"></a>

### 5.1 General Troubleshooting

This section contains advice and steps to follow in any troubleshooting scenario.

**Pinpoint where and when the issue originated.**

- What do you observe when the problem happens? Is there an error message? What specifically goes wrong?
- What time did the issue start?
- Does the problem appear at a certain time of day or day of the week?
- Where did the problem first appear? If your system has multiple instances, on which one did the problem start?
- Has anything changed on the system recently that may have caused the issue?

**Review the logs for warnings, errors, and alerts.**

The following logs may contain useful information about the issue. Look for warnings, errors, or alerts around the time that the issue began.

- [Check messages.log](#GOPS_messages).
- [Check Production Event Log](#GOPS_event_log).
- [Review Application Error Log](#GOPS_application_error_log).
- Check the audit log. In particular, look for <PROTECT> errors. See [Auditing Guide](AAUDIT.md).
- [Review Web Gateway Error Log](#GOPS_webgateway_error_log).
- [Review Web Server Error Log](#GOPS_webserver_error_log).

<a id="GOPS_troubleshoot_license"></a>

### 5.2 Troubleshooting Licensing

**Ensure the InterSystems IRIS license is valid and current.**

- [Monitor License Usage](#GOPS_license_usage).
- [Monitor License Status](#GOPS_license).

<a id="GOPS_troubleshoot_mirror"></a>

### 5.3 Troubleshooting Mirroring

**Check the Mirror Monitor and Mirror Status Monitor.**

- Is journaling caught up?
- [Monitor Mirror Health](#GOPS_mirror).
- [Monitor for Mirror Differences](#GOPS_mirror_diff).

**Ensure the InterSystems IRIS license is valid and current.**

- [Monitor License Usage](#GOPS_license_usage).
- [Monitor License Status](#GOPS_license).

<a id="GOPS_troubleshoot_wrc"></a>

### 5.4 Contact the WRC

The [InterSystems Worldwide Response Center (WRC)](https://www.intersystems.com/support-learning/support/) is available to help diagnose and resolve any issues that may arise. Whatever information you have can help the WRC quickly identify what is causing the issue. This section describes steps you can perform to provide the WRC with as much information as possible.

> [!NOTE]
> If your problem requires urgent attention, the fastest way to receive help is by [calling the WRC](https://www.intersystems.com/support-learning/support/).

**Summarize the issue.**

- Can the issue be reproduced? Does it occur consistently?
- Has anything changed on the system recently that may have caused the issue?

**Record the version information for InterSystems IRIS and its operating system.**

- The [$ZVERSION](RCOS.md#RCOS_vzversion) variable contains this useful information.

**Run monitoring utilities.**

- [Run Diagnostic Report in Management Portal](#GOPS_diagnosticreport).
- If the system is in a hung state, [run IRISHung](#GOPS_IRIShung).
- If this is a performance problem, [create System Performance Report using ^SystemPerformance](#GOPS_system_performance).

**Get in touch with the WRC**

- Go to the [InterSystems Worldwide Response Center (WRC)](https://www.intersystems.com/support-learning/support/) site for assistance.
- Inform the WRC about the urgency of your issue, how soon you need it to be resolved, and how to best communicate with you.

<a id="GOPS_tasks"></a>

## Monitoring and Operations Task Reference

This reference section provides instructions for each monitoring and operations task.

<a id="GOPS_messages"></a>

### Check messages.log

Check the `messages.log` file and configure email alerts.

**Description**

Manually check the `messages.log` file for error or warning messages. Alternatively, you can configure your instance to send alerts to an administrator via the Log Monitor. If you do not configure automatic alerts, you should manually check `messages.log` at least once per day.

**Instructions**

You can access the `messages.log` file either via your file system (`<install-dir>/mgr/messages.log`) or via the Management Portal (**System Operation** > **System Logs** > **Messages Log**).

<a id="GOPS_ping"></a>

### Check Ping

Check web server response to ping.

**Instructions**

Use an automation tool of your choice to periodically ping your web servers and confirm that they are responding correctly.

<a id="GOPS_event_log"></a>

### Check Production Event Log

Check the Production Event Log for errors and warnings.

**Description**

Periodically check the Production Event Log for errors and warnings. You can also configure the Event Log to send alerts when errors or warnings occur.

**Instructions**

For more information on the Production Event Log, see Viewing the Event Log.

<a id="GOPS_ssh"></a>

### Check SSH

Check ability to connect to web server via Secure Shell (SSH).

**Instructions**

Use an automation tool of your choice to periodically confirm that you can connect to your web servers via SSH.

<a id="GOPS_filecheck"></a>

### Check System File Permissions

Check whether InterSystems IRIS system files conform to necessary permission settings.

**Description**

Check whether InterSystems IRIS system files conform to necessary permission settings, to ensure that the instance does not encounter problems starting or running due to incorrect permissions, owners, or groups.

> [!NOTE]
> The `filecheck` utility is not available on Windows.

This utility first checks directories and files created at installation against `/mgr/filecheck.isc`, which contains a snapshot of the files captured at the end of installation. The user can edit this file if necessary. Then it checks databases, journals, and WIJ files.

By default, `filecheck` checks for the following:

- `rw` for databases and streams.
- `rwx` for database and stream directories.
- `rw` for journals and WIJ files.
- `rwx` for journal and WIJ directories.

Discrepancies are logged in `filecheck.log`, with one error per line. If no errors are found, this file will be empty.

**Instructions**

**Accessing the Utility**

You can access the `filecheck` utility in the following ways:

- Directly: `> iris filecheck <instance> [format]`
- As a parameter during startup: `> iris start <instance> filecheck`

**Recreating /mgr/filecheck.isc**

If `/mgr/filecheck.isc` is deleted or otherwise corrupted, it can be recreated using the **iris filecheck <instance> update** command. Note that the update could include temporary files created after installation, which could cause errors if they are deleted. The **update** command should therefore only be used if necessary, and may require manual edits to `/mgr/filecheck.isc`.

**Overriding Default Permission Checks**

To override default permission checks, create entries in `/mgr/filecheck_perm.isc` (This file does not exist initially and must be created if needed). The system defaults as entries in `/mgr/filecheck_perm.isc` would look like this:

`****rw-*** * irisusr DatabaseFile` `****rwx*** * irisusr DatabaseDirectory` `****rw-*** * irisusr JournalFile` `****rwx*** * irisusr JournalDirectory`

The use of asterisks in the strings for permissions and owners (and potentially groups) instructs `filecheck` to allow any values for those positions. Only the positions with explicit values (the group permissions in the examples) are checked.

**Logging Errors in Machine-Readable Format**

By default, errors are logged in text format. Users can use the optional `format` parameter to log errors in the following machine-readable CSV format:

`<ErrorType>,<FileType>,<MismatchType>,<ExpectedString>,<CurrentString>,<FileName>`

`ErrorType`

`Mismatch`

<a id="GENSYM__1"></a>

**Table A–1:**

`MismatchType` Permitted values are `Permission`, `Owner`,

or `Group`.

`ExpectedString` The permission, owner, or group string that

is required.

`CurrentString` The actual current permission, owner, or

group string.

`Missing`

The file is missing.

`Error n`

`n` is an error number.

<a id="GENSYM__2"></a>

`FileType`

**Table A–2:**

`t` Top directory (from `filecheck.isc`)

`i` Installation directory (from `filecheck.isc`)

`d` Database file or directory

`s` Stream file or directory

`j` Journal file or directory

`w` WIJ file or directory

**FileName**

The complete file name or directory path.

For example, a machine-readable entry might look like this:

`Mismatch,i,Permission,-r--r--r-x,-r--r--r--,/usr/local/etc/irissys/CSP_options`

<a id="GOPS_system_performance"></a>

### Create System Performance Report

Create system performance reports.

**Description**

Periodically create system performance reports, which you can examine or archive. An archive of daily system performance reports can also help the InterSystems Worldwide Response Center (WRC) diagnose problems in your system.

**Instructions**

You should use the `^SystemPerformance` utility to create performance reports. For more information, see [Monitoring Performance Using ^SystemPerformance](GCM.md#GCM_systemperf).

<a id="GOPS_audit"></a>

### Determine if Auditing Namespace Needs More Audit Databases

Determine if the auditing namespace needs more audit databases.

**Description**

Periodically determine if you should add more auditing databases to your audit namespace in response to large audit databases sizes. Having large audit databases can create a logistical challenge as creating database backups, running integrity checks, and other maintenance tasks may take a long time to complete.

**Instructions**

Contact the Worldwide Response Center (WRC) for more information about how you can use IRIS for Health tools to separate a large audit repository database into multiple, smaller databases.

<a id="GOPS_task_manager"></a>

### Ensure Tasks are Running Correctly

Ensure that your Task Manager tasks are running correctly.

**Description**

InterSystems IRIS systems contain scheduled tasks for a variety of activities, like updates to usage dashboard data and purges of outdated messages. Ensure that these tasks are running correctly and without errors. Ensure that your audit aggregation tasks are not suspended.

**Instructions**

For more information on the Task Manager, see [Using the Task Manager](GSA.md#GSA_manage_taskmgr).

<a id="GOPS_global_buff"></a>

### Evaluate Global Buffer Size

Evaluate your global buffer size (database cache).

**Description**

Periodically evaluate the size of your global buffers (database cache) and decide whether or not to increase their size based on the size and growth of your systems.

**Instructions**

Use the Management Portal to see and adjust the current configuration for the global buffers (database cache). For details, see [Allocating Memory to the Database and Routine Caches](GSA.md#GSA_config_system_startup_caches).

<a id="GOPS_locktable"></a>

### Evaluate Lock Table Size

Evaluate your lock table size.

**Description**

Periodically evaluate the size of your lock table and decide whether or not to increase its size based on the size and growth of your systems. The lock table size is controlled by the `locksiz` CPF parameter.

**Instructions**

For information on `locksiz`, see [locksiz](RACS.md#RACS_locksiz).

<a id="GOPS_bbsiz"></a>

### Evaluate Maximum Memory per Process Size

Evaluate the size of the maximum memory per process.

**Description**

Periodically evaluate the maximum memory per process of your instance and decide whether or not to increase its size based on the size and growth of your systems. The maximum memory per process is controlled by the `bbsiz` CPF parameter.

**Instructions**

For information on `bbsiz`, see [`bbsiz`](RACS.md#RACS_bbsiz). If you need further guidance, contact InterSystems support, who will put you in touch with the InterSystems Sizing and Performance group.

<a id="GOPS_routine_buff"></a>

### Evaluate Routine Buffer Size

Evaluate your routine buffer size.

**Description**

Periodically evaluate the size of your routine buffers and decide whether or not to increase their size based on the size and growth of your systems.

**Instructions**

Use the Management Portal to see and adjust the current configuration for the routine buffers. For details, see [Allocating Memory to the Database and Routine Caches](GSA.md#GSA_config_system_startup_caches).

<a id="GOPS_gmheap"></a>

### Evaluate Size of Shared Memory Heap

Evaluate the size of the shared memory heap (`gmheap`).

**Description**

Periodically evaluate the size of your shared memory heap and decide whether or not to increase its size based on the size and growth of your systems. The size of the shared memory heap is controlled by the `gmheap` CPF parameter.

**Instructions**

For information on `gmheap`, see [`gmheap`](RACS.md#RACS_gmheap).

<a id="GOPS_certificates"></a>

### Monitor Certificate Expiration Dates

Ensure that your certificates will not expire soon.

**Description**

Monitor when your certificates will expire. You should send alerts at certain thresholds prior to certificate expiration dates. For example, you might choose to send alerts 60 days prior to expiration and 30 days prior to expiration.

**Instructions**

You can use ObjectScript to determine whether certificates have expired, using the `X509GetField()` method of the `%SYSTEM.Encryption` class, as follows:

`set expDate = %SYSTEM.Encryption.X509GetField(certificateText,'ValidityNotAfter')`

By comparing the current date to the value of `expDate`, you can determine whether to send alerts.

If you prefer, you can use a third-party monitoring tool to automate this task.

<a id="GOPS_cpu"></a>

### Monitor CPU Utilization

Monitor the system for heavy CPU utilization.

**Description**

Monitor your system for heavy CPU utilization by comparing the current load on the system with the average load.

**Instructions**

Use either the InterSystems IRIS Health Monitor or a third-party monitoring tool to monitor your CPU utilization. For more information on the Health Monitor, see [Using the System Monitor](GCM.md#GCM_healthmon).

<a id="GOPS_disk_fill"></a>

### Monitor Disk Fill Rate

Monitor the disk fill rate of your file system.

**Description**

Monitor the amount of data that is being written per hour in your file system, as well as the amount of time remaining until your file system is full.

**Instructions**

Use any tool that can graph disk space over time and give the disk fill rate for a system. The InterSystems IRIS Systems Alerting and Monitoring Application (SAM) provides this functionality. For more information on SAM, see [System Alerting and Monitoring](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=ASAM).

<a id="GOPS_disk_space"></a>

### Monitor Disk Space

Monitor the available disk space in your file system.

**Description**

Monitor the percentage of free disk space available in your file system. Running out of disk space can lead to stopped applications, slow systems, and potential halts to the operation of your business.

**Instructions**

Use use a third-party monitoring tool to monitor the percentage of free disk space available in your file system. InterSystems IRIS instances also provide this information in the Management Portal (**System Operation** > **Databases** > **Free Space View** radio button) and via `^%FREECNT`.

<a id="GOPS_dns_lookup"></a>

### Monitor DNS Infrastructure

Monitor your DNS infrastructure.

**Description**

Monitor your DNS infrastructure as you see fit, for example by checking if the local DNS server is responding and returning what you expect within the expected time frame.

**Instructions**

Determine the best solution for your organization based on your systems and available tools.

<a id="GOPS_email"></a>

### Monitor Email

Monitor your system’s ability to send email.

**Description**

If you have a system that regularly sends emails, periodically confirm that the system can successfully send emails.

**Instructions**

Determine the best solution for your organization based on your systems and available tools.

<a id="GOPS_endpoints"></a>

### Monitor Endpoints

Optionally monitor your important endpoints.

**Description**

Optionally monitor your important endpoints to ensure that they are functioning correctly, for example by logging in to your instances and exercising those endpoints through automation software. However, if you decide to perform this type of monitoring for your important endpoints, you should ensure that you do so in a secure manner.

**Instructions**

You should use an automation tool of your choice to automate this task.

<a id="GOPS_mounts"></a>

### Monitor Externally Mounted File Systems

Monitor any externally mounted file systems.

**Description**

If you are using externally mounted file systems, monitor them as you see fit.

**Instructions**

Determine the best solution for your organization based on your systems and available tools.

<a id="GOPS_filesystem"></a>

### Monitor for File System Errors

Monitor for file system errors.

**Description**

Monitor for errors in your file system. File system errors can lead to database degradation and should be addressed as soon as possible. If file system errors occur where `IRIS.DAT` files are stored, InterSystems recommends that you perform an InterSystems IRIS database [integrity check](#GOPS_integrity_check).

**Instructions**

Use SAN or OS utilities of your choice.

<a id="GOPS_iris_errors"></a>

### Monitor for Errors Using the Health Monitor and Log Monitor

Monitor for errors and warnings using the Health Monitor and Log Monitor

**Description**

Ensure that you have properly configured the Health Monitor to write error and warning messages to `messages.log`. You should additionally ensure that you have properly configured the Log Monitor to send alerts to administrators based on the errors and warnings in `messages.log`.

Several other monitoring tasks that are described in this reference, such as monitoring CPU utilization and license status, can be performed with the Health Monitor and the Log Monitor. The Health Monitor will also report on many other types of errors, such as <STORE> errors and lock table full errors.

**Instructions**

More information on the Log Monitor can be found in [Log Monitor](GCM.md#GCM_monitor).

Use either the InterSystems IRIS Health Monitor or a third-party monitoring tool to monitor your CPU utilization. For more information on the InterSystems IRIS Health Monitor, see [Health Monitor](GCM.md#GCM_healthmon_healthmon).

<a id="GOPS_mem_swap"></a>

### Monitor for Memory Swapping

Monitor if memory swapping is occurring in your system.

**Description**

Monitor whether or not memory swapping is occurring in your system. If memory swapping occurs, an administrator should be notified.

**Instructions**

Use a third-party monitoring tool of your choice.

<a id="GOPS_mirror_diff"></a>

### Monitor for Mirror Differences

Monitor for differences between mirror instances.

**Description**

Monitor for differences in your mirror instances that are not mirrored across instances. For example, if you make a change to scheduled tasks on one instance, you should ensure that you make the same change on all other mirror members that are a part of the same mirror. For more information on differences that are not mirrored across instances, see [Mirror Configuration Guidelines](GHA.md#GHA_mirror_set_config_guidelines).

**Instructions**

Manually inspect changes to each instance and ensure that you make the same change on all other mirror members that are a part of the same mirror.

<a id="GOPS_packet_drop"></a>

### Monitor for Network Packet DGOPS or Retransmissions

Monitor if network packet dGOPS or retransmissions occur.

**Description**

Monitor whether or not packet dGOPS or retransmissions occur in your network. If excessive rates of packet dGOPS or retransmissions occur, an administrator should be notified.

**Instructions**

Use a third-party monitoring tool of your choice.

<a id="GOPS_license"></a>

### Monitor InterSystems IRIS License Status

Ensure that your InterSystems IRIS license will not expire soon.

**Description**

Monitor when your InterSystems IRIS license is going to expire. You should send alerts at certain thresholds prior to the expiration date of your license. For example, you might choose to send alerts 60 days prior to expiration and 30 days prior to expiration.

**Instructions**

Use the Health Monitor to monitor your InterSystems IRIS license status. For more information, see [Health Monitor](GCM.md#GCM_healthmon_healthmon).

<a id="GOPS_productions"></a>

### Monitor InterSystems IRIS Productions

Monitor your InterSystems IRIS productions.

**Description**

Monitor the state of your InterSystems IRIS productions. For example, you can monitor whether or not your productions are running, and whether or not they are in bad states.

**Instructions**

You should use the Production Monitor to monitor your productions. For more information, see Using the Production Monitor Page.

<a id="GOPS_queue"></a>

### Monitor InterSystems IRIS Queues

Monitor your InterSystems IRIS queues.

**Description**

Monitor your queues to ensure that excessive queueing is not occurring.

**Instructions**

You should use the Production Monitor to monitor your queues. For more information, see Monitoring Production Queues.

<a id="GOPS_purge_journal"></a>

### Monitor Journal Purging

Monitor if journals are purging normally.

**Instructions**

You should check `messages.log` for error or warning messages related to journal purging and check your journal file directories to ensure that the files are being purged correctly. You can perform these tasks manually or create automation to do so.

<a id="GOPS_journal"></a>

### Monitor Journal Space

Monitor your journal space.

**Description**

Monitor the percentage of free space and fill rate in the two directories where your primary and alternate journals are stored.

**Instructions**

Use either a third party monitoring tool or the [Health Monitor](GCM.md#GCM_healthmon_healthmon) and the [Log Monitor](GCM.md#GCM_monitor) to perform this task.

<a id="GOPS_license_usage"></a>

### Monitor License Usage

Monitor your license usage.

**Description**

Monitor your InterSystems IRIS license usage so that you do not add more users or cores than you have licenses for.

**Instructions**

Your InterSystems IRIS instance maintains an independent local view of its license capacity and current use. For more information, see [Managing InterSystems IRIS Licensing](GSA.md#GSA_license).

<a id="GOPS_mem"></a>

### Monitor Memory Utilization

Monitor the memory utilization of your system.

**Description**

Monitor the memory utilization of your system. Monitor both the percentage of available memory and the percentage of available swap space.

**Instructions**

Use either the InterSystems IRIS Health Monitor or a third-party monitoring tool to monitor your memory utilization. For more information on the Health Monitor, see [Health Monitor](GCM.md#GCM_healthmon_healthmon).

<a id="GOPS_mirror"></a>

### Monitor Mirror Health

Monitor the health of your mirrors.

**Description**

Monitor the health of your mirrors, such as by ensuring that are all databases are caught up on the backup and async instances.

**Instructions**

Use the Mirror Monitor to monitor the health of your mirrors. In addition, many mirroring-related error and warning messages are logged in `messages.log`. For more information on the Mirror Monitor, see [Managing Mirroring](GHA.md#GHA_mirror_manage).

<a id="GOPS_db_size"></a>

### Monitor Size of IRIS.DAT

Monitor the size of your `IRIS.DAT` file.

**Instructions**

Determine the best solution for your organization based on your systems and available tools.

<a id="GOPS_ntp_offset"></a>

### Monitor System Clock Time

Monitor that system clocks across all your systems are set to the same time.

**Instructions**

Determine the best solution for your organization based on your systems and available tools.

<a id="GOPS_process"></a>

### Monitor Total Processes

Monitor the total number of processes running on your system, including user and system processes.

**Description**

Monitor the total number of processes running on your system. Failure to properly monitor total processes can lead to performance issues or server crashes.

**Instructions**

The tools available for monitoring processes differ based on your operating system. As a guideline, you may want to obtain a baseline number of processes during normal operation of your system, and send alerts when the number of processes is two or more standard deviations above the baseline.

<a id="GOPS_uptime"></a>

### Monitor Uptime

Monitor the amount of time that your system has been running.

**Instructions**

The tools available for monitoring uptime differ based on your operating system. System uptime information for InterSystems IRIS instances is available on the Management Portal home page.

<a id="GOPS_web_servers"></a>

### Monitor Web Servers

Verify that web servers are responding, and in a timely manner.

**Instructions**

Use a third-party monitoring tool to automate this task.

<a id="GOPS_web_service"></a>

### Monitor Web Services

Verify that your SOAP and REST web services are responding, and in a timely manner.

**Instructions**

Use a third-party monitoring tool to automate this task. For example, you might use your monitoring tool to test one SOAP or REST web service method per namespace in your federation. If you do so, ensure that you are testing methods that execute quickly and that don’t make any changes to data.

<a id="GOPS_application_error_log"></a>

### Review Application Error Log

Review errors and warnings in your Application Error Log.

**Instructions**

You can review the Application Error Log via a user interface in the Management Portal, or programmatically. For more information, see [Monitoring InterSystems IRIS Using the Management Portal](GCM.md#GCM_dashboard).

<a id="GOPS_webgateway_error_log"></a>

### Review Web Gateway Error Log

Review errors in your Web Gateway error log.

**Description**

Review errors and warnings in your Web Gateway error log file, `CSP.log`.

**Instructions**

Use a third-party monitoring tool to examine your Web Gateway error log and alert administrators when errors or warnings occur.

<a id="GOPS_webserver_error_log"></a>

### Review Web Server Error Log

Review errors and warnings in your web server error log.

**Instructions**

Use a third-party monitoring tool to examine your web server’s error log and alert administrators when errors or warnings occur.

<a id="GOPS_db_backup"></a>

### Run Database Backups

Run database backups for your system.

**Description**

Run database backups for your system on a regular basis, so that you can restore your databases and configuration after a data loss event.

**Instructions**

Use the tools that your hardware vendor provides for taking disc snapshots. For more information on creating external backups, see [External Backup](GCDI.md#GCDI_backup_methods_ext). InterSystems strongly recommends that you *do not use* InterSystems IRIS [online backup](GCDI.md#GCDI_backup_methods_online) for production InterSystems IRIS systems.

<a id="GOPS_datacheck"></a>

### Run DataCheck for Mirrored Systems

Run DataCheck if you have a mirrored system.

**Description**

If your system is mirrored, you should periodically run DataCheck to confirm that your mirrored databases are consistent with each other.

**Instructions**

For instructions on setting up and running Datacheck, see [Data Consistency on Multiple Systems](GCDI.md#GCDI_datacheck).

<a id="GOPS_diagnosticreport"></a>

### Run Diagnostic Report

Run a Diagnostic Report and send the results to the WRC

**Description**

When diagnosing an issue or problem with the Worldwide Response Center (WRC), create a Diagnostic Report. The report contains information that the WRC can use to identify the issues with your instance.

**Instructions**

You can run a Diagnostic Report from the **Diagnostic Report** page of the Management Portal (**System Operation** > **Diagnostic** **Reports**). For more information, see [Using the InterSystems Diagnostic Report](GCM.md#GCM_diagnostic).

<a id="GOPS_integrity_check"></a>

### Run Integrity Checks

Run and examine the output of integrity checks.

**Description**

Periodically run integrity checks on your databases and examine the output. If a production runs on a database that has an integrity issue, it’s possible that the issue will spread and cause even more integrity issues. Running integrity checks to find integrity issues is very important for the health of your system. Finding integrity issues early makes it possible to remedy them and prevent them from spreading.

**Instructions**

You can run integrity checks via the Management Portal or the Terminal. For more information, see [Verifying Structural Integrity](GCDI.md#GCDI_integrity_verify).

<a id="GOPS_IRIShung"></a>

### Run IRISHung

Run and examine the output of IRISHung.

**Description**

When diagnosing an issue or problem with an InterSystems IRIS® data platforms instance in a hung state, use the `IRISHung` utility.

**Instructions**

1. Log in as an administrator
2. In a terminal window, run the [IRISHung script](GCM.md#GCM_irisstat_output_irishung) in the directory, `<install-dir>/bin`.

  The scripts corresponding to supported systems are:

  - Windows: `IRISHung.cmd`
  - UNIX®, Linux, AIX, and so on: `IRISHung.sh`
3. Send the resulting output file to the InterSystems [Worldwide Response Center](https://www.intersystems.com/support-learning/support/). You can email the file to support@intersystems.com, open a new problem using the WRC Online, or call the Center directly for additional assistance.

For more information, see [IRISHung Script](GCM.md#GCM_irisstat_output_irishung).

<a id="GOPS_atna_tune"></a>

### Run the Tune Table Utility on the ATNA Audit Database Tables

Optimize SQL querying of the audit tables for management reports and custom queries

**Description**

In order to minimize the time that it takes to run management reports based on audit data, or to query the audit tables using a custom query, your audit tables should be optimized with the Tune Table utility.

**Instructions**

Tune Table requires a representative set of data in your audit tables in order to effectively analyze and optimize querying. After one month of receiving data and having users log in and look up data in your system, run tune table on the following ATNA schemas:

- HS_IHE_ATNA_Repository
- HS_IHE_ATNA_Repository_Data

If you receive DICOM data, also run tune table on the following schema:

- HS_IHE_ATNA_Repository_DICOMData

If you make a change to your system’s data ingestion, for example adding IHE documents or DICOM data. You should run tune table again after one month of collecting the new data.

> [!NOTE]
> As tune table uses system resources, it should be run in off hours. Running tune table on a very large audit database with terabytes of data in a live system is not recommended. If a test system has a representative set of data, then one option is to run tune table on the test system and export the result to the live system.

For details on the tune table utility and table statistics in general, see [Table Statistics for Query Optimizer](GSOD.md#GSOD_opttable).

<a id="GOPS_verify_integrity"></a>

### Verify Integrity of Database Backups

Verify the integrity of your database backups.

**Description**

Periodically verify the integrity of your database backups to ensure that your database backup mechanism is creating backups correctly.

**Instructions**

Verifying the integrity of a database backup is a highly manual process. You should restore your backup to a test system and perform smoke tests to ensure that your system continues to function normally. Ensure that your productions can start and that there are not large numbers of error or warning messages in your log files. If possible, you may want to attempt processing new data.
