---
id: AB_idesetup
title: Connecting an IDE
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 14
source_pdf: PDF/pdfs.zip!pdfs/pdfs/AB_idesetup.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=AB_idesetup"
generated_by: pdf2md.py 1.0.0
---

# Connecting an IDE

## Contents

- [1 Deploying InterSystems IRIS](#AB_idesetup_deploy)
  - [1.1 Deploying Licensed Instances](#AB_idesetup_deploy_license)
  - [1.2 Deploying Free Evaluation Instances](#AB_idesetup_deploy_eval)
- [2 InterSystems IRIS Connection Information](#AB_idesetup_info)
  - [2.1 InterSystems Kubernetes Operator](#AB_idesetup_info_iko)
  - [2.2 InterSystems IRIS Deployed in a Container](#AB_idesetup_info_image)
  - [2.3 InterSystems IRIS Installed from a Kit](#AB_idesetup_info_kit)
  - [2.4 InterSystems IRIS Community Edition](#AB_idesetup_info_ce)
- [3 ObjectScript IDEs](#AB_idesetup_isc)
- [4 Java IDEs](#AB_idesetup_java)
  - [4.1 Visual Studio Code](#AB_idesetup_java_vscode)
  - [4.2 Eclipse](#AB_idesetup_eclipse)
  - [4.3 IntelliJ](#AB_idesetup_intelliJ)
  - [4.4 NetBeans](#AB_idesetup_netbeans)
- [5 .NET IDEs](#AB_idesetup_dotnet)
  - [5.1 Visual Studio](#AB_idesetup_dotnet_vs)
  - [5.2 Visual Studio Code](#AB_idesetup_dotnet_vscode)
- [6 Python IDEs](#AB_idesetup_python)
- [7 JavaScript IDEs](#AB_idesetup_nodejs)

This page tells you how to quickly connect your integrated development environment (IDE) for [ObjectScript](#AB_idesetup_isc), [Java](#AB_idesetup_java), [.NET](#AB_idesetup_dotnet), [Python](#AB_idesetup_python), or [JavaScript/Node.js](#AB_idesetup_nodejs) to an instance of InterSystems IRIS® data platform and verify that you have successfully connected, using template files downloaded from GitHub.

In addition, the next two sections cover the following:

- [Deploying InterSystems IRIS](#AB_idesetup_deploy)

  Lists the options for deploying both licensed and free evaluation instances of InterSystems IRIS. If you do not yet have an instance to work with, review this section.

- [InterSystems IRIS connection information](#AB_idesetup_info)

  Details the information you need to connect an IDE to a licensed or free InterSystems IRIS instance, and to interact with it in other ways, and explains get the information for your instance. Review the section covering the type of instance you are working with, regardless of which IDE you want to connect to InterSystems IRIS.

<a id="AB_idesetup_deploy"></a>

## 1 Deploying InterSystems IRIS

This section covers both [licensed instances](#AB_idesetup_deploy_license) and [free evaluation instances](#AB_idesetup_deploy_eval).

<a id="AB_idesetup_deploy_license"></a>

### 1.1 Deploying Licensed Instances

If you have purchased one or more licenses from InterSystems, you can deploy a licensed InterSystems IRIS instance using one of these methods:

- the [InterSystems Kubernetes Operator](#AB_idesetup_deploy_license_iko)
- an [InterSystems IRIS container image](#AB_idesetup_deploy_license_docker)
- an [InterSystems IRIS installation kit](#AB_idesetup_deploy_license_kit)

When deploying from either a container image or an installation kit, you can use the [configuration merge feature](#AB_idesetup_deploy_license_cmf) to support automated deployment.

<a id="AB_idesetup_deploy_license_iko"></a>

**1.1.1 InterSystems Kubernetes Operator**

[Kubernetes](https://kubernetes.io/docs/concepts/overview/what-is-kubernetes/) is an open-source orchestration engine for automating deployment, scaling, and management of containerized workloads and services. You define the containerized services you want to deploy and the policies you want them to be governed by; Kubernetes transparently provides the needed resources in the most efficient way possible, repairs or restores the deployment when it deviates from spec, and scales automatically or on demand. The InterSystems Kubernetes Operator (IKO) extends the Kubernetes API with the IrisCluster custom resource, which can be deployed as an InterSystems IRIS sharded cluster, distributed cache cluster, or standalone instance (all optionally mirrored) on any Kubernetes platform. The IKO also adds InterSystems IRIS-specific cluster management capabilities to Kubernetes, enabling automation of tasks like adding nodes to a cluster, which you would otherwise have to do manually by interacting directly with the instances. For information about using the IKO, see [Using the InterSystems Kubernetes Operator](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=AIKO).

<a id="AB_idesetup_deploy_license_docker"></a>

**1.1.2 InterSystems IRIS Container Image**

Container images from InterSystems let you use your own tools and methods to deploy InterSystems IRIS in containers on Linux hosts — cloud, virtual, or physical. Persistent storage of instance-specific data makes containerized InterSystems IRIS easy to upgrade, so you can always move your existing configurations to the latest version of InterSystems IRIS with little trouble and minimal downtime.

> [!NOTE]
> Container images from InterSystems comply with the Open Container Initiative ([OCI](https://opencontainers.org/)) specification and are therefore supported on any OCI-compliant runtime engine on Linux-based operating systems. The remainder of this document assume the use of the Docker runtime engine.

For a detailed guide to using InterSystems IRIS images, see [*Running InterSystems Products in Containers*](ADOCK.md). For information on how to obtain an InterSystems IRIS image, see [Downloading the InterSystems IRIS Image](ADOCK_iris_images_download.md) in *Running InterSystems* *Products in Containers*.

You can also deploy an [InterSystems IRIS Community Edition container](#AB_idesetup_deploy_eval_ce) on a cloud node; refer to [Deploy InterSystems IRIS Community Edition on a Cloud Node](ACLOUD_get.md) for more information.

<a id="AB_idesetup_deploy_license_kit"></a>

**1.1.3 InterSystems IRIS Installation Kit**

You can install and license a development instance of InterSystems IRIS on your local machine or on another on your network by obtaining the latest installation kit for your platform from the [InterSystems Worldwide Response Center (WRC)](https://www.intersystems.com/support-learning/support/) download area. For installation instructions, see the *Installation Guide*.

<a id="AB_idesetup_deploy_license_cmf"></a>

**1.1.4 Deployment Using Configuration Merge**

The configuration merge feature lets you vary the configurations of InterSystems IRIS containers deployed from the same image, or local instances installed from the same kit. You can use it in the following ways:

- Deploy with configuration merge

  On Linux and UNIX® systems, you can [use configuration merge in deployment](GCMF.md#GCMF_deploy) to update an instance’s *configuration* *parameter file* (CPF), which contains its configuration settings; these settings are read from the CPF at every startup, including the first one after an instance is deployed. When you apply configuration merge during deployment, you in effect replace the default CPF provided with the instance with your own updated version. You can also use the feature when restarting an existing instance.

- Use configuration merge on a running instance

  On both Linux/UNIX® and Windows systems, you can reconfigure a running instance by using the [**iris merge** command](GSA.md#GSA_using_instance_control) to update its CPF with the contents of a merge file.

The [InterSystems Kubernetes Operator](#AB_idesetup_deploy_license_iko) incorporates the configuration merge feature.

For complete information about using configuration merge, see [Automating Configuration of InterSystems IRIS with Configuration Merge](GCMF.md).

<a id="AB_idesetup_deploy_eval"></a>

### 1.2 Deploying Free Evaluation Instances

If you are not yet an InterSystems IRIS user, you can explore its many features and try it out with your preferred languages and tools and your own code by deploying a free evaluation instance. There are several options for doing this:

- On a public cloud node by creating an account on or logging in to Google Cloud Platform, Microsoft Azure, or Amazon Web Services, going gto the platform’s marketplace page, and searching for **InterSystems IRIS**.
- In a container on the system of your choice by pulling the Community Edition image from the [InterSystems Container Registry (ICR)](https://docs.intersystems.com/components/csp/docbook/Doc.View.cls?KEY=PAGE_containerregistry) or [Docker Hub](https://hub.docker.com/repository/docker/intersystems/iris-community).

<a id="AB_idesetup_deploy_eval_ce"></a>

**1.2.1 InterSystems IRIS Community Edition**

InterSystems IRIS Community Edition comes with a free built-in 13-month license (and some [functionality restrictions](ACLOUD_limits.md)). You can deploy Community Edition in two ways:

- On a public cloud node by creating an account on or logging in to Google Cloud Platform, Microsoft Azure, or Amazon Web Services, going to the platform’s marketplace page, and searching for **InterSystems IRIS**.
- In a container on the system of your choice by pulling the Community Edition image from the [InterSystems Container Registry (ICR)](https://docs.intersystems.com/components/csp/docbook/Doc.View.cls?KEY=PAGE_containerregistry) or [Docker Hub](https://hub.docker.com/repository/docker/intersystems/iris-community).

For instructions for deploying and using InterSystems IRIS Community Edition in the cloud or on your own system, see [*Deploy and Explore InterSystems IRIS*](ACLOUD.md).

<a id="AB_idesetup_info"></a>

## 2 InterSystems IRIS Connection Information

To connect an IDE to an InterSystems IRIS instance, you first need to select the instance, then determine the needed connection information, as follows:

- Host identifier: the IP address or hostname of the instance’s host.
- The superserver port number for the instance.
- Valid credentials for the instance.
- The name of an existing namespace on the instance.

It is also helpful to know the URL of the instance’s [web-based Management Portal](GSA.md#GSA_using_portal), and how to open the [InterSystems Terminal](https://learning.intersystems.com/course/view.php?id=1433) on the instance, which requires the instance’s name.

How you determine this information depends on how you deployed the instance you are working with, as follows:

- [InterSystems Kubernetes Operator](#AB_idesetup_info_iko)
- [InterSystems IRIS Deployed in a Container](#AB_idesetup_info_image)
- [InterSystems IRIS Installed from a Kit](#AB_idesetup_info_kit)
- [InterSystems IRIS Community Edition](#AB_idesetup_info_ce)

<a id="AB_idesetup_info_iko"></a>

### 2.1 InterSystems Kubernetes Operator

Kubernetes deployments can include [services](https://kubernetes.io/docs/concepts/services-networking/service/) that expose pods and the containers they contain to the network, as needed, through external IP addresses. Regardless of the InterSystems IRIS topology you deploy with the IKO, a service is always created to expose the primary data node—data node 1 in a sharded cluster, the data server in a distributed cache cluster, or a standalone instance. For information about using this service to connect to the superserver port (1972) or web server port (80) of the InterSystems IRIS instance on the primary data node, see [Connect to the IrisCluster](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=AIKO_connect) in *Using the InterSystems* *Kubernetes Operator*.

The credentials for an IDE connection or the Management Portal are one of the [predefined user accounts](GSA.md#GSA_config_user_accounts_predefined) and the default password you set using the [`PasswordHash`](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=AIKO_clusterdef_passwordHash) parameter in a configuration merge file specified in the `configSource` field, or an account and password you previously added to the instance.

To open the Terminal for the primary data node instance, use the following command:

```
kubectl exec -it IrisCluster_name-data-0 iris terminal IRIS
```

If the deployment is mirrored, use the pod name *IrisCluster_name*`-data-0–0` instead to open the Terminal on the current primary. The instance name is always `IRIS` in any container from InterSystems. Commands issued from outside an InterSystems IRIS container using **docker exec**, and thus **kubectl exec**, are [executed inside the container as `irisowner`](ADOCK_iris_images_password_owner.md) and do not require authentication, so you do not need to log in to the Terminal.

You can always connect your IDE to the `USER` namespace that exists on all InterSystems IRIS instances, but you can also connect to a different namespace you previously created using the Management Portal.

<a id="AB_idesetup_info_image"></a>

### 2.2 InterSystems IRIS Deployed in a Container

As explained in detail in [Web Access Using the Web Gateway Container](ADOCK_iris_webgateway.md) in *Running InterSystems Products in Containers*, the InterSystems IRIS Management Portal is a built-in web application, therefore a web server and the InterSystems Web Gateway are required to load it in your browser. However, a single Web Gateway instance configured to interact with multiple InterSystems IRIS containers cannot direct a request for an application common to all of the instances to a specific instance.

One simple way to enable Management Portal access to a containerized InterSystems IRIS instance is to run a dedicated Web Gateway container (which also contains a web server) with each InterSystems IRIS container. A dedicated Web Gateway container is configured to interact only with the InterSystems IRIS container with which it is paired; for deployments requiring a web server tier, additional Web Gateway containers must be included. For more information about and instructions for running dedicated and web server node Web Gateway containers and other approaches to providing Management Portal access to containerized InterSystems IRIS instances, see [Options for Running Web Gateway Containers](ADOCK_iris_webgateway_options.md).

> [!IMPORTANT]
> InterSystems IRIS Community Edition containers are an exception to the above. For information about accessing the Management Portal of a Community Edition instance, see [Interact Using the Management Portal](ACLOUD_portal.md) in *Deploy and Explore InterSystems IRIS*.

The credentials for an IDE connection or the Management Portal are one of the [predefined user accounts](GSA.md#GSA_config_user_accounts_predefined) and the [default password you set](ADOCK_iris_images_password_auth.md) when creating the container, or an account and password you have previously added to the instance.

To open the Terminal for an instance in a container, you can use the **docker exec** command to run the [**iris terminal**](GSA.md#GSA_using_instance_connect) command within the container, and you can also use **docker exec** to open a shell within the container and run **iris terminal** from that; for examples, see [Interacting Using the InterSystems Terminal](ACLOUD_terminal.md) in *Deploy and Explore InterSystems IRIS*. The instance name is always `IRIS` in any container from InterSystems. Commands issued from outside an InterSystems IRIS container using **docker exec** are [executed inside the container as `irisowner`](ADOCK_iris_images_password_owner.md) and do not require authentication, so you do not need to log in to the Terminal.

You can always connect your IDE to the `USER` namespace that exists in all InterSystems IRIS instances, but you can also connect to a different namespace you previously created using the Management Portal.

<a id="AB_idesetup_info_kit"></a>

### 2.3 InterSystems IRIS Installed from a Kit

For an InterSystems IRIS instance [installed from a kit](#AB_idesetup_deploy_license_kit), the host identifier is the hostname or IP address of the system the instance is running on; you can use **localhost** if it is installed locally.

InterSystems IRIS installation sets the superserver port to 1972 by default. However, if you have more than one instance of InterSystems IRIS installed on a system, the superserver port of the instances vary; to display the port numbers for all of the instances, you can use the [iris list](GSA.md#GSA_using_instance_control) command on the operating system command line.

On all systems, you can use the URL described in [Access the Management Portal and Other System Applications](GCGI.md#GCGI_private_web) in the *Web Gateway Guide* to open the Management Portal. On a Windows system, assuming a [correctly configured Web Gateway and web server](GCGI.md#GCGI_pws_auto), you can open the Management Portal by clicking the InterSystems IRIS icon in the system tray and selecting **Management Portal**.

To open the Terminal for an installed instance:

- On Windows systems, you can select the **Terminal** option on the InterSystems IRIS [launcher menu](GSA.md#GSA_using_windows_cube).
- On all systems, you can use the [iris terminal](GSA.md#GSA_using_instance_connect) command on the operating system command line, with the instance name as an argument. The instance name is set when you install the instance and cannot be changed; you can use the **iris** **list** command to display it.

The credentials for all purposes are one of the [predefined user accounts](GSA.md#GSA_config_user_accounts_predefined) and the default password **SYS** (you are prompted to immediately change the password after logging in to one of these accounts), or an account and password you have previously added to the instance.

You can always connect your IDE to the `USER` namespace that exists in all InterSystems IRIS instances, but you can also connect to a different namespace you previously created using the Management Portal.

<a id="AB_idesetup_info_ce"></a>

### 2.4 InterSystems IRIS Community Edition

For information about accessing the Management Portal for a Community Edition instance, which is unlike other types of instances in this regard, see [Interact Using the Management Portal](ACLOUD_portal.md) in *Deploy and Explore InterSystems IRIS*.

To information about opening the Terminal for any Community Edition instance, see [Interacting Using InterSystems Terminal](ACLOUD_terminal.md) in *Deploy and Explore InterSystems IRIS*.

The credentials for an IDE connection and the Management Portal are one of the [predefined user accounts](GSA.md#GSA_config_user_accounts_predefined) and either the new default password you provided when [changing the password on first connecting to the cloud node](ACLOUD_password.md) or the default password **SYS**, if you are on your own system or logging in to the cloud instance without having connected to the node first. When you use **SYS**, you are prompted to immediately change the password for the account you are using. You can also use an account you previously created on the instance.

You can always connect your IDE to the `USER` namespace that exists in all InterSystems IRIS instances, but you can also connect to a different namespace you previously created using the Management Portal.

<a id="AB_idesetup_isc"></a>

## 3 ObjectScript IDEs

For information about the IDEs you can use to develop ObjectScript code on an InterSystems IRIS instance, see [IDEs](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=PAGE_ides). InterSystems recommends the use of [Visual Studio Code](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=GVSCO_intro) (VS Code) with the InterSystems extensions.

> [!CAUTION]
> Starting with the 2024.2 release, Windows kits no longer contain Studio. This means that new installations using this kit will not install Studio and upgrading an existing instance to this version will remove Studio from the instance’s bin directory.

Developers who wish to continue using Studio will need to download the 2024.1 Studio component from the WRC distribution page independently. Studio version 2024.1 is forward compatible, so it can connect to subsequent product versions, including this release.

InterSystems recommends that Studio users [migrate to VS Code](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=GVSCO_fromstudio).

<a id="AB_idesetup_java"></a>

## 4 Java IDEs

This section provides connection instructions for [Visual Studio Code](#AB_idesetup_java_vscode) (with the Coding Pack for Java or the Java Extension Pack), [Eclipse](#AB_idesetup_eclipse), [IntelliJ](#AB_idesetup_intelliJ), and [NetBeans](#AB_idesetup_netbeans), which you can use to develop Java code that interacts with InterSystems IRIS using the InterSystems Native SDK and [JDBC](AFL_jdbc.md).

<a id="AB_idesetup_java_vscode"></a>

### 4.1 Visual Studio Code

To connect Visual Studio Code to InterSystems IRIS, use the following steps. (Log in to GitHub if necessary.)

1. In your web browser, download or clone [https://github.com/intersystems/Samples-java-helloworld](https://github.com/intersystems/Samples-java-helloworld).
2. In Visual Studio Code, use **File > Open Folder** to open the folder you recently downloaded or cloned from GitHub.
3. Select and open `src/main/java.com.intersystems.samples.helloworld.java`.
4. Configure the username, password, IP address, and superserver port for your instance (see [InterSystems IRIS Connection Information](#AB_idesetup_info)) in the variable declarations at the top of the main method. These values are used to construct the InterSystems JDBC connection string, in the form `jdbc:IRIS://`*ipAddress*`:`*webserverPort*`/`*namespace*, for example `jdbc:IRIS://12.345.678.910:1972/USER`.
5. Use **View > Terminal** to open the terminal and execute the following commands:

  ```
  javac -cp ".:intersystems-jdbc-3.2.0.jar" HelloWorld.java
  java -cp ".:intersystems-jdbc-3.2.0.jar" HelloWorld
  ```

6. The Output pane displays the message `Hello World! You have successfully connected to` `InterSystems IRIS via JDBC.`

<a id="AB_idesetup_eclipse"></a>

### 4.2 Eclipse

To connect Eclipse to InterSystems IRIS, use the following steps. (Click **Next** to advance to the next panel of each dialog as needed.)

First, import the sample package,

1. Select **File > Import > Git > Projects from Git**.
2. Choose **Clone URI**. Copy and paste [https://github.com/intersystems/Samples-java-helloworld](https://github.com/intersystems/Samples-java-helloworld) into the **URI** field.
3. Select the **master** branch, configure local storage, then choose **Import existing Eclipse projects**.
4. Confirm the import by clicking **Finish**.

Next, update the sample code and run it.

1. Open **samples-java-helloworld > src >** `main.java.com.intersystems.samples` **>** `HelloWorld.java` and make the following changes:
  a. Change the package declaration at the top to **package main.java.com.intersystems.samples;**.
  b. Configure the username, password, IP address, and port for your instance (see [InterSystems IRIS Connection Information](#AB_idesetup_info)) in the variable declarations at the top of the main method. These values are used to construct the InterSystems JDBC connection string, in the form `jdbc:IRIS://`*ipAddress*`:`*superserverPort*`/`*namespace*, for example `jdbc:IRIS://12.345.678.910:1972/USER`.
2. Run the code by selecting **Run > Run**.
3. The **Console** tab displays the message `Hello World! You have successfully connected to` `InterSystems IRIS via JDBC.`

If you are not successful, confirm that the Java execution environment is set properly by doing the following:

1. Right-click the **samples-java-helloworld** project in the Package Explorer pane and choose **Build Path > Configure Build** `Path...`.
2. On the **Libraries** tab, choose **Add Library** > **JRE System Library** > **Execution environment** > and choose an execution environment, such as **JRE-1.1 (jre 1.8.0_172)**. Click **Finish** and then **Apply and Close**.

<a id="AB_idesetup_intelliJ"></a>

### 4.3 IntelliJ

To connect IntelliJ to InterSystems IRIS, use the following steps. (Click **Next** to advance to the next panel of each dialog as needed.)

First, create the sample project.

1. Select **VCS > Checkout from Version Control > Git**.
2. On the Clone Repository dialog,
  a. Copy and paste [https://github.com/intersystems/Samples-java-helloworld](https://github.com/intersystems/Samples-java-helloworld) into the **Clone URI** field.
  b. For the **Directory** field, enter the path to the location where you want the local GitHub repository created.
3. Click **Clone**, then choose **Yes** in the popup to create a project based on this source.

Next, update the sample code and run it.

1. Open `src/main/java.com.intersystems.samples.helloworld.java` and configure the username, password, IP address, and port for your instance (see [InterSystems IRIS Connection Information](#AB_idesetup_info)) in the variable declarations at the top of the main method. These values are used to construct the InterSystems JDBC connection string, in the form `jdbc:IRIS://`*ipAddress*`:`*superserverPort*`/`*namespace*, for example `jdbc:IRIS://12.345.678.910:1972/USER`.
2. In the **Project** pane, right-click `HelloWorld.java` and choose **Run ‘HelloWorld.main()’**.
3. The **Output** pane displays the message `Hello World! You have successfully connected to` `InterSystems IRIS via JDBC.`

If you are not successful, confirm that the Java execution environment is set properly by doing the following:

1. Choose **Build Path > Build Project**.
2. Edit the configuration and add a new application configuration, selecting `com.intersystems.samples.HelloWorld` for the main class.
3. If the error `Error:java: invalid source release: 9` is displayed, change the project SDK and project language level to `1.8` in the following locations:
  - **File > Project Structure** > **Project Settings**
  - **File** > **Project Structure** > **Module Settings** > **Sources: Language Level** tab
  - **File** > **Project Structure** > **Module Settings** > **Dependencies: Module SDK** tab

<a id="AB_idesetup_netbeans"></a>

### 4.4 NetBeans

To connect NetBeans to InterSystems IRIS, use the following steps. (Click **Next** to advance to the next panel of each dialog as needed.)

First, create the sample project.

1. Select **Team > Git > Clone**.
2. Copy and paste [https://github.com/intersystems/Samples-java-helloworld](https://github.com/intersystems/Samples-java-helloworld) into the **Repository URL** field.
3. Select **Master** as the branch to be fetched, choose the location where you want the local GitHub repository to be created, and click **Finish**.

Next, update the sample code and run it.

1. Open `HelloWorld.java` and configure the username, password, IP address, and port for your instance (see [InterSystems IRIS Connection Information](#AB_idesetup_info)) in the variable declarations at the top of the main method. These values are used to construct the InterSystems JDBC connection string, in the form `jdbc:IRIS://`*ipAddress*`:`*superserverPort*`/`*namespace*, for example `jdbc:IRIS://12.345.678.910:1972/USER`.
2. In the **Project** pane, open the Dependencies folder, then right-click **intersystems-jdbc-3.0.0.jar** and choose **Manually** **install artifact**. Navigate to the folder you recently cloned, select **intersystems-jdbc-3.0.0.jar**, and click **Install Locally**.
3. In the **Project** pane, right-click `HelloWorld.java` and choose **Run File**.
4. The **Output** pane displays the message `Hello World! You have successfully connected to` `InterSystems IRIS via JDBC.`

<a id="AB_idesetup_dotnet"></a>

## 5 .NET IDEs

This section provides connection instructions for Microsoft’s [Visual Studio](#AB_idesetup_dotnet_vs) and [Visual Studio Code](#AB_idesetup_dotnet_vscode), which you can use to develop .NET code that interacts with InterSystems IRIS through the InterSystems Native SDK, the ADO.NET Managed Provider for .NET, and[InterSystems XEP](AFL_netxep.md).

<a id="AB_idesetup_dotnet_vs"></a>

### 5.1 Visual Studio

To connect Visual Studio to InterSystems IRIS, use the following steps. (Log in to GitHub if necessary.)

First, create the sample solution.

1. Select **View > Team Explorer**.
2. In the Team Explorer – Connect pane, select **Local Git Repositories > Clone**, copy and paste [https://github.com/intersystems/Samples-dotnet-helloworld](https://github.com/intersystems/Samples-dotnet-helloworld) into the URL box, and click **Clone**.

Next, update the sample code and run it.

1. Double-click `HelloWorld.sln` to see the files in the solution, then open `helloworld.cs`.
2. Configure the username, password, IP address, and port for your instance (see [InterSystems IRIS Connection Information](#AB_idesetup_info)) using the variable declarations,
3. Press the F5 key to run the program.
4. A command window displays the message `Hello World! You have successfully connected to` `InterSystems IRIS. Press any key to continue.`

<a id="AB_idesetup_dotnet_vscode"></a>

### 5.2 Visual Studio Code

With the ObjectScript extension, Visual Studio Code can be used to develop ObjectScript Code on InterSystems IRIS; see [ObjectScript IDEs](#AB_idesetup_isc).

To connect Visual Studio Code to InterSystems IRIS, use the following steps. (Log in to GitHub if necessary.)

1. In your web browser, download or clone [https://github.com/intersystems/Samples-dotnet-helloworld](https://github.com/intersystems/Samples-dotnet-helloworld).
2. In Visual Studio Code, use **File > Open Folder** to open the folder you recently downloaded or cloned from GitHub.
3. Expand **samples-dotnet-helloworld** and select `helloworld.cs`.
4. Configure the username, password, IP address, and port for your instance (see [InterSystems IRIS Connection Information](#AB_idesetup_info)) using the variable declarations.
5. Use **View > Terminal** to open the terminal and execute the following commands:

  ```
  csc /reference:InterSystems.Data.IRISClient.dll helloworld.cs
  .\helloworld.exe
  ```

6. The Output pane displays the message `Hello World! You have successfully connected to` `InterSystems IRIS. Press any key to continue.`

<a id="AB_idesetup_python"></a>

## 6 Python IDEs

This section provides instructions for connecting your favorite Python-focused IDE, such as Visual Studio Code, PyCharm, Spyder, IDLE/IdleX, or Vim to InterSystems IRIS.

1. In your web browser, download or clone [https://github.com/intersystems/Samples-python-helloworld](https://github.com/intersystems/Samples-python-helloworld).
2. In your IDE, open the folder you recently downloaded or cloned from GitHub, then open `hello_world.py`.
3. Configure the username, password, IP address, and port for your instance (see [InterSystems IRIS Connection Information](#AB_idesetup_info)) using the variable declarations.
4. In the Terminal of your IDE, do the following:
  a. Install the InterSystems Native SDK for Python using one of the following commands:
    - Microsoft Windows:

      `pip install wheel\irisnative-1.0.0-cp34.cp35.cp36.cp37-none-win_amd64.whl`

    - UNIX®/Linux:

      `pip install wheel/irisnative-1.0.0-cp34-abi3-linux_x86_64.whl`

    - Apple macOS:

      `pip install wheel/irisnative-1.0.0-cp34-abi3-macosx_10_13_x86_64.macosx_10_14_x86_64.whl`

  b. Run the code with the command `python hello_world.py`.
5. The Output pane displays the message `Hello World! You have successfully connected to` `InterSystems IRIS.`

> [!NOTE]
> The Python code sample and supporting wheel files are designed for Python 3 because Python 2 will retire in 2020; Python 2 versions are available from InterSystems Learning Services.

<a id="AB_idesetup_nodejs"></a>

## 7 JavaScript IDEs

This section provides instructions for connecting your favorite IDE for JavaScript and Node.js, such as Visual Studio Code, Vim, or Webstorm, to InterSystems IRIS.

1. In your web browser, download or clone [https://github.com/intersystems/Samples-nodejs-helloworld](https://github.com/intersystems/Samples-nodejs-helloworld).
2. In your IDE, open the folder you recently downloaded or cloned from GitHub, then open `hello_world.js`.
3. Configure the username, password, IP address, and port for your instance (see [InterSystems IRIS Connection Information](#AB_idesetup_info)) using the variable declarations.
4. In the Terminal of your IDE, do the following:
  a. Install the InterSystems Native SDK for Node.js with the command `npm install ––save` `intersystems-iris-native`.
  b. Run the code with the command `node hello_world.js`.
5. The Output pane displays the message `Hello World! You have successfully connected to` `InterSystems IRIS.`
