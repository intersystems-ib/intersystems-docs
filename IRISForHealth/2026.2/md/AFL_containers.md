---
id: AFL_containers
title: "InterSystems IRIS Basics: Run a Container"
product: IRISForHealth
version: 2026.2
release: Version 2026.2
doc_date: 2026-09-09
pages: 10
source_pdf: PDF/pdfs.zip!pdfs/pdfs/AFL_containers.pdf
source_url: "https://docs.intersystems.com/irisforhealth20262/csp/docbook/DocBook.UI.Page.cls?KEY=AFL_containers"
generated_by: pdf2md.py 1.0.0
---

# InterSystems IRIS Basics: Run a Container

## Contents

- [1 Select a Platform](#AFL_containers_deploy_platform)
- [2 Install the Container Runtime Engine](#AFL_containers_deploy_docker)
- [3 Download the InterSystems IRIS Image](#AFL_containers_deploy_repo)
- [4 Add the License Key to the External Storage Location](#AFL_containers_deploy_storage)
- [5 Run a Container from the InterSystems IRIS Image](#AFL_containers_deploy_run1)
- [6 Access the Instance’s Management Portal](#AFL_containers_mgmt_portal)
- [7 Use Durable %SYS to Store Instance-specific Data](#AFL_containers_durable)
- [8 Learn More About InterSystems IRIS in Containers](#AFL_containers_moreinfo)

Want to start up an InterSystems IRIS container? This document provides the basic procedure, including the following steps:

1. [Select a Platform](#AFL_containers_deploy_platform)
2. [Install Docker](#AFL_containers_deploy_docker)
3. [Download the InterSystems IRIS Image](#AFL_containers_deploy_repo)
4. [Add the License Key to the External Storage Location](#AFL_containers_deploy_storage)
5. [Run a Container from the InterSystems IRIS Image](#AFL_containers_deploy_run1)
6. [Use Durable %SYS to Store Instance-specific Data](#AFL_containers_durable)

For a quick, online hands-on exercise covering these steps and more, try [Deploying and Customizing InterSystems IRIS Containers](https://learning.intersystems.com/course/view.php?name=DeployingCustomizingContainers). For an overview of InterSystems IRIS containers and detailed information about using InterSystems IRIS container images and other images provided by InterSystems, see [Running InterSystems Products in Containers](ADOCK.md) (to which this document contains numerous links) and the other resources described in [Learn More About InterSystems IRIS in Containers](#AFL_containers_moreinfo) at the end of this document.

> [!NOTE]
> Some of the commands included here may require root privileges.

<a id="AFL_containers_deploy_platform"></a>

## 1 Select a Platform

The instructions in this hands-on were created for, and are most easily used in, a Linux environment. If you do not have a Linux system available, InterSystems recommends that you create an account on a public cloud provider such as Google Cloud Platform (GCP), Amazon Web Services (AWS), or Microsoft Azure and provision a CentOS VM with Docker installed.

> [!NOTE]
> If need be, the instructions can be adapted to Windows or macOS. On Windows, you can execute the instructions in a Command Prompt or Windows PowerShell window, opened with **Run as administrator**; do not use PowerShell ISE. For more information about Docker for Windows, see [Using InterSystems IRIS Containers with Docker for Windows](https://community.intersystems.com/post/using-intersystems-iris-containers-docker-windows) on InterSystems Developer Community and the [Docker documentation](https://docs.docker.com).

<a id="AFL_containers_deploy_docker"></a>

## 2 Install the Container Runtime Engine

Install the container runtime engine(s) on which you intend to deploy InterSystems containers, such as Docker or Podman, on your servers. The specific instructions and procedures in this document are intended to be used with the Docker Engine.

> [!IMPORTANT]
> Container images from InterSystems comply with the Open Container Initiative ([OCI](https://opencontainers.org/)) specification and are therefore supported on any OCI-compliant runtime engine on Linux-based operating systems, both on premises and in public clouds.

<a id="AFL_containers_deploy_repo"></a>

## 3 Download the InterSystems IRIS Image

To make the InterSystems IRIS image from InterSystems available for use in this hands-on, you must download the image to the system you are working on. The following alternatives describe the InterSystems IRIS images that are or may be available to you.

- You can use an InterSystems IRIS Community Edition image from the InterSystems Container Registry (ICR), which includes repositories for all images available from InterSystems and is described in [Using the InterSystems Container Registry](https://docs.intersystems.com/components/csp/docbook/Doc.View.cls?KEY=PAGE_containerregistry#PAGE_containerregistry). You can also download the Community Edition image from [Docker Hub](https://hub.docker.com/repository/docker/intersystems/iris-community).

  InterSystems IRIS Community Edition comes with a free built-in 13-month license (and some functionality restrictions); if you use Community Edition in this hands-on, you won’t have to provide a license key as described in the next step ([Add the License Key to the External Storage Location](#AFL_containers_deploy_storage)). For more information, see [Deploy InterSystems IRIS Community Edition on Your Own System](ACLOUD_image.md) in *Deploy and Explore InterSystems IRIS*.

> [!NOTE]
> Another option is to provision a cloud node hosting a running InterSystems IRIS Community Edition container on GCP, AWS, or Azure; for more information, see [Deploy InterSystems IRIS Community Edition on a Cloud Node](ACLOUD_get.md).

- If you are an InterSystems customer, you can use a released InterSystems IRIS image from the InterSystems Container Registry (ICR). [Using the InterSystems Container Registry](https://docs.intersystems.com/components/csp/docbook/Doc.View.cls?KEY=PAGE_containerregistry#PAGE_containerregistry) explains how to browse the InterSystems IRIS images available in the [ICR web portal](https://containers.intersystems.com/contents) and use your WRC credentials to authenticate to the registry so you can download one.
- Your organization may have a private image registry that includes one or more InterSystems IRIS images. If so, obtain the location of the registry and the repository and tag for the image you need, as well as the credentials needed for access.

When you have identified the registry you want to download from and the credentials you need (if any), see [Downloading the InterSystems IRIS Image](ADOCK_iris_images_download.md) in *Running InterSystems Products in Containers* for instructions for downloading the InterSystems IRIS image.

For simplicity, these instructions assume you are working with the image `intersystems/iris:latest-em`.

<a id="AFL_containers_deploy_storage"></a>

## 4 Add the License Key to the External Storage Location

Like any InterSystems IRIS instance, an instance running in a container requires a license key (typically called `iris.key`).

The InterSystems IRIS Community Edition image available from the ICR or Docker Hub (described in the previous section) comes with a free built-in temporary license. Generally, however, license keys are not and cannot be included in an InterSystems IRIS container image, but instead must be copied into a container after it is started to be activated for the InterSystems IRIS instance running there. The [**iris-main**](ADOCK_iris_iscmain.md) program provides an option for this, but it requires you to place the license key in a storage location to be mounted as an external volume; instructions for using it are provided in the next section. To learn more about license keys for InterSystems IRIS containers, see [License Keys for InterSystems IRIS Containers](ADOCK_iris_images_license.md).

Copy your InterSystems IRIS license key file, `iris.key`, to the external storage location.

<a id="AFL_containers_deploy_run1"></a>

## 5 Run a Container from the InterSystems IRIS Image

Once you have made the InterSystems IRIS image available on your local machine and have identified the external storage location and placed your license key on it, you are ready to use the **docker run** command to create and start a container. The **docker run** command actually combines three separate commands, as follows:

- **docker pull** — Downloads an image if it is not already present locally.
- **docker create** — Creates a container from the image.
- **docker start** — Starts the container.

Each of these commands is useful separately, for various purposes in different contexts. For more information, see [Docker run reference](https://docs.docker.com/engine/reference/run/) in the Docker documentation.

A sample **docker run** command follows; all of its options are explained in the accompanying text. Note that options to the **docker run** command appear on the command line before the image specification, while options to the InterSystems **iris-main** program come after. (In this case, the **pull** command that is part of **docker run** is not needed, as you have already downloaded the `iris` image you want to use.)

```
docker run --name iris
  --detach
  --publish 1972:1972
  --volume /nethome/pmartinez/iris_external:/external
    intersystems/iris:latest-em
  --key /external/iris.key
```

- **--name** *container_name*

  Specifies the name of the container, which you can use to refer to the container in other Docker commands, for example **docker stop** *container_name* when you want to stop the container.

- **--detach**

  Runs the container in the background (and displays the container’s unique ID).

- **--publish** *host_port:container_port*

  Publishes a port within the container to a port on the host so that entities outside the container (on the host or on other machines) can contact the program running in the container. For example, an InterSystems IRIS instance’s superserver port, which is used for applications connections, data ingestion, and more is 1972. If this port inside the container is published to a port on the host, the instance’s superserver can be reached using the host’s port, for example in this JDBC connection string: `jdbc:IRIS://container-host:1972/namespace`.

  **--volume** *external_storage_path***:***internal_volume*

  Mounts an external storage location accessible by the container as a storage volume inside the container. For information about which storage locations can be mounted in this way and Docker configuration that may be required, see [Volumes](https://docs.docker.com/storage/volumes/) in the Docker documentation.

> [!IMPORTANT]
> The host file system location you mount and specify for this purpose must be [writable by user 51773](ADOCK_iris_images_password_owner.md). (You will most likely need root privileges to effect this.)

  InterSystems does not support mounting NFS locations as external volumes in InterSystems IRIS containers.

- *repository***/***image***:***tag*

  Specifies the image to be pulled and used to create a container (see [Download the InterSystems IRIS Image](#AFL_containers_deploy_repo)). Use the **docker images** command to list available images and make sure you are specifying the right one.

- **--key** *license_key_path*

  An **iris-main** option that identifies the InterSystems IRIS license key to be installed in the instance in the container; this location must be on a mounted volume (see [Add the License Key to the External Storage Location](#AFL_containers_deploy_storage)). When the container is running, **iris-main** continuously monitors the staged license key for changes; if any change is detected, it is copied to the current /mgr/ directory and [activated](GSA.md#GSA_license_update_key).

Use the preceding sample and explanations to construct your own **docker run** command and execute it on the command line. When the command has completed, use the **docker ps** command to see your container in the list with a status of **Up**.

```
$ docker run --name iris --detach --publish 1972:1972
    --volume /nethome/pmartinez/iris_external:/external
    intersystems/iris:latest-em
    --key /external/iris.key
426d4a511d6746d89ec2a24cf93b29aa546ea696b479a52210d37da4c6d04883
$ docker ps
CONTAINER ID  IMAGE                             COMMAND                 CREATED        STATUS
426d4a511d67  intersystems/iris:latest-em  "/iris-main --key ..."  5 seconds ago  Up 3 seconds
    PORTS                     NAMES
    0.0.0.0:1972->1972/tcp  iris
```

> [!NOTE]
> The **--key** option is not needed with the InterSystems IRIS Community Edition image (see [Download the InterSystems IRIS Image](#AFL_containers_deploy_repo)), which comes with a free built-in license.

If the image is not yet present locally but is in your organization’s repository, Docker pulls (downloads) the image before creating and starting the container.

As shown in the example, after creating the container, Docker outputs the *UUID long identifier*; the first 12 characters make up the *UUID short identifier*, which is used to identify the container in other output, for example from the **docker ps** command.

<a id="AFL_containers_mgmt_portal"></a>

## 6 Access the Instance’s Management Portal

As explained in detail in [Web Access Using the Web Gateway Container](ADOCK_iris_webgateway.md) in *Running InterSystems Products in Containers*, the InterSystems IRIS Management Portal is a built-in web application, therefore a web server and the InterSystems Web Gateway are required to load it in your browser. However, a single Web Gateway instance configured to interact with multiple InterSystems IRIS containers cannot direct a request for an application common to all of the instances to a specific instance.

One simple way to enable Management Portal access to a containerized InterSystems IRIS instance is to run a dedicated Web Gateway container (which also contains a web server) with each InterSystems IRIS container. A dedicated Web Gateway container is configured to interact only with the InterSystems IRIS container with which it is paired; for deployments requiring a web server tier, additional Web Gateway containers must be included. For more information about and instructions for running dedicated and web server node Web Gateway containers and other approaches to providing Management Portal access to containerized InterSystems IRIS instances, see [Options for Running Web Gateway Containers](ADOCK_iris_webgateway_options.md).

<a id="AFL_containers_durable"></a>

## 7 Use Durable %SYS to Store Instance-specific Data

Because a containerized application is isolated from the host environment, it does not write persistent data; whatever it writes inside the container is lost when the container is removed and replaced by a new container. Therefore, an important aspect of containerized application deployment is arranging for data to be stored in a location external to the container, where it can be available to other containers in a cluster, or—most vitally—to a future container deployment of the application (after [an upgrade](ADOCK_iris_upgrading.md), for example).

The durable %SYS feature enables persistent storage of instance-specific data (such as user definitions, audit records, and the log, journal, and WIJ files) when InterSystems IRIS is run in a container. This allows a single instance to continue its operation across the lifecycles of multiple containers, over time: a new container can use the instance-specific data stored in the durable %SYS volume by the old one.

To try running the container you ran in the previous section with durable %SYS, make a single change to your **docker run** command line — specifying the durable %SYS directory to be created on your mounted external volume using the `ISC_DATA_DIRECTORY` environment variable. Since we call that volume `/external` when running the container, let’s call the durable %SYS directory to be created on it `durable` and modify the command line in the previous section as follows:

```
$ docker run --name iris-durable --detach --publish 1973:1972
    --volume /nethome/pmartinez/iris_external:/external
    --env ISC_DATA_DIRECTORY=/external/durable
    intersystems/iris:latest-em
    --key /external/iris.key
696b479a52210d37da4c6d04883426d4a511d6746d89ec2a24cf93b29aa546ea
$ docker ps
CONTAINER ID  IMAGE                             COMMAND                 CREATED        STATUS
696b479a5221  intersystems/iris:latest-em  "/iris-main --key ..."  5 seconds ago  Up 3 seconds
    PORTS                     NAMES
    0.0.0.0:1972->1972/tcp  iris-durable
```

> [!IMPORTANT]
> The preceding command changes the host port which was published in the example before it (`1972`) to `1973` and the name of the container to `iris-durable`. You can use port `1972` and the name `iris` as you did before. However, to do so you must first stop and remove the previous container with the following commands:

```
$ docker stop iris
iris
$ docker rm iris
iris
```

To examine the instance-specific data of the InterSystems IRIS instance in the container, navigate to the durable %SYS directory on the mounted external volume on the host file system, for example:

```
$ cd /nethome/pmartinez/iris_external/durable
$ ls -l
total 30
drwxrwxr-x  7 irisowner irisowner  4096 Jan 19 10:03 csp
drwxr-xr-x  3 irisowner irisowner  4096 Jan 19 10:03 dist
drwxrwxr-x  5 irisowner irisowner  4096 Jan 19 10:03 httpd
-rw-rw-r--  1 irisowner irisowner 12713 Jan 19 10:04 iris.cpf
-rwxr-xr-x  1 irisowner irisowner  9527 Jan 19 10:04 _LastGood_.cpf
drwx------  1 irisowner irisowner  4096 Jan 30 18:27 mgr
```

For detailed information about running a container with durable %SYS, see [Durable %SYS for Persistent Instance Data](ADOCK_iris_durable.md); for information about upgrading, see [Upgrading InterSystems IRIS Containers](ADOCK_iris_upgrading.md).

<a id="AFL_containers_moreinfo"></a>

## 8 Learn More About InterSystems IRIS in Containers

Use the documentation and resources below to continue exploring what containers and InterSystems IRIS have to offer.

- [Docker Containers and InterSystems IRIS](https://learning.intersystems.com/course/view.php?name=Why%20Use%20Docker) (video)
- [Deploying and Customizing InterSystems IRIS Containers](https://learning.intersystems.com/course/view.php?name=DeployingCustomizingContainers) (above video and hands-on exercise)
- [Running InterSystems Products in Containers](ADOCK.md) (full documentation)
- Articles on InterSystems Developer Community:
  - [What is a Container?](https://community.intersystems.com/post/container-what-container)
  - [What is a Container Image?](https://community.intersystems.com/post/container-what-container-image)
  - [Using InterSystems IRIS Containers with Docker for Windows](https://community.intersystems.com/post/using-intersystems-iris-containers-docker-windows)
- [Docker Documentation](https://docs.docker.com/get-started/)
- [Using the InterSystems Kubernetes Operator](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=AIKO) — Use the InterSystems Kubernetes Operator (IKO), which defines a Kubernetes custom resource representing an InterSystems IRIS cluster, to deploy a sharded cluster, distributed cache cluster, or stand-alone instance on any Kubernetes platform on which it is installed.
