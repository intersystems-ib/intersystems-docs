---
id: ACMF
title: Automating Configuration of InterSystems IRIS with Configuration Merge
product: IRISForHealth
version: 2026.3
release: Version 2025.1
doc_date: 2025-09-19
pages: 24
source_pdf: PDF/pdfs.zip!pdfs/pdfs/ACMF.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=ACMF"
stale_release: true
generated_by: pdf2md.py 1.0.0
---

# Automating Configuration of InterSystems IRIS with Configuration Merge

## Contents

- [1 Configuration Merge](#ACMF_what)
- [2 InterSystems IRIS Configuration](#ACMF_cpf)
- [3 Configuration Merge File](#ACMF_cmf)
- [4 Merge Actions](#ACMF_actions)
- [5 Configuration Merge Uses](#ACMF_why)
- [6 Configuration Merge in Deployment](#ACMF_deploy)
  - [6.1 Deploying an InterSystems IRIS Container with a Merge File](#ACMF_deploy_container)
  - [6.2 Installing InterSystems IRIS from a Kit with a Merge File](#ACMF_deploy_kit)
  - [6.3 Using a Merge File when Deploying with the InterSystems Kubernetes Operator](#63-using-a-merge-file-when-deploying-with-the-intersystems-kubernetes-operator)
- [7 Reconfigure an Existing Instance Using Configuration Merge](#7-reconfigure-an-existing-instance-using-configuration-merge)
- [8 Managing Configuration Changes](#ACMF_iris_customizing_reapplication)
- [9 Useful Parameters in Automated Deployment](#ACMF_iris_customizing_useful)
  - [9.1 Update Parameters](#ACMF_iris_customizing_useful_update)
  - [9.2 Action Parameters](#ACMF_iris_customizing_useful_action)
  - [9.3 Create, Modify and Delete Security Objects](#ACMF_iris_customizing_useful_action_security)
  - [9.4 Create, Modify, and Delete Database Objects](#ACMF_iris_customizing_useful_db)
  - [9.5 Deploy a Distributed Cache Cluster (Nonmirrored)](#ACMF_iris_customizing_useful_ecp)
  - [9.6 Mirror the Cluster’s Data Server](#ACMF_iris_customizing_useful_mirror)

This document explains how to use configuration merge to deploy or reconfigure InterSystems IRIS® data platform.

<a id="ACMF_what"></a>

## 1 Configuration Merge

The configuration merge feature lets you make as many changes as you wish to the configuration of any InterSystems IRIS instance in a single operation. To use it, you simply record the changes you want to make in a declarative configuration merge file and apply that file to the instance, when it is deployed or at any later point. Configuration merge can easily be used to automatically deploy multiple instances with varying configurations from the same container image or kit, as well as to simultaneously reconfigure multiple running instances, enabling automated reconfiguration of clusters or other multi-instance deployments. Configuration merge can be used in deployment of any InterSystems IRIS instance, containerized or locally installed, on any supported UNIX® or Linux platform, including Linux cloud nodes. You can reconfigure running instances using configuration merge on both UNIX/Linux and Windows platforms.

For examples of configuration merge files used to deploy containers, see [Useful Parameters in Automated Deployment](#ACMF_iris_customizing_useful). The [*Configuration Parameter File Reference*](RACS.md) contains a comprehensive description of all InterSystems IRIS configuration parameters.

<a id="ACMF_cpf"></a>

## 2 InterSystems IRIS Configuration

The configuration of an InterSystems IRIS instance is determined by a file in its installation directory named `iris.cpf`, which contains configuration parameters as name/value pairs. Every time the instance starts, including for the first time after it is deployed, it reads this *configuration parameter file*, or CPF, to obtain the values for these settings. This allows you to reconfigure an instance at any time by modifying its CPF and then restarting it.

For example, the [`globals`](RACS.md#RACS_globals) setting in the `[config]` section of the CPF determines the size of the instance’s database cache. The setting in the CPF of a newly installed instance specifies an initial cache size equal to 25% of total system memory, which is not intended for production use. To change the size of the database cache, you can open the instance’s CPF in any text editor and specify the desired cache size as the value of `globals`, then restart the instance. Most parameters can be changed using other methods; for example, you can also modify the value of `globals` [using the Management Portal](GSA.md#GSA_config_system_startup_caches) or using the methods in the persistent class Config.config. Updating an instance’s CPF, however, is the only general mechanism that lets you make multiple configuration changes to an instance in a single operation and automate the simultaneous configuration of multiple instances.

For an overview of the use and contents of the CPF, see the [*Configuration Parameter File Reference*](RACS.md#RACS_cpf_overview).

<a id="ACMF_cmf"></a>

## 3 Configuration Merge File

A *configuration merge file* is a partial CPF that contains any desired subset of InterSystems IRIS configuration parameters and values. When a merge file is applied to an instance with configuration merge, those settings are merged into the instance’s CPF, replacing the values, as if you had edited the CPF and changed the values manually. If a parameter in the merge file is not present in the original CPF, it is simply added in the appropriate place.

For example, the data and compute nodes in a [sharded cluster](GSCALE.md#GSCALE_sharding) typically require with a database cache that is much larger than that generally configured for other purposes, and have more shared memory configured as well. To configure an instance to have a larger database cache and more shared memory when deployed, or to reconfigure an existing instance this way, you can apply a configuration merge file that includes the [`globals`](RACS.md#RACS_globals) parameter (which specifies the size of the database cache) and the [`gmheap`](RACS.md#RACS_gmheap) parameter (which specifies the amount of shared memory) with the desired values; these replace the default values in the CPF of the instance. The following illustrates the use of a merge file to update both the parameters when deploying an instance:.

<a id="GENSYM__1"></a>

***Figure 1: Merge File Updates Memory Settings During Deployment***

`default iris.cpf` `merge file` `deployed iris.cpf`

`[ConfigFile]...` `[config]...` `[ConfigFile]...`

<a id="ACMF_actions"></a>

## 4 Merge Actions

In addition to changing the values of configuration parameters, configuration merge can create, modify, and delete dozens of different InterSystems IRIS objects, such as namespaces and databases; users, roles, and resources; and mirrors and mirror members. This is done using the parameters in the [`[Actions]`](RACS.md#RACS_actions) section, which is valid only in a merge file and does not appear in (and cannot be added to) an instance’s CPF. For example, to add a global mapping to an instance, you would include in the merge file an `[Actions]` section containing the `CreateMapGlobal` parameter. The parameters in this section, which create, modify, and delete system objects, are sometimes called *action parameters*, to distinguish them from those that update parameter values, which are known as *update parameters*.

Action parameters can be used to manage objects on both new and existing instances. The operations specified by action parameters are idempotent, meaning that they are executed only if they would result in a change. More specifically:

- A Create action is not executed if the specified object exists.
- A Modify action is not executed if the specified object does not exist. (If the object exists but the action does not add to/modify the properties of the object, the action is executed but to no effect.)
- A Delete action is not executed if the specified object does not exist.
- A Config action is not executed if the object exists *and* the action does not add to/modify the properties of that object; if the object does not exist, *or* it exists and the action adds to/modifies its properties, the action is executed.

Action parameters are very useful in [deployment](#ACMF_iris_customizing_useful), for example to [configure several deployed instances as a mirror](#ACMF_iris_customizing_useful_mirror) using the `ConfigMirror` action and the `MirrorSetName` and `MirrorDBName` properties of the `CreateDatabase` action, enabling the new mirror to be fully operational, with mirrored databases in place, immediately following deployment. On the other hand, when used in [reconfiguring an existing instance](#ACMF_reconfig) with the **iris merge** command, action parameters can enable you to immediately make changes that would otherwise require a [Management Portal](GSA.md#GSA_using_portal) procedure or a class method call; notable examples are adding an arbiter to an existing mirror with adding a new database to an existing mirror using the `MirrorSetName` and `MirrorDBName` properties of the `ModifyDatabase` action, , which must be done on the running primary instance.

The operations performed by action parameters are effected by calling methods of classes in the `Config` and `Security` classes and in the `SYS.Database` and `%SYSTEM.SQL.Security` classes, as well as two SQL commands.

For examples of the use of action parameters, see [Useful Parameters in Automated Deployment](#ACMF_iris_customizing_useful).

For the list of available action parameters, see [[Actions] Parameter Reference](RACS.md#RACS_actions).

<a id="ACMF_why"></a>

## 5 Configuration Merge Uses

There are two primary uses for configuration merge:

- Configuring multi-instance topologies and stand-alone instances during [deployment](#ACMF_deploy)
- [Reconfiguring](#ACMF_reconfig) deployed multi-instance topologies and stand-alone instances

Regardless of the specific application of the configuration merge feature, InterSystems recommends keeping the merge files involved under version control to provide a record of all configuration changes, from deployment forward, over the life of an instance or a multi-instance topology.

When you incorporate configuration merge into your automated deployment or reconfiguration process, you can update the process by simply updating the merge files applied. Even in the case of individual instances used for purposes such as development and testing, users can be required get the latest version of the appropriate merge file before deploying or reconfiguring an instance, ensuring that its configuration matches a central specification. With version control, they can even return to an older configuration by selecting a previous version of the merge file.

<a id="ACMF_deploy"></a>

## 6 Configuration Merge in Deployment

Applying a configuration merge file during deployment lets you modify the default configurations of the deployed instance before it starts for the first time. This enables you to deploy containers with varying configurations from the same image, or install differently-configured instances from the same kit, directly into a multi-instance topology, rather than having to configure the instances into the desired topology after deployment. For example, in automated containerized deployment of a [sharded cluster with compute nodes](GSCALE.md#GSCALE_sharding_options_qs), you can apply different merge files for data node 1, the remaining data nodes, and the compute nodes in that order, as shown in the following illustration; when all of the instances are up and running, so is the sharded cluster.

<a id="GENSYM__2"></a>

***Figure 2: Automated Deployment of a Sharded Cluster Using Configuration Merge***

> **Diagram:** compute nodes · 3 · InterSystems... · configuration merge fi... · node 1 · 2 · 1 · data node 1 · remaining data nodes

> **Figure 1** — image omitted (see PDF page 8)

> **Figure 2** — image omitted (see PDF page 8)

> **Figure 3** — image omitted (see PDF page 8)

> **Figure 4** — image omitted (see PDF page 8)

> **Figure 5** — image omitted (see PDF page 8)

> **Figure 6** — image omitted (see PDF page 8)

> **Figure 7** — image omitted (see PDF page 8)

> **Figure 8** — image omitted (see PDF page 8)

> **Figure 9** — image omitted (see PDF page 8)

> **Figure 10** — image omitted (see PDF page 8)

> **Figure 11** — image omitted (see PDF page 8)

> **Figure 12** — image omitted (see PDF page 8)

> **Figure 13** — image omitted (see PDF page 8)

> **Figure 14** — image omitted (see PDF page 8)

> **Figure 15** — image omitted (see PDF page 8)

> **Figure 16** — image omitted (see PDF page 8)

In similar fashion, when deploying a [mirror](GHA.md#GHA_mirror_set_components), you would apply different configuration merge files for the primary, backup, and async members. Even a mirrored sharded cluster is easily deployed using this approach.

Activating configuration merge during deployment requires only that the location of the merge file be specified by the environment variable `ISC_CPF_MERGE_FILE`, or by the field used for that purpose in the InterSystems Kubernetes Operator (IKO). For example, in manual or scripted deployment:

```
ISC_CPF_MERGE_FILE=/home/user/mergefiles/cmf_090821.cpf
```

The specific manner in which you specify the merge file depends on the deployment mechanism you are using and whether the instance is containerized or noncontainerized.

- [Deploying an InterSystems IRIS container](#ACMF_deploy_container)
- [Installing InterSystems IRIS from a kit](#ACMF_deploy_kit)
- [Deploying with the InterSystems Kubernetes Operator](#ACMF_deploy_iko)

<a id="ACMF_deploy_container"></a>

### 6.1 Deploying an InterSystems IRIS Container with a Merge File

When deploying an InterSystems IRIS container, the environment variable and merge file can be included in the following ways:

- Include them in the script or `docker-compose.yml` file you are using for deployment.

  In the following sample deployment script, the merge file specified by `ISC_CPF_MERGE_FILE`, as well as the license key, are staged on the external volume specified for durable %SYS by `ISC_DATA_DIRECTORY` so they are accessible inside the container.

  ```
  #!/bin/bash
  # script for quick demo and quick InterSystems IRIS image testing
  # Definitions to toggle_________________________________________
  container_image="intersystems/iris:latest-em"
  # the docker run command
  docker run -d
    -p 9091:1972
    -v /data/durable263:/durable
    -h iris
    --name iris
    --cap-add IPC_LOCK
    --env ISC_DATA_DIRECTORY=/durable/irisdata
    --env ISC_CPF_MERGE_FILE=/durable/merge/CMF.cpf
    $container_image
    --key /durable/key/iris.key
  ```

> [!NOTE]
> The image tags shown in this document are examples only. Please go to the [InterSystems Container Registry](https://containers.intersystems.com/contents) (ICR) to browse current repositories and tags.

  This sample `docker-compose.yaml` file contains the same elements as the deployment script.

  ```
  version: '3.2'
  services:
    iris:
      image: intersystems/iris:latest-em
      command: --key /durable/key/iris.key
      hostname: iris
      ports:
      # 1972 is the superserver default port
      - "9091:1972"
      volumes:
      - /data/durable263:/durable
      environment:
      - ISC_DATA_DIRECTORY=/durable/irisdata
      - ISC_CPF_MERGE_FILE=/durable/merge/CMF.cpf
  ```

- Include the merge file in the container image and the environment variable in the script or Docker compose file used in deployment.

  When creating a custom InterSystems IRIS container image by starting with an InterSystems IRIS image from InterSystems and adding your own code and dependencies, you can execute the **iris merge** command in the Dockerfile to reconfigure the InterSystems IRIS instance contained in the image. For example, you can run the **iris merge** command with a merge file with [`[Actions]` parameters](#ACMF_actions) to add namespaces and databases to the instance, which will then be present on the instance in every container created from your custom image. This method is explained and illustrated in [Creating InterSystems IRIS Images](ADOCK_iris_creating.md) in *Running InterSystems Products in Containers.*

  If you want the containerized instances to continue to use the merge file you placed in the container, you can set `ISC_CPF_MERGE_FILE` in your script or compose file to the location of this file. You can also run an additional, separate merge during deployment using a merge file positioned on the durable SYS volume, as illustrated above; if you plan to do this, add a command in the Dockerfile to remove the included merge file after it has been applied to the instance.

For examples of use cases for automated deployment using configuration merge, see [Useful parameters in automated deployment](#ACMF_iris_customizing_useful).

<a id="ACMF_deploy_kit"></a>

### 6.2 Installing InterSystems IRIS from a Kit with a Merge File

To apply a merge file when installing InterSystems IRIS from a kit, manually or in a script, you must separate installation from startup, using the steps below.

On UNIX® or Linux system:

1. Install the instance without starting it by preceding the [**irisinstall**](GIUNIX.md#GIUNIX_install_irisinstall) or [**irisinstall_silent**](GIUNIX.md#GIUNIX_unattended_before) script with the `ISC_PACKAGE_STARTIRIS` parameter, as follows:

  ```
  ISC_PACKAGE_INSTANCENAME="IRIS27" ISC_PACKAGE_STARTIRIS="N" /tmp/iriskit/irisinstall
  ```

2. Start the instance with the [**iris start** command](GSA.md#GSA_using_instance_control), preceding it with the `ISC_CPF_MERGE_FILE` variable, as follows:

  ```
  ISC_CPF_MERGE_FILE=/tmp/iriskit/CMF/merge.cpf iris start IRIS27
  ```

On a Windows system:

1. Install and start the instance, for example:

  ```
  IRIS-2023.2.0.227.0-win_x64.exe /instance IRIS27 INSTALLDIR=C:\InterSystems\IRIS27
  ```

2. When the instance is fully started, use the **iris merge** command (as described in [Reconfigure an existing instance using configuration merge](#ACMF_reconfig)) to apply your merge file:

  ```
  iris merge IRIS27 C:\InterSystems\IRIS27\merge.cpf
  ```

<a id="ACMF_deploy_iko"></a>

### 6.3 Using a Merge File when Deploying with the InterSystems Kubernetes Operator

[Kubernetes](https://kubernetes.io/docs/concepts/overview/what-is-kubernetes/) is an open-source orchestration engine for automating deployment, scaling, and management of containerized workloads and services. The [InterSystems Kubernetes Operator](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=AIKO) (IKO) extends the Kubernetes API with the *IrisCluster* custom resource, which can be deployed as an InterSystems IRIS sharded cluster, distributed cache cluster, or standalone instance (all optionally mirrored) on any Kubernetes platform. The IKO also adds InterSystems IRIS-specific cluster management capabilities to Kubernetes, enabling automation of tasks like adding nodes to a cluster, which you would otherwise have to do manually by interacting directly with the instances.

When deploying with the IKO, you use a Kubernetes [ConfigMap](https://kubernetes.io/docs/concepts/configuration/configmap/) to integrate one or more merge files into the deployment process. For detailed information, see [Create configuration files and provide a config map for them](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=AIKO_clusterdef_configSource) in *Using the InterSystems* *Kubernetes Operator*.

<a id="ACMF_reconfig"></a>

## 7 Reconfigure an Existing Instance Using Configuration Merge

By automating application of the same merge file to multiple running instances, you can simultaneously reconfigure all of those instances in the same way, applying the same set of configuration changes across your application or cluster. You can avoid updating settings that may have been customized on a per-instance basis and should not be modified simply by omitting these from the merge file, while including only those you know it is safe and desirable to change. A single automated program can of course apply different merge files to different groups of instances (such as different mirror member or cluster nodes types) as described in the previous section.

Applying all configuration changes with a merge file helps you streamline the process of making changes and maintain greater control over the instance’s configuration. Rather than making numerous individual changes from the Terminal, on multiple pages of the [Management Portal](GSA.md#GSA_using_portal), or by editing an instance’s CPF manually, you can execute all the changes at once using identical syntax in a merge file. By keeping your merge files under version control, you ensure the availability of configuration history and the option of restoring a previous configuration.

The **iris merge** command, which can be used on both UNIX/Linux and Windows systems, applies a merge file to a running instance. For Windows operating systems, it requires OS authentication to execute. It is executed as follows:

```
iris merge instance [merge-file] [target-CPF]
```

where:

- *instance* is the name of the InterSystems IRIS instance.
- *merge-file* is the absolute or relative path to the merge file, including the filename. If *merge*-*file* is not specified, the value of the `ISC_CPF_MERGE_FILE` environment variable is used, if it is set.
- *target-CPF* is the absolute or relative path to the active CPF for instance *instance*, which is assumed to be named `iris.cpf`. If *target-CPF* is not specified, the defaults are as follows:
  - For noncontainerized instances, the `iris.cpf` file located in the directory specified by the `ISC_PACKAGE_INSTALLDIR` environment variable, if it is set. For most existing instances, this variable is not set, and you must explicitly specify the location of the target CPF.
  - For containerized instances, the `iris.cpf` file located in the directory specified by the `ISC_DATA_DIRECTORY` environment variable or, if it is not set (because durable %SYS is not in use), the `ISC_PACKAGE_INSTALLDIR` environment variable, which is always set in an InterSystems IRIS container.
  - If the environment variables `ISC_DATA_DIRECTORY` and `ISC_PACKAGE_INSTALLDIR` are not set and *target-CPF* is not specified, InterSystems IRIS checks for the location of *target-CPF* in the operating system registry.

No merge is performed if:

- The specified merge file is not present, or the *merge-file* argument is omitted and `ISC_CPF_MERGE_FILE` does not exist.
- There is no CPF in the specified target location or all three of the following conditions: 1) the target location is not specified, 2) neither `ISC_DATA_DIRECTORY` or `ISC_PACKAGE_INSTALLDIR` exist and 3) the operating system registry does not have the path for *target-CPF* defined.

After entering the command, an InterSystems IRIS terminal prompts for you to supply a username and password (if OS authentication is not enabled). Only once authentication succeeds does the command complete execution. On an unsuccessful merge, the terminal indicates which line the merge failed on and you can press any key to close the window. On a successful merge, the success message displays for three (3) seconds before the window closes automatically.

Some changes merged into a CPF will not take effect immediately, but require a restart. For example, a change in the value of the [`gmheap`](RACS.md#RACS_gmheap) parameter, which determines the size of the instance’s shared memory heap, does not take effect until the instance is restarted. When your merge file contains one or more such parameters, you may need to apply the merge file as part of a restart, as in the following sample script excerpt:

```
# restart instance with  the necessary parameters (all on one line)
sudo ISC_CPF_MERGE_FILE=/net/merge_files/config_merge.cpf iris stop IRIS restart
```

On the other hand, applying a merge file with the **iris merge** command lets you immediately change settings that do not require a restart, including those that *cannot* be set during instance startup; an example, as noted in [Can configuration merge customize more than the configuration?](#ACMF_actions), is adding a database to an existing mirror.

> [!IMPORTANT]
> When a container is deployed with configuration merge (as described in [Deploying an InterSystems IRIS container with a merge file](#ACMF_deploy_container)), the merge file specified by `ISC_CPF_MERGE_FILE` (which is persistent in the container) is continuously monitored for updates as long as the container is running, with updates immediately merged by an **iris merge** command when they occur. This means that you can update the configuration of a containerized instance at any time by updating its merge file, making it easier to automate reconfiguration of containerized instances and clusters.

<a id="ACMF_iris_customizing_reapplication"></a>

## 8 Managing Configuration Changes

In addition to the use of configuration merge in deployment or with an existing instance through the **iris merge** command or during a restart, an instance’s CPF can be altered using the [Management Portal](GSA.md#GSA_using_portal), the `Config.*` classes, or a text editor. These methods are generally used for modifying individual settings on individual instances as needed, rather than reconfiguring multiple instances. If you use configuration merge to automatically deploy and/or reconfigure multiple instances, the strongly recommended best practice is to *confine all configuration changes to this method* — even when this means, for example, using **iris merge** merge to change just one or two parameters on one instance. That way, assuming you version and store the merge files you employ, you can maintain a record of the configuration of each instance through time and avoid the possibility of configuration merge overwriting changes made by other means.

In a container, the potential for the latter is very great due to the continuous monitoring and merging of the merge file identified by the `ISC_CPF_MERGE_FILE` variable, as described in the previous section. This allows you to use configuration merge and a central repository of merge files to apply further changes to existing instances simply by updating their merge files at any time. However, if the configuration parameters included in the merge file have been changed on the instance in the container by another method since deployment, the update merge can erase those changes, of which there may not be any record. Confining all configuration changes to configuration merge avoids this. (If the merge file does not exist, startup displays an error message and continues.)

If you do not confine changes to configuration merge, you can avoid the possibility of configuration merge making unwanted changes by including in your automation (using, for example, the [**iris-main --after**](ADOCK_iris_iscmain.md) option) the scripting of either or both of the following after instance startup:

- The deletion of the `ISC_CPF_MERGE_FILE` environment variable in each deployed container. (If the merge file does not exist, startup displays an error message and continues.)
- The replacement of the merge file in each container with an empty file.

<a id="ACMF_iris_customizing_useful"></a>

## 9 Useful Parameters in Automated Deployment

The configuration merge feature can be used to update any combination of settings in an instance’s CPF and execute certain operations on the instance as specified in the [`[Actions]`](#ACMF_iris_customizing_useful_db) section. Several automated deployment use cases that you may find useful and make good examples of the power of the configuration merge feature, along with the parameters involved, are discussed in this section, including:

[Update parameters](#ACMF_iris_customizing_useful_update)

- [Change the default password](#ACMF_iris_customizing_useful_password)
- [Configure and allocate memory](#ACMF_iris_customizing_useful_memory)
- [Configure SQL and SQL Shell options and map SQL datatypes](#ACMF_iris_customizing_useful_sql)
- [Update parameters example](#ACMF_iris_customizing_useful_updateexample)

[Action parameters](#ACMF_iris_customizing_useful_action)

- [Create, modify and delete security objects](#ACMF_iris_customizing_useful_action_security)
- [Create, modify, and delete database objects](#ACMF_iris_customizing_useful_db)
- [Deploy a distributed cache cluster](#ACMF_iris_customizing_useful_ecp)
- [Mirror the cluster’s data server](#ACMF_iris_customizing_useful_mirror)

<a id="ACMF_iris_customizing_useful_update"></a>

### 9.1 Update Parameters

The parameters described in the following sections are among those used to modify values in the deployed instance’s CPF before the instance is started, thereby updating the default CPF in the deployment source (installation kit or container). Each parameter name provided is linked to its listing in the [*Configuration Parameter File Reference*](RACS.md) so you can easily review a parameter’s purpose and details of its usage.

<a id="ACMF_iris_customizing_useful_password"></a>

**9.1.1 Change the Default Password**

<a id="GENSYM__3"></a>

As described in [Authentication and Passwords](ADOCK_iris_images_password_auth.md) in *Running InterSystems Products in Containers*, you can use the [`PasswordHash`](RACS.md#RACS_PasswordHash) setting in the `[Startup]` section to customize the default password of the predefined accounts on an instance at deployment, which eliminates the serious security risk entailed in allowing the default password of `SYS` to remain in effect. (The password of each predefined account should be individually changed following deployment.)

**Table 1: Password Parameter**

| [Startup]<br>Parameter | Specifies |
| --- | --- |
| PasswordHash | Default password for the predefined user accounts based on a cryptographic hash of the<br>value and its salt |

> [!NOTE]
> The `[Actions]/CreateUser` parameter also takes a `PasswordHash` argument that is equivalent to the parameter (see [[Actions] Parameter Reference](RACS.md#RACS_actions)).

<a id="ACMF_iris_customizing_useful_memory"></a>

**9.1.2 Configure and Allocate Memory**

There are a number of parameters affecting an InterSystems IRIS instance’s memory usage, the optimal value of which can depend on the physical memory available, the instance’s role within the cluster, the workload involved, and performance requirements.

For example, the optimal size of an instance’s database cache, which can be specified using the [`globals`](RACS.md#RACS_globals) parameter, can vary greatly depend on the instance’s role; as noted above, sharded cluster data nodes typically require a relatively large cache. But even within that role, the optimal size depends on the size of the cluster’s sharded data set, and the implemented size may be smaller than optimal due to resource constraints. (For more information, see [Planning an InterSystems IRIS Sharded Cluster](GSCALE.md#GSCALE_sharding_reference_plan) in the *Scalability Guide*.) Further, because the database cache should be carefully sized in general, the default database cache setting (the value of `globals` in the `iris.cpf` file provided in the container) is intentionally unsuitable for any production environment, regardless of the instance’s role.

Some of the memory usage settings in the `[Config]` section of the CPF that you might want to update as part of deployment are listed in the following table:

<a id="GENSYM__4"></a>

**Table 2: Memory Parameters**

| [Config]<br>Parameter | Specifies |
| --- | --- |
| bbsiz | Maximum process private memory per process |
| globals | Shared memory allocated to the database cache (not from shared memory heap) |
| routines | Shared memory allocated to the routine cache (not from shared memory heap) |
| gmheap | Shared memory configured as the shared memory heap |
| jrnbufs | Shared memory allocated to journal buffers from the shared memory heap |
| locksiz | Maximum shared memory allocated to locks from the shared memory heap |

For more detail on these and other memory-related parameters, see [System Resource Planning and Management](ARES.md), [Memory and Startup Settings](GSA.md#GSA_config_system_startup), [Configuring Journal Settings](GCDI.md#GCDI_journal_config_settings), and [Monitoring Locks](GCM.md#GCM_dashboard_locks).

<a id="ACMF_iris_customizing_useful_sql"></a>

**9.1.3 Configure SQL and SQL Shell Options and Map SQL Datatypes**

You can specify the SQL and SQL Shell settings for instances you are deploying by merging one or more of the parameters in the [`[SQL]`](RACS.md#RACS_sql) section of the CPF. In the [Management Portal](GSA.md#GSA_using_portal) these settings can be reviewed and modified on the **SQL** page (**System Administration** > **Configuration** > **SQL and Object Settings** > **SQL**). You can map SQL system data types and SQL user data types to their InterSystems SQL equivalents on deployed instances using the [`[SqlSysDatatypes]`](RACS.md#RACS_sqlsysdatatypes) and [`[SqlUserDatatypes]`](RACS.md#RACS_sqluserdatatypes) sections of the CPF, respectively. For more detail on SQL Shell setting and datatype mapping, see [Configuring the SQL Shell](GSQL.md#GSQL_shell_config) and [Data Types (SQL)](RSQL.md#RSQL_datatype), respectively.

<a id="ACMF_iris_customizing_useful_updateexample"></a>

**9.1.4 Update Parameter Example**

The following sample CPF merge file includes some of the update parameters discussed in the preceding sections. The [`SystemMode`](RACS.md#RACS_SystemMode) parameter specifies a label that is displayed at the top of the Management Portal.

```
[Startup]
SystemMode=TEST
PasswordHash=FBFE8593AEFA510C27FD184738D6E865A441DE98,u4ocm4qh
[config]
bbsiz=-1
globals=0,0,900,0,0,0
routines=64
gmheap=256000
jrnbufs=96
locksiz=1179648
[SQL]
DefaultSchema=user
TimePrecision=6
[SqlSysDatatypes]
TIMESTAMP=%Library.PosixTime
```

<a id="ACMF_iris_customizing_useful_action"></a>

### 9.2 Action Parameters

The parameters described in the following sections are among those that can be included in the [`[Actions]`](RACS.md#RACS_actions) section to create, modify, or delete different types of objects on an instance as part deployment (or reconfiguration), including databases, namespaces, and mappings; users, roles, and resources; and many more. The use of action parameters (often simply called *actions*) is described in [Can configuration merge customize more than the configuration?](#ACMF_actions), which includes additional configuration merge file examples, and they are comprehensively listed in [[Actions] Parameter Reference](RACS.md#RACS_actions).

For comprehensive lists of all of the `[Actions]` parameters, see [[Actions] Parameter Reference](RACS.md#RACS_actions).

<a id="ACMF_iris_customizing_useful_action_security"></a>

### 9.3 Create, Modify and Delete Security Objects

Include the operations described in the following table in the `[Actions]` section to create and modify security objects as part of deployment or reconfiguration ***Table 3: Sample Security Object Creation Parameters***

<a id="GENSYM__5"></a>

| [Actions] Parameter | Specifies |
| --- | --- |
| CreateUser | The name and properties of the user account to be created.You can also use<br>ModifyUser and DeleteUser. |
| CreateRole | The name and properties of the role to be created.You can also use ModifyRole<br>and DeleteRole. |
| CreateResource | The name and properties of the resource to be created.You can also use<br>ModifyResource and DeleteResource. |
| GrantAdminPrivilege,<br>GrantPrivilege | The user account to grant SQL privileges and SQL admin privileges to, the<br>privileges to be granted, and the namespace to grant them in.You can also use<br>RevokeAdminPrivlege and RevokePrivilege. |
| ModifyService | The service to enable or disable. |
| CreateApplication | The name and properties of the application to be created.You can also use<br>ModifyApplication and DeleteApplication. |
| CreateSSLConfig | The name, location, and properties of the TLS/SSL configuration to be created.<br>You can also use ModifySSLConfig and DeleteSSLConfig. |
| CreateLDAPConfig | The name and properties of the LDAP configuration to be created.You can also<br>use ModifyLDAPConfig and DeleteLDAPConfig. |
| CreateEvent | The name, properties and status of the system audit event to be created.You<br>can also use ModifyEvent and DeleteEvent. |

To illustrate the use of action parameters with security objects, suppose you wanted to add to deployed instances a predefined account for a SQL administrator user who:

- Has SQL access through the %Service_Bindings service (%SQL role).
- Can read from or write to the `USER` database (%DB_USER role).
- Can create and drop tables, views, procedures, functions, methods, queries, and triggers (%DB_OBJECT_DEFINITION privilege) and use the BUILD INDEX command (%BUILD_INDEX privilege) in the `USER` namespace.

To do this, you could use the `CreateUser` parameter to create the user account with password and assign it the needed roles, and the `GrantAdminPrivilege` parameter to grant it the needed SQL privileges, as follows:

```
[Actions]
CreateUser:Name=SQLAdmin,
  PasswordHash="cec6638a357e7586fddfb15c0e7dd5719a1964e774cd37466fb0c49c05,
  323cb89148c887166dd2be61c107710539af2c01b43f07dccc8d030ac2c1a8cf7c5ace4a00d57e3780f,10000,SHA512",
  Roles="%SQL,%DB_USER"
GrantAdminPrivilege:Grantee=SQLAdmin,Namespace=USER,AdminPriv="%DB_OBJECT_DEFINITION,%BUILD_INDEX"
```

For information about the operations performed by these action parameters and the values of their properties, see [Authentication and Passwords](ADOCK_iris_images_password_auth.md), [About InterSystems Authorization](AAUTHZ.md), and [SQL Users, Roles, and Privileges](GSQL.md#GSQL_privileges).

**9.3.1 Security Macros**

InterSystems IRIS supports a set of [macros](GCOS.md#GCOS_macros_intro) that you can use in the `[Actions]` section of the CMF. These macros relate to the `AutheEnabled` property for the `Security.Applications`, `Security.Services`, `Security.System`, and `Security.Users` classes as well as the `LDAPFlags` property in the `Security.LDAPConfigs` class. Supported macros are listed below.

`AutheEnabled` macros:

- `AutheK5CCache` — Enables Kerberos credential cache authentication.
- `AutheK5Prompt` — Enables Kerberos password prompt authentication.
- `AutheK5API` — Enables Kerberos username and password authentication.
- `AutheK5KeyTab` — Enables Kerberos keytab file authentication.
- `AutheOS` — Enables operating system authentication.
- `AuthePassword` — Enables password authentication.
- `AutheUnauthenticated` — Enables unauthenticated access.
- `AutheKB` — Enables Kerberos base connection security level.
- `AutheKBEncryption` — Enables Kerberos with Encryption connection security level.
- `AutheKBIntegrity` — Enables Kerberos with Packet Integrity connection security level.
- `AutheLDAP` — Enables LDAP authentication.
- `AutheLDAPCache` — Enables LDAP cached credentials for LDAP authentication.
- `AutheDelegated` — Enables delegated authentication.
- `AutheLoginToken` — Enables creation of Login Cookies.
- `AutheKerberosDelegated` — Enables using Kerberos for authentication then uses delegated authorization.
- `AutheOSDelegated` — Enables using the operating system to authenticate the user then uses delegated authorization.
- `AutheOSLDAP` — Enables Operating Systems authentication then LDAP authorization.
- `AutheTwoFactorSMS` — Enables SMS two factor authentication for a user.
- `AutheTwoFactorPW` — Enables one-time password two factor authentication for a user.
- `AutheAlwaysTryDelegated` — Enables using delegated authentication code for users authenticating with instance authentication.
- `AutheMutualTLS` — Enables mutual TLS when modifying `%Service_WebGateway`.

`LDAPFlags` macros:

- `LDAPActiveDirectory` — Indicates that the LDAP server is a Windows Active Directory server.
- `LDAPTLSConnection` — Enables use of TLS for LDAP sessions.
- `LDAPAllowISCLDAPCONFIGURATION` — Enables use of the *ISC_LDAP_CONFIGURATION* environment variable if using OS-based LDAP and multiple domains to determine which LDAP configuration to use for authentication.
- `LDAPUseGroups` — Enables using LDAP groups for Roles/Routine/Namespace.
- `LDAPUseNestedGroups` — Enables searching to return all of a user's nested LDAP groups.
- `LDAPUniversalGroups` — Enables searches using attributes on the LDAP server that are relevant for all InterSystems IRIS instances.
- `LDAPEnabled` — Enables the LDAP configuration.
- `LDAPKerberosOnly` — Enables use of Kerberos only for an LDAP configuration.

Example of enabling password authentication and unauthenticated access for `%Service_ComPort`:

```objectscript
[Actions]
ModifyService:Name=%Service_ComPort,AutheEnabled=$$$AuthePassword+$$$AutheUnauthenticated
```

Example of using some `LDAPFlags` macros to create a new LDAP configuration. Note that the values for *LDAPBaseDN* and *LDAPBaseDNForGroups* contain “`=`”, so the values must be enclosed in quotes.

```objectscript
[Actions]
CreateLDAPConfig:Name=TestLDAP,LDAPBaseDNForGroups="DC=testcompany,DC=com",LDAPHostNames="testcompany",LDAPBaseDN="DC=testcompany,DC=com",LDAPSearchUsername="ldapadmin",LDAPSearchPassword=SYS,LDAPFlags=$$$LDAPActiveDirectory+$$$LDAPUseGroups+$$$LDAPUseNestedGroups+$$$LDAPEnabled
```

<a id="ACMF_iris_customizing_useful_db"></a>

### 9.4 Create, Modify, and Delete Database Objects

Include the operations described in the following table in the `[Actions]` section to create databases (both local and remote), namespaces, and mappings as part of deployment or reconfiguration.

<a id="GENSYM__6"></a>

***Table 4: Sample Database and Namespace Action Parameters***

| [Actions]<br>Parameter | Specifies |
| --- | --- |
| CreateDatabase | The database’s name and properties to be registered in InterSystems IRIS and the location<br>on the host file system of the database file to be created.You can also use<br>ModifyDatabase and DeleteDatabase. |
| CreateDatabaseFile | The location on the host file system of the database file to be created (without registering<br>the database in InterSystems IRIS).You can also use ModifyDatabaseFile and<br>DeleteDatabaseFile. |
| CreateNamespace | The name and properties of the namespace to be created in InterSystems IRIS.You can<br>also use ModifyNamespace and DeleteNamespace. |
| ModifyNamespace | The name of the existing InterSystems IRIS namespace and its properties to be modified.<br>You can also use CreateNamespace and DeleteNamespace. |
| CreateMapGlobal | The namespace to create the mapping in, the specification of the global to be mapped,<br>and the database in which that global resides.You can also use ModifyMapGlobal and<br>DeleteMapGlobal. In addition, you can use Create/Modify/DeleteMapRoutine and<br>Create/Modify/DeleteMapPackage to create, modify, and delete routine and package<br>mappings. |

To illustrate the use of action parameters with database-related objects, suppose you wanted to:

- Create a database and a resource for it, then modify an existing namespace to make the database you created its global database and enable interoperability.
- Create a second database with resources, then create an interoperability-enabled namespace with the database as its default global database.

The following example shows how you could do this with a merge file:

```
[Actions]
CreateResource:Name=%DB_%APPA,Description="APPA database"
CreateDatabase:Name=APPA,Directory=/database-path/APPA
ModifyNamespace:Name=APPA,Globals=APPA,Interop=1
CreateResource:Name=%DB_%APPB,Description="APPB database"
CreateDatabase:Name=APPB,Directory=/database-path/APPB
CreateNamespace:Name=APPB,Globals=APPB,Interop=1
```

Suppose that at a later point you wanted to add mappings of globals and routines in database `APPA` to namespace `APPB`. You could do this with a merge file like the following:

```
[Actions]
CreateMapGlobal:Name="global-name(1):(101)",Namespace=APPB,Database=APPA
CreateMapRoutine:Namespace=APPB,Name=routine-spec,Database=APPA
```

For information about the operations performed by these action parameters and the values of their properties, see [Create/Modify a Namespace](GSA.md#GSA_config_namespace_create), [Create a Local Database](GSA.md#GSA_config_database_create), and [Add Global, Routine, and Package Mapping to a Namespace](GSA.md#GSA_config_namespace_addmap).

<a id="ACMF_iris_customizing_useful_ecp"></a>

### 9.5 Deploy a Distributed Cache Cluster (Nonmirrored)

With a few simple changes to the merge file example in the previous section, you can create merge files to deploy a distributed cache cluster.

**Deploy the Data Server**

The merge file below would be used to deploy the nonmirrored data server. In addition to creating the application databases and their associated resources and namespaces, it does the following:

- Enables the ECP service with an action parameter.
- Uses an update parameter to set the maximum number of concurrent application server connections the data server can accept to 16.

Differences from the previous sample merge file are emphasized.

```
# nonmirrored data server merge file
```

**[Config]**

**MaxServerConn=16**

```
[Actions]
```

**ModifyService:Name=%service_ecp,Enabled=1**

```
CreateResource:Name=%DB_%APPA,Description="APPA database"
CreateDatabase:Name=APPA,Directory=/database-path/APPA
CreateNamespace:Name=APPA,Globals=APPA
CreateResource:Name=%DB_%APPB,Description="APPB database"
CreateDatabase:Name=APPB,Directory=/database-path/APPB
CreateNamespace:Name=APPB,Globals=APPB
```

**Deploy the Application Servers**

This merge file, which would be used to deploy all of the application servers, does the following:

- Adds the data server as a remote server with an update parameter
- Modifies the `CreateDatabase` actions above by adding the `Server` and `LogicalOnly` properties and updating the `Directory` argument to point to existing databases on the remote server, rather than a local directory in which to create a local database.

Differences from the sample merge file in the previous section are emphasized.

```
# app servers merge file
```

**[ECPServers]**

**dataAB=dataserver-address,port,0**

```
[Actions]
CreateResource:Name=%DB_%APPA,Description="APPA database"
```

`CreateDatabase:Name=APPA,Server=dataAB,Directory=/database-path`**-on-dataserver-dataAB**`/APPA,ResourceName=%DB_%APPA,`

**LogicalOnly=1,**

```
CreateNamespace:Name=APPDBA,Globals=APPA
CreateResource:Name=%DB_%APPB,Description="APPB database"
```

`CreateDatabase:Name=APPB,`**Server=dataAB**`,Directory=/database-path`**-on-dataserver-dataAB**`/APPB,ResourceName=%DB_%APPB,`

**LogicalOnly=1**

```
CreateNamespace:Name=APPB,Globals=APPB
```

For information about the operations performed by these action parameters and the values of their properties, see [Remote Databases](GSA.md#GSA_config_database_remote) and [Deploying a Distributed Cache Cluster](GSCALE.md#GSCALE_ecp_deploy).

<a id="ACMF_iris_customizing_useful_mirror"></a>

### 9.6 Mirror the Cluster’s Data Server

To deploy one or more InterSystems IRIS mirrors, you can use separate configuration merge files, each containing the `ConfigMirror` action parameter, for the different mirror roles, sequentially deploying the first failover member(s), then the second failover member(s), then DR async members, then any reporting async members if desired.

You can also deploy using a single merge file and hostname matching, which determines which member to deploy on each of a set of hosts the names of which match the required pattern.

This section provides examples of each approach and a table listing the commonly-used properties of the `ConfigMirror` parameter.

For detailed information about mirror configuration, see [Mirroring Architecture and Planning](GHA.md#GHA_mirror_set) and [Creating a Mirro](GHA.md#GHA_mirror_set_configmembers)r. Be sure to read [Mirroring with InterSystems IRIS Containers](ADOCK_iris_images_mirror.md) before planning containerized deployment of mirrors, or reconfiguring existing containerized instances into mirrors. Among other important considerations, you must ensure that the ISCAgent starts whenever the container for a failover or DR async mirror member starts.

**9.6.1 Deploy the Mirror Using Separate Merge Files**

In planning deployment using separate merge files it is important to bear in mind that the instance configured as the mirror primary must be running before other members can be added, so you must ensure that this instance is deployed and successfully started before other instances are deployed as the remaining members.

**Deploy the Data Server Mirror Members**

The following merge files deploy the distributed cache cluster’s data server as a mirror with a DR async member by doing the following:

- Including the `ConfigMirror` action parameter to create the mirror and add members.
- On the primary, adding the created databases to the mirror (they will be automatically added on the other members).

Differences from the corresponding merge file in the previous section are emphasized.

```
# mirrored data server primary merge file
[Config]
MaxServerConn=16
[Actions]
ModifyService:Name=%service_ecp,Enabled=1
```

**ConfigMirror:Name=CLUSTERAB,SSLDir=**`ssl-directory-path`**,** **Member=primary,Primary=localhost,ArbiterURL=**`address`**:**`port`

```
CreateResource:Name=%DB_%APPA,Description="APPA database"
CreateDatabase:Name=APPA,Directory=/ddatabase-path/APPA,
```

**MirrorSetName=CLUSTERAB,MirrorDBName=APPA**

```
CreateNamespace:Name=APPA,Globals=APPA
CreateResource:Name=%DB_%APPB,Description="APPB database"
CreateDatabase:Name=APPB,Directory=/ddatabase-path/APPB,
```

**MirrorSetName=CLUSTERAB,MirrorDBName=APPB**

```
CreateNamespace:Name=APPB,Globals=APPB
# mirrored data server merge file to add backup, DR async, read-only reporting async, or read-write
reporting async;
# for ConfigMirror Member argument enter either =backup, =drasync, =rorasync, or =rwrasync as appropriate
[Config]
MaxServerConn=16
[Actions]
ModifyService:Name=%service_ecp,Enabled=1
```

**ConfigMirror:Name=CLUSTERAB,SSLDir=**`ssl-directory-path`**,** **Member=backup|drasync|rorasync|rwrasync,Primary=**`primary-address:`**,ArbiterURL=**`address`**:**`port`

```
CreateResource:Name=%DB_%APPA,Description="APPA database"
CreateDatabase:Name=APPA,Directory=/ddatabase-path/APPA,
```

**MirrorSetName=CLUSTERAB,MirrorDBName=APPA**

```
CreateNamespace:Name=APPA,Globals=APPA
CreateResource:Name=%DB_%APPB,Description="APPB database"
CreateDatabase:Name=APPB,Directory=/ddatabase-path/APPB,
```

**MirrorSetName=CLUSTERAB,MirrorDBName=APPB**

```
CreateNamespace:Name=APPB,Globals=APPB
```

> [!NOTE]
> To copy existing databases to the mirror created by the `ConfigMirror` action instead of creating empty ones, you could use the `Seed` parameter of the `CreateDatabase` action to specify the path names of the databases to copy, as shown in this modified excerpt from either section (primary or backup/DR async) of the previous example:

```
ConfigMirror:Name=CLUSTERAB,SSLDir=ssl-directory-path,
  Member=backup|drasync,Primary=primary-address:,ArbiterURL=address:port
CreateResource:Name=%DB_%APPA,Description="APPA database"
CreateDatabase:Name=APPA,Directory=/ddatabase-path/APPA,
```

`MirrorSetName=CLUSTERAB,MirrorDBName=APPA`**,Seed=/mnt/databases/DB1**

```
CreateNamespace:Name=APPA,Globals=APPA
CreateResource:Name=%DB_%APPB,Description="APPB database"
CreateDatabase:Name=APPB,Directory=/ddatabase-path/APPB,
```

`MirrorSetName=CLUSTERAB,MirrorDBName=APPB`**,Seed=/mnt/databases/DB2**

```
CreateNamespace:Name=APPB,Globals=APPB
```

**Deploy the Application Servers with Mirrored Data Server** This merge file alters the application server merge file previously shown only by changing the `0` at the end of the remote server definition action in `[ECPServers]` to `1`, as emphasized, to indicate that the remote server is a mirror, which allows application connections to transparently switch to the new primary after failover.

```
# app servers merge file
[ECPServers]
```

`dataAB=dataserver-address,port,`**1**

```
[Actions]
CreateResource:Name=%DB_%APPA,Description="APPA database"
CreateDatabase:Name=APPA,Directory=/database-path-on-dataserver-dataAB/APPA,ResourceName=%DB_%APPA,
  Server=dataAB,LogicalOnly=1
CreateNamespace:Name=APPDBA,Globals=APPA
CreateResource:Name=%DB_%APPB,Description="APPB database"
CreateDatabase:Name=APPB,Directory=/database-path-on-dataserver-dataAB/APPB/,ResourceName=%DB_%APP,B
  Server=dataAB,LogicalOnly=1
CreateNamespace:Name=APPB,Globals=APPB
```

**9.6.2 Deploy the Mirror Using Hostname Matching**

You can automatically deploy one or more mirrors from a single merge file if the deployment hosts have names ending in `-`*number* (or, as a regular expression, `.*-[0-9]+$`), for example `iris-000`, `iris-001`, `iris-002 ...`, or in `-`*number*`-`*number*, for example `iris-0-0`, `iris-0-1`, `iris-1-0`, `iris-1-1 ...`. You do this by

- Setting the `Map` argument (not used with the separate merge file approach) to the pattern you want (it is `primary,backup` by default, but can also contain up to 14 DR async members as in `primary,backup,drasync,...`)
- Setting the `Member` and `Primary` arguments to `auto`.

For example, if you used the following `ConfigMirror` action parameter, mirror members would be deployed on appropriately named hosts as shown in the table after the example:

<a id="GENSYM__7"></a>

```
ConfigMirror:Name=AUTOMIRROR,SSLDir=ssl-directory-path,
  Map=”primary,backup,drasync”,
```

`Member=auto,Primary=auto,ArbiterURL=address`**:**`port`

**Table 5: Mirror Deployment by Hostname**

| Single-number hostnames | Double-number hostnames | Mirror member role |
| --- | --- | --- |
| mirror-000 | mirror-0-0 | primary |
| mirror-001 | mirror-0-1 | backup |
| mirror-002 | mirror-0–2 | DR async |
| mirror-003 | mirror-1-0 | primary |
| mirror-004 | mirror-1-1 | backup |
| mirror-005 | mirror-1-2 | DR async |

To allow multiple independent InterSystems IRIS clusters to communicate without mirror member name collisions, you can offset the hostnames of one of the clusters by a number to prevent overlap using the optional `Ordinal` property. For example, if `Ordinal` is set to 100, then the corresponding hostnames are `iris-100`, `iris-101`, `iris-102 ...` As another example, if you used the following `ConfigMirror` action parameter, mirror members would be deployed on appropriately named hosts as shown in the table after the example:

```
ConfigMirror:Name=AUTOMIRROR,SSLDir=ssl-directory-path,
  Map=”primary,backup,drasync”,
```

`Member=auto,Primary=auto,ArbiterURL=address`**:**`port`

**Ordinal=100**

<a id="GENSYM__8"></a>

***Table 6: Mirror Deployment by Hostname with Ordinal***

| Single-number hostnames | Double-number hostnames | Mirror member role |
| --- | --- | --- |
| mirror-100 | mirror-0-100 | primary |
| mirror-101 | mirror-0-101 | backup |
| mirror-102 | mirror-0–102 | DR async |
| mirror-103 | mirror-1-100 | primary |
| mirror-104 | mirror-1-101 | backup |
| mirror-105 | mirror-1-102 | DR async |

**Deploy Mirror Members by Hostname**

Incorporating a `ConfigMirror` action like the one above, you could use hostname matching to deploy a three-member mirrored data server using the following single merge file on three sequentially named hosts such as `iris-001`, `iris-002`, and `iris-003` rather than three merge files as shown in the previous section.

```
# mirrored data server using single merge file and hostname mapping
[Config]
MaxServerConn=16
[Actions]
ModifyService:Name=%service_ecp,Enabled=1
ConfigMirror:Name=CLUSTERAB,SSLDir=ssl-directory-path,
  Map=”primary,backup,drasync”,Member=auto,
  Primary=auto,ArbiterURL=address:port
CreateResource:Name=%DB_%APPA,Description="APPA database"
CreateDatabase:Name=APPA,Directory=/ddatabase-path/APPA,
  MirrorSetName=CLUSTERAB,MirrorDBName=APPA
CreateNamespace:Name=APPA,Globals=APPA
CreateResource:Name=%DB_%APPB,Description="APPB database"
CreateDatabase:Name=APPB,Directory=/ddatabase-path/APPB,
  MirrorSetName=CLUSTERAB,MirrorDBName=APPB
CreateNamespace:Name=APPB,Globals=APPB
```

**9.6.3 ConfigMirror Arguments**

The following table shows the most commonly used arguments of the `ConfigMirror` action parameter. In previous releases of InterSystems IRIS, most of these were parameters in the [`[Startup]`](RACS.md#RACS_startup) section of the CPF; accordingly, the name of the corresponding former `[Startup]` parameter is shown in the table.

<a id="GENSYM__9"></a>

**Table 7: ConfigMirror Arguments**

| Argument | Deploying using separate merge files | Deploying using a single merge file and<br>hostname mapping |
| --- | --- | --- |
| Name (formerly<br>[Startup]/MirrorSetName) | Name of the new mirror (when deploy-<br>ing a primary) or the mirror to join (when<br>deploying a backup or DR async) | Name of mirror |
| Map | (not used) | Sets the pattern used to match mirror<br>members with hostnames; default is<br>Map="primary,backup" |
| Member (formerly<br>[Startup]/MirrorMember) | Mirror member role at deployment<br>(primary, backup, or drasync) | Set to auto to automatically match mirror<br>members to hostnames |
| Primary (formerly<br>[Startup]/MirrorPrimary) | Name or IP address of the primary’s<br>host | Set to auto to automatically match mirror<br>members to hostnames |
| SSLDir (formerly<br>[Startup]/MirrorSSLDir) | Location on the host of the mirror<br>TLS/SSL configuration for the instance,<br>a directory containing the required<br>Certificate Authority certificate<br>(CAFile.pem), local certificate<br>(CertificateFile.pem), and private key file<br>(PrivateKeyFile.pem). | (see previous column;TLS configurations<br>must be identically located on all hosts) |
| ArbiterURL (formerly<br>[Startup]/ArbiterURL) | Host (hostname or IP address) and port<br>of the arbiter to be configured for the<br>mirror (when deploying the primary) or<br>configured for existing primary (when<br>deploying a backup or DR async) | Host (hostname or IP address) and port<br>of the arbiter configured for the mirror |
| Ordinal | (not used) | Integer offset used to prevent overlap in<br>hostnames between independent clusters;<br>default is 0 (zero) |

In addition to the arguments in the preceding table, you can use the `SystemName` property or any property in the inventory of the `MirrorInfo` parameter of the SYS.Mirror.CreateNewMirrorSet() method. For example, you can [require TLS encryption](GHA.md#GHA_mirror_using_ssl) for a mirror by including `UseSSL=1`, or turn on [parallel dejournaling](GHA.md#GHA_mirror_set_bp_parallel_dejournal) by including `AllowParallelDejournaling=2`.
