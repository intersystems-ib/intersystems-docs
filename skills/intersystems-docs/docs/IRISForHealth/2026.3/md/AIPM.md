---
id: AIPM
title: Introduction to InterSystems Package Manager
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 10
source_pdf: PDF/pdfs.zip!pdfs/pdfs/AIPM.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=AIPM"
generated_by: pdf2md.py 1.0.0
---

# Introduction to InterSystems Package Manager

## Contents

- [1 Purpose](#AIPM_purpose)
- [2 Getting Started](#AIPM_gettingstarted)
- [3 Overview of Module Definitions](#AIPM_moduledef)
- [4 Commands for IPM Configuration](#AIPM_commands_config)
- [5 Commands for Discovery](#AIPM_commands_info)
- [6 Commands for Module Lifecycle and Management](#AIPM_commands_modules)
- [7 Other Commands](#AIPM_commands_other)
- [8 See Also](#AIPM_seealso)

This page describes how to install InterSystems Package Manager (IPM) and get started with it. It also summarizes commands needed for [configuring IPM](#AIPM_commands_config), [discovering modules](#AIPM_commands_info), [managing modules](#AIPM_commands_modules), and [other tasks](#AIPM_commands_other).

<a id="AIPM_purpose"></a>

## 1 Purpose

InterSystems Package Manager (IPM) is a package manager for InterSystems products. Use IPM to search, install, update, remove, and publish modules (also known as packages). Each module could be an application, framework, tool, or technology example. With IPM, you can install:

- InterSystems class definitions and ObjectScript routines
- Front end applications
- Interoperability applications
- IRIS BI solutions
- IRIS data sets
- Embedded Python wheels or any other files

The modules can reside in multiple locations, depending on how you want to share code:

- The Open Exchange, a community registry at [https://openexchange.intersystems.com/](https://openexchange.intersystems.com/), which contains code and libraries not written or supported by InterSystems.
- Private registries
- Local directories

Initial setup code for IPM is provided as part of your InterSystems product distribution. Once you load and use this code, you can upgrade IPM, retrieving the most recent version of the code from the default registry.

<a id="AIPM_gettingstarted"></a>

## 2 Getting Started

To install IPM and start using it:

1. [Configure](GEPYTHON.md#GEPYTHON_prereqs) Embedded Python for the instance where you plan to install IPM.

  The most recent version of IPM requires Python 3.10 or later (except for 3.13, which is not supported).

2. Open an ObjectScript shell.
3. If you want to enable IPM only in a specific namespace, switch to that namespace.

  You can later enable it in other namespaces, if you change your mind.

4. Enter the following command (requires [`%Development_CodeModify:USE`](GSA.md#GSA_using_resources_admindev_dev)):

  ```objectscript
   do $system.OBJ.Load($System.Util.InstallDirectory()_"dist/install/misc/zpm.xml","ck")
  ```

  This loads the file *install-dir*`/dist/install/misc/zpm.xml`.

  You will see a series of messages as the installer extracts items and then loads and compiles code. The process can take a couple of minutes.

5. Enter **zpm** to launch the shell. The prompt looks something like this:

  ```
  =============================================================================
  || Welcome to the Package Manager Shell (ZPM). Version: 0.10.2             ||
  || Enter q/quit to exit the shell. Enter ?/help to view available commands ||
  || No registry configured                                                  ||
  || System Mode: <unset>                                                    ||
  || Mirror Status: NOTINIT                                                  ||
  =============================================================================
  IRIS for Windows <version information here>
  zpm:USER>
  ```

  You can now enter IPM shell commands. Notice that this message indicates that no registry is configured, so the next step is generally to configure IPM to use the default registry ([https://pm.community.intersystems.com](https://pm.community.intersystems.com)).

6. Enter one of the following commands, depending on whether you want to configure IPM in all namespaces:
  - Use `repo -reset-defaults` to configure IPM to use the default registry.
  - Use `enable -community` to configure IPM to use the default registry and also enable IPM in all namespaces.

Either command generates additional messages including these:

```
registry
        Source:                         https://pm.community.intersystems.com
        Enabled?                        Yes
        Available?                      Yes
        Use for Snapshots?              Yes
        Use for Prereleases?            Yes
        Is Read-Only?                   No
        Default Deployment Registry?    No
```

7. Optionally enter the command `install zpm` if you want to install the most recent version of IPM.
8. Now you can use the **search** command, which displays a list of packages that are available to install. The search command accepts wildcards. For example:

  ```
  zpm:USER>search *data*
  registry https://pm.community.intersystems.com:
  ccd-data-profiler             1.1.3
  databasesizemonitoring        1.0.0
  dataset-apachelog             1.0.5
  dataset-countries             1.1.4
  dataset-finance               1.0.8
  dataset-health                1.2.1
  dataset-medical               1.0.5
  dataset-oex-reviews           1.0.0
  dataset-simple-m-n            1.0.5
  dataset-titanic               1.0.0
  iris-data-analysis            1.0.0
  iris-datapipe                 2.0.5
  iris-dataviz                  0.0.1
  iris-energy-isodata           1.1.0
  iris-rest-api-databasemanager 1.0.0
  iristestdatagenerator         1.0.0
  test-data                     1.0.4
  ```

9. You may want to try using IPM to download and install a package. If so, make sure that you are in the namespace where you want the code to reside. Then use the following command in the IPM shell:

  ```
  install modulename
  ```

  Where *modulename* is the name of a module that is available to you (as seen by the **search** command). You will see a series of messages, that vary depending on which module is being installed. The downloaded files are in *<install-dir>*`/ipm/`*modulename*.

  The *modulename* directory has a subdirectory for the version that you downloaded. That subdirectory should contain a `README.md` file or other explanatory file. The `module.xml` file defines the module. Other directories and files vary by module.

<a id="AIPM_moduledef"></a>

## 3 Overview of Module Definitions

At a high level, use the following general process to define a module:

1. Identify the code and related artifacts that you want to package together and organize the files into a suitable directory structure. The goal is to have one directory that completely contains all the needed files.

  Typically, the code source files are in different subdirectories depending on the language used, and by the type of code as well (classes versus routines, for example). Related artifacts such as exported globals or other data files are generally contained in other directories.

  The directory structure may need to be aligned with the directory structure used by your source control integration.

2. Within this directory structure, create an IPM manifest file ([`module.xml`](https://github.com/intersystems/ipm/wiki/03.-IPM-Manifest-(module.xml))). This file describes what the module is, what it depends on, what code and resources it installs, and what to do before and after installation, optionally including running tests.

  There are two ways to start creating this file:

  - Copy the `module.xml` file from an existing package that looks similar to what you need.
  - Use the **generate** command, which prompts you for input and then generates a `module.xml` file.

Make sure that you understand the dependencies of the new module and declare them in the manifest. This includes both the system dependencies (such as the InterSystems IRIS version or the OS version) and dependencies on any other modules.

3. Use the **load** command to load the module into your local instance, specifying the location of the manifest file. For example:

  ```
  zpm:USER>load C:\InterSystems\IRISTest\ipm\mysample\1.0.0
  ```

<a id="AIPM_commands_config"></a>

## 4 Commands for IPM Configuration

The following commands configure how IPM works:

- [**init**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#init) – Configures the namespace for use of IPM (interactive). This sets up the local cache and allows for configuration of extensions for source control and IPM itself. Use this, for example, if you add a new namespace to the server.
- [**config**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#config) – Updates IPM settings.
- [**enable**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#enable) – Enables IPM in other namespaces from a namespace in which IPM is already installed.
- [**repo**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#repo) – Configures the current namespace to search for modules on a remote server or on the local file system.
- [**default-modifiers**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#default-modifiers) – Manages default modifiers to use for all package manager commands in the current namespace.
- [**unmap**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#unmap) – Remove IPM code and repository mappings in specified namespaces.

<a id="AIPM_commands_info"></a>

## 5 Commands for Discovery

The following commands enable you to obtain information about modules:

- [**search**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#search) – Lists modules in the current registry.
- [**list-installed**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#list-installed) – Lists installed modules in the current namespace.
- [**list-dependents**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#list-dependents) – Lists modules dependent on a specified module.
- [**namespace**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#namespace) – Switches to a namespace and lists the modules installed in that namespace. There is also an option to list modules in all namespaces.
- [**orphans**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#orphans) – Lists resources in the default code database (of the current namespace) that are not part of any module.

<a id="AIPM_commands_modules"></a>

## 6 Commands for Module Lifecycle and Management

The following commands apply to the process of installing, compiling, testing, packaging, and publishing modules:

- [**module-action**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#module-action) – Performs operations on modules: compiling, running tests, packaging, registering, and so on). Many of the other commands in this list are synonyms for **module-action** used with different keywords.
- [**install**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#install) – Installs a module from a configured repository.
- [**reinstall**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#reinstall) – Reinstalls a module from a repository.
- [**update**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#update) – Updates an installed module to a newer version and runs all the update steps needed.
- [**reload**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#reload) – Reloads module source into the namespace, without recompiling it.
- [**compile**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#compile) – Compiles resources in a module.
- [**makedeployed**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#makedeployed) – Marks resources as deployed, where possible.
- [**module-version**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#module-version) – Displays or modifies the version of a module.
- [**test**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#test) – Runs unit tests for a module, if defined.
- [**verify**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#verify) – Runs the unit tests that are specified to run in the `verify` phase.
- [**package**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#package) – Exports the module’s resources and bundles them into a module artifact (.tgz file).
- [**generate**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#generate) – Generates a stub `module.xml` for use as a starting place for a new module manifest.
- [**arrange**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#arrange) – Rearranges the resources in the given module manifest to follow the standard format.
- [**publish**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#publish) – Uploads the module to the repository for which deployment is enabled. Currently, there may only be one of these per namespace.
- [**unpublish**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#unpublish) – Removes a module from a repository.
- [**uninstall**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#uninstall) – Uninstalls a module that is currently installed locally.

<a id="AIPM_commands_other"></a>

## 7 Other Commands

The rest of the commands are as follows:

- [**help**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#help) – Shows help for the IPM shell or for an individual IPM command.
- [**version**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#version) – Prints the version numbers of the currently installed IPM and current registry.
- [**run-from-file**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#run-from-file) – Executes a sequence of IPM commands from a text or JSON script.
- [**load**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#load) – Loads a module from the specified directory or archive into the current namespace. Dependencies are also loaded automatically, provided that they can be found in repositories configured with the **repo** command. This command (and **import**) are useful when working with files that are not yet in any repo.
- [**import**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#import) – Imports classes from a file or file(s), reexporting to source control if needed.
- [**exec**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#exec) – Executes the given ObjectScript statement and displays any output from it. This IPM option enables you to accomplish additional tasks without having to exit the IPM shell.
- [**quit**](https://github.com/intersystems/ipm/wiki/02.-CLI-commands#quit) – Exits the IPM shell.

<a id="AIPM_seealso"></a>

## 8 See Also

- [IPM Wiki pages on GitHub](https://github.com/intersystems/ipm/wiki)
- [The IPM code on GitHub](https://github.com/intersystems/ipm)
- [Where to report issues on GitHub](https://github.com/intersystems/ipm/issues)
