---
id: GAPPS
title: Developing InterSystems Applications
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 54
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GAPPS.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=GAPPS"
generated_by: pdf2md.py 1.0.0
---

# Developing InterSystems Applications

## Contents

- [1 Getting Oriented to Developing Applications](#1-getting-oriented-to-developing-applications)
  - [1.1 Understanding How Application Development Works across Languages](#11-understanding-how-application-development-works-across-languages)
    - [1.1.1 Understanding Python in InterSystems IRIS](#GAPPS_intro_languages_python)
  - [1.2 Where to Go Next](#GAPPS_intro_next)
- [2 Transaction Processing](#2-transaction-processing)
  - [2.1 About Transactions in InterSystems IRIS](#GAPPS_tp_about)
  - [2.2 Managing Transactions Within Applications](#GAPPS_tp_managing)
    - [2.2.1 Transaction Processing Commands](#GAPPS_tp_managing_cmds)
    - [2.2.2 Transactions and Journaling](#GAPPS_tp_details)
    - [2.2.3 Examples of Transaction Processing Within Applications](#GAPPS_tp_managing_examples)
  - [2.3 Handling Transaction Errors with Rollbacks](#GAPPS_tp_rollback)
    - [2.3.1 Understanding Rollbacks](#GAPPS_tp_understanding_rollbacks)
    - [2.3.2 Rollback Commands](#GAPPS_tp_rollback_commands)
    - [2.3.3 Rollback Example](#GAPPS_tp_rollback_example)
  - [2.4 Transaction Resiliency and Recovery Functionality](#GAPPS_tp_recovery)
    - [2.4.1 Automatic Rollbacks](#GAPPS_tp_automatic_rollbacks)
    - [2.4.2 Backups and Journaling for Transaction Integrity](#GAPPS_tp_transcation_integrity)
    - [2.4.3 Managing Concurrency with Rollbacks](#GAPPS_tp_concurrency)
  - [2.5 Advanced and Legacy Transaction Controls](#GAPPS_tp_advanced)
    - [2.5.1 Suspending All Current Transactions](#GAPPS_tp_suspend_transactions)
    - [2.5.2 The Legacy Utility ^%ETN and Transactions](#GAPPS_tp_legacy_error_handling)
- [3 Locking and Concurrency Control](#3-locking-and-concurrency-control)
  - [3.1 Locking Overview](#GAPPS_lockbasics_intro)
  - [3.2 How Locks Work: Anatomy & Lifecycle](#GAPPS_lockbasics_fundamentals)
  - [3.3 Core Locking Concepts](#GAPPS_lockbasics_ref)
    - [3.3.1 Naming Locks](#GAPPS_lockbasics_ref_names)
    - [3.3.2 Locks with Timeouts](#GAPPS_lockbasics_ref_timeouts)
    - [3.3.3 Incremental and Simple Locks](#GAPPS_lockbasics_ref_lockmodes)
    - [3.3.4 Managing the Lock Table](#GAPPS_lockbasics_ref_locktable)
  - [3.4 Lock Types and Variations](#GAPPS_lockbasics_types)
    - [3.4.1 Assigning Lock Types](#GAPPS_lockbasics_types_assign)
    - [3.4.2 Exclusive and Shared Locks](#GAPPS_lockbasics_types_exclusive_vs_shared)
    - [3.4.3 Non-Escalating and Escalating Locks](#GAPPS_lockbasics_types_escalating_vs_nonescalating)
    - [3.4.4 Deferred and Immediate Unlocks](#GAPPS_lockbasics_types_immediate_vs_deferred)
  - [3.5 Locking Syntax and Examples](#GAPPS_lockbasics_patterns)
    - [3.5.1 Adding and Removing Locks](#GAPPS_lockbasics_patterns_addremove)
    - [3.5.2 Creating Incremental Locks](#GAPPS_lockbasics_patterns_increment)
    - [3.5.3 Creating Locks with Timeouts](#GAPPS_lockbasics_patterns_timeouts)
  - [3.6 Namespaces and Locking](#GAPPS_lockbasics_namespaces)
    - [3.6.1 Example: Multiple Namespaces with the Same Globals Database](#GAPPS_lockbasics_namespaces_same_global)
    - [3.6.2 Example: Namespace Uses a Mapped Global](#GAPPS_lockbasics_namespaces_mapped_global)
    - [3.6.3 Example: Extended Global References](#GAPPS_lockbasics_namespaces_references)
  - [3.7 Avoiding Deadlocks](#GAPPS_lockbasics_deadlocks)
  - [3.8 Locking in SQL and Objects](#GAPPS_lockbasics_SQL)
  - [3.9 See Also](#GAPPS_lockbasics_seealso)
- [4 Locking Examples](#4-locking-examples)
  - [4.1 Example: Protecting Application Data](#GAPPS_lockexamples_protecting_data)
  - [4.2 Example: Preventing Simultaneous Activity](#GAPPS_lockexamples_simultaneous_activity)
  - [4.3 Example: Escalating Lock](#GAPPS_lockexamples_escalating)
  - [4.4 Example: Lock with Retry on Timeout](#GAPPS_lockexamples_retryontimeout)
  - [4.5 Example: Timed Lock](#GAPPS_lockexamples_timed)
  - [4.6 Example: Locking Arrays and Subnodes](#GAPPS_lockexamples_arrays)
  - [4.7 Example: Deferred Unlock](#GAPPS_lockexamples_deferred)
  - [4.8 Example: Immediate Unlock](#GAPPS_lockexamples_immediate)
- [5 Managing the Lock Table](#5-managing-the-lock-table)
  - [5.1 About the Lock Table](#GAPPS_locktable_intro)
  - [5.2 Viewing Locks in the Lock Table](#GAPPS_locktable_viewall)
    - [5.2.1 Viewing Locks in the Management Portal](#GAPPS_locktable_viewall_portal)
    - [5.2.2 Viewing Locks with ^LOCKTAB](#GAPPS_locktable_viewall_locktab)
    - [5.2.3 Viewing Locks Programmatically](#GAPPS_locktable_viewall_programmatic)
  - [5.3 Deleting Locks](#GAPPS_locktable_removelock)
    - [5.3.1 Removing Locks in the System Management Portal](#GAPPS_locktable_removelock_smp)
    - [5.3.2 Removing Locks with ^LOCKTAB](#GAPPS_locktable_removelock_locktab)
  - [5.4 See Also](#GAPPS_locktable_seealso)
- [6 Details of Lock Requests and Deadlocks](#6-details-of-lock-requests-and-deadlocks)
  - [6.1 Waiting Lock Requests](#GAPPS_lockreq_locknode)
  - [6.2 Queuing of Array Node Lock Requests](#GAPPS_lockreq_queueing)
  - [6.3 ECP Local and Remote Lock Requests](#GAPPS_lockreq_ecp)
  - [6.4 Avoiding Deadlock](#GAPPS_lockreq_deadlock)
  - [6.5 See Also](#GAPPS_lockreq_seealso)

<a id="GAPPS_intro"></a>

## 1 Getting Oriented to Developing Applications

This page provides a high-level overview of developing applications with InterSystems IRIS® data platform in Python, SQL, or ObjectScript.

<a id="GAPPS_intro_languages"></a>

### 1.1 Understanding How Application Development Works across Languages

InterSystems IRIS provides support for building applications in Python, SQL, or ObjectScript. You can access the same stored data from all three languages. Whichever language you use, InterSystems IRIS stores your data in structures known as *globals*. A global is available to all processes that access the database. In other programming languages, global means available to all code in a module. For more information, see [Introduction to Globals](GGBL.md#GGBL_intro).

An application often has to keep a group of changes consistent, coordinate processes that use the same data at the same time, and respond when an operation fails. InterSystems IRIS provides a way to do each of these in all three languages. For example, to group changes into a [transaction](#GAPPS_tp), you may start the transaction with one of the following:

- In Python, `iris.tstart()`
- In SQL, **START TRANSACTION**
- In ObjectScript, **tstart**

The outcome is the same in each case, but the languages do not always offer the same capabilities. The documentation notes where the capabilities differ.

These topics do not teach the languages themselves. For more about using each language with InterSystems IRIS, see [Welcome, Python Developers](GPYDEV.md#GPYDEV_journey), [Using InterSystems SQL](GSQL.md#GSQL_overview), and [Introduction to ObjectScript](GCOS.md#GCOS_intro).

<a id="GAPPS_intro_languages_python"></a>

#### 1.1.1 Understanding Python in InterSystems IRIS

Python is available with InterSystems IRIS in more than one form. With Embedded Python, Python runs in the same process as InterSystems IRIS. With the InterSystems IRIS Python SDK Kit, external Python applications connect to InterSystems IRIS, for example through the Native API or the DB-API driver. Both require you to import an `iris` module, but the two modules have separate APIs and are not interchangeable. Each Python example in these topics identifies which one it uses. To decide which form fits your application, see [Deciding How to Use InterSystems IRIS with Python](GPYDEV.md#GPYDEV_processes).

<a id="GAPPS_intro_next"></a>

### 1.2 Where to Go Next

The following documentation continues from here, by language:

- *Python*: [Using Embedded Python](GEPYTHON.md), Using the Native SDK for Python, and Using Python DB-API.
- *SQL*: [SQL Performance Overview](AGSOO.md) and [InterSystems SQL Reference](RSQL.md).
- *ObjectScript*: [Using ObjectScript](GCOS.md), [Defining and Using Classes](GOBJ.md), and [ObjectScript Reference](RCOS.md).

<a id="GAPPS_tp"></a>

## 2 Transaction Processing

A *transaction* is a logical unit of work that groups multiple atomic operations into a single, indivisible action. An atomic operation is always fully executed in any circumstance, including if an error occurs. Typically, a transaction consists of several atomic operations that are executed in a specific order and treated as a single action.

This document provides an overview of transaction processing in the InterSystems IRIS® data platform. It explains how to define and manage transactions, handle errors using rollbacks, and implement strategies for disaster recovery.

<a id="GAPPS_tp_about"></a>

### 2.1 About Transactions in InterSystems IRIS

In InterSystems IRIS, an *atomic operation* consists of a single operation that changes an object or row, including creation, deletion, and modification.

However, applications often require combining multiple atomic operations to complete a task. For example, consider a bank transferring money from one account to another. This task involves at least two separate operations: subtracting the transfer amount from the sender's account balance and adding the same amount to the recipient's account balance. Each of these updates is an atomic operation on its own. However, to maintain accurate financial records, they must be treated as a single unit—either both happen together, or neither happens at all. By grouping these operations within a single transaction, the system ensures that if something goes wrong after the first update but before the second, it can undo the changes, returning both accounts to their original state.

Transaction processing commands allow you to specify the sequence of operations that constitute a complete transaction. One command marks the beginning of the transaction, and after executing a series of operations, another command marks the end. If any part of the transaction fails, a rollback — either from developer-defined rollback logic or triggered automatically in cases like system failure or process termination— reverses the entire sequence.

<a id="GAPPS_tp_managing"></a>

### 2.2 Managing Transactions Within Applications

- [Transaction Processing Commands](#GAPPS_tp_managing_cmds)
- [Transaction Processing Details](#GAPPS_tp_details)
- [Examples of Transaction Processing Within Applications](#GAPPS_tp_managing_examples)

<a id="GAPPS_tp_managing_cmds"></a>

#### 2.2.1 Transaction Processing Commands

The available transaction processing commands are summarized in the following sections. These Python, SQL, and ObjectScript commands are identical in functionality, with any exceptions noted in the command definition below.

**2.2.1.1 Python Transaction Commands**

**iris.tstart()**

Begins a new transaction. Each call increases the transaction level.

**iris.gettlevel()**

Detects whether a transaction is currently in progress. The returned value reflects the current transaction level—the number of nested transactions opened.

Returns the current transaction level:

- >0: In a transaction; value indicates nesting level (for example, 2 means two nested `iris.tstart()` commands are active).
- 0: No transaction active

**iris.tcommit()**

  Commits the current transaction level.

**iris.trollbackone()**

  Rolls back changes made during the most recent nested transaction only. Outer transactions are unaffected.

**iris.trollback()**

  Rolls back all active transactions. Resets the transaction level to 0.

> [!IMPORTANT]
> Using the `iris.trollback()` command can be potentially destructive, as it rolls back all active transactions for the current process. To avoid unintentionally affecting transactions beyond the one you are currently working on, InterSystems strongly recommends using `iris.trollbackone()`.

**2.2.1.2 SQL Transaction Commands**

InterSystems IRIS supports the ANSI SQL operations **COMMIT WORK** and **ROLLBACK WORK** (in InterSystems SQL, the keyword WORK is optional). It also supports the InterSystems SQL extensions **SET TRANSACTION**, **START** **TRANSACTION**, **SAVEPOINT**, and `%INTRANSACTION`.

**SET TRANSACTION**

Sets transaction parameters without starting a transaction.

**START TRANSACTION**

Begins a new transaction.

**%INTRANSACTION**

Determines whether a transaction is currently in progress. This command sets the *SQLCODE* variable based on the transaction state, but does not return a value.

After invoking `%INTRANSACTION`, the value of *SQLCODE* is:

- 0: A transaction is in progress.
- 100: No transaction is in progress.
- <0: In transaction, journaling disabled.

**SAVEPOINT name**

  Marks a named point within a transaction for partial rollback.

**ROLLBACK TO SAVEPOINT name**

  Rolls back to the named savepoint without ending the entire transaction.

**ROLLBACK**

  Rolls back *all* changes made since the transaction began. Releases all locks and resets `%INTRANSACTION` to 0.

> [!IMPORTANT]
> Using the **ROLLBACK** command can be potentially destructive, as it rolls back all active transactions for the current process. To avoid unintentionally affecting transactions beyond the one you are currently working on, InterSystems strongly recommends using **ROLLBACK TO** **SAVEPOINT**.

**COMMIT**

  Commits all changes made during the transaction, including those after any savepoints. **COMMIT** always finalizes the entire transaction, including any savepoints or nested transactions.

> [!TIP]
> SQL does not support committing part of a nested transaction. If you use **SAVEPOINT**, do not use **COMMIT** unless you intend to finalize the entire transaction.

**2.2.1.3 ObjectScript Transaction Commands**

**tstart**

  Begins a new transaction. Each call increases the transaction level.

**$TLEVEL**

  Detects whether a transaction is currently in progress. The returned value reflects the current transaction level—the number of nested transactions opened.

  Returns the current transaction nesting level.

- >0: In a transaction; value indicates nesting level (for example, 2 means two nested **tstart** commands are active).
- 0: No transaction.

**tcommit**

  Commits the current transaction level only.

**trollback 1**

  Rolls back the current nested transaction level only. Outer transactions are unaffected.

**trollback**

  Rolls back all active transactions. Resets `$TLEVEL` to 0.

> [!IMPORTANT]
> Using the **trollback** command without an argument can be potentially destructive, as it rolls back all active transactions for the current process. To avoid unintentionally affecting transactions beyond the one you are currently working on, InterSystems strongly recommends using **trollback** **1**.

**2.2.1.4 Nested Transactions**

While transactions should ideally be managed within a single language, it is possible to call transaction commands across languages. For example, from an SQL statement, you can call a stored procedure written in Python that uses Python transaction commands. Similarly, a Python method can call a stored procedure written in SQL that uses SQL transaction commands.

It's important to note that nested transactions behave differently depending on the language. In ObjectScript, you nest transactions by issuing **tstart** multiple times, and you can commit or roll back at specific levels using **tcommit** or **trollback** **1**. In contrast, SQL uses the **SAVEPOINT** command to create nested rollback points. You can roll back to a specific savepoint using **ROLLBACK TO SAVEPOINT**, but any **COMMIT** statement ends all active transactions, including those started with **SAVEPOINT**. When mixing languages, be mindful of these behavioral differences to avoid unintended commits or rollbacks.

The following is an example of executing a SQL transaction using Python. It performs a funds transfer between two accounts, and includes a nested transaction for audit logging. If the main transfer succeeds but the audit log fails, only the logging operation is rolled back.

```python
 def nested_transaction_example(from_id, to_id, amount):
    try:
        print("Starting outer transaction")
        iris.tstart()
        # Transfer funds
        iris.sql.exec("UPDATE Bank.Account SET Balance = Balance - ? WHERE ID = ?", amount, from_id)
        iris.sql.exec("UPDATE Bank.Account SET Balance = Balance + ? WHERE ID = ?", amount, to_id)
        print(f"Transferred {amount} from {from_id} to {to_id}")
        try:
            print("Starting nested transaction for audit logging")
            iris.tstart()
            # Log transfer (not a critical operation)
            iris.sql.exec("""
                INSERT INTO Bank.Txn (Initiator, FromAccount, ToAccount, Amount, Timestamp)
                VALUES (1, ?, ?, ?, CURRENT_TIMESTAMP)
            """, from_id, to_id, amount)
            # Simulate a failure in audit logging
            raise Exception("Simulated audit log failure")
            iris.tcommit()
            print("Audit log committed")
        except Exception as e:
            print(f"Audit logging failed: {e}")
            iris.trollbackone()
            print("Rolled back audit log only")
        iris.tcommit()
        return "Transfer completed (audit log may have failed)"
    except Exception as e:
        iris.trollbackone()
        return f"Transfer failed: {e}"
```

<a id="GAPPS_tp_details"></a>

#### 2.2.2 Transactions and Journaling

Transaction commands, such as begin, commit, and rollback, are recorded in the journal and can be accessed via the *Management Portal* (System Operation > Journals). Journaling plays a critical role in supporting backups and ensuring disaster recovery. Read about [backups and journaling](#GAPPS_tp_transcation_integrity) to learn more.

<a id="GAPPS_tp_managing_examples"></a>

#### 2.2.3 Examples of Transaction Processing Within Applications

The following are examples of transaction processing. The code below performs database modifications and then transfers funds from one account to another:

```python
# Transfer funds from one account to another in Python with SQL
def transfer(from_account, to_account, amount):
  try:
    iris.tstart()
    iris.sql.exec("UPDATE Bank.Account SET Balance = Balance - ? WHERE AccountNum = ?", amount,
from_account)
    iris.sql.exec("UPDATE Bank.Account SET Balance = Balance + ? WHERE AccountNum = ?", amount,
to_account)
    iris.tcommit()
    return "Transfer succeeded"
  except Exception as e:
    iris.trollbackone()
    return f"Transaction failed: {e}"
```

```sql
START TRANSACTION;
UPDATE Bank.Account
SET Balance = Balance - 500
WHERE AccountNum = '12345';
UPDATE Bank.Account
SET Balance = Balance + 500
WHERE AccountNum = '67890';
COMMIT;
```

```objectscript
 ClassMethod TransferFunds(from As %String, to As %String, amount As %Double) As %Status
 {
    // Transfer funds from one account to another in ObjectScript
    tstart
    try {
        set acctFrom = ##class(Bank.Account).%OpenId(from)
        set acctTo = ##class(Bank.Account).%OpenId(to)
        if acctFrom = "" || acctTo = "" {
            throw ##class(%Exception.StatusException).CreateFromStatus($$$ERROR("Account not found"))
        }
        set acctFrom.Balance = acctFrom.Balance - amount
        set acctTo.Balance = acctTo.Balance + amount
        set status = acctFrom.%Save()
        $$$ThrowOnError(status)
        set status = acctTo.%Save()
        $$$ThrowOnError(status)
        tcommit
        return $$$OK
    } catch ex {
        trollback 1
        return ex.AsStatus()
    }
 }
```

<a id="GAPPS_tp_rollback"></a>

### 2.3 Handling Transaction Errors with Rollbacks

- [Understanding Rollbacks](#GAPPS_tp_understanding_rollbacks)
- [Rollback Commands](#GAPPS_tp_rollback_commands)
- [Viewing Rollback Logs](#GAPPS_tp_rollback_logs)
- [Rollback Example](#GAPPS_tp_rollback_example)

<a id="GAPPS_tp_understanding_rollbacks"></a>

#### 2.3.1 Understanding Rollbacks

A transaction typically consists of a sequence of atomic operations that either completes entirely or not at all. If an error or system malfunction interrupts the transaction, the system uses *rollback* logic you've defined to undo any completed operations to restore the state before the failure. To cite the example of a bank transaction, rolling back an incomplete transaction prevents money from being removed from one account but not credited to another in the case of a system crash mid-process. As long as the removal of money from one account is grouped in the same transaction as depositing the money in another, a rollback ensures that each account is credited appropriately.

When developing your transaction, include a rollback command for error handling. Using structured error-handling mechanisms — such as [**TRY-CATCH**](GCOS.md#GCOS_trycatch) in ObjectScript or **try except** in Python — is best practice. InterSystems IRIS is equipped to manage rollbacks automatically in cases of system failure or process termination. For more information, see [system automated rollbacks](#GAPPS_tp_automatic_rollbacks).

<a id="GAPPS_tp_rollback_commands"></a>

#### 2.3.2 Rollback Commands

Applications typically implement a rollback command in the error-handling block, such as CATCH in **TRY/CATCH** or EXCEPT in **TRY/EXCEPT**. To roll back the current nested level of transactions:

- *Python:* `iris.trollbackone()`
- *SQL:* **ROLLBACK TO SAVEPOINT**
- *ObjectScript:* **trollback 1**

> [!NOTE]
> These commands will also work if called in the Terminal while a transaction runs.

<a id="GAPPS_tp_rollback_logs"></a>

**2.3.2.1 Viewing Rollback Logs**

After a rollback occurs, if you have enabled the *LogRollback* configuration option, the system logs the details of the rollback in the messages.log file, which you can view in the *Management Portal* (System Operation > System Logs > Messages Log).

<a id="GAPPS_tp_rollback_example"></a>

#### 2.3.3 Rollback Example

The following code samples illustrate how to use rollback commands within transactions, along with error handling to maintain data integrity.

Each sample starts a transaction and sets up an error handler. Operations on data structures or variables are executed, including an intentional error to trigger the rollback. If an error occurs, the handler undoes all changes and displays "Transaction Failed." If the line triggering an error were deleted and no error occurs, the transaction is committed successfully with a commit command, and a success message, “Transaction Committed," is displayed.

```python
def rollback_example():
    try:
        iris.tstart()
        # Withdraw too much from the account to simulate a failure
        result1 = iris.sql.exec("UPDATE Bank.Account SET Balance = Balance - 1000 WHERE AccountNum =
?", "12345")
        result2 = iris.sql.exec("UPDATE Bank.Account SET Balance = Balance + 1000 WHERE AccountNum =
?", "67890")
        # Simulate a failure if the balance drops below zero
        balance = iris.sql.exec("SELECT Balance FROM Bank.Account WHERE AccountNum = ?",
"12345").first()[0]
        if balance < 0:
            raise Exception("Insufficient funds")
        iris.tcommit()
        print("Transaction Committed")
    except Exception as e:
        iris.trollbackone()
        print(f"Transaction Failed: {e}")
```

```objectscript
 TRY {
    NEW balance
    tstart
    &sql(UPDATE Bank.Account SET Balance = Balance - 1000 WHERE AccountNum = '12345')
    &sql(UPDATE Bank.Account SET Balance = Balance + 1000 WHERE AccountNum = '67890')
    &sql(SELECT Balance INTO :balance FROM Bank.Account WHERE AccountNum = '12345')
    IF balance < 0 {
        THROW ##class(%Exception.StatusException).CreateFromStatus($$$ERROR("Insufficient funds"))
    }
    tcommit
    WRITE !, "Transaction Committed"
 } CATCH ex {
    trollback 1
    WRITE !, "Transaction Failed: ", ex.DisplayString()
 }
```

```objectscript
 ClassMethod RollbackExample() As %Status
 {
    try {
        // Open account objects
        set acctFrom = ##class(Bank.Account).%OpenId("12345")
        set acctTo = ##class(Bank.Account).%OpenId("67890")
        if (acctFrom = "" || acctTo = "") {
            throw ##class(%Exception.StatusException).CreateFromStatus($$$ERROR("Account not found"))
        }
        // Attempt fund transfer with rollback on failure
        if (acctFrom.Balance < 1000) {
            throw ##class(%Exception.StatusException).CreateFromStatus($$$ERROR("Insufficient funds"))
        }
        tstart
        set acctFrom.Balance = acctFrom.Balance - 1000
        set acctTo.Balance = acctTo.Balance + 1000
        set status = acctFrom.%Save()
        $$$ThrowOnError(status)
        set status = acctTo.%Save()
        $$$ThrowOnError(status)
        tcommit
        write "Transaction Committed",!
        return $$$OK
    } catch ex {
        trollback 1
        write "Transaction Failed: ", ex.DisplayString(),!
        return ex.AsStatus()
    }
 }
```

<a id="GAPPS_tp_recovery"></a>

### 2.4 Transaction Resiliency and Recovery Functionality

- [Automatic Rollbacks](#GAPPS_tp_automatic_rollbacks)
- [Backups and Journaling for Transaction Integrity](#GAPPS_tp_transcation_integrity)
- [Managing Concurrency with Rollbacks](#GAPPS_tp_concurrency)

<a id="GAPPS_tp_automatic_rollbacks"></a>

#### 2.4.1 Automatic Rollbacks

InterSystems IRIS automatically performs a rollback in cases of system failure or specific events such as process termination. Transaction rollback occurs automatically during each of the three following circumstances:

- *At the time of InterSystems IRIS startup, if recovery is needed.* When you start InterSystems IRIS and it determines that recovery is required, the system rolls back any incomplete transactions.
- **Process termination.** Halting a process using a **HALT** command (for your current process) automatically or the `^RESJOB` utility (for other running processes that are NOT your current process) affects in-progress transactions differently depending on the process type. Halting a non-interactive process (or a background job) results in the system automatically rolling back the transaction. If the process is interactive, the system displays a prompt in that process's Terminal session, asking whether to commit or rollback the transaction. This applies whether the process is halted directly or through `^RESJOB`.
- *System managers roll back incomplete transactions by running the* `^JOURNAL` *utility.* When you select the Restore Globals From Journal option from the `^JOURNAL` utility main menu, the journal file is restored, and all incomplete transactions are rolled back.

<a id="GAPPS_tp_transcation_integrity"></a>

#### 2.4.2 Backups and Journaling for Transaction Integrity

Journaling ensures transaction integrity by recording a time-sequenced log of database changes. Each instance of InterSystems IRIS maintains a journal that logs all **SET** and **KILL** operations made during transactions—regardless of the journal setting of the affected databases—as well as all **SET** and **KILL** operations for databases whose Global Journal State is set to "Yes.”

Backups can be performed during transaction processing; however, the resulting backup file may contain partial or uncommitted transactions, which could compromise transactional consistency if restored in isolation.

In the event of a disaster that requires restoring from a backup:

1. Restore the backup file
2. Apply journal files to the restored copy of the database

Applying journal files restores all journaled updates—from the time of the backup up to the point of failure—to the recovered database. Applying journals maintains transactional integrity by completes any partial transactions and rolls back those that were not committed.

For more information, see also:

- [ECP Recovery Process, Guarantees, and Limitations](GSCALE.md#GSCALE_ecp_recovery)
- [Journaling](GCDI.md#GCDI_journal)
- [Importance of Journals](GCDI.md#GCDI_backup_journals)
- [Backup and Restore](GCDI.md#GCDI_backup)

<a id="GAPPS_tp_concurrency"></a>

#### 2.4.3 Managing Concurrency with Rollbacks

- [$INCREMENT and $SEQUENCE in Transactions and Rollbacks](#GAPPS_tp_unique_ids)
- [Lock Behavior with Transactions](#GAPPS_tp_lock)

<a id="GAPPS_tp_unique_ids"></a>

**2.4.3.1 $INCREMENT and $SEQUENCE in Transactions and Rollbacks**

The primary use case for [`$INCREMENT`](RCOS.md#RCOS_fincrement) and [`$SEQUENCE`](RCOS.md#RCOS_fsequence) is to increment a counter before inserting new records into a database. These functions provide a fast alternative to a lock command, allowing multiple processes to increment a counter concurrently without blocking each other.

Calls to `$INCREMENT` and `$SEQUENCE` are not considered to be part of a transaction and are not journaled, regardless of whether they are invoked explicitly or implicitly—such as through `%Save()`, `_Save()`, or **CREATE TABLE**. Their effects cannot be rolled back.

Because `$INCREMENT` and `$SEQUENCE` are not journaled, rolling back a transaction does not affect the values they have allocated. If a transaction that used `$INCREMENT` is rolled back, the counter is not decremented, as adjusting the counter retroactively could disrupt other transactions, so the next use of `$INCREMENT` will pick up where the previous left off, even if the transaction that it occurred in was reverted through a rollback. This means skipped values can occur, but avoiding potential inconsistencies takes priority. Similarly, any integer values returned by `$SEQUENCE` remain allocated and unavailable to future calls, even if the transaction that assigned them was rolled back.

> [!NOTE]
> `%Save` and **_Save** use `$INCREMENT` by default. **CREATE TABLE** uses `$SEQUENCE` by default. Whether your class uses `$SEQUENCE` or `$INCREMENT` is defined in the [IdFunction Storage Keyword](ROBJ.md#ROBJ_storage_idfunction), which can be configured as needed.

<a id="GAPPS_tp_lock"></a>

**2.4.3.2 Lock Behavior with Transactions**

Releasing a lock ( `iris.lock()` in Python, **LOCK** in ObjectScript or **LOCK TABLE** in SQL) during a transaction may result in one of two possible states: the lock is fully released and immediately available to other processes, or it may enter a *delock* state. In a delock state, the lock behaves as released within the current transaction, allowing further lock operations on the same resource from within that transaction. However, to other processes, the lock remains active and unavailable until the transaction is either committed or rolled back—at which point the lock is fully released. To avoid locking conflicts, be mindful of when locks are released during a transaction and monitor for delock status using the *Monitor Locks* page.

Additionally, when configuring a lock, you can specify a timeout. If a lock attempt times out, the system sets the value of [`$TEST`](RCOS.md#RCOS_vtest), which reflects the outcome of the lock attempt but is not affected by a later rollback of the transaction.

For more information about delock states, lock behavior, and best practices, refer to Managing Transactions and Locking with Python and [Lock Management.](#GAPPS_locktable)

<a id="GAPPS_tp_advanced"></a>

### 2.5 Advanced and Legacy Transaction Controls

- [Suspending All Current Transactions](#GAPPS_tp_suspend_transactions)
- [The Legacy Utility ^%ETN and Transactions](#GAPPS_tp_legacy_error_handling)

<a id="GAPPS_tp_suspend_transactions"></a>

#### 2.5.1 Suspending All Current Transactions

You can temporarily suspend all current transactions within a process using the `TransactionsSuspended()` method. Changes made while transactions are suspended cannot be rolled back. Changes made before or after the suspension are still able to be rolled back. This is a potent feature that should be used with caution. If used recklessly, it can lead to incomplete and irreversible changes, which may affect data integrity. Use it only when rollback behavior is not needed and data consistency is not at risk. Suspending transactions can be appropriate in specific, controlled cases—such as bypassing rollback for audit logging, improving performance on low-risk operations, or ensuring certain changes persist during administrative tasks.

> [!IMPORTANT]
> If a global is modified during a transaction and then modified again while transactions are suspended, rolling back the transaction may result in an error. To prevent rollback errors while suspending transactions, avoid modifying the same global both inside a transaction and again while that transaction is suspended. If such a conflict is possible, use application-level safeguards—like a lock—to coordinate access and ensure the global isn't changed during suspension. The safest approach is to isolate operations that require transaction suspension from those that rely on rollback behavior.

To suspend all current transactions, invoke one of the following methods:

- In Python, call the `TransactionsSuspended()` method of the `iris.system.Process` class. This method takes a boolean argument: 1 suspends all current transactions and 0 (default) resumes them. It returns a boolean indicating the previous state.
- In ObjectScript, call the [`TransactionsSuspended()`](https://docs.intersystems.com/irislatest/csp/documatic/%25CSP.Documatic.cls?LIBRARY=%25SYS&CLASSNAME=%25SYSTEM.Process#TransactionsSuspended) method of the [`%SYSTEM.Process`](https://docs.intersystems.com/irislatest/csp/documatic/%25CSP.Documatic.cls?LIBRARY=%25SYS&CLASSNAME=%25SYSTEM.Process) class. This method takes a boolean argument: 1 suspends all current transactions and 0 (default) resumes them. It returns a boolean indicating the previous state.

There is no SQL equivalent to `TransactionsSuspended()`.

<a id="GAPPS_tp_legacy_error_handling"></a>

#### 2.5.2 The Legacy Utility ^%ETN and Transactions

While `^%ETN` remains functional for compatibility with legacy systems, you should use structured exception handling and explicit rollback commands in modern applications. [Further details are provided in the ^%ETN documentation.](AETN.md)

`^%ETN` is a legacy utility that remains available for handling incomplete transactions in certain systems. If an error occurs during a transaction and you have not explicitly handled rollback using a rollback command, `^%ETN` or **FORE^%ETN** will prompt the user to commit or rollback the transaction. Committing an incomplete transaction can compromise logical database integrity. To prevent this, use structured error-handling mechanisms as recommended in the section on [error handling](#GAPPS_tp_rollback) alongside explicit rollback commands.

If your application invokes `^%ETN` or **FORE^%ETN** in an interactive process (such as running a routine in the Terminal) after an error with an active transaction, the user sees the following prompt before the process terminates:

```objectscript
You have an open transaction.
Do you want to perform a (C)ommit or (R)ollback?
R =>
```

If the user do not respond within 30 seconds, the system automatically rolls back the transaction. In a background job, the rollback happens immediately without displaying a prompt.

By default, `^%ETN` and **FORE^%ETN** exit using **HALT**. In a background job, **HALT** automatically rolls back the transaction. In an interactive process, **HALT** prompts the user to either commit or rollback. However, the **BACK^%ETN** and **LOG^%ETN** entry points do not display a prompt or automatically roll back failed transactions; the user must explicitly roll back using **trollback 1** before calling these routines.

<a id="GAPPS_lockbasics"></a>

## 3 Locking and Concurrency Control

An important feature of any multi-process system is concurrency control, which prevents multiple processes from modifying a single data element simultaneously, thereby preventing data corruption. Consequently, InterSystems IRIS® data platform provides a lock management system. This page provides an overview.

<a id="GAPPS_lockbasics_intro"></a>

### 3.1 Locking Overview

Locking prevents different processes from changing the same element of data at the same time. The basic locking mechanism is a lock command, **LOCK** in ObjectScript and `iris.lock()` in Python, which delays activity in one process until another process signals that it is permitted to proceed. InterSystems SQL also includes locking behavior and controls for data access; see [Locking in SQL and Objects](#GAPPS_lockbasics_SQL).

In InterSystems IRIS, locking requires that mutually competing processes use the same lock names. Take this scenario:

1. Process A issues a lock command on a global, and InterSystems IRIS creates an [exclusive lock](#GAPPS_lockbasics_types_exclusive_vs_shared) on that global. Process A then makes changes to nodes in a global.
2. Process B issues a lock command on the same global with the same lock name. When process B finds out that an exclusive lock exists, it pauses. The lock call does not return, and no additional lines of code can be executed.
3. When process A releases the lock, process B's lock command finally returns, and process B continues. Process B can now modify the nodes in the global.

This example illustrates the importance of lock names. Processes must use the same names to coordinate access to shared data. For details on choosing and structuring lock names, see [Naming Locks](#GAPPS_lockbasics_ref_names).

<a id="GAPPS_lockbasics_fundamentals"></a>

### 3.2 How Locks Work: Anatomy & Lifecycle

This section defines the components that make up a lock in InterSystems IRIS. Every lock has the following elements, established at the time of acquisition, that determine how it functions and at what scope:

**Lock name**

The identifier of the resource being protected. By convention, names mirror the global or node (for example, `^MyGlobal(1)`). Competing processes must use the *same* name to coordinate. See [Naming Locks](#GAPPS_lockbasics_ref_names).

**Mode (shared vs. exclusive)**

Controls contention: shared allows concurrent readers; exclusive blocks all other locks of that name. Exclusive is the default. See [Exclusive and Shared Locks](#GAPPS_lockbasics_types_exclusive_vs_shared).

**Acquisition style (incremental vs. simple)**

Determines how existing locks are handled when acquiring new ones. Incremental adds to what you already hold (reference-counted); simple replaces the current set. Python locks are always incremental; in ObjectScript, `LOCK` `+name` is incremental and `LOCK name` is simple. See [Incremental and Simple Locks](#GAPPS_lockbasics_ref_lockmodes).

**Timeout**

The duration a process should wait for a lock request to succeed before timing out, with 0 indicating non-blocking. See [Locks with Timeouts](#GAPPS_lockbasics_ref_timeouts).

When your process requests a lock, the following occurs:

1. InterSystems IRIS enqueues it for the name.
2. If a conflicting lock exists (based on the requested mode), your process waits up to the timeout; otherwise, it acquires immediately.
3. On success, your code proceeds; on timeout, handle it per language: in ObjectScript, check `$TEST`; in Python, catch the `IRISTimeoutError` exception.
4. Your process releases the lock, or it is released automatically when the process ends (visible in the [lock table](#GAPPS_lockbasics_ref_locktable)).

<a id="GAPPS_lockbasics_ref"></a>

### 3.3 Core Locking Concepts

- [Naming Locks](#GAPPS_lockbasics_ref_names)
- [Locks with Timeouts](#GAPPS_lockbasics_ref_timeouts)
- [Incremental and Simple Locks](#GAPPS_lockbasics_ref_lockmodes)
- [Managing the Lock Table](#GAPPS_lockbasics_ref_locktable)

<a id="GAPPS_lockbasics_ref_names"></a>

#### 3.3.1 Naming Locks

One of the arguments for a lock command is the lock name. Lock names are arbitrary, but by universal convention, programmers use names identical to the items they lock. Usually, the item to be locked is a global or a node of a global. Lock names typically follow the same naming conventions as local and global variables, including case sensitivity and the use of subscripts. Find out more in [Variables](GCOS.md#GCOS_variables).

> [!CAUTION]
> Do not use process-private global names as lock names (you would not need such a lock anyway because, by definition, only one process can access such a global).

Competing processes need to use the same lock name when accessing shared data. In InterSystems IRIS, locking is not enforced at the data level; it is enforced by agreement between processes that use the same lock name. If two processes use different lock names for the same global or data structure, they can both acquire locks independently and modify the same data without coordination. To prevent conflicts, establish clear naming conventions for locks and apply them consistently across all code that accesses shared data. Lock names should be meaningful and clearly identify the global or node being locked.

> [!TIP]
> Since lock naming is a matter of convention and lock names are arbitrary, it is not necessary to define a variable before creating a lock with the same name.

**3.3.1.1 Lock Names and Performance**

The form of the lock name affects performance because of how InterSystems IRIS allocates and manages memory. Locking is optimized for lock names that use subscripts. An example is `^name("ABC")`.

In contrast, InterSystems IRIS is not optimized for lock names such as `^nameABC` or `^nameDEF`. Non-subscripted lock names can also cause ECP-related performance problems.

For a visual walk-through of how locking a subscripted node implicitly affects its ancestors and descendants, see [Example: Locking Arrays and Subnodes](#GAPPS_lockexamples_arrays).

<a id="GAPPS_lockbasics_ref_timeouts"></a>

#### 3.3.2 Locks with Timeouts

Timeouts specify the duration a process should wait for a lock request to succeed before timing out. If a lock cannot be applied within the specified timeout period, the process will stop waiting, and the lock request will fail. Timeouts are especially relevant to incremental locks to [avoid deadlocks](#GAPPS_lockbasics_deadlocks).

A timeout does the following:

1. Attempts to add the given lock to the [lock table](#GAPPS_lockbasics_ref_locktable). The lock is added to the lock queue, if one exists.
2. Pauses execution until the lock is acquired or the timeout period ends, whichever comes first.
3. *For ObjectScript* **LOCK***:* Sets the value of the [`$TEST`](RCOS.md#RCOS_vtest) special variable. If the lock is acquired, InterSystems IRIS sets `$TEST` equal to 1. Otherwise, InterSystems IRIS sets `$TEST` equal to 0.

  *For Python* `iris.lock()`*:* Raises `IRISTimeoutError` if the timeout period elapses before the lock is acquired; otherwise, returns normally.

See [Creating Locks with Timeouts](#GAPPS_lockbasics_patterns_timeouts) for examples and more.

<a id="GAPPS_lockbasics_ref_lockmodes"></a>

#### 3.3.3 Incremental and Simple Locks

A lock can be acquired in two basic modes: incremental or simple. These modes control how a process manages existing locks when acquiring new ones.

<a id="GAPPS_lockbasics_ref_lockmodes_incremental"></a>

**3.3.3.1 Incremental Locks**

An incremental lock adds a new entry for the specified name without releasing any existing locks. Each acquisition increments a reference count. The lock is only released when the count decrements to zero, preventing other processes from acquiring it until then.

> [!NOTE]
> By default, all Python locks are incremental.

```python
# Exclusive, non-escalating lock, no wait
iris.lock("", 0, "^MyGlobal", 1)
```

```objectscript
 LOCK +^MyGlobal(1)
```

Incremental locks are the standard way to protect critical sections because they let you hold multiple locks at once, and acquire them at different times during execution. They are best combined with [timeouts](#GAPPS_lockbasics_ref_timeouts) to avoid [deadlocks](#GAPPS_lockbasics_deadlocks).

<a id="GAPPS_lockbasics_ref_lockmodes_simple"></a>

**3.3.3.2 Simple Locks**

In ObjectScript, simple locks are atomic replacements of the held set; they're rarely used outside small critical sections or legacy code. A simple lock replaces all existing locks held by the process with the new one(s). Unlike incremental locks, it does not maintain a reference count across acquisitions.

```objectscript
 LOCK (^MyVar1,^MyVar2,^MyVar3)
```

Simple locks are less common because applications usually need to acquire multiple locks at different stages of processing. However, you may specify [lock types](#GAPPS_lockbasics_types_summary) and [timeouts](#GAPPS_lockbasics_ref_timeouts) with simple locks.

> [!NOTE]
> Simple locks are ObjectScript only. They cannot be used in Python.

<a id="GAPPS_lockbasics_ref_locktable"></a>

#### 3.3.4 Managing the Lock Table

InterSystems IRIS maintains a system-wide, in-memory table that records all current locks and the processes that own them. This table, the lock table, is accessible via the Management Portal (**System Operation** > **Locks** > **Manage Locks**), where you can view the locks and (in rare cases, if needed) remove them. Note that a given process can own multiple locks with different names (or even multiple locks with the same name).

When a process ends, the system automatically releases all locks it owns. Thus, it is not generally necessary to remove locks via the Management Portal, except in cases of an application errors.

> [!NOTE]
> When viewing locks in the Management Portal, the **Directory** column shows the database path to which the lock applies. This is particularly useful for understanding locks acquired across namespaces or through global mappings.

**3.3.4.1 Lock Table Limits and Tuning**

The lock table cannot exceed a fixed size, which you can specify using the [**locksiz**](RACS.md#RACS_locksiz) setting. For information, see [Monitoring Locks](GCM.md#GCM_dashboard_locks). Consequently, the lock table may fill up, preventing further locks. See [Lock Table Full](#GAPPS_lockbasics_ref_locktable_full) for more information.

> [!NOTE]
> Implicit locks are not included in the lock table and thus do not affect its size. For an example of implicit locks created by locking array nodes, see [Example: Locking Arrays and Subnodes](#GAPPS_lockexamples_arrays).

<a id="GAPPS_lockbasics_ref_locktable_full"></a>

**3.3.4.2 Lock Table Full**

If the lock table reaches capacity, InterSystems IRIS writes the following message to the `messages.log` file:

```
LOCK TABLE FULL
```

Filling the lock table is not generally considered to be an application error; InterSystems IRIS also provides a lock queue, and processes wait until there is space to add their locks to the lock table.

<a id="GAPPS_lockbasics_types"></a>

### 3.4 Lock Types and Variations

Lock type codes modify a lock's behavior at the moment you acquire it. There are four lock type codes, shown below; they are not case-sensitive.

- `S` - Adds a shared lock. See [Exclusive and Shared Locks](#GAPPS_lockbasics_types_exclusive_vs_shared).
- `E` - Adds an escalating lock. See [Non-Escalating and Escalating Locks](#GAPPS_lockbasics_types_escalating_vs_nonescalating).
- `I` - Adds immediate unlock timing to the lock. See [Deferred and Immediate Unlocks](#GAPPS_lockbasics_types_immediate_vs_deferred).
- `D` - Adds deferred unlock timing to the lock. See [Deferred and Immediate Unlocks](#GAPPS_lockbasics_types_immediate_vs_deferred).

> [!NOTE]
> Unlocks types are ObjectScript only. They cannot be used with Python.

This documentation gives an overview of lock type behavior. See [ObjectScript reference](RCOS.md#RCOS_clock_locktype) for further detail on lock types.

These lock type codes can be combined (as is the case with `EI`, produces the effect of both `E`, [escalating](#GAPPS_lockbasics_types_escalating_vs_nonescalating) and `I`, [immediate](#GAPPS_lockbasics_types_immediate_vs_deferred) unlock, thus creating an exclusive escalating lock with immediate unlock).

<a id="GENSYM__2"></a>

**Table 3–1: Lock Type Summary**

|  | Exclusive Locks | Shared Locks (#"S" locks) |
| --- | --- | --- |
| Non-escalating • locktype omitted - Default lock • "S" - Shared lock<br>Locks type<br>• "SI" - Shared lock with immediate<br>• "I" - Exclusive lock with immediate unlock<br>unlock<br>• "SD" - Shared lock with deferred unlock<br>• "D" - Exclusive lock with deferred<br>unlock<br>Escalating Locks • "E" - Exclusive escalating lock • "SE" - Shared escalating lock<br>(#"E" locks)<br>• "EI" - Exclusive escalating lock • "SEI" - Shared escalating lock with<br>with immediate unlock immediate unlock<br>• "ED" - Exclusive escalating lock • "SED" - Shared escalating lock with<br>with deferred unlock deferred unlock |  |  |

<a id="GAPPS_lockbasics_types_assign"></a>

#### 3.4.1 Assigning Lock Types

To assign a lock type:

```python
 iris.lock(lock_mode, timeout, ^+lockReference, subscripts)
```

```objectscript
 LOCK +lockname#locktype
```

Where *lock_mode* or *Locktype* is one or more [lock type codes](#GAPPS_lockbasics_types_summary), in any order, enclosed in double quotes for addition (or removal). In ObjectScript, a pound character (#) must separate the lock name from the lock type.

<a id="GAPPS_lockbasics_types_exclusive_vs_shared"></a>

#### 3.4.2 Exclusive and Shared Locks

Any lock is either exclusive (the default) or shared (`S`). These types have the following significance:

- While one process owns an exclusive lock (with a given lock name), no other process can acquire any lock with that lock name.
- While one process owns a shared lock (with a given lock name), other processes can acquire shared locks with that name, but no process can acquire an exclusive lock with that name.

The typical purpose of an exclusive lock is to indicate that you intend to modify a value and that other processes should not attempt to read or modify that value until you are done. The typical purpose of a shared lock is to indicate that you intend to read a value and that other processes should not attempt to modify that value; they can, however, read the value.

For a detailed example, see [Example: Protecting Application Data](#GAPPS_lockexamples_protecting_data).

<a id="GAPPS_lockbasics_types_escalating_vs_nonescalating"></a>

#### 3.4.3 Non-Escalating and Escalating Locks

Any lock is either non-escalating (the default) or escalating (`E`). These types determine how InterSystems IRIS manages memory and lock tracking when your application holds many locks on related nodes. They have the following significance:

- For non-escalating locks, each node you lock is tracked individually in the lock table. This gives precise control, but can consume memory if you lock many nodes.
- For escalating locks, when a process locks more than a specific number (by default, 1,000) of parallel nodes at the same subscript level, InterSystems IRIS automatically “escalates” them. It replaces the individual node locks with a single lock on the parent node, implicitly locking the entire branch. Releasing child node locks decrements the count. When enough locks are removed, InterSystems IRIS automatically removes the parent-level lock.

> [!NOTE]
> Escalation applies only to subscripted lock names. Attempting to escalate a flat name results in a `<COMMAND>` error. The escalation threshold is configurable via [LockThreshold](RACS.md#RACS_lockthreshold).

The typical purpose of an escalating lock is to manage large numbers of locks without overwhelming the [lock table](#GAPPS_lockbasics_ref_locktable). By contrast, use non-escalating locks when fine-grained concurrency and memory usage are not a concern.

For a detailed example, see [Example: Escalating Lock](#GAPPS_lockexamples_escalating).

<a id="GAPPS_lockbasics_types_immediate_vs_deferred"></a>

#### 3.4.4 Deferred and Immediate Unlocks

The lock type codes `I` (immediate) and `D` (deferred) control *when* a lock is released relative to transactions. These options adjust unlock timing only; they do not change the lock name or mode. They are not case-sensitive and cannot be used together for the same lock operation.

> [!NOTE]
> These lock types are only available in ObjectScript, not Python.

- Immediate unlock releases the lock as soon as the unlock is issued, regardless of whether a transaction is active. Use when exclusive access is no longer required, but the transaction continues for other work.
- Deferred unlock schedules the unlock to occur at the end of the current transaction (commit or rollback). Use to keep the resource protected until the transaction reaches a durability boundary.

For syntax, see [Assigning Lock Types](#GAPPS_lockbasics_types_assign). For end-to-end demonstrations, see [Example: Immediate Unlock](#GAPPS_lockexamples_immediate) and [Example: Deferred Unlock](#GAPPS_lockexamples_deferred). Related timing behavior is shown in [Example: Timed Lock](#GAPPS_lockexamples_timed).

<a id="GAPPS_lockbasics_patterns"></a>

### 3.5 Locking Syntax and Examples

- [Adding and Removing Locks](#GAPPS_lockbasics_patterns_addremove)
- [Creating Incremental Locks](#GAPPS_lockbasics_patterns_increment)
- [Creating Locks with Timeouts](#GAPPS_lockbasics_patterns_timeouts)

<a id="GAPPS_lockbasics_patterns_addremove"></a>

#### 3.5.1 Adding and Removing Locks

To add a lock, use a lock command as follows:

```python
iris.lock(lockMode, timeout, lockReference, *subscripts)
```

```objectscript
 LOCK +lockname#locktype :timeout
```

There are different types of locks, each with distinct behaviors. With *lock_mode* or *#locktype*, you can specify the lock variation. Learn more about the lock types available in [Lock Types](#GAPPS_lockbasics_types_summary).

In the above example, you can specify a *timeout*, where *timeout* is the timeout period in seconds. If you specify a timeout, this lock becomes an [Incremental Lock with a Timeout](#GAPPS_lockbasics_ref_lockmodes_incremental). A timeout is an effective way to reduce the risk of [deadlock](#GAPPS_lockbasics_deadlocks). If you specify *timeout* as 0, InterSystems IRIS makes a single attempt to add the lock. In Python, a lock attempt that times out raises `IRISTimeoutError`; in ObjectScript, `$TEST` is set to 0.

> [!TIP]
> Hold locks only as long as necessary. Keeping them too long increases the risk of contention and performance bottlenecks.

**3.5.1.1 Unlocking All Locks**

To remove all locks held by the current process:

```python
 iris.releaseAllLocks()
```

```objectscript
 LOCK
```

For both Python and ObjectScript, these contain no arguments.

Unlocking all locks is not common practice. It is best to release specific locks as soon as possible. Locks are automatically released when their related process ends. Avoid using this in shared processes or servers, as it can remove unrelated locks held by helpers within the same process.

**3.5.1.2 Removing Typed Locks**

To remove a lock of a specific type:

```python
iris.unlock(lock_list, timeout_value=None, locktype=None)
```

```objectscript
 LOCK -lockname#locktype
```

Examples:

```python
# Remove one shared lock on ^G(1)
iris.unlock(['^G(1)'], None, "S")
# Remove one escalating lock on ^G(1)
iris.unlock(['^G(1)'], None, "E")
# Remove one exclusive, non-escalating lock on ^G(1)
iris.unlock(['^G(1)'])
```

```objectscript
 LOCK -^G(1)#"S"   ; removes one shared lock
 LOCK -^G(1)#"E"   ; removes one exclusive escalating lock
 LOCK -^G(1)#"SD"  ; removes one shared lock with deferred unlock
```

<a id="GAPPS_lockbasics_patterns_increment"></a>

#### 3.5.2 Creating Incremental Locks

An incremental lock allows you to apply the same lock multiple times, effectively incrementing the lock count. By default, all locks made in Python are incremental.

To add an incremental lock:

```python
 # Python locks are always incremental; here with 0-second timeout (nonblocking)
iris.lock("", 0, "^Customer", 1234)
```

```objectscript
 LOCK +lockname
```

A process can add multiple incremental locks with the same name; these locks can be of different types or the same type. Learn more about lock types in [Lock Types](#GAPPS_lockbasics_types_summary).

To learn more about incremental locks, see [Incremental Locks](#GAPPS_lockbasics_ref_lockmodes_incremental).

<a id="GAPPS_lockbasics_patterns_timeouts"></a>

#### 3.5.3 Creating Locks with Timeouts

Timeouts specify the duration a process should wait for a lock request to succeed before timing out.

The following are examples of [incremental](#GAPPS_lockbasics_ref_lockmodes_incremental) locks with timeouts:

```python
iris.lock(lock_mode, timeout, ^+lockReference, subscripts)
```

```objectscript
 LOCK +lockname#locktype :timeout
```

Where *timeout* or *:timeout* is the timeout period in seconds. In ObjectScript, the space before the colon is optional. If you specify a timeout as 0, InterSystems IRIS will attempt to add a lock.

> [!NOTE]
> If you try to take a lock on a parent node with a 0 timeout and already have a lock on a child node, the zero timeout is ignored, and an internal 1–second timeout is used instead.

If you're using a timeout argument, you may be advised to build in a check for the value of the `$TEST`; in Python, wrap `iris.lock()` in a “try/except” block and catch `IRISTimeoutError` if the lock cannot be acquired in time. The following shows an example:

```python
try:
    # Try up to 2 seconds to acquire an exclusive, non-escalating lock
    iris.lock("", 2, "^ROUTINE", routinename)
    # ... protected work ...
finally:
    # Release using the same name
    iris.unlock([f'^ROUTINE("{routinename}")'])
```

```objectscript
 Lock +^ROUTINE(routinename):0
 If '$TEST {  Return $$$ERROR("Cannot lock the routine: ",routinename)}
```

<a id="GAPPS_lockbasics_namespaces"></a>

### 3.6 Namespaces and Locking

Locks are typically used to control access to globals. Because a global can be accessed from multiple namespaces, InterSystems IRIS provides automatic cross-namespace locking support. The behavior is automatic and needs no intervention. There are several scenarios to consider when understanding the implications of this:

- Every namespace has one or more default databases, which contain data for persistent classes and any additional globals; this is the *globals database* for this namespace. When you access data (in any manner), InterSystems IRIS retrieves it from this database unless other considerations apply. A given database can serve as the globals database for more than one namespace. See [Example: Multiple Namespaces with the Same Globals Database](#GAPPS_lockbasics_namespaces_same_global).
- A namespace can include mappings that provide access to globals stored in other databases. See [Example: Namespace Uses a Mapped Global](#GAPPS_lockbasics_namespaces_mapped_global).
- A namespace can include subscript level global mappings that provide access to globals partly stored in other databases. See [Example: Namespace Uses a Mapped Global Subscript](#GAPPS_lockbasics_namespaces_mapped_global_subscript).
- Code running in one namespace can use an extended reference to access a global that is not otherwise available in that namespace. See [Example: Extended Global References](#GAPPS_lockbasics_namespaces_references).

Although lock names are intrinsically arbitrary, when you use a lock name that starts with a caret (`^`), InterSystems IRIS provides special behavior appropriate for these scenarios. The following subsections give the details. For simplicity, only exclusive locks are discussed; the logic is similar for shared locks.

<a id="GAPPS_lockbasics_namespaces_same_global"></a>

#### 3.6.1 Example: Multiple Namespaces with the Same Globals Database

While one process holds an exclusive lock with a given lock name, no other process can acquire a lock with that name.

If the lock name starts with a caret, this rule applies to *all* namespaces that use the same globals database as the locked process.

For example, suppose the namespaces `ALPHA` and `BETA` are both configured to use database `GAMMA` as their globals database. The following shows a sketch:

> **Diagram:** ALPHA namespace · BETA namespace · default database · default database · for globals for this · for globals for this · namespace · namespace · GAMMA · database

Then consider the following scenario:

1. In namespace `ALPHA`, process A acquires an exclusive lock named `^MyGlobal(15)`.
2. In namespace `BETA`, process B tries to acquire a lock with the name `^MyGlobal(15)`. This lock command does not return; the process is blocked until process A releases the lock.

In this scenario, the lock table contains only the entry for the lock owned by process A. If you examine the lock table, you will notice that the *Directory* column indicates the *database* to which this lock applies. For example:

> **Figure 1** — image omitted (see PDF page 28)

<a id="GAPPS_lockbasics_namespaces_mapped_global"></a>

#### 3.6.2 Example: Namespace Uses a Mapped Global

If one or more namespaces have global mappings, InterSystems IRIS automatically enforces the lock mechanism across all applicable namespaces. The system automatically creates additional lock table entries when locks are acquired in the non-default namespace.

For example, suppose that namespace `ALPHA` is configured to use database `ALPHADB` as its globals database. Suppose that namespace `BETA` is configured to use a different database (`BETADB`) as its globals database. Namespace `BETA` also includes a global mapping that specifies that `^MyGlobal` is stored in the `ALPHADB` database. The following shows a sketch:

> **Diagram:** ALPHA namespace · BETA namespace · location of · default database · default database · ^MyGlobal · for globals for this · for globals for this · namespace · namespace · BETADB · ALPHADB · database · database

Then consider the following scenario:

1. In namespace `ALPHA`, process A acquires an exclusive lock with the name `^MyGlobal(15)`.

  The lock table contains only the entry for the lock owned by process A. This lock applies to the `ALPHADB` database:

2. In namespace `BETA`, process B tries to acquire a lock with the name `^MyGlobal(15)`. The lock command does not return; the process is blocked until process A releases the lock.

<a id="GAPPS_lockbasics_namespaces_mapped_global_subscript"></a>

**3.6.2.1 Example: Namespace Uses a Mapped Global Subscript**

If one or more namespaces have global mappings that use subscript level mappings, InterSystems IRIS automatically enforces the lock mechanism across all applicable namespaces. The system automatically creates additional lock table entries when locks are acquired in a non-default namespace.

For example, suppose that namespace `ALPHA` is configured to use the database `ALPHADB` as its globals database. Namespace `BETA` uses the `BETADB` database as its globals database.

Also suppose that the namespace `BETA` also includes a subscript-level global mapping so that `^MyGlobal(15)` is stored in the `ALPHADB` database (while the rest of this global is stored in the namespace's default location). The following shows a sketch:

> **Diagram:** ALPHA namespace · BETA namespace · location of · default database · default database · ^MyGlobal(15) · for globals for this · for globals for this · namespace; also · namespace · location of the rest · of ^MyGlobal · BETADB · ALPHADB · database · database

Then consider the following scenario:

1. In namespace `ALPHA`, process A acquires an exclusive lock with the name `^MyGlobal(15)`.

  As with the previous scenario, the lock table contains only the entry for the lock owned by Process A. This lock applies to the `ALPHADB` database (for example, `c:\InterSystems\IRIS\mgr\alphadb`).

2. In namespace `BETA`, process B tries to acquire a lock named `^MyGlobal(15)`. This lock command does not return; the process is blocked until process A releases the lock.

When a non-default namespace acquires a lock, the overall behavior remains the same; however, InterSystems IRIS handles the details slightly differently. Suppose that in namespace `BETA`, a process acquires a lock with the name `^MyGlobal(15)`. In this case, the lock table contains two entries, one for the `ALPHADB` database and one for the `BETADB` database. The process in the `BETA` namespace owns both locks. Releasing the name in BETA removes both entries automatically.

> **Figure 2** — image omitted (see PDF page 30)

When this process releases the lock name `^MyGlobal(15)`, the system automatically removes both locks.

<a id="GAPPS_lockbasics_namespaces_references"></a>

#### 3.6.3 Example: Extended Global References

Code running in one namespace can use an extended reference to access a global that is not otherwise available in that namespace. In this case, InterSystems IRIS adds an entry to the lock table that affects the relevant database. The lock is owned by the process that created it. For example, consider the following scenario. For simplicity, there are no global mappings in this scenario.

1. Process A is running in the `ALPHA` namespace, and this process uses the following command to acquire a lock on a global that is available in the `BETA` namespace:

  ```python
  # Lock ^["beta"]MyGlobal(15) from the current namespace
  iris.lock("", 0, '^["beta"]MyGlobal', 15)
  ```

  ```objectscript
   lock ^["beta"]MyGlobal(15)
  ```

2. Now the lock table includes the following entry:

  Note that this shows only the global name (rather than the reference used to access it). Also, in this scenario, `BETADB` is the default database for the `BETA` namespace.

3. In namespace `BETA`, process B tries to acquire a lock with the name `^MyGlobal(15)`. This lock command does not return; the process is blocked until process A releases the lock.

A process-private global is technically an extended reference, but InterSystems IRIS does not support using a process-private global name as a lock name; you would not need such a lock anyway because, by definition, only one process can access such a global.

<a id="GAPPS_lockbasics_deadlocks"></a>

### 3.7 Avoiding Deadlocks

[Incremental locking](#GAPPS_lockbasics_ref_lockmodes_incremental) is potentially dangerous because it can lead to a situation known as *deadlock*. This situation occurs when two processes each assert an incremental lock on a variable already locked by the other process. Because the attempted locks are incremental, the existing locks are not released. As a result, each process hangs while waiting for the other process to release the existing lock.

As an example:

1. Process A issues this command:

  ```python
   iris.lock("", 0, "^MyGlobal", 15)
  ```

  ```objectscript
   lock +^MyGlobal(15)
  ```

2. Process B issues this command:

  ```python
   iris.lock("", 0, "^MyOtherGlobal", 15)
  ```

  ```objectscript
   lock +^MyOtherGlobal(15)
  ```

3. Process A issues this command:

  ```python
   iris.lock("", 0, "^MyOtherGlobal", 15)
  ```

  ```objectscript
   lock +^MyOtherGlobal(15)
  ```

  This lock command does not return; the process is blocked until process B releases this lock.

4. Process B issues this command:

  ```python
   iris.lock("", 0, "^MyGlobal", 15)
  ```

  ```objectscript
   lock +^MyGlobal(15)
  ```

  This lock command does not return; the process is blocked until process A releases this lock. Process A, however, is blocked and cannot release the lock. Now, these processes are waiting for each other.

Deadlock is considered an application programming error and should be prevented. There are several ways to prevent deadlocks:

- Always include the [timeout](#GAPPS_lockbasics_patterns_timeouts) argument.
- Follow a strict protocol for the order in which you issue incremental lock commands. Deadlocks cannot occur as long as all processes follow the same order for lock names. A simple protocol is to add locks in collating sequence order.
- In ObjectScript, use [simple locking](#GAPPS_lockbasics_ref_lockmodes_simple) rather than incremental locking; that is, do not use the `+` operator. As noted earlier, with simple locking, the **LOCK** command first releases all previous locks held by the process. (In practice, however, simple locking is not often used.)

If a deadlock occurs, you can resolve it by using the Management Portal or the `^LOCKTAB` routine. See [Monitoring Locks](GCM.md#GCM_dashboard_locks).

<a id="GAPPS_lockbasics_SQL"></a>

### 3.8 Locking in SQL and Objects

When you work with InterSystems SQL or persistent classes, you do not need to use the ObjectScript **LOCK** or Python `iris.lock()` command directly because there are alternatives suitable for your use cases. (Internally, these alternatives all use an ObjectScript **LOCK** command.)

- InterSystems SQL provides commands for working with locks. For details, see the [InterSystems SQL Reference](RSQL.md). Similarly, the system automatically performs locking on [**INSERT**](RSQL.md#RSQL_insert), [**UPDATE**](RSQL.md#RSQL_update), and [**DELETE**](RSQL.md#RSQL_delete) operations (unless you specify the %NOLOCK keyword).
- The `%Persistent` class provides a way to control concurrent access to objects, namely, the concurrency argument to `%OpenId()` and other methods of this class. All persistent objects inherit these methods. See [Object Concurrency](GOBJ.md#GOBJ_concurrency).

  The `%Persistent` class also provides the methods `%GetLock()`, `%ReleaseLock()`, `%LockId()`, `%UnlockId()`, `%LockExtent()`, and `%UnlockExtent()`. For details, see the class reference for `%Persistent`.

<a id="GAPPS_lockbasics_seealso"></a>

### 3.9 See Also

- [Locking Examples](#GAPPS_lockexamples) for more detailed examples of locking in practice.
- [LOCK](RCOS.md#RCOS_clock) ObjectScript command reference.
- iris.lock() Python command reference.
- [^$LOCK](RCOS.md#RCOS_slock) (`^$LOCK` is a structured system variable that contains information about locks.)
- [Transaction Processing](#GAPPS_tp)
- [Details of Lock Requests and Deadlocks](#GAPPS_lockreq)
- [Managing the Lock Table](ALOCKTAB.md)
- [Monitoring Locks](GCM.md#GCM_dashboard_locks)

<a id="GAPPS_lockexamples"></a>

## 4 Locking Examples

InterSystems IRIS® data platform provides a lock management system for concurrency control. This page presents examples that demonstrate when and how to use locks to protect data and coordinate activities. For an overview of concepts, see [Locking and Concurrency Control](#GAPPS_lockbasics).

<a id="GAPPS_lockexamples_protecting_data"></a>

### 4.1 Example: Protecting Application Data

Application data in InterSystems IRIS is stored in globals, which can be accessed by many processes simultaneously. Without coordination, simultaneous reads and updates can lead to conflicts or partial changes. Locks provide a way to control access: before an application reads or modifies a piece of data, it can establish one or more locks to prevent other processes from interfering. This guarantees data consistency and predictable behavior. For example:

- When an application needs to read one or more global nodes without allowing other processes to modify their values during the read operation, it uses [shared locks](#GAPPS_lockbasics_types_exclusive_vs_shared) for those nodes.
- When an application needs to modify one or more global nodes without allowing other processes to read them during the modification, it uses [exclusive locks](#GAPPS_lockbasics_types_exclusive_vs_shared) for those nodes.

After the locks are in place, the application performs the read or modification. Once finished, the locks are released so that other processes can proceed.

<a id="GAPPS_lockexamples_simultaneous_activity"></a>

### 4.2 Example: Preventing Simultaneous Activity

Some activities must never run in parallel - think scheduled jobs, batch exports, or maintenance tasks. If two processes start the same routine at the same time, the results can include duplicated work, inconsistent state, or wasted resources. To prevent this, routines coordinate using a lock and a small bit of application state in a global.

For example, consider a routine (`^NightlyBatch`) that must be single-instance. In this pattern, the global records “in-progress” metadata for internal coordination rather than business data.

At a very early stage, the routine:

1. Attempts to acquire an [exclusive lock](#GAPPS_lockbasics_types_exclusive_vs_shared) on a specific global node (for example, `^AppStateData("NightlyBatch")`) with a [timeout](#GAPPS_lockbasics_ref_timeouts).
2. If the lock is acquired, set nodes in a global to record that the routine has been started (as well as any other relevant information); otherwise, exits with a message indicating another instance is already running. For example:

  ```python
  appstate = iris.gref("^AppStateData")
  appstate["NightlyBatch"] = 1
  appstate["NightlyBatch", "user"] = getpass.getuser()
  ```

  ```objectscript
   set ^AppStateData("NightlyBatch")=1
   set ^AppStateData("NightlyBatch","user")=$USERNAME
  ```

Then, at the end of its processing, the same routine would clear the applicable global nodes and release the lock.

The following partial example demonstrates this technique, which is adapted from code that InterSystems IRIS uses internally:

```python
import time
import getpass
import iris
appstate = iris.gref("^AppStateData")
try:
    # Non-blocking attempt (0-second timeout)
    iris.lock("", 0, "^AppStateData", "NightlyBatch")
except Except as e:
    # Guard in case the 'user' node isn't present
    try:
        user = appstate["NightlyBatch", "user"]
    except KeyError:
        user = "unknown"
    print("You cannot run this routine right now.")
    print(f"This routine is currently being run by user: {user}")
else:
    try:
        appstate["NightlyBatch"] = 1
        appstate["NightlyBatch", "user"] = getpass.getuser()
        # Option A: store a UNIX timestamp
        appstate["NightlyBatch", "starttime"] = int(time.time())
        # Option B (IRIS Horolog): appstate["NightlyBatch","starttime"] =
iris.cls("%SYSTEM.Util").Horolog()
        # --- main routine activity ---
        pass
    finally:
        appstate.kill(["NightlyBatch"])
        iris.unlock("", "^AppStateData", "NightlyBatch")
```

```objectscript
  lock ^AppStateData("NightlyBatch"):0
  if '$TEST {
     write "You cannot run this routine right now."
     write !, "This routine is currently being run by user: "_^AppStateData("NightlyBatch","user")
     quit
  }
  set ^AppStateData("NightlyBatch")=1
  set ^AppStateData("NightlyBatch","user")=$USERNAME
  set ^AppStateData("NightlyBatch","starttime")=$h
  //main routine activity omitted from example
  kill ^AppStateData("NightlyBatch")
  lock -^AppStateData("NightlyBatch")
```

<a id="GAPPS_lockexamples_escalating"></a>

### 4.3 Example: Escalating Lock

The following example illustrates when [escalating locks](#GAPPS_lockbasics_types_escalating_vs_nonescalating) are created, how they behave, and how they are removed.

Suppose you have 1000 locks of the form `^MyGlobal(“sales”,”EU”,salesdate)` where *salesdate* represents individual dates. The lock table might look like this:

> **Figure 3** — image omitted (see PDF page 37)

Notice the entries in the **Owner** column. This is the process that owns the lock. For owner 19776, the **ModeCount** column indicates that these are exclusive, escalating locks.

When the same process attempts to acquire an additional lock of the same form, InterSystems IRIS automatically escalates them. It removes the individual locks and replaces them with a single lock at the parent level: `^MyGlobal("sales","EU")`. Now the lock table might look like this:

> **Figure 4** — image omitted (see PDF page 37)

The **ModeCount** column now shows a shared, escalating lock with a count of 1001.

Some key effects of this escalation:

- All child nodes of `^MyGlobal("sales","EU")` are now implicitly locked, following the basic rules for [array locking](#GAPPS_lockexamples_arrays).
- The lock table no longer contains information about which child nodes of `^MyGlobal("sales","EU")` were specifically locked, which affects how you remove locks.

If the same process continues to add more lock names of the form `^MyGlobal("sales","EU",salesdate)`, the lock table increments the lock count on `^MyGlobal("sales","EU")`. The lock table might then look like this:

> **Figure 5** — image omitted (see PDF page 37)

The **ModeCount** column indicates that the lock count for this lock is now 1026.

To remove these locks, your application should continue releasing locks for specific child nodes. For example, suppose that your code removes the locks for `^MyGlobal("sales","EU",salesdate)` where *salesdate* corresponds to any date in 2011 — thus removing 365 locks. The lock table now looks like this:

> **Figure 6** — image omitted (see PDF page 38)

Even though the number of locks is now below the threshold (1000), the lock table does not list individual entries for the child-level locks. The parent node `^MyGlobal("sales","EU")` remains explicitly locked until 661 more child locks are removed.

> [!IMPORTANT]
> There is a subtle point to consider, related to the preceding discussion. It is possible for an application to “release” locks on array nodes that were never locked in the first place, thus resulting in an inaccurate lock count for the escalated lock and possibly releasing it before it is desirable to do so.

For example, suppose that the process locked nodes in `^MyGlobal("sales","EU",salesdate)` for the years 2010 through the present. This would create more than 1,000 locks, and the lock would be escalated, as planned. Suppose that a bug in the application removes locks for the nodes for the year 1970. InterSystems IRIS would permit this action even though those nodes were not previously locked, and it would decrement the lock count by 365. The resulting lock count would not be an accurately reflect the desired locks. If the application then removed locks for other years, the escalated lock could be unexpectedly removed early.

<a id="GAPPS_lockexamples_retryontimeout"></a>

### 4.4 Example: Lock with Retry on Timeout

When you use a timeout with the **LOCK** in ObjectScript or `iris.lock()` in Python, the system will wait for the specified number of seconds before either acquiring the lock or giving up. You can check whether the lock was acquired and choose to retry if needed.

This is useful in cases when you expect temporary contention and want to retry the lock a few times before giving up entirely.

```python
retries = 3
for i in range(retries):
    try:
        iris.lock("", 2, "^MyResource")  # 2-second timeout
    except Exception as e:
        if i == retries - 1:
            raise
        # Lock not acquired - try again
        continue
    else:
        try:
            do_something()
        finally:
            iris.unlock("", "^MyResource")
        break
```

```objectscript
 SET retries = 3
 FOR i=1:1:retries {
    LOCK +^MyResource:2
    IF $TEST {
        ; Lock acquired
        DO DoSomething()
        LOCK -^MyResource
        QUIT
    }
    ; Lock not acquired - try again
 }
```

In either case, you are attempting to acquire the lock with a 2 second timeout. If the lock is not acquired, the code waits and retries up to the specified number of times.

This retry pattern can help reduce the chance of a process failing due to temporary lock contention.

<a id="GAPPS_lockexamples_timed"></a>

### 4.5 Example: Timed Lock

This example demonstrates how to use a [lock with a timeout](#GAPPS_lockbasics_ref_timeouts). The process attempts to acquire a lock on `^a(1)` and waits up to five seconds. If the lock is acquired, the code modifies the global and releases the lock before committing the transaction. If the lock cannot be acquired within the timeout, the transaction is rolled back, and the process exits early.

```python
import iris
from iris import IRISTimeoutError
def timed_lock_example():
    try:
        print("Starting transaction")
        iris.tStart()
        # Attempt to acquire lock on ^a(1) with a timeout of 5 seconds
        iris.lock("", 5, "^a", 1)
        print("Lock acquired. Modifying ^a(1)")
        iris.gref("^a").set([1], 100)
        iris.unlock("", "^a", 1)
        print("Lock released.")
        iris.tCommit()
        print("Transaction committed.")
    except IRISTimeoutError:
        print("Could not acquire lock within timeout. Exiting early.")
        iris.tRollbackOne()
    except Exception as e:
        print(f"Error occurred: {e}")
        iris.tRollbackOne()
```

<a id="GAPPS_lockexamples_arrays"></a>

### 4.6 Example: Locking Arrays and Subnodes

When you lock an array, you can lock either the entire array or one or more nodes in the array. When you lock an array node, other processes are blocked from locking any node that is subordinate to that node. Other processes are also blocked from locking the direct ancestors of the locked node. Though they themselves are not locked, subordinate and direct ancestors of locked nodes are not accessible in this state and are considered implicitly locked. Implicit locks are not included in the [lock table](#GAPPS_lockbasics_ref_locktable) and thus do not affect its size.

The following figure shows an example:

<a id="GENSYM__1"></a>

**Figure 4–1: Arrays in Locking**

> **Figure 7** — image omitted (see PDF page 40)

The InterSystems IRIS lock queuing algorithm queues all locks for the same lock name in the order received, even when there is no direct resource contention. For an example and details, see [Queuing of Array Node Locks](#GAPPS_lockreq_queueing).

<a id="GAPPS_lockexamples_deferred"></a>

### 4.7 Example: Deferred Unlock

This example demonstrates a [deferred unlock](#GAPPS_lockbasics_types_immediate_vs_deferred), which keeps a lock active until the current [transaction](#GAPPS_tp) is committed or rolled back. In this case, the lock on `^a(1)` is released using a deferred unlock, meaning it will remain in place until **TCOMMIT** is called. You can observe this behavior by viewing the lock table while the transaction is still in progress.

> [!NOTE]
> Python does not support I or D lock-type codes.

```objectscript
  TRY {
    TSTART
    LOCK +^a(1)               ; acquire as normal
    WRITE "Lock held. Scheduling deferred unlock.",!
    LOCK -^a(1)#"D"           ; schedule unlock at transaction end
    HANG 10                   ; verify it's still held in the Lock Table
    TCOMMIT                   ; deferred unlock happens here
    WRITE "Transaction committed; lock released.",!
 } CATCH ex {
   WRITE "Error: ", ex.DisplayString(),!
   TROLLBACK
 }
```

<a id="GAPPS_lockexamples_immediate"></a>

### 4.8 Example: Immediate Unlock

This example shows how to use an [immediate unlock](#GAPPS_lockbasics_types_immediate_vs_deferred), which removes the lock as soon as the unlock call is issued, even if the [transaction](#GAPPS_tp) is still in progress. In this case, the lock on `^a(1)` is explicitly released before the transaction ends, as verified by checking the lock table before the commit occurs.

> [!NOTE]
> Python does not support I or D lock-type codes.

```objectscript
 TRY {
  TSTART
  LOCK +^a(1)               ; acquire as normal
  WRITE "Lock acquired. Immediately releasing (inside a transaction).",!
  LOCK -^a(1)#"I"           ; immediate unlock (does not wait for TCOMMIT)
  HANG 10                   ; check Lock Table: ^a(1) is no longer held
  TCOMMIT
 } CATCH ex {
  WRITE "Error: ", ex.DisplayString(),!
  TROLLBACK
 }
```

<a id="GAPPS_locktable"></a>

## 5 Managing the Lock Table

InterSystems IRIS maintains a system-wide, in-memory table that records all current locks and the processes that own them. This table, the *lock table*, is accessible via the Management Portal, where you can view the locks and (in rare cases, if needed) remove them. This topic discusses tools for viewing and managing the [lock table](#GAPPS_lockbasics_ref_locktable) in InterSystems products. (Also see [Monitoring Locks](GCM.md#GCM_dashboard_locks).)

<a id="GAPPS_locktable_intro"></a>

### 5.1 About the Lock Table

As mentioned, InterSystems IRIS maintains an in-memory table that tracks all current locks and the processes that own them. Through the Management Portal, you can view and, when necessary, remove the locks.

The lock table has a configurable maximum size. If the Lock Table exceeds that size, you will receive a message in the messages log notifying you about the capacity being reached. Find out more about this in [*Locking and Concurrency Control*](#GAPPS_lockbasics).

<a id="GAPPS_locktable_viewall"></a>

### 5.2 Viewing Locks in the Lock Table

- [Viewing Locks in the Management Portal](#GAPPS_locktable_viewall_portal)
- [Viewing Locks with ^LOCKTAB](#GAPPS_locktable_viewall_locktab)
- [Viewing Locks Programmatically](#GAPPS_locktable_viewall_programmatic)

<a id="GAPPS_locktable_viewall_portal"></a>

#### 5.2.1 Viewing Locks in the Management Portal

You can view all of the locks currently held or requested (waiting) system-wide using the Management Portal. From the Management Portal, select **System Operation**, select **Locks**, then select **View Locks**. The **View Locks** window displays a list of locks (and lock requests) in alphabetical order by directory (**Directory**) and within each directory in collation sequence by lock name (**Reference**). Each lock is identified by its process id (**Owner**), displays the user name that the operating system gave to the process when it was created (**OS User Name**), and has a **ModeCount** (lock mode and lock increment count). You may need to use the **Refresh** icon to view the most current list of locks and lock requests. For further details on this interface see [Monitoring Locks](GCM.md#GCM_dashboard_locks).

**5.2.1.1 Interpreting ModeCount Values in the Lock Table**

**ModeCount** can indicate a held lock by a specific **Owner** process on a specific **Reference**. The following are examples of **ModeCount** values for held locks:

> [!NOTE]
> Some ModeCount values reflect ObjectScript-specific locking behavior. Python locks are always incremental, so some values have no direct Python equivalent.

| ModeCount | Description |
| --- | --- |
| Exclusive | An exclusive lock, non-escalating (iris.lock("", 0, "^a", 1) in Python<br>or LOCK +^a(1) in ObjectScript). |
| Shared | A shared lock, non-escalating (iris.lock("S", 0, "^a", 1) in Python<br>or LOCK +^a(1)#"S" in ObjectScript). |
| Exclusive e<br>_ | An exclusive escalating lock (iris.lock("E", 0, "^a", 1) in Python or<br>LOCK +^a(1)#"E" in ObjectScript). |
| Exclusive E<br>_ | An exclusive/shared escalated lock, as a result of the number of locks on<br>various nodes of this global exceeding the lock threshold. |
| Shared e<br>_ | A shared escalating lock (iris.lock("SE", 0, "^a", 1) in Python or<br>LOCK +^a(1)#"SE" in ObjectScript). |
| Shared E<br>_ | A shared escalated lock, as a result of the number of locks on various nodes<br>of this global exceeding the lock threshold. |
| Exclusive->Delock | An exclusive lock in a delock state. The lock has been unlocked, but release<br>of the lock is deferred until the end of the current transaction. This can be<br>caused by either a standard unlock (iris.unlock(['^a(1)']) in Python<br>or LOCK -^a(1) in ObjectScript). In ObjectScript, it can also be caused by<br>a deferred unlock (LOCK -^a(1)#"D"). |
| Exclusive,Shared | Both a shared lock and an exclusive lock (applied in any order). Can also<br>specify escalating locks; for example, Exclusive e,Shared e.<br>_ _ |
| Exclusive/n | An incremented exclusive lock (iris.lock("", 0, "^a", 1) in Python<br>(all locks created with Python are incremental by default) or LOCK +^a(1)<br>issued n times in ObjectScript). If the lock count is 1, no count is shown (but<br>see below). Can also specify an incrementing shared lock; for example,<br>Shared/2. |
| Exclusive/n->Delock | An incremented exclusive lock in a delock state. All of the increments of the<br>lock have been unlocked, but release of the lock is deferred until the end of<br>the current transaction.Within a transaction, unlocks of individual increments<br>release those increments immediately; the lock does not go into a delock<br>state until an unlock is issued when the lock count is 1. This ModeCount<br>value, an incremented lock in a delock state, occurs when all prior locks are<br>unlocked by a single operation, either by an argumentless LOCK command<br>or a lock with no lock operation indicator (LOCK ^xyz(1) in ObjectScript). |
| Exclusive/1+1e | Two exclusive locks, one non-escalating, one escalating. Increment counts<br>are kept separately on these two types of exclusive locks. Can also specify<br>shared locks; for example, Shared/1+1e. |
| Exclusive/n,Shared/m | Both a shared lock and an exclusive lock, both with integer increments. |

A held lock **ModeCount** can, of course, represent any combination of shared or exclusive, escalating or non-escalating locks — with or without increments. An Exclusive lock or a Shared lock (escalating or non-escalating) can be in a Delock state.

**ModeCount** can indicate a process waiting for a lock, such as `WaitExclusiveExact`. The following are **ModeCount** values for waiting lock requests:

| ModeCount | Description |
| --- | --- |
| WaitSharedExact | Waiting for a shared lock on exactly the same lock, either held or<br>previously-requested. For example, LOCK +^a(1,2)#"S" or iris.lock("S",<br>5, "^a", 1, 2) is waiting on ^a(1,2). |
| WaitExclusiveExact | Waiting for an exclusive lock on exactly the same lock, either held or<br>previously-requested. For example, LOCK +^a(1,2) or iris.lock("", 5,<br>"^a", 1, 2) is waiting on ^a(1,2). |
| WaitSharedParent | Waiting for a shared lock on the parent of a held or previously-requested lock.<br>For example, LOCK +^a(1)#"S" or iris.lock("S", 5, "^a", 1) is waiting<br>on ^a(1,2). |
| WaitExclusiveParent | Waiting for an exclusive lock on the parent of a held or previously-requested<br>lock. For example, LOCK +^a(1) or iris.lock("", 5, "^a", 1) is waiting<br>on ^a(1,2). |
| WaitSharedChild | Waiting for a shared lock on the child of a held or previously-requested lock.<br>For example, LOCK +^a(1,2)#"S" or iris.lock("S", 5, "^a", 1, 2)<br>is waiting on ^a(1). |
| WaitExclusiveChild | Waiting for an exclusive lock on the child of a held or previously-requested<br>lock. For example, LOCK +^a(1,2) or iris.lock("", 5, "^a", 1, 2) is<br>waiting on ^a(1). |

**ModeCount** indicates the lock (or lock request) that is blocking this lock request. This is not necessarily the same as **Reference**, which specifies the currently held lock that is at the head of the lock queue on which this lock request is waiting. **Reference** does not necessarily indicate the requested lock that is immediately blocking this lock request.

**ModeCount** can indicate other lock status values for a specific **Owner** process on a specific **Reference**. The following are these other **ModeCount** status values:

| ModeCount | Description |
| --- | --- |
| LockPending | An exclusive lock is pending. This status may occur while the<br>server is in the process of granting the exclusive lock.You<br>cannot delete a lock that is in a lock pending state. |
| SharePending | A shared lock is pending. This status may occur while the<br>server is in the process of granting the shared lock.You cannot<br>delete a lock that is in a lock pending state. |
| DelockPending | An unlock is pending. This status may occur while the server<br>is in the process of unlocking a held lock.You cannot delete<br>a lock that is in a lock pending state. |
| Lost | A lock was lost due to network reset. |

Select **Display Owner’s Routine Information** to enable the **Routine** column, which provides the name of the routine that the owner process is executing, prepended with the current line number being executed within that routine.

Select **Show SQL Options**, and then select a namespace from the **Show SQL Table Names for Namespace** list, to enable the **SQL Table Name** column. This column provides the name of the SQL table associated with each process in the selected namespace. If the process is not associated with an SQL table, this column value is empty.

The **View Locks** window cannot be used to remove locks.

<a id="GAPPS_locktable_viewall_locktab"></a>

#### 5.2.2 Viewing Locks with ^LOCKTAB

You can view current lock table entries using the `^LOCKTAB` utility in the `%SYS` namespace.

To display locks in read-only mode, use:

```objectscript
DO View^LOCKTAB
```

This form displays the current contents of the lock table; it does not provide options to modify or delete locks.

You can also use the full utility:

```objectscript
DO ^LOCKTAB
```

This displays the same lock information but also includes administrative commands. For details on deleting locks using this utility, see [*Removing Locks*](#GAPPS_locktable_removelock).

The display includes information about each lock, such as the owning process, lock mode, and any waiting processes. For example:

```
%SYS>DO ^LOCKTAB
                                   Node Name: MYCOMPUTER
                   LOCK table entries at 07:22AM  01/13/2018
                 16767056 bytes usable, 16774512 bytes available.
Entry Process     X#   S# Flg   W# Item Locked
   1) 4900         1               ^["^^c:\intersystems\iris\mgr\"]%SYS("CSP","Daemon")
   2) 4856         1               ^["^^c:\intersystems\iris\mgr\"]ISC.LMFMON("License Monitor")
   3) 5016         1               ^["^^c:\intersystems\iris\mgr\"]ISC.Monitor.System
   4) 5024         1               ^["^^c:\intersystems\iris\mgr\"]TASKMGR
   5) 6796         1               ^["^^c:\intersystems\iris\mgr\user\"]a(1)
   6) 6796        1e               ^["^^c:\intersystems\iris\mgr\user\"]a(1,1)
   7) 6796              2        1 ^["^^c:\intersystems\iris\mgr\user\"]b(1)Waiters: 3120(XC)
   8) 3120         2               ^["^^c:\intersystems\iris\mgr\user\"]c(1)
   9) 2024         1    1          ^["^^c:\intersystems\iris\mgr\user\"]d(1)
Command=>
```

In this display:

- The *X#* column lists exclusive locks held, with the number indicating the lock increment count. The “e” suffix indicates that the lock is defined as [escalating](RCOS.md#RCOS_clock_locktype). The “D” suffix indicates that the lock is in a [delock](RCOS.md#RCOS_clock_locktype) state.
- The *S#* column lists shared locks held, with the number indicating the lock increment count. The “e” suffix indicates that the lock is defined as [escalating](RCOS.md#RCOS_clock_locktype). The “D” suffix indicates that the lock is in a [delock](RCOS.md#RCOS_clock_locktype) state.
- The *Flg* column indicates whether the lock is in a pending state.
- The *W#* column shows the number of processes waiting for the lock.

As shown in the above display, process 6796 holds an incremented shared lock ^b(1). Process 3120 has one lock request waiting for this lock. The lock request is for an exclusive (X) lock on a child (C) of ^b(1).

Enter a question mark (`?`) at the `Command=>` prompt to display help for interpreting the output.

Enter `Q` to exit the utility.

<a id="GAPPS_locktable_viewall_programmatic"></a>

#### 5.2.3 Viewing Locks Programmatically

You can query lock table information programmatically using the `%SYS.LockQuery` class, which lets you read lock table information. The `SYS.Lock` class, available in the `%SYS` namespace, provides related administrative and configuration methods. These queries are useful for identifying lock owners, waiting processes, and potential lock conflicts when diagnosing concurrency issues.

For more information on these classes, see the class reference.

<a id="GAPPS_locktable_removelock"></a>

### 5.3 Deleting Locks

There are multiple ways to remove (delete) locks from the lock table as an administrative action.

> [!IMPORTANT]
> Rather than removing a lock, the best practice is to identify and then terminate the process that created the lock. Removing a lock can have a severe impact on the system, depending on the purpose of the lock.

<a id="GAPPS_locktable_removelock_smp"></a>

#### 5.3.1 Removing Locks in the System Management Portal

To remove (delete) locks currently held on the system, go to the Management Portal, select **System Operation**, select **Locks**, then select **Manage Locks**. For the desired process (**Owner**) click either **Remove** or **Remove All Locks for Process**.

Removing a lock deletes it from the lock table, regardless of lock type or increment level, and makes it available to other processes. For details on how this affects lock state and waiting processes, see [*Locking and Concurrency Control*](#GAPPS_lockbasics).

You can also remove locks using the `SYS.Lock.DeleteOneLock()` and `SYS.Lock.DeleteAllLocks()` methods.

Removing a lock requires WRITE permission. Lock removal is logged in the audit database (if enabled); it is not logged in `messages.log`.

For details on how lock removal affects lock state and queues, see [*Locking and Concurrency Control*](#GAPPS_lockbasics).

<a id="GAPPS_locktable_removelock_locktab"></a>

#### 5.3.2 Removing Locks with ^LOCKTAB

You can remove (delete) locks using the `^LOCKTAB` utility in the `%SYS` namespace.

To access lock removal commands, run:

```objectscript
DO ^LOCKTAB
```

The `^LOCKTAB` utility provides interactive commands for:

- Deleting an individual lock
- Deleting all locks owned by a specified process
- Deleting all locks on the system

Enter a question mark (`?`) at the `Command=>` prompt to display the available commands and their usage.

> [!NOTE]
> You cannot delete a lock that is in a lock pending state, as indicated by the *Flg* column (described in [Viewing Locks with the ^LOCKTAB Utility](#GAPPS_locktable_viewall_locktab)).

For details on how lock removal affects lock behavior and waiting processes, see [*Locking and Concurrency Control*](#GAPPS_lockbasics).

Enter `Q` to exit the utility.

<a id="GAPPS_locktable_seealso"></a>

### 5.4 See Also

- [Locking and Concurrency Control](#GAPPS_lockbasics)
- [Details of Lock Requests and Deadlocks](GCOS.md#GCOS_lockrequests)

<a id="GAPPS_lockreq"></a>

## 6 Details of Lock Requests and Deadlocks

This page provides detailed information on how [lock](#GAPPS_lockbasics) requests are handled in InterSystems IRIS® data platform, as well as a detailed look at deadlock scenarios.

<a id="GAPPS_lockreq_locknode"></a>

### 6.1 Waiting Lock Requests

When a process holds an [exclusive lock](#GAPPS_lockbasics_types_exclusive_vs_shared), it causes a wait condition for any other process that attempts to acquire the same lock, or a lock on a higher level node or lower level node of the held lock. When locking subscripted globals (array nodes), it is important to make the distinction between what you lock and what other processes can lock:

- *What you lock*: you only have an explicit lock on the node you specify, not its higher or lower level nodes. For example, if you lock `^student(1,2)` you only have an explicit lock on `^student(1,2)`. You cannot release this node by releasing a higher level node (such as `^student(1)`) because you don’t have an explicit lock on that node. You can, of course, explicitly lock higher or lower nodes in any sequence.
- *What they can lock*: the node that you lock bars other processes from locking that exact node or a higher or lower level node (a parent or child of that node). They cannot lock the parent `^student(1)` because to do so would also implicitly lock the child `^student(1,2)`, which your process has already explicitly locked. They cannot lock the child `^student(1,2,3)` because your process has locked the parent `^student(1,2)`. These other processes wait on the lock queue in the order specified. They are listed in the lock table as waiting on the highest level node specified ahead of them in the queue. This may be a locked node, or a node waiting to be locked.

For example:

1. Process A acquires an exclusive lock on `^student(1,2)`.
2. Process B attempts to lock `^student(1)`, but is barred. This is because if Process B acquired a lock on`^student(1)`, it would also (implicitly) lock `^student(1,2)`, but Process A holds an exclusive lock on `^student(1,2)`. The [lock table](#GAPPS_locktable) lists it as WaitExclusiveParent `^student(1,2)`.
3. Process C attempts to lock `^student(1,2,3)`, but is barred. The lock table lists it as WaitExclusiveParent `^student(1,2)`. Since Process A holds a lock on `^student(1,2)`, it implicitly holds a lock on `^student(1,2,3)`. However, because Process C is lower in the queue than Process B, Process C must wait for Process B to lock and then release `^student(1)`.
4. Process A acquires an exclusive lock on`^student(1,2,3)`. The waiting locks remain unchanged.
5. Process A acquires an exclusive lock on `^student(1)`. The waiting locks change:
  - Process B is listed as WaitExclusiveExact `^student(1)`. Process B is waiting to lock the exact lock (`^student(1)`) that Process A holds.
  - Process C is listed as WaitExclusiveChild `^student(1)`. Process C is lower in the queue than Process B, so it is waiting for Process B to lock and release its requested lock. Then Process C will be able to lock the child of the Process B lock. Process B, in turn, is waiting for Process A to release `^student(1)`.
6. Process A unlocks `^student(1)`. The waiting locks change back to WaitExclusiveParent `^student(1,2)`. (Same conditions as steps 2 and 3.)
7. Process A unlocks `^student(1,2)`. The waiting locks change to WaitExclusiveParent `^student(1,2,3)`. Process B is waiting to lock `^student(1)`, the parent of the current Process A lock `^student(1,2,3)`. Process C is waiting for Process B to lock then unlock `^student(1)`, the parent of the `^student(1,2,3)` lock requested by Process C.
8. Process A unlocks `^student(1,2,3)`. Process B acquires an exclusive lock on `^student(1)`. Process C is now barred by Process B. Process C is listed as WaitExclusiveChild `^student(1)`. Process C is waiting to lock `^student(1,2,3)`, the child of the current Process B lock.

<a id="GAPPS_lockreq_queueing"></a>

### 6.2 Queuing of Array Node Lock Requests

The basic queuing algorithm for array locks is to queue lock requests for the same resource strictly in the order received, even when there is no direct resource contention. This is illustrated in the following example, in which three processes request locks on the same global array in the sequence shown:

```python
# Process A
iris.lock("", 10, "^x", 1, 1)
# Process B
iris.lock("", 10, "^x", 1)
# Process C
iris.lock("", 10, "^x", 1, 2)
```

```objectscript
 // Process A
 LOCK ^x(1,1)
 // Process B
 LOCK ^x(1)
 // Process C
 LOCK ^x(1,2)
```

The status of these requests is as follows:

- Process A holds a lock on `^x(1,1)`.
- Process B cannot lock `^x(1)` until Process A releases its lock on `^x(1,1)`.
- Process C is also blocked, but not by Process A’s lock. Instead, Process C waits because Process B is already queued to lock `^x(1)`, which would implicitly lock `^x(1,2)`.

This approach is designed to speed the next job in the sequence after the one holding the lock. Allowing Process C to jump Process B in the queue would speed Process C, but could unacceptably delay Process B, especially if there are many jobs like Process C.

The exception to the general rule that requests are processed in the order received is that a process holding a lock on a parent node is immediately granted any requested lock on a child of that node. For example, consider the following extension of the previous example:

```python
# Process A
iris.lock("", 10, "^x", 1)
# Process B
iris.lock("", 10, "^x", 1)
# Process C
iris.lock("", 10, "^x", 1, 2)
# Process A
iris.lock("", 10, "^x", 1, 2)
```

```objectscript
 // Process A:
 LOCK +^x(1)
 // Process B
 LOCK +^x(1)
 // Process C
 LOCK +^x(1,2)
 // Process A
 LOCK +^x(1,2)
```

In this case, Process A is immediately granted the requested lock on `^x(1,2)`, ahead of both Process B and Process C, because it already holds a lock on `^x(1)`.

> [!NOTE]
> This process queuing algorithm applies to all subscripted lock requests. However, releasing a nonsubscripted lock while both nonsubscripted and subscripted lock requests are waiting is a special case in which the next lock granted is unpredictable and may not follow the normal process queue.

For example, in ObjectScript, this situation can occur when releasing `LOCK ^x` while `LOCK +^x` and `LOCK` `+^x(1,1)` requests are waiting.

<a id="GAPPS_lockreq_ecp"></a>

### 6.3 ECP Local and Remote Lock Requests

When releasing a lock, an ECP client may donate the lock to a local waiter in preference to waiters on other systems in order to improve performance. The number of times this is allowed to happen is limited in order to prevent unacceptable delays for remote lock waiters.

<a id="GAPPS_lockreq_deadlock"></a>

### 6.4 Avoiding Deadlock

Requesting an exclusive lock while holding an existing shared lock is potentially dangerous because it can lead to a situation known as a deadlock. A deadlock occurs when two processes each request an exclusive lock on a resource that is already locked as a shared lock by the other process. As a result, each process waits indefinitely for the other process to release its shared lock.

Both ObjectScript and Python applications can encounter this situation when processes retain shared locks while requesting incompatible locks. The following ObjectScript example illustrates the simplest deadlock scenario (numbers indicate the sequence of operations):

| Process A | Process B |
| --- | --- |
| 1. LOCK ^a(1)#"S"<br>Process A acquires shared lock. |  |
|  | 2. LOCK ^a(1)#"S"<br>Process B acquires shared lock. |
| 3. LOCK +^a(1)<br>Process A requests exclusive lock and waits for Pro-<br>cess B to release its shared lock. |  |
|  | 4. LOCK +^a(1)<br>Process B requests exclusive lock and waits for Pro-<br>cess A to release its shared lock. Deadlock occurs. |

This is the simplest form of deadlock. Deadlock can also occur when a process is requesting a lock on the parent node or child node of a held lock.

To prevent this type of deadlock, do not retain the shared lock while requesting the exclusive lock. In ObjectScript, requesting the exclusive lock without the plus sign releases the existing shared lock before requesting the new lock, preventing the deadlock shown above.

The following ObjectScript example demonstrates this behavior; both processes release their prior locks when requesting an exclusive lock to avoid deadlock (numbers indicate the sequence of operations). Note which process acquires the exclusive lock:

| Process A | Process B |
| --- | --- |
| 1. LOCK ^a(1)#"S"<br>Process A acquires shared lock. |  |
|  | 2. LOCK ^a(1)#"S"<br>Process B acquires shared lock. |
| 3. LOCK ^a(1)<br>Process A releases shared lock, requests exclusive<br>lock, and waits for Process B to release its shared<br>lock. |  |
|  | 4. LOCK ^a(1)<br>Process B releases shared lock and requests exclu-<br>sive lock. Process A immediately acquires its<br>requested exclusive lock. Process B waits for Process<br>A to release its shared lock. |

Another way to avoid deadlocks is to ensure that all processes acquire and release locks in a consistent order. For example, all processes can acquire and release locks in collating-sequence order.

To minimize the impact of a deadlock, specify a timeout when requesting a lock. In ObjectScript, for example, **LOCK** **+^a(1):10** waits up to 10 seconds before timing out. Python applications should likewise specify an appropriate timeout when calling `iris.lock()`, for example **iris.lock("", 10, "^a", 1)**.

If a deadlock occurs, you can resolve it by using the Management Portal or the [`^LOCKTAB` utility](ALOCKTAB_locktab.md) to remove one of the locks in question. From the Management Portal, open the **Manage Locks** window, and then select the **Remove** option for the deadlocked process.

<a id="GAPPS_lockreq_seealso"></a>

### 6.5 See Also

- [Locking and Concurrency Control](#GAPPS_lockbasics)
- [Managing the Lock Table](#GAPPS_locktable)
