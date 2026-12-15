---
id: GSA
title: System Administration Guide
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 246
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GSA.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=GSA"
generated_by: pdf2md.py 1.0.0
---

# System Administration Guide

## Contents

- [1 Using the Management Portal](#1-using-the-management-portal)
  - [1.1 Starting the Management Portal](#GSA_using_portal_start)
    - [1.1.1 Management Portal Login Page](#GSA_using_portal_login)
    - [1.1.2 Management Portal Web Application Structure](#GSA_using_portal_csp)
  - [1.2 Management Portal Overview](#GSA_using_portal_pages)
    - [1.2.1 Management Portal Home Page](#GSA_using_portal_pages_home)
    - [1.2.2 Management Portal Header](#GSA_using_portal_pages_header)
    - [1.2.3 Management Portal Ribbon](#GSA_using_portal_pages_ribbonbar)
    - [1.2.4 System Overview Information](#GSA_using_portal_pages_about)
  - [1.3 Navigating the Management Portal](#GSA_using_portal_navigation)
    - [1.3.1 Columns view](#GSA_using_portal_pages_ribbonbar_column)
    - [1.3.2 List View](#GSA_using_portal_pages_ribbonbar_list)
  - [1.4 Configuring the File Selector](#14-configuring-the-file-selector)
  - [1.5 Controlling Handling of SVG](#GSA_using_portal_svg)
  - [1.6 Management Portal Page Reference](#GSA_using_portal_functions)
    - [1.6.1 Home](#GSA_using_portal_home)
    - [1.6.2 Health](#162-health)
    - [1.6.3 Analytics](#GSA_using_portal_analytics)
    - [1.6.4 Interoperability](#GSA_using_portal_interop)
    - [1.6.5 System Operations](#GSA_using_portal_operations)
    - [1.6.6 System Explorer](#GSA_using_portal_datamgmt)
    - [1.6.7 System Administration](#GSA_using_portal_sysadmin)
- [2 Configuring System Information](#2-configuring-system-information)
  - [2.1 Memory and Startup Settings](#GSA_config_system_startup)
    - [2.1.1 Allocating Memory to the Database and Routine Caches](#GSA_config_system_startup_caches)
    - [2.1.2 Setting the Maximum Per-Process Memory](#GSA_config_system_startup_process)
    - [2.1.3 Configuring Shared Memory Heap (gmheap)](#GSA_config_system_startup_gmheap)
  - [2.2 IPv6 Support](#GSA_config_ipv6)
- [3 Configuring Namespaces](#3-configuring-namespaces)
  - [3.1 Rules for Namespace Names](#GSA_config_namespace_names)
  - [3.2 Create/Modify a Namespace](#GSA_config_namespace_create)
    - [3.2.1 Create an Interoperability-Enabled Namespace](#GSA_config_namespace_create_interop)
    - [3.2.2 Create a Foundation Namespace for Healthcare Interoperability](#GSA_config_namespace_create_foundation)
  - [3.3 Rename a Namespace or Modify Default Mappings](#GSA_config_namespace_dbmap)
  - [3.4 Delete a Namespace](#GSA_config_namespace_delete)
  - [3.5 Programmatically Configure a Namespace](#GSA_config_namespace_prog)
  - [3.6 See Also](#GSA_config_namespace_seealso)
- [4 Adding Mappings to a Namespace](#4-adding-mappings-to-a-namespace)
  - [4.1 Global Mappings](#GSA_config_namespace_addmap_global)
  - [4.2 Routine Mappings](#GSA_config_namespace_addmap_routine)
  - [4.3 Package Mappings](#GSA_config_namespace_addmap_pkg)
  - [4.4 Mapping to All Namespaces](#GSA_config_namespace_addmap_all)
  - [4.5 See Also](#GSA_config_namespace_addmap_seealso)
- [5 Configuring Local Databases](#5-configuring-local-databases)
  - [5.1 Database Considerations](#GSA_database_considerations)
    - [5.1.1 Database Size and Growth](#GSA_database_considerations_growth)
    - [5.1.2 The Database Cache](#GSA_database_considerations_cache)
    - [5.1.3 Database Total Limit](#GSA_database_considerations_limits)
    - [5.1.4 Database Configuration Considerations](#GSA_database_considerations_config)
    - [5.1.5 Large Block Size Considerations](#GSA_database_large_blocksize)
    - [5.1.6 Database Compatibility Considerations](#GSA_database_endianness)
  - [5.2 Rules for Database Names](#GSA_config_database_names)
  - [5.3 Multivolume Databases](#GSA_multivolume_database)
    - [5.3.1 Configuring a Multivolume Database](#GSA_multivolume_database_config)
    - [5.3.2 Moving or Copying Volume Files](#GSA_multivolume_database_org)
    - [5.3.3 New Volume Error Behavior](#GSA_multivolume_database_logs_errors)
    - [5.3.4 The Multi-Volume Properties Page](#GSA_multivolume_db_mvprop_page)
  - [5.4 Viewing Local Databases](#GSA_config_database_local)
  - [5.5 Creating a Local Database](#GSA_config_database_create)
  - [5.6 Editing a Local Database’s Properties](#GSA_config_database_edit)
    - [5.6.1 Editing Nonmirrored Local Database Properties](#GSA_config_database_edit_nonmirror)
    - [5.6.2 Editing Mirrored Local Database Properties](#GSA_config_database_edit_mirror)
  - [5.7 Relocating a Local Database](#GSA_config_database_relocate)
  - [5.8 Deleting a Local Database](#GSA_config_database_delete)
  - [5.9 Programmatically Configuring a Database](#GSA_config_database_prog)
  - [5.10 See Also](#GSA_config_database_seealso)
- [6 Extended Database Size](#6-extended-database-size)
  - [6.1 Enabling Extended Database Size](#GSA_extend_enable)
  - [6.2 Integrity Check](#GSA_extend_db_integ)
  - [6.3 Runtime Safeguard](#GSA_extend_runtime)
  - [6.4 Interaction with Database Properties](#GSA_extend_properties)
- [7 Configuring Remote Databases](#7-configuring-remote-databases)
  - [7.1 Adding a Remote Database](#GSA_config_database_remote_create)
  - [7.2 Deleting a Remote Database](#GSA_config_database_remote_delete)
  - [7.3 See Also](#GSA_config_database_remote_seealso)
- [8 Using Resources to Protect Assets](#8-using-resources-to-protect-assets)
  - [8.1 Types of Resources](#GSA_using_resources_about)
  - [8.2 System Resources](#GSA_using_resources_admindev)
    - [8.2.1 Administrative Resources](#GSA_using_resources_admindev_admin)
    - [8.2.2 The %Development_* Resources](#GSA_using_resources_admindev_dev)
    - [8.2.3 The %DocDB_Admin Resource](#GSA_using_resources_admindev_pcdocdbadmin)
    - [8.2.4 The %IAM Resource](#GSA_using_resources_admindev_pciam)
    - [8.2.5 The %System_Callout Resource](#GSA_using_resources_admindev_pcsystemcallout)
    - [8.2.6 The %Secure_Break Resource](#GSA_using_resources_admindev_pcsecurebreak)
    - [8.2.7 The %Service_Native Resource](#GSA_using_resources_admindev_pcservicenative)
  - [8.3 Database Resources](#GSA_using_resources_dbrsrcs)
    - [8.3.1 Database Resource Privileges](#GSA_using_resources_dbrsrcs_db)
    - [8.3.2 Shared Database Resources](#GSA_using_resources_dbrsrcs_shared)
    - [8.3.3 Default Database Resource](#GSA_using_resources_dbrsrcs_def)
    - [8.3.4 Unknown or Non-Valid Resource Names](#GSA_using_resources_unknonvalidrsrcnames)
    - [8.3.5 Namespaces](#GSA_using_resources_namespaces)
    - [8.3.6 IRISSYS, the Manager’s Database](#GSA_using_resources_dbrsrcs_mgr)
    - [8.3.7 IRISSECURITY, the Security Database](#GSA_using_resources_dbrsrcs_sec)
  - [8.4 Gateway Resources](#GSA_using_resources_gateway)
  - [8.5 Application Resources](#GSA_using_resources_app)
  - [8.6 Create or Edit a Resource](#GSA_using_resources_creating)
    - [8.6.1 Resource Naming Conventions](#GSA_using_resources_naming)
  - [8.7 Use Custom Resources with the Management Portal](#GSA_using_resources_customsmp)
    - [8.7.1 Define and Apply a Custom Resource to a Page](#GSA_using_resources_customsmpadd)
    - [8.7.2 Remove a Custom Resource from a Page](#GSA_using_resources_customsmpremove)
- [9 Privileges and Permissions](#9-privileges-and-permissions)
  - [9.1 How Privileges Work](#GSA_config_privs_how)
  - [9.2 Public Permissions](#GSA_config_privs_public)
  - [9.3 Check the Privileges of a Process](#GENSYM__3)
  - [9.4 Use Methods with Built-In Privilege Checks](#GSA_config_privs_methods)
  - [9.5 When Changes in Privileges Take Effect](#GSA_config_privs_when)
- [10 Roles](#10-roles)
  - [10.1 About Roles](#GSA_config_roles_about)
    - [10.1.1 About Role Assignment](#GSA_config_roles_about_assignment)
    - [10.1.2 Maximum Number of Roles](#GSA_config_roles_max)
  - [10.2 Roles, Users, Members, and Assignments](#102-roles-users-members-and-assignments)
    - [10.2.1 An Example of Multiple Role Assignment](#GSA_config_roles_assignments_exmultirole)
  - [10.3 Create Roles](#GSA_config_roles_creating)
    - [10.3.1 Naming Conventions](#GSA_config_roles_names)
  - [10.4 Manage Roles](#GSA_config_roles_managing)
    - [10.4.1 View Existing Roles](#GSA_config_roles_view)
    - [10.4.2 Delete a Role](#GSA_config_roles_delete)
    - [10.4.3 Give New Privileges to a Role](#GSA_config_roles_privsgrnt)
    - [10.4.4 Modify Privileges for a Role](#GSA_config_roles_privsmod)
    - [10.4.5 Remove Privileges From a Role](#GSA_config_roles_privsdel)
    - [10.4.6 Assign Users or Roles to the Current Role](#GSA_config_roles_membersadd)
    - [10.4.7 Remove Users or Roles From the Current Role](#GSA_config_roles_membersremove)
    - [10.4.8 Assign the Current Role to Another Role](#GSA_config_roles_assignedto)
    - [10.4.9 Remove the Current Role From Another Role](#GSA_config_roles_removefromanother)
    - [10.4.10 Modify a Role’s SQL-Related Options](#GSA_config_roles_sqlopts)
  - [10.5 Predefined Roles](#GSA_config_roles_predefined)
    - [10.5.1 %All](#GSA_config_roles_pcall)
    - [10.5.2 Default Database Resource Roles](#GSA_config_roles_defdbrsrc)
  - [10.6 Login Roles and Added Roles](#GSA_config_roles_added)
    - [10.6.1 A Note on Added Roles and Access in the Management Portal](#GSA_config_roles_addedportal)
  - [10.7 Programmatically Manage Roles](#GSA_config_roles_prgmgmt)
  - [10.8 Escalation Roles](#GSA_config_roles_escarole)
    - [10.8.1 Configuring Escalation Roles](#GSA_config_roles_escarole_configure)
    - [10.8.2 Using Escalation Roles](#GSA_config_roles_escarole_using)
    - [10.8.3 Auditing Escalation Roles](#GSA_config_roles_escarole_audit)
- [11 User Accounts](#11-user-accounts)
  - [11.1 User Account Properties](#GSA_config_user_accounts_properties)
    - [11.1.1 About User Types](#GSA_config_user_accounts_types)
  - [11.2 Manage User Accounts](#GSA_config_user_accounts_manage)
    - [11.2.1 Create a New User Account](#GSA_config_user_accounts_creating)
    - [11.2.2 Edit an Existing User Account](#GSA_config_user_accounts_editing)
    - [11.2.3 View a User Profile](#GSA_config_user_accounts_profile)
    - [11.2.4 Disable/Enable a User Account](#GSA_config_user_accounts_disableenable)
    - [11.2.5 Delete a User Account](#GSA_config_user_accounts_delete)
  - [11.3 Predefined User Accounts](#GSA_config_user_accounts_predefined)
    - [11.3.1 Notes on Various Accounts](#GSA_config_user_accounts_AcctNotes)
  - [11.4 Validate User Accounts](#GSA_config_user_accounts_validating)
- [12 Applications](#12-applications)
  - [12.1 Applications, Their Properties, and Their Privileges](#GSA_manage_applications_about)
    - [12.1.1 Applications and Their Properties](#GSA_manage_applications_props)
    - [12.1.2 Associating Applications with Resources](#GSA_manage_applications_andrsrcs)
    - [12.1.3 Applications and Privilege Escalation](#GSA_manage_applications_privesc)
    - [12.1.4 Check for Privileges Programmatically](#GSA_manage_applications_checking)
  - [12.2 Application Types](#GSA_manage_applications_types)
    - [12.2.1 Web Applications](#GSA_manage_applications_typecsp)
    - [12.2.2 Privileged Routine Applications](#GSA_manage_applications_typeprivrtn)
    - [12.2.3 Client Applications](#GSA_manage_applications_typecli)
    - [12.2.4 Document Database Applications](#GSA_manage_applications_typedocdb)
  - [12.3 Create and Edit Applications](#GSA_manage_applications_createedit)
    - [12.3.1 Create an Application](#GSA_manage_applications_create)
    - [12.3.2 Edit a Web Application: The General Tab](#GSA_manage_applications_edit_web)
    - [12.3.3 Edit a Privileged Routine Application, a Client Application, or Document Database Application: The General Tab](#1233-edit-a-privileged-routine-application-a-client-application-or-document-database-application-the-general-tab)
    - [12.3.4 Edit an Application: The Application Roles Tab](#GSA_manage_applications_smpapproles)
    - [12.3.5 Edit an Application: The Matching Roles Tab](#GSA_manage_applications_smpmatchroles)
    - [12.3.6 Edit an Application: The Cross-Origin Settings Tab](#GSA_manage_application_smpcors)
    - [12.3.7 Edit an Application: The Routines/Classes Tab](#GSA_manage_applications_smprtns)
    - [12.3.8 Set the Web Application for an Interoperability–Enabled Namespace](#GSA_manage_applications_web_app_interop)
  - [12.4 Built-In Applications](#GSA_manage_applications_systemapps)
- [13 Configuring TLS](#13-configuring-tls)
  - [13.1 Create or Edit a TLS Configuration](#GSA_config_tls_configs_createedit)
    - [13.1.1 Required Information for Certificates](#GSA_config_tls_configs_createedit_certs)
    - [13.1.2 Enabled Cipher Suites Syntax](#GSA_config_tls_configs_createedit_ciphersuites)
    - [13.1.3 A Note on InterSystems IRIS Client Applications Using TLS](#GSA_config_tls_configs_createedit_sscli)
  - [13.2 Delete a Configuration](#GSA_config_tls_configs_delete)
  - [13.3 Update Certificates for Existing Configurations](#GSA_config_tls_configs_update)
  - [13.4 Reserved and Required Configuration Names](#GSA_config_tls_configs_reserved)
  - [13.5 Creating, Editing, and Deleting TLS Configurations Programmatically](#135-creating-editing-and-deleting-tls-configurations-programmatically)
- [14 Managing Superservers](#14-managing-superservers)
  - [14.1 Introduction to the Superserver](#GSA_manage_superserver_intro)
  - [14.2 Supported Requests](#GSA_manage_superserver_supportedrequests)
  - [14.3 How It Works](#GSA_manage_superserver_howworks)
    - [14.3.1 System Default Superserver](#GSA_manage_superserver_howworks_systemdefault)
  - [14.4 How to Configure](#GSA_manage_superserver_configure)
    - [14.4.1 Using the Management Portal](#GSA_manage_superserver_configure_portal)
    - [14.4.2 Using ^SECURITY](#GSA_manage_superserver_configure_securityroutine)
    - [14.4.3 Using the CPF and CMF](#GSA_manage_superserver_configure_cpffile)
    - [14.4.4 Programmatically](#GSA_manage_superserver_configure_programmatic)
- [15 Support for OAuth 2.0 and OpenID Connect](#15-support-for-oauth-20-and-openid-connect)
  - [15.1 Supported Scenarios](#GSA_config_oauth_intro_scenarios)
  - [15.2 InterSystems IRIS Support for OAuth 2.0 and OpenID Connect](#152-intersystems-iris-support-for-oauth-20-and-openid-connect)
    - [15.2.1 Configuration Items on a Client](#GSA_config_oauth_intro_configclient)
    - [15.2.2 Configuration Items on the Server](#GSA_config_oauth_intro_configserver)
  - [15.3 Standards Supported in InterSystems IRIS](#GSA_config_oauth_intro_standards)
- [16 Config Store](#16-config-store)
  - [16.1 API Overview](#GSA_config_store_overview)
  - [16.2 Creating Configurations](#GSA_config_store_create)
  - [16.3 Descriptors](#GSA_config_store_descriptors)
    - [16.3.1 Additional Fields](#GSA_config_store_descriptors_allow)
    - [16.3.2 Secrets](#GSA_config_store_descriptors_secrets)
  - [16.4 Editing a Configuration](#GSA_config_store_modify)
  - [16.5 Deleting a Configuration](#GSA_config_store_delete)
  - [16.6 Importing and Exporting Configurations](#GSA_config_store_importexport)
  - [16.7 Privileges](#GSA_config_store_privileges)
  - [16.8 Auditing](#GSA_config_store_audit)
- [17 Configuring Task Manager Email Settings](#17-configuring-task-manager-email-settings)
  - [17.1 Email Configuration Settings](#GSA_config_taskmgr_email)
  - [17.2 Parameters for Subjects and Messages](#GSA_ParametersSubjMess)
- [18 Configuring National Language Support (NLS)](#18-configuring-national-language-support-nls)
  - [18.1 Using the NLS Pages of the Management Portal](#GSA_config_nls_portal)
    - [18.1.1 Configured Defaults](#GSA_config_nls_portal_defaults)
    - [18.1.2 Locale Definitions](#GSA_config_nls_portal_localedef)
    - [18.1.3 Import Locale](#GSA_config_nls_portal_import)
  - [18.2 Using the NLS Class Packages](#GSA_config_nls_classes)
- [19 Configuring Work Queue Manager Categories](#19-configuring-work-queue-manager-categories)
  - [19.1 Creating a Work Queue Manager Category](#GSA_config_wqm_new)
  - [19.2 Editing or Deleting a Work Queue Manager Category](#GSA_config_wqm_modify)
- [20 Maintaining Local Databases](#20-maintaining-local-databases)
  - [20.1 Databases General Information](#GSA_manage_databases_info)
  - [20.2 Database Free Space Information](#GSA_check_databases_freespace)
    - [20.2.1 Display Free Space Information Using the Management Portal](#GSA_freespace_with_portal)
    - [20.2.2 Display Free Space Information Using ^%FREECNT](#GSA_freespace_with_FREECNT)
  - [20.3 Database Details Page](#GSA_manage_databases_details)
  - [20.4 Compacting a Database](#GSA_compact_databases_freespace)
  - [20.5 Truncating a Database](#GSA_remove_databases_freespace)
  - [20.6 Defragmenting a Database](#GSA_defrag_databases_freespace)
  - [20.7 Compacting Globals in a Database](#GSA_glocomp_databases_freespace)
- [21 Controlling InterSystems IRIS Processes](#21-controlling-intersystems-iris-processes)
  - [21.1 Available Options](#GSA_manage_processes_options)
  - [21.2 Display Process Information](#GSA_manage_processes_display)
  - [21.3 Display Process Details](#GSA_manage_processes_details)
    - [21.3.1 Suspend or Resume a Process](#GSA_manage_processes_stop_suspend)
    - [21.3.2 Terminate a Process](#GSA_manage_processes_stop_terminate)
    - [21.3.3 Display Process Variables](#GSA_manage_processes_variables)
  - [21.4 Broadcast Messages to Terminals](#GSA_manage_processes_broadcast)
- [22 Services](#22-services)
  - [22.1 Available Services](#GSA_manage_services_avail)
    - [22.1.1 Notes on Individual Services](#GSA_manage_services_individ)
  - [22.2 Service Properties](#GSA_manage_services_props)
  - [22.3 Services and Authentication](#GSA_manage_services_andauthe)
  - [22.4 Services and Their Resources](#GSA_manage_services_andrsrcs)
- [23 Using the Task Manager](#23-using-the-task-manager)
  - [23.1 New Task](#GSA_manage_taskmgr_schedule)
  - [23.2 Task Types](#GSA_manage_taskmgr_schedule_new)
  - [23.3 On-demand Task](#GSA_manage_taskmgr_ondemand)
  - [23.4 Upcoming Tasks](#GSA_manage_taskmgr_viewupcoming)
  - [23.5 Task Schedule](#GSA_manage_taskmgr_viewschedule)
    - [23.5.1 Task Details](#GSA_manage_taskmgr_viewscheduletaskdetails)
    - [23.5.2 Scheduled Task History](#GSA_manage_taskmgr_viewscheduletaskhistory)
  - [23.6 Task History](#GSA_manage_taskmgr_viewschedule_history)
  - [23.7 Import Tasks](#GSA_manage_taskmgr_import)
  - [23.8 Using ^TASKMGR](#GSA_manage_taskmgr_routine)
    - [23.8.1 Changing Task Expiration Behavior](#GSA_manage_taskmgr_routine_expire)
  - [23.9 Custom Tasks](#GSA_manage_taskmgr_custom)
- [24 Using the Background Tasks Page](#24-using-the-background-tasks-page)
- [25 Managing InterSystems IRIS Licensing](#25-managing-intersystems-iris-licensing)
  - [25.1 Introduction to License Management](#GSA_license_server_all)
  - [25.2 License Servers and Network Considerations](#GSA_license_network)
  - [25.3 Configuring a License Server](#GSA_license_config)
  - [25.4 Loading Keys to a License Server](#GSA_license_license_server)
  - [25.5 Activating a License Key](#GSA_license_update_key)
  - [25.6 Updating a License Key](#GSA_license_upgrade)
  - [25.7 License Troubleshooting](#GSA_license_update_key_troubleshoot)
    - [25.7.1 Administrator Terminal Session](#GSA_license_update_key_troubleshoot_admin)
  - [25.8 Upgrading a License from the Operating System Command Line](#258-upgrading-a-license-from-the-operating-system-command-line)
  - [25.9 Determining License Capacity and Usage](#GSA_license_capacity)
  - [25.10 Methods to Show Local License Information](#GSA_license_capacity_local)
  - [25.11 Methods to Show License Server Information](#GSA_license_capacity_server)
  - [25.12 Identifying Users](#GSA_license_id)
    - [25.12.1 License Logins](#GSA_license_id_logins)
    - [25.12.2 Username Licensing](#GSA_license_id_username)
    - [25.12.3 License Login Special Considerations](#GSA_license_id_csp)
  - [25.13 Application Licensing](#GSA_license_applicense)
    - [25.13.1 Loading an Application License](#GSA_license_applicense_loaded)
    - [25.13.2 Application Licensing API](#GSA_license_applicense_api)
- [26 Managing InterSystems IRIS on Windows](#26-managing-intersystems-iris-on-windows)
  - [26.1 Managing Access to the InterSystems IRIS Instance](#GSA_using_windows_nonadminperm)
    - [26.1.1 The InterSystems Service](#GSA_using_windows_nonadminperm_groups)
    - [26.1.2 Restricting Access to the Installation Tree](#GSA_using_windows_nonadminperm_restrict)
    - [26.1.3 Changing the InterSystems Service Account](#GSA_using_windows_nonadminperm_change)
  - [26.2 InterSystems IRIS launcher](#GSA_using_windows_cube)
  - [26.3 Starting InterSystems IRIS](#GSA_using_windows_start)
  - [26.4 Stopping InterSystems IRIS](#GSA_using_windows_stop)
    - [26.4.1 Using the iris force Command](#GSA_using_windows_force)
    - [26.4.2 Remove Stop InterSystems IRIS Option](#GSA_using_windows_remove_stop)
  - [26.5 Help Information from the Command Prompt](#GSA_using_windows_iris)
  - [26.6 Connecting to InterSystems IRIS on the Command Line](#266-connecting-to-intersystems-iris-on-the-command-line)
- [27 Managing InterSystems IRIS on UNIX, Linux, and macOS](#27-managing-intersystems-iris-on-unix-linux-and-macos)
  - [27.1 UNIX Users, Groups and Permissions](#GSA_using_unix_users)
    - [27.1.1 Database and Database Directory Permissions](#GSA_using_unix_users_dbs)
  - [27.2 Startup on UNIX](#GSA_using_unix_startup)
    - [27.2.1 Daemon Resource Locks](#GSA_using_unix_startup_locks)
    - [27.2.2 iris.ids File](#GSA_using_unix_startup_cacheids)
    - [27.2.3 Startup Sequence](#GSA_using_unix_startup_sequence)
  - [27.3 Managing InterSystems IRIS](#GSA_using_unix_managing)
    - [27.3.1 Starting InterSystems IRIS](#GSA_using_unix_start)
    - [27.3.2 Running InterSystems IRIS](#GSA_using_unix_run)
    - [27.3.3 Stopping InterSystems IRIS](#GSA_using_unix_stop)
- [28 Connecting to Remote Servers](#28-connecting-to-remote-servers)
  - [28.1 Launcher Submenus](#GSA_connect_remote_launcher)
  - [28.2 Define a Remote Server Connection](#GSA_connect_remote_define)
  - [28.3 Specifying CSP Server Instance](#GSA_connect_remote_define_optserver)
  - [28.4 Connecting via Telnet](#GSA_connect_remote_telnet)
- [29 Manage InterSystems IRIS Instances: The iris Command](#29-manage-intersystems-iris-instances-the-iris-command)
  - [29.1 Options for Managing an Instance](#GSA_using_instances)
  - [29.2 Connecting to an Instance](#GSA_using_instance_connect)
  - [29.3 Controlling an Instance](#GSA_using_instance_control)
  - [29.4 The iris Command on Unix, Linux, and macOS](#GSA_using_instance_control_unix)
  - [29.5 The iris Command on Windows](#GSA_using_instance_control_windows)
  - [29.6 iris list, qlist, and all](#GSA_using_instance_control_details)
  - [29.7 Configuring Multiple Instances](#GSA_using_instance_multi)
    - [29.7.1 Set Port Numbers](#GSA_using_instance_port_numbers)
- [Appendix A: Configuring Third-Party Software to Work in Conjunction with InterSystems Products](#appendix-a-configuring-third-party-software-to-work-in-conjunction-with-intersystems-products)
- [Appendix B: Feature Tracker Collects Usage Statistics](#appendix-b-feature-tracker-collects-usage-statistics)
  - [B.1 Why InterSystems Gathers Statistics](#GSA_feature_tracker_why)
  - [B.2 Where Logs Are](#GSA_feature_tracker_logs)
  - [B.3 What Statistics are Gathered](#GSA_feature_tracker_stats)
  - [B.4 How to Deactivate Feature Tracker](#GSA_feature_tracker_turnoffon)
- [Appendix C: Configuring a CSP-Based Web Application](#appendix-c-configuring-a-csp-based-web-application)
  - [C.1 General Settings for a CSP-Based Web Application](#GSA_cspappdef_general)
  - [C.2 Security Settings](#GSA_cspappdef_security)
  - [C.3 Session Settings](#GSA_cspappdef_session)
    - [C.3.1 About the SameSite Attribute](#GSA_cspappdef_samesite)
  - [C.4 CSP File Settings](#GSA_cspappdef_file)
  - [C.5 Custom Pages](#GSA_cspappdef_custompage)
  - [C.6 Enabling Access to Pages and Classes](#GSA_cspappdef_details)
    - [C.6.1 AllowClass](#GSA_cspappdef_details_allowclass)
    - [C.6.2 AllowPrefix](#GSA_cspappdef_details_allowprefix)
    - [C.6.3 Allowing Percent Class Access](#GSA_cspappdef_details_allowpercent)
  - [C.7 How the CSP Server Handles Static Files](#GSA_cspappdef_static_files)
    - [C.7.1 Character Encoding of JavaScript Files](#GSA_cspappdef_static_files_encoding)

<a id="GSA"></a><a id="GSA_using_portal"></a>

## 1 Using the Management Portal

InterSystems IRIS® data platform enables you to perform system administration and management tasks via a web application, the InterSystems Management Portal.

<a id="GSA_using_portal_start"></a>

### 1.1 Starting the Management Portal

You can start the Management Portal in the following ways:

- On Microsoft Windows platforms, click **Management Portal** on the InterSystems IRIS launcher menu.
- In a browser, access the following URL, using the [<baseURL>](GCGI.md#GCGI_intro_howitworks_url) for your instance:

  ```
  https://<baseURL>/csp/sys/UtilHome.csp
  ```

For information about the Management Portal, see [Management Portal Overview](#GSA_using_portal_pages).

Depending on the authentication settings for your system, you may have to log in before going to the Portal home page. See [Management Portal Login Page](#GSA_using_portal_login) for an overview of login requirements. In addition, each functional area requires access to particular resources; see [Management Portal Web Application Structure](#GSA_using_portal_csp).

> [!IMPORTANT]
> *Microsoft Windows 2003 Users Trusted Site Security Setting* — The first time you visit the Management Portal, you may receive a warning about the web site being blocked. When prompted, add the site to the trusted sites zone. InterSystems also recommends you allow session cookies for Portal procedures to function properly.

<a id="GSA_using_portal_login"></a>

#### 1.1.1 Management Portal Login Page

Whether or not you must enter a username and password to use the Portal depends on the authentication settings of the Management Portal web application (`/csp/sys`). There are two conditions:

**Unauthenticated Access Only**

*Neither requires nor accepts a username and password* — If the Portal accepts only unauthenticated connections (the default setting for Minimal security installs), you do not require a username and password to access the Portal; you bypass the **Login** page when you use the methods in the previous section to start the Portal. If navigation does bring you to the login page (by clicking **Logout**, for example), you see the following message:

`Please click here to log in.`

**Authenticated Access**

*Requires a username and password* — If your security settings require authentication for the Management Portal web application and you are not already authenticated on the system, the login page displays asking you to enter a **User Name** and **Password**. After entering these fields, click **Login** to display the Management Portal home page.

> [!NOTE]
> To change your password, click your name in the [Management Portal Header](#GSA_using_portal_pages_header), which displays the change password dialog box.

> [!IMPORTANT]
> You can look up the **Authentication allowed** settings on the **Web Applications** page (**System Administration** > **Security** > **Applications** > **Web Applications**) by clicking **Edit** in the `/csp/sys` application row.

<a id="GSA_using_portal_csp"></a>

#### 1.1.2 Management Portal Web Application Structure

The main Portal web application is `/csp/sys`. To provide enforcement of privileges within the Management Portal, the Portal is further split into distinct web applications. The Management Portal itself is not responsible for preventing non-privileged users from performing actions; this is handled by the system API methods that the Portal calls. The Portal does, however, attempt to keep non-privileged users out of restricted pages to prevent `<PROTECT>` errors.

There are four types of user for the Portal, which roughly correspond to predefined resources within InterSystems IRIS:

| User Type | Resource | Web Application | Tasks |
| --- | --- | --- | --- |
| Security Manager | %Admin Secure<br>_ | /csp/sys/sec | View and edit list of users, roles, and<br>other security tasks. |
| Manager | %Admin Manage<br>_ | /csp/sys/mgr | Change system configuration and<br>define backup sets. |
| Operator | %Admin Operate<br>_ | /csp/sys/op | View system status pages and<br>perform backups. |
| Explorer (public<br>user) | Development *<br>_ | /csp/sys/exp | View home page, view classes,<br>routines, and globals, and use SQL<br>pages, provided the user has access<br>to the appropriate resources. |

<a id="GSA_using_portal_pages"></a>

### 1.2 Management Portal Overview

This section describes some common layout elements of Management Portal pages. The following topics are discussed:

- [Management Portal Home Page](#GSA_using_portal_pages_home)
- [Management Portal Header](#GSA_using_portal_pages_header)
- [Management Portal Ribbon](#GSA_using_portal_pages_ribbonbar)
- [System Overview Information](#GSA_using_portal_pages_about)

> [!NOTE]
> Anywhere in the Management Portal, moving your cursor over a menu item displays a description of that item.

<a id="GSA_using_portal_pages_home"></a>

#### 1.2.1 Management Portal Home Page

The Management Portal home page is titled **Welcome, <user>**. Next to the title, the ribbon contains the following options:

- Two **View** buttons, which let you specify how to display links in the menu column.
- A search bar, located on the right side of the ribbon. When you specify a word and press **Enter**, a list of all pages containing that word is displayed; then, you can click the destination page you want to display without having to navigate through the submenus.

> **Figure 1** — image omitted (see PDF page 13)

The following sections describe the areas of the home page:

- [Management Portal Menu Column](#GSA_using_portal_pages_menucol)
- [Management Portal Welcome Pane](#GSA_using_portal_pages_navpane)
- [Management Portal Message Pane](#GSA_using_portal_pages_msgpane)

<a id="GSA_using_portal_pages_menucol"></a>

**1.2.1.1 Management Portal Menu Column**

The menu column, located on the left edge of the home page, is the primary method of navigating the Portal.

For detailed information about navigating the Management Portal menus, see [Navigating the Management Portal](#GSA_using_portal_navigation).

For information about specific pages of the Management Portal, see [Management Portal Page Reference](#GSA_using_portal_functions).

<a id="GSA_using_portal_pages_navpane"></a>

**1.2.1.2 Management Portal Welcome Pane**

The welcome pane occupies the center of the home page, and includes shortcuts to pages you visit frequently. It contains the following fields:

- **Favorites** — Lists Management Portal pages you have selected as favorites (see [Action Pane](#GSA_using_portal_pages_ribbonbar_column_actionpane)); you can click each page title to go directly to that page.
- **Recent** — Lists the most recent pages you have displayed since the last time InterSystems IRIS was started.
- **Did you know?** — Displays tips.
- **Links** — Links to pages you might want to visit.

<a id="GSA_using_portal_pages_msgpane"></a>

**1.2.1.3 Management Portal Message Pane**

The message pane, located on the right edge of the home page, displays general system information and provides a link to the system dashboard. For more information about the dashboard, see [Monitoring InterSystems IRIS Using the Management Portal](GCM.md#GCM_dashboard).

If the instance is a mirror member, the message pane also displays the mirror it belongs to, its status and member type, and a link to the Mirror Monitor (see [Monitoring Mirrors](GHA.md#GHA_mirror_monitor)).

<a id="GSA_using_portal_pages_header"></a>

#### 1.2.2 Management Portal Header

The header, located at the top of every page in the Management Portal, can be used to navigate the Portal quickly.

> **Figure 2** — image omitted (see PDF page 14)

The header contains the following links:

- **Home** — Displays the [Management Portal home page](#GSA_using_portal_pages_home).
- **About** — Displays [system overview information](#GSA_using_portal_pages_about).
- **Help** — Displays the online documentation (help) for the page/topic you are viewing.
- **Contact** — Displays a contact page for the [InterSystems Worldwide Response Center (WRC)](https://www.intersystems.com/support-learning/support/).
- **Logout** — Logs you out and brings you to the **Login** page of the Management Portal.
- **Menu** — Displays a list of common tasks based on the roles the user holds.

The header also contains useful information, such as:

- **Server** — The name of the server running InterSystems IRIS.
- **Namespace** — The name of the namespace currently being used. To work in a different namespace, click the namespace name ( for example `%SYS`) and select the desired namespace.
- **User** — The name of the user logged in to the Management Portal. To change the password for the user, click the name.
- **Licensed to** — The customer name that appears in the license key information.
- **Instance** — The name of the InterSystems IRIS instance running on the server.

In addition, you can display a **System Mode** label (for example, **Test System**); for information, see [Memory and Startup Settings](#GSA_config_system_startup).

The left side of the Management Portal header displays the name of the product you are using.

<a id="GSA_using_portal_pages_ribbonbar"></a>

#### 1.2.3 Management Portal Ribbon

The ribbon lies directly beneath the header, and displays different contents specific to each page. As an example, the ribbon from the **Databases** page (**System Explorer** > **Databases**) is pictured below:

> **Figure 3** — image omitted (see PDF page 15)

Typical contents of the ribbon are:

- The title of the Management Portal page being displayed.
- The breadcrumbs to the current page, listed directly above the page title. Each page listed in the path is an active link, which you can use to return to a previously displayed submenu/list. When you have made unsaved changes on a page, an asterisk is appended to the breadcrumbs, such as **System > Configuration > Memory and Startup — (configuration** **settings)***. You are always prompted for confirmation before navigating away from unsaved changes.

> [!NOTE]
> The breadcrumbs do not list every page in the path, and the pages in the breadcrumbs do not always match those in the navigation menu. You can always navigate to a specific page by clicking **Home** to return to the Management Portal home page and using the search tool, which is described later on in this section.

- Several buttons that allow you to perform operations on the page. For example, the **Databases** page contains the buttons **Integrity Check** and **Integrity Log**.
- A refresh button, with information about when the page was last updated.

<a id="GSA_using_portal_pages_about"></a>

#### 1.2.4 System Overview Information

When you click **About** on the header of the Management Portal, a table displays with the following information:

- **Version** — Specific build information for this instance of InterSystems IRIS including platform, build number, and build date.
- **Configuration** — Name and location of the configuration (`.cpf`) file this instance is using.
- **Database Cache (MB)** — Space allocated for databases.
- **Routine Cache (MB)** — Space allocated for routines.
- **Journal file** — Name and location of current journal file.
- **SuperServer Port** — Port number on which the InterSystems IRIS server is running.
- **Web Server Port** — Port number on which the web server is running.
- **License Server Address/Port** — IP address of the InterSystems IRIS license server and port number on which it is running.
- **Licensed to** — Customer name that appears in the license key information.
- **Cluster support** — Indicates whether or not this instance is part of a cluster.
- **Mirroring** — Indicates whether or not this instance is a member of a mirror.
- **Time System Started** — Date and time this instance of InterSystems IRIS last started.
- **Encryption Key Identifier** — If encryption is activated, the GUID (global unique ID) of the encryption key.
- **NLS Locale** — National Language Support locale. For more information, see the [Using System Classes for National Language Support](GSTU.md#GSTU_customize_nls) and [Using the NLS Pages of the Management Portal](#GSA_config_nls_portal).
- **Preferred language for this session** — Drop-down list of languages in which the Management Portal has been localized and can be displayed. You can change the display language by selecting a new one from the drop-down. Initially, the preferred language for the browsing session is the one specified for the browser, or English if the browser language is not supported; after you select a preferred language in a particular browser, it is used by the Management Portal in that browser even if the browser language is changed.

<a id="GSA_using_portal_navigation"></a>

### 1.3 Navigating the Management Portal

The Management Portal has two different view modes to choose from for page navigation. You can switch between view modes at any time by clicking the desired **View** button in the Management Portal ribbon. The view modes are:

- [Columns view](#GSA_using_portal_pages_ribbonbar_column) — Displays page in columns; this is the default mode. This view mode allows you to select favorites and assign custom resources.
- [List view](#GSA_using_portal_pages_ribbonbar_list) — Displays page names in drop-down list.

> [!NOTE]
> In addition to using views to navigate the Management Portal, you can go directly to a page via the search tool, which is located in the ribbon; for more information, see [Management Portal Ribbon](#GSA_using_portal_pages_ribbonbar).

<a id="GSA_using_portal_pages_ribbonbar_column"></a>

#### 1.3.1 Columns view

The columns view displays submenus that you use to reach a destination page. If you click on a title/name in the final submenu, the destination page is displayed; if you click inside the box but not on the title/name itself, the [Action Pane](#GSA_using_portal_pages_ribbonbar_column_actionpane) is displayed on the right.

<a id="GSA_using_portal_pages_ribbonbar_column_actionpane"></a>

**1.3.1.1 Action Pane**

The action pane explains a menu option and lets you perform several actions related to it. To display the action pane, while in [Columns view](#GSA_using_portal_pages_ribbonbar_column), click inside the box that surrounds an option in the final submenu, but not on the option itself. You can do the following in the action pane:

- Add the destination page to the **Favorites** list on the home page, as described in [Management Portal Welcome Pane](#GSA_using_portal_pages_navpane).
- View the system resource required to load the page and assign a custom resource, as described in [Use Custom Resources with the Management Portal](#GSA_using_resources_customsmp).

> [!NOTE]
> If the name of a resource is truncated in the action pane, move the pointer over the name to see it in its entirety.

- Go to the destination page by clicking **Go**.

The action pane is available only in Columns view. When you navigate to a page using list view or the search tool, you cannot add it as a favorite or assign a custom resource.

<a id="GSA_using_portal_pages_ribbonbar_list"></a><a id="GSA_using_portal_fileselector"></a>

#### 1.3.2 List View

The list view displays lists that you use to reach your destination page, but does not let you specify a destination page as a favorite, or assign a custom resource. When you select the page you want to display, click **Go**.

### 1.4 Configuring the File Selector

Several functions in the Management Portal use a file selector to let users select files. By default, all files are accessible.

You can use the `%SYS.FileSystemAccess` API to create rules that specify what directories users are allowed to access. This requires the [predefined resource.](#GSA_using_resources_admindev_admin_filesystemaccess)

A `%SYS.FileSystemAccess` rule is defined by:

- `Purpose` - A name that identifies the context in which the rule applies. InterSystems IRIS predefines the `%GUIFileSelector` purpose to refer to the Management Portal's file selector.
- `Root` - The root directory to allow. Allowing access to a root directory allows all its files and subdirectories.

The following example creates two rules which only allow users to access `/dir1` and `/dir2` through the Management Portal's file selector:

1. Create two rules that specify the `%GuiFileSelector` as the `Purpose` and the root directories to allow:

  ```objectscript
  DO ##class(%SYS.FileSystemAccess).Create("/dir1", "%GUIFileSelector")
  DO ##class(%SYS.FileSystemAccess).Create("/dir2", "%GUIFileSelector")
  ```

2. Enable the purpose to make the rules take effect (purposes are disabled by default):

  ```objectscript
  DO ##class(%SYS.FileSystemAccess).EnablePurpose("%GUIFileSelector")
  ```

3. (Optional) Verify that the roots are the only ones allowed for that purpose:

  ```objectscript
  WRITE ##class(%SYS.FileSystemAccess).GetAllowedRootPaths("%GUIFileSelector", .allowedpaths)
  1
  zw allowedpaths
  allowedpaths("/dir1")=""
  allowedpaths("/dir2")=""
  ```

To delete an allowed path for a specified purpose, use `%SYS.FileSystemAccess.Delete()`:

```objectscript
DO ##class(%SYS.FileSystemAccess).Delete("/dir1", "%GUIFileSelector")
```

To delete all rules for a purpose, use `%SYS.FileSystemAccess.ClearPathsForPurpose()`. This does not delete the purpose itself, only the rules specifying the allowed paths, which means that users will not have access to any paths at all:

```objectscript
DO ##class(%SYS.FileSystemAccess).ClearPathsForPurpose("%GUIFileSelector")
```

To disable the purpose, use `%SYS.FileSystemAccess.DisablePurpose()`. If all purposes are disabled, then all files are accessible:

```objectscript
DO ##class(%SYS.FileSystemAccess).DisablePurpose("%GUIFileSelector")
```

Use `%SYS.FIleSystemAccess.ClearPurpose()` to delete the purpose and its associated rules:

```objectscript
DO ##class(%SYS.FileSystemAccess).ClearPurpose("%GUIFileSelector")
```

<a id="GSA_using_portal_svg"></a>

### 1.5 Controlling Handling of SVG

The Management Portal uses SVG in multiple places. By default, the SVG frame is accessed via the HTML `<embed>`, which not all browsers treat in the same way.

If the server detects that the browser is Safari, the Management Portal will automatically use the `<object>` tag instead. If you want the Management Portal to use the `<embed>` tag for Safari, enter the following command:

```objectscript
 set ^%SYS("Portal","SafariSVGEmbedTag")=1
```

If you want the Management Portal to use the `<object>` tag for all browsers, enter the following command:

```objectscript
 set ^%SYS("Portal","SVGObjectTag")=1
```

<a id="GSA_using_portal_functions"></a>

### 1.6 Management Portal Page Reference

The Management Portal is made up of a number of pages divided into the following functional areas:

- [Home](#GSA_using_portal_home) — Management Portal home page
- [Health](#GSA_using_portal_health) — Healthcare pages. Only for InterSystems IRIS® for Health and InterSystems Health Connect™.
- [Analytics](#GSA_using_portal_analytics) — InterSystems IRIS® data platform Business Intelligence pages
- [Interoperability](#GSA_using_portal_interop) — Productions pages
- [System Operations](#GSA_using_portal_operations) — System operation pages
- [System Explorer](#GSA_using_portal_datamgmt) — Database management pages
- [System Administration](#GSA_using_portal_sysadmin) — System administration pages

This document provides links to the appropriate section of documentation for each page of the Portal.

<a id="GSA_using_portal_home"></a><a id="GSA_using_portal_health"></a>

#### 1.6.1 Home

The home page contains a number of options for navigating the Management Portal. See [Management Portal Home Page](#GSA_using_portal_pages_home) for more information.

#### 1.6.2 Health

Healthcare-specific features in InterSystems IRIS for Health and Health Connect are displayed on pages available from the **Health** portion of the Management Portal. You need to install a Foundation namespace before accessing these health pages. For details, see [Creating a Foundation Namespace Using the Installer Wizard](AFNS_create_wizard.md).

> [!NOTE]
> In mirrored environments, health pages are only available through the active Primary member’s Management Portal. For more information, see [Configuring Mirroring for Healthcare Products](GHA.md#GHA_mirror_set_healthcare).

<a id="GSA_using_portal_analytics"></a>

#### 1.6.3 Analytics

The Business Intelligence pages are divided into the categories displayed in the **Analytics** portion of the Management Portal. See Introduction to the Business Intelligence User Interfaces.

<a id="GSA_using_portal_interop"></a>

#### 1.6.4 Interoperability

The productions pages are divided into the categories displayed in the **Interoperability** portion of the Management Portal. See Finding Information on Menu Items for more information.

<a id="GSA_using_portal_operations"></a>

#### 1.6.5 System Operations

The system operator pages are divided into the categories displayed in the **System Operations** portion of the Management Portal. The following table displays each category and the relevant documentation source.

| Menu Item | Information |
| --- | --- |
| System Dashboard | Monitoring InterSystems IRIS Using the Management Portal |
| Backup | Managing Online Backups |
| Databases | Maintaining Local Databases |
| Processes | Controlling InterSystems IRIS Processes |
| SQL Activity | Monitoring SQL Activity |
| Locks | Monitoring Locks |
| Journals | Journaling |
| Mirror Monitor | Monitoring Mirrors |
| Task Manager | Using the Task Manager |
| LDAP Configurations | View LDAP Configurations in the Portal as %Operator. |
| System Logs | Monitoring Log Files |
| System Usage | Monitoring System Performance |
| License Usage | Managing InterSystems IRIS Licensing |
| Interoperability Usage | Interoperability Usage |
| Background Tasks | JOB |
| Diagnostic Reports | Using the InterSystems IRIS Diagnostic Report |

<a id="GSA_using_portal_datamgmt"></a>

#### 1.6.6 System Explorer

The database management pages are divided into the categories displayed in the **System Explorer** portion of the Management Portal. The following table displays each category and the relevant documentation source.

| Menu Item | Information |
| --- | --- |
| Classes | Classes |
| SQL | Introduction to InterSystems SQL |
| Routines | Introduction to ObjectScript |
| Globals | Formal Rules about Globals |
| Tools | Provides classes that you can use to record, randomize and playback HTTP-based<br>scripts against various applications for the purpose of QA, scalability, and network<br>load testing. All classes related to the WebStress tool are deprecated and will be<br>removed in a future release. See %WebStress in the InterSystems Class Reference<br>for more information. |

<a id="GSA_using_portal_sysadmin"></a>

#### 1.6.7 System Administration

The system administrator pages are divided into the categories displayed in the **System Administration** portion of the Management Portal. The following table displays each category and the relevant documentation source.

| Menu Item | Information |
| --- | --- |
| Configuration | Configuration Pages table (below) |
| Security | System Management and Security |
| Licensing | Managing InterSystems IRIS Licensing |
| Encryption | Encryption Guide |

<a id="GSA_using_portal_sysadmin_config_tbl"></a>

**1.6.7.1 Configuration Pages**

The Configuration Pages are a subcategory of the [system administration](#GSA_using_portal_sysadmin) pages.

| Menu Item | Information |
| --- | --- |
| System Configuration | System Configuration Pages table (below) |
| Connectivity | Connectivity Pages table (below) |
| Mirror Settings | Configuring Mirroring |
| Database Backup | Configuring InterSystems IRIS Backup Settings |
| SQL and Object<br>Settings | SQL and Object Settings Pages table (below) |
| Device Settings | Device Settings Pages table (below) |
| National Language<br>Settings | Configuring National Language Support (NLS) |
| Additional Settings | Additional Settings Pages table (below) |

<a id="GSA_using_portal_sysadmin_sysconfig_tbl"></a>

**System Configuration Pages**

The System Configuration Pages are a subcategory of the [configuration](#GSA_using_portal_sysadmin_config_tbl) pages.

| Menu Item | Information |
| --- | --- |
| Memory and Startup | Configuring System Information |
| Namespaces | Configuring Namespaces |
| Local Databases | Configuring Databases |
| Remote Databases | Remote Databases |
| Journal Settings | Configuring Journal Settings |

<a id="GSA_using_portal_sysadmin_connectivity_tbl"></a>

**Connectivity Pages**

The Connectivity Pages are a subcategory of the [configuration](#GSA_using_portal_sysadmin_config_tbl) pages.

| Menu Item | Information |
| --- | --- |
| ECP Settings | Deploying a Distributed Cache Cluster |
| SQL Gateway Settings | Creating Gateway Connections |
| External Language<br>Servers | [Gateways] |

<a id="GSA_using_portal_sysadmin_sql_tbl"></a>

**SQL and Object Settings Pages**

The SQL and Object Settings pages are a subcategory of the [configuration](#GSA_using_portal_sysadmin_config_tbl) pages.

| Menu Item | Information |
| --- | --- |
| SQL | [SQL]. |
| Objects | Swizzling a Fieldname Property with %ObjectSelectMode=1 |
| TSQL Compatibility | TSQL Settings |
| ISQL Compatibility | ISQL Configuration Settings |
| System DDL Mappings | System Datatypes. |
| User DDL Mappings | User Datatypes |

<a id="GSA_using_portal_sysadmin_device_tbl"></a>

**Device Settings Pages**

The Device Settings pages are a subcategory of the [configuration](#GSA_using_portal_sysadmin_config_tbl) pages.

| Menu Item | Information |
| --- | --- |
| Devices | Devices Configuration Parameter File Reference |
| Device Subtypes | DeviceSubTypes |
| IO Settings | [IO] |
| Telnet Settings | [Telnet] |

<a id="GSA_using_portal_sysadmin_additional_tbl"></a>

**Additional Settings Pages**

The Additional Settings pages are a subcategory of the [configuration](#GSA_using_portal_sysadmin_config_tbl) pages.

| Menu Item | Information |
| --- | --- |
| Compatibility | [Miscellaneous] |
| Advanced Memory | [config] parameters |
| Monitor | SNMP: Monitoring InterSystems IRIS Using SNMP<br>OTel: Emit OpenTelemetry Signals |
| Source Control | Integrating InterSystems IRIS with Source Control Systems. |
| Startup | [Startup] |
| Task Manager Email<br>Settings | Configuring Task Manager Email Settings in the “System Administration Guide”. |

<a id="GSA_config_system"></a>

## 2 Configuring System Information

InterSystems IRIS® data platform stores system-wide configuration information in a file called the configuration parameter file (CPF). This file is an important tool, as it contains most of the configurable settings for an InterSystems IRIS instance. A default CPF is deployed with every instance and is located in the installation directory. You can modify the CPF directly in a text editor, or indirectly from the Management Portal or the Terminal. On UNIX® and Linux, you can also customize the CPF during deployment by specifying a configuration merge file, which InterSystems IRIS uses to update the default CPF before the instance starts for the first time. For more information about the CPF and its parameters, [Introduction to the Configuration Parameter File](RACS.md#RACS_cpf); for information about the configuration merge feature, see [Introduction to Configuration Merge](GCMF.md#GCMF_intro).

There are several startup settings that you must change for any newly installed instance, and others you should review. This page discusses the settings to consider initially.

<a id="GSA_config_system_startup"></a>

### 2.1 Memory and Startup Settings

When you first install InterSystems IRIS, you should review and adjust the memory allocations, among other configuration settings. There are three primary actions you must take in determining the way an InterSystems IRIS instance uses memory, as follows:

- Allocate memory to the database and routine caches, using the Memory and Startup page (**System Administration** > **Configuration** > **System Configuration** > **Memory and Startup**); see [Allocating Memory to the Database and Routine Caches](#GSA_config_system_startup_caches).
- Set the maximum memory an InterSystems IRIS process can use; see [Setting the Maximum Per-Process Memory](#GSA_config_system_startup_process).
- Configure the size of the shared memory heap, which determines the memory available to InterSystems IRIS for purposes other than the routine and database caches; see [Configuring Shared Memory Heap (gmheap)](#GSA_config_system_startup_gmheap).

> [!IMPORTANT]
> When InterSystems IRIS is first installed, database and routine cache memory allocation is set to **Automatically**, under which InterSystems IRIS allocates 25% of total physical memory for the database cache (global buffers).

  *This setting is not appropriate for production use*. For guidelines for allocating memory to an InterSystems IRIS instance’s routine and database caches and the shared memory heap, see [Configuring InterSystems IRIS Shared Memory](ARES_memory_configure.md).

Other than the memory settings, the Memory and Startup page includes the following:

- **Auto-start on System Boot** — On Windows systems, an InterSystems IRIS instance is configured by default to start automatically when the host system starts. You can change this behavior, so that the instance does not start automatically on system startup, by clearing this check box.

  On UNIX ® systems, InterSystems IRIS does not provide this option and does not restart when the host system restarts. If you want InterSystems IRIS to restart when the host system restarts, use OS-level scripting as appropriate for your environment.

> [!NOTE]
> You may occasionally need to *prevent* IRIS from starting with the host system while the host system is down (for example during [restores](GCDI.md#GCDI_backup_restore)). This can only be done at the OS level and is dependent on your configuration.

- **Superserver Port Number** — The superserver port is the TCP port used by an InterSystems IRIS instance to accept incoming client requests. When you change this setting (which should be done with caution, as many clients may be configured to connect to the instance using this port), the change will not take effect until you restart the instance.
- **System Mode** — You can enter a label to be displayed in the Management Portal header, or select one from the drop-down list.

Click **Save** to save your modifications to these settings.

> [!IMPORTANT]
> Some changes on this page require an InterSystems IRIS restart and some do not. If you modify a setting that requires a restart and save your changes, none of the changes take effect until you restart InterSystems IRIS, even those that by themselves do not require a restart. If a restart is required, the message `Modification saved. You must restart system for the new values to take` `effect.` displays. After you close the page, the warning message does not appear again to remind you that a restart is required, and it is therefore best to restart the instance immediately.

<a id="GSA_config_system_startup_caches"></a>

#### 2.1.1 Allocating Memory to the Database and Routine Caches

The database cache is system memory allocated for buffering data, and is sometimes referred to as the *global buffer pool*. The routines cache is system memory allocated for buffering routines.

When InterSystems IRIS is first installed, configuration of the database cache is set to the **Initial**, under which InterSystems IRIS allocates 25% of total system physical memory for the database cache (global buffers). *This setting is not appropriate* *for production use*. Before deploying the system for production use or before performing any tests or benchmarking intended to simulate production use, you must manually create an appropriate memory allocation for the database cache using the procedure described here.

By default, the configuration of the routine cache is set to **Automatic**, under which InterSystems IRIS allocates to the routine cache an amount of memory equal to 10% of the database cache for the default 8-kilobyte buffer size, with a minimum of 80 MB and a maximum of 1020 MB. For typical production instances, if the database cache size is appropriately configured, automatic allocation of the routine cache is sufficient; however, the ideal allocation for a given application depends on many factors, and adjustment may be necessary to optimize performance.

For guidelines for allocating memory on an InterSystems IRIS instance, including to the database and routine caches, see [Shared Memory Allocations](ARES_memory_plan_shared.md).

To allocate memory to the database and routine caches:

1. On the Management Portal, navigate to the Memory and Startup page (**System Administration** > **Configuration** > **System** **Configuration** > **Memory and Startup**).
2. For **Configure Database Cache (Global Buffers)**, select **Specify Amount** and enter the database cache memory allocation, in megabytes.

  If you have enabled database block sizes other than the default 8-kilobyte size using the [DBSizesAllowed](RACS.md#RACS_DBSizesAllowed) setting on the **Startup Settings** page (**System Administration** > **Additional Settings** > **Startup**), enter an allocation for each enabled block size; the range for each size is displayed on the page. Both block size and the maximum number of buffers available have implications for performance; to determine how many global buffers InterSystems IRIS will create for a particular block size, divide the allocation for a block size by the block size. For guidelines for selecting the appropriate block sizes for your applications, see [Large Block Size Considerations](#GSA_database_large_blocksize).

> [!IMPORTANT]
> If you are configuring a large ECP system, allocate at least 50 MB of 8 KB buffers for ECP control structures in addition to the 8 KB buffers required to serve your 8 KB blocks over ECP. See [Increase Data Server Database Caches for ECP Control Structures](GSCALE.md#GSCALE_ecp_develop_consider_memory).

3. For **Configure Routine Cache**, you can accept the default **Automatic** setting to allocate an amount of memory equal to 10% of the database cache for the default 8-kilobyte buffer size, or select **Specify Amount** and enter the routine cache memory allocation, in megabytes.

For more information about specifying the database and routine caches, see the [globals](RACS.md#RACS_globals) and [routines](RACS.md#RACS_routines) parameters in the *Configuration Parameter File Reference*.

<a id="GSA_config_system_startup_process"></a>

#### 2.1.2 Setting the Maximum Per-Process Memory

The **Maximum Per-Process Memory (KB)** setting on the Memory and Startup page specifies the maximum memory that can be allocated to a new process running on this InterSystems IRIS instance. The allowed range is 256 KB to 2147483647 KB; the default is the initial value of the [bbsiz](RACS.md#RACS_bbsiz) parameter. InterSystems recommends setting this equal to -1 (which resolves to the maximum value) for most circumstances.

> [!NOTE]
> It is not necessary to reset this value unless you have set it lower than its default. If you receive <STORE> errors, increase the size and restart the process that created the error.

Process private memory, which is used for symbol table allocation and various other memory requirements (for example I/O device access structures and buffers), is allocated in increasing extents as required by the application until the specified maximum is reached. Once private memory is allocated to a process, it is not deallocated until the process exits.

See [bbsiz](RACS.md#RACS_bbsiz) for more information about this setting, including how to change it programmatically. For a detailed discussion of process memory in InterSystems IRIS, see [Process Memory in InterSystems Products](AVMEM.md).

<a id="GSA_config_system_startup_gmheap"></a>

#### 2.1.3 Configuring Shared Memory Heap (gmheap)

The shared memory heap is the memory used by InterSystems IRIS for purposes other than the routine and database caches. This setting is not on the Memory and Startup page. You can configure **gmheap** on the **Advanced Memory** page (**System** **Administration** > **Configuration** > **Additional Settings** > **Advanced Memory**) or programmatically; for more information, see [gmheap](RACS.md#RACS_gmheap) in *Configuration Parameter File Reference*.

To see details of used and available memory for **gmheap**, navigate to the Shared Memory Heap Usage page (**System** **Operation > System Usage**) and click the **Shared Memory Heap Usage** link; for more information, see [Shared Memory Heap Usage](GCM.md#GCM_dashboard_performance_heapusagetable).

If your application will utilize a large number of SQL queries or if you plan on enabling parallel dejournaling, you will need to allocate additional memory to `gmheap`. For more information, see [Shared Memory Considerations](GSOC.md#GSOC_parallel_memory) and [System Requirements for Parallel Dejournaling](ARES_memory_plan_dejournal.md).

<a id="GSA_config_ipv6"></a>

### 2.2 IPv6 Support

You can enable or disable the use of IPv6 addresses in InterSystems IRIS by navigating to the **Startup Settings** page (**System** **Administration** > **Configuration** > **Additional Settings** > **Startup**) page; in the **IPv6** row, click **Edit**. Select **IPv6** to enable this option.

> [!NOTE]
> This option is visible only if the network to which this InterSystems IRIS instance is connected permits IPv6 addressing.

When IPv6 is enabled, InterSystems IRIS accepts IPv6 addresses, IPv4 addresses, or DNS forms of addressing (host names, with or without domain qualifiers); when IPv6 is disabled, InterSystems IRIS accepts only IPv4 addresses or DNS forms of addressing.

When dotted-decimal IPv4 addresses (for example, 192.29.233.19) are specified, an IPv4 connection is attempted; when colon-separated IPv6 addresses (for example, 2001:fecd:ba23:cd1f:dcb1:1010:9234:4085) are specified, an IPv6 connection is attempted. When a DNS name (for example, mycomputer.myorg.com) is specified, it resolves to an actual IP address: first, it attempts to make an IPv4 connection; then, if an IPv4 connection cannot be made, it attempts an IPv6 connection.

InterSystems IRIS allows Internet addresses to be supplied in DNS, IPv4 and IPv6 formats. For example, localhost, 127.0.0.1, and ::1 are representations of the loopback address in each format, respectively. Detailed information about IPv6 addressing can be found in the following Internet Engineering Task Force documents:

- [IP Version 6 Addressing Architecture (RFC 4291)](https://www.ietf.org/rfc/rfc4291.txt)
- [Application Aspects of IPv6 Transition (RFC 4038)](https://www.ietf.org/rfc/rfc4038.txt)
- [Format for Literal IPv6 Addresses in URL's (RFC 2732)](https://www.ietf.org/rfc/rfc2732.txt)

IPv6 addressing can also be checked and controlled using the **IPv6Format** method of the `%SYSTEM.Process` class (for the current process) or the **IPv6** method of the `Config.Startup` class (for the system generally).

Even though an InterSystems IRIS instance may be using an IPv4 network, IPv6 addresses can still be used as input to the various services provided that the IPv6 address supplied has a valid IPv4 equivalent. The loopback address used earlier in this section is such an example; *RFC 4291* describes several more formats. Thus, the various InterSystems services will accept either IPv4 or IPv6 addresses without error as long as the address form given can be validly converted for use on the connected network. So all of these forms (and several more) are acceptable

- localhost (DNS)
- 127.0.0.1 (IPv4)
- ::FFFF:127.0.0.1 (IPv4 mapped IPv6 format)
- 0:0:0:0:0:0:0:1 (full IPV6)
- ::1 (compressed IPv6)

as valid representations of the loopback address.

Generally, when asked for an Internet address that has been supplied to an InterSystems service earlier, InterSystems IRIS does not alter the address format. Addresses supplied in IPv4, or IPv6 format are returned as IPv4 or IPv6, respectively. The only exception is that addresses supplied as host names and translated by the Domain Name Server (DNS) may be returned in whatever form the DNS returns.

> [!NOTE]
> InterSystems IRIS does not support the use of wildcard characters or ranges in IPv6 addresses.

<a id="GSA_config_namespace"></a>

## 3 Configuring Namespaces

This page provides information on configuring namespaces in InterSystems IRIS® data platform. For background information, see [Namespaces and Databases](GORIENT.md#GORIENT_enviro). Also see [Adding Mappings to a Namespace](#GSA_config_namespace_addmap).

You can configure namespaces on the **Namespace** page of the Management Portal, which you can navigate to by selecting **System Administration** on the home page, then **Configuration**, then **System Configuration**, then **Namespaces**.

> [!NOTE]
> If mirroring with InterSystems IRIS® for Health or InterSystems Health Connect™, the `HSSYS` database must be

mirrored. If the new namespace will use at least one mirrored database, do not create the new namespace from the **Create New Namespace** page. Instead, create a Foundation namespace using the Installer Wizard (see [Create a Foundation Namespace for Healthcare Interoperability)](#GSA_config_namespace_create_foundation).

<a id="GSA_config_namespace_names"></a>

### 3.1 Rules for Namespace Names

The following rules apply to a namespace name:

- It must be between one and 64 characters long.
- It must start with an alphabetic character or a percent sign (%); the remainder can include alphanumeric characters, dashes, or underscores.

For information on system-supplied namespaces, see [System-Supplied Namespaces](GORIENT.md#GORIENT_enviro_namespace_system).

A namespace name is not case-sensitive; regardless of the case of the letters with which it is input, it is always stored and returned in uppercase letters.

<a id="GSA_config_namespace_create"></a>

### 3.2 Create/Modify a Namespace

To create a namespace, click **Create New Namespace** to display the **New Namespace** page, then do the following:

1. Enter a **Name** for the namespace. See [Rules for Namespace Names](#GSA_config_namespace_names).
2. You can **Copy from** an existing namespace, creating a duplicate of the selected namespace. In this case, all other options will be made unavailable except for the **Web application** check box described in step 6 below.
3. Choose whether the default database for globals is **local** or **remote**.
4. **Select an existing database for Globals** for the default Global mapping of this namespace or click **Create New Database**, which launches either the [database wizard](#GSA_config_database_create) or the [remote database wizard](#GSA_config_database_remote_create).
5. Optionally, you can choose whether the default database for routines is **local** or **remote**, then either use the **Select an** **existing database for Routines** drop-down to choose a database for the default Routine mapping of this namespace, or click **Create New Database**, which launches either the [database wizard](#GSA_config_database_create) or the [remote database wizard](#GSA_config_database_remote_create).
6. Select the **Create a default Web application for this namespace** check box if you are creating a web application that accesses this namespace.
7. Optionally, you can clear the Enable namespace for interoperability productions check box. If this check box is selected, the namespace is enabled for use with interoperability productions and limitations apply to the databases that it uses. For more information, see [Create an Interoperability-Enabled Namespace](#GSA_config_namespace_create_interop) below.
8. After entering the required information, click **Save** to add your namespace to the configuration.

Alternatively, you can create and modify namespaces from the Terminal using the `^NAMESPACE` utility. See [^NAMESPACE](GSTU.md#GSTU_seccli_namespace) for more information.

<a id="GSA_config_namespace_create_interop"></a>

#### 3.2.1 Create an Interoperability-Enabled Namespace

When you create a namespace on an InterSystems IRIS instance, the **Enable namespace for interoperability productions** check box is displayed at the bottom of the **New Namespace** page and is automatically selected.

> [!IMPORTANT]
> InterSystems does not support storing interoperability production runtime data, including the `^Ens.Queue` and `^Ens.Runtime` globals, in an ECP remote database. Reference data can be stored in an ECP remote database.

If this check box is selected, the namespace is enabled for use with interoperability productions. In this case, the system automatically performs additional configuration tasks when defining the new namespace, as follows:

- If the default globals database for this namespace is an existing database, it upgrades and recompiles some classes in that database.

> [!CAUTION]
> If you are also using this database in other namespaces, you might consider this change undesirable. When you create a new namespace in an InterSystems IRIS instance, carefully consider whether it is appropriate for this namespace to reuse an existing database.

- It defines global mappings, routine mappings, and package mappings that make the InterSystems IRIS system classes and data available to the namespace.
- It adds nodes to the *^%SYS* global.
- It creates a web application for the namespace, using the application name required by InterSystems IRIS: `/csp/`*namespace*.

Also, limitations apply to the databases used by this namespace. Specifically, none of these databases can be protected by any of the following resources: `%DB_IRISSYS`, `%DB_IRISSECURITY`, `%DB_IRISAUDIT`, `%DB_IRISMETRICS`, or `%DB_IRISLIB`. You must use other resources to protect the databases.

To create a namespace that is not interoperability-enabled, clear this check box before clicking **Save**.

<a id="GSA_config_namespace_create_foundation"></a>

#### 3.2.2 Create a Foundation Namespace for Healthcare Interoperability

To create a *Foundation* namespace and production for healthcare interoperability, use the [Installer Wizard](AFNS_create_wizard.md) rather than the **New Namespace** page. Once you have activated a Foundation namespace in the Installer Wizard, if you later need to modify an option, such as the routine database, you can use the [Namespaces](#GSA_config_namespace_dbmap) page.

<a id="GSA_config_namespace_dbmap"></a>

### 3.3 Rename a Namespace or Modify Default Mappings

You can rename a namespace, or change the databases to which your namespace is mapped without restarting InterSystems IRIS, using the following procedure:

1. Go to the **Namespaces** page (**System Administration** > **Configuration** > **System Configuration** > **Namespaces**).
2. On the **Namespaces** page, click the name of namespace you wish to modify.
3. Change or replace the existing name to rename the namespace.

> [!IMPORTANT]
> If you are renaming an interoperability-enabled namespace, you must take additional steps to complete the process.

  a. Open the InterSystems Terminal from the System Tray.
  b. Enter:

    **do ##class(%Library.EnsembleMgr).EnableNamespace("<NewNamespace>",1)**

    Where *<NewNamespace>* is the new name of the existing namespace.

  c. Go to the **Web Applications** page (**System Administration** > **Security** > **Applications** > **Web Applications**).
  d. Find the name of the application that corresponds to the old name of the namespace, and click **Delete**.
  e. Click the name of the application that corresponds to the new name of the namespace.
  f. Select **Namespace Default Application** and click **Save**.
  g. In the Terminal, enter:

    ```objectscript
    do ##class(%EnsembleMgr).DisableNamespace("<OldName>",1)
    ```

    Where *<OldName>* is the original name of the namespace that you are renaming.

4. Choose the **Default Database for Globals**, the **Default Database for Routines**, and the **Default Database for Temporary** **Storage** from the list of defined databases.

> [!NOTE]
> Selecting a database that is configured not to journal globals (that is, the **Journal globals** property is set to **No**) from the **Default Database for Temporary Storage** drop-down list is not the same as selecting `IRISTEMP`; for more information, see [Using Temporary Globals and IRISTEMP](GCDI.md#GCDI_journal_temps).

5. Click **Save**.

Users directly accessing the database at the time of the change may need to log out of and then back into InterSystems IRIS to update their namespace mappings.

<a id="GSA_config_namespace_delete"></a>

### 3.4 Delete a Namespace

You can delete a namespace, including all mappings associated with it, by using the [^NAMESPACE utility](GSTU.md#GSTU_seccli_namespace) or following the procedure below:

1. Navigate to the **Namespaces** page (**System Administration** > **Configuration** > **System Configuration** > **Namespaces**) and click **Delete** in the row of the namespace you want to delete.
2. On the **Delete Namespaces** page, if you want to delete the Web Gateway pages from the physical path, select the check box.
3. To delete the namespace and associated mappings, click **Perform Action Now**.

<a id="GSA_config_namespace_prog"></a>

### 3.5 Programmatically Configure a Namespace

InterSystems IRIS also provides programmatic tools that are useful for automating namespace configuration. You can use the `Config.Namespaces` class to create and configure namespaces; see the *InterSystems Class Reference* for more information.

Another method for configuring namespaces is to include the [CreateNamespace](RACS.md#RACS_createnamespace), [ModifyNamespace](RACS.md#RACS_modifynamespace), or [DeleteNamespace](RACS.md#RACS_deletenamespace) operations in conjunction with configuration merge. Configuration merge allows you to customize an InterSystems IRIS instance by applying a declarative merge file, which specifies settings and operations to apply to that instance. For more information about this feature, see [Introduction to Configuration Merge](GCMF.md#GCMF_intro) and [Create, Modify, and Delete Database Objects](GCMF.md#GCMF_iris_customizing_useful_db).

<a id="GSA_config_namespace_seealso"></a>

### 3.6 See Also

- [Namespaces and Databases](GORIENT.md#GORIENT_enviro) (which includes information on system-defined namespaces and databases)
- [Adding Mappings to a Namespace](#GSA_config_namespace_addmap)
- [Automating Configuration of InterSystems IRIS with Configuration Merge](GCMF.md)

<a id="GSA_config_namespace_addmap"></a>

## 4 Adding Mappings to a Namespace

As part of [configuring a namespace](#GSA_config_namespace), you can also map globals, routines, and class packages from other databases on the same or different systems.

This allows simple references to data which can exist anywhere and is the primary feature of a namespace. You can map whole globals or pieces of globals; this feature allows data to easily span disks.

> [!NOTE]
> Mappings are sorted alphabetically; if subscripts are specified, they are sorted by name and subscript. For more information, see [Formal Rules about Globals](GGBL.md#GGBL_structure).

> [!IMPORTANT]
> If there is mapped content with the same identifier as local content (such as a package, class, global, or routine name), the mapped content will be visible, rather than the local content. As such, you should be as specific with your mappings as possible, to prevent mapping away from existing content.

Be sure to follow [Rules and Guidelines for Identifiers](RCOS.md#RCOS_appx_identifiers) when naming content and creating mappings, to avoid any unwanted conflicts.

<a id="GSA_config_namespace_addmap_global"></a>

### 4.1 Global Mappings

You can add a mapping for a new global to your namespace at the global and subscript level, overriding the default database mapping for globals. This can be done using the [^NAMESPACE utility](GSTU.md#GSTU_seccli_namespace) or by following the procedure below in the Management Portal:

1. Navigate to the **Namespaces** page (**System Administration** > **Configuration** > **System Configuration** > **Namespaces**) and click **Global Mappings** in the row of the namespace where you want to map the global.
2. From the **Global Mappings** page click **New**.
3. Select the **Global database location** database where the global is located.
4. Enter the **Global name**. You can use the `*` character as part of the global name to specify multiple globals, for example `ABC*`.
5. Enter the **Global subscripts to be mapped**. The subscript reference must begin with an open parenthesis. Some examples follow:

  ```
  (1)
  ("A")
  (1):(5)
  ("A"):("Z")
  ("B",23,"m"):("E",5)
  (BEGIN):("X")
  ("Y"):(END)
  ```

> [!NOTE]
> When specifying a range (for example, `("A"):("Z")`, the range is “from-to” (not “from-through”) the specified subscripts; that is, the lower end of a defined subscript range is inclusive, while the upper end of the defined subscript range is exclusive. For example, `Name (1):(10)` includes `Name (1)` but does not include `Name (10)`; the exclusive upper range allows you to have a defined upper boundary when working with subscripted ranges, such as `Name ("a"):("b")`, where `Name ("aa")` and `Name ("aaaaa")` are equally valid ranges to precede `Name ("b")`.

  You can use the reserved words `BEGIN` and `END` to refer to the first and last possible subscripts; however, you cannot use the asterisk (`*`) wildcard with subscripted globals because global subscripts must be mapped individually.

  For more information about subscript-level mapping (SLM) ranges, see [Setting Up Global Mappings](GGBL.md#GGBL_structure_mapping).

6. Click **Advanced** to display the following:
  a. Select the **Collation**. Collation applies only to new subscript-level mapping globals.
  b. Select the **Lock Database Location**. For more information see [Global](RACS.md#RACS_Global) in the [Map] section of the *Configuration* *Parameter File Reference*.
7. Click **OK**.

> [!NOTE]
> **>>** displayed in the first column of the new mappings row indicates that you opened the mapping for editing.

8. To save the mappings in the `cpf` file, click **Save Changes**.

> [!IMPORTANT]
> While it is possible to add a mapping that changes the database location of an existing global, this does not actually move the global. As a consequence, the global becomes inaccessible, as it remains in the original database while the namespace expects to find it in the newly mapped database. For a new mapping for an existing global to be successful, you must relocate the global manually, for example using the Terminal or the Management Portal, by creating it on the new database and removing it from the original database.

<a id="GSA_config_namespace_addmap_routine"></a>

### 4.2 Routine Mappings

You can add mappings to your namespace at the routine level, overriding the default database mapping for routines of the namespace:

1. In the Management Portal:
  - Navigate to the **Namespaces** page (**System Administration** > **Configuration** > **System Configuration** > **Namespaces**) and click **Routine Mappings** in the row of the namespace where you want to map the global.
  - From the **Routine Mappings** page, click **New**.
  - Select the **Routine database location** database where the routine is located.
  - Enter the **Routine name**. The routine does not have to exist when you map it (that is, it can be the name of a routine you plan to create).
  - Click **OK**.

> [!NOTE]
> **>>** displayed in the first column of the new mappings row indicates that you opened the mapping for editing.

  - To save the mappings in the `cpf` file, click **Save Changes**.
2. In the `cpf` File:
  - Routine mappings can also be configured programmatically in the `[Map.<namespace>]` section of the `cpf`, where `<namespace>` represents the target namespace.

    For more details on using the `cpf` to define routine mappings, including advanced options like `_INC` (include files), `_INT` (intermediate code), and `_OBJ` (object code), see [Routine Mapping in CPF Documentation](RACS.md#RACS_routine).

3. Using the `^NAMESPACE` Utility:
  - You can use the `^NAMESPACE` utility in the Terminal to interactively create, edit, or delete routine mappings for a namespace. See [^NAMESPACE](GSTU.md#GSTU_seccli_namespace) for more information.

For example, using the preceding [Test Namespace Mapping](#GSA_config_namespace_addmap) example, if you plan to create a schedule routine (for example, BOSZZairline) in the airports database (in the `FlightSchedule` namespace) and you want it to be available to users in the `TravelAgent` namespace, navigate to the **Routine Mappings** page (in the `TravelAgent` namespace row), then click **New Routine** **Mapping**. Enter the information as shown in the following **Routine Mapping** dialog box:

> [!IMPORTANT]
> When you map one or more routines, be sure to identify all the code and data needed by those routines, and ensure that all that code and data is available in all the target namespaces. The mapped routines could depend on the following items:

- Include files
- Other routines
- Classes
- Tables
- Globals

  Use additional routine, package, and global mappings as needed to ensure that these items are available in the target namespaces.

<a id="GSA_config_namespace_addmap_pkg"></a>

### 4.3 Package Mappings

You can add a class package mapping, which makes all the classes within a package (and all the generated routines for those classes) in a specific database visible to another namespace. To do so, use the [^NAMESPACE utility](GSTU.md#GSTU_seccli_namespace) or follow the procedure below in the Management Portal:

1. Navigate to the **Namespaces** page (**System Administration** > **Configuration** > **System Configuration** > **Namespaces**) and click **Package Mappings** in the row of the namespace where you want to map the package.
2. From the **Package Mappings** page, click **New**.
3. Select the **Package database location** database where the package is located.
4. Select the **Package name**. The package does not have to exist when you map it (that is, it can be the name of a package you plan to create); you can specify a new package name, as follows:
  a. Click **New Package**.
  b. In the **New package name** text box, enter a name.
5. Click **OK**.

> [!NOTE]
> **>>** displayed in the first column of the new mappings row indicates that you opened the mapping for editing.

6. To save the mappings in the `cpf` file, click **Save Changes**.

> [!NOTE]
> When mapping packages from other namespaces or using an existing routine database as the default routine database for a given namespace InterSystems IRIS does not automatically rebuild the [extent index](GOBJ.md#GOBJ_model_extmgmt_extind) for the given namespace.

  You should [rebuild the extent index](GOBJ.md#GOBJ_model_extmgmt_extind) in these cases, as an up-to-date extent index is needed for various SQL features.

See [Package Mapping](GOBJ.md#GOBJ_packages_mapping) for a description of packages and the procedure for mapping them.

> [!IMPORTANT]
> When you map a package, be sure to identify all the code and data needed by the classes in that package, and ensure that all that code and data is available in all the target namespaces. The mapped classes could depend on the following items:

- Include files
- Routines
- Other classes
- Tables
- Globals

  Use additional routine, package, and global mappings as needed to ensure that these items are available in the target namespaces.

InterSystems IRIS also provides functionality to make a package available in [all namespaces](#GSA_config_namespace_addmap_all) through a single action.

<a id="GSA_config_namespace_addmap_all"></a>

### 4.4 Mapping to All Namespaces

In addition to mapping globals, routines, and packages to specific namespaces, you can map them to all namespaces. To enable this form of mapping:

1. First, create a namespace named `%ALL`, as described in [Create/Modify a Namespace](#GSA_config_namespace_create).

> [!NOTE]
> `%ALL` is not visible except for the purposes of mapping data; that is, it is not a real namespace, but a mechanism for mapping data to all namespaces.

2. Then, make the desired mappings in the `%ALL` namespace, as described in the following topics:
  - To map globals, see [Global Mappings](#GSA_config_namespace_addmap_global).
  - To map routines, see [Routine Mappings](#GSA_config_namespace_addmap_routine).
  - To map packages, see [Package Mappings](#GSA_config_namespace_addmap_pkg).

These `%ALL` mappings apply in all namespaces. You cannot create namespace-specific mappings to resources that are mapped in the `%ALL` namespace, as `%ALL` mappings override any namespace-specific mappings to the same resource.

> [!CAUTION]
> `%ALL` mappings apply to every namespace, including `%SYS`. It is possible to break certain features by creating a mapping that overrides a routine or global the instance relies on.

You should create mappings as narrowly as possible when using `%ALL`. Additionally, closely follow the [Rules and Guidelines for Identifiers](RCOS.md#RCOS_appx_identifiers); in particular, do not create `%ALL` mappings for any globals listed in [Global Names to Avoid](RCOS.md#RCOS_appx_identifiers_cos_avoid_global).

When you create a subscript-level mapping in the `%ALL` namespace, a mapping for the root global is automatically created to `%DEFAULTDB`. The `%DEFAULTDB` variable represents the default database for any given namespace.

<a id="GSA_config_namespace_addmap_seealso"></a>

### 4.5 See Also

- [Namespaces and Databases](GORIENT.md#GORIENT_enviro)
- [Configuring Namespaces](#GSA_config_namespace)
- [Automating Configuration of InterSystems IRIS with Configuration Merge](GCMF.md)

<a id="GSA_config_database"></a>

## 5 Configuring Local Databases

This page provides information on configuring local databases in InterSystems IRIS® data platform. Note that you can make most database configuration changes dynamically; you can create and delete databases and modify database attributes while the system is running.

<a id="GSA_database_considerations"></a>

### 5.1 Database Considerations

For background information, see [Namespaces and Databases](GORIENT.md#GORIENT_enviro). This section presents additional concepts relevant to system administrators.

> [!CAUTION]
> On Windows systems, *do not* use file compression on `IRIS.DAT` database files. (Files are compressed by right-clicking a file or folder in Windows Explorer and selecting **Properties**, then **Advanced**, then **Compress** **contents to save disk space**; once compressed, a folder name or filename is rendered in blue in Windows Explorer.) If you compress a `IRIS.DAT` file, the instance to which it belongs will fail to start, with misleading errors.

The following sections describe in detail how to create, configure, and maintain local databases. As a supplement, [Managing Database Size](https://learning.intersystems.com/course/view.php?id=2224) presents a brief video introduction to database sizing and expansion.

<a id="GSA_database_considerations_growth"></a>

#### 5.1.1 Database Size and Growth

InterSystems IRIS databases dynamically expand as needed (assuming free space is available), though you can specify a maximum size. By default, a database can grow until it reaches 32 TB when using the default 8 KB block size.

Databases can be expanded beyond their default size limits when the [Extended Database Size](#GSA_extend_db) feature is enabled. With the default 8 KB block size, databases can grow to 8 PB. For nondefault block sizes, the effective limits are proportional to the block size (for example, 64 PB with 64 KB blocks).

As noted below, the `IRISAUDIT` and `IRISMETRICS` databases must be configured to have no maximum size. Therefore make sure to place these databases where they can safely expand without impacting other critical file systems. In the case of `IRISMETRICS`, you could instead place this database where its size will be implicitly capped by the file system.

<a id="GSA_database_considerations_cache"></a>

#### 5.1.2 The Database Cache

Each InterSystems IRIS system maintains a database cache — a local, shared memory buffer used to cache data retrieved from the physical databases. This cache greatly reduces the amount of costly I/O operations required to access data and provides much of the performance benefits of InterSystems IRIS. (For information about allocating the database cache, see [Memory and Startup Settings](#GSA_config_system_startup).)

<a id="GSA_database_considerations_limits"></a>

#### 5.1.3 Database Total Limit

The absolute limit on the number of databases that can be configured within a single InterSystems IRIS instance (given sufficient storage space) is 15,998. There are other limitations as follows:

- The directory information for databases cannot exceed 256 KB. This means that if the average length of a database directory name is longer, an instance can have fewer total databases. The following formula describes this relation:

  *maximum_DBs* = 258048/ (*avg_DB_path_length* + 3)

  For example, if all database directory paths are of the form `c:\InterSystems\IRIS\mgr\DB`*NNNN*`\`, the average length is 33 bytes. Thus, the maximum number of databases is 7,168, calculated as follows: 258048/ (33 + 3) = 7168.

- Mirrored databases count twice toward the absolute limit of 15,998. If all databases on the instance are mirrored, the effective limit is 7,499 databases. This is because InterSystems IRIS creates two database definitions for mirrored databases; one for the directory path (c:\InterSystems\IRIS\mgr\DBNNNN\), and one for the mirror definition (:mirror:MIRRORNAME:MirrorDBName).
- The number of databases that can be in use simultaneously is limited by the operating system’s restriction on the number of open files (either per process or system-wide). InterSystems IRIS reserves approximately half of the operating system’s open file allocation for its own use and devices.

<a id="GSA_database_considerations_config"></a>

#### 5.1.4 Database Configuration Considerations

The following are tips to consider to consider when configuring databases:

- InterSystems IRIS provides a seamless option to spread data across multiple physical database (`IRIS.DAT`) files. Therefore, you can build applications with multiple databases or splitting data by global or subscript-level mappings, as appropriate.
- Keep database sizes within a manageable value based on the infrastructure available for administration tasks such as backup, restore, integrity checks, etc.
- When necessary, you can set up your database up to use [multiple volumes](#GSA_multivolume_database).
- It is recommended that stream globals (if storing streams within `IRIS.DAT` database files) be global mapped to a separate database, and that the stream database(s) be configured with a large (64 KB) block size.
- Depending on your workload, it may be beneficial to consider alternate (larger) block sizes than the default 8 KB database block size. For general guidelines, see [Large Block Size Considerations](#GSA_database_large_blocksize) below.

<a id="GSA_database_large_blocksize"></a>

#### 5.1.5 Large Block Size Considerations

In addition to the 8 KB (default) block size supported by InterSystems IRIS (which is always enabled), you can also enable the following block sizes:

- 16 KB (16384)
- 32 KB (32768)
- 64 KB (65536)

However, you should exercise caution when creating your database to use large block size because using them can impact the performance of the system. Consider the following before enabling and using large block sizes:

- If your application workload consists primarily of sequential inserts or sequential reads/queries, large block sizes may improve performance.
- If your application workload consists primarily of random inserts or random reads/queries, large block sizes may degrade performance. Since larger block sizes result in fewer blocks being cached for a given total size of database cache, to reduce the impact on random database access, you should also consider making more total memory available as database cache.
- For index-type databases, the default block size (8 KB) ensures optimum performance; larger block sizes potentially degrade performance. If you are considering larger block sizes for your data, you should consider mapping index globals to a separate 8 KB block size database.

To create a database that uses block sizes other than the supported blocks, do the following:

1. Enable the block sizes using the setting on the **Startup Settings** page (**System Administration** > **Additional Settings** > **Startup**); see [DBSizesAllowed](RACS.md#RACS_DBSizesAllowed).
2. Configure the database cache for the enabled block size on the **Startup Settings** page (**System Administration** > **Additional** **Settings** > **Startup**), as described in [Memory and Startup Settings](#GSA_config_system_startup).
3. Restart InterSystems IRIS.
4. Create the database as described in [Create Local Databases](#GSA_config_database_create).

<a id="GSA_database_endianness"></a>

#### 5.1.6 Database Compatibility Considerations

As described in the [Create a Local Database](#GSA_config_database_create) procedure, you can copy or move an InterSystems IRIS database to an instance other than the one in which it was created by copying or moving its `IRIS.DAT` file, or temporarily mount a database created in another instance on the same system. You can also restore a backup of a database (see [Backup and Restore](GCDI.md#GCDI_backup)) to an instance other than its original instance. To avoid data incompatibility, however, the following requirements must be met:

- The target (new) instance must use the same character width (8-bit or Unicode; see [Character Width Setting](GIEMISC.md#GIEMISC_charwidth)) and the same locale (see [Using the NLS Settings Page of the Management Portal](#GSA_config_nls_portal)) as the instance that created the database.

  The one exception to this requirement is that an 8-bit instance using a locale based on the ISO 8859 Latin-1 character set is compatible with a Unicode instance using the corresponding wide character locale. For example, a database created in an 8-bit instance using the **enu8** locale can be used in a Unicode instance using the **enuw** locale.

- If the source and target instances are on systems of different endianness, the database must be converted to the endianness of the target instance before being used.

  Depending on the platform, multibyte data is stored with either the most significant byte or the least significant byte in the lowest memory address (that is, first): when the most significant byte is stored first, it is referred to as “Big-endian;” when the least significant byte is stored first, it is referred to as “Little-endian.”

  When defining a database using an existing `IRIS.DAT` created on a system of different endianness, use the `cvendian` utility (see [Using cvendian to Convert Between Big-endian and Little-endian Systems](ACVENDIAN.md)) to convert the database before you use it. When restoring a backup of a database to a system of different endianness than the source system, see [Considering Endianness](GCDI.md#GCDI_backup_restore_migrate_endian).

- If a database has been updated to use the extended database format (see [Extended Database Size](#GSA_extend_db)), it cannot be mounted by a version of InterSystems IRIS earlier than InterSystems IRIS 2026.1. This restriction applies both to mounting a copy of the IRIS.DAT file directly and to accessing the database remotely via ECP.

<a id="GSA_config_database_names"></a>

### 5.2 Rules for Database Names

The following rules apply to a database name:

- It must be between one and 64 characters long
- It must start with an alphabetic character or an underscore; the remainder can include alphanumeric characters, dashes, or underscores

For information on system-supplied databases, see [System-Supplied Databases](GORIENT.md#GORIENT_enviro_database_system).

<a id="GSA_multivolume_database"></a>

### 5.3 Multivolume Databases

In the default configuration, your database uses a single `IRIS.DAT` file. You can configure your database to expand automatically into additional volumes (`IRIS–0001.VOL`, `IRIS–0002.VOL`, and so on) upon reaching a specified size threshold. You can also deliberately expand your database into additional volumes. Additional volumes may reside in the same directory as `IRIS.DAT` and/or a set of additional directories.

Using multiple volumes does not allow your database to exceed its maximum size; the aggregate size of your database volumes must still conform to the normal maximum. Instead, this feature allows your database to grow to that total size as a series of volume files, optionally over multiple file systems, for the sake of operating system and storage manageability.

Best practice is to keep volumes as large as possible within operating-system-level constraints. Because a multivolume database can include no more than 200 additional volumes across no more than 20 additional directories, using larger volumes and fewer directories helps avoid reaching these limits. Expand the database into additional directories only when extending the file system that contains the database is not practical. In general, use this feature only when required by external size constraints; it does not improve operations within InterSystems IRIS itself. Multiple volumes provide a simpler alternative to global and subscript-level mapping for managing such constraints.

You can manage the creation, configuration, and organization of database volumes [in the management portal](#GSA_multivolume_db_mvprop_page), [using the `^DATABASE` utility](GSTU.md#GSTU_seccli_database), or via the members of the `SYS.Database` class.

<a id="GSA_multivolume_database_config"></a>

#### 5.3.1 Configuring a Multivolume Database

Each database has a configurable *new volume threshold size* to control the automatic creation of new volumes. If this threshold is zero (the default), new volumes are not created. Otherwise, when `IRIS.DAT` or the current volume file reach the threshold size, a new volume is created.

When a new volume threshold is configured, the expansion size parameter of the database continues to function normally: automatic expansion triggered by application demand adds this size to the database, and if 0, the system selects a reasonable expansion amount. When new volumes are created by automatic expansion, they are created at this initial size; they are not initialized to be the new volume threshold. Therefore setting an appropriately large new volume threshold does not cause the database to expand in larger units than it would otherwise.

New volumes are created in a specific, configurable *new volume directory*. By default, all volumes are created and reside in the directory that contains `IRIS.DAT`. This is the simplest configuration. However, if file system constraints require it, you can distribute volume files into different directories.

The database maintains a *volume directory list*, a list of all directories used for volumes of this database. If no database volumes are located in directories other than the default this list is empty. Each additional volume directory contains an `iris.dbdir` file, which serves to identify the database directory that is using the volume directory and prevents multiple databases from using the same volume directory. This file is a text file containing one line, the primary database directory, and it can be inspected by the administrator at any time. It is never deleted; it persists across restarts, and it must exist with the expected contents in order for the database to be mounted. Note that additional volume directories do not have an `iris.lck` file; only the primary directory does.

New volumes can be created by the administrator at any time in the same directory or a different directory. This is true regardless of whether a new volume threshold is set or not. In this way, even if no file size limitation is specified, the database can be expanded into another file, file system, or storage device if it becomes needed.

<a id="GSA_multivolume_database_org"></a>

#### 5.3.2 Moving or Copying Volume Files

Moving or copying volume files requires that the database be dismounted or that InterSystems IRIS be cleanly shut down.

If the volume directory list is empty, so all volume files have been created in the same directory as the `IRIS.DAT`, the contents of that directory can be moved or copied just as a single-volume `IRIS.DAT` file can be.

When volume files are in one or more other directories, you can move database volumes freely among the directory containing `IRIS.DAT` and the volume directory list maintained in the database. When you next mount the database, it looks for volumes in these directories and mounts them correctly.

However, if volume files are moved to another location that is not in the volume directory list or the directory containing `IRIS.DAT`, you must [use the `^DATABASE` utility](GSTU.md#GSTU_seccli_database), option 16, **Manage multi-volume database properties** to update the volume directory list before the database will mount successfully.

This is particularly relevant when a database with volumes outside of the directory containing `IRIS.DAT` is copied to another system with a different directory structure. When using `^DATABASE` to modify the volume directory list, the additional volume directories in the updated list must either have no `iris.dbdir` file, or must have one that already matches the primary database directory. If the `iris.dbdir` file was copied from another system along with the volume files and the target system has a different directory structure. the `iris.dbdir` file should be deleted before modifying the volume directory list.

Similarly if the volume files are to be collapsed into a smaller set of directories, the administrator can use `^DATABASE` to update the set of directories and then delete the unused directories from the file system.

Regardless of whether additional volume directories are used, `IRIS.DAT` and all of the `IRIS-*.VOL` files that comprise a database must be treated as a set. They must be copied and restored as a set. A series of internal reference checks are automatically performed at mount time to avoid common mistakes and prevent mounting a database whose set of volumes does not appear intact.

Updating the volume directory list can only be done [using `^DATABASE`](GSTU.md#GSTU_seccli_database); the management portal does not include support for this process.

<a id="GSA_multivolume_database_logs_errors"></a>

#### 5.3.3 New Volume Error Behavior

- If creation of a new volume fails during automatic expansion, or if the database has already reached the maximum of 200 additional volumes, expansion continues in the last volume rather than triggering `<FILEFULL>` errors in the application.
- In the special case that expansion of the last volume runs out of space before reaching the new volume threshold and a different new volume directory has already been specified, a new volume will be created in the new volume directory to continue the expansion, leaving the last volume smaller than the threshold size.
- Other errors do not cause the system to produce volumes outside the parameters defined by the new volume threshold and the new volume directory. In particular, if an expansion in the specified new volume directory fails, the system does not automatically try other directories in the volume directory list.

<a id="GSA_multivolume_db_mvprop_page"></a>

#### 5.3.4 The Multi-Volume Properties Page

This management portal page allows you to view and configure the properties of the volumes that comprise your database. To reach this page, navigate to the **Local Databases** page (**System Administration** > **Configuration** > **System Configuration** > **Local Databases**) and click the **Volumes** button associated with the desired database.

The **Multi-Volume Properties** page displays the following information:

- **Directory**— The directory that contains the `IRIS.DAT` file associated with your database.
- **Number of Volumes**— The number of volumes in your database. A value of 1 indicates that only the `IRIS.DAT` file is in use, no `IRIS-*.VOL` files.
- **Total Database Size**— The aggregate size of your database, including all volumes.
- **New Volume Threshold Size**— The maximum size the current volume (or `IRIS.DAT`) can reach before triggering the creation of a new volume.
- **Directory for New Volumes**— The directory in which new volumes will be created.
- **Database Volumes**— A listing of the volumes that comprise your database, organized either by volume number or by the directory that contain them. Volume 0 is typically `IRIS.DAT`.

<a id="GSA_config_database_local"></a>

### 5.4 Viewing Local Databases

To view the local databases, navigate to the **Local Databases** page (**System Administration** > **Configuration** > **System Configuration** > **Local Databases**).

The **Local Databases** page displays the following information about the databases on your system:

- **Name** — Database name.
- **Mirror** — If the database is mirrored, the name of the mirror; for more information see [Add Databases to the Mirror](GHA.md#GHA_mirror_set_configdbs).
- **Directory** — Location of the `IRIS.DAT` file.
- **Size (MB)** — Size of the database in megabytes.
- **Status** — Specifies whether or not the database is mounted, unmounted, or dismounted; if it is mounted, specifies whether it has read-only or read-write permission. For more information, see “The Local Databases List Information” table in [Maintaining Local Databases](#GSA_manage_databases).
- **Resource Name** — The name of the database resource that governs access to the database; for more information, see [Using Resources to Protect Assets](#GSA_using_resources).
- **Encrypted** — Specifies whether or not the database is encrypted; for more information, see [Encryption Guide](AENCRYPT.md).
- **Journal** Specifies whether or not the database is journaled; for more information, see [Journaling](GCDI.md#GCDI_journal).
- **Delete**— Deletes the current database.
- **Globals**— Opens the **Globals** page, which displays globals associated with the current database.
- **Volumes**— Opens the **Multi-Volume Properties** page, where you can view and configure the volumes that comprise your database; for more information, see [The Multi-Volume Properties Page](#GSA_multivolume_db_mvprop_page).

You can use this page to:

- [Create a Local Database](#GSA_config_database_create)
- [Edit a Local Database’s properties](#GSA_config_database_edit)
- [Relocate a Local Database](#GSA_config_database_relocate)
- [Delete a Local Database](#GSA_config_database_delete)

<a id="GSA_config_database_create"></a>

### 5.5 Creating a Local Database

To create a local database:

1. Navigate to the **Local Databases** page (**System Administration** > **Configuration** > **System Configuration** > **Local Databases**).
2. Click **Create New Database** to open the **Database Wizard**.
3. Enter a database name in the text box. A database name must not already be in use within the InterSystems IRIS instance; also see [Rules for Database Names](#GSA_config_database_names).
4. The first time you create a local database in an InterSystems IRIS instance using a particular browser, you must either
  - Enter the name of the database directory, in which case this directory, containing the `IRIS.DAT` file, is created in `c:\InterSystems\mgr` once you confirm it.
  - Click the folder icon to browse to an existing directory, in which case the `IRIS.DAT` file is created in that directory.

Thereafter, by default a directory of the same name as the database name you provide, containing the `IRIS.DAT` file, is created in the same location as the previous database directory. For example, if you first create database `db22` in any directory under `c:\InterSystems\mgr`, when you click **Create New Database** again and enter `db33` in the **Enter the name** **of your database** box, `c:\InterSystems\mgr\db33` is automatically filled into the **Database directory** text box. If you change this to `c:\InterSystems\db33` and create `db33`, the base directory `c:\InterSystems` will be filled in the next time.

> [!NOTE]
> InterSystems does not support the use of symbolic links when configuring database directories.

5. Click **Next** to continue configuring the database. If a `IRIS.DAT` file already exists in the directory you specified, you are warned of this and can either
  - Click **Finish** to use the existing file, in which case all of the databases characteristics are determined by the `IRIS.DAT` file. You would typically do this when copying or moving a database from another instance, or temporarily mounting a database created in another instance on the same system.
  - Click **Back** to specify another directory, then click **Next** again to continue specifying the characteristics of the new database in the next step.
6. In the **Initial Size** text box, type the number of megabytes for your database size (the default is 1 MB).

> [!NOTE]
> You cannot create or edit a database so that its size is larger than the total available disk space. If the size you specify is within 90% of the disk's free space, you are warned and must confirm the action.

7. Select the desired block size from the **Block size for this database will be** drop-down list. By default, all new databases are created with a **Block Size** of 8 KB.

> [!CAUTION]
> Do not select block sizes other than 8 KB from the drop-down list unless you have read and understand the guidelines described in [Large Block Size Considerations](#GSA_database_large_blocksize).

8. If you require a multivolume database, change the value of **New volume threshold size** to a number greater than 0, then choose the radio button for TB, GB, or MB units. When `IRIS.DAT` reaches this size, a new database volume will be created. For more information see [Multivolume Databases](#GSA_multivolume_database).
9. Select whether or not you want to journal globals in this database from the **Journal globals?** drop-down list. See [Journaling](GCDI.md#GCDI_journal).

> [!NOTE]
> If you are configuring the database to store temporary globals, setting the **Journal globals** property to **No** is not the same as storing the temporary globals in `IRISTEMP`; for more information, see [Using Temporary Globals and IRISTEMP](GCDI.md#GCDI_journal_temps).

10. If encryption is activated, you can encrypt this database by selecting **Yes** for **Encrypt Database?**.

11. If the instance is part of a mirror, you can add this database to the mirror by selecting **Yes** for **Mirrored Database?**. See

[Add Databases to the Mirror](GHA.md#GHA_mirror_set_configdbs) for information about creating mirrored databases.

12. From this panel onward, you can click **Next**. to continue configuring the database or Finish to accept the remaining

defaults

13. Choose the resource to control access to this database:

- Default — %DB_%DEFAULT
- Existing — Choose from a list of existing database resources
- New — Create a new database resource (the new name defaults to %DB_*database name*)

> [!CAUTION]
> Database resources are [always associated with a database resource](#GSA_using_resources_dbrsrcs). InterSystems recommends not deleting this role.

14. Click **Next** to view a list of the database attributes.

15. Click **Finish** to add your database.

You are now ready to configure and manage your new database.

> [!NOTE]
> To protect you from accidentally corrupting a database, you cannot open or write to an operating system file called `IRIS.DAT`, even if it is not a mounted database.

<a id="GSA_config_database_edit"></a>

### 5.6 Editing a Local Database’s Properties

To edit a local database’s properties:

1. Navigate to the **Local Databases** page (**System Administration** > **Configuration** > **System Configuration** > **Local Databases**).
2. Click the name of the database.

  The information displayed varies depending on whether or not the database is mirrored. See the sections for:

  - [Nonmirrored Local Databases](#GSA_config_database_edit_nonmirror)
  - [Mirrored Local Databases](#GSA_config_database_edit_mirror)

<a id="GSA_config_database_edit_nonmirror"></a>

#### 5.6.1 Editing Nonmirrored Local Database Properties

If you are [editing](#GSA_config_database_edit) a nonmirrored database, the system displays the following properties ([Create a Local Database](#GSA_config_database_create) describes many of these fields).

- **Name**
- **Directory** (this setting must always reflect the location of the `IRIS.DAT` database file)
- **Encrypted** (cannot be changed)
- **Mirrored** — Click **Add to Mirror***mirror_name* to add the database to the mirror in which the InterSystems IRIS instance is the primary failover member. (This option is available only when the instance is the primary in a mirror.) See [Add an Existing Database to the Mirror](GHA.md#GHA_mirror_set_configdbs_existing).
- **Block Size (Bytes)** (cannot be changed)
- **Size (MB)** — There are three size settings, as follows:
  - Change **Current** to modify the current size of the database.

> [!NOTE]
> You cannot create or edit a database so that its size is larger than the total available disk space. If the size you specify is within 90% of the disk's free space, you are warned and must confirm the action.

  - **Expansion** sets the amount by which to expand the database when required; the default (and recommended) setting of zero (0) indicates 12% of current size or 10 MB, whichever is larger. When using 12% of the current size, the expansion size will not be greater than 1GB.
  - **Maximum** specifies the maximum size to which the database can grow, in megabytes; the default setting of zero (0) indicates no maximum. To modify this setting, you can enter a new number of MB, or you can precede a number by **+** or **-**, for example **+10** or **-20**, to enlarge or reduce the maximum by the specified amount. When you reduce the maximum size of a database, you are warned and must confirm the action. The IRISAUDIT and IRISMETRICS databases must be configured to have no maximum size.

    The maximum size cannot exceed the original database size limit unless Extended Database Size is enabled or the database already uses the extended format. See [Extended Database Size](#GSA_extend_db).

- **Resource Name** — Select the resource with which to associate the database. Click the resource icon next to the drop-down to display the Resources page so you can create a resource.
- **New Global** — Specify attributes for new globals.
- **Global Journal State** — Select to enable journaling, clear to disable. See [Journaling](GCDI.md#GCDI_journal).
- **Preserve global attributes on delete** — Specify whether a global’s directory entry and attributes should be preserved when it is deleted; attributes include collation, journaling status, and growth pointer. Select to preserve a global’s directory entry and attributes when the global is entirely deleted; clear to remove the directory entry and attributes.
- **Mount Read-Only** — Select to specify that the database be mounted as read-only; clear to specify that it be mounted as read-write.
- **Mount Required at Startup** — Select to indicate that the database must be mounted when InterSystems IRIS starts up; if the database cannot be mounted, InterSystems IRIS does not start. This lets you ensure that journal recovery and transaction rollback can be performed on the database before startup following a crash (as described in [Journaling](GCDI.md#GCDI_journal)). Clear to let InterSystems IRIS start without first mounting the database.

> [!NOTE]
> By default, this setting is selected for required InterSystems IRIS databases (for example, `IRISSECURITY`, `IRISLIB` and `IRISAUDIT`) and cannot be changed. The default is cleared but can be selected for databases that you create, as well as the `USER` and `ENSLIB` databases. For additional information about database status and explicitly dismounting and mounting databases, see “The Local Databases List Information” table in [Maintaining Local Databases](#GSA_manage_databases).

- **Stream Location** — Click the **Browse** button to select the directory in which streams associated with this database are stored. By default, the stream location for a local database is a subdirectory named `stream` in the database **Directory**, which is one of the above fields (for example, *install-dir*`\mgr\DB1\stream`).

> [!NOTE]
> InterSystems recommends that you use the default location.

- **New Volume Threshold** — (Optional. Used only for multivolume databases.) Enter a number and choose a unit (MB, GB, TB) to specify the size at which new database volumes are created.

<a id="GSA_config_database_edit_mirror"></a>

#### 5.6.2 Editing Mirrored Local Database Properties

If you are [editing](#GSA_config_database_edit) a mirrored database, the system displays the following properties ([Create a Local Database](#GSA_config_database_create) describes many of these fields).

> [!NOTE]
> Journaling is required for a mirrored database, therefore the **Global Journal State** setting does not appear.

- **Name**
- **Mirror Name** — Name by which the database is identified within the mirror; cannot be changed.
- **Directory** (this setting must always reflect the location of the `IRIS.DAT` database file)
- **Encrypted** (cannot be changed)
- **Stream Location** — Click the **Browse** button to select the directory in which streams associated with this database are stored. By default, the stream location for a local database is a subdirectory named `stream` in the database **Directory**, which is one of the above fields (for example, *install-dir*`\mgr\DB1\stream`).

> [!NOTE]
> Like other database-related data that is not contained in the database itself (see [Mirror Configuration Guidelines](GHA.md#GHA_mirror_set_config_guidelines)), a mirrored database’s file streams are *not* mirrored. (For information about file streams, see [Working with Streams](GOBJ.md#GOBJ_propstream).)

  InterSystems recommends that you use the default location.

- **Resource Name** — Select the resource with which to associate the database. Click the resource icon next to the drop-down to display the Resources page so you can create a resource.
- **Block Size (Bytes)** (cannot be changed)
- **Collation** — Among global attributes, only the collation attribute can be changed, for new globals only.
- **Preserve global attributes on delete** — Specify whether a global’s directory entry and attributes should be preserved when it is deleted; attributes include collation, journaling status, and growth pointer. Select to preserve a global’s directory entry and attributes when the global is entirely deleted; clear to remove the directory entry and attributes.
- **Mount Read-Only** — Select to specify that the database be mounted as read-only; clear to specify that it be mounted as read-write.
- **Mount Required at Startup** — Select to indicate that the database must be mounted when InterSystems IRIS starts up or becomes a mirror primary; if the database cannot be mounted, InterSystems IRIS does not start or become primary. This lets you ensure that journal recovery and transaction rollback can be performed on the database before startup following a crash (as described in [Journaling](GCDI.md#GCDI_journal)) and that open transactions on the former primary have been rolled back as part of failover. Clear to let InterSystems IRIS start without first mounting the database. For additional information about the **Mount Required at Startup** setting, see “The Local Databases List Information” table in [Maintaining Local Databases](#GSA_manage_databases).
- **Local Properties** — This area contains three size settings, as follows:
  - Change **Size** to modify the current size of the database.

> [!NOTE]
> You cannot create or edit a database so that its size is larger than the total available disk space. If the size you specify is within 90% of the disk's free space, you are warned and must confirm the action.

  - **Expansion** sets the amount by which to expand the database when required (and assuming free space is available); the default (and recommended) setting of zero (0) indicates 12% of current size or 10 MB, whichever is larger.
  - **Maximum** specifies the maximum size to which the database can grow, in megabytes; the default setting of zero (0) indicates no maximum. To modify this setting, you can enter a new number of MB, or you can precede a number by **+** or **-**, for example **+10** or **-20**, to enlarge or reduce the maximum by the specified amount. When you reduce the maximum size of a database, you are warned and must confirm the action. The IRISAUDIT and IRISMETRICS databases must be configured to have no maximum size.

    The maximum size cannot exceed the original database size limit unless Extended Database Size is enabled or the database already uses the extended format. See [Extended Database Size](#GSA_extend_db).

This area also contains the current, expansion, and maximum size settings for **Other System** — if the current instance is a failover member, this is the other failover member; if the current instance is an async member, this is the first failover member that the async could obtain the information from. For important information about how the properties of a mirrored database on the backup and async mirror members are synchronized with those on the primary, see [Mirrored Database Considerations](GHA.md#GHA_mirror_set_configdbs_consid).

- **New Volume Threshold** — (Optional. Used only for multivolume databases.) Enter a number and choose a unit (MB, GB, TB) to specify the size at which new database volumes are created.

<a id="GSA_config_database_relocate"></a>

### 5.7 Relocating a Local Database

To move a local database’s `IRIS.DAT` file to a different directory, do the following:

1. Make note of the current database directory. You can view this information from the **Local Databases** page (**System** **Administration** > **Configuration** > **System Configuration** > **Local Databases**).
2. Perform a clean shut down of the instance, such as by using the **iris stop** command.
3. Copy the `IRIS.DAT` file and the `stream` directory from the current database directory to the desired location. If this is a multivolume database, you must treat `IRIS.DAT` and all volume files as a set. See [Moving or Copying Volume Files](#GSA_multivolume_database_org) for details.

> [!IMPORTANT]
> If there is an `iris.lck` file in the database directory, do not attempt to move the database. This means the database is still in use, and attempting to move it could lead to unforeseen problems. Contact the [InterSystems Worldwide Response Center (WRC)](https://www.intersystems.com/support-learning/support/) for assistance.

> [!NOTE]
> InterSystems does not support the use of symbolic links when configuring database directories, and recommends choosing a fully resolved physical path for the new database location.

4. Open the `iris.cpf` file for the instance in a text editor. This file is usually located in the *installation directory*.
5. Locate the name of the database beneath the `[Databases]` section. Replace the old directory path with the new path, then save `iris.cpf`.
6. Delete the old database directory.
7. Start the InterSystems IRIS instance, and view the **Local Database** page to confirm that the directory is set to the new location.
8. If the database is mirrored, [activate and catch up](GHA.md#GHA_mirror_set_activate) the mirror.

> [!IMPORTANT]
> After you relocate a local database directory, you must also update any systems that access the database remotely (such as ECP application servers). On each remote system, update the remote database directory to the new location, as described in [Configuring Remote Databases](#GSA_config_database_remote).

<a id="GSA_config_database_delete"></a>

### 5.8 Deleting a Local Database

To delete a local database, click the **Delete** link in the appropriate row. The Delete Database page displays information about the database you are deleting, and lets you:

- Select the namespaces mapped to this database for deletion. You cannot delete a database if a namespace is mapped to it, so unless you select all of the listed namespaces you cannot delete the database.

  You cannot delete namespaces that are also mapped to other databases. When this is the case, a link is provided to take you to the Namespaces page, where you can [modify the database mappings](#GSA_config_namespace_dbmap) of the namespaces involved. After you delete all mappings to another database, that database will be removed from the list of databases you have to delete.

- You can choose to delete the database’s `IRIS.DAT` file, *if and only if*:
  - No other databases use this `IRIS.DAT` file.
  - You have marked all namespaces mapped to the database for deletion.

If these conditions are not met, you can still delete the database from the current configuration, but the `IRIS.DAT` file cannot be deleted.

- Confirm that you want to delete the database after reviewing information about it by clicking **Delete Database Now**.

If you cannot or chose not to delete the `IRIS.DAT` file, the database is still removed from the [Databases section](RACS.md#RACS_Databases) of the InterSystems IRIS parameters file and therefore from the list of local databases displayed by the Management Portal.

<a id="GSA_config_database_prog"></a>

### 5.9 Programmatically Configuring a Database

InterSystems IRIS also contains programmatic tools that are useful for automating database configuration. You can use the `Config.Databases` class to create and configure databases; see the *InterSystems Class Reference* for more information.

You can also configure databases using the [^DATABASE](GSTU.md#GSTU_seccli_database) command line utility.

Another method for configuring databases is to include the [CreateDatabase](RACS.md#RACS_createdatabase), [ModifyDatabase](RACS.md#RACS_modifydatabase), or [DeleteDatabase](RACS.md#RACS_deletedatabase) operations in conjunction with configuration merge. Configuration merge allows you to customize an InterSystems IRIS instance by applying a declarative merge file, which specifies settings and operations to apply to that instance. For more information about this feature, see [Introduction to Configuration Merge](GCMF.md#GCMF_intro) and [Create, Modify, and Delete Database Objects](GCMF.md#GCMF_iris_customizing_useful_db).

<a id="GSA_config_database_seealso"></a>

### 5.10 See Also

- [Namespaces and Databases](GORIENT.md#GORIENT_enviro)
- [Configuring Remote Databases](#GSA_config_database_remote)
- [^DATABASE](GSTU.md#GSTU_seccli_database)
- [Using Configuration Merge to Deploy and Reconfigure InterSystems IRIS](GCMF.md)
- [Using cvendian to Convert Between Big-endian and Little-endian Systems](ACVENDIAN.md)
- [Maintaining Local Databases](#GSA_manage_databases)

<a id="GSA_extend_db"></a>

## 6 Extended Database Size

Databases can be expanded beyond their default size limits (approximately 32 TB for 8 KB blocks, 64 TB for 16 KB blocks, 128 TB for 32 KB blocks, and 256 TB for 64 KB blocks). When this feature is enabled, databases with the default 8 KB block size can grow to 8 PB; for nondefault block sizes, the effective limits are proportional to the block size (for example, 64 PB with 64 KB blocks). No data conversion is necessary; the only change to an existing database is an update of the label block (block 1) to indicate that the required extensions to the internal database format are enabled. Once a database has been updated in this way, it will no longer be able to mount on a version of InterSystems IRIS® older than InterSystems IRIS 2026.1, neither directly from a copy of the updated `IRIS.DAT` file nor remotely via ECP. New data may be written using these new extensions to the database format (such as to represent block numbers for down pointers, right links, big string storage, etc.).

> [!NOTE]
> InterSystems currently does not recommend using the Extended Database Size feature with block sizes other than 8 KB blocks.

<a id="GSA_extend_enable"></a>

### 6.1 Enabling Extended Database Size

There is a system wide setting to allow Extended Database Size. When this setting is ON, as a database expands within 100 GB of the original limit, it will be automatically updated to the extended format. This setting is OFF by default so that a) the system will not generate database files that cannot be mounted by older systems and b) an integrity check can be run on all existing databases first as described below. Once any older-version ECP Application Servers, Mirror Members, or other systems that may need to mount this system's databases are upgraded, and after an integrity check on all existing databases has shown no errors, it is recommended to turn this setting ON.

Additional details on the Extended Database Size setting:

- When the setting is OFF, the system can still mount an extended format database, but it won't generate any anew.
- When this setting is ON, as a database expands within 100 GB of the original limit, it will be automatically updated to the extended format. This is true whether that expansion is due to explicitly setting the Current Size, or due to normal database expansion.
- Setting the **Maximum Size** of a database is restricted to the original limit unless either the setting is ON or the database in question is already using the extended format. When the setting is ON and Maximum Size is set greater than the original limit, it will be updated to use the extended format immediately. This can be used to generate an extended format database with a small size for test purposes, but otherwise it is recommended to leave the **Maximum Size** unset and allow databases to be updated to extended format only as size demands it.

The Extended Database Size is accessible as the property `ExtendedDatabaseSize` in the [[Miscellaneous]](RACS.md#RACS_miscellaneous) section of the CPF file, the Config.Miscellaneous class, and the Compatibility page of the Management Portal (**System Administration** > **Configuration** > **Additional Settings** > **Compatibility**).

<a id="GSA_extend_db_integ"></a>

### 6.2 Integrity Check

Bytes in the header of each database block unused by default are now used to store high-order bits of the right-link block number when the Extended Database Size is turned on. Unused bytes by default are set to zero when blocks are initialized and they are never modified. It is therefore expected - excluding anomalies such as cosmic rays or other sources of extremely isolated storage corruption - that these bytes are always zero on existing databases. However, in versions prior to InterSystems IRIS 2026.1, integrity check did not check the value of these bytes to confirm this expectation.

[Integrity check](GCDI.md#GCDI_integrity_verify) now checks the value of those unused bytes as well another unused byte that's reserved for future use. It reports any errors as type 40 `"Unused bytes in block header were unexpectedly nonzero"`, or type 41 `"Unused bytes in block header of bigstring block #NNN were unexpectedly nonzero."` In the exceedingly unlikely case that this error is found, the affected blocks can be corrected easily. Alternatively, the check of unused blocks in integrity check can be disabled temporarily and integrity check can be re-run to confirm that the database is otherwise okay, deferring corrective action until a more convenient time. Some action should be taken promptly, though, as it is possible for this error to mask a more serious error that would otherwise be reported by integrity check.

If errors of type 40 or 41 are detected by integrity check:

- To correct the blocks, run the following command from the `%SYS` namespace:

  ```objectscript
  Do ZeroUnusedBytes^REPAIR(dir,$listbuild(blk1,blk2,etc))
  ```

  Pass `dir` as the database directory and the list of affected blocks from the integrity check.

  It takes no user input but does output status messages. If called as a function, it returns 1 on success (or if the blocks didn't require repair) or 0 on error. Note that this uses switch 10 to pause users very briefly while performing the repair (similar to that experienced by namespace activation) and therefore may be best scheduled off peak hours. Rerun the integrity check again after this repair, as the repaired error could have masked additional errors in some circumstances.

- To temporarily disable the check of unused bytes in integrity check, from the `%SYS` namespace:

  ```objectscript
  Do UnusedBytesOn^Integrity(0)
  ```

  Replacing the `0` argument with a `1` turns it back on. If called as a function it returns the prior value, and omitting the argument returns the value without changing the setting. The setting is automatically reverted on the next startup.

- Call the Worldwide Response Center if you need help determining the best course of action.

<a id="GSA_extend_runtime"></a>

### 6.3 Runtime Safeguard

Until you choose to enable extended database sizes, having a non-zero value in those previously unused bytes will not cause problems. When a database file has not yet been updated to the extended format, the system zeroes the high bytes of the right link in memory upon reading from the database file to ensure that it is safe to adopt a version with this feature without taking special action for existing databases.

If this condition is found during normal database access, a warning will be logged to the `messages.log`:

`[Database.LinkHighRead]` `Read of database /path/to/db/ block NNNN found a non-zero value (X) in the high bytes of the right link but this database does not have extended sizes enabled. Run` `integrity check and correct any errors before enabling extended database sizes.`

Note that this warning is not logged if the block is read by utilities such as integrity check,  `^%GSIZE`, `^REPAIR`, or by the **VIEW** command, though the bytes are zeroed nonetheless to prevent any problems. When the block in memory has bytes zeroed in this way, that information is tracked in memory so that integrity check can still report on the error.

It is possible for the problem in the block to be self-correcting if it later gets modified or excised from the tree by database updates. Even if that were to happen however, integrity check must be run to detect any other affected blocks.

If a database were updated to the extended format but had non-zero values in the high bytes of the right link, the error would be reported by integrity check as an incorrect right link, and could lead to an error such as `<DATABASE>` or `<BLOCKNUMBER>`. If the database had a non-zero value in the reserved unused byte, it would still be reported as type 40 or 41, `"Unused` `bytes ... unexpectedly nonzero"`.

<a id="GSA_extend_properties"></a>

### 6.4 Interaction with Database Properties

There are several properties of a database for which the new limit is relevant. The behavior when a large size is selected is tailored to each property:

- **Size** may be set higher than original limit if Extended Database Size is ON, or if the database already has the extended format.
- **Maximum Size** is recommended to be left at zero to allow unlimited expansion driven by demand. A non-zero value higher than the original limit may be set if Extended Database Size is ON or if the database already has the extended format, and the database will be converted to extended format. This can be used for test purposes to generate an extended format database without requiring it to be extremely large, but otherwise it is not recommended to be used as a way to prematurely update a database to extended format.
- **Expansion Size** is recommended to be left at zero to allow the system to select an expansion size. The limit for **Expansion Size** remains at the smaller original limit in all cases.
- **New Volume Threshold** may be set to a value higher than the original limit if and only if the database already has extended format.
- **New Global Growth** / **Pointer Block** settings are recommended to be left unchanged. The limit for this setting is given by the format.
- The **BlockFormat** property in the `SYS.Database` class has the value `2` if the database has the original format and `3` if it has the extended format. This is also displayed annotated as **Base** or **Extended** in `^DATABASE` option 9 and the Management Portal’s database details page.

Note that the Management Portal interface prevents saving the properties if they are out of bounds whereas the `SYS.Database` class and `^DATABASE` utility generally silently reduce values that are out of bounds. (An exception is the **New Global** **Growth** / **Pointer Block** where a value over the limit is treated as an error).

<a id="GSA_config_database_remote"></a>

## 7 Configuring Remote Databases

This page describes how to add and delete remote databases. A *remote database* is a database that is physically located on another server system, as opposed to a *local database* which is physically located on the local server system.

<a id="GSA_config_database_remote_create"></a>

### 7.1 Adding a Remote Database

You can define a remote database on the local server if the database’s host is configured on that server as a distributed cache data server. For instructions for adding a data server, see [Configuring an Application Server](GSCALE.md#GSCALE_ecp_deploy_portal_app).

To add a remote database, follow these steps:

1. Navigate to the **Remote Databases** page (**System Administration** > **Configuration** > **System Configuration** > **Remote** **Databases**) and click **Create Remote Database** to launch the wizard.
2. Select the data server that hosts the database from the **Remote Server** drop down.
3. Choose how you want to specify the remote database directory from the **Remote Directory** radio buttons:
  - **Select databases from a list** lets you choose from a drop-down list of database directories on the remote server. If the remote data server cannot currently be reached, the drop-down list is empty.
  - **Enter your own database specification** lets you enter the database directory directly, but the Portal does not validate your entry.
4. Enter a database name (its name on the local server; it does not need to match its name on the remote server); see [Rules for Database Names](#GSA_config_database_names). You have defined a remote database.
5. You can optionally specify the directory in which streams associated with this database are stored. By default, the stream location for a remote database is the InterSystems IRIS `Temp` directory (*install-dir*`\mgr\Temp`).

> [!NOTE]
> InterSystems recommends that you use the default location.

6. Click **Save** to configure the remote database.

You can click the **Edit** link for a remote database at any time to modify the remote database fields.

<a id="GSA_config_database_remote_delete"></a>

### 7.2 Deleting a Remote Database

To delete a remote database, click the **Delete** link in the appropriate row. The Delete Database page displays information about the database you are deleting, and lets you:

- Select the namespaces mapped to this database for deletion. You cannot delete a database if a namespace is mapped to it, so unless you select all of the listed namespaces you cannot delete the database.

  You cannot delete namespaces that are also mapped to other databases. When this is the case, a link is provided to take you to the Namespaces page, where you can [modify the database mappings](#GSA_config_namespace_dbmap) of the namespaces involved. After you delete all mappings to another database, that database will be removed from the list of databases you have to delete.

- Confirm that you want to delete the database after reviewing information about it by clicking **Delete Database Now**.

This action simply removes the database from the local instance’s remote database configuration; the actual database and its local configuration on its host are not affected.

<a id="GSA_config_database_remote_seealso"></a>

### 7.3 See Also

- [Configuring an Application Server](GSCALE.md#GSCALE_ecp_deploy_portal_app)
- [Configuring Local Databases](#GSA_config_database)

<a id="GSA_using_resources"></a>

## 8 Using Resources to Protect Assets

Authorization protects InterSystems IRIS® data platform components from inappropriate use. InterSystems uses the following terminology when discussing these components:

- An *asset* is something that is protected. For instance, an InterSystems IRIS database is an asset, the ability to connect to InterSystems IRIS using SQL is an asset, and the ability to perform a backup is an asset.
- *Resources* protect assets. Sometimes there is a one-to-one correspondence between assets and resources – that is, a single asset (such as a database) is protected by one resource. In other cases, multiple assets are protected by a single resource, in order to simplify security management. For example, a variety of system management functions are protected by a single resource.

  Each instance of InterSystems IRIS can have up to 10,240 resources.

- A *privilege* grants permission to do something with one or more assets protected by a resource, such as being able to *read* the *orders database*. A privilege is written as a resource name followed by a permission separated by a colon, such as `%DB_Sales:Read`.

  For more information on privileges, see [Privileges and Permissions](#GSA_config_privs).

This topic addresses issues related to resources and the assets that they protect. InterSystems IRIS includes a set of resources for assets that it protects — and provides access for users based on the rights that they hold. You can also define your own resources.

> [!NOTE]
> To avoid potential incompatibilities with future versions, user-defined code should not [check directly for predefined resources](#GSA_config_privs_checking), such as `%Admin_Secure`; user-defined code should only check for [user-defined resources](#GSA_using_resources_creating).

<a id="GSA_using_resources_about"></a>

### 8.1 Types of Resources

There are multiple resource types:

- System resources — For controlling the ability to perform various actions for an InterSystems IRIS instance. For more information on these resources, see [System Resources](#GSA_using_resources_admindev).

  These resources are `%Admin_ExternalLanguageServerEdit`, `%Admin_FileSystemAccess`, `%Admin_Journal`, `%Admin_Manage`, `%Admin_OAuth2_Client`, `%Admin_OAuth2_Registration`, `%Admin_OAuth2_Server`, `%Admin_Operate`, `%Admin_RoleEdit`, `%Admin_Secure`, `%Admin_Task`, `%Admin_UserEdit`, `%Development`, `%Development_CodeModify`, `%Development_Export`, `%Development_SQL`, `%Development_IDE`, `%Development_Shell`, `%Development_Debug`, `%DocDB_Admin`, `%IAM`, `%System_Callout`, `%System_Attach`, and `%Secure_Break`.

- Database resources — For controlling read and write access to InterSystems IRIS databases. For more information on these resources, see [Database Resources](#GSA_using_resources_dbrsrcs).

  The database resources for a newly installed InterSystems IRIS instance are `%DB_IRISLOCALDATA`, `%DB_IRISAUDIT`, `%DB_IRISLIB`, `%DB_IRISLOCALDATA`, `%DB_IRISSYS`, `%DB_IRISSECURITY`, `%DB_IRISMETRICS`, `%DB_IRISTEMP`, `%DB_ENSLIB`.

- Gateway resources — For controlling access to external language servers. For more information on these resources, see [Gateway Resources](#GSA_using_resources_gateway).

  The gateway resources for a newly installed InterSystems IRIS instance are `%Gateway_Object`, `%Gateway_SQL`, and `%Gateway_ML`.

- Service Resources — For controlling the ability to connect to InterSystems IRIS using various InterSystems connection technologies. For more information on these resources and the functionality that they control, see [Services](#GSA_manage_services).

  Not all services have associated privileges — only those services for which InterSystems IRIS provides user-based access; other services, such as data check, are not user-based and, as a result, do not have associated security resources. For more information on managing services, see [Services](#GSA_manage_services).

  The service resources are `%Native_ClassExecution`, `%Native_Concurrency`, `%Native_GlobalAccess`, `%Native_Transaction`, `%Service_CallIn`, `%Service_ComPort`, `%Service_Console`, `%Service_DocDB`, `%Service_EscalateLogin`, `%Service_Login`, `%Service_Object`, `%Service_SQL`, `%Service_Telnet`, `%Service_Terminal`, and `%Service_WebGateway`.

- Application resources — Either for controlling the whole of a user-defined application or for perform authorization checks anywhere in user code. For information on these resources generally, see [Application Resources](#GSA_using_resources_app). For information on creating these resources, see [Create or Edit a Resource](#GSA_using_resources_creating).

<a id="GSA_using_resources_admindev"></a>

### 8.2 System Resources

InterSystems IRIS comes with a set of built-in resources that govern actions in relation to the installed InterSystems IRIS instance. System resources include:

- [Administrative Resources](#GSA_using_resources_admindev_admin)
- [The %Development_* Resources](#GSA_using_resources_admindev_dev)
- [The %DocDB_Admin Resource](#GSA_using_resources_admindev_pcdocdbadmin)
- [The %IAM Resource](#GSA_using_resources_admindev_pciam)
- [The %System_Callout Resource](#GSA_using_resources_admindev_pcsystemcallout)
- [The %Secure_Break Resource](#GSA_using_resources_admindev_pcsecurebreak)

System resources also include the resources associated with resource-based services. For more details on services, see [Services](#GSA_manage_services).

> [!NOTE]
> The `%SQLTuneTable` resource is for use by InterSystems IRIS only; do not include it as part of a privilege in any roles.

<a id="GSA_using_resources_admindev_admin"></a>

#### 8.2.1 Administrative Resources

The administrative resources are:

- [%Admin_ExternalLanguageServerEdit](#GSA_using_resources_admindev_admin_extlangservedit)
- [%Admin_FileSystemAccess](#GSA_using_resources_admindev_admin_filesystemaccess)
- [%Admin_Journal](#GSA_using_resources_admindev_admin_journal)
- [%Admin_Manage](#GSA_using_resources_admindev_admin_manage)
- [%Admin_OAuth2_Client](#GSA_using_resources_admindev_admin_oauth2_client)
- [%Admin_OAuth2_Registration](#GSA_using_resources_admindev_admin_oauth2_registration)
- [%Admin_OAuth2_Server](#GSA_using_resources_admindev_admin_oauth2_server)
- [%Admin_Operate](#GSA_using_resources_admindev_admin_operate)
- [%Admin_RoleEdit](#GSA_using_resources_admindev_admin_roleedit)
- [%Admin_Secure](#GSA_using_resources_admindev_admin_secure)
- [%Admin_Tasks](#GSA_using_resources_admindev_admin_tasks)
- [%Admin_UserEdit](#GSA_using_resources_admindev_admin_useredit)

> [!NOTE]
> Privileges on `%Admin_*` resources allow users to carry out administrative functions without having any database privileges (`%DB_<database-name>:R/W`). For example, a user such as a system operator with the `%Admin_Operate:Use` privilege can perform backups without holding privileges on any of the databases being backed up. This is because there is no reason for the operator to have access to the contents of databases other than through applications such as the InterSystems IRIS database backup system.

<a id="GSA_using_resources_admindev_admin_extlangservedit"></a>

**8.2.1.1 %Admin_ExternalLanguageServerEdit**

This resource controls the ability to create, modify, or delete an external language server (also known as a gateway), including changing the [gateway resource](#GSA_using_resources_gateway) associated with it and using the methods in the %SYSTEM.java.SQL and %SYSTEM.python.SQL classes.

This resource takes the Use permission.

By default, the `%Manager` role holds the `%Admin_ExternalLanguageServerEdit:USE` privilege.

<a id="GSA_using_resources_admindev_admin_filesystemaccess"></a><a id="GSA_using_resources_admindev_admin_journal"></a>

**8.2.1.2 %Admin_FileSystemAccess**

This resource controls the ability to [restrict directory access](#GSA_using_portal_fileselector) with the `%SYS.FileSystemAccess` API.

**8.2.1.3 %Admin_Journal**

This resource allows users to set and clear the no-journaling process flag via the **DISABLE^%SYS.NOJRN** and **ENABLE^%SYS.NOJRN** entry points, respectively, in programmer mode in the Terminal. This resource allows you to establish users who can perform this action without having to give them the Use permission on the `%Admin_Manage` resource, which might give them more privileges than necessary or desired.

This resource takes the Use permission (not Read or Write).

<a id="GSA_using_resources_admindev_admin_manage"></a>

**8.2.1.4 %Admin_Manage**

This resource controls multiple sets of privileges:

- It controls access to various pages in the Management Portal, including the System Administration page.
- It controls the ability to:
  - Create, modify, and delete InterSystems IRIS configurations.
  - Create, modify, and delete backup definitions.
  - Add databases, modify database characteristics, and delete databases.
  - Modify namespace map.
  - Perform database and journal restores.
  - Set and clear the no-journaling process flag via the **ENABLE^%SYS.NOJRN** and **DISABLE^%SYS.NOJRN** entry points, respectively, in programmer mode in the Terminal. Note that if you wish for a user to be able to perform this task without other managerial privileges, use the `%Admin_Journal` resource.

This resource takes the Use permission.

<a id="GSA_using_resources_admindev_admin_oauth2_client"></a>

**8.2.1.5 %Admin_OAuth2_Client**

This resource controls configuration settings for using InterSystems IRIS as an OAuth2 client. It allows users to access the **System** > **Security Management** > **OAuth 2.0 Client** page in the management portal. From this page, you can set the OAuth2 authorization server for InterSystems IRIS to use as a client. Once you set the authorization server, you can create a client configuration. See [Using InterSystems IRIS as an OAuth 2.0 Client](ROARS.md#ROARS_iam_oauth_client) for more details.

<a id="GSA_using_resources_admindev_admin_oauth2_registration"></a>

**8.2.1.6 %Admin_OAuth2_Registration**

This resource controls creating, reading, updating, and deleting of client configurations when you use InterSystems IRIS as an OAuth2 authorization server. You can access the management portal page for the client configurations at the below URL, using the [<baseURL>](GCGI.md#GCGI_intro_howitworks_url) for your instance.

```
https://<baseURL>/csp/sys/sec/%25CSP.UI.Portal.OAuth2.Server.ClientList.zen
```

It also allows users to access the **System** > **Security Management** > **OAuth 2.0 Administration — (security settings)** page in the management portal. From this page, you can revoke tokens for a specific user.

<a id="GSA_using_resources_admindev_admin_oauth2_server"></a>

**8.2.1.7 %Admin_OAuth2_Server**

This resource controls configuration settings for using InterSystems IRIS as an OAuth2 authorization server. It allows users to access the **System** > **Security Management** > **OAuth 2.0 Authorization Server Configuration — (security settings)** page in the management portal. See [Using InterSystems IRIS as an OAuth 2.0 Authorization Server](ROARS.md#ROARS_iam_oauth_authz) for more details.

<a id="GSA_using_resources_admindev_admin_operate"></a>

**8.2.1.8 %Admin_Operate**

This resource controls multiple sets of privileges:

- It controls access to various pages in the Management Portal, including the System Operation page.
- It controls the ability to:
  - Start and stop InterSystems IRIS.
  - Examine and terminate processes.
  - Mount and dismount databases.
  - Perform integrity checks.
  - Start, stop, and switch journals.
  - Perform database backups.
  - Examine and delete locks.
  - Examine logs.

The `%Admin_Operate:Use` privilege is required to mount a database, either explicitly (such as when using an ObjectScript utility) or implicitly (such as when making a global reference to an un-mounted database).

This resource takes the Use permission.

<a id="GSA_using_resources_admindev_admin_roleedit"></a>

**8.2.1.9 %Admin_RoleEdit**

This resource controls the following privileges:

- For SQL, it controls the ability to:
  - Create or delete a [role](GSQL.md#GSQL_privileges_roles).

This resource takes the Use permission.

<a id="GSA_using_resources_admindev_admin_secure"></a>

**8.2.1.10 %Admin_Secure**

This resource controls multiple sets of privileges:

- It controls access to various pages in the Management Portal.
- When working with the RBAC security model, it controls the ability to:
  - Create, modify, or delete a user.
  - Create, modify, or delete a role.
  - Create, modify, or delete application definitions and application resources.
  - Modify audit settings.
  - Modify services.
  - Start and stop services.
- For SQL, it controls the ability to:
  - Create, modify, or delete a [user](GSQL.md#GSQL_privileges_users).
  - Create, modify, or delete a [role](GSQL.md#GSQL_privileges_roles).
  - See the privileges granted to a user.
  - See the privileges granted to a role.
  - Revoke [SQL privileges](GSQL.md#GSQL_privileges_privileges) that were granted by another user.

This resource takes the Use permission.

<a id="GSA_using_resources_admindev_admin_tasks"></a>

**8.2.1.11 %Admin_Tasks**

This resource’s privileges include the ability to create, modify, or run a task, such as through the Management Portal’s Task Manager (**System Operation** > **Task Manager**).

This resource takes the Use permission.

<a id="GSA_using_resources_admindev_admin_useredit"></a>

**8.2.1.12 %Admin_UserEdit**

This resource controls the following privileges:

- For SQL, it controls the ability to:
  - Create, modify, or delete a [user](GSQL.md#GSQL_privileges_users).

This resource takes the Use permission.

<a id="GSA_using_resources_admindev_dev"></a>

#### 8.2.2 The %Development_* Resources

InterSystems IRIS provides the following resources to protect various development operations:

- `%Development_CodeModify`: Protects all APIs that compile, import, and delete code:
  - Methods and routines that perform the above operations, such as `%SYSTEM.OBJ.Compile`, [**ZLOAD**](RCOS.md#RCOS_czload), or `%REST.API.DeleteApplication`
  - The various management portal pages:
    - Classes (**System Explorer > Classes**): Load, import, edit, compile
    - Routines (**System Explorer > Routines**): Import, compile, delete, replace, compare, find
    - Globals (**System Explorer > Globals**): Import, delete, replace, view

The predefined role `%CodeModify` has privileges on `%Development_CodeModify`.

  - SQL commands that create ObjectScript code, including [**CREATE**](RSQL.md#RSQL_createtable)/[**ALTER TABLE**](RSQL.md#RSQL_altertable) (if the table computes columns), [**CREATE FUNCTION**](RSQL.md#RSQL_createfunction), [**CREATE METHOD**](RSQL.md#RSQL_createmethod), [**CREATE PROCEDURE**](RSQL.md#RSQL_createprocedure), [**CREATE QUERY**](RSQL.md#RSQL_createquery), and [**CREATE TRIGGER**](RSQL.md#RSQL_createtrigger)
- `%Development_Debug`: Protects debugging utilities, including [BREAK](RCOS.md#RCOS_cbreak)/[ZBREAK](RCOS.md#RCOS_czbreak), the debug option of the process display in the InterSystems IRIS system manager utility, and the integrated debugger in IDEs.
- `%Development_Export`: Protects operations that export classes, routines, and globals.

  To **Find** or **Compare** routines and **View** globals, you need one of either `%Development_CodeModify` or `%Development_Export`.

  The predefined role `%Export` has privileges on `%Development_Export`.

- `%Development_IDE`: Protects [connecting](AB_idesetup.md) to InterSystems IRIS with an [IDE](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=PAGE_ides), such as Visual Studio Code.
- `%Development_Shell`: Protects the ability to use direct mode (also called programmer mode) in the terminal.
- `%Development_SQL`: Protects the [SQL Portal page in the Management Portal](GSQL.md#GSQL_smp), running queries that return [cached query](GSOC.md#GSOC_cachedqueries) information, and [FREEZE](RSQL.md#RSQL_freezeplans)/[UNFREEZE](RSQL.md#RSQL_unfreezeplans) PLANS statements.

The [predefined role](#GSA_config_roles_predefined) has permissions on all of the above resources, among others.

The `USE` permission on the above resources are necessary but not sufficient for certain common tasks. For example, while `%Development_SQL:USE` lets you access the SQL Portal page to run queries, it does not give you the [SQL privileges](GSQL.md#GSQL_privileges) to read any given table.

The following is a list of such tasks and their necessary and sufficient requirements:

- Run SQL commands on a SQL object: Requires `%Development_SQL:USE` and [SQL privileges](GSQL.md#GSQL_privileges) on the SQL object.
- Use global, routine, or class pages in the Management Portal: Requires either `%Development_CodeModify` or `%Development_Export` to access the pages, `%Development_Export:USE` or `%Development_CodeModify:USE` (depending on the utilities you want to use), and `READ` or `WRITE` permissions on the database that contain the globals/routines/classes you want to access.
- View, edit, and debug code with an IDE: Requires `%Development_IDE:USE` to connect with the IDE, `%Development_Debug` to use its debugger, and `READ` or `WRITE` permissions on the databases that contain the code you want to view or edit.

<a id="GSA_using_resources_admindev_pcdocdbadmin"></a>

#### 8.2.3 The %DocDB_Admin Resource

The `%DocDB_Admin` resource controls the ability to manage a document database application. For more information on this feature, see the [Using Document Database](GDOCDB.md) guide.

<a id="GSA_using_resources_admindev_pciam"></a>

#### 8.2.4 The %IAM Resource

The *%IAM* resource controls the ability to obtain a license from InterSystems IRIS to run the [InterSystems API Manager (IAM)](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=PAGE_apimgr).

<a id="GSA_using_resources_admindev_pcsystemcallout"></a>

#### 8.2.5 The %System_Callout Resource

The `%System_Callout` resource controls access to various tools that perform actions outside of InterSystems IRIS. These include:

- In [ObjectScript](GCOS.md), using the [$ZF(-100)](RCOS.md#RCOS_fzf-100) function, which supports invoking operating system commands from within ObjectScript code. Also see Issuing Operating System Commands, which includes detailed instructions for adding the `%System_Callout:Use` privilege.
- At the [Terminal](GTER.md), using “!” and “$” as control characters for operating system access. For details, see the [$ZF(-100)](RCOS.md#RCOS_fzf-100) documentation.
- In [local interprocess communication](GIOD.md#GIOD_interproccomm) with ObjectScript, opening an interprocess communications device in Q mode.

> [!NOTE]
> `%System_Callout` also controls interactions with the deprecated [$ZF(-1)](RCOS.md#RCOS_fzf-1) and [$ZF(-2)](RCOS.md#RCOS_fzf-2) functions.

<a id="GSA_using_resources_admindev_pcsecurebreak"></a>

#### 8.2.6 The %Secure_Break Resource

The `%Secure_Break` resource enforces the use of the secure debug shell, which restricts programmer access at a <BREAK> prompt. For more information on the secure debug shell, see [Secure Debug Shell](GCOS.md#GCOS_debug_secureshellref).

<a id="GSA_using_resources_admindev_pcservicenative"></a>

#### 8.2.7 The %Service_Native Resource

The `%Service_Native` resource is deprecated. Refer to the four `%Native_*` resources for controlling whether the user can issue Native API calls via Python, Java, .NET, and Node.js. You can find the four Native API resources under [%Service_Bindings](#GSA_manage_services_notes_bindings).

<a id="GSA_using_resources_dbrsrcs"></a>

### 8.3 Database Resources

Database resources control access to the contents of InterSystems IRIS databases. The name of the database resource that governs access to a database is stored in the label block of that database.

All database resource names must start with the string “%DB_” and, for custom resources, the first character after the underscore should not be the percent sign. The default database resource name is `%DB_<database-name>`. You can change the resource assigned to a non-system database by using the Management Portal. For a list of system databases, see [System-Supplied Databases](GORIENT.md#GORIENT_enviro_database_system).

Database resources are always associated and share a name with a database role, and this role grants Read and Write permissions on the resource. [Predefined database resources](#GSA_using_resources_about) like `%DB_IRISSYS` come with their own [predefined system roles](#GSA_config_roles_predefined). Similarly, when you create a custom database resource, InterSystems IRIS automatically creates a role for it.

> [!CAUTION]
> A database resource's associated role must exist for [SQL security](GSQL.md#GSQL_privileges) to function properly for namespaces that use that database. InterSystems recommends not deleting these roles.

<a id="GSA_using_resources_dbrsrcs_db"></a>

#### 8.3.1 Database Resource Privileges

<a id="GENSYM__1"></a>

The available database privileges are:

**Table 8–1: Database Privileges**

| Permission | Enables |
| --- | --- |
| Read | Data access and routine execution |
| Write | Modification and deletion of data (including executable code) |

Read and Write permissions provide access to all contents of a database, including source and executable code as well as data. InterSystems security management utilities automatically grant the Read permission for any database resource where there is Write access.

Database privileges do not enable protection of individual items, such as routines or globals, within a database. Rather, the same protection is applied to all items of a resource within a database. You can establish higher granularity of protection by storing globals and routines in separate databases. InterSystems IRIS namespace mapping allows you to do this without any application-level modifications.

> [!NOTE]
> SQL security grants table-level access, specifying which particular action can be performed, such as **SELECT** or **UPDATE**. For more information on SQL and security, see [SQL Users, Roles, and Privileges](GSQL.md#GSQL_privileges).

<a id="GSA_using_resources_dbrsrcs_shared"></a>

#### 8.3.2 Shared Database Resources

Often, there is a one-to-one correspondence between databases and the resources used to protect them. Some databases require a specific resource; for example, the `IRISSYS` database is protected by the `%DB_IRISSYS` resource. Other databases can be protected using a user-defined security resource, which can be shared by multiple databases when they have the same security definitions.

Consider a sales application with three databases. Rather than define access for each of these individually, the system manager has the choice option to:

1. Create a new database resource, such as `%DB_SALES`.
2. Assign this resource to the three databases.
3. Specify suitable access to `%DB_SALES` which then governs access to all three databases.

<a id="GSA_using_resources_dbrsrcs_def"></a>

#### 8.3.3 Default Database Resource

When mounting an existing database that has no database resource name, InterSystems IRIS assigns the default resource, `%DB_%DEFAULT`, to the database. By default, `%DB_%DEFAULT` has the following permissions:

<a id="GENSYM__2"></a>

**Table 8–2: %DB_%DEFAULT Privileges**

| Role | Permissions |
| --- | --- |
| %Developer | Read, Write |
| %Manager | Read, Write |

While you can change the privileges associated with `%DB_%DEFAULT` resource, you cannot delete the `%DB_%DEFAULT` resource itself, since it must be available if an unnamed database is mounted.

<a id="GSA_using_resources_unknonvalidrsrcnames"></a>

#### 8.3.4 Unknown or Non-Valid Resource Names

With one exception (see below), if you attempt to mount a database that has an unknown or invalid database resource name, the attempt fails. (This might occur if a database were moved from one InterSystems IRIS instance to another.) An automatic mount attempt fails with an error and an explicit mount attempt prompts you with the choice of creating the resource named in the database label or changing the database to use a valid resource.

The one exception to this rule is that a user who is a member of the `%All` role can mount a database that does not have a resource (such as if its resource was deleted or the database was previously on a different system).

<a id="GSA_using_resources_namespaces"></a>

#### 8.3.5 Namespaces

Users and applications interact with InterSystems IRIS databases through namespaces. While there are no privileges associated with namespaces, access to a namespace is granted or denied based on the privileges associated with the underlying databases. More specifically, to access a namespace, you must hold the Read privilege on the default globals database associated with that namespace. This requirement is checked when:

- A process attempts to change to a different namespace, such as by using the `$NAMESPACE` special variable, the **ZNSPACE** command, or the `%CD` utility
- There is an attempt to connect to InterSystems IRIS using any service that connects to a namespace, such as an SQL connection or an object connection

> [!NOTE]
> This requirement is not checked when a global or routine reference is made, implicitly or explicitly, to a namespace.

The fact that namespace privileges depend on privileges for the underlying databases can lead to unexpected behavior. For example, suppose that namespace `NSCust` refers to data in three databases: `DBCust1`, `DBCust2`, and `DBCust3`. Suppose also that the role `AverageUser` has the privileges `%DB_DBCust1:R` and `%DB_DBCust3:R`. Because the role has no privilege associated with `DBCust2`, any attempt to access data in that database fails (including if it is through the namespace).

<a id="GSA_using_resources_dbrsrcs_mgr"></a>

#### 8.3.6 IRISSYS, the Manager’s Database

InterSystems IRIS ships with a database that provides a repository for administrative routines and globals. This is the `IRISSYS` database, and is sometimes known as the *manager’s database.*

Within this database, there are groups of globals and routines whose names begin with the percent sign (these are often known as “percent globals” or “percent routines”). These globals and routines have a special role in the management of an InterSystems IRIS site and have special rules that apply to them:

- All users have Read permission for percent routines and percent globals.

  Note that via mappings, it is possible to change where these items are stored, but that has no effect on their visibility. Percent routines and percent globals are always visible in all namespaces.

- All percent routines have Write permission for *all* globals located in the same database (percent as well as non-percent). For instance, percent routines in the `IRISSYS` database have Write access to globals stored in that database, but not to globals in any other database. Simultaneously, percent routines in any other database have implicit Write access to globals stored in that same database but *not* to percent globals in `IRISSYS`. This implicit Write permission is only available during normal routine execution. It is disabled if the routine has been modified and it is not available in **XECUTE** commands or through argument indirection.
- You can control Write access to percent globals from non-percent routines with the **Enable writing to percent globals** field on the **System-wide Security Parameters** page (**System Administration** > **Security** > **System Security** > **System-****wide Security Parameters**); for a description of this page, see [System-wide Security Parameters](ROARS.md#ROARS_gsecuring_secmgmt_syssttngs).

> [!CAUTION]
> Do not move, replace, or delete the `IRISSYS` database.

**8.3.6.1 Special Capabilities**

There are special capabilities available to code located in the `IRISSYS` database. These capabilities are sometimes called “restricted system capabilities.” They are:

- Invoking protected **VIEW** commands and `$VIEW` functions.
- Using protected class methods.
- Modifying the roles of a process with a `SET $ROLES = ...` call.
- Invoking the single-argument form of the `$SYSTEM.Security.Login` function (which is the **Login** method of the `%SYSTEM.Security` class).
- Invoking the two-argument form of the `$SYSTEM.Security.ChangePassword` function (which is the **ChangePassword** method of the `%SYSTEM.Security` class). (Note that the new password must conform to the general password constraints described in [User Account Properties](#GSA_config_user_accounts_properties) and the instance-specific password constraints described in the [Password Strength and Password Policies](ROARS.md#ROARS_gsecuring_secmgmt_pw).
- Invoking one of the [$ZF functions](RCOS.md#RCOS_fzf), which allow you to call non-ObjectScript programs or functions from ObjectScript routines.

> [!NOTE]
> You need no database privileges to read or write database blocks with the **VIEW** command.

The only code that can perform these actions is:

- Routines stored in the `IRISSYS` database, but only during “normal” routine execution. They are disabled if a **ZINSERT** into the current routine has modified the routine, and they are also not available in **XECUTE** commands or through argument indirection.
- Processes with the Write permission on the `%DB_IRISSYS` resource.

<a id="GSA_using_resources_dbrsrcs_sec"></a>

#### 8.3.7 IRISSECURITY, the Security Database

InterSystems IRIS ships with `IRISSECURITY`, a database that stores security configuration globals. The data stored in this database is sensitive, so InterSystems strongly recommends [encrypting](ROARS.md#ROARS_encrypt_dbmgmt_startup) this database.

This database cannot be mirrored.

IRISSECURITY globals require elevated permissions to access, and therefore cannot be directly read from nor written to by users or their custom routines. Instead, InterSystems IRIS provides security APIs in each security class (for example, `Security.Users.Exists()`) for accessing this data. Minimally, these APIs require the `%DB_IRISSYS:R` and `%Admin_Secure:U` privileges, which together provide write privileges on security data (you cannot provide read-only access to security data).

To adminster security more generally (that is, outside of the context of an application making API calls to security classes), use the [`%SecurityAdministrator`](#GSA_config_roles_predefined).

<a id="GSA_using_resources_gateway"></a>

### 8.4 Gateway Resources

Gateway resources control access to the [external language servers](RACS.md#RACS_gateways) (also known as gateways) provided in InterSystems IRIS. The gateway resources and the types of external language server they are associated with by default are listed in the following:

- `%Gateway_ML` — IntegratedML
- `%Gateway_Object` — .NET, Java, Python, R, and XSLT
- `%Gateway_SQL` — JDBC

These resources take the Use permission.

The [%Admin_ExternalLanguageServerEdit](#GSA_using_resources_admindev_admin_extlangservedit) resource controls the ability to create, delete, and modify external language servers, including changing the gateway resources associated with them. You can replace the default gateway resource associated with a gateway with a user-defined resource, or remove it without replacing it, in which case it the gateway is public and can be used by anyone.

> [!IMPORTANT]
> InterSystems strongly recommends protecting all gateways by associating a gateway resource.

<a id="GSA_using_resources_app"></a>

### 8.5 Application Resources

InterSystems IRIS supports several forms of custom authorization, all of which depend on user-defined resources, known as Application resources. These include:

- Supplementary authorization checking for a Portal page — for more information, see [Use Custom Resources with the Management Portal](#GSA_using_resources_customsmp).
- Authorization checking at a particular point in an application — for more information, see the next section, [Create or Edit a Resource](#GSA_using_resources_creating).
- Authorization for the whole of an application

For the whole of an application, InterSystems IRIS allows you to create an application definition associated with a user-defined application (which itself is defined as a named entity composed of executable code). Application resources then allow you to perform authorization checking for the application. There are several types of applications:

- Web application definitions
- Privileged Routine application definitions
- Client application definitions
- Document database definitions

Application resources provide a means of controlling access to applications. To use this feature, create a custom resource (as described in [Create or Edit a Resource](#GSA_using_resources_creating)) and use it in association with the application as described in either [Edit a Web Application: The General Tab](#GSA_manage_applications_edit_web) or [Edit a Privileged Routine Application, a Client Application, or Document Database Application: The General Tab](#GSA_manage_applications_edit_privclidocdb).

For example, if a web application has an associated resource, then users can only run the application if they have Use permission on the resource. If an application uses other resource-regulated entities, such as databases, then users must also have appropriate permissions on those resources in order to operate the application effectively. For more information on applications, consult [Applications](#GSA_manage_applications).

<a id="GSA_using_resources_creating"></a>

### 8.6 Create or Edit a Resource

To create a new resource, on the **Resources** page (**System Administration** > **Security** > **Resources**), click **Create New Resource**.

To edit an existing resource, on the **Resources** page (**System Administration** > **Security** > **Resources**), click the **Edit** button to the right of the resource you wish to edit.

This displays the **Edit Resource** page. The **Edit Resource** page has fields for the following:

- Resource Name — The string by which the resource is identified. For more information on resource names, see [Resource Naming Conventions](#GSA_using_resources_naming). When creating a resource, this is an editable field; when editing an existing resource, this is a non-editable, displayed string.
- Description — Optional text related to the resource.
- Public Permission —
  - Read — When selected, specifies that all users can view this resource.
  - Write — When selected, specifies that all users can view or change this resource.
  - Use — When selected, specifies that all users can run or otherwise employ this resource.

Once you have added a resource, it appears in the table of resources and is of type Application. You can then use it as part of application-specific authorization. See [Check the Privileges of a Process](#GSA_config_privs_checking) for more information.

<a id="GSA_using_resources_naming"></a>

#### 8.6.1 Resource Naming Conventions

The names of InterSystems IRIS resources begin with a percent sign character. The names of application-defined resources should not begin with a percent sign character.

Resource names are case-sensitive, but also prohibit naming as if insensitive. This means that:

- Names that differ only by case are prohibited.
- Names are defined using mixed case and the name is preserved exactly as it is entered.
- When a name is looked up, InterSystems IRIS acknowledges differences in case.

For example, if there is a resource named `Accounting`, then you cannot create a resource named `ACCOUNTING`, `accounting` or any combination of letter casing therein. References to the `Accounting` resource using capitalization such as `accounting` or `ACCOUNTING` do not succeed. If you delete the `Accounting` resource and subsequently make an `accounting` resource, references to `Accounting` fail. You must specify the correct letter casing when referencing a resource.

<a id="GSA_using_resources_customsmp"></a>

### 8.7 Use Custom Resources with the Management Portal

By default, the `%Admin_Manage`, `%Admin_Operate`, `%Admin_Secure`, and `%Development` system resources control access to the Management Portal. As a supplement to these that allows for more granular Portal security, you can associate an additional custom resource with each Portal page. If a Portal page has an associated custom resource, then the user must hold both the system and custom resource for the page in order to view that page.

For example, access to the **Lock Table** page requires the `%Operator` role. You can also associate a custom resource (for example, called `MyLockTable`) with the **Lock Table** page; once you have created this association, a user must both be a member of the `%Operator` role and also have the `MyLockTable:Use` privilege in order to view the **Lock Table** page. With this arrangement, the `%Operator` role grants access to fewer pages than in an instance with default settings, and you can define a new role that can view the `Lock Table` page and all the other pages to which `%Operator` role grants access. You can also create multiple custom resources, so that various roles would have access to various subsets of what a predefined role would have available by default.

This section describes:

- [Define and Apply a Custom Resource to a Page](#GSA_using_resources_customsmpadd)
- [Remove a Custom Resource from a Page](#GSA_using_resources_customsmpremove)

> [!IMPORTANT]
> Because there can be complex interactions among the various pages, resources, and roles, system administrators should plan carefully before implementing custom resources for the Management Portal.

<a id="GSA_using_resources_customsmpadd"></a>

#### 8.7.1 Define and Apply a Custom Resource to a Page

To define and apply a custom resource, the procedure is:

1. Log in as a user who holds the `%Admin_Secure:Use` privilege or is a member of the `%All` role.
2. Create the custom resource. To do this, on the **Resources** page (**System Administration** > **Security** > **Resources**), click **Create New Resource**. When creating the resource, make sure that you properly set its public permissions according to the instance’s needs.
3. Associate the privilege to use the custom resource with a role. For an existing role, on the **Roles** page (**System Administration** > **Security** > **Roles**), simply [add the privilege to the role](#GSA_config_roles_privsgrnt); alternately, (also on the **Roles** page), [create a new role](#GSA_config_roles_creating) and then add the privilege to it immediately after creating it. Either way, the privilege consists of the custom resource and the Use permission.
4. Assign the custom resource to the page. To do this:
  a. Use the finder feature of the Portal to select the page. Note that clicking on the name of the page takes you directly to that page; click inside the box (but not on the name itself) to display the page’s action pane.
  b. At the very bottom of the page’s action pane, click **Assign**. This displays the **Assign Custom Resource** dialog.
  c. In that dialog, select the desired resource from the **Custom Resource Name** list and click **OK**.

<a id="GSA_using_resources_customsmpremove"></a>

#### 8.7.2 Remove a Custom Resource from a Page

To disassociate a custom resource from a page, the procedure is:

1. Log in as a user who holds the `%Admin_Secure:Use` privilege or is a member of the `%All` role.
2. Use the finder feature of the Portal to select the page. Note that clicking on the name of the page takes you directly to that page; click inside the box (but not on the name itself) to display the page’s action pane.
3. At the very bottom of the page’s action pane, click **Assign**. This displays the **Assign Custom Resource** dialog.
4. In that dialog, select the empty item from the **Custom Resource Name** list and click **OK**.

<a id="GSA_config_privs"></a>

## 9 Privileges and Permissions

Permissions allow users to perform some action, such as reading or writing data, or using a tool. Permissions are associated with [resources](#GSA_using_resources), forming privileges. A privilege is written as a resource name followed by a permission separated by a colon, such as `%DB_Sales:Read`, which describes an action a user can perform.

A group of privileges, in turn, is called a [role](#GSA_config_roles). Performing an action requires a user to be a member of a role that holds the appropriate privilege. This model provides precision when specifying what tasks a user (or group of users) can do – to make an adjustment, simply adjust the privileges in that user’s role.

<a id="GSA_config_privs_how"></a>

### 9.1 How Privileges Work

A privilege associates a resource with a permission, so that a role that holds the privilege can perform a particular action, such as read or write to a database or use an application. The possible permissions are:

- Read — View (but not change) the contents of a resource, such as in a database
- Write — View or change the contents of a resource, such as in a database
- Use — Run or otherwise employ an executable program or tool, such as an application or an InterSystems service

The meaning of each permission depends on the [resource](#GSA_using_resources) with which it is used. Permission names can appear as the full word or the first letter of the word; their names are not case-sensitive.

<a id="GSA_config_privs_public"></a>

### 9.2 Public Permissions

For each resource, permissions can be designated as Public. Effectively, this is equivalent to all users holding that permission on the resource. For example, if the `%DB_SALES:Read` privilege is Public, then any user can read from any database protected by the %DB_SALES resource. This does not, however, enable all users to write those databases because (in this example) the `%DB_SALES:Write` privilege is not Public.

The following database privileges are Public by default:

**Table 9–1: Default Public Privileges**

| Resource | Permission |
| --- | --- |
| %DB IRIS<br>_ | Read |
| %DB IRISLIB<br>_ | Read |
| %DB IRISTEMP<br>_ | Read, Write |

<a id="GENSYM__3"></a><a id="GSA_config_privs_checking"></a>

### 9.3 Check the Privileges of a Process

InterSystems IRIS® data platform provides a method, `$SYSTEM.Security.Check`, to check on privileges held by the current process. Its one-argument form lists what privileges the process holds on a particular resource; its two-argument form returns whether or not the process holds privileges for a particular resource. (There are also [methods with built-in privilege checks](#GSA_config_privs_methods), described in the next section.)

> [!NOTE]
> To avoid potential incompatibilities with future versions, user-defined code should not check directly for predefined resources, such as [`%Admin_Secure`](#GSA_using_resources); user-defined code should only check for [user-defined resources](#GSA_using_resources_creating).

The one-argument form returns a comma-delimited list of the permissions held by the process on a resource. For example:

```objectscript
$SYSTEM.Security.Check("%DB_TESTDATABASE")
```

returns `READ,WRITE` if the process holds Read and Write permissions for %DB_TESTDATABASE. The permission names are always returned as full words in uppercase letters. The function returns an empty string if the process holds no permissions on the resource.

The two-argument form returns True or False (1 or 0) to indicate whether the process holds a specific privilege. For example:

```objectscript
$SYSTEM.Security.Check("%DB_TESTDATABASE", "WRITE")
```

returns 1 if the process holds the Write permission on the %DB_TESTDATABASE resource.

You can also call the function with a list of permissions, such as:

```objectscript
$SYSTEM.Security.Check("%DB_TESTDATABASE", "WRITE,READ")
```

It returns 1 if the process holds all of the requested permissions and 0 otherwise. You can also simply use the first letter of the privileges to be checked:

```objectscript
$SYSTEM.Security.Check("%DB_TESTDATABASE", "W,R")
```

The method has the following general behaviors:

- The method always returns 1 for a public resource privilege, whether or not the process explicitly holds that privilege.
- Permission names are not case-sensitive.
- Permission names can be fully spelled out, as in the example above, or abbreviated by their first character. Also, permission names are not case-sensitive. Thus, “WRITE,READ”, “W,R”, and “R,Write” are equivalent.

<a id="GSA_config_privs_methods"></a>

### 9.4 Use Methods with Built-In Privilege Checks

InterSystems IRIS allows methods to require that the process that calls them has certain specified privileges.

This feature uses the Requires method keyword. The Requires method keyword has a quoted string value that is a comma-delimited list of privileges. Each privilege names a resource and its associated permission (Use, Read, or Write) in standard format.

For example, if the **MyAction** method requires the `Service_FileSystem:Use` privilege, its signature might be:

```objectscript
ClassMethod MyAction() [ Requires="Service_FileSystem:Use"]
{
 // Method content
}
```

If the Requires keyword has a value, the method may only run if the calling process has the required privilege at the time that it invokes the method. If the process does not have the required privilege, the system generates a <PROTECT> error.

Methods that inherit this keyword may require additional resources by overriding and setting a new value for the keyword. There is no way to remove requirements.

<a id="GSA_config_privs_when"></a>

### 9.5 When Changes in Privileges Take Effect

InterSystems IRIS maintains a persistent database of the security settings. When InterSystems IRIS starts, it extracts this information and places it into a segment of shared memory that allows quick access to the consolidated settings. While a process is executing, it maintains its own per-process cache of the privileges it has been granted. This is updated as new privileges are needed (and authorized).

Editing roles, privileges, and so on makes changes to the persistent copy of the information. This becomes visible to users or applications the next time they are subsequently authenticated.

<a id="GSA_config_roles"></a>

## 10 Roles

A role is a named collection of [privileges](#GSA_config_privs). Roles are useful because multiple [users](#GSA_config_user_accounts) often need the same set of privileges. For example, all users of an application or all developers working on a particular project might need a common set of privileges. By using a role, such sets of privileges can be defined once (which makes future modification much easier) and shared by the relevant users.

Privileges are assigned exclusively to roles; privileges are not assigned directly to users. To assign some privileges to a single user, create a role for that purpose.

> [!NOTE]
> For SQL access to data in tables, InterSystems IRIS® data platform supports row-level security. For information

on setting this up, see [Adding Row-Level Security](GSQL.md#GSQL_rls).

<a id="GSA_config_roles_about"></a>

### 10.1 About Roles

<a id="GENSYM__4"></a>

Every role has the following properties:

**Table 10–1: Role Properties**

| Property Name | Property Description |
| --- | --- |
| Name | Unique role identifier. See Naming Conventions for more information on valid names. |
| Description | Any text. |
| Privileges | Resource-permission pair(s) associated with the role. A role can hold zero or more<br>privileges. |
| Members | Users or roles that have been assigned to the role (listed on the Members tab of the<br>Edit Role page). |

These are displayed on the **General** tab of the **Edit Role** page, which is accessible by selecting Edit in the row for any role in the table on the Roles page (**System Administration** > **Security** > **Roles**).

Each role also may have members that are assigned to it or other roles to which it is assigned. These relations are described in [Roles, Users, Members, and Assignments](#GSA_config_roles_assignments).

<a id="GSA_config_roles_about_assignment"></a>

#### 10.1.1 About Role Assignment

InterSystems IRIS also supports various role-assignment mechanisms. A *role-assignment mechanism* allows you to associate particular roles with particular authenticated users. InterSystems IRIS uses these associations to determine the authorized activities for the user. Each role-assignment mechanism is associated with one or more authentication mechanisms; configuring InterSystems IRIS includes specifying the supported combination(s) of authentication and role-assignment mechanisms.

<a id="GENSYM__5"></a>

The available role-assignment mechanisms are:

***Table 10–2: Authentication Mechanisms and Role-Assignment Mechanisms***

| Authentication Mechanism | Role-Assignment Mechanisms |
| --- | --- |
| Delegated authentication (ZAUTHENTICATE) | ZAUTHENTICATE |
| Instance authentication | Native authorization (the primary approach described by<br>this guide) |
| LDAP | LDAP |
| Kerberos | Options of:<br>• Delegated authorization (ZAUTHORIZE)<br>• Native authorization |
| Operating System authentication | Options of:<br>• Delegated authorization (ZAUTHORIZE)<br>• LDAP<br>• Native authorization |

For an instance that supports unauthenticated access, all users hold the privileges associated with the UnknownUser and _PUBLIC accounts; these accounts are described in [The UnknownUser Account](#GSA_config_user_accounts_UnknownUser) and [The _PUBLIC Account](#GSA_config_user_accounts__PUBLIC) respectively.

> [!NOTE]
> Regardless of how role assignment occurs, role *management* — that is, associating particular privileges with particular roles — occurs within InterSystems IRIS.

<a id="GSA_config_roles_max"></a><a id="GSA_config_roles_assignments"></a>

#### 10.1.2 Maximum Number of Roles

Each instance of InterSystems IRIS can have up to 10,240 roles.

### 10.2 Roles, Users, Members, and Assignments

A role is a container that holds one or more privileges. If a user is associated with a role, then that user is able to exercise the role’s privileges. The terminology for the association of a user and role is:

- The user *is assigned to* the role.
- The user *is a member of* the role.
- The role *includes* the user.

These phrases are all equivalent in meaning to each other.

Each user can be assigned to multiple roles and each role can have multiple users as its members. Similarly, each role can also be assigned to multiple roles and can also have multiple roles as its members. A role can have both users and roles as its members.

Suppose one role is assigned to another role. In this case, if role A is assigned to role B, then role A is described as a “member” of role B; this is equivalent to saying that role A is assigned to role B or that role B includes role A.

If one role is assigned to another, that first role holds the privileges associated with the second role. This is analogous to the relationship of assigning a user to role, whereby the user then holds the privileges associated with the role. Hence, if a user is a member of one role and that role is a member of another role, then the user holds privileges associated with both the roles.

For example, suppose a university has three roles available for its students: `UndergraduateStudent`, `GraduateStudent`, and `GeneralStudent`. Each student is assigned to either `UndergraduateStudent` or `GraduateStudent`, and these two roles are both assigned to `GeneralStudent`. If Elizabeth is assigned to `GraduateStudent`, she holds the privileges associated with both `GraduateStudent` and `GeneralStudent`; if James is assigned to `UndergraduateStudent`, he holds the privileges associated with both `UndergraduateStudent` and `GeneralStudent`.

A role’s members are listed on the **Edit Role** page’s **Members** tab; on this tab, you can also assign new members to a role. If a role has been assigned to other roles, these are listed on the **Assigned To** tab of the **Edit Role** page; you can also assign a role to additional roles on that tab.

<a id="GSA_config_roles_assignments_exmultirole"></a>

#### 10.2.1 An Example of Multiple Role Assignment

This section provides an example of how users and roles interact in InterSystems IRIS.

Suppose there is a user named Lee, a role named `FirstRole`, and a role named `SecondRole`. `FirstRole` protects a resource called `FirstResource` and `SecondRole` protects a resource called `SecondResource`.

When first created, Lee is not a member of any roles. This is reflected in Lee’s profile:

> **Figure 4** — image omitted (see PDF page 75)

When Lee is assigned to the role `FirstRole`, this changes Lee’s profile:

> **Figure 5** — image omitted (see PDF page 76)

When the role FirstRole is assigned to the role `SecondRole`, this also changes Lee’s profile:

> **Figure 6** — image omitted (see PDF page 76)

The list of Lee’s privileges specifies which privileges originate with which roles:

> **Figure 7** — image omitted (see PDF page 76)

<a id="GSA_config_roles_creating"></a>

### 10.3 Create Roles

You can define roles for use by developers, operators, system managers and other classes of users. Once created, there are various features available to [edit a role](#GSA_config_roles_managing).

To create a new role:

1. From the Management Portal home page, go to the **Roles** page (**System Administration** > **Security** > **Roles**).
2. On the **Roles** page, click **Create New Role**. This displays the **Edit Role** page.
3. On the **Edit Role** page, the **General** tab is visible. Here, enter values for the following properties:
  - **Name** (required) — Specifies the name of the new role. See the following section, [Naming Conventions](#GSA_config_roles_names), for naming rules.
  - **Description** (optional) — Specifies descriptive information about the role.

The role’s resources are listed, but empty, as a role cannot receive resources until it has been created, except under the conditions described in the next step.

4. As a shortcut, if you wish to create multiple roles with similar characteristics, you can use the **Copy from** field on the **Role** page to begin the process of creating a new role. When you select an existing role from this field’s drop-down menu, all its privileges appear in the list of resources; you can then add or delete privileges as desired, and modify its Description property.
5. Click **Save** to create the role.

Once a role exists, you can edit it as described in [Manage Roles](#GSA_config_roles_managing). For example, the **Resources** table allows you to add new privileges to the role; do this by clicking **Add**.

> [!NOTE]
> InterSystems recommends that you do not modify [predefined roles](#GSA_config_roles_predefined).

<a id="GSA_config_roles_names"></a>

#### 10.3.1 Naming Conventions

The name of a user-defined role is subject to the following rules in its use of characters:

- It can include all alphanumeric characters.
- It can include symbols, except for the following prohibited characters: “,” (comma), “:” (colon), and “/” (slash).
- It cannot begin with “%” (the percent-sign character), which is reserved for InterSystems IRIS predefined roles.
- It can include Unicode characters.
- It cannot be the same as an existing username.

Also, a role name is not case-sensitive. This means that:

- For names that are defined using mixed case, the name is preserved exactly as it is entered.
- Names that differ only by case are prohibited.
- When a name is looked up, InterSystems IRIS ignores differences in case.

A role name can be up to 64 characters long.

For example, if there is a role named `BasicUser`, then you cannot create a role named `BASICUSER`. References to the `BasicUser` role using capitalization such as `basicuser` or `BASICUSER` will succeed.

<a id="GSA_config_roles_managing"></a>

### 10.4 Manage Roles

Once you have [created a role](#GSA_config_roles_creating), you modify it in a number of different ways, each of which is described in one of the following sections. The actions fall into several categories:

- General tasks. This includes:
  - [View Existing Roles](#GSA_config_roles_view)
  - [Delete a Role](#GSA_config_roles_delete)
- Creating, modifying, and removing a role’s privileges. This includes:
  - [Give New Privileges to a Role](#GSA_config_roles_privsgrnt)
  - [Modify Privileges for a Role](#GSA_config_roles_privsmod)
  - [Remove Privileges From a Role](#GSA_config_roles_privsdel)
- Creating and removing assignments among roles and users. This includes:
  - [Assign Users or Roles to the Current Role](#GSA_config_roles_membersadd)
  - [Remove Users or Roles From the Current Role](#GSA_config_roles_membersremove)
  - [Assign the Current Role to Another Role](#GSA_config_roles_assignedto)
  - [Remove the Current Role From Another Role](#GSA_config_roles_removefromanother)
- [Modify a Role’s SQL-Related Options](#GSA_config_roles_sqlopts)

> [!NOTE]
> Changing a user’s roles or changing a role’s privileges does not affect the assigned privileges associated with the user’s existing processes. For new privileges to become active, the user must log out and log in again, restart the process, or perform an equivalent action.

<a id="GSA_config_roles_view"></a>

#### 10.4.1 View Existing Roles

To view a list of the currently existing roles, see the **Roles** page in the Portal (**System Administration** > **Security** > **Roles**). This page displays information on the following fields:

- Name — The role’s name (cannot be edited)
- Description — Any text that has been provided to describe the role
- Created By — What user created the role

For each role, you can

- Edit the role’s properties, which includes all actions for privilege management, assignment management, and SQL-related options.
- [Delete the role](#GSA_config_roles_delete)

<a id="GSA_config_roles_delete"></a>

#### 10.4.2 Delete a Role

To delete a role:

1. On the **Roles** page (**System Administration** > **Security** > **Roles**), for the role you wish to delete, click **Delete** in that role’s row.
2. InterSystems IRIS displays a confirmation dialog. Click **OK** to delete the role and **Cancel** otherwise.

<a id="GSA_config_roles_privsgrnt"></a>

#### 10.4.3 Give New Privileges to a Role

To give a role new privileges:

1. On the **Edit Role** page (**System Administration** > **Security** > **Roles** > **Edit Role**) for an existing role, click **Add** in the **Privileges** table.
2. This displays a page listing all resources. To select a resource to assign to the role, click it. You can select multiple resources simultaneously using the **Ctrl** or **Shift** keys.
3. To add the selected resources to the role, click **Save**. This gives the role all possible permissions on the resource; you can then modify the available permissions for the resource (such as changing permissions on a database from Read-Write to just Read).

<a id="GSA_config_roles_privsmod"></a>

#### 10.4.4 Modify Privileges for a Role

To modify the privileges that a role holds:

1. From the Management Portal home page, go to the **Roles** page (**System Administration** > **Security** > **Roles**).
2. On the **Roles** page, click **Edit** for the role you wish to modify. This displays the **Edit Role** page.
3. On the **Edit Role** page, in the **Resources** table, click **Edit** for the resource whose privileges you wish to modify.
4. This displays the page for editing the permissions on the selected resource. Check or clear the boxes for each permission as appropriate.

> [!NOTE]
> This page does not let you clear all permissions for an individual resource. This is because eliminating all a role’s permissions for a resource is equivalent to [deleting the role’s privileges](#GSA_config_roles_privsdel) for the resource.

5. Click **Save** to save the privileges in their new state.

These changes should be reflected in the **Resources** table on the **Role** page.

<a id="GSA_config_roles_privsdel"></a>

#### 10.4.5 Remove Privileges From a Role

To remove privileges from a role:

1. From the Management Portal home page, go to the **Roles** page (**System Administration** > **Security** > **Roles**).
2. On the **Roles** page, click **Edit** for the role you wish to modify. This displays the **Edit Role** page.
3. On the **Edit Role** page, in the **Resources** table, click **Delete**. This removes the privileges for the resource from the role.
4. Click **Save** to save the privileges in their new state.

<a id="GSA_config_roles_membersadd"></a>

#### 10.4.6 Assign Users or Roles to the Current Role

A role can have users or other roles as members that are assigned to it. If a user is assigned to a role, then that user holds the privileges associated with that role. If one role is assigned to another role, then a user assigned to the first role holds the privileges associated with both roles.

The role being edited is known as the “current” role. The users and roles that are assigned to the current role are listed on the **Members** tab of the **Edit Role** page (these users and roles are known as its *members*).

To assign a user or role to the current role, the procedure is:

1. From the Management Portal home page, go to the **Roles** page (**System Administration** > **Security** > **Roles**).
2. On the **Roles** page, click **Edit** for the role you wish to modify. This displays the **Edit Role** page.
3. On the **Edit Role** page, select the **Members** tab.
4. On the **Members** tab, choose either the Users or Roles option to specify whether to assign users or roles to the role. (Users is the default.)
5. The list of users or roles that can be assigned to the current role appears in the **Available** list. You can move them to and from the **Selected** list using the arrow buttons between the lists.
6. When you have the final list of users or roles to add, click **Assign** or **Assign with Grant Option**. Clicking **Assign** simply assigns the new members (users or roles) to the role being edited. Clicking **Assign with Grant Option** also gives the new members the ability to assign other users or roles to the current role when using SQL commands.

<a id="GSA_config_roles_membersremove"></a>

#### 10.4.7 Remove Users or Roles From the Current Role

If a user or role has been assigned to the current role, it is known as a member of that role. The procedure to remove a member from a role is:

1. From the Management Portal home page, go to the **Roles** page (**System Administration** > **Security** > **Roles**).
2. On the **Roles** page, click **Edit** for the role you wish to modify. This displays the **Edit Role** page.
3. On the **Edit Role** page, select the **Members** tab.
4. On the **Members** tab, there is a table of users and roles assigned to the current role. For the specified members, click the **Remove** button in the right-most column of the member’s row.
5. A prompt appears to confirm the removal. Click **OK**.

The user or role has now been removed from the current role.

<a id="GSA_config_roles_assignedto"></a>

#### 10.4.8 Assign the Current Role to Another Role

One role can be assigned to another role. If one role is assigned to another role, then a user assigned to the first role holds the privileges associated with both roles.

The role being edited is known as the “current” role. The roles to which the current is assigned are listed on the **Assigned** **To** tab of the **Edit Role** page.

To assign the current role to another role, the procedure is:

1. From the Management Portal home page, go to the **Roles** page (**System Administration** > **Security** > **Roles**).
2. On the **Roles** page, click **Edit** for the role you wish to modify. This displays the **Edit Role** page.
3. On the **Edit Role** page, select the **Assigned To** tab.
4. The list of roles that the current role can be assigned to appears in the **Available** list. You can move them to and from the **Selected** list using the arrow buttons between the lists.
5. When you have the final list of roles, click **Assign** or **Assign with Grant Option**. Clicking **Assign** simply assigns the current role to the selected roles. Clicking **Assign with Grant Option** also gives the current role the ability to assign other users or roles to the selected role(s) when using SQL commands.

<a id="GSA_config_roles_removefromanother"></a>

#### 10.4.9 Remove the Current Role From Another Role

If the current role has been assigned to another role, it is known as a member of that role. The procedure to remove the current role from another role is:

1. From the Management Portal home page, go to the **Roles** page (**System Administration** > **Security** > **Roles**).
2. On the **Roles** page, click **Edit** for the role you wish to modify. This displays the **Edit Role** page.
3. On the **Edit Role** page, select the **Assigned To** tab.
4. On the **Assigned To** tab, there is a table of roles to which the current role is assigned. To remove the current role from one of these roles, select the **Remove** button in the right-most column of that role’s row.
5. A prompt appears to confirm the removal. Click **OK**.

The current role has now been removed from that role.

<a id="GSA_config_roles_sqlopts"></a>

#### 10.4.10 Modify a Role’s SQL-Related Options

For every role, you can grant or remove the following SQL-related characteristics:

- [General SQL Privileges](#GSA_config_roles_SQLprivs)
- [Privileges for Tables](#GSA_config_roles_SQLtbls)
- [Privileges on Views](#GSA_config_roles_SQLviews)
- [Privileges for Stored Procedures](#GSA_config_roles_SQLprocs)

<a id="GSA_config_roles_SQLprivs"></a>

**10.4.10.1 General SQL Privileges**

On the **SQL Privileges** tab of the **Edit Role** page, you can add or remove SQL privileges for a role:

- To add a privilege to a role, first move the privilege from the **Available** list to the **Selected** list (either double-click it or select it and then click the single right-arrow); click **Assign** to give the privilege to the role. To also add the privilege of being able to grant the added privilege to other roles, select the relevant check box below the **Available** list.
- To add all privileges to a role, click the double-arrow pointing from the **Available** list to the **Selected** list; click **Assign** to give the privileges to the role. To also add the privileges of being able to grant the added privileges to other roles, select the relevant check box below the **Available** list.
- To remove a privilege from a role, click **Remove** to the right of privilege name.
- To remove all privileges from a role, click **Remove All** below the table listing the currently assigned privileges.

The following privileges are available:

- %ALTER_TABLE — For a given namespace, allow the member of the role to run the [ALTER TABLE](RSQL.md#RSQL_altertable) command.
- %ALTER_VIEW — For a given namespace, allow the member of the role to run the [ALTER VIEW](RSQL.md#RSQL_alterview) command.
- %CREATE_FUNCTION — For a given namespace, allow the member of the role to run the [CREATE FUNCTION](RSQL.md#RSQL_createfunction) command.
- %CREATE_METHOD — For a given namespace, allow the member of the role to run the [CREATE METHOD](RSQL.md#RSQL_createmethod) command.
- %CREATE_PROCEDURE — For a given namespace, allow the member of the role to run the [CREATE PROCEDURE](RSQL.md#RSQL_createprocedure) command.
- %CREATE_QUERY — For a given namespace, allow the member of the role to run the [CREATE QUERY](RSQL.md#RSQL_createquery) command.
- %CREATE_TABLE — For a given namespace, allow the member of the role to run the [CREATE TABLE](RSQL.md#RSQL_createtable) command.
- %CREATE_TRIGGER — For a given namespace, allow the member of the role to run the [CREATE TRIGGER](RSQL.md#RSQL_createtrigger) command.
- %CREATE_VIEW — For a given namespace, allow the member of the role to run the [CREATE VIEW](RSQL.md#RSQL_createview) command.
- %DROP_FUNCTION — For a given namespace, allow the member of the role to run the [DROP FUNCTION](RSQL.md#RSQL_dropfunction) command.
- %DROP_METHOD — For a given namespace, allow the member of the role to run the [DROP METHOD](RSQL.md#RSQL_dropmethod) command.
- %DROP_PROCEDURE — For a given namespace, allow the member of the role to run the [DROP PROCEDURE](RSQL.md#RSQL_dropprocedure) command.
- %DROP_QUERY — For a given namespace, allow the member of the role to run the [DROP QUERY](RSQL.md#RSQL_dropquery) command.
- %DROP_TABLE — For a given namespace, allow the member of the role to run the [DROP TABLE](RSQL.md#RSQL_droptable) command.
- %DROP_TRIGGER — For a given namespace, allow the member of the role to run the [DROP TRIGGER](RSQL.md#RSQL_droptrigger) command.
- %DROP_VIEW — For a given namespace, allow the member of the role to run the [DROP VIEW](RSQL.md#RSQL_dropview) command.

<a id="GSA_config_roles_SQLtbls"></a>

**10.4.10.2 Privileges for Tables**

On the **SQL Tables** tab of the **Edit Role** page, you can add or remove table-related SQL privileges for a role:

1. Choose the relevant namespace from the drop-down near the top of the page. A list of the namespace’s tables appears.
2. To change privileges for a table, click **Edit** in that table’s row. This displays a window for altering privileges.
3. In this window, you can check or clear any of the following items:
  - [ALTER](RSQL.md#RSQL_altertable)
  - [DELETE](RSQL.md#RSQL_delete)
  - [INSERT](RSQL.md#RSQL_insert)
  - REFERENCES
  - [SELECT](RSQL.md#RSQL_select)
  - [UPDATE](RSQL.md#RSQL_update)
  - Give the [GRANT](RSQL.md#RSQL_GRANT_wGRANTopt) option to the role
4. After making your selection(s), click **Apply** to establish the new privileges for the table.

If a role has privileges for a table, it is listed in a table on this page. To revoke the role’s privileges for a table, click **Revoke** at the far right of the role’s row. Clicking this displays a message containing the namespace and the full name of the table (including the schema), such as the “SAMPLES Sample.Company” namespace and table.

<a id="GSA_config_roles_SQLviews"></a>

**10.4.10.3 Privileges on Views**

On the **SQL Views** tab of the **Edit Role** page, you can add or remove view-related SQL privileges for a role.

To add privileges for the view:

1. Choose the relevant namespace from the drop-down near the top of the page. A list of the namespace’s views will appear.
2. To change privileges for a view, click **Edit** in that view’s row. This displays a window for altering privileges.
3. In this window, you can check or clear any of the following items:
  - [ALTER](RSQL.md#RSQL_altertable)
  - [DELETE](RSQL.md#RSQL_delete)
  - [INSERT](RSQL.md#RSQL_insert)
  - REFERENCES
  - [SELECT](RSQL.md#RSQL_select)
  - [UPDATE](RSQL.md#RSQL_update)
  - Give the [GRANT](RSQL.md#RSQL_GRANT_wGRANTopt) option to the role
4. After making your selection(s), click **Apply** to establish the new privileges for the table.

If a role has privileges for a view, it is listed in a table on this page. To revoke the role’s privileges for a view, click **Revoke** at the far right of the role’s row. Clicking this displays a message containing the namespace and the full name of the view (including the schema).

<a id="GSA_config_roles_SQLprocs"></a>

**10.4.10.4 Privileges for Stored Procedures**

On the **SQL Procedures** tab of the **Edit Role** page, you can add or remove a role’s SQL privileges related to stored procedures.

To add privileges for a stored procedure:

1. Choose the relevant namespace from the drop-down near the top of the page. A list of the namespace’s stored procedures then appears.
2. Below this window, click **Add**, which displays the **Grant procedure privilege...** dialog.
3. In this dialog, near the top, select the schema from the drop-down that contains the procedure that you wish to add. This displays a list of the schema’s procedures in the **Available** window on the left part of the page.
4. Move one or more procedures into the **Selected** window. Make sure the **EXECUTE** box is checked, so that the role has the privilege to execute the stored procedure.
5. Optionally, you can grant the roles the ability to grant this privilege on other roles; to do this, click the **Grant privilege** box near the bottom of the page.
6. Click **Apply** to grant the privilege(s) to the role.

If a role has privileges for a stored procedure, it is listed in a table on this page. To revoke the role’s privileges for a stored procedure, click **Revoke** at the far right of the role’s row. Clicking this displays a message containing the namespace and the full name of the stored procedure (including the schema).

<a id="GSA_config_roles_predefined"></a>

### 10.5 Predefined Roles

InterSystems IRIS includes a number of predefined roles. These include:

- `%All` — The ability to perform all operations.
- `%Developer` — The privileges typically associated with application development, including privileges on the `%Development_*` resources. These are roughly the privileges associated with the Portal’s System Exploration menu. They include the ability to use the System Explorer, and UnitTest pages in the Management Portal, as well as the documentation class reference (sometimes known as Documatic).
- `%Manager` — The privileges typically associated with system management. These are roughly the privileges associated with the Portal’s System Administration and System Operation menus.
- `%Operator` — The privileges typically associated with system operation. These are roughly the privileges associated with the Portal’s System Operation menu.
- `%SQL` — The privileges typically associated with SQL-related tasks.
- `%SecurityAdministrator` — The privileges for general security administration. For details, see [IRISSECURITY, the Security Database](#GSA_using_resources_dbrsrcs_sec).
- `%SecureBreak` — The `%Secure_Break:Use` privilege, which enforces use of the secure debug shell. For more information on the secure debug shell, see [Secure Debug Shell](GCOS.md#GCOS_debug_secureshellref).

> [!NOTE]
> InterSystems recommends that you do not modify predefined roles. Rather, create a new role based on the predefined role and modify the role that you have created.

The following table has a column for each role. Each row of the table lists a system-defined resource and the privilege, if any, that the role holds on it.

> [!NOTE]
> Starting in InterSystems IRIS 2026.3, the [`%Development_*`](#GSA_using_resources_admindev_dev) resources are distributed differently to the `%Manager` role on upgrade compared to new installations; when upgrading from InterSystems 2026.2 to 2026.3 or higher, `%Manager` receives `USE` on all `%Development_*` resources, but for new installs, it only receives `USE` on a subset of those resources (detailed in the table below).

<a id="GENSYM__6"></a>

***Table 10–3: Predefined Roles and Their Privileges***

| Resource | %Developer | %Manager | %Operator | %SQL | %SecurtiyAdmnisitrator | %SecureBreak |
| --- | --- | --- | --- | --- | --- | --- |
| %AdminFileSystemAccess<br>_ |  | Use |  |  |  |  |
| %Admin Manage<br>_ |  | Use |  |  |  |  |
| %Admin Operate<br>_ |  | Use | Use |  |  |  |
| %Admin Secure<br>_ |  | Use |  |  | Use |  |
| %Admin Task<br>_ |  | Use |  |  |  |  |
| %DB IRISLOCALDATA<br>_ | Read | Read | Read |  | Read |  |
| %DB IRISAUDIT<br>_ |  | Read |  |  |  |  |
| %DB IRISLIB<br>_ | Read | Read,<br>Write |  |  | Read |  |
| %DB IRISMETRICS<br>_ |  |  |  |  |  |  |
| %DB IRISSYS<br>_ |  | Read,<br>Write | Read,<br>Write |  | Read |  |
| %DB IRISTEMP<br>_ | Read,<br>Write | Read,<br>Write | Read,<br>Write |  | Read,<br>Write |  |
| %DB %DEFAULT<br>_ | Read,<br>Write | Read,<br>Write |  |  |  |  |
| %Development | Use | Use |  |  | Use |  |
| %DevelopmentCodeModify<br>_ | Use | Use |  |  | Use |  |
| %Development Debug<br>_ | Use |  |  |  |  |  |
| %DevelopmentExport<br>_ | Use | Use |  |  | Use |  |
| %Development IDE<br>_ | Use |  |  |  |  |  |
| %Development Shell<br>_ | Use | Use |  |  | Use |  |
| %Development SQL<br>_ | Use | Use |  |  | Use |  |
| %DocDB Admin<br>_ | Use | Use |  |  |  |  |
| %Secure Break<br>_ |  |  |  |  |  | Use |
| %Service Console<br>_ |  |  |  |  | Use |  |
| %Service DocDB<br>_ | Use | Use | Use |  |  |  |
| %System Native<br>_ | Use | Use |  |  |  |  |
| %Service Object<br>_ | Use | Use |  |  |  |  |
| %Service SQL<br>_ | Use | Use |  | Use |  |  |
| %Service Telnet<br>_ | Use | Use |  |  | Use |  |
| %Service Terminal<br>_ | Use | Use |  |  | Use |  |
| %ServiceWebGateway<br>_ | Use | Use | Use |  | Use |  |

With the exception of `%All`, the use of predefined roles is optional.

The `%Admin_Secure` resource is designed to make all the necessary security APIs (but not globals) available or restricted as a single unit. This makes it easy to separate these resources for use by the security administrator.

> [!NOTE]
> The `%Operator` role does not hold the `%Admin_Task:Use` privilege by default; if you wish for members of that role to be able to manage tasks, include `%Admin_Task:Use` among the role’s privileges. Further, any custom roles based on `%Operator` must add the `%DB_IRISSYS:RW` privilege in order to use the Portal’s **Operator** menu. They may also add the `%Admin_Task:Use` privilege so that they can manage tasks.

<a id="GSA_config_roles_pcall"></a>

#### 10.5.1 %All

The predefined role, `%All`, always holds all privileges for all resources on the system. This is why, for example, a user belonging to the `%All` role can still mount a database for which there is no resource available. (One exception is the restrictive `%Secure_Break:Use` privilege, which must always be explicitly granted.)

This role cannot be deleted or modified, and there must always be at least one user account holding the `%All` role. If there is only one such account, it cannot be deleted or disabled. This is designed to protect a sole InterSystems IRIS system administrator from being inadvertently locked out of the system.

> [!IMPORTANT]
> A user who is assigned to the `%All` role does not automatically have access to rows in a table that are protected with row-level security. The application must explicitly provide the `%All` role with access to such a row. For detailed information about how to do this, see [Adding Row-Level Security](GSQL.md#GSQL_rls).

<a id="GSA_config_roles_defdbrsrc"></a>

#### 10.5.2 Default Database Resource Roles

When you create a database resource, the system automatically creates a role with the name `%DB_<database-resource-name>` that has Read and Write permissions for that resource. The `%DB_<database-resource-name>` roles are read-only and therefore cannot be modified; hence, for each of these roles, you cannot add privileges for other resources in addition to the RW access to the database resource for which the role is named.

<a id="GSA_config_roles_added"></a>

### 10.6 Login Roles and Added Roles

Each InterSystems IRIS process has, at any point in time, a set of roles that determine the current privileges for that process. The set of roles includes both *login roles*, which come from the definition of the user (received at login time) and *added* *roles*, which come from the currently running application (received by [application role escalation](#GSA_manage_applications_privesc)). From a security standpoint, the origin of a role is immaterial: a process either has a required privilege or it does not.

When an application is started, each role currently held by the process is looked up in a table and any associated application roles are added.

For example, suppose there is an order entry application with two classes of users: normal users, who are assigned the `OrderEntryUser` role, and managers, who are assigned the `OrderEntryManager` role. Both of these roles allow someone to run the order entry application (that is, both are assigned the `%Application_OrderEntry:Use` privilege.) But, when the application does role escalation, different roles are used (`OrderEntryAppNormal` versus `OrderEntryAppSpecial` and `OrderEntryAppReporting`) to enable the application to perform different functions on behalf of these user classes.

| Matching Role | Added Roles |
| --- | --- |
| OrderEntryUser | OrderEntryAppNormal |
| OrderEntryManager | OrderEntryAppSpecial,<br>OrderEntryAppReporting |

During the matching sequence, each role held by the process is considered, even if a match has already been found. In other words, multiple roles may match and multiple sets of new roles may be added. However, this process is not recursive: roles added as a result of the matching process are not considered for further matches.

> [!NOTE]
> There is no way to restrict a user’s roles to fewer than the login roles.

<a id="GSA_config_roles_addedportal"></a>

#### 10.6.1 A Note on Added Roles and Access in the Management Portal

When a user goes to a new Portal page, the Portal resets the process to have only the user’s login roles. The Portal then checks if the page’s application requires a resource; if it does, then the Portal checks if the user has the appropriate permissions on that resource. If the user’s privileges do not include the required privileges, the page will not be available.

If the user does have the required privileges, the Portal then adds any application roles and any applicable target roles. The Portal then checks if any links on the page require custom resources; if the user has the appropriate resource(s), the Portal displays those links.

<a id="GSA_config_roles_prgmgmt"></a>

### 10.7 Programmatically Manage Roles

Certain routines can directly modify the application roles of a running process by setting the *$ROLES* system variable, such as

```objectscript
 SET $ROLES = "Payroll"
```

*$ROLES* contains a comma-separated list of the role names assigned to the current process. The union of all the privileges granted to all roles in the list determines the privileges that the process possesses. *$ROLES* initially contains the roles assigned at authentication (that is, [login roles](#GSA_config_roles_added)).

This command can only be invoked either from a routine that is part of the `IRISSYS` database or if the current privileges held include Write permission for the `IRISSYS` database (`%DB_IRISSYS:W`).

Note that setting *$ROLES* only alters a process’s added roles, not its login roles. Thus if a process currently has the login roles Employee and Manager and the added role `Payroll`, after the statement

```objectscript
 SET $ROLES = "Accounting"
```

*$ROLES* has the value “Employee,Manager,Payroll,Accounting”.

A role can be added to the process’s current roles by concatenating it to the current roles, with a call such as:

```objectscript
 SET $ROLES = $ROLES _ ",Payroll"
```

The statement

```objectscript
 SET $ROLES = ""
```

removes all added roles.

The **NEW** command can be used with *$ROLES* to stack the current set of roles (Login and Added) and the current value of *$USERNAME*. This allows code to modify the list and, whether control leaves the containing block normally or abnormally, the changes are undone upon exit.

With the exception of a null string argument, `SET $ROLES = <role_name>` is a system capability. `NEW $ROLES` and `SET $ROLES = ""` can be executed by any code.

<a id="GSA_config_roles_escarole"></a>

### 10.8 Escalation Roles

InterSystems IRIS supports user based escalation roles. Escalation roles are roles that are temporarily assigned to a user. They are designed to implement a clear separation between regular user privileges and administrative privileges on InterSystems IRIS. This approach minimizes the risk associated with providing continuous administrative access to users. Regular users have the ability to perform certain tasks and privilege escalation occurs selectively when required.

Escalation roles allow a user to maintain one set of credentials for their default limited privilege account and escalate privileges without the need to log out and back in with a separate administrative user account. This adheres to the security principle of least privilege, ensuring that users are granted only the minimum level of access necessary to accomplish specific tasks. Additionally, it increases visibility into audit events as shared credentials are reduced. You can attribute events to specific users using escalation roles to accomplish tasks instead of not knowing which specific user is using the shared administrative account.

Escalating to a different role replaces a user’s original role or roles and all associated privileges and permissions. For the duration of the escalation session, the user only has the privileges and permissions of the escalated role. See the graphic below for an overview of the escalation role process.

> **Figure 8** — image omitted (see PDF page 88)

<a id="GSA_config_roles_escarole_configure"></a>

#### 10.8.1 Configuring Escalation Roles

You can configure escalation roles for a user using the management portal or the `^SECURITY` routine in the terminal. Configuration includes assigning specific roles that a user can escalate to as well as the system wide timeouts for role escalation. See [Using Roles](#GSA_config_roles) for more details on assigning roles.

You can configure the length of time in seconds before the escalated terminal session expires in the **Escalated Login Timeout** field (default: 300 seconds). After this timeout period, you must reauthenticate to maintain the escalation role.

In the **Escalated Authentication Timeout** field, you can configure the length of time in seconds during which you can escalate to new roles freely in a terminal session (default: 0 seconds, meaning that you must always authenticate when you escalate roles). If you set this value to 300 seconds, for example, then you can escalate from one escalated role to another, without needing to reauthenticate, until you reach the timeout. If you de-escalate to your original role, you will need to reauthenticate before escalating again even if 300 seconds has not passed.

> [!NOTE]
> These two timeouts only apply to Terminal escalation. For web services, including the Management Portal, the timeout is effectively the [session timeout](#GSA_manage_applications_edit_web_sessionsettings).

**10.8.1.1 Using the Management Portal**

To configure escalation roles using the management portal, go to **System** > **Security Management**  > **Users** and select the user you wish to have an escalation role. There is a tab labeled **EscalationRoles** where you can assign roles that the user can escalate to.

You can configure timeouts for the role privilege escalation in **System** > **Security Management**  > **System-wide Security** **Parameters** > **(security settings)**.

**10.8.1.2 Using ^SECURITY**

To configure escalation roles using the `^SECURITY` routine, follow the steps below.

- Open the Terminal and authenticate as a sufficiently privileged user.
- At the terminal prompt, change to the `%SYS` namespace:

  ```
  >zn "%SYS"
  ```

- Run `^SECURITY`:

  ```
  %SYS>do ^SECURITY
  ```

- In `^SECURITY`, select **option 1) User setup**. This presents you with different options for managing users. To edit a user, select **option 2) Edit user**.
- Follow the prompts to enter details about the user configuration. It will prompt to keep any escalation roles currently assigned before prompting to add an escalation role.

See [Using Roles](#GSA_config_roles) for more details on assigning roles.

You can configure timeouts for the role privilege escalation in `^SECURITY`. To do so, follow the below steps:

- In `^SECURITY`, select option **12) System parameter setup**. This presents different options for system security settings.
- To edit the timeouts for role escalation, select option **1) Edit system options** then follow the prompts to change the settings.

<a id="GSA_config_roles_escarole_using"></a>

#### 10.8.2 Using Escalation Roles

You can escalate roles in the Terminal, the management portal (and other CSP-based web applications), and in REST applications. The user must have `%Service_EscalateLogin:U` privileges in order to use escalation roles.

You can use any authentication method when escalating to a new role, but this method must be same method you use for the Management Portal or Terminal, and it must be enabled as an authentication method for the [service](#GSA_manage_services) `%Service_EscalateLogin` (**System** > **Security Management** > **Services**).

For example, if you started your Terminal session with password authentication and attempt to escalate, InterSystems IRIS prompts you for your password, and the **Password** authentication method must be enabled for `%Service_EscalateLogin`.

Similarly, if you started your Management Portal session with LDAP authentication and attempt to escalate, InterSystems IRIS authenticates you with LDAP, and the **LDAP** authentication method must be enabled for %Service_EscalateLogin.

**10.8.2.1 With the Terminal**

To use an escalation role in the Terminal, first open a session and authenticate with a user that has an escalation role configured. At the terminal prompt, enter **$System.Security.EscalateLogin(RoleName, Password)**. *RoleName* and *Password* are optional; if omitted you are prompted to select an available role and then for the user’s password. As a shorthand, you can enter **zsu** and the session prompts for an available role and then for the user’s password.

For example, you can use `$System.Security.EscalateLogin()` with password authentication:

```objectscript
USER>do $System.Security.EscalateLogin("PrivilegedRole", "<password>")
```

Alternatively, you can use **zsu**:

```
USER>zsu "PrivilegedRole"
Escalated Login for User: UserA (Role: PrivilegedRole)
Password: <password>
USER (PrivilegedRole)# exit
USER>
```

The below graphic demonstrates the above example using **zsu**:

> **Figure 9** — image omitted (see PDF page 91)

You must reauthenticate using the same method you initially authenticated with when starting the terminal session.

After the escalation timeout period passes, the terminal screen session locks and you must reauthenticate to continue using the terminal.

The session remains in the escalated state until you exit the escalated state; if the session times out, you are prompted to reauthenticate. To exit the escalated state, enter at the terminal prompt: **exit**, **quit**, or simply **q**.

> [!NOTE]
> InterSystems IRIS does not support command-line debugging with role escalation. The debugger is disabled in an escalated state.

**10.8.2.2 With the Management Portal**

To use an escalation role in the Management Portal, navigate to the homepage. At the top of the page is information about the instance and user session. As long as the user has at least one assigned escalation role, this will include a section for **Escalation Role**. On first login, this value is **(none)**. You can click the value and it presents a window for you to select which escalation role you wish to change to. You must authenticate to use the escalation role.

The session remains in the escalated state until the session times out or you remove the escalated role. To remove the escalation role and de-escalate to your regular role, click **(Remove)** next to the value of **Escalation Role**.

**10.8.2.3 With Web Applications**

For services using CSP Sessions, including CSP and REST web applications, the functionality of escalation roles is similar to that of the management portal. You can call **%Session.EscalateLogin(Role, Password)** in your application to assume a given permitted role. To remove the escalated state and restore the application’s previous roles, you can call `%Session.ClearEscalation().`

For services using token authentication, see [JWT Authentication](ROARS.md#ROARS_iam_jwt) for more details.

**10.8.2.4 JDBC and ODBC Client Connections**

InterSystems IRIS does not support role escalation for JDBC and ODBC client connections. You can control the permissions for client applications and users with SQL privileges and stored procedures.

<a id="GSA_config_roles_escarole_audit"></a>

#### 10.8.3 Auditing Escalation Roles

You can configure audit events for escalation role usage. If configured, you can see Login, LoginFailure, and Logout events for `%Service_EscalateLogin`. Replacing an existing escalation role session results in a Logout of the old role and a Login for the new role. Additionally, DirectMode audit events include commands executed from the escalated terminal session. In all audit events, the escalated role is available in the user’s current **Role** field.

See [Auditing](AAUDIT.md) for more information.

<a id="GSA_config_user_accounts"></a>

## 11 User Accounts

User accounts represent the actual users of InterSystems IRIS® data platform. The [roles](#GSA_config_roles) assigned to a user account determine which [resources](#GSA_using_resources) the user can access. You can also give user accounts specific SQL privileges.

<a id="GSA_config_user_accounts_properties"></a>

### 11.1 User Account Properties

Each user account in InterSystems IRIS has a number of properties. To view the properties for an account, navigate to the **Users** page of the Management Portal (**System Administration** > **Security** > **Users**) and select the user account you want to view.

<a id="GENSYM__7"></a>

The **General** tab for the user account contains the following properties. For information about the other tabs, see [Modify a User’s Roles](#GSA_config_user_accounts_modroles) and [Modifying a User’s SQL-Related Options](#GSA_config_user_accounts_sqlopts).

**Table 11–1: User Account Properties**

| Property Name | Property Description |
| --- | --- |
| Name | Unique user identifier that is up to 160 characters long. Once the user<br>account is created, this cannot be changed.<br>This can include any character except “@” or “*”. A name is not case-<br>sensitive. All usernames can include Unicode characters. A username<br>cannot be the same string as an existing role. |
| Full Name | The user account’s displayable name. |
| Comment | Any text. |
| Password | New password value. This value is never visible, regardless of the<br>privileges of user viewing this page; a user either with the<br>%Admin Secure:Use privilege or assigned to the %All role can change<br>_<br>another user’s password, such as if that user’s password has been<br>forgotten or lost.<br>A password is case-sensitive, may include Unicode characters, and must<br>conform to the pattern (types of characters and length) specified in the<br>Password Pattern field on the System Security Settings page (System Adminis-<br>tration > Security > System Security > System-wide Security Parameters). |
| Confirm Password | Confirmation of new password value. |
| Change password on next login | A check box specifying whether or not the user is required to change the<br>password at the next login. |
| Password never expires | A check box specifying whether or not the system-wide password<br>expiration limit applies to this user. If selected, the user’s password does<br>not expire, even if it has been unchanged for longer than the system limit.<br>To set the password expiration limit, see the System-wide Security<br>Parameters page. |
| User enabled | A check box specifying whether or not the account is currently enabled. |
| Account Never Expires | A check box specifying whether or not the system-wide account inactivity<br>limit applies to this user. If selected, the user’s account does not expire,<br>even if it has been inactive for longer than the system limit. To set the<br>inactivity limit, see the System-wide Security Parameters page. |
| Account expiration date | The last date on which the account can be used. |
| Startup Namespace | The namespace in which to begin execution following login from a<br>terminal-type service or the Portal.This property overrides any namespace<br>value provided via the command invoking InterSystems IRIS. |
| Startup Tag^Routine | The routine to execute automatically following login from a terminal-type<br>service. This property overrides any routine value provided via the<br>command invoking InterSystems IRIS. |
| Email Address | The email address associated with this account. |
| Mobile Phone Service Provider | For two-factor authentication, the user’s mobile phone service provider.<br>If the user’s mobile phone service provide does not appear in the list, you<br>can add a new provide by clicking Create new provider; this displays fields<br>for adding a new mobile phone service provider, which will then be visible. |
| Mobile Phone Number | For two-factor authentication, the mobile phone number at which the user<br>receives a text message containing the second authentication token<br>(factor). |
| Type (only displayed on the Users<br>page) | The kind of user, which is determined by the authentication and<br>role-assignment mechanisms in use. Values can be Password user,<br>Delegated user, Kerberos user, LDAP user, or OS user. For more<br>information on user types, see About User Types below. |

<a id="GSA_config_user_accounts_types"></a>

#### 11.1.1 About User Types

The user account *Type* can be one of the following:

- Password user — This type is authenticated through Instance Authentication, Kerberos (without delegated authorization), or the operating system (without delegated authorization). The InterSystems IRIS tools for editing or otherwise altering users are for use with Password users.
- Delegated user — This type is authenticated through a [user-defined authentication mechanism](ROARS.md#ROARS_iam_delegated). The InterSystems IRIS tools are available only for viewing this type of user’s properties; the user’s properties must be edited through external means.
- Kerberos user — This type is authenticated using Kerberos when delegated authorization is in use; with delegated authorization, InterSystems IRIS tools are available only for viewing this type of user’s properties; the user’s properties must be edited through external means and specified by the **ZAUTHORIZE** routine, as described in [Delegated Authorization](ROARS.md#ROARS_iam_delegauthz). If a user is authenticated through Kerberos without using delegated authorization, then the user is of the Password user type.
- LDAP user — This type is authenticated through [LDAP](ROARS.md#ROARS_iam_ldap). The InterSystems IRIS tools are available only for viewing this type of user’s properties; the user’s properties must be edited through external means.
- OS user — This type is authenticated through the operating system (OS) when delegated authorization is in use; with delegated authorization, InterSystems IRIS tools are available only for viewing this type of user’s properties; the user’s properties must be edited through external means and specified by the **ZAUTHORIZE** routine, as described in [Delegated Authorization](ROARS.md#ROARS_iam_delegauthz). If a user is authenticated through the operating system without using delegated authorization, then the user is of the Password user type.

> [!IMPORTANT]
> A user can only have one type. A user of one type cannot log in using authentication mechanisms associated with another type.

<a id="GSA_config_user_accounts_manage"></a>

### 11.2 Manage User Accounts

To view a list of the existing user accounts, see the **Users** page in the Portal (**System Administration** > **Security** > **Users**). This page displays information on the following fields (as described in more detail in the [User Account Properties](#GSA_config_user_accounts_properties) section):

- **User** — A unique identifier for the user account
- **Full Name** — The account’s displayable name
- **Enabled** — Whether or not the user account is currently enabled
- **Namespace** (default namespace) — The initial namespace for a terminal-type connection
- **Routine** (default routine) — The initial routine executed for a terminal-type connection
- **Type** — The [kind of user account](#GSA_config_user_accounts_types), which is determined by the authentication and role-assignment mechanisms in use

You can perform the following actions from the **Users** page:

- [Create a New User Account](#GSA_config_user_accounts_creating)
- [Edit an Existing User Account](#GSA_config_user_accounts_editing)
- [View a User Profile](#GSA_config_user_accounts_profile)
- [Disable/Enable a User Account](#GSA_config_user_accounts_disableenable)
- [Delete a User Account](#GSA_config_user_accounts_delete)

<a id="GSA_config_user_accounts_creating"></a>

#### 11.2.1 Create a New User Account

To create a new user account:

1. From the Management Portal home page, go to the **Users** page (**System Administration** > **Security** > **Users**).
2. On the **Users** page, select **Create New User**. This displays the **General** tab of the **Edit User** page for creating and configuring user accounts.
3. On the **Edit User** page, set values for the user properties described in the [User Account Properties](#GSA_config_user_accounts_properties) section.

> [!NOTE]
> As a shortcut, if you wish to create multiple accounts with similar characteristics, you can use the **Copy from** field to begin the process. Select an existing user account from the **Copy from** drop-down menu to fill in the following fields with values from the selected account:

  - Full Name
  - Expiration Date
  - Default Namespace
  - Default Tag^Routine
4. Click the **Save** button to create the new user account.

Once you have created a user account, you can then [edit](#GSA_config_user_accounts_editing) its characteristics.

<a id="GSA_config_user_accounts_editing"></a>

#### 11.2.2 Edit an Existing User Account

Once you have created a user account, you can alter any of its basic properties:

1. From the Management Portal home page, go to the **Users** page (**System Administration** > **Security** > **Users**).
2. On the **Users** page, there is a table of user accounts. To edit an existing account, select the name of the account from the table. This displays the **General** tab of the **Edit User** page for creating and configuring user accounts.
3. On the **Edit User** page, you can alter values for the properties described in the [User Account Properties](#GSA_config_user_accounts_properties) section.
4. Click the **Save** button to save the new values for the user account.

You can also modify other aspects of the user account on this page’s other tabs:

- [Roles](#GSA_config_user_accounts_modroles) — Lists the roles that the user account currently holds. You can also give a user account new roles (or take them away) on this page.
- [SQL Properties](#GSA_config_user_accounts_sqlopts) — This includes:
  - **SQL Privileges** — Lists all the SQL privileges that a user account currently holds, on a per-namespace basis. You can also assign or revoke SQL privileges on this page.
  - **SQL Tables** — Lists, by namespace, the tables for which a user account has been granted privileges (%ALTER, DELETE, INSERT, REFERENCES, SELECT, and UPDATE). You can also assign or revoke SQL table privileges on this page.
  - **SQL Views** — Lists, by namespace, the views for which a user account has been granted privileges (%ALTER, DELETE, INSERT, REFERENCES, SELECT, and UPDATE). You can also assign or revoke SQL view privileges on this page.
  - **SQL Procedures** — Lists, by namespace, the stored procedures which a user account can run. You can also assign or revoke the right to run procedures on this page.

> [!NOTE]
> A change to a user account only takes effect after the user logs out and then logs back in.

<a id="GSA_config_user_accounts_modroles"></a>

**11.2.2.1 Modify a User’s Roles**

On the **Roles** tab of the **Edit User** page, you can assign a user account to a role or remove it from a role:

- To assign a user account to a role, first move the role from the **Available** list to the **Selected** list (either double-click it or select it and then click the single right-arrow); click the **Assign** button to assign the user account to the role.
- To assign a user account to all roles, click the double-arrow pointing from the **Available** list to the **Selected** list; click the **Assign** button to assign the user account to all the roles.

> [!NOTE]
> If you assign a user account to all roles, this includes the [predefined %SecureBreak role](#GSA_config_roles_predefined), which limits (and does not expand) the user account’s abilities. If a user account is assigned to the `%SecureBreak` role, this enables the InterSystems IRIS [secure debug shell](GCOS.md#GCOS_debug_secureshellref), which restricts the commands that the user may issue. This may also have unexpected consequences in other areas such as <COMMAND> errors after reaching a BREAK or another error. To resolve this, simply remove the `%SecureBreak` role from the user.

- To remove a user account from a role, click the **Remove** button to the right of role name.
- To remove a user account from all roles, click **Remove All** below the table listing the currently assigned roles. (This button is only present if a user account is assigned to two or more roles.)

<a id="GSA_config_user_accounts_sqlopts"></a>

**11.2.2.2 Modifying a User’s SQL-Related Options**

For every user account, you can grant or remove the following SQL-related characteristics:

- [General SQL Privileges](#GSA_config_user_accounts_SQLprivs)
- [Privileges for Tables](#GSA_config_user_accounts_SQLtbls)
- [Privileges on Views](#GSA_config_user_accounts_SQLviews)

<a id="GSA_config_user_accounts_SQLprivs"></a>

- [Privileges for Stored Procedures](#GSA_config_user_accounts_SQLprocs)

**General SQL Privileges**

On the **SQL Privileges** tab of the **Edit User** page, you can add or remove SQL privilege for a user account:

- To add a privilege to a user account, first move the privilege from the **Available** list to the **Selected** list (either double-click it or select it and then click the single right-arrow); click the **Assign** button to give the privilege to the account. To also add the privilege of being able to grant the added privilege to other user accounts, click the relevant button below the **Available** list.
- To add all privileges to a user account, click the double-arrow pointing from the **Available** list to the **Selected** list; click the **Assign** button to give the privileges to the user account. To also add the privileges of being able to grant the added privileges to other user accounts, click the relevant button below the **Available** list.
- To remove a privilege from a user account, click the **Remove** link to the right of privilege name.
- To remove all privileges from a user account, click the **Remove All** button below the table listing the currently assigned privileges.

The following privileges are available:

- %ALTER _TABLE — For a given namespace, allow the user to run the [ALTER TABLE](RSQL.md#RSQL_altertable) command.
- %ALTER_VIEW — For a given namespace, allow the user to run the [ALTER VIEW](RSQL.md#RSQL_alterview) command.
- %CREATE_FUNCTION — For a given namespace, allow the user to run the [CREATE FUNCTION](RSQL.md#RSQL_createfunction) command.
- %CREATE_METHOD — For a given namespace, allow the user to run the [CREATE METHOD](RSQL.md#RSQL_createmethod) command.
- %CREATE_PROCEDURE — For a given namespace, allow the user to run the [CREATE PROCEDURE](RSQL.md#RSQL_createprocedure) command.
- %CREATE_QUERY — For a given namespace, allow the user to run the [CREATE QUERY](RSQL.md#RSQL_createquery) command.
- %CREATE_TABLE — For a given namespace, allow the user to run the [CREATE TABLE](RSQL.md#RSQL_createtable) command.
- %CREATE_TRIGGER — For a given namespace, allow the user to run the [CREATE TRIGGER](RSQL.md#RSQL_createtrigger) command.
- %CREATE_VIEW — For a given namespace, allow the user to run the [CREATE VIEW](RSQL.md#RSQL_createview) command.
- %DROP_FUNCTION — For a given namespace, allow the user to run the [DROP FUNCTION](RSQL.md#RSQL_dropfunction) command.
- %DROP_METHOD — For a given namespace, allow the user to run the [DROP METHOD](RSQL.md#RSQL_dropmethod) command.
- %DROP_PROCEDURE — For a given namespace, allow the user to run the [DROP PROCEDURE](RSQL.md#RSQL_dropprocedure) command.
- %DROP_QUERY — For a given namespace, allow the user to run the [DROP QUERY](RSQL.md#RSQL_dropquery) command.
- %DROP_TABLE — For a given namespace, allow the user to run the [DROP TABLE](RSQL.md#RSQL_droptable) command.
- %DROP_TRIGGER — For a given namespace, allow the user to run the [DROP TRIGGER](RSQL.md#RSQL_droptrigger) command.
- %DROP_VIEW — For a given namespace, allow the user to run the [DROP VIEW](RSQL.md#RSQL_dropview) command.

<a id="GSA_config_user_accounts_SQLtbls"></a>

**Privileges for Tables**

On the **SQL Tables** tab of the **Edit User** page, you can add or remove table-related SQL privileges for a user account:

1. Choose the relevant namespace from the drop-down near the top of the page. A list of the namespace’s tables will appear.
2. To change privileges for a table, select the **Edit** button in that table’s row. This displays a window for altering privileges.
3. In this window, you can check or uncheck any of the following items:
  - [ALTER](RSQL.md#RSQL_altertable)
  - [SELECT](RSQL.md#RSQL_select)
  - [INSERT](RSQL.md#RSQL_insert)
  - [UPDATE](RSQL.md#RSQL_update)
  - [DELETE](RSQL.md#RSQL_delete)
  - REFERENCES

<a id="GSA_config_user_accounts_SQLviews"></a>

4. After making your selection(s), click the **Apply** button to establish the new privileges for the table.

**Privileges on Views**

On the **SQL Views** tab of the **Edit User** page, you can add or remove view-related SQL privileges for a user account.

To add privileges for the view:

1. Choose the relevant namespace from the drop-down near the top of the page. A list of the namespace’s views will appear.
2. To change privileges for a view, select the **Edit** button in that view’s row. This displays a window for altering privileges.
3. In this window, you can check or uncheck any of the following items:
  - [ALTER](RSQL.md#RSQL_altertable)
  - [SELECT](RSQL.md#RSQL_select)
  - [INSERT](RSQL.md#RSQL_insert)
  - [UPDATE](RSQL.md#RSQL_update)
  - [DELETE](RSQL.md#RSQL_delete)
  - REFERENCES
4. After making your selection(s), click the **Apply** button to establish the new privileges for the table.

<a id="GSA_config_user_accounts_SQLprocs"></a>

**Privileges for Stored Procedures**

On the **SQL Procedures** tab of the **Edit User** page, you can add or remove a user account’s SQL privileges related to stored procedures.

To add privileges for a stored procedure:

1. Choose the relevant namespace from the drop-down near the top of the page. A list of the namespace’s stored procedures will appear.
2. Below this window, click the **Add** button, which displays the **Grant procedure privilege...** dialog.
3. In this dialog, near the top, select the Schema from the drop-down that contains the procedure that you wish to add. This displays a list of the schema’s procedures in the **Available** window on the left part of the page.
4. Move one or more procedures into the **Selected** window. Make sure the **EXECUTE** box is checked, so that the user account has the privilege to execute the stored procedure.
5. Optionally, you can grant the users the ability to grant this privilege on other user accounts; to do this, click the **Grant** **privilege** box near the bottom of the page.
6. Click the **Apply** button to grant the privilege(s) to the user account.

To remove a user account’s stored procedure privileges:

1. Choose the relevant namespace from the drop-down near the top of the page. A list of the namespace’s stored procedures will appear.
2. To change privileges for a stored procedure, select the **Edit** button in that table’s row. This displays a page for altering privileges.
3. On the page that appears, uncheck the **EXECUTE** check box and the **GRANT privilege** check box as appropriate.
4. Click the **Apply** button to change the privilege(s) for the user account.

<a id="GSA_config_user_accounts_profile"></a>

#### 11.2.3 View a User Profile

A user profile provides security information about a user account, such as the roles to which the user account is assigned and the time of the user’s last login. To view a user profile, the procedure is:

1. From the Management Portal home page, go to the **Users** page (**System Administration** > **Security** > **Users**).
2. On the **Users** page, in the row for the user, click **Profile**. This displays the user profile.

<a id="GENSYM__8"></a>

Alternately, if the **Edit User** page is visible for a user account, click **Profile** in the upper-left corner of the page.

The following properties are listed as part of the user profile.

**Table 11–2: User Profile Properties**

| Property Name | Property Description |
| --- | --- |
| Name | Unique user identifier. This can include any characters except the @,<br>which is used to identify a domain. This is editable on the Edit User page. |
| Full Name | The user account’s displayable name. This is editable on the Edit User<br>page. |
| Roles | A comma-separated list of roles assigned to user account. These are<br>editable on the Roles tab of the Edit User page. |
| Last Password Change | The date and time of user account’s most recent password change. |
| Last Login | The date and time of most recent successful login or 0 if there has not yet<br>been a successful login. Read-only. |
| Last Login Device | The IP address of the host from which the user last logged in. |
| Invalid Login Attempts | The number of invalid login attempts since the most recent successful<br>login. Read-only. |
| Last Invalid Login | The date and time of most recent invalid login attempt. Read-only. |
| Last Invalid Login Device | The IP address of the host from which the user last unsuccessfully<br>attempted to log in. |
| Last Reason for Failing to Login | The error thrown for the most recent invalid login attempt. Read-only. |
| Time account was created | The date and time at which the user account was created. Read-only. |
| Username who created account | The account name associated with the user who created the account.<br>Read-only. |
| Time account was last modified | The date and time at which the account was last modified. Read-only. |
| Username who last modified<br>account | The account name associated with the user who last modified the account.<br>Read-only. |
| Information last modified in<br>account | A list of properties that were last modified for the account. Read-only. |

<a id="GSA_config_user_accounts_disableenable"></a>

#### 11.2.4 Disable/Enable a User Account

You can disable or enable a user account. For example, you can disable an account to make it temporarily unavailable; when you enable it later, you then do not have to reconstruct its properties, roles, and so on.

To disable or enable a user account:

1. From the Management Portal home page, go to the **Users** page (**System Administration** > **Security** > **Users**).
2. On the **Users** page, for the user account you wish to disable or enable, click the name of the user account. This displays the**General** tab of the **Edit User** page for that user.
3. On the **Edit User** page, clear or select the **User enabled** field.
4. Click the **Save** button to save the user account in its new state.

<a id="GSA_config_user_accounts_delete"></a>

#### 11.2.5 Delete a User Account

To delete a user account:

1. From the Management Portal home page, go to the **Users** page (**System Administration** > **Security** > **Users**).
2. On the **Users** page, for the user account you wish to delete, select the **Delete** button in that user account’s row.
3. InterSystems IRIS displays a confirmation dialog. Select **OK** to delete the user account and**Cancel** otherwise.

<a id="GSA_config_user_accounts_predefined"></a>

### 11.3 Predefined User Accounts

Every instance of InterSystems IRIS automatically includes the following accounts:

<a id="GENSYM__9"></a>

**Table 11–3: Predefined User Accounts**

| Username | Assigned Roles | Purpose |
| --- | --- | --- |
| Admin | %Manager | Default administrator account.This account exists for all instances<br>of all InterSystems products to support instance administration.<br>InterSystems recommends that you change the password for this<br>account from its initial value and disable the account prior to going<br>into production. |
| CSPSystem | (None) | Default account representing the Web Gateway when it connects<br>to InterSystems IRIS via Instance Authentication for Normal and<br>Locked-down instances. InterSystems recommends that you<br>change the password for this account from its initial value prior to<br>going into production. This user account is used internally by<br>HealthShare and should not be disabled.<br>Note: If you change this user’s password for the instance, you<br>must also change it for the web gateway. |
| IAM | IAM API<br>_ | Default account required to obtain a license for InterSystems API<br>Manager (IAM) from InterSystems IRIS. To use the IAM user, you<br>must enable it and change its password; setting up the IAM user<br>is part of setting up IAM generally. |
| SuperUser | %All | Default account with all privileges available. This account exists<br>for all instances of all InterSystems products to provide complete<br>access to all aspects of the product. InterSystems recommends<br>that you change the password for this account from its initial value<br>and disable the account prior to going into production. |
| UnknownUser | %All (Minimal<br>security) or None<br>(Normal or<br>Locked-Down<br>security) | Default account for a non-logged in user. |
| PUBLIC<br>_ | (None) | Set of privileges given to all users. This is not a login account, so<br>it is always marked disabled, but it still gives assigned privileges<br>to all users. |
| SYSTEM<br>_ | %All | Default SQL account. This account exists for all instances of all<br>InterSystems products to provide SQL access. InterSystems<br>recommends that you disable this account for production systems. |
| Ensemble<br>_ | %All | Interoperability manager (not a login account). Only on<br>InterSystems IRIS instances. This account is used internally by<br>interoperability productions and should not be disabled. |
| HS Services<br>_ | %HS ServiceRole<br>_ | This account is used by healthcare products for internal purposes.<br>®<br>By default, it is disabled for InterSystems IRIS for Health and<br>™<br>InterSystems Health Connect , and must be enabled before using<br>®<br>FHIR -based IHE profiles and mirroring with these products.<br>For other HealthShare solutions, the account is enabled by default<br>and must not be disabled. |

There is also an account called a “privileged user account,” which is created during Normal and Locked Down installations and for which you supply a username and password.

It is not possible to delete the following accounts:

- _Ensemble
- _PUBLIC
- _SYSTEM
- UnknownUser

> [!CAUTION]
> New installations of InterSystems IRIS use the same password for all the predefined accounts, as described in [Initial User Account Passwords](ROARS.md#ROARS_gsecuring_plan_initial_password). The default password is a security vulnerability, particularly in a Minimal Security installation. To address this issue, disable the accounts or change their passwords. InterSystems recommends disabling the accounts after creating a unique account with the `%All` role, as InterSystems IRIS requires at least one enabled account with the `%All` role.

  This is a critical concern with containerized instances in particular; see [Authentication and passwords](ADOCK_iris_images_password_auth.md) for more information, including ways in which you can address the issue.

Additionally, there is a user account called %System, which is not visible and which exists for InterSystems IRIS to use internally. You cannot log in to, edit, or delete this account. This account runs with the `%All` role. Certain routines, such as `%ZSTART` and `%ZSTOP`, are run as this user account; to run such a routine as a different user, call `$SYSTEM.Security.Login()`.

You can delete predefined user accounts, except for the ones listed above. However, there must be at least one account with the `%All` role in addition to %System.

<a id="GSA_config_user_accounts_AcctNotes"></a><a id="GSA_config_user_accounts_UnknownUser"></a>

#### 11.3.1 Notes on Various Accounts

**11.3.1.1 The UnknownUser Account**

For certain applications, or certain parts of an application, unauthenticated users may have a legitimate reason to use InterSystems IRIS, such as for a retail system to display availability of products, prior to the user initiating a purchase. For this type of situation, InterSystems IRIS supports the UnknownUser account. When an unauthenticated user connects, a special name, UnknownUser, is assigned to $USERNAME and the roles defined for that user are assigned to $ROLES.

Unauthenticated access is *not* used when authentication fails. For example, suppose that a user attempts to connect to InterSystems IRIS via terminal and supplies a username and password that fails authentication. Here, the user is not connected to InterSystems IRIS, even if unauthenticated access is permitted; on the other hand, if unauthenticated access is permitted and that same user connects to InterSystems IRIS without supplying a username (such as by pressing the Enter key at the username prompt), then that user is connected as UnknownUser, the unauthenticated user. Similarly, if an ODBC client attempts to connect with null strings for username and password, that connection will be accepted if unauthenticated access is permitted for the service; if the same ODBC client provides a non-empty username and password values that fail authentication, that client is not connected even if unauthenticated access is permitted.

<a id="GSA_config_user_accounts__PUBLIC"></a>

**11.3.1.2 The _PUBLIC Account**

The predefined user account, _PUBLIC, is a special account that does not exist for logins. Rather, it holds a set of roles. These roles are specified as the default roles for any user who connects to the system. This ensures a minimum set of roles for any user. For example, if you associate the %Operator role with the _PUBLIC user, then the value of *$Roles* for any user will always include %Operator. These roles are assigned even when _PUBLIC is marked disabled.

<a id="GSA_config_user_accounts_validating"></a>

### 11.4 Validate User Accounts

If you need to validate user accounts in application code, you can do this by creating a simple routine that attempts to log the user in with the one-argument form of the `$SYSTEM.Security.Login` method. If the login succeeds, the user account is valid; if the login fails, the user account is not valid. When the routine exits (regardless of the login’s success or failure), the current user account will be the one that invoked the routine.

Here is a sample routine to perform this task, called **ValidateUser**:

```objectscript
ValidateUser(TestUser) {
    Write "Validating ",TestUser,"...",!
    New $Roles
    Set sc = $SYSTEM.Security.Login(TestUser)
    If sc = 1 {
        Write $Username," is a valid user.",!
        Write $Username," belongs to the following login roles: ",$Roles,!
    } Else {
        Write TestUser," is not a valid user.",!
    }
    Quit sc
}
```

This routine takes as its single argument, a string that is the name of the user account to be validated. It then performs the following actions:

1. The call of `New $Roles` stacks both the *$Roles* variable and the *$Username* variable. For more information on *$Roles*, see the [$Roles reference page](RCOS.md#RCOS_vroles).
2. It then invokes the one-argument form of the `$SYSTEM.Security.Login` method, which attempts to log the user in and does not require the user’s password. If the login succeeds, the method returns 1; this determines the information that the routine displays and the routine’s return value.
3. When the routine exits, this implicitly logs out the user, if there has been a successful login.

> [!IMPORTANT]
> This routine uses the one-argument form of the `$SYSTEM.Security.Login` method. To successfully invoke the one-argument form of `$SYSTEM.Security.Login`, a user account must have the `IRISSYS:Write` and `%Service_Login:Use` privileges. For more information on `$SYSTEM.Security.Login`, see the reference page for the `%SYSTEM.Security` class.

Here is a sample routine that demonstrates invoking **ValidateUser**, called **VUTest**. It is hard-coded to test two users, one called ValidUser and one called NonexistentUser:

```objectscript
VUTest() {
    Write $Username," is the current user.",!,!
    Set sc = $$^ValidateUser("ValidUser")
    Write !
    Write "Exited validation code. ",$Username," is the current user.",!,!
    Set sc = $$^ValidateUser("NonexistentUser")
    Write !
    Write "Testing complete.",!
    Write $Username," is the current user."
    Quit 1
}
```

Suppose the **VUTest** routine were created in the `User` namespace of an InterSystems IRIS instance, the PrivilegedUser account were a member of the `%All` role, and only the ValidUser were to exist. Here are the results of invoking **VUTest** at a Terminal prompt:

```
Username: PrivilegedUser
Password: ***********
USER>d ^VUTest
PrivilegedUser is the current user.
Validating ValidUser...
ValidUser is a valid user.
ValidUser belongs to the following login roles: %Manager
Exited validation code. PrivilegedUser is the current user.
Validating NonexistentUser...
NonexistentUser is not a valid user.
Testing complete.
PrivilegedUser is the current user.
USER>
```

<a id="GSA_manage_applications"></a>

## 12 Applications

Applications are the primary way that most users interact with InterSystems IRIS® data platform — and application security provides a key set of tools for regulating user access and user actions. Application security uses InterSystems authorization tools to ensure that only the appropriate users can use an application. An application can also escalate its users’ privileges.

This topic covers the following topics:

- [Applications, Their Properties, and Their Privileges](#GSA_manage_applications_about)
- [Application Types](#GSA_manage_applications_types)
- [Create and Edit Applications](#GSA_manage_applications_createedit)
- [Built-In Applications](#GSA_manage_applications_systemapps)

<a id="GSA_manage_applications_about"></a>

### 12.1 Applications, Their Properties, and Their Privileges

From a security standpoint, an application:

- Is an entity that allows users to perform actions
- Is associated with one or more [resources](#GSA_using_resources)
- Has properties that govern its behavior
- Can enhance its users’ privileges while they are running it
- Can include programmatic privilege checks

All these characteristics and capabilities are part of the InterSystems authorization tools, which manage how an application and its users can interact with InterSystems products and other security resources. There are several kinds of applications:

- [Web Applications](#GSA_manage_applications_typecsp)
- [Privileged Routine Applications](#GSA_manage_applications_typeprivrtn)
- [Client Applications](#GSA_manage_applications_typecli)
- [Document Database Applications](#GSA_manage_applications_typedocdb)

This section covers:

- [Applications and Their Properties](#GSA_manage_applications_props)
- [Associating Applications with Resources](#GSA_manage_applications_andrsrcs)
- [Applications and Privilege Escalation](#GSA_manage_applications_privesc)
- [Check for Privileges Programmatically](#GSA_manage_applications_checking)

<a id="GSA_manage_applications_props"></a>

#### 12.1.1 Applications and Their Properties

Applications allow you to specify a set of permitted actions, such as reading from and writing to databases or using other assets. To do this, InterSystems IRIS supports what is called an *application definition*, which is a set of information that represents the application within InterSystems IRIS. (The relationship of an application definition to an application is analogous to that of the relationship of a resource to an asset.) By establishing an application definition, you can control and manage the application.

> [!IMPORTANT]
> Applications and application definitions are frequently referred to interchangeably. The distinction is only important in settings where the executable code or user experience of that code differs from the representation of that code within InterSystems IRIS. The former is the application itself and the latter is the application definition.

Each application, through its application definition, has the following properties:

**Name**

The name of the application. This must start with a forward slash (“/”) and must be followed by an alphanumeric or any of the following characters:

/ , - , _ , . , or %.

The application definition’s name is independent of the name of any resource.

**Description**

A description of the application.

**Enabled**

A switch that specifies if the application is available for use. If the application is not enabled, no one can run the application — not even a member of the `%All` role. For more details on how this property governs each kind of application, see the appropriate section: [Web Applications](#GSA_manage_applications_typecsp), [Privileged Routine Applications](#GSA_manage_applications_typeprivrtn), or [Client Applications](#GSA_manage_applications_typecli).

**Resource**

A resource that manages application behavior. The resource has different effects for different application types: for [web applications](#GSA_manage_applications_typecsp) and [client applications](#GSA_manage_applications_typecli), it controls whether or not users have access to the application; for [privileged routine applications](#GSA_manage_applications_typeprivrtn), it controls the application’s privilege escalation. If a web or client application has no resource, then any user can run the application; if a privileged routine application has no resource, then the application escalates privileges for any user.

Each application definition can only be associated with a single resource. For more details on how this property affects each kind of application, see the appropriate section: [Web Applications](#GSA_manage_applications_typecsp), [Privileged Routine Applications](#GSA_manage_applications_typeprivrtn), or [Client Applications](#GSA_manage_applications_typecli). For more information on how applications interact with resources, see [Associating Applications with Resources](#GSA_manage_applications_andrsrcs).

**Application Roles**

One or more roles to which application users are assigned. While running the application, the user is assigned to its application roles by appending these roles to the list of roles in the *$Roles* variable. For more information on using application roles, see [Applications and Privilege Escalation](#GSA_manage_applications_privesc).

**Matching Roles**

One or more roles that cause the user be assigned to some additional roles (called “target roles”) while running the application. If users are assigned to a matching role, then, while using the application, they are also assigned to any target roles. This is done by appending these roles to the list of roles in the *$Roles* variable. For example, if `%Admin_Manage` is a matching role, then being a member of that role might cause the application user to also become a member of the target role of `%Admin_Secure`. For more information on using matching roles, see [Applications and Privilege Escalation](#GSA_manage_applications_privesc).

All applications have these properties. Each of the [application types](#GSA_manage_applications_types) also has its own other, unique characteristics.

<a id="GSA_manage_applications_andrsrcs"></a>

#### 12.1.2 Associating Applications with Resources

When an application (and therefore its application definition) is a single, unitary whole, it has a single resource — a one-to-one relationship. You can also specify that multiple applications (and therefore multiple application definitions) are associated with a single resource — a many-to-one relationship. For any number of applications, the situation reduces to some combination of these two conditions.

A more complex case is when an application is composed of separate parts, each of which is known as a *sub-application.* An application made up of a group of sub-applications is designed to behave as a single, unitary whole, while allowing different sub-applications to require different kinds of or levels of security. In this situation, it is useful to give each sub-application its own application definition and to associate it with a separate resource. This way, each sub-application can have its own independent security-related behavior. While, from the application perspective, there are multiple sub-applications that compose the larger application, from the InterSystems security perspective, there are simply multiple, individual applications — each with its own application definition — and users pass among them without knowing it. Again, this reduces to the one-to-one and many-to-one cases, except that the multiple application definitions represent what appears to the end-user as a single application. Because the users have already authenticated and by that process have established their roles, then passing from one sub-application to another requires no authentication.

For example, suppose there is an expense-reporting application where all employees can enter expense reports, but only accounting officers can generate checks. In this case, the application might appear as a single whole and the functionality to generate checks would be grayed out for all employees except the accounting officers. To accomplish this, there would be two separate sub-applications, one for entering reports and another for generating checks. All users would be able to use the former and only accounting officers would be able to use the latter. For them, there would be no visible difference between what might simply appear as two separate screens in a single application.

<a id="GSA_manage_applications_privesc"></a>

#### 12.1.3 Applications and Privilege Escalation

Since you can use application resources to escalate a user’s roles, they provide a mechanism for meeting authorization needs that shift dynamically. To perform privilege escalation for an application:

1. Given an existing application, create a resource and then associate the application with the resource.
2. Create one or more roles that hold the Use permission for the resource.
3. Determine the list of privileges that the application requires in order to run. If the application has [sub-applications](#GSA_manage_applications_andrsrcs), there may be more than one such list.
4. Associate each list of privileges with a particular role. Establish each role as an *application role* for the application or sub-application.
5. Establish any *matching roles* for the application or sub-application. Each matching role has one or more *target roles* associated with it.
6. When a user successfully invokes an application, InterSystems IRIS performs two actions:
  - For the duration of application use, it assigns the user to any application roles. (For privileged routine applications, this depends on successfully invoking the **AddRoles** method, as described in [Privileged Routine Applications](#GSA_manage_applications_typeprivrtn).)
  - If the user is assigned to any matching role, the application assigns the user to any target roles for the duration of application use. (Again, for privileged routine applications, this depends on successfully invoking the **AddRoles** method, as described in [Privileged Routine Applications](#GSA_manage_applications_typeprivrtn).)

For example, suppose that an application has its own resource, called `AppRsrc`. Two roles hold the `AppRsrc:Use` privilege; these are `AppUser` and `AppOperator`. `AppOperator` is also a matching role, where the target role is `%Manager`. In this scenario, when a user belonging to the `AppUser` role invokes the application, the value of *$Roles* does not change; when a user belonging to `AppOperator` invokes the application, the value of *$Roles* expands to include `%Manager`. If the application has an application role of `AppExtra`, then a user belonging to the `AppUser` role receives the `AppExtra` role when invoking the application. In the first scenario (matching role only), belonging to the `AppOperator` role causes privilege escalation; in the second scenario (matching role and application role), belonging to either role results in privilege escalation.

**12.1.3.1 User-Based and Application-Based Security**

The InterSystems security model allows for flexible privilege assignment that can be user-based, application-based, or both. The use of an application can be limited to specific users or open to any users. For those users authorized to use the application, there can be several behaviors:

- The application can run with the user’s privileges alone.
- The application can escalate privileges for only some users (using matching and target roles).
- The application can escalate privileges for all users (using application roles).
- The application can escalate some privileges for all users and only escalate other privileges for certain users (using a combination of matching/target roles and application roles).

<a id="GENSYM__10"></a>

Hence, you have control of whether application use is limited to specific users or open to any users; simultaneously, you also have control of whether an application runs with the user’s privileges or with its own privileges. This enables InterSystems IRIS to provide a very flexible model:

***Table 12–1: Protection/Escalation Matrix for Secured Applications***

| Privilege Level /<br>Protection Level | Public Application | Restricted Application |
| --- | --- | --- |
| With User-Dependent<br>Privileges | 1. Any user can run the application.<br>Application runs with user privileges. | 2. Only specified users can run the<br>application. Application runs with user<br>privileges. |
| With Privilege Escalation | 3. Any user can run the application.<br>Application runs with (expanded)<br>application privileges through<br>application roles and matching roles. | 4. Only specified users can run the<br>application. Application runs with<br>(expanded) application privileges<br>through application roles and matching<br>roles. |

Each of the scenarios described in the previous table is commonly used for a different authorization model:

**1. Public Application with User-Dependent Privileges**

This describes an application available to any authenticated user; when run, the application grants no additional privileges. For example, for a company’s contact database, any user belonging to the company-wide role can get the office phone number and email address for any employee; managers hold greater privileges, which entitle them to view employee home phone numbers; HR staff hold even greater privileges, which entitle them to view and update full records. The application is accessible to all employees, and its behavior depends on privileges that each user already has when invoking it — the application itself grants no roles.

**2. Restricted Application with User-Dependent Privileges**

This describes an application available only to a user who belongs to a specified role; when run, the application grants no additional privileges. For example, a company may have a payroll application for its hourly employees, which displays the number of hours worked, pay rate, and so on. To run the application, a user has to be a member of either the `HourlyEmployee` role or the `HourlyManager` role. Once running, the application checks which role was present: members of `HourlyEmployee` can see and *not* edit their own data, while members of `HourlyManager` can see and edit data for their own reports. An employee who is a member of the `HourlyEmployee` role can run the application to check the accuracy of personal data; any other employee (such as one on a salary and who is not a member of the required role) cannot even run the application.

**3. Public Application with Privilege Escalation**

This describes an application available to any authenticated user; when run, the application escalates privileges based on the roles to which the user belongs. (The application can also escalate privileges only for certain roles.) For example, suppose a university has an application where students can review and update their records. Here, any student is an authenticated user and can edit his or her own contact information. To support this functionality, the application includes code for editing an entry; this code checks that the entry being edited matches the authenticated user and, if so, escalates its own privileges to update the record, and then restores the privileges to their previous state. If one student attempts to update another’s record, then the check fails, there is no privilege escalation, and the update does not occur. The application might also check if the user is a member of the registrar’s office role, in which case it would be possible to update information more widely.

**4. Restricted Application with Privilege Escalation**

This describes an application available only to a user who belongs to a specified role; when run, the application escalates privileges based on the roles to which the user belongs. (The application can also escalate privileges only for certain roles.) For example, a hospital’s emergency room might have an application that grants the attending doctor special, wider privileges for viewing the records of patients currently admitted for emergency care. Because of the potentially critical nature of emergency-room cases, the doctor needs to be able to view more information in this setting than while simply making rounds; hence, the privileges are escalated.

<a id="GSA_manage_applications_checking"></a>

#### 12.1.4 Check for Privileges Programmatically

An application can also include code to check if its users have privileges required to perform a particular action. To do this, use the `$SYSTEM.Security.Check` method. The syntax of this call is:

```objectscript
 Set status = $SYSTEM.Security.Check(app_resource, app_permission)
```

where

- *app_resource* is the resource for which the user must hold a permission
- *app_permission* is the permission that must be held.
- *status* is the method’s return value of TRUE or FALSE (1 or 0).

For example, if an application requires a user to have Write permission on the `Application_Order_Customer` resource, then the **Check** call would be:

```objectscript
 Set status = $SYSTEM.Security.Check("Application_Order_Customer", "WRITE")
```

> [!NOTE]
> No privilege is required to call `$SYSTEM.Security.Check`.

<a id="GSA_manage_applications_types"></a>

### 12.2 Application Types

There are several types of applications:

- [Web Applications](#GSA_manage_applications_typecsp)
- [Privileged Routine Applications](#GSA_manage_applications_typeprivrtn)
- [Client Applications](#GSA_manage_applications_typecli)
- [Document Database Applications](#GSA_manage_applications_typedocdb)

<a id="GSA_manage_applications_typecsp"></a>

#### 12.2.1 Web Applications

These applications connect to InterSystems IRIS using the `%Service_WebGateway` service.

For web applications, security information is maintained as part of the Web session. That is, the values of *$USERNAME* and *$ROLES* are preserved across page requests. (More specifically, when processing begins for a page, *$ROLES* contains the user’s roles as well as roles defined for the application. It does not contain roles that have been dynamically added during processing of a previous page via `SET $ROLES` or `$SYSTEM.Security.AddRoles`. This is true for both stateless and “state-full” sessions.

With Web applications, the client (that is, the browser) typically does not send a username and password to the server when it connects. Instead, the user requests a page and the server responds with a [login page](ASCWL.md) that must be completed before the rest of the application can be accessed. If [two-factor authentication](ROARS.md#ROARS_iam_twofactor) is enabled, then, once the user has provided a username and password, the server displays a page for entering the security code; if authentication succeeds, the user has access to the application.

> [!NOTE]
> With two-factor authentication, the server always displays the page for entering the one-time security token — even if the username-password pair is not valid. After the user enters the one-time security token, the server displays a message that access is denied, and provides a minimum of information that could be used against the system.

CSP security processing occurs as follows:

1. As each page request is received, its application is determined from the URL. If the application is not enabled, there is no connection.
2. If the application is the same as the application for the last page processed for the web session, then there is already a connection, so no further security checking is required.
3. If the Use permission for `%Service_WebGateway` is not public and the user does not hold this permission, there is no connection.
4. If the application or `%Service_WebGateway` requires authentication and the user has not already been authenticated, then InterSystems IRIS checks if the request includes *IRISUsername* and *IRISPassword* parameters:
  a. If *IRISUsername* and *IRISPassword* are present, InterSystems IRIS attempts to log in; if the login succeeds, it checks if the user has the Use permission for the application resource. If either of these fail, there is no connection.
  b. If *IRISUsername* and *IRISPassword* are not present, InterSystems IRIS displays an application-specific [login page](ASCWL.md), if one is defined in the web application configuration. (This is the only page in a secure application that can be used prior to login.) If there is no application-specific login page, the username and password fail authentication, or the user does not have the Use permission on the application resource, there is no connection.

For information about editing a web application, see:

- [Create an Application](#GSA_manage_applications_create)
- [Edit a Web Application: The General Tab](#GSA_manage_applications_edit_web)
- [Edit an Application: The Application Roles Tab](#GSA_manage_applications_smpapproles)
- [Edit an Application: The Matching Roles Tab](#GSA_manage_applications_smpmatchroles)
- [Edit an Application: The Cross-Origin Settings Tab](#GSA_manage_application_smpcors)

Also see [Secure Custom Web Application Logins](ASCWL.md).

**12.2.1.1 An Example of Programmatically Escalating Roles in a Web Application**

The following example demonstrates how to escalate application roles for a web application. It performs the following actions:

1. It changes control to the %SYS namespace. This is required to invoke the required calls, because the code for role management and escalation is only available there.
2. It adds the application’s target roles.
  a. All users receive the `MYAPP` role. This is because there is no matching role listed before the colon in the line that initially sets the value of *matchroles*. The syntax is `matchrole:targetrole`, where an empty value for `matchrole` means that all users receive `targetrole`.
  b. It adds the `MYAPP2` roles for users who already have the `MYAPPSPECIAL` role. The syntax here is `matchrole1:targetrole1,matchrole2:targetrole2`. Hence, if a user has the `MYAPPSPECIAL` role, then the applications adds the `MYAPP2` role. (The leading comma follows the syntax for second and subsequent match and target roles; see the `Security.Applications.Create` method for more details.)
3. It uses the local variable that holds role escalation information to update the application’s `MatchRoles` property. The `Security.Applications.Modify` method only updates the properties for which it has values; it leaves the others unchanged.
4. Finally, if role escalation succeeds, announce this.

The code is:

```objectscript
Method UpdateRoles() As %Status {
 // ********************* modify application roles *********************
 write !, "All users receive the added MYAPP role."
 write !, "Users who have MYAPP2 receive MYAPPSPECIAL also."
 // Change to the %SYS namespace.
 new $NAMESPACE
 set $NAMESPACE="%SYS"
 // Add roles for the application.
 //
 // Add the MYAPP role for all users.
 set matchroles=":MYAPP"
 // Also add MYAPP2 for users who already have the MYAPPSPECIAL role.
 set matchroles=matchroles_",MYAPPSPECIAL:MYAPP2"
 // Use the matchroles variable to
 // set the applications's MatchRoles property.
 set MyAppProps("MatchRoles")=matchroles
 set status=##class(Security.Applications).Modify("/csp/MyApp",.MyAppProps)
  // Announce success.
  if $$$ISOK(status) {
    write !, "Roles were successfully modified."
 }
}
```

<a id="GSA_manage_applications_typeprivrtn"></a>

#### 12.2.2 Privileged Routine Applications

A *privileged routine application* grants the privilege to escalate roles to one or more classes or routines for the users of those classes or routines. The classes or routines in a privileged routine application are written in [ObjectScript](GCOS.md). To use a privileged routine application:

1. Create an application definition in the Management Portal, as described in [Create an Application](#GSA_manage_applications_create).
2. Add classes or routines to it, as described in [Edit an Application: The Routines/Classes Tab](#GSA_manage_applications_smprtns).
3. Edit the application definition’s classes or routines in your development environment to escalate roles, as described in [Escalate Roles in a Privileged Routine Application: The AddRoles Method](#GSA_manage_applications_typeprivrtn_esc).

The Portal provides the following pages to edit a privileged routine application (which includes the first two mentioned above):

- [Edit a Privileged Routine Application, a Client Application, or Document Database Application: The General Tab](#GSA_manage_applications_edit_privclidocdb)
- [Edit an Application: The Application Roles Tab](#GSA_manage_applications_smpapproles)
- [Edit an Application: The Matching Roles Tab](#GSA_manage_applications_smpmatchroles)
- [Edit an Application: The Routines/Classes Tab](#GSA_manage_applications_smprtns)

<a id="GSA_manage_applications_typeprivrtn_esc"></a>

**12.2.2.1 Escalate Roles in a Privileged Routine Application:The AddRoles Method**

To escalate roles in a privileged routine application, invoke the **AddRoles** method of the `%SYSTEM.Security` class. To call **AddRoles**, the syntax is:

```objectscript
 Set sc = $SYSTEM.Security.AddRoles("AppDefName")
```

where *AppDefName* is the name of the application definition and *sc* is a status code. If a class or routine is part of an application definition and the user is appropriately privileged, then calling **AddRoles** from that class or routine escalates privileges to include any application roles (as described in “[Edit an Application: The Application Roles Tab](#GSA_manage_applications_smpapproles)”) and any relevant matching roles (as described in “[Edit an Application: The Matching Roles Tab](#GSA_manage_applications_smpmatchroles)”).

> [!IMPORTANT]
> If a routine does not use curly braces to delimit code in its entry points, then control can pass from one entry point to another, possibly resulting in overprivileged users and unintended levels of access. For more information on structuring routines, see [Syntax Rules](GCOS.md#GCOS_syntax).

Processing of the call to **AddRoles** occurs as follows:

1. If the call is not from a privileged class or routine, then the call fails.
2. If the required resource specified in the application definition is not public and the user invoking the method or routine does not have Use permission on this resource, then the call fails.
3. Otherwise, the call succeeds.

> [!TIP]
> To cause the user to give up any application roles and to revert to login roles when control passes out of scope for the routine that escalates privileges, include the following command *prior* to the call to **AddRoles**:

```objectscript
 New $Roles
```

For more information on these topics, see [Programmatically Manage Roles](#GSA_config_roles_prgmgmt).

**12.2.2.2 An Example of Using a Privileged Routine Application**

Suppose there is an application that uses a database called `DB1`. This application’s users hold the `%DB_DB1` role only, so they all have privileges for `DB1`. Some of the application’s users also require temporary access to another database, `DB2`. Those users get access to `DB2` through the **PRAEscalate** method (“PRA” for “Privileged Routine Application”) of the `PRATestClass` class, which escalates their privileges; specifically, **PRAEscalate** adds the `%DB_DB2` role, which provides access to `DB2`.

To enable the **PRAEscalate** method to add the `%DB_DB2` role for the appropriate users, the following security items must exist:

- A resource called `PRATestResource`, which is not public.
- A role called `PRA_DB2`, which has only one privilege: `PRATestResource:Use`.
- The `%DB_DB2` role, which was created when the `DB2` database was created.
- A privileged routine application called PRATestApp. Related to PRATestApp:
  - Users must have the `PRATestResource:Use` privilege to run the PRATestApp application, Therefore, users who require access to the `DB2` database must have the `PRA_DB2` role (which grants the `PRATestResource:Use` privilege).
  - The `PRATestClass` class is part of the PRATestApp application. (To include the class in the application, do so on the **Routines/Classes** tab of the **Edit** page for PRATestApp.)
  - The `%DB_DB2` role is an application role for PRATestApp. (To specify an application role, do so on the **Application** **Roles** tab of the **Edit** page for PRATestApp.)

Given this setup and two users, PRATestBasicUser and PRATestDB2User:

- PRATestBasicUser is a member of `%DB_DB1` only. Therefore, the PRATestApp application does not escalate PRATestBasicUser’s roles, and the user *cannot* use the part of the application that requires access to `DB2`.
- PRATestDB2User is a member of the `%DB_DB1` and `PRA_DB2` roles. Therefore, the PRATestApp application does escalate PRATestBasicUser’s roles, and the user *can* use the part of the application that requires access to `DB2`.

Here is the code of **PRAEscalate**:

```objectscript
Method PRAEscalate()
 {
   Write "This method is a part of the privileged routine application ",!
   Write "called PRATestApp.",!
   Write "The user invoking this routine is ",$Username,!
   Write "The current value of $Roles is ",$Roles,!,!
   Write "Calling the AddRoles method...",!,!
   New $Roles
   Set sc = $SYSTEM.Security.AddRoles("PRATestApp")
   If sc = 1
   {
      Write "Application roles have been added.",!
      Write "$Roles now is ",$Roles,!,!
   } Else {
      Write "The call to AddRoles has failed.",!
      Do $system.Status.DecomposeStatus(sc,.Err)
      Write Err(Err),!
   }
 }
```

Here is the terminal session where PRATestDB2User runs this routine:

```objectscript
Username: PRATestDB2User
Password: ********
USER>set x = ##class(PRATestClass).PRATest()
This method is a part of the privileged routine application
called PRATestApp.
The user invoking this routine is PRATestDB2User
The current value of $Roles is %DB_DB1, PRA_DB2
Calling the AddRoles method...
Application roles have been added.
The current value of $Roles is %DB_DB1, %DB_DB2, PRA_DB2
Removing %DB_DB2 from $Roles...
$Roles now is %DB_DB1, PRA_DB2
USER>
```

Here is the terminal session where PRATestBasicUser runs this routine:

```objectscript
Username: PRATestBasicUser
Password: ********
USER>set x = ##class(PRATestClass).PRATestMethod()
This method is a part of the privileged routine application
called PRATestApp.
The user invoking this routine is PRATestUser
The current value of $Roles is %DB_DB1
Calling the AddRoles method...
The call to AddRoles has failed.
ERROR #862: User is restricted from running privileged application PRATestApp
-- cannot execute.
USER>
```

<a id="GSA_manage_applications_typecli"></a>

#### 12.2.3 Client Applications

These are applications that use the client application type to connect to InterSystems IRIS.

> [!IMPORTANT]
> Regarding client applications:

- They are only supported on Windows. Therefore, options in the Management Portal for these applications are only available on Windows.
- For setting up their authentication, use the tools described in [Authentication](AAUTHN.md).

To edit a client application, the Portal provides the following pages:

- [Edit a Privileged Routine Application, a Client Application, or Document Database Application: The General Tab](#GSA_manage_applications_edit_privclidocdb)
- [Edit an Application: The Application Roles Tab](#GSA_manage_applications_smpapproles)
- [Edit an Application: The Matching Roles Tab](#GSA_manage_applications_smpmatchroles)

<a id="GSA_manage_applications_typedocdb"></a>

#### 12.2.4 Document Database Applications

These are applications that connect to InterSystems IRIS using the [document database](GDOCDB.md).

> [!IMPORTANT]
> For applications, use the authentication tools described in [Authentication](AAUTHN.md).

To edit a document database application, the Portal provides the following pages:

- [Edit a Privileged Routine Application, a Client Application, or Document Database Application: The General Tab](#GSA_manage_applications_edit_privclidocdb)
- [Edit an Application: The Application Roles Tab](#GSA_manage_applications_smpapproles)
- [Edit an Application: The Matching Roles Tab](#GSA_manage_applications_smpmatchroles)

<a id="GSA_manage_applications_createedit"></a>

### 12.3 Create and Edit Applications

This section describes several topics:

- [Create an Application](#GSA_manage_applications_create)
- [Edit a Web Application: The General Tab](#GSA_manage_applications_edit_web)
- [Edit a Privileged Routine Application, a Client Application, or Document Database Application: The General Tab](#GSA_manage_applications_edit_privclidocdb)
- [Edit an Application: The Application Roles Tab](#GSA_manage_applications_smpapproles)
- [Edit an Application: The Matching Roles Tab](#GSA_manage_applications_smpmatchroles)
- [Edit an Application: The Cross-Origin Settings Tab](#GSA_manage_application_smpcors)
- [Edit an Application: The Routines/Classes Tab](#GSA_manage_applications_smprtns)
- [Set the Web Application for an Interoperability-Enabled Namespace](#GSA_manage_applications_web_app_interop)

<a id="GSA_manage_applications_create"></a>

#### 12.3.1 Create an Application

To create an application, the procedure is:

1. In the Management Portal menu, select **System Administration** > **Security**  > **Applications**, which displays the different application types.
2. Choose **Web Applications**, **Privileged Routine Applications**, **Client Applications**, or **Doc DB Applications**. This displays the page for the selected application type.
3. In the upper-left corner of the applications page, click the button to create a new application. This displays the application editing page for the selected application type. You can then edit the application as if it already existed using the information in either:
  - [Edit a Web Application: The General Tab](#GSA_manage_applications_edit_web)
  - [Edit a Privileged Routine Application, a Client Application, or Document Database Application: The General Tab](#GSA_manage_applications_edit_privclidocdb)

<a id="GSA_manage_applications_edit_web"></a>

#### 12.3.2 Edit a Web Application: The General Tab

To edit a web application:

1. In the Management Portal menu, select **System Administration** > **Security** > **Applications** > **Web Applications**.

  This lists configured web applications. The **Type** column identifies an application as a user application (`CSP`) or a system application (`CSP,System`).

2. Select an application, click **Edit**, and enter or change the information.
3. When finished with edits, restart InterSystems IRIS for the new settings to take effect.

**12.3.2.1 General Settings**

The initial section of the **General** tab displays various options.

> [!NOTE]
> This section does not describe fields exclusively related to CSP/ZEN applications. (If you have migrated a CSP/ZEN application to InterSystems IRIS from another InterSystems product, documentation is available for the [relevant fields](https://docs.intersystems.com/latest/csp/docbook/Doc.View.cls?KEY=GCAS_apps#GCAS_apps_smpgen).)

**Name**

An identifier for the application. The name must include a leading slash (`/`), such as in the `/myorg/myapp` application.

> [!NOTE]
> Web applications cannot be named `/csp/{namespace}/images`, `/csp/{namespace}/portal`, or `/csp/{namespace}/deepsee`. The name `/csp/docbook` is reserved. Also avoid the name of any [built-in application](#GSA_manage_applications_systemapps).

**Description**

A text description of the application.

**Namespace**

The namespace where this application runs. When you select a different namespace, the dialog immediately displays the default application for that namespace to the right of this drop-down menu.

**Namespace Default Application**

Whether or not the application is the default application for this namespace. The `%System.CSP.GetDefaultApp` method returns the default application for the namespace. InterSystems IRIS import functions, such as $system.OBJ.Import or $system.OBJ.ImportDir, use the default application when importing a page without an associated application.

**Enable Application**

Whether or not the application is available for use. When enabled, an application is available, subject to user authentication and authorization; when disabled, it is not available.

**Enable REST, WSGI, or CSP/ZEN**

The type of web application:

- **REST** — A [REST application](GREST.md#GREST_intro) using your choice of third-party front-end technologies.
- **WSGI** — A [WSGI application](AWSGI.md) that uses a Python front end, in compliance with the [PEP-3333](https://peps.python.org/pep-3333/) standard.
- **CSP/ZEN** — An application that uses an [InterSystems CSP front end](GCSP.md) or that uses a legacy InterSystems Zen front end. If you have an existing application that uses CSP, InterSystems supports ongoing development using that technology and provides documentation for the CSP settings in [Editing a CSP Application: The General Tab](https://docs.intersystems.com/latest/csp/docbook/DocBook.UI.Page.cls?KEY=GCAS_apps#GCAS_apps_edit_genlweb).

**Dispatch Class**

  (For a REST application) The corresponding custom subclass of `%CSP.REST` for implementing a REST service. For more information, see [Creating a REST Service Manually](GREST.md#GREST_csprest).

**Redirect Empty Path**

  (For a REST application) Whether the application directs empty paths to `/`. For example, for application `/csp/appname`, a request for `/csp/appname` will be redirected to `/csp/appname/`.

**Use JWT Authentication**

  (For a REST application) Whether the application supports JSON web token (JWT) authentication.

**JWT Access Token Timeout**

  (For a REST application) The number of seconds until the JWT expires.

**JWT Refresh Token Timeout**

  (For a REST application) The number of seconds until the refresh token for the JWT expires.

**Application Name**

  (For a WSGI application) The name of the file that contains the callable Python application.

**Callable Name**

  (For a WSGI application) The name of the callable application, if it is not the default (`application`).

**WSGI App Directory**

  (For a WSGI application) The directory that contains the callable Python application.

**12.3.2.2 Security Settings**

The security settings are:

**Resource Required**

A resource for which users must have the Use permission so they can run the application. For information on resources and permissions, see [About Resources](#GSA_using_resources_about).

**Group by ID**

*Do not use.* This field is for migrated legacy applications only and [documentation](https://docs.intersystems.com/latest/csp/docbook/Doc.View.cls?KEY=GCAS_apps#GCAS_apps_smpgen) is available for it.

**Allowed Authentication Methods**

The application’s supported authentication mechanisms. The options available here depend on what is selected on the **Authentication Options** page (**System Administration** > **Security** > **System Security** > **Authentication/Web** **Session Options**). If an application supports multiple authentication mechanisms, authentication occurs as follows:

- If more than one option is enabled *including* **Unauthenticated**, then the user can log in without providing a username and password.
- If multiple options are enabled *and* the user enters a username and password, then InterSystems IRIS attempts [cascading authentication](ROARS.md#ROARS_iam_cascauthe).
- If the selected options are Kerberos authentication and instance authentication (password), but **Unauthenticated** is *not* selected, then the user must provide a username and password. InterSystems IRIS attempts to perform authentication first using Kerberos and then instance authentication. If either succeeds, the user is authenticated; if both fail, the user is denied access.

  For more information, see [Authentication](AAUTHN.md).

**Permitted Classes**

  *Do not use.* This field is for migrated legacy applications only and [documentation](https://docs.intersystems.com/latest/csp/docbook/Doc.View.cls?KEY=GCAS_apps#GCAS_apps_smpgen) is available for it.

<a id="GSA_manage_applications_edit_web_sessionsettings"></a>

**12.3.2.3 Session Settings**

This settings in this section allow you to manage the session properties for a web application.

> [!IMPORTANT]
> To use these settings, you must first set the UseSession parameter of the application’s dispatch class to a non-zero value; otherwise, changes in the value of any of these settings have no effect. For more information, see [Creating a REST Service Manually](GREST.md#GREST_csprest).

The session settings are:

**Session Timeout**

The default session timeout in seconds. You can override this value using the `AppTimeout` property of the `%CSP.Session` object.

Note that if a session changes web applications during its life span, the new application does not uses its default timeout to update the session’s timeout value. For example, if a session starts out in Web Application A, with a default timeout of 900 seconds, and then moves into Web Application B, which has a default timeout of 1800 seconds, the session still times out after 900 seconds.

To cause an application change to update the session timeout value, then, in a session event class, override the **OnApplicationChange** callback method to add code to update the `AppTimeout` property of the *%session* object.

If you disable automatic logouts for **Interoperability** pages in the InterSystems Management Portal, the session timeout does not apply to those pages. That is, the pages will not time out. Disabling automatic logouts is not recommended. For more information, see [Automatic Logout Behavior in the Management Portal](ROARS.md#ROARS_gsecuring_secmgmt_other_autologout).

**Event Class**

The default name of the class (a subclass of `%CSP.SessionEvents`) whose methods are invoked for web application events, such as a timeout or session termination. To override this value, specify the value of the `EventClass` property of the `%CSP.Session` object, using a class name without an extension (such as `.cls`) as the value.

**Use Cookie for Session**

Whether or not the application tracks the browser session by using cookies or a URL-rewriting technique that places a value in each URL. Choices are:

- **Always** — *Default*. Always use cookies.
- **Never** — Never use cookies.
- **Autodetect** — Use cookies unless the client browser has disabled them. If the user has disabled cookies, the application uses URL rewriting.

  Note that this option does not set *whether* an application uses cookies; rather, it controls *how the application* *manages sessions*, subject to the user’s preferences. Further, even with values of **Always** or **Autodetect**, an application only uses cookies if its code is written to do so.

**Session Cookie Path**

  The portion of the URL that the browser uses to send the session cookie back to InterSystems IRIS for this application. If you do not specify a value for this field, the application uses the value of the **Name** field with leading and following slashes as its default scope. Hence, for an application named `myapp`, specifying no value here means that `/myapp/` is the scope.

  The application only sends the cookie for pages within the specified scope. If you restrict the scope to pages required by a single web application, this prevents other web applications on this machine from using this session cookie; it also prevents any other web application on this web server from seeing the cookie.

  Note that a primary application and its subapplications can have different security settings while simultaneously sharing a session cookie (if they all use the primary application’s path).

**Session Cookie Scope**

  Controls the default value of the *SameSite* attribute for session cookies associated with the web application. For more details, see “[About the SameSite Attribute](#GSA_manage_applications_edit_samesite),” below.

**User Cookie Scope**

  Controls the default value of the *SameSite* attribute for user-defined cookies created with %CSP.Response.SetCookie. For more details, see “[About the SameSite Attribute](#GSA_manage_applications_edit_samesite),” below.

<a id="GSA_manage_applications_edit_samesite"></a>

**About the SameSite Attribute**

The `SameSite` attribute determines how an application handles cookies in relation to third-party applications (aka *cross-**site requests*).

The **Session Cookie Scope** and **User Cookie Scope** fields allow you to set `SameSite` for an application’s cookies. **Session** **Cookie Scope** sets the value of the attribute for session, login, CSRF, and Group ID cookies; **User Cookie Scope** sets it for user-defined cookies.

`SameSite` can have a value of:

- **None** — The application sends cookies with cross-site requests. If *SameSite* has a value of **None**, browsers may require applications to use HTTPS connections.
- **Lax** — The application sends cookies with safe, top-level cross-site navigation.
- **Strict** — The application does not send cookies with cross-site requests. (The default for system web applications and new or upgraded user applications.)

To exercise more granular control over an application’s cookies, use the %CSP.Response.SetCookie method, which overrides the default *SameSite* value for a particular cookie. If you use %CSP.Response.SetCookie to specify that a cookie has a `SameSite` value of **None**, then you must use an HTTPS connection.

The SameSite attribute is part of an initiative from the [IETF](https://www.ietf.org/) and is addressed in several of their documents.

<a id="GSA_manage_applications_edit_privclidocdb"></a>

#### 12.3.3 Edit a Privileged Routine Application, a Client Application, or Document Database Application: The General Tab

The procedure is:

1. In the Management Portal menu, select **System Administration** > **Security** > **Applications**, which displays the different application types.
2. Choose **Web Applications**, **Privileged Routine Applications**, **Client Applications**, or **Doc DB Applications**. This displays the page for the selected application type.
3. On the applications page, select the application to edit by clicking on its name. This displays the **Edit** page for the application.
4. By default, the **General** tab appears. For privileged routine applications and client applications, the page’s fields are:

**The name field (varies by application type)**

  An identifier for the application.

**Description**

  A text description of the application.

**Enabled**

  Whether or not the application is available. When enabled, an application is available, subject to user authentication and authorization; when disabled, it is not available.

**Resource required to run the application**

  A resource for which users must have the Use permission (enabled as part of a privilege in a role) in order to perform certain actions. For web and client applications, this resource is required in order to simply operate the application; for privileged routine applications, this resource is required to invoke the **AddRoles** method, which gives the application its ability to escalate roles.

<a id="GSA_manage_applications_smpapproles"></a>

#### 12.3.4 Edit an Application: The Application Roles Tab

For web applications, privileged routine applications, or client applications, you can configure an application so all its users receive certain roles, which are known as *application roles*.

To specify application roles for an application, the procedure is:

1. In the Management Portal menu, select **System Administration** > **Security** > **Applications**, which displays the different application types.
2. Choose **Web Applications**, **Privileged Routine Applications**, or **Client Applications**. This displays the page for the selected application type.
3. On the applications page, select the application to edit by clicking on its name. This displays the **Edit** page for the application.
4. On the **Edit** page, go to the **Application Roles** tab.
5. To specify one or more application roles, click on the roles listed in the **Available** list. Move them into the **Selected** list with the arrows.
6. Click **Assign** to establish the application roles.

<a id="GSA_manage_applications_smpmatchroles"></a>

#### 12.3.5 Edit an Application: The Matching Roles Tab

For web applications, privileged routine applications, or client applications, you can configure an application to support what are called *matching roles* and *target roles*. If a user is assigned to a matching role, then running the application causes InterSystems IRIS to assign the user to any associated target roles. An application can have multiple matching roles; for each matching role, it can have multiple target roles; and multiple matching roles can have the same target role.

To establish a matching role and its target roles for an application, the procedure is:

1. In the Management Portal menu, select **System Administration** > **Security** > **Applications**, which displays the different application types.
2. Choose **Web Applications**, **Privileged Routine Applications**, or **Client Applications**. This displays the page for the selected application type.
3. On the applications page, select the application to edit by clicking on its name. This displays the **Edit** page for the application.
4. On the **Edit** page, go to the **Matching Roles** tab.
5. On the **Matching Roles** tab, choose the role to be a matching role from the **Select a matching role** drop-down.
6. To select the accompanying target role(s), click on the roles listed in the **Available** list. Move them into the **Selected** list with the arrows.
7. Click **Assign** to establish the matching role and its target role(s).

<a id="GSA_manage_application_smpcors"></a>

#### 12.3.6 Edit an Application: The Cross-Origin Settings Tab

Web applications can allow specific origins running in another domain to access to the system through cross-origin resource sharing (CORS). After configuring your web application to [accept a CORS header](GREST.md#GREST_specification_cors_config), you can permit access only to cross-origin requests that come from a particular origin or include a specific header in the management portal to ensure that the requests come from a trusted source. For more information on accepting or processing a CORS header, see “[Supporting CORS in REST Services](GREST.md#GREST_specification_cors).”

To specify origins that can access the system:

1. Modify your REST service to [accept the CORS header](GREST.md#GREST_specification_cors_config).
2. In the Management Portal menu, select **System Administration** > **Security** > **Applications** > **Web Applications** to display a list of web applications.
3. Select the web application you would like to edit by clicking on its name. This displays the **Edit** page for the application.
4. On the **Edit** page, go to the **Cross-Origin Settings** tab.
5. On the **Cross-Origin Settings** tab, add allowed origins or headers. Each section corresponds to a particular CORS header:
  - **Allowed Origins**: Specifies origins allowed to access the application. You can enter a wildcard asterisk (*) to allow every origin; however, note that in this case you should [define how to process the CORS header](GREST.md#GREST_specification_cors_process), as the default CORS header processing is not suitable for REST services handling confidential data when any origin may send a CORS request.

    Adding a value to this section is equivalent to adding an origin to the `Access-Control-Allow-Origin` header.

  - **Allowed Headers**: Specifies the headers that clients are allowed to use in requests.

    Adding a value to this section is equivalent to adding a header to the `Access-Control-Allow-Headers` header.

To add a value to a header, enter it in the corresponding box, then click **Add New**.

For example, to specify that only clients from `https://www.example.com` can send the `Authorization`, `X-Requested-With`, and `X-Custom-Header` request headers to the application:

  - **Allowed Origins**: `https://www.example.com`
  - **Allowed Headers**: `Authorization`, `X-Requested-With`, `X-Custom-Header`

These settings instruct the application to send the following response to the client:

```
Access-Control-Allow-Origin: https://www.example.com
Access-Control-Allow-Headers: Authorization,X-Requested-With,X-Custom-Header
```

6. Remove an allowed origin or header individually by clicking the **Delete** button next to the origin or header name. Alternatively, you can remove all allowed origins or headers by clicking the corresponding **Delete All** button.
7. Select the **Set Access-Control-Allow-Credentials** box to add a Access-Control-Allow-Credentials header to the response, which tells origins that the server allows cross-origin requests to include credentials.

<a id="GSA_manage_applications_smprtns"></a>

#### 12.3.7 Edit an Application: The Routines/Classes Tab

This tab is for privileged routine applications only. On this tab, you can specify the classes or routines that are part of a privileged routine application.

To add a class or routine to privileged routine application, the procedure is:

1. In the Management Portal menu, go to the **Privileged Routine Applications** page (**System Administration** > **Security** > **Applications** > **Privileged Routine Applications**).
2. On the **Privileged Routine Applications** page, there is a list of applications that can be edited. Click the **Name** of the relevant application. This displays the **Edit Privileged Routine Application** page for the application.
3. On the **Edit Privileged Routine Application** page, go to the **Routines/Classes** tab.
4. In the **Routine/Class name** field, enter the name of the routine or class to be added to the application.
5. Specify whether you are adding a **Routine** or a **Class** by selecting the corresponding check box.
6. Click **Assign** to add the routine or class to the application.

<a id="GSA_manage_applications_web_app_interop"></a>

#### 12.3.8 Set the Web Application for an Interoperability–Enabled Namespace

InterSystems IRIS enables you to use a different web application for each interoperability-enabled namespace in a given instance. Consequently, you can enable different sets of users to access different interoperability-enabled namespaces within the same InterSystems IRIS instance.

To set the web application for an existing interoperability-enabled namespace, the procedure is:

1. Create a web application that is a copy of the initial web application for the namespace.

  When you create a namespace, the system creates an initial web application named `/csp/namespace`, where *namespace* is the name of the namespace.

  For instructions, see [Create an Application](#GSA_manage_applications_create). You can use the **Copy from** field to specify the application to copy.

2. Set the `^%SYS("Ensemble","InstalledNamespace","namespace")` global node to the name of the web application that you created. The *namespace* value is the name of the namespace that will use the new web application.

  For example, if you created a web application named `/csp/ensdemocopy` and you want to use the web application for the `ENSDEMO` namespace, then execute the following command in the Terminal:

  ```objectscript
  set ^%SYS("Ensemble","InstalledNamespace","ENSDEMO")="/csp/ensdemocopy"
  ```

  When a user navigates to the interoperability pages for the namespace, the new web application appears.

<a id="GSA_manage_applications_systemapps"></a>

### 12.4 Built-In Applications

InterSystems IRIS includes a number of built-in applications, some of which are designated as system applications. InterSystems IRIS requires system applications to function (as opposed to built-in applications which are used as product tools), so disabling the `%Service_WebGateway` service does not prevent users from accessing them.

> [!IMPORTANT]
> The distinction between a system application and a built-in application is one of security access, not one of functionality. Access to system applications that are web applications requires a properly configured web server and Web Gateway.

<a id="GENSYM__11"></a>

***Table 12–2: InterSystems IRIS Built-In Web Applications***

| Name | Purpose or Managed Interactions | Associated<br>Resource | System<br>Application |
| --- | --- | --- | --- |
| /api/atelier | REST API used by the InterSystems VS<br>Code extensions (%Api.Atelier dispatch<br>class). | %Development IDE<br>_ | No |
| /api/deepsee | REST API used by InterSystems IRIS<br>Business Intelligence (%Api.DeepSee<br>dispatch class). |  | No |
| /api/docdb | DocDB REST API (%Api.DocDB dispatch<br>class). |  | No |
| /api/iam | InterSystems API Manager (IAM) REST API<br>(%Api.IAM dispatch class); used for<br>obtaining an IAM license from InterSystems<br>IRIS. | %IAM | No |
| /api/iknow | iKnow REST API (%Api.iKnow dispatch<br>class). |  | No |
| /api/interop-editors | Rule Editor REST API (%Api.InteropEditors<br>dispatch class). |  | No |
| /api/mgmnt | API Management REST API (%Api.Mgmnt<br>dispatch class). |  | No |
| /api/monitor | Monitoring REST API (%Api.Monitor<br>dispatch class) |  | No |
| /csp/broker | Common static file store. For InterSystems<br>internal use only. |  | Yes |
| /csp/documatic | InterSystems class reference<br>documentation. |  | Yes |
| /csp/sys | General Portal access. |  | Yes |
| /csp/sys/exp | Data management options in the Portal. | • Access<br>Classes, Rou-<br>tines, Globals<br>pages:<br>%DevelopmentCodeModify<br>_<br>or<br>%DevelopmentExport<br>_<br>• Use Export<br>utility in<br>Classes, Rou-<br>tines, Globals<br>pages:<br>%DevelopmentExport<br>_<br>• SQL:<br>%DevelopmentSQL<br>_ | Yes |
| /csp/sys/mgr | Configuration and licensing options in the<br>Portal. | %Admin Manage<br>_ | Yes |
| /csp/sys/op | Operations options in the Portal. | %Admin Operate<br>_ | Yes |
| /csp/sys/sec | Security management and encryption<br>options in the Portal. | %Admin Secure<br>_ | Yes |
| /csp/user | Default application for the USER<br>namespace. |  | No |
| /isc/studio/rules* | Mapping to the CSP rules files. |  | Yes |
| /isc/studio/templates* | Mapping to system-defined Studio template<br>files. | %DevelopmentCodeModify<br>_ | Yes |
| /isc/studio/usertemplates* | Mapping to user-defined Studio template<br>files. |  | No |
| /oauth2 | When InterSystems IRIS is configured as<br>an OAuth 2.0 authorization server, used by<br>that server. | %Admin Secure<br>_ | No |
| /ui/interop | Interoperability applications. This includes:<br>• Rule Editor<br>• Interoperability Editor<br>• Data Transformation Language (DTL)<br>Editor<br>• Business Process Language (BPL)<br>Editor |  | No |

*Note that these web applications are only used in conjunction with Studio, which has been removed as of the 2024.2 release. See [Deprecated and Discontinued Features](GCRN.md#GCRN_discontinued_features) for more information.

On IRIS for Health and Health Connect instances, when you create an interoperability-enabled namespace the following built-in web applications are also created:

<a id="GENSYM__12"></a>

***Table 12–3: Additional IRIS for Health and Health Connect Built-In Web Applications***

| Name | Purpose or Managed Interactions | Associated<br>Resource | System<br>Application |
| --- | --- | --- | --- |
| /csp/healthshare/namespace | General Portal access within the<br>namespace. |  | No |
| /csp/healthshare/namespace/bulkfhir | Bulk FHIR Coordinator user interfaces. |  | No |
| /csp/healthshare/namespace/bulkfhir/api | REST API used to invoke bulk FHIR<br>operations. |  | No |
| /csp/healthshare/namespace/fhirconfig | FHIR Server user interfaces. |  | No |
| /csp/healthshare/namespace/fhirconfig/api | REST API used to configure and manage a<br>FHIR Server. |  | No |
| /csp/healthshare/namespace/services | This web application is not used and can be<br>safely disabled. |  | No |

<a id="GSA_config_tls"></a>

## 13 Configuring TLS

InterSystems IRIS® data platform can support multiple *configurations*, each of which specifies a named set of TLS-related values. All its existing configurations are activated at startup. When you create a new configuration from the Management Portal, InterSystems IRIS activates it when you save it. The page for managing TLS configurations is the **SSL/TLS Configurations** page (**System Administration** > **Security** > **SSL/TLS Configurations**).

<a id="GSA_config_tls_configs_createedit"></a>

### 13.1 Create or Edit a TLS Configuration

The page for creating or editing a TLS configuration is the **SSL/TLS Configurations** page (**System Administration** > **Security** > **SSL/TLS Configurations**). To create a new configuration, click **Create New Configuration**, which displays the **New SSL/TLS** **Configuration** page; to edit an existing configuration, click **Edit** to the right of the name of the configuration. (You can also create a new set of configurations for a mirror member by clicking **Create Configurations for Mirror**; for more information on mirroring and TLS, see “[Configuring InterSystems IRIS to Use TLS with Mirroring](ROARS.md#ROARS_tls_mirroring).”)

When creating or editing a TLS configuration, the following fields are available:

- **Configuration Name** — The string by which the configuration is identified. Configuration names can contain any alphanumeric character and any punctuation except the “|” character.
- **Description** — Any text.
- **Enabled** — Whether or not the configuration is available for activation.
- **Type** — Intended purpose for this configuration, where the choice is **Client** or **Server**; the default is **Client**. Clients initiate the use of the protocol and servers respond to the initial request. (The InterSystems IRIS superserver uses a server configuration; TLS clients use a client configuration.) The value chosen for this field determines:
  - Whether the next field is the **Server certificate verification** or **Client certificate verification** field. If the configuration is for a client, the next field is the **Server certificate verification**, which specifies the verification that may be required for the certificate of any server to which the client is connecting; if the configuration is for a server, the next field is the **Client certificate verification**, which specifies the verification that may be required for the certificate of any client that attempts to connect to the server.
  - The behavior of the **File containing trusted Certificate Authority certificate(s)** field.
- **Server certificate verification** or **Client certificate verification** — Specifies whether or not the configuration requires the verification of the certificate of the peer to which it is connecting.

  A configuration for a client must have a specified **Server certificate verification** and supports possible values of:

  - **None** — Continues under all circumstances.
  - **Require** — Continues only if certificate verification succeeds.

A configuration for a server must have a specified **Client certificate verification** and supports possible values of:

  - **None** — Specifies that the server neither requests nor requires a client certificate.
  - **Request** — Allows the client to provide or not provide a certificate. If the client provides no certificate, then authentication proceeds; if the client provides a certificate and verification fails, then authentication fails.
  - **Require** — Specifies that the client must provide a certificate; authentication depends on verification of the certificate.
- **File containing trusted Certificate Authority certificate(s)** — The path and name of a file that contains the X.509 certificate(s) in PEM format of the Certificate Authority (CA) or Certificate Authorities that this configuration trusts. The configuration uses the certificates of the trusted CA(s) to verify peer certificates. Typically, a production system uses certificates from commercial CAs with publicly available certificates.

  Regarding this field, note the following:

  - You can specify the path of the file as either an absolute path or as a path relative to the *<install-dir>*`/mgr/` directory.
  - On Windows and macOS, you can specify that the configuration uses the list of trusted CA certificates that the local operating system provides. To do so, specify the string `%OSCertificateStore` as the value of this field.

    On Windows, InterSystems IRIS is compatible with the Microsoft Root Certificate Program that uses Windows Update to fetch additional certificates on demand. For more information about how to configure certificate updating, see [Configure Trusted Roots and Disallowed Certificates](https://support.microsoft.com/kb/931125) on the Microsoft website.

  - For a server configuration with a **Client certificate verification** value of **None**, this field is not available, since there is no peer verification.
  - Certificates from the Windows Certificate Export Wizard must be in PEM-encoded X.509 format, not the default of DER-encoded binary X.509.
  - With [mirroring](ROARS.md#ROARS_tls_mirroring), the configuration must also have enough information to verify its own certificate.

For information on how these certificates are used, see [Establishing the Required Certificate Chain](ROARS.md#ROARS_tls_certchain). For information on file names for these certificates and how to verify a certificate chain, see the OpenSSL documentation on the [**verify**](https://www.openssl.org/docs/manmaster/man1/verify.html) command.

- **This client’s credentials** or **This server’s credentials** — The files (if needed) containing the X.509 certificate and private key for the local configuration:
  - **File containing this client’s certificate** or **File containing this server’s certificate** — The full location of the configuration’s own X.509 certificate(s). This must be PEM encoded and can be specified as either an absolute or a relative path. This can include a certificate chain. For information on how this is used for authentication, see [Establishing the Required Certificate Chain](ROARS.md#ROARS_tls_certchain). (Note that certificates from the Windows Certificate Export Wizard must be in PEM-encoded X.509 format, not the default of DER encoded binary X.509.)
  - **File containing associated private key** — The full location of the configuration’s private key file, specified as either an absolute or relative path.
  - **Private key type** — The algorithm used to generate the private key, where valid options are **RSA**, **DSA**, and **ECDSA**.
  - **Private key password** — An optional password for encrypting and decrypting the configuration’s private key.

> [!NOTE]
> If the private key is password-protected and you do not enter a value here, InterSystems IRIS cannot confirm that the private key and the certificate’s public key match each other; this can result in mismatched keys being saved as a key pair.

  - **Private key password (confirm)** — A retyping of the optional password to ensure that it is the intended string.
- **Cryptographic settings**:
  - **Minimum Protocol Version** — The earliest version of the TLS protocol that this configuration supports. This is a drop-down menu that lists all the versions that the instance can support and is TLS v1.2 by default. See note below.
  - **Maximum Protocol Version** — The most recent version of the TLS protocol that this configuration supports. This is a drop-down menu that lists all the versions that the instance can support and is TLS v1.3 by default. See note below.
  - **Enabled cipherlist (TLSv1.2 and below)** — The set of ciphers used to protect communications between the client and the server, if you are using TLS v1.2 or an earlier version. See [Supported Ciphers Syntax](#GSA_config_tls_configs_createedit_ciphersuites) for more information on this topic.
  - **Enabled ciphersuites (TLSv1.3)** — The set of ciphers used to protect communications between the client and the server, if you are using TLS v1.3. See [Supported Ciphers Syntax](#GSA_config_tls_configs_createedit_ciphersuites) for more information on this topic.
  - **Diffie Hellman Bits** — (Servers only) The size in bits of the key that the Diffie Hellman ciphers use. The minimum key size varies by operating system. The **Auto** option specifies a key size that is at least the minimum required for the local operating system. Note that the Open Web Application Security Project (OWASP) recommends a [minimum key size of 2048 bits](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Protection_Cheat_Sheet.html#use-strong-diffie-hellman-parameters).

> [!NOTE]
> As described in [Which TLS Versions Does My Instance of InterSystems IRIS Support?](ROARS.md#ROARS_iam_osbased), the versions of TLS that may be available depend on the version of the underlying OpenSSL libraries that are in use. InterSystems IRIS checks what OpenSSL libraries are in use and attempts to present only the relevant available versions of TLS. A system may, however, be configured in ways that InterSystems IRIS cannot account for. For example, Ubuntu 20.04 ships with a configuration of OpenSSL that has been modified from the default to disallow TLS 1.0 and TLS 1.1. In cases like this, InterSystems IRIS error message and logging are designed to help you determine if there is a conflict between the OpenSSL configuration and the InterSystems IRIS configuration; contact the [InterSystems Worldwide Response Center (WRC)](https://wrc.intersystems.com/) or your operating system vendor if you encounter unexpected behavior.

- **OCSP Settings**:
  - **OCSP Stapling** — Whether or not the configuration supports OCSP stapling.

    If you enable OCSP stapling for a client, then the client requests it; if the server does not provide a stapled OCSP response or the response fails validation, then the handshake fails. If OCSP stapling is enabled for a server, then the server provides a stapled OCSP response when it receives a request from a client.

    InterSystems IRIS creates the OCSP response file if it doesn't exist when you save the TLS configuration. An expired OCSP response automatically updates when you save the TLS configuration or when the server receives a request. Additionally, the CertCheck System Sensor (`%SYS.Monitor.SystemSensors`::`CertCheck()`) updates the response periodically. IRIS background jobs and any jobs that initiate a TLS server connection must have read/write permission on the OCSP response file. You can grant read/write access to the InterSystems IRIS effective group to satisfy these requirements.

    Regardless of whether you enable OCSP stapling, any user who can create a server-side TLS socket can do so with any enabled TLS configuration.

> [!NOTE]
> The required fields vary, depending on whether the configuration is to be a client or server and on the desired features. Not all fields are required for all TLS configurations.

To complete the process of creating or editing a configuration, use the following buttons, which appear at the top of this page:

- **Save** — Dismisses the dialog, saving and then activating the configuration. This saves changes to an existing configuration or the configuration being created.
- **Cancel** — Dismisses the dialog without saving changes to an existing configuration or without saving a configuration being created.
- **Test** — Checks for valid configuration information. If the configuration’s role is as a client, selecting this button also prompts for a server (its host name, not its URL) and a port number; InterSystems IRIS then tries to establish a test connection to that server. (This button is not available when creating a server configuration.)

> [!NOTE]
> The **Test** button may not be able to successfully connect with all TLS servers, even if the configuration has no errors. When testing, the connection attempt performs a TLS handshake followed by an HTTP request. Tests may fail when the target server does not expect to immediately make a TLS handshake connection.

  For example, when servers expect a StartTLS message before the handshake (such as for use with LDAP, SMTP, FTPS, or another protocol), tests fail even though the actual TLS connections to the servers succeed.

  Additionally, the test workflow may not accurately verify servers that require SNI (Server Name Indication), which allow a server to host multiple SSL/TLS certificates on a single IP address.

<a id="GSA_config_tls_configs_createedit_certs"></a>

#### 13.1.1 Required Information for Certificates

When a client authenticates a server, the client needs to have the full certificate chain from the server’s own certificate to the server’s trusted CA certificate — including all intermediaries between the two.

There is an issue when setting up a server TLS configuration and the server’s trusted CA certificate is not a root certificate. In order for authentication to work properly, the client needs to have access to all the certificates that constitute the certificate chain from the server’s personal certificate to a self-signed trusted CA certificate. This chain can be obtained from the combination of the server’s certificate file (sent during the handshake) and the client’s trusted CA certificate file. The self-signed trusted root CA certificate must be in the client’s CA certificate file, and the server’s personal certificate must be the first entry in the server’s certificate file. Other certificates may be divided between the two locations. The same constraints apply in reverse when a client authenticates to a server.

Regarding certificate formats, note that certificates from the Windows Certificate Export Wizard must be in PEM-encoded X.509 format, not the default of DER encoded binary X.509. All certificates must be PEM encoded regardless of file extension.

<a id="GSA_config_tls_configs_createedit_ciphersuites"></a>

#### 13.1.2 Enabled Cipher Suites Syntax

A configuration only allows connections that use its enabled cipher suites. To specify enabled cipher suites, you can either:

- Provide a list of individual cipher suites, using each one’s name
- Use OpenSSL syntax to specify which cipher suites to enable and disable

Both the list of cipher suite names and the syntax for specifying enabled cipher suites is described on the [ciphers(1) man page](https://www.openssl.org/docs/manmaster/man1/ciphers.html) at openssl.org. This syntax allows you to specify guidelines for requiring or proscribing the use of various features and algorithms for a configuration.

> [!NOTE]
> The order of cipher suites in the configuration matters. During the SSL/TLS handshake, the server will prefer the highest-priority cipher supported by both the server and the client. Listing stronger ciphers first ensures better security and performance.

The default set of cipher suites for an InterSystems IRIS configuration is `ALL:!aNULL:!eNULL:!EXP:!SSLv2` which breaks down into the following group of colon-separated statements:

- `ALL` — Includes all cipher suites except the eNULL ciphers
- `!aNULL` — Excludes ciphers that do not offer authentication
- `!eNULL` — Excludes ciphers that do not offer encryption
- `!EXP` — Excludes export-approved algorithms (both 40- and 56-bit)
- `!SSLv2` — Excludes SSL v2.0 cipher suites

For more information, see the OpenSSL documentation on the [ciphers](https://www.openssl.org/docs/manmaster/man1/ciphers.html) command.

<a id="GSA_config_tls_configs_createedit_sscli"></a>

#### 13.1.3 A Note on InterSystems IRIS Client Applications Using TLS

For certain activities, you can use InterSystems IRIS instances to support client applications that interact with the InterSystems IRIS superserver.

When using client applications that interact with the InterSystems IRIS superserver using TLS, the following aspects of the configuration require particular attention:

- **Configuration Name** — While there are no constraints on the name of clients, this information is required to configure the connection.
- **Type** — Because the instance is serving with a TLS client, the type must be specified to be of type **Client**.
- **Ciphersuites** — The specified cipher suites need to match those required or specified by the server.

It is also necessary to ensure that the client and the server are configured so that each may verify the other’s certificate chain, as described in [Establishing the Required Certificate Chain](ROARS.md#ROARS_tls_certchain).

<a id="GSA_config_tls_configs_delete"></a>

### 13.2 Delete a Configuration

The page for deleting a TLS configuration is the **SSL/TLS Configurations** page (**System Administration** > **Security** > **SSL/TLS** **Configurations**). To delete a configuration, click **Delete** to the right of the name of the configuration. The Portal prompts you to confirm the action.

<a id="GSA_config_tls_configs_update"></a>

### 13.3 Update Certificates for Existing Configurations

InterSystems IRIS provides a way for updating the associated certificates for a TLS configuration. After obtaining the new certificates, you can update them in the TLS configuration. The changes take effect with a new network connection. Many connections are dropped and reestablished quickly so the change can be immediate. However, certain connections can remain open for longer, for example, mirroring and certain interoperability interface connections. To ensure that the updated certificates take effect, InterSystems recommends you drop and reestablish these connections.

Mirroring environments require an additional step after reestablishing connections. Please see [Authorizing X.509 DN Updates](GHA.md#GHA_mirror_set_DNupdates) for more details.

<a id="GSA_config_tls_configs_reserved"></a>

### 13.4 Reserved and Required Configuration Names

InterSystems IRIS reserves several TLS configuration names for use with particular features. When using such a feature, you must use the reserved configuration name(s). The reserved configuration names are:

- `%MirrorClient` — For a mirror member when acting as a TLS client. For more information on mirroring and TLS, see “[Configuring InterSystems IRIS to Use TLS with Mirroring](ROARS.md#ROARS_tls_mirroring).”
- `%MirrorServer` — For a mirror member when acting as a TLS server. For more information on mirroring and TLS, see “[Configuring InterSystems IRIS to Use TLS with Mirroring](ROARS.md#ROARS_tls_mirroring).”
- `%TELNET/SSL` — For the Windows Telnet server when accepting connections protected by TLS. For more information on mirroring and Telnet, see “[Configuring the InterSystems IRIS Telnet Server for TLS](ROARS.md#ROARS_tls_telnet_svr).”

> [!IMPORTANT]
> For TLS to function properly, you must use the exact case for each configuration name as it appears here.

<a id="GSA_config_tls_configs_other"></a>

### 13.5 Creating, Editing, and Deleting TLS Configurations Programmatically

To manage TLS configurations programmatically, use:

- The `Security.SSLConfigs` class
- The applicable [configuration merge actions](RACS.md#RACS_actions):
  - [CreateSSLConfig](RACS.md#RACS_createsslconfig)
  - [ModifySSLConfig](RACS.md#RACS_modifysslconfig)
  - [DeleteSSLConfig](RACS.md#RACS_deletesslconfig)

<a id="GSA_manage_superserver"></a>

## 14 Managing Superservers

<a id="GSA_manage_superserver_intro"></a>

### 14.1 Introduction to the Superserver

The InterSystems IRIS® superserver is a process that runs the `%SYS.SERVER` routine. It does the following:

1. Listens on the superserver port
2. Recognizes certain types of incoming TCP requests
3. Handles those requests and responds to the original sender

InterSystems IRIS supports multiple superserver per instance. Each superserver can accept a different combination of connection requests and use TLS independently of each other.

<a id="GSA_manage_superserver_supportedrequests"></a>

### 14.2 Supported Requests

The superserver supports many requests out of the box. These include:

- JDBC and ODBC clients
- CSP/REST
- DataCheck
- ECP (system default superserver only)
- Mirroring (system default superserver only)
- Sharding (system default superserver only)
- SNMP (Windows only)

Additionally, the superserver supports some legacy connections. These connections are disabled by default. These include:

- CacheDirect
- Shadowing
- WebLink
- NodeJS

<a id="GSA_manage_superserver_howworks"></a>

### 14.3 How It Works

The superserver is a process that listens on a predefined port. For the first installed instance of InterSystems IRIS, the system default superserver port number is 1972. Any additional superservers you create have a port number you set during creation.

Each superserver recognizes TCP requests, as detailed in [Supported Requests](#GSA_manage_superserver_supportedrequests), incoming on the predefined port and handles those connections with InterSystems IRIS appropriately. It acts as a middle layer between external connections, which could be clients or other instances of InterSystems IRIS, and the superserver’s associated instance of InterSystems IRIS. You can configure each superserver you create to handle different requests. For example, you can set the system default superserver to only accept system and CSP/REST connections. You can then configure a second superserver to handle some combination of client and other connections and a third superserver to handle a different set of connections.

<a id="GSA_manage_superserver_howworks_systemdefault"></a>

#### 14.3.1 System Default Superserver

InterSystems IRIS comes installed with a superserver as the system default superserver. You can configure this superserver to handle client connections, system connections, such as ECP, Mirroring, and Sharding, and other connections, as well as access to the management portal. See [Changing the System Default Superserver](#GSA_manage_superserver_configure_portal_changesystemdefault) and [Using the CPF and CMF](#GSA_manage_superserver_configure_cpffile) for details on how to change this superserver.

<a id="GSA_manage_superserver_configure"></a>

### 14.4 How to Configure

You can configure a superserver through the management portal, through the `^SECURITY` routine, through the configuration merge file, or programmatically with the `Security.Servers` class.

<a id="GSA_manage_superserver_configure_portal"></a>

#### 14.4.1 Using the Management Portal

You can view all of the superserver configuration definitions in **System** > **Security Management** > **Superservers**.

**14.4.1.1 Creating a Superserver with the Management Portal**

To create a new superserver, click **Create New Superserver**. This takes you to a form of configuration settings with the following fields:

- **Description** — Optional. Text describing this superserver.
- **Port** — Required. A number for a valid, unused port on the system. The superserver listens on this port.
- **Bind Address** — Optional. An IP address or DNS hostname representing which network interface the superserver listens on. For example, a value of `127.0.0.1` binds the superserver to localhost. The superserver with this bind address only accepts local connections.
- **Enabled** — If selected, this superserver is set to active and listening.
- **Client Connections** — Connections that support TLS. Includes:
  - **Enable Clients** — Allow JDBC and ODBC client connections. See Getting Started: ODBC or JDBC Fundamentals for more details on ODBC or JDBC, respectively.
  - **Enable CSP/REST** — Allow web API connections. See [Introduction to CSP-Based Web Applications](GCSP.md#GCSP_intro) or [Introduction to Creating REST Services](GREST.md#GREST_intro) for more details on CSP or REST, respectively.

> [!IMPORTANT]
> To maintain access to the management portal, you must have **Enable CSP/REST** selected for the system default superserver.

  - **Enable DataCheck**— Allow data consistency checking connections. See [Data Consistency on Multiple Systems](GCDI.md#GCDI_datacheck) for more details.

InterSystems IRIS superservers also support legacy client connections. Click **Legacy Settings** to reveal additional connection options. These include:

  - **Enable CacheDirect** — See [Introduction to Caché Direct](https://docs.intersystems.com/latest/csp/docbook/DocBook.UI.Page.cls?KEY=GBCD_intro) for more details.
  - **Enable Shadows** — See [Shadowing](https://docs.intersystems.com/ens201817/csp/docbook/DocBook.UI.Page.cls?KEY=GCDI_shadow) for more details.

Client connections support TLS for encrypting communications. The options for configuring TLS for a superserver are below:

  - **SSL/TLS support level** — The requirement level for connections to use TLS. It has three options:
    - **Disabled** — Client communications do not use TLS.
    - **Enabled** — Client communications may use TLS.
    - **Required** — Client communications must use TLS.
  - **SSL/TLS Configuration** — Required if SSL/TLS support level is enabled or required. See [Configuring TLS](#GSA_config_tls) for more details.
- **System Connections** — Only the system default superserver supports system connections. These include:
  - **Enable ECP** — See [ECP Overview](GSCALE.md#GSCALE_scalability_oview_horizontal_user) for more details.
  - **Enable Mirror** — See [Mirroring Overview](GHA.md#GHA_mirror) for more details.
  - **Enable Sharding** — See [Sharding Overview](GSCALE.md#GSCALE_sharding) for more details.
- **Other Connections** — Connections that do not support TLS. Includes:
  - **Enable SNMP** — Allow Simple Network Management Protocol (SNMP) connections on Windows systems only. See [Monitoring InterSystems IRIS Using SNMP](GCM.md#GCM_snmp) for more details.

InterSystems IRIS superservers also support other legacy connections. To configure these connections, click **Legacy** **Settings**. Options include:

  - **Enable WebLink** — See [Caché WebLink Guide](https://docs.intersystems.com/priordocexcerpts/weblink-42.pdf) for more details.
  - **Enable NodeJS** — See [Using Node.js with Caché](https://docs.intersystems.com/ens201817/csp/docbook/DocBook.UI.Page.cls?KEY=BXJS) for more details.

<a id="GSA_manage_superserver_configure_portal_changesystemdefault"></a>

**14.4.1.2 Editing a Superserver with the Management Portal**

You can edit a superserver configuration by clicking the port number of the superserver you want to change in the superserver definitions list. The only settings you cannot change from this page are the port number, the bind address, and the system default superserver selection.

**14.4.1.3 Changing the System Default Superserver with the Management Portal**

You can change the system default superserver port number in the management portal. You can find the **Superserver Port** **Number** field in **System** > **Configuration** > **Memory and Startup** > **(configuration settings)**. If the port number is not associated with a superserver configuration, the current system default superserver changes port numbers to the newly defined one.

If the port number is associated with a superserver configuration, this superserver configuration becomes the new system default superserver. The change takes effect on system restart.

> [!IMPORTANT]
> To maintain access to the management portal, you must have **Enable CSP/REST** selected for the system default superserver.

<a id="GSA_manage_superserver_configure_securityroutine"></a>

#### 14.4.2 Using ^SECURITY

The `^SECURITY` routine has a menu-driven interface that enables you to perform the following superserver management tasks:

- Create a superserver.
- Edit a superserver.
- List superservers.
- Delete a superserver.
- Export superservers.
- Import superservers.

See [Command-Line Security Management Utilities](GSTU.md#GSTU_seccli) for more information about `^SECURITY`.

**14.4.2.1 Creating a Superserver with ^SECURITY**

Similar to the management portal, you can create a superserver using `^SECURITY`. The fields are the same as in the management portal. To create a superserver using `^SECURITY`, follow these steps:

1. Start the Terminal and log in as a sufficiently privileged user for the relevant instance.
2. At the terminal prompt, switch to the `%SYS` namespace:

  ```
  >zn "%SYS"
  ```

3. Run `^SECURITY`:

  ```
  %SYS>do ^SECURITY
  ```

4. In `^SECURITY`, select option **15) Superserver setup**. This presents you with different options for managing superservers. To create a superserver, select option **1) Create Superserver**.
5. Follow the prompts to enter details about the superserver configuration you wish to create. The fields are the same as in the management portal; see [Using the Management Portal](#GSA_manage_superserver_configure_portal) for more details.

**14.4.2.2 Editing a Superserver with ^SECURITY**

Similar to the management portal, you can edit a superserver using ^SECURITY. To do so, follow these steps:

1. Start the Terminal and log in as a sufficiently privileged user for the relevant instance.
2. At the terminal prompt, switch to the `%SYS` namespace:

  ```
  >zn "%SYS"
  ```

3. Run `^SECURITY`:

  ```
  %SYS>do ^SECURITY
  ```

4. In `^SECURITY`, select option **15) Superserver setup**. This presents you with different options for managing superservers. To edit a superserver, select option **2) Edit Superserver**.
5. To identify which superserver you wish to edit, first enter the port number associated with that superserver. When prompted for the bind address, enter the associated bind address with that superserver. If the bind address is empty, simply continue through the prompts. You need both of these pieces of information to correctly identify and edit the superserver.

> [!IMPORTANT]
> The port number and bind address must match the existing superserver configuration exactly to edit it.

<a id="GSA_manage_superserver_configure_cpffile"></a>

#### 14.4.3 Using the CPF and CMF

The system default superserver port configuration is defined in the [configuration parameter file](RACS.md#RACS_cpf) (CPF) under the **[Startup]** section in the `DefaultPort` field. You can change the default port of the system default superserver in the CPF. You can also change the default bind address with the `DefaultPortBindAddress` field. If the port number is not associated with a superserver configuration, the current system default superserver changes port numbers to the newly defined one. If the port number is associated with a superserver configuration, this superserver configuration becomes the new system default superserver. The port and bind address are initialized on instance start.

You can also configure superservers using the [configuration merge file](RACS.md#RACS_cpf_edit_merge) (CMF). The CMF supports the following three actions for superservers: *CreateServer*, *DeleteServer*, and *ModifyServer* using the properties defined in the `Security.Servers` class.

<a id="GSA_manage_superserver_configure_programmatic"></a>

#### 14.4.4 Programmatically

You can programmatically configure superservers using the `Security.Servers` class. Refer to the class reference for more details on using this class.

<a id="GSA_config_oauth"></a>

## 15 Support for OAuth 2.0 and OpenID Connect

This page introduces InterSystems IRIS® support for [OAuth 2.0 and OpenID Connect](ROARS.md#ROARS_iam_oauth_background).

<a id="GSA_config_oauth_intro_scenarios"></a>

### 15.1 Supported Scenarios

With InterSystems IRIS support for OAuth 2.0 and OpenID connect, you can do any or all of the following:

- Use an InterSystems IRIS web application as a client
- Use an InterSystems IRIS web application as a resource server
- Use an InterSystems IRIS instance as an authorization server

For example, you can use an InterSystems IRIS web application as a client of an authorization server that uses third-party technology. Or you can use third-party clients with an authorization server that is built on InterSystems IRIS. The resource server or resource servers could be implemented in InterSystems IRIS or in a different technology.

In all cases, the authorization server is the most complex element and is generally created first. You create clients later. When you create a client, it is generally necessary to understand the capabilities and requirements of the authorization server, such as the scopes it supports.

<a id="GSA_config_oauth_intro_elements"></a>

### 15.2 InterSystems IRIS Support for OAuth 2.0 and OpenID Connect

The InterSystems IRIS support for OAuth 2.0 and OpenID Connect consists of the following elements:

- Configuration pages in the Management Portal.

  If you configure a client (or a resource server), use the options at **System Administration** > **Security** > **OAuth 2.0** > **Client** **Configuration**.

  If you configure an authorization server, use the options at **System Administration** > **Security** > **OAuth 2.0** > **Server** **Configuration**.

- Classes in the `%SYS.OAuth2` package. These classes are the client API. If you define an InterSystems IRIS web application as an OAuth 2.0 client, your client uses methods in these classes.
- Classes in the `%OAuth2` package. If you use an InterSystems IRIS instance as an OAuth 2.0 authorization server, you customize the server by subclassing one or more of the classes in the package `%OAuth2.Server`. Other classes in `%OAuth2` provide utility methods for your code to call.
- Classes in the `OAuth2` package (in the `IRISSYS` database). These include persistent classes for internal use by InterSystems IRIS, and you can ignore most of them. However, if you want to create configuration items programmatically, you would use a subset of the classes in this package.

The following subsections provide an overview of the configuration items.

<a id="GSA_config_oauth_intro_configclient"></a>

#### 15.2.1 Configuration Items on a Client

Within an InterSystems IRIS instance that is acting as an OAuth 2.0 client, it is necessary to define two connected configuration items for a given client application: a *server description* (which describes the authorization server) and a *client* *configuration* (which configures the client). A given instance can have any number of server descriptions. Each server description has multiple client configurations, as shown in the following figure, which also indicates some of the information stored in these configuration items:

This architecture is intended to simplify configuration, because it enables you to define multiple client configurations that use the same authorization server without needing to repeat the details of the authorization server.

You can create these items via the Management Portal, as described in [Using an InterSystems IRIS Web Application as an OAuth 2.0 Client](ROARS.md#ROARS_iam_oauth_client). Or you can create them programmatically, as described in [Creating Configuration Items Programmatically](ROARS.md#ROARS_iam_oauth_configprog).

<a id="GSA_config_oauth_intro_configserver"></a>

#### 15.2.2 Configuration Items on the Server

Within an InterSystems IRIS instance that is acting as an OAuth 2.0 authorization server, it is necessary to define a *server* *configuration* (which configures the authorization server) and a number of *client descriptions*. The following figure indicates some of the information stored in these configuration items.

|  | Client Description<br>(for resource server)<br>Application name<br>Client type (confidential or public)<br>Client redirection URL<br>SSL configuration<br>Other options<br>cr.i.p.tion |
| --- | --- |
| Other options<br>Client Descr.i.p.tion<br>(for client)<br>Application name<br>Client type (confidential or public)<br>Client redirection URL<br>SSL configuration<br>Other options<br>... | Other options<br>cr.i.p.tion |

**Server Configuration**

`IP address of server` `Permitted scopes` `SSL configuration` `Names of classes that perform` `authentication,validation, etc.` `Other options` `...`

A given InterSystems IRIS instance can have at most one server configuration and can have many client descriptions. One client description is necessary for each client application. A client description is also necessary for each resource server that uses any endpoints of the authorization server. If a resource server does not use any endpoints of the authorization server, there is no need to create a client description for it.

You can create these items via the Management Portal, as described in [Using InterSystems IRIS as an OAuth 2.0 Authorization Server](ROARS.md#ROARS_iam_oauth_authz). Or you can create them programmatically, as described in [Creating Configuration Items Programmatically](ROARS.md#ROARS_iam_oauth_configprog).

<a id="GSA_config_oauth_intro_standards"></a>

### 15.3 Standards Supported in InterSystems IRIS

This section lists the standards that InterSystems IRIS supports for OAuth 2.0 and Open ID Connect:

- The OAuth 2.0 Authorization Framework (RFC 6749) — See [https://datatracker.ietf.org/doc/rfc6749](https://datatracker.ietf.org/doc/rfc6749)
- The OAuth 2.0 Authorization Framework: Bearer Token Usage (RFC 6750) — See [https://datatracker.ietf.org/doc/rfc6750](https://datatracker.ietf.org/doc/rfc6750)
- OAuth 2.0 Token Revocation (RFC 7009) — See [https://datatracker.ietf.org/doc/rfc7009](https://datatracker.ietf.org/doc/rfc7009)
- JSON Web Token (JWT) (RFC 7519) — See [https://datatracker.ietf.org/doc/rfc7519](https://datatracker.ietf.org/doc/rfc7519)
- OAuth 2.0 Token Introspection (RFC 7662) — See [https://datatracker.ietf.org/doc/rfc7662](https://datatracker.ietf.org/doc/rfc7662)
- OpenID Connect Core 1.0 — See [http://openid.net/specs/openid-connect-core-1_0.html](https://openid.net/specs/openid-connect-core-1_0.html)
- OAuth 2.0 Form Post Response Mode — See [http://openid.net/specs/oauth-v2-form-post-response-mode-1_0.html](https://openid.net/specs/oauth-v2-form-post-response-mode-1_0.html)
- JSON Web Key (JWK) (RFC 7517) — See [https://datatracker.ietf.org/doc/rfc7517](https://datatracker.ietf.org/doc/rfc7517)
- OpenID Connect Discovery 1.0 — See [https://openid.net/specs/openid-connect-discovery-1_0.html](https://openid.net/specs/openid-connect-discovery-1_0.html)
- OpenID Connect Dynamic Client Registration — See [http://openid.net/specs/openid-connect-registration-1_0-19.html](https://openid.net/specs/openid-connect-registration-1_0-19.html)
- JSON Web Token (JWT) Profile for OAuth 2.0 Client Authentication and Authorization Grants (RFC 7523) — See [https://tools.ietf.org/html/rfc7523](https://tools.ietf.org/html/rfc7523)
- Proof Key for Code Exchange (RFC 7636) — See [https://tools.ietf.org/html/rfc7636](https://tools.ietf.org/html/rfc7636)

<a id="GSA_config_store"></a>

## 16 Config Store

The Config Store is an ObjectScript API for centralized management of configuration data. Access to configuration data is governed by the standard InterSystems IRIS [resource-based](#GSA_config_store_privileges) security model, and all operations are [audited](#GSA_config_store_audit).

<a id="GSA_config_store_overview"></a>

### 16.1 API Overview

The Config Store API consists mainly of two types of objects:

- `%ConfigStore.Configuration` — The configuration data.
- `ConfigStore.Descriptor` — A formal description of a given category of configuration data which describes its contents and contains an implementation of how the data should be used.

The main operations on configuration data include:

- [**Create**](#GSA_config_store_create) — Create a configuration.
- [**Use**](#GSA_config_store_descriptors) — Use the configuration according to the user-defined method in the descriptor.
- [**Modify**](#GSA_config_store_modify) — Edit a configuration.
- [**Delete**](#GSA_config_store_delete) — Delete a configuration.
- [**Import/Export**](#GSA_config_store_importexport) — Import or Export a configuration.

<a id="GSA_config_store_create"></a>

### 16.2 Creating Configurations

A configuration consists of the following:

- Name — String, the name of the configuration, which has the form: *area*.*type*.*subtype*.*logicalname*. The *subtype* is optional.

  For example:

  - `AI.MCP.MyServer` (subtype omitted; `MyServer` is the logical name)
  - `Integration.JDBC.PostgreSQL.MyConfig`
- Details — A JSON object or `%DynamicObject` object, the actual configuration data. For example:

  ```objectscript
   Set configData = { "domain" : "example.com" }
  ```

To create and save a configuration to the Config Store, use `%ConfigStore.Configuration.Create`. This example shows how to use each field and creates a set of example resources to protect it from reads and writes:

```objectscript
 Set SampleConfigData = { "domain" : "example.com" }
 Do ##class(Security.Resources).Create("ExampleReadResource")
 Do ##class(Security.Resources).Create("ExampleEditResource")
 Do ##class(%ConfigStore.Configuration).Create("Area", "Type", "Subtype", "Example", SampleConfigData,
 "Example Configuration", "An example configuration", "ExampleReadResource", "ExampleEditResource", 1,
 0)
```

Where (a `*` (asterisk) indicates that the argument is required):

```objectscript
 Do ##class(%ConfigStore.Configuration).Create(
    "Area",                      ; Area*
    "Type",                      ; Type*
    "Subtype",                   ; Subtype
    "Example",                   ; Logical name*
    SampleConfigData,            ; Details, either JSON or %DynamicObject*
    "Example Configuration",     ; Display name
    "An example configuration",  ; Description
    "ExampleReadResource",       ; Read resource; if omitted, automatically set to %Admin_ConfigStore
    "ExampleEditResource",       ; Edit resource; if omitted, automatically set to %Admin_ConfigStore
    1                            ; Enables the Configuration (default: 1)
    0                            ; Validates the Configuration with a descriptor (default: 1)
 )
```

For demonstration purposes, the final argument for validation is set to `0` (false) in the previous example. To enable validation for your configurations, see [Descriptors](#GSA_config_store_descriptors).

If you want to verify the contents of the configuration or if you just need more direct access to the configuration data, use `%ConfigStore.Configuration.GetDetails`. This returns the configuration data as a `%DynamicObject`:

```objectscript
 Set sc = ##class(%ConfigStore.Configuration).GetDetails("Area.Type.Subtype.Example", .data, 0, 0)
ZWRITE data
data={"domain":"example.com"}  ; <DYNAMIC OBJECT,refs=1></DYNAMIC>
```

<a id="GSA_config_store_descriptors"></a>

### 16.3 Descriptors

Descriptors describe the data for configurations that share a [*area.type.subtype*](#GSA_config_store_overview). These let you create a schema which validates the contents of a configuration. They also let you create a custom usage method by overriding `ConfigStore.Descriptor.UseConfiguration`; this method provides a more encapsulated interface for callers that want to use the configuration data compared to `%ConfigStore.Configuration.GetDetails`, which simply returns a `%DynamicObject`.

For example, these two configurations share the area, type, and subtype `MyApp.Config.Connection` in their names and can therefore be described by a single descriptor:

```
%ZMyApp.Config.Connection.MyDB
%ZMyApp.Config.Connection.MyWebServer
```

Custom descriptor classes must be mapped to the IRISSYS database by starting their class names with [`Z`, `z`, `%Z`, or `%z`](RCOS.md#RCOS_appx_identifiers_irissys).

The following example creates a simple schema for the domain and port for a server; the latter is not required, so the schema provides a `default`. This class also overrides `ConfigStore.Descriptor.UseConfiguration`, which, for demonstration purposes, simply prints out the contents of the configuration and the properties passed to it:

```objectscript
Class %ZSample.ExampleDescriptor Extends ConfigStore.Descriptor
{
    Parameter Area = "Remote";
    Parameter Type = "Server";
    Parameter Subtype = "Info";
    XData Schema [ MimeType = application/json ]
    {
        {
            "domain": {
                "type": "string",
                "required": true,
                "description": "Domain or IP address of the server."
            },
            "port": {
                "type": "string",
                "required": false,
                "default" : "80",
                "description": "Port number of the server."
            }
        }
    }
    ClassMethod UseConfiguration(details As %DynamicObject, ByRef properties) As %Status
    {
        Write "Contents of configuration: ", details.%ToJSON(), !
        Write "Additional arguments: ", properties.%ToJSON(), !
        Return $$$OK
    }
}
```

After defining the descriptor, creating a configuration whose name contains the prefix `Remote.Server.Info` is validated against the schema if the final argument to `%ConfigStore.Configuration.Create()` is `1`, which indicates that the configuration should be validated:

Invalid data (`domain` not specified):

```objectscript
 Set invalidData = { "port" : "1234" }
 Set sc = ##class(%ConfigStore.Configuration).Create("Remote", "Server", "Info", "Invalid", invalidData,
 "Example Configuration", "An example configuration", "ExampleReadResource", "ExampleEditResource", 1,
 1)
 Do $System.Status.DisplayError(sc)
 ERROR #26432: Configuration validation failed for 'Remote.Server.Info.Invalid': ERROR #26404: Required
 field missing: domain
```

Valid data:

```objectscript
 Set SampleData = { "domain" : "example.com"}
 Set sc = ##class(%ConfigStore.Configuration).Create("Remote", "Server", "Info", "Example", SampleData,
 "Example Configuration", "An example configuration", "ExampleReadResource", "ExampleEditResource", 1,
 1)
```

You can then call `%ConfigStore.Configuration.Use`, passing in the fully-qualified name of your configuration and any other arguments needed to properly use the configuration. This method delegates to your descriptor's custom **UseConfiguration** method. The above example's implementation simply prints out the configuration information and the optional additional arguments (`properties`):

```objectscript
 Set sc = ##class(%ConfigStore.Configuration).Use("Remote.Server.Info.Example", { "path" : "v1/status"
 })
 Contents of configuration: {"domain":"example.com","port":"80"}
 Additional arguments: {"path":"v1/status"}
```

Note that the `properties` argument is used both for passing in arguments and returning values; if your **UseConfiguration** implementation needs to return something, it should use `properties`. This means that if you expect a return value but do not want `properties` to be mutated, you should make a defensive copy before passing it to `%ConfigStore.Configuration.Use`.

InterSystems IRIS includes some predefined descriptors, such as for AI Hub, which you can reference as examples:

- `%AI.ConfigStore.LLMDescriptor`
- `%AI.ConfigStore.MCPDescriptor`

<a id="GSA_config_store_descriptors_allow"></a>

#### 16.3.1 Additional Fields

By default, descriptors enumerate in their `Schema` all possible keys accepted by a given configuration; fields not listed in the `Schema` are considered "unrecognized."

To allow unrecognized fields, you can set `AllowUnrecognizedDetails`:

```objectscript
 // Controls whether unrecognized fields in Details are allowed (default: 0)
 Parameter AllowUnrecognizedDetails As BOOLEAN = 1;
```

<a id="GSA_config_store_descriptors_secrets"></a>

#### 16.3.2 Secrets

To support fields with sensitive content such as API keys or passwords, the Config Store supports referencing secrets stored in the [Secure Wallet](ROARS.md#ROARS_secrets_mgmt); these secrets must use the `CUSTOM` usage type.

For demonstration purposes, this example creates a simple collection, its associated resources, and a secret containing a single API key:

```objectscript
 // Create resources and collection:
 Write ##class(Security.Resources).Create("CollUseResource")
 Write ##class(Security.Resources).Create("CollEditResource")
 Write ##class(%Wallet.Collection).Create("Credentials", {"UseResource" : "CollUseResource",
"EditResource" : "CollEditResource"})
 // Create a secret containing API key
 Set secret = {"Usage": "CUSTOM", "Secret": {"apiKey": "abc-77461937382857"}}
 Set sc = ##class(%Wallet.KeyValue).Create("Credentials.APIKey", secret)
```

If you wanted to use this secret in your configurations, you can define a descriptor with a `secret` field to indicate that the contents of that particular field are a reference to the secret and not the data itself. This example's **UseConfiguration** method uses the fields defined by the schema to construct a simple HTTP request:

```objectscript
Class %ZSample.ExampleDescriptorWithSecret Extends ConfigStore.Descriptor
{
    Parameter Area = "Remote";
    Parameter Type = "Server";
    Parameter Subtype = "Connection";
    XData Schema [ MimeType = application/json ]
    {
        {
            "domain": {
                "type": "string",
                "required": true,
                "description": "Domain or IP address of the server."
            },
            "port": {
                "type": "string",
                "required": false,
                "default" : "80",
                "description": "Port number of the server."
            },
            "apiKey": {
                "type": "secret",
                "required": true,
                "description": "API key used to authenticate to the server."
            }
        }
    }
    // Error checking omitted for brevity
    ClassMethod UseConfiguration(details As %DynamicObject, ByRef properties) As %Status
    {
        Set http = ##class(%Net.HttpRequest).%New()
        Set http.Server = details.domain
        Set http.Port = details.port
        Set http.Https = 1
        Set http.SSLConfiguration = "DefaultSSL"
        Do http.SetHeader("Authorization", "Bearer " _ details.apiKey)
        Set properties = http
        Return $$$OK
    }
}
```

When you create the configuration, you can refer to the secret by providing a string in the following format:

```
secret://CollectionName.SecretName#fieldName
```

For example, to create a configuration with the above descriptor:

```objectscript
 // Set up config data with reference to secret
 Set SampleSecretData = { "domain": "api.example.com", "apiKey" : "secret://Credentials.APIKey#apiKey"
 }
 // Create the configuration using the secret
 Set sc = ##class(%ConfigStore.Configuration).Create("Remote", "Server", "Connection", "Example",
SampleSecretData, "Example Configuration", "An example configuration with a  secret",
"ExampleReadResource", "ExampleEditResource", 1, 1)
```

<a id="GSA_config_store_modify"></a>

### 16.4 Editing a Configuration

To modify a configuration, you must have the `Use` permission on the configuration's EditResource (if it has one) and use `%ConfigStore.Configuration.Modify`. You can modify any of the properties of a Configuration except its name; the `name` is used to specify which Configuration to change:

```objectscript
 %ConfigStore.Configuration.Modify(
    name,             ; %String
    details,          ; JSON/%DynamicObject
    displayName,      ; %String
    description,      ; %String
    readResourceName, ; %String, modifying this requires %Admin_ConfigStore:U
    editResourceName, ; %String, modifying this requires %Admin_ConfigStore:U
    enabled           ; %Boolean
    validateDetails   ; %Boolean, whether to validate the configuration with a descriptor
 )
```

To not modify a particular field, leave it empty. For example, to only change the description:

```objectscript
 Set sc = ##class(%ConfigStore.Configuration).Modify(
    "Sample.Server.Info",,,"New description"
 )
```

<a id="GSA_config_store_delete"></a>

### 16.5 Deleting a Configuration

To delete a configuration, use `%ConfigStore.Configuration.Delete()`:

```objectscript
 Set sc = ##class(%ConfigStore.Configuration).Delete("Sample.Server.Info")
```

<a id="GSA_config_store_importexport"></a>

### 16.6 Importing and Exporting Configurations

To export configurations to a JSON file, use `%ConfigStore.Configuration.Export`. This method lets you export the configurations that match your filter criteria. You can only export configurations that [you have privileges to read](#GSA_config_store_privileges).

```objectscript
 // Exports the single configuration given
 // by the fully-qualified name "Area.Type.SubType.Example"
 Set sc = ##class(%ConfigStore.Configuration).Export("myconfigs.json", .numExported, "Area", "Type",
"Subtype", "Example", *, *)
```

Where:

```objectscript
 %ConfigStore.Configuration.Export(
    "myconfigs.json",  ; %String, Output file path
    .numExported       ; %Integer, the number of configurations exported
    "Area",            ; %String, the area name (* is a wildcard)
    "Type",            ; %String, the type name (* is a wildcard)
    "Subtype",         ; %String, the subtype name (* is a wildcard)
    "LogicalName",     ; %String, the logical name (* is a wildcard)
    *                  ; Filters for enabled (1), disabled (0), or both (*) configurations
    *                  ; Filters for valid (1), invalid (0), or both (*) configurations
 )
```

To export all enabled and valid configurations with with the area, type, and subtype "Remote.Server.Info":

```objectscript
 Set sc = ##class(%ConfigStore.Configuration).Export("myconfigs.json", .numExported, "Area", "Type",
"Subtype", "*", 1, 1)
```

To import configurations, use `%ConfigStore.Configuration.Import`:

```objectscript
 Set sc = ##class(%ConfigStore.Configuration).Import("myconfigs.json", .numImported, .numFailed, 0,
.errors)
```

Where:

```objectscript
 %ConfigStore.Configuration.Import(
    "myconfigs.json",  ; %String, input file path
    .numImported       ; %Integer, the number imported
    .numFailed         ; %Integer, the number that could not be imported
    0                  ; %Boolean, whether to overwrite configurations with the same name (default: 0)
    .errors            ; %DynamicArray, errors during the import process, if any
 )
```

<a id="GSA_config_store_privileges"></a>

### 16.7 Privileges

Operations on the config store are protected by the following [resources](#GSA_using_resources):

- Create — Requires `%Admin_ConfigStore:U`
- Modify or delete — Requires the `Use` permission on the configuration's Edit resource. If you want to change the Configuration's Edit or Read resource, you also need `%Admin_ConfigStore:U`.
- Read or use — Requires the `Use` permission on the configuration's Read resource.

If you create a configuration without specifying a Read or Edit resource, they are both automatically set to `%Admin_ConfigStore`.

<a id="GSA_config_store_audit"></a>

### 16.8 Auditing

Operations on the config store are audited using the following events:

- `%System/%Security/ConfigStoreChange`: Triggered when a user creates, modifies, deletes, imports, or exports a configuration.
- `%System/%Security/ConfigStoreUse`: Triggered when a user calls:
  - `%ConfigStore.Configuration.Use`
  - `%ConfigStore.Configuration.UseConfiguration`
  - `%ConfigStore.Configuration.GetDetails`
  - `%ConfigStore.Configuration.CopyDetails`
- `%System/%Security/AccessDenied`: Triggered when a user attempts to use a configuration without the necessary [privileges](#GSA_config_store_privileges).

<a id="GSA_config_taskmgr"></a>

## 17 Configuring Task Manager Email Settings

You can set the Task Manager to send email notification when a task completes, as described in [Using the Task Manager](#GSA_manage_taskmgr). On the **Task Manager Email Settings** page (**System Administration** > **Configuration** > **Additional Settings** > **Task Manager** **Email**), you can configure the notification settings described on this page.

<a id="GSA_config_taskmgr_email"></a>

### 17.1 Email Configuration Settings

**SMTP Server and Port**

Address and port of your outgoing SMTP (Simple Mail Transfer Protocol) mail server

**SSL Config**

The SSL configuration to use if you want to encrypt the email using SSL/TLS. If there are no SSL configurations on the instance, or you want to create a new one, see [Create or Edit a TLS Configuration](#GSA_config_tls_configs_createedit). If you do not select an SSL configuration, SSL/TLS will not be used.

**SMTP Auth User and Password**

Required only for SMTP authentication to the SMTP server. See RFC 2554 for details. If you do not provide entries, SMTP username and password are set to NULL.

**Sender**

Required only for SMTP authentication to the SMTP server. See RFC 2554 for details.

**Reply To**

Email address to which the recipient should reply

**Success Subject**

The formatted subject line of a successful task message. See the section “Parameters for Subjects and Messages” below.

**Success Message**

The formatted message sent after a successful task runs

**Failure Subject**

The formatted subject line of a failed task message

**Failure Message**

The formatted message sent after a task fails

> [!NOTE]
> You can also configure email settings programmatically through the `%SYS.Task.Config` class.

<a id="GSA_ParametersSubjMess"></a>

### 17.2 Parameters for Subjects and Messages

Format the information in the subject and message text boxes using the task parameters listed at the bottom of the web page and defined in the following table. The web page includes examples.

| Task Parameter | Description |
| --- | --- |
| ID | Task ID |
| DESCRIPTION | Task description |
| NAME | Task name |
| LASTSTARTED | Last time the task started |
| LASTFINISHED | Last time the task finished |
| SCHEDULED | Last scheduled starting time |
| CURRENTDATE | Date the email sent |
| CURRENTTIME | Time the email sent |
| STATUS | Return value of the task:<br>• If the task is successful, this returns "".<br>• If the task results in a trapped error, this returns text from a<br>%Status value.<br>• If the task results in an untrapped error, this returns $ZERROR. |
| TASKCLASS | Task class used for this task; for example, %SYS.Task.IntegrityCheck<br>for a database integrity check task, |
| ERROR | Error code if task failed |
| SUCCESS | Completed message if task ran successfully |

<a id="GSA_config_nls"></a>

## 18 Configuring National Language Support (NLS)

A national language locale defines the character set in which all textual data is encoded by InterSystems IRIS® data platform. The character set is 16-bit Unicode UCS-16.

Each locale contains a number of character tables used by InterSystems IRIS when displaying text, collating data (see [Collation](GSQL.md#GSQL_collation)), converting between uppercase and lowercase letters, matching patterns, and so on. Each locale defines the table to be used for each of these purposes, as well as other details such as date, time, and number formats.

Each InterSystems IRIS instance uses a single current locale; this is determined when the instance is installed, but can be changed at any time. When you change the current locale, some or all of the locale tables used by InterSystems IRIS change.

Installing a new locale does not result in any data conversion, but rather changes how data is represented.

Installing a new locale should not be a frequent operation; it is intended mainly as an upgrade option or the means to correct an installation choice. Always remember that data conversion may be needed and that special attention should be given to global subscripts.

You cannot alter the system locales provided with InterSystems IRIS, which are overwritten when the instance is upgraded.

<a id="GSA_config_nls_portal"></a>

### 18.1 Using the NLS Pages of the Management Portal

The **National Language Settings** pages (**System Administration** > **Configuration** > **National Language Settings**) let you browse existing locales and tables as well as create custom locales. You can install a new current locale, load a new table into memory, and more using the Management Portal. When you select **System Administration** > **Configuration** > **National Language** **Settings**, the following options are available in the right-hand column:

- [Configured Defaults](#GSA_config_nls_portal_defaults)
- [Locale Definitions](#GSA_config_nls_portal_localedef)
- [Import Locale](#GSA_config_nls_portal_import)

<a id="GSA_config_nls_portal_defaults"></a>

#### 18.1.1 Configured Defaults

The **Configured Defaults** page (**System Administration** > **Configuration** > **National Language Settings** > **Configured Defaults**) displays the locale table currently used by default for each purpose within InterSystems IRIS. When writing ObjectScript code or using some utilities, it is possible to specify a particular table for a given purpose; the default table isused when no table is specified.

Each table name is color-coded to show whether the setting was inherited from the current locale at installation or specified using the NLS class packages, as described in [Using System Classes for National Language Support](GSTU.md#GSTU_customize_nls).

The configuration defaults are a property of the instance, not of the locale. Therefore, when the instance is upgraded, the default selections are preserved.

<a id="GSA_config_nls_portal_localedef"></a>

#### 18.1.2 Locale Definitions

From the **Locale Definitions** page (**System Administration** > **Configuration** > **National Language Settings** > **Locale Definitions**), you can select a locale at the **Select a locale** drop-down and perform several actions. The drop-down is always set to the current locale when the page first displays.

- Using the **Use locale date/time/number formats for [current locale]** drop-down, indicate whether or not you want to use the date, time, and number formats specified by the current locale. Note that this always applies to the current locale, not a locale you have selected in the **Select a locale** drop-down but not yet installed.
- To view the details of a selected locale, click **Properties**. The next page displays the locale properties grouped into categories. For locales you have added, you can edit the fields and click **Save** to save these changes. You cannot edit the system locales provided with InterSystems IRIS. The properties are as follows:
  - **Basic Properties**
  - **Date,Time, and Number Formats**
  - **Internal Tables** — You have two options when editing the internal tables:
    - **Edit Tables** — You may select or delete a table from the list boxes by double clicking an item, or by selecting an item and then clicking **>** or **<** to move it from the appropriate list.

      Tables that require at least one entry are indicated by an asterisk (`*`); the other tables may be left empty.

    - **Edit Defaults** — You may choose the default from the values you enter in the **Edit Tables** function of the **Internal Tables** category.
  - **Input/Output Tables** — You can edit, add, or remove a table when choosing to edit this category.
    - To edit a table, click the table in the first list. The table name appears in the lower box. You can modify the values and click **Save**.
    - To remove a table, click the table in the first list. The table name appears in the lower box; click **Remove**. A confirmation box displays offering you the option to **Cancel** or **OK** the delete.
    - To add a table, click **Add**. The lower box has the **Table** field enabled and the **Remove** option disabled. You can enter a table name and enter the **Output to** and **Input from** fields.

Click **Save** when you have made all your updates. If the save is successful, the updated list appears; otherwise, an appropriate error message displays.

  - **Input/Output Defaults**
  - **Strings**
- To take further actions, click the following buttons:
  - **Validate** — Validates the selected locale, displaying an error message if the locale cannot be validated. This is useful when creating custom locales.
  - **Copy** — Creates a copy of the selected locale, which you can then customize. The name of the copy must contain four characters beginning with `y` and ending with `8` or `w`. The default description is `Copy of`*%locale*, where *%locale* is the selected locale name. When the copy is created, it is added to the **Select a locale** drop-down.
  - **Export** — Exports a locale to an `.xml` file. For example, you might export a custom locale you created and import it on another instance using the [Import Locale](#GSA_config_nls_portal_import) page. The default name is `loc_%locale.xml`, where *%locale* is the selected locale. In addition, you can include the path of the export file; if you do not specify the path, the default location is *install-dir*`\mgr`.
  - **Install** — Installs the selected locale as the current locale for the instance. An initial validation occurs; if it fails, an error message displays, otherwise you can continue with installation.
  - **Load Table** — Lets you load a table from the selected locale (the current locale or another) into memory from disk. Select a table type and then a table name from the list populated after you select the type. Click **OK** to load the table or **Cancel** to close the dialog box and return to the **Locale Definitions** page.
  - **Delete** — Deletes a locale. You can delete only custom locales; the button is disabled when a system locale is selected. You cannot delete the current locale even if it is a custom locale. You must confirm deletion of the locale before proceeding.

<a id="GSA_config_nls_portal_import"></a>

#### 18.1.3 Import Locale

From the **Import Locale** page (**System Administration** > **Configuration** > **National Language Settings** > **Import Locales or** **Tables**), you can import locales or tables. For example, you can import a custom locale exported (as described in the previous section) from another instance.

1. Select the **Import Type** > **Locale** is the default.
2. Enter a file name and click **Import**. The only valid file extensions are `.xml` and `.goq`.
3. A message displays indicating how many locales, tables, and subtables have been imported.

<a id="GSA_config_nls_classes"></a>

### 18.2 Using the NLS Class Packages

[System Classes for National Language Support](GSTU.md#GSTU_customize_nls) contains details on using both the `%SYS.NLS` and `Config.NLS` class packages.

[The %SYS.NLS Classes](GSTU.md#GSTU_customize_nls_sys) section contains details on using the following classes:

- `%SYS.NLS.Device` — Properties of the current device.
- `%SYS.NLS.Format` — Date, time, and number formats.
- `%SYS.NLS.Locale` — Basic properties of current locale (read-only).
- `%SYS.NLS.Table` — System and process tables (I/O and internal).

[The Config.NLS Classes](GSTU.md#GSTU_customize_nls_config_nls) section contains details on using the following classes:

- `Config.NLS.Locales`
- `Config.NLS.SubTables`
- `Config.NLS.Tables`

You can also find details on each of these classes in the *InterSystems Class Reference*.

<a id="GSA_config_wqm"></a>

## 19 Configuring Work Queue Manager Categories

The Work Queue Manager enables you to distribute work to multiple concurrent processes programmatically in order to improve performance. For more information, see [Using the Work Queue Manager](GWORK.md).

When your code initializes a set of worker jobs using the Work Queue Manager, that code can specify the category that supplies the worker jobs. A *category* is an independent pool of workers with its own maximum of workers.

The system supplies two categories that you cannot delete: `Default` and `SQL`. By default, the maximum number of workers for these categories is **Dynamic**, which is equivalent to twice the number of cores available to your system.

The **Work Queue Manager Categories** page enables you to create, modify, and delete categories as described in the following sections. Any changes that you make are reflected in the [configuration parameter file](RACS.md#RACS_CPF), `iris.cpf`.

<a id="GSA_config_wqm_new"></a>

### 19.1 Creating a Work Queue Manager Category

From the **Work Queue Manager Categories** page, you can create new categories.

Category names must be unique and are case sensitive. Additionally, category names can include only letters, numbers, dashes, underscores, and periods, and have a maximum of 64 characters.

To create a new category, do the following:

1. Navigate to **System Administration** > **Configuration** > **System Configuration** > **WQM Categories**.
2. Click **Create Category**.
3. In the **Category name** field, type a name for the category.
4. In the **Max active workers** field, select the maximum number of active worker jobs kept in the pool of jobs that service requests in this category. InterSystems IRIS detects idle jobs and automatically starts new jobs to keep the maximum active job number around this limit. By default, InterSystems IRIS dynamically adjusts this limit based on system resources, up to a maximum of 16 workers.
5. In the **Default workers** field, select the default number of worker jobs assigned to a work group, when a work group in this category is created and no worker job count is specified. By default, InterSystems IRIS dynamically adjusts this value based on system resources, up to a maximum of 8 workers.
6. In the **Max workers** field, select the maximum number of worker jobs kept in the pool of jobs servicing requests in this category. If the number of jobs requested by a work group in this category is greater than this limit, then InterSystems IRIS provides workers only up to this maximum value. By default, InterSystems IRIS dynamically adjusts this value based on system resources, up to a maximum of 16 workers.
7. In the **Partition Size (KB)** field, enter the desired value for the maximum partition size ([`$ZSTORAGE`](RCOS.md#RCOS_vzstorage)) for each worker job in this category. Either specify a value for the maximum partition size, enter `0`, or leave the field empty. If `0` is entered or the field is left empty, InterSystems IRIS will use the current fallback value, see [Category Properties](GWORK.md#GWORK_categories_props) for more information. When creating a new category InterSystems IRIS uses `0` for this field by default.
8. In the **Timeout (seconds)** field, enter the desired value for the worker’s idle timeout in seconds. Either specify a value for the worker’s idle timeout, enter `0`, or leave the field empty. If `0` is entered or the field is empty, InterSystems IRIS will use the current fallback value, see [Category Properties](GWORK.md#GWORK_categories_props) for more information. When creating a new category InterSystems IRIS uses `0` for this field by default.

<a id="GSA_config_wqm_modify"></a>

### 19.2 Editing or Deleting a Work Queue Manager Category

From the **Work Queue Manager Categories** page, you can modify the maximum number of workers for an existing category and delete user-specified categories as follows:

1. Navigate to **System Administration** > **Configuration** > **System Configuration** > **WQM Categories**.
2. Click **Edit** or **Delete** for the relevant category.

<a id="GSA_manage_databases"></a>

## 20 Maintaining Local Databases

You can review and maintain local databases on the **Databases** page of the Management Portal (**System Operations** > **Databases**). From this page, you can view the following information:

- [Databases General Information](#GSA_manage_databases_info) — Overview information for all databases.
- [Databases Free Space Information](#GSA_check_databases_freespace) — Free space information for all databases.
- [Database Details Page](#GSA_manage_databases_details) — Specific information for individual databases. You can also perform maintenance operations to increase free space from this page.

You also have the option to perform an integrity check using the buttons at the top of the page. For more information, see [Verifying Structural Integrity](GCDI.md#GCDI_integrity_verify).

Most of the information and operations described in this section can also be found and performed using the [^DATABASE](GSTU.md#GSTU_seccli_database) command line utility.

<a id="GSA_manage_databases_info"></a>

### 20.1 Databases General Information

<a id="GENSYM__13"></a>

The **Databases** page (**System Operation** > **Databases**) contains a list of all local databases. For each local database, you see the following information:

**Table 20–1: Local Databases Information**

| Column Heading | Definition |
| --- | --- |
| Name | The database name; click this name to display more details. See Database Details Page. |
| Directory | The system directory in which the database resides. |
| Max Size (GB) | The maximum size allocated to which the database can grow, in gigabytes. This value<br>is subject to the database format and the Extended Database Size setting. |
| Size (MB) | The current allocated size of the database, in megabytes.<br>Note: This field measures the logical size of the database. As a result, the size reported<br>here may be lower than the physical size of the database, in particular for the<br>IRISTEMP database. |
| Status | The status of the database: mounted (including which permissions it has), unmounted,<br>or dismounted.<br>• A mounted database is one for which Mount Required at Startup is selected, as<br>described in Edit Database Properties, and which therefore must be mounted for<br>®<br>InterSystems IRIS data platform to start or become primary in a mirror; in this case,<br>it is always mounted and accessible when InterSystems IRIS starts. Alternatively,<br>it is a previously unmounted database that has been mounted dynamically when<br>you accessed it or explicitly mounted it; in this case, it remains mounted until you<br>explicitly dismount it or restart/stop InterSystems IRIS.<br>• An unmounted database is one for which Mount Required at Startup is not selected<br>and which therefore does not need to be mounted for InterSystems IRIS to start or<br>become mirror primary, and has been neither accessed nor explicitly mounted; it is<br>mounted dynamically when you access it or explicitly mount it, and remains mounted<br>until you explicitly dismount it or restart/stop InterSystems IRIS.<br>• A dismounted database is one that has been explicitly dismounted; it is inaccessible<br>until you explicitly mount it or restart/stop InterSystems IRIS (that is, a dismounted<br>database is not mounted dynamically if you try to access it).To permanently dismount<br>a database you must remove it from the configuration, as described in Local<br>Databases. |
| Encrypted | Indicates whether or not the database is encrypted. |
| Journal | Indicates whether globals in the database are journaled with a Y or an N. |

In addition, the page contains a filter bar that you can use to control the number of databases displayed. For example, to list only the system databases, you might enter `IRIS*` in the **Filter:** text box; and/or to list only five databases per page, enter `5` in the **Page size:** text box; and/or to limit the number of rows displayed to three, enter `3` in the **Max rows:** text box (a **+** sign displayed with the number in the **Results** field indicates there are additional databases that meet the specified criteria, but they are not displayed).

<a id="GSA_check_databases_freespace"></a>

### 20.2 Database Free Space Information

Managing the free space (empty blocks) in a database is an important aspect of database maintenance. To see free space information, you can display the [Free space view](#GSA_freespace_with_portal) of the Management Portal or use the [`^%FREECNT`](#GSA_freespace_with_FREECNT) utility. Remember that the size and free space attributes of a database in normal operation change continuously, and that numbers reported by the Portal or the utility at a given point in time are approximations only.

If you determine that a database has more free space than is necessary, you may compact and truncate the database as described in [Database Details Page](#GSA_manage_databases_details).

<a id="GSA_freespace_with_portal"></a>

#### 20.2.1 Display Free Space Information Using the Management Portal

To display free space information, which shows information about the amount of free space on each local database, navigate to the **Databases** page (**System Operation** > **Databases**) and click the **Free space view** radio button. The following table describes the information displayed:

<a id="GENSYM__14"></a>

***Table 20–2: Local Databases Free space Information***

| Column Heading | Definition |
| --- | --- |
| Name | The database name; click this name to display more details. See Database Details<br>Page. |
| Directory | The system directory in which the primary volume of the database resides. |
| Max Size | The maximum allocated size to which the database can grow, in gigabytes. The<br>default is unlimited when you create a database. This value is subject to the<br>database format and the Extended Database Size setting. |
| Size | The current allocated size of the database, in megabytes.<br>Note: This field measures the logical size of the database. As a result, the size<br>reported here may be lower than the physical size of the database, in<br>particular for the IRISTEMP database. |
| Expansion Size | Size (in MB) by which to expand the database. The default and recommended<br>setting is zero (0) when you create a database, which indicates the use of system<br>defaults (12% of the current size or 10 MB, whichever is larger). Under this setting,<br>the expansion size will not be greater than 1GB. |
| Available | The amount of free space (in MB) available in the database. |
| % Free | The percentage of free space available in the database. |
| Disk Free Space | The amount of space free on the volume. |
| Status | The status of the directory, which indicates if the database is mounted and with<br>what permissions. |

For information about performing free space management operations from the Management Portal, see [Database Details Page](#GSA_manage_databases_details).

<a id="GSA_freespace_with_FREECNT"></a>

#### 20.2.2 Display Free Space Information Using ^%FREECNT

InterSystems IRIS also provides the `^%FREECNT` utility, which you run by entering **do ^%FREECNT** in the Terminal, to display the free space available in a database.

When using `^%FREECNT` in the `%SYS` namespace, you can choose to display the free space of all databases by entering an asterisk (*) at the prompt, or enter one database directory name. For example:

```
%SYS>do ^%FREECNT
Database directory to show free space for (*=All)? *
Databases Selected
------------------
c:\MyIris\mgr\
c:\MyIris\mgr\irisaudit\
c:\MyIris\mgr\irislib\
c:\MyIris\mgr\irislocaldata\
c:\MyIris\mgr\irismetrics\
c:\MyIris\mgr\iristemp\
c:\MyIris\mgr\user\
Device:
Right margin: 80 =>
```

```
                            Database Free Space
                              Nov 18 2024  7:25 PM
Database                           Max Size  Size    Available %Free   Disk Free
c:\MyIris\mgr\                    Unlimited 191MB   19MB      9.94    60.79GB
c:\MyIris\mgr\irisaudit\          Unlimited 1MB     0.43MB    43      60.79GB
c:\MyIris\mgr\irislib\            Unlimited 319MB   27MB      8.46    60.79GB
c:\MyIris\mgr\irislocaldata\      Unlimited 1MB     0.55MB    55      60.79GB
c:\MyIris\mgr\irismetrics\        Unlimited 1MB     0.38MB    38      60.79GB
c:\MyIris\mgr\iristemp\           Unlimited 4MB     1.5MB     37.5    60.79GB
c:\MyIris\mgr\user\               Unlimited 1MB     0.43MB    43      60.79GB
```

In a namespace other than `%SYS`, the utility shows the free space of the databases in that namespace. For example:

```
USER>Do ^%FREECNT
```

```
Databases Selected
------------------
c:\MyIris\mgr\user\
Device:
Right margin: 80 =>
```

```
                            Database Free Space
                              Nov 18 2024  7:28 PM
Database                           Max Size  Size    Available %Free   Disk Free
c:\MyIris\mgr\user\                 Unlimited 1MB     0.52MB    52      42.72GB
```

> [!NOTE]
> A `<-` flag (in the %Free column) indicates that the percentage of free space in the specified database has dropped below 5%. Ensure that there is enough space on the file system to handle database expansion.

The `^DATABASE` utility is another way to display free space information, as well as perform other database tasks. For example, you can [compact globals in a database](#GSA_glocomp_databases_freespace), or you can recreate a database, which lets you clear the data in an existing database without changing the database’s name or size. See [^DATABASE](GSTU.md#GSTU_seccli_database) for information about the utility.

> [!NOTE]
> The data structures used by InterSystems IRIS are self-balancing and suffer no performance degradation over time. It is never necessary to take a database down to rebuild it nor to compress data or indexes to regain performance.

<a id="GSA_manage_databases_details"></a>

### 20.3 Database Details Page

The **Database Details** page displays detailed information about any database. To access this information from the Management Portal:

1. Display the **Databases** page (**System Operation** > **Databases**).
2. Click the name of the database for which you would like to see more details.

Along the top of the **Database Details** page is a row of buttons, which allow you to perform various database operations:

- **Mount** / **Dismount** — Mount or dismount a database. The new status remains in effect until you explicitly change it or restart/stop InterSystems IRIS; to permanently dismount a database, you must remove it from the configuration.
- [Compact](#GSA_compact_databases_freespace) — Move free space distributed throughout a database to its end.
- [Truncate](#GSA_remove_databases_freespace) — Return free space at the end of a database to the underlying file system.
- [Defragment](#GSA_defrag_databases_freespace) — Relocate global blocks so that the blocks representing a given global are in continuous sequence.

The page also includes information specific to the selected database, which is organized into a [General Information](#GSA_manage_databases_details_info_table) table and a [Database Size](#GSA_manage_databases_details_size_table) table:

<a id="GSA_manage_databases_details_info_table"></a>

**Table 20–3: General Information**

| Field | Definition |
| --- | --- |
| Directory | Name of directory where this database resides. |
| Resource Name | Resource name assigned to this database. |
| Mounted | Indicates whether this database is mounted. |
| Read Only | Indicates whether this database is mounted as read-only. |
| Read Only Reason | The reason the database is mounted as read-only. |
| Encrypted | Indicates whether this database is encrypted. |
| Encryption Key ID | Indicates encryption key ID. |

<a id="GSA_manage_databases_details_size_table"></a>

**Table 20–4: Database Size**

| Field | Definition |
| --- | --- |
| Block Size | Block size (bytes) for this database. |
| Blocks | Current number of blocks within this database. |
| Max Size | Maximum size (MB) allowed for this database. |
| Size | Current size (MB) of this database. |
| Block Format | Physical format of blocks, either Base or Extended for Extended Database<br>Size. |
| Expansion Size | Amount (MB) this database will expand by. |
| Available Space | Available space within this database. |
| % Free Space | % Free space within this database. |
| Disk Free Space | Free space on disk containing this database. |
| Last Expansion Time | Last time this database expanded. |
| Full | Indicates that this database is full. |

<a id="GSA_compact_databases_freespace"></a>

### 20.4 Compacting a Database

*Compacting* a database moves free space distributed throughout the database to its end by relocating global blocks. You can then return the free space to the underlying file system by [truncating](#GSA_remove_databases_freespace) the database. (You can also compact globals; see [Compact Globals in a Database](#GSA_glocomp_databases_freespace).)

When you *compact* a database, you specify the amount of the available free space to be positioned at its end, and the operation rearranges global blocks to ensure that at least that amount of free space is located at the end. (The operation cannot create more free space, so it can never place more at the end than the total available amount.)

For example, suppose the size of a database is 50 MB, with 15 MB of that being free space, and 5 MB of that free space already positioned at the end of the database. If you compact the database and specify more than 5 MB but less than 15MB, global blocks are moved from the end of the database to the beginning until the free space at the end equals the amount you specified; if you specify 15 MB, all possible global blocks are moved to the beginning.

To compact a database:

1. Navigate to the **Databases** page (**System Operations** > **Databases**).
2. Click the name of the database you want to compact. This takes you to its [Database Details](#GSA_manage_databases_details) page.
3. Click **Compact** on the ribbon at the top of the page. This displays the **Compact Database** dialog box, which shows the name and location of the database, its current size, the total available free space, and the amount of free space currently at the end of the file.
4. Specify the amount of free space you want at the end of the file in the **Target free space (in MB) at end of file** text box. Your entry must be within the stated range. Once you have entered an amount, click **OK**. If all of the free space is already at the end, or there is no free space, the prompt does not appear and the **OK** button is disabled.

> [!NOTE]
> For a number of reasons, the operation may move more free space than the amount you specify. Conversely, because the numbers reported are approximations, it is possible that not all of the free space displayed can actually be moved.

5. When the task is complete, a **Background Task Info** dialog box appears. Optionally, you can also view the task on the **Background Tasks** page (**System Operation** > **Background Tasks**).
6. Click **Close** to redisplay the **Database Details** page. The page should automatically refresh to show the new database information.

> [!NOTE]
> The compact database operation is designed to run concurrently with normal database activity. The operation does consume some system resources, however, and may not complete if the system is under extremely high load. For these reasons, InterSystems recommends running this and other database reorganization operations (including [compacting](#GSA_glocomp_databases_freespace) and [defragmenting](#GSA_defrag_databases_freespace) globals) during off-peak hours, and running only one such operation on a system at a time.

<a id="GSA_remove_databases_freespace"></a>

### 20.5 Truncating a Database

*Truncating* a database returns free space from the end of one or more database volumes to the underlying file system. A database is often truncated after being [compacted](#GSA_compact_databases_freespace), which moves free space to the end of the volume(s).

Compaction operations on [multivolume databases](#GSA_multivolume_database) can cross volume boundaries and leave one or more volumes completely empty. Truncation operations can cross volume boundaries and remove these empty volumes.

When you *truncate* a database, you specify a target size for the database. If there is sufficient free space at the end of the database volume(s), the operation removes enough to reduce the database to the target size; if not, it removes all that can be removed. (To find out how much of a database’s free space is positioned for truncation, compact the database; you do not need to complete the operation to display current total available free space and the amount eligible for truncation.)

> [!NOTE]
> This feature is not applicable to databases with raw volumes.

To truncate a database:

1. Navigate to the **Databases** page (**System Operations** > **Databases**).
2. Click the name of the database you want to truncate. This takes you to its [Database Details](#GSA_manage_databases_details) page.
3. Click **Truncate** on the ribbon at the top of the page. This displays the **Truncate Database** dialog box, which shows the name, location, and current size in megabytes (MB) of the selected database.
4. Enter the **Target File Size (MB)**, which must be less than the current size, and click **OK**. Enter `0` to remove all possible free space from the end of the file.

> [!NOTE]
> Free space for truncation purposes is different than free space for storing data. Certain control structures can be deleted during truncation if they are not being used for data storage. This can lead to a difference in reported free space.

<a id="GSA_defrag_databases_freespace"></a>

### 20.6 Defragmenting a Database

*Defragmenting* a database rearranges global blocks within the database so that all of the blocks containing data for a given global are in consecutive sequence. The operation does not place big string blocks or pointer blocks from a global in sequence, but it does locate them in a contiguous area. As part of the process, the **Defragment a database** option compacts all globals in the same manner as the [**Compact globals in a database**](#GSA_glocomp_databases_freespace) option, but with a target density of 70%. (If this is lower than the current global block density of the database, the size of the database does not increase.)

> [!NOTE]
> The `IRISTEMP` database cannot be defragmented.

In general, it is not necessary to run defragmentation on any regular basis. Some workloads, however, particularly those that read large portions of a database sequentially, can benefit from having global blocks organized sequentially.

The defragmentation process requires a certain amount of free space at the end of the database. For this reason, the following possibilities exist:

- If there is enough free space at the end to perform the operation, it completes without any changes to the database beyond global defragmentation.
- If there is not enough free space in the database, the database is expanded as necessary. When defragmentation is complete, you can [truncate](#GSA_remove_databases_freespace) the database to remove the added free space.
- If there is not enough free space in the database but there is significant free space that could be moved to the end, you are informed of this. In this case, [compacting](#GSA_compact_databases_freespace) the database before you choose the **Defragment a database** option reduces the amount of expansion required to complete the defragmentation operation.

To defragment the globals in a database, use the following procedure:

1. Navigate to the **Databases** page (**System Operations** > **Databases**).
2. Click the name of the database you want to defragment. This takes you to its [Database Details](#GSA_manage_databases_details) page.
3. Click **Defragment** on the ribbon at the top of the page. This displays the **Defragment Database** dialog box, which shows the name, location, and current size in megabytes (MB) of the selected database, as well as a message describing the free space needed to defragment.
4. Click **OK**.
5. When the task is complete, a **Background Task Info** dialog box appears. Optionally, you can also view the task on the **Background Tasks** page (**System Operation** > **Background Tasks**).
6. Click **Close** to redisplay the **Database Details** page. The page should automatically refresh to show the new database information.

> [!IMPORTANT]
> The defragment operation temporarily relocates all of the data in the database, regardless of the degree of global fragmentation in the database prior to running the operation. Subsequent runs of the operation consume similar amounts of resources but do not provide any additional benefit.

> [!NOTE]
> The defragment operation is designed to run concurrently with normal database activity. The operation does consume some system resources, however, and may not complete if the system is under extremely high load. For these reasons, InterSystems recommends running this and other database reorganization operations (including [compacting a database](#GSA_compact_databases_freespace) and [compacting globals](#GSA_defrag_databases_freespace)) during off-peak hours, and running only one such operation on a system at a time.

  Global defragmentation can involve a temporary increase in the size of the database being compacted. If this causes the database to reach its configured maximum size (see [Local Databases](#GSA_config_database_local)), or if expansion is not possible because there is insufficient space available on the storage volume, the operation is canceled.

<a id="GSA_glocomp_databases_freespace"></a>

### 20.7 Compacting Globals in a Database

Another way to manage database space is to compact the globals in a database using the `^DATABASE` routine. Compacting globals consolidates global data into fewer blocks, increasing the amount of free space in a database.

When globals are created and updated, InterSystems IRIS typically allocates data in a manner that fills global blocks to about 70% of capacity. (Globals that have grown entirely in collation order may be allocated at closer to 90%.) In general, allowing InterSystems IRIS to manage global block density automatically is sufficient. However, some nonsequential patterns of data deletion may reduce average global block density considerably.

> [!NOTE]
> To see the current density of the global blocks in a database on a global by global basis, you can run an integrity check (as described in [Verifying Structural Integrity](GCDI.md#GCDI_integrity_verify)) and examine the `Data Level` output for each global.

When you compact globals, you specify a desired global block density (90% by default) and the operation attempts to come as close to this as possible by consolidating data—for example, rearranging global data that is spread across three blocks into two. Typically (but not always), compacting globals yields a meaningful increase in available free space within a database. (If you specify a target density that is lower than the current global block density of the database, the size of the database does *not* increase.)

To compact the globals in a database, use the following procedure:

1. Open the Terminal and change to the `%SYS` namespace.
2. Enter `do ^DATABASE`, and select `7) Compact globals in a database` from the menu.
3. Specify the directory of the database on which you want to run the operation. You can specify multiple databases by entering `?` at the `Database directories to compact?` prompt and then entering a list of numbers.
4. Indicate that you want to compact all globals, or instead enter a list of individual globals to be compacted.
5. Specify the target average global block density, respond to the rest of the prompts, and confirm.

> [!NOTE]
> The compact globals operation is designed to run concurrently with normal database activity. The operation does consume some system resources, however, and may not complete if the system is under extremely high load. For these reasons, InterSystems recommends running this and other database reorganization operations (including [compacting](#GSA_compact_databases_freespace) a database and [defragmenting](#GSA_defrag_databases_freespace) globals) during off-peak hours, and running only one such operation on a system at a time.

  Global compaction can involve a temporary increase in the size of the database being compacted. If this causes the database to reach its configured maximum size (see [Local Databases](#GSA_config_database_local)), or if expansion is not possible because there is insufficient space available on the storage volume, the operation is canceled.

<a id="GSA_manage_processes"></a>

## 21 Controlling InterSystems IRIS Processes

An InterSystems IRIS system runs a number of processes. Application code as well as InterSystems IRIS system code executes within these processes. There are three categories of InterSystems IRIS processes:

- User processes, created when a user connects to InterSystems IRIS.
- Background processes, created when a user issues an ObjectScript **Job** command, or by the Management Portal or a utility (see [Using the Background Tasks Page](#GSA_manage_background)).
- InterSystems IRIS system processes.

In this page, the word *process* by itself refers to both user and background processes.

<a id="GSA_manage_processes_options"></a>

### 21.1 Available Options

You can manage and control processes using the Management Portal as follows:

<a id="GENSYM__15"></a>

**Table 21–1: Process Management Functions**

| Function | How to Access Function From The Portal |
| --- | --- |
| Display process information | Display the Processes page (System Operation > Processes). |
| Display process details | Display the Processes page, then click Details in the right hand column<br>of the selected process to display the Process Details page. |
| Suspend/resume a process | Display the Processes page, then click Details in the right hand column<br>of the selected process to display Process Details page. Then click Sus-<br>pend or Resume on the operations bar, as desired. |
| Terminate a process | Display the Processes page, then click Details in the right hand column<br>of the selected process to display the Process Details page. Then click<br>Terminate or Terminate with <RESJOB> Error on the operations bar, as<br>desired. |
| Display process variables | Display the Processes page, then click Details in the right hand column<br>of the selected process to display the Process Details page. Then click<br>the Variables tab to display the process variables. |
| Broadcast messages to terminals | Display the Processes page and click the Broadcast button to open the<br>Broadcast dialog. |

<a id="GSA_manage_processes_display"></a>

### 21.2 Display Process Information

<a id="GENSYM__16"></a>

To display all the active processes on the system and basic information about each, navigate to the **Processes** page (**System** **Operation** > **Processes**), which displays a table of the processes with statistics about each in columns.

The following table describes the process information available for display:

**Table 21–2: Process Column Information**

| Column Heading | Definition |
| --- | --- |
| Job # | Index of the Processes table. |
| Process ID | Operating system process identification number (PID).* |
| Total CPU Time in ms | Total amount of system and user CPU time, in milliseconds, that the process took to<br>execute. |
| User | Name of the user who owns the process. |
| Device | Current device the process is using. This can be:<br>• \|TCP\|IP address:Port number — For an outbound connection from the instance.<br>_ _<br>• \|TCP\|Port number — For the superserver.<br>_<br>• //./nul — The null device. This discards any output; if you attempt read from it,<br>there will be no data. |
| Namespace | Namespace in which the process is running. |
| Routine | Name of the routine that the process is currently executing. |
| Commands | Number of commands executed. |
| Globals | Number of global references, including updates, executed (database reads and writes)<br>since the process entered InterSystems IRIS. |
| State | Process state. See the State property of the %SYS.ProcessQuery class for an explanation<br>of each state. |
| Client Name | Name of the client system that connected to, or initiated the connection to, the process. |
| Client EXE | Name of the executable that called the process. |
| Client IP | IP Address of the system that initiated the process. |
| O/S Username | Username assigned to the process by the operating system. |
| Details | Button appears if you have authority to maintain this process. See Display Process<br>Details. |

* An asterisk (*) appears next to the process id if the user entered InterSystems IRIS in programmer mode. A plus or minus sign appears next to Callin processes:

- `+` Process is in InterSystems IRIS
- `–` Process is not in InterSystems IRIS

The Callin API is an InterSystems IRIS facility that lets you execute and evaluate ObjectScript commands and expressions from within C programs.

<a id="GSA_manage_processes_details"></a>

### 21.3 Display Process Details

The **Process Details** page displays detailed information about any process. To access this information from the Management Portal:

1. Display the **Processes** page (**System Operation** > **Processes**).
2. Click **Details** in the row of the appropriate process. (This option exists only on processes that you have authority to maintain.)

<a id="GSA_manage_proc_details_general_info_tbl"></a>

3. Optionally select the **SQL table & statement info** check box. This option adds SQL-related information to the display.

The page also includes information specific to the selected process, which is organized into a [General Information](#GSA_manage_proc_details_general_info_tbl) table, a [Client Application Details](#GSA_manage_proc_details_client_info_tbl) table, and a [Execution Details](#GSA_manage_proc_details_exec_details_info_tbl) table:

**Table 21–3: General Information**

| Field | Definition |
| --- | --- |
| Process ID | Process ID (PID) number of this process. |
| User Name | Name of the user currently logged in for this process. |
| Login Roles | Login roles for the process. |
| Escalated Roles | Additional roles granted to the process.These roles plus the Login Roles is the total<br>set of roles granted to the process. |
| OS User Name | Username assigned to the process by the operating system. |
| NameSpace | Namespace in which the process is executing. |
| Process Priority | Priority level of this process. |
| Global References | Number of global references made by this process. |
| Private Global References | Number of private global references made by this process. |
| Commands Executed | Number of commands executed by this process. |
| Memory Limit | Amount of memory (KB) allocated for use by this process. |
| Memory Peak | Peak amount of memory (KB) used by this process. |
| Memory Used | Amount of memory (KB) currently in use by this process. |
| Total CPU Time | Total amount of system and user CPU time, in milliseconds, that the process took<br>to execute. |
| Private Global Blocks | Number of private global data blocks used by this process. |
| Current Device | Name of the I/O device currently in use by this process. |
| Open Devices | List of devices currently opened by this process. |
| Lock | Lock information for this process. Click the link at top of the detail box for additional<br>details (mode, counts, and full reference). |

<a id="GSA_manage_proc_details_client_info_tbl"></a>

**Table 21–4: Client Application Details**

| Field | Definition |
| --- | --- |
| Client Name | Node name of the client that is connected, or initiated the connection, to this process<br>(if any). |
| EXE Name | Name of the executable client application client connected to this process (if any). |
| Client IP Address | IP address of the executable client application client connected to this process (if<br>any). |
| Info | User-defined information (if any). |

<a id="GSA_manage_proc_details_exec_details_info_tbl"></a>

**Table 21–5: Execution Details**

| Field | Definition |
| --- | --- |
| Process State | Current execution state of this process. |
| In Transaction | Indicates whether or not this process is currently within a transaction. |
| Last Global Reference | Last global referenced by this process. |
| Last SQL Table Reference | Last SQL table referenced by this process, if any. (Select the SQL table &<br>statement info check box in order to see this data.) |
| Routine | Name of the routine this process is currently executing. |
| Source Location | Last reported source location (routine name plus offset) of this process. |
| Source Line | Last reported line of source code executed by this process, if available. |

**Stopping a Process**

From this page you can also stop or resume a process. You can stop a process in one of the following ways:

- [Suspend a process](#GSA_manage_processes_stop_suspend) with the intention of resuming the process later.
- [Terminate a process](#GSA_manage_processes_stop_terminate), which entirely cancels the process.

<a id="GSA_manage_processes_stop_suspend"></a>

#### 21.3.1 Suspend or Resume a Process

You may want to suspend a process if you are not sure what it is doing and want to investigate, or if a more important process is trying to run and needs the CPU cycles. To access this option from the Management Portal:

1. Display the **Processes** page (**System Operation** > **Processes**).
2. Click **Details** in the row of the appropriate process. This option only exists on processes that you have authority to maintain.
3. Click **Suspend** on the options bar.

You may resume a suspended process at any time by clicking **Resume** from the same page.

<a id="GSA_manage_processes_stop_terminate"></a>

#### 21.3.2 Terminate a Process

You may want to terminate a process if it becomes unresponsive or is affecting other processes or users. To access this option from the Management Portal:

1. Display the **Processes** page (**System Operation** > **Processes**).
2. Click **Details** in the row of the appropriate process. (This option exists only on processes that you have authority to maintain. The portal displays the **Process Details** page for the process you selected.
3. Click **Terminate** on the options bar.

  Optionally, to log the status of the process when it terminates, select the **Terminate with RESJOB Error** check box.

> [!NOTE]
> This option is enabled by default.

4. Click **Yes** to confirm that you want to terminate the process. There is no way to resume a terminated process.

<a id="GSA_manage_processes_variables"></a>

#### 21.3.3 Display Process Variables

The **Process Variables** page displays all the variables used in the selected process giving the global name and the value of the global. To access this information from the Management Portal:

1. Display the **Processes** page (**System Operation** > **Processes**) page.
2. Click **Details** in the row of the appropriate process. (This option exists only on processes that you have authority to maintain.) The portal displays the **Process Details** page for the process you selected.
3. Click **Variables** on the options bar.

If you have selected the **SQL table & statement info** check box, this table includes a column via which you can directly view the cached squery, if any.

<a id="GSA_manage_processes_broadcast"></a>

### 21.4 Broadcast Messages to Terminals

You can broadcast messages to the terminals associated with a selected process or all processes; this utility is useful, for example, to ask people to sign off the system. However, you must use it carefully or you may cause messages to appear in the middle of reports that may be printing at the time.

The utility temporarily takes control of each terminal as it sends the message. Once the terminal receives the message, the previous process continues. The message appears on the terminal screen; it may disrupt the screen display, but it does not affect user input. The message does not appear in windows running ObjectScript utilities.

To broadcast a message to the terminals associated with a selected process, do the following in the Management Portal:

1. Display the **Processes** page (**System Operation** > **Processes**).
2. Click **Broadcast** (on the options bar) to open the **Broadcast** window.
3. Enter the message to broadcast in the text box.

  (The dialog box notifies you if there are no active processes that can accept a message; you do not see a message text box or list of processes. Click **Close**.)

4. Select the appropriate check boxes for the appropriate processes (PIDs) to receive the broadcast message. Use the **Select All** and **Clear All** buttons accordingly to help with the selection.
5. Click **Broadcast**.
6. After the completed message displays, click **Close**.

<a id="GSA_manage_services"></a>

## 22 Services

There are various pathways for connecting to an InterSystems IRIS® instance for users, applications, and even other InterSystems IRIS instances. These pathways are managed by InterSystems *services*, which serve as gatekeepers for connecting to InterSystems IRIS. Because InterSystems services are the primary means by which entities such as users and computers connect to InterSystems IRIS, their management is an essential part of security administration.

<a id="GSA_manage_services_avail"></a>

### 22.1 Available Services

The Services page (**System Administration** > **Security** > **Services**) provides a list of services that InterSystems IRIS provides.

There are two groups of services:

- Resource-based Services — These are services that provide user access to InterSystems IRIS. This kind of service needs the authentication and authorization infrastructure of InterSystems security, so it has an associated *resource* and uses the various available authentication mechanisms.
- Basic Services — These are services that provide connections between an InterSystems IRIS server and an InterSystems IRIS application. These do not have associated resources, so they provide little more than the *basic* security functionality of being turned on or off. Enabling or disabling them controls all forms of access.

The following lists the available services, what each controls, and what kind of service it is:

- `%Service_Bindings` — Native API, SQL or objects [resource-based]
- `%Service_CacheDirect` — A proprietary mechanism for connecting to other InterSystems products [resource-based]
- `%Service_CallIn` — The CallIn interface [resource-based]
- `%Service_ComPort` — COMM ports attached to a Windows system [resource-based]
- `%Service_Console` — The local Terminal from a Windows console (analogous to `%Service_Terminal` for macOS, UNIX®, and Linux) [resource-based]
- `%Service_DataCheck` — The DataCheck utility [basic]
- `%Service_DocDB` — Document database applications [resource-based]
- `%Service_ECP` — Enterprise Cache Protocol (ECP) [basic]
- `%Service_EscalateLogin` — Use of `$SYSTEM.Security.EscalateLogin` [resource-based]
- `%Service_Login` — Use of `$SYSTEM.Security.Login` [resource-based]
- `%Service_Mirror` — InterSystems IRIS database mirroring [basic]
- `%Service_Monitor` — SNMP and remote monitor commands [basic]
- `%Service_Shadow` — Access to this instance from shadow destinations (for use only with existing configurations) [basic]
- `%Service_Sharding` — Access to this instance as a shard server [basic]
- `%Service_Telnet` — Telnet sessions on a Windows server and remote Windows Terminal sessions [resource-based]
- `%Service_Terminal` — The Terminal from a macOS, UNIX®, and Linux console (analogous to

  `%Service_Console` for Windows) [resource-based]

- `%Service_WebGateway` — Web application pages [resource-based]
- `%Service_Weblink` — WebLink, which is available as a legacy service [basic]

The table of services includes a column for each [service property](#GSA_manage_services_props).

<a id="GSA_manage_services_individ"></a><a id="GSA_manage_services_notes_bindings"></a>

#### 22.1.1 Notes on Individual Services

**22.1.1.1 %Service_Bindings**

For the `%Service_Bindings` service, there are three categories of resources that manage access: Native API, objects, and SQL. The Native API category has four resources that control whether data is accessible to the user through the Native APIs once the user authenticates. These resources are `%Native_ClassExecution` (controls access to Class Execute Functions, for example: `ClassMethodValue()`), `%Native_Concurrency` (controls access to Concurrency Functions, for example: `Lock()`), `%Native_GlobalAccess` (controls access to Global Access Functions, for example: `Kill()`), `%Native_Transaction` (controls access to Transaction Functions, for example: `TCommit()`). The `%Developer` and `%Manager` roles include `%Native_ClassExecution` and `%Native_GlobalAccess` with the Use permission by default.

> [!NOTE]
> InterSystems IRIS prohibits access to routine execution through the Native API. If you need to use routines through the Native API, InterSystems recommends using class execution instead.

Additionally, InterSystems IRIS has the `%Service_Object` resource and the `%Service_SQL` resource. These resources control whether data is accessible to the user as objects or through SQL respectively. (If a user has table-level SQL privileges on data, then InterSystems IRIS automatically grants an authenticated user the `%Service_SQL:Use` privilege for the duration of the connection.)

**22.1.1.2 %Service_Console and %Service_Terminal**

These two services both provide console or terminal-style access to InterSystems IRIS. This functionality is analogous for both Windows and non-Windows systems; `%Service_Console` provides this functionality for Windows and `%Service_Terminal` provides this functionality for UNIX®, Linux, and Mac.

> [!CAUTION]
> Terminal or console access is one of the most sensitive aspects of InterSystems security. If an attacker gains access to InterSystems IRIS in one of these ways, it can be possible to read or destroy sensitive data.

**22.1.1.3 %Service_DataCheck**

This service regulates the use of the DataCheck utility, which provides a mechanism to compare the state of data on two systems. For more details, see [Data Consistency on Multiple Systems](GCDI.md#GCDI_datacheck), and, for security issues, particularly [Enabling the DataCheck Service](GCDI.md#GCDI_datacheck_configure_enable_service).

**22.1.1.4 %Service_ECP**

A resource does not govern the use of ECP. Rather, you either enable or disable the service (this makes ECP what is called a “basic service”). This means that all the instances in an ECP configuration, such as a distributed cache cluster, need to be within the secured InterSystems IRIS perimeter.

For details on how privileges work within an ECP-based configuration, see [Distributed Cache Cluster Security](GSCALE.md#GSCALE_ecp_deploy_security).

**22.1.1.5 %Service_EscalateLogin**

This service controls the ability to explicitly invoke the **EscalateLogin** method of the `%SYSTEM.Security` class as well as what authentication methods are allowed for verifying escalation. Calls to this method are of the form:

```objectscript
 Set Success = $SYSTEM.Security.EscalateLogin(rolename, password)
```

where *rolename* is the role the user wishes to escalate to and *password* is that user’s password. Both *rolename* and *password* are optional. See [Escalation Roles](#GSA_config_roles_escarole) for more information.

**22.1.1.6 %Service_Login**

This service controls the ability to explicitly invoke the **Login** method of the `%SYSTEM.Security` class. Calls to this method are of the form:

```objectscript
 Set Success = $SYSTEM.Security.Login(username, password)
```

where *username* is the user being logged in and *password* is that user’s password.

**22.1.1.7 %Service_Mirror**

This service regulates the use of InterSystems IRIS database mirroring. For more details about mirroring generally, see [Mirroring](GHA.md#GHA_mirror); for more details about security for mirroring (though the use of TLS), see [Configuring InterSystems IRIS to Use TLS with Mirroring](ROARS.md#ROARS_tls_mirroring).

**22.1.1.8 %Service_Sharding**

This service regulates the use of an InterSystems IRIS instance as a shard data server. For more details, see [Horizontally Scaling for Data Volume with Sharding](GSCALE.md#GSCALE_sharding).

**22.1.1.9 %Service_WebGateway**

This service manages connections that serve up web pages. Specifically, it manages connections between the web gateway processes running on the web server and the InterSystems IRIS server. You will not interact with this service directly within a web application; instead, the authentication mechanisms are configured within the relevant [web application definition](#GSA_manage_applications_edit_web).

Under the following circumstances, there is no access to the server via the web gateway:

1. There are authentication mechanisms enabled for the service
2. The web gateway has no valid authentication information for any of the enabled authentication mechanisms
3. Unauthenticated access is disabled for the service

Hence, if you disable unauthenticated access through this service (that is, the Unauthenticated authentication mechanism is disabled), you must ensure that the web gateway has the information it needs to authenticate to the InterSystems IRIS server. For example, for Instance Authentication (password) access, this is a valid username-password pair; for Kerberos access, this is a valid service principal name and key table location. To specify authentication information for the web gateway, use its management interface; for a standard installation, the URL for this is `http://localhost:52773/csp/bin/systems/module.cxw`, where localhost represents 127.0.0.1 for IPv4 and ::1 for IPv6.

`%Service_WebGateway` controls only the background authentication between the web gateway processes running on the web server and the InterSystems IRIS instance. As a result, authentication mechanisms for web applications are configured and managed within the relevant [web application definition](#GSA_manage_applications_edit_web), not by editing the [allowed authentication methods](#GSA_manage_services_props) of %Service_WebGateway itself.

Because `%Service_WebGateway` regulates the use of the Portal and its subapplications, disabling `%Service_WebGateway` does not disable any system applications, so that there can always be access to the Portal. For more information on system applications, see [Built-In Applications](#GSA_manage_applications_systemapps).

> [!IMPORTANT]
> If you inadvertently lock yourself out of the Portal, you can use emergency access emergency access mode to reach the Portal and correct the problem; this is described in [Emergency Access](ROARS.md#ROARS_gsecuring_secmgmt_emerg).

<a id="GSA_manage_services_props"></a>

### 22.2 Service Properties

Each service has a set of properties that control its behavior. These can include:

- **Service Name** — Specifies the identifier for the service.
- **Description** — Provides an optional description of the service.
- **Service Enabled** — Controls whether a service is on or off. When enabled, a service allows connections to InterSystems IRIS, subject to user authentication and authorization; when disabled, a service does not permit any connections to InterSystems IRIS.

  At system start up, each service has the same state (enabled or disabled) that it had when InterSystems IRIS was shut down. Note that enabling or disabling a service is not simply a security setting. It determines whether or not a certain capability is provided by InterSystems IRIS and may, for instance, determine whether certain daemon processes are started or memory structures are allocated.

- **Allowed Authentication Methods** — Specifies the available authentication mechanisms for connecting to the service, including either of the two-factor authentication mechanisms; if multiple mechanisms are selected, the user or client can attempt to connect using any of these. The mechanisms available depend on what is selected on the **Authentication/Web Session Options** page (**System Administration** > **Security** > **System Security** > **Authentication/Web Session** **Options**). If a service supports multiple authentication mechanisms, these are used according to the InterSystems IRIS rules of [cascading authentication](ROARS.md#ROARS_iam_cascauthe).

  If either two-factor authentication mechanism is enabled, it has a check box. If visible, these are:

  - **Two-factor Time-based One-time Password** — An InterSystems IRIS user’s mobile phone or an authentication device serves as a second authentication “factor”; InterSystems IRIS and the phone or device share a secret key. This key is used to generate a time-based one-time password (TOTP), which the user must enter at a prompt as part of the authentication process.
  - **Two-factor SMS** — An InterSystems IRIS user’s mobile phone serves as a second authentication “factor”; InterSystems IRIS sends a eight-digit security token to the phone, which the user must enter at a prompt as part of the authentication process.

For more details, see [Two-Factor Authentication](ROARS.md#ROARS_iam_twofactor).

> [!NOTE]
> If two-factor authentication is enabled for an instance, this check box appears on the **Edit Service** page for all its services. However, two-factor authentication is only available for `%Service_Bindings`, `%Service_Console`, and `%Service_Terminal` (and only when it is enabled for the instance).

- **Allowed Incoming Connections** — Specifies a list of IP addresses or machine names from which the service accepts connections; if a service has no associated addresses or machine names, then it accepts connections from any machine. This capability can be very useful with multitier configurations; for example, with the web gateway service, it can be used to limit the set of web servers that can connect to InterSystems IRIS. The Allowed Incoming Connections facility for distributed cache cluster data servers has additional features, as described in [Distributed Cache Cluster Security](GSCALE.md#GSCALE_ecp_deploy_security).

For a resource-based service, the service can be specified as public. Public services are available to all authenticated users, while non-public services are available only to those users with Use permission on the service’s resource. This value is displayed on the main Services page (**System Administration** > **Security** > **Services**) and is set on the **Edit Resource** page for the service’s resource. Possible values are:

- N/A — The service has no associated resource; this means that service can simply be turned on or off.
- NO — Access is available to any user holding a role that has the Use permission on the service’s resource. This is checked after authentication.
- YES — Access is available to any user.

> [!NOTE]
> A change to a service only takes effect after the service is restarted.

<a id="GSA_manage_services_andauthe"></a>

### 22.3 Services and Authentication

Basic services do not support authentication for InterSystems security. They are simply turned on and off. For those services, enabling the service ensures that it accepts all connections. For these services, the assumption is made that all instances or machines using the service are within a secure perimeter and can only be accessed by valid users. This includes `%Service_ECP`, `%Service_Monitor`, `%Service_Shadow`, and `%Service_Weblink`.

To enable an authentication mechanism for a resource-based service, you must first enable it for the InterSystems IRIS instance on the **Authentication/Web Session Options** page (**System Administration** > **Security** > **System Security** > **Authentication/Web Session Options**). Resource-based services support authentication mechanisms as listed in the table below. If a service has more than one authentication mechanism enabled, InterSystems IRIS supports [cascading authentication](ROARS.md#ROARS_iam_cascauthe).

<a id="GENSYM__17"></a>

***Table 22–1: Services with Authentication Mechanisms***

| Service Name | KRB<br>Cache | KRB<br>Login | Del | LDAP | OS | IA | Un |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| %Service Bindings<br>_ | N | Y | Y | Y | N | Y | Y | Y |
| %Service CallIn<br>_ | N | N | Y | Y | Y | N | Y | N |
| %Service ComPort<br>_ | N | N | Y | Y | N | Y | Y | N |
| %Service Console<br>_ | Y | Y | Y | Y | Y | Y | Y | N |
| %Service EscalateLogin<br>_ | N | Y | Y | Y | Y | Y | N | N |
| %Service Login<br>_ | N | N | Y | Y | Y | Y | Y | N |
| %Service Telnet<br>_ | N | Y | Y | Y | N | Y | Y | N |
| %Service Terminal<br>_ | Y | Y | Y | Y | Y | Y | Y | N |
| %Service WebGateway<br>_ | N | Y | Y | Y | N | Y | Y | Y |

Key:

- KRB Cache — Kerberos Cache
- KRB Login — Kerberos Login
- Del — Delegated authentication
- LDAP — LDAP authentication
- OS — Operating system–based authentication
- IA — Instance Authentication
- Un — Unauthenticated access
- OAuth — OAuth authentication

For each resource-based service, if there are multiple enabled authentication mechanisms, then InterSystems IRIS attempts to authenticate users going from the strongest enabled form of authentication to allowing unauthenticated access (if that is enabled). This is process is described in [Cascading Authentication](ROARS.md#ROARS_iam_cascauthe).

<a id="GSA_manage_services_andrsrcs"></a>

### 22.4 Services and Their Resources

For resource-based services, the properties of the service itself govern access to InterSystems IRIS; at the same time, the properties of the service’s resource govern access to and behavior of the service. For all resource-based services except `%Service_Bindings`, the service’s associated resource has the same name as the service itself; hence the `%Service_WebGateway` resource manages access for the `%Service_WebGateway` service. (The `%Service_SQL` and `%Service_Object` resources manage access for `%Service_Bindings`.)

A resource itself has only two related properties: whether or not it is public and, if it is public, what its public permissions are; for a service resource, the only relevant permission is Use. If it is public, then all users have Use permission on the service. For more information on resources, see [Resources](#GSA_using_resources).

Independent of privileges for other resources, service privileges provide little to the user.

<a id="GSA_manage_taskmgr"></a>

## 23 Using the Task Manager

To access the Task Manager, navigate to **System Operation** > **Task Manager**.

You can also interact with the Task Manager using the Terminal, as described in [Using ^TASKMGR](#GSA_manage_taskmgr_routine). See Tasks for other methods of managing tasks.

> [!NOTE]
> The Task Manager polls every 60 seconds to see if there are any Tasks to be run. When you click **Perform Action** **Now** to schedule a Task, there may be a delay of up to 60 seconds before the newly scheduled Task actually runs.

<a id="GSA_manage_taskmgr_schedule"></a>

### 23.1 New Task

The **New Task** option starts the **Task Scheduler Wizard**. This tool allows you to schedule a new task to run.

> [!NOTE]
> You can also use the **Task Scheduler Wizard** to edit an existing task by selecting the existing task from the [Task Schedule](#GSA_manage_taskmgr_viewschedule) page.

1. On the first page of the **Task Scheduler Wizard**, provide the following details about the new task:
  - **Task name**
  - **Description**
  - **Namespace to run task in** — Choose from the list of defined namespaces in which to run the task
  - **Task type** — Choose from among the listed tasks. For details about the available tasks, see [Task Types](#GSA_manage_taskmgr_schedule_new) below.

> [!NOTE]
> Depending on the task type selected, you may be presented with a form in which to specify additional information; for example, if you are scheduling an `IntegrityCheck`, the form prompts you for **Directory**, **Filename**, and **KeepDays** (number of days to keep the file).

2. **Task priority** — Choose from **Priority Normal**, **Priority Low**, or **Priority High**. For more information about priority, see [Priority](GSTU.md#GSTU_process_priority).
3. **Run task as this user** — Choose from the list of defined users. To choose a different user than the one you are logged in as, you must have the `%Admin_Secure:Use` privilege.

> [!NOTE]
> If the chosen user is disabled, the task is suspended until the user is enabled and the task is resumed manually. This does not apply to built-in system tasks, which run even when the chosen user is disabled.

  Each task consumes a license unit, with the license user ID based on the InterSystems IRIS® data platform username you select; see [License Login Special Considerations](#GSA_license_id_csp) for more information.

4. **Open output file when task is running** and **Output file** — If the task creates output, the log file is written to the directory specified.
5. **Suspend task on error?** — Specify whether the task will be rescheduled and continue to run after an error, or suspended. The default is **No**, to reschedule and run the task after an error.
6. **Reschedule task after system restart?** — Specify whether you want to reschedule the task when the system restarts (that is, if the system is down when the task is scheduled to run):
  - **No** specifies that the task should run when the system restarts.
  - **Yes** specifies that the task should be rescheduled for the next logical time after the system restarts.
7. **Send completion email notification to** — If you have configured email settings for the Task Manager (see [Configuring Task Manager Email Settings](#GSA_config_taskmgr)), enter a comma-separated list of email addresses to which a notification should be sent when the task ends successfully.
8. **Send error email notification to** — If you have configured email settings for the Task Manager, enter a comma-separated list of email addresses to which a notification should be sent when the task ends in error.
9. **How should task run for Mirror** — If this instance is a mirror member, specify the type of member the task can be run on:
  - primary failover member only
  - backup failover member and async members only (all except primary)
  - all mirror members (primary, backup, and asyncs)

> [!IMPORTANT]
> For a task to run on a mirror member, this option must be set for all tasks on the mirror member. Adding an instance to a mirror member does not automatically update this option in user-defined tasks. As such, you must either:

    - Define this setting when you create a task even if the instance is not a mirror, so it can run if the instance is added to a mirror.
    - Make sure you review all user-defined tasks when an instance is added to a mirror and set **How** **should task run for mirror**.

> [!NOTE]
> When the status of a failover member is in transition, for example when the backup is in the process of taking over as primary, the Task Manager does not run any tasks on that member until its status as primary or backup is established.

After you have filled in all the necessary fields, click **Next**.

10. On the second page of the **Task Scheduler Wizard**, specify when the new task should run. The options are:

- **Daily** — A daily interval (for example, every other day, or every third day).
- **Weekly** — A weekly interval on specific days of the week.
- **Monthly** — A monthly interval on a specific day of the month.

> [!NOTE]
> If the chosen date does not exist for a particular month, the closest existing date in that month is used.

- **Monthly (by day)** — A monthly interval on a specified day of the week (for example, first Monday, or third Wednesday).
- **After another task completes** — After a specified task runs.
- **On demand** — Only when manually executed.

  The **Daily**, **Weekly**, **Monthly**, and **Monthly (by day)** fields allow you to specify what time during the day the task should run:

- **Start Date** — The first day the scheduled task should run.
- **End Date** — The last day the scheduled task should run.
- **Task execution details**, which specify what happens when a task executes as follows:
  - **Run once at this time** — At the specified time, the task executes once.
  - **Run every ____** — During the specified time range, the task executes repeatedly at the specified interval.

> [!NOTE]
> By default, all new tasks expire if they miss their scheduled time for any reason. If you wish to change this behavior, see [Changing Task Expiration Behavior](#GSA_manage_taskmgr_routine_expire) below.

After you have filled in all the necessary fields, click **Finish** to schedule the task.

<a id="GSA_manage_taskmgr_schedule_new"></a>

### 23.2 Task Types

This section describes the predefined task types you can choose when creating or editing a task. Some tasks are only available from certain namespaces.

InterSystems IRIS includes a number of tasks that run by default. This table notes these defaults, which you may edit from the [Task Schedule](#GSA_manage_taskmgr_viewschedule) page.

> [!NOTE]
> You can define your own task types using the `%SYS.Task.Definition` API; for details, see the class documentation in the *InterSystems Class Reference*.

| Task Type | Corresponding Default Task | Description |
| --- | --- | --- |
| CheckLogging Check Logging activity — runs nightly; Checks that logging mechanisms<br>sends an alert after two days. (such as ^ISCSOAP) have not been<br>left running unintentionally. Creates<br>an alert after DaysForAlert days, and<br>shuts off logging after<br>DaysForShutoff days.<br>CumuIncrDBList None Runs a cumulative backup of<br>databases in the defined list.<br>DiagnosticReport Diagnostic Report — runs on demand. Collects and delivers diagnostic<br>reports to the WRC.<br>FullAllDatabases None Runs a full backup of all databases.<br>FullDBList None Runs a full backup of databases in<br>the defined list. |  |  |
| IncrementalDBList None Runs an incremental backup of<br>databases in the defined list.<br>IntegrityCheck Integrity Check — disabled by default. Runs an integrity check of databases<br>in the namespace. The Integrity<br>Check task only appears when the<br>%SYS namespace is selected.<br>InventoryScan Inventory Scan — runs on demand. Compiles an inventory scan of the<br>instance.<br>OAuthSync Mirror OAuth2 config sync task — runs Required for mirroring HSSYS when<br>every 5 minutes. OAuth is in use. Reads OAuth<br>configuration changes on the<br>primary mirror member, and applies<br>them to the backup/asynch member.<br>PurgeAudit Purge Audit Database — runs after the Purges the audit database after a<br>Switch Journal task. specified time following a journal<br>switch.<br>PurgeBackupLog Purge Backup Log — runs nightly. Purges backup log files older than<br>30 days, following a specified delay<br>after each database backup.<br>Note: InterSystems recommends<br>scheduling this task outside<br>the running time of any<br>backup task, as they cannot<br>be executed in parallel.<br>PurgeErrorsAndLogs Purge errors and log files — runs Purges error globals, messages.log<br>nightly. entries, and SQL diagnostic log<br>entries based on settings in the<br>iris.cpf file (see ErrorPurge and<br>MaxConsoleLogSize parameters in<br>the [Startup] section of the<br>Configuration Parameter File<br>Reference).<br>Note: When System Monitor is<br>running, it monitors and<br>limits the size of the mes-<br>sages log. |  |  |
| PurgeInteropUsageMetrics Purge Interoperability Usage Metrics — Consolidates daily interoperability<br>runs weekly. usage metrics data into monthly<br>aggregates, purging daily data that<br>is at least one month old and<br>monthly data that is at least one<br>month old that has already been<br>sent to InterSystems via the Feature<br>Tracker. By default 12 months of<br>active data and 24 months of<br>consolidated monthly data are<br>retained.<br>PurgeJournal Purge Journal — runs nightly. Purges journal files that meet the<br>purging criteria.<br>PurgeTaskHistory Purge Tasks — runs nightly. Purges Task Manager history files.<br>RunLegacyTask None Runs a legacy task (i.e. your own<br>programmatic task). The line you<br>enter in the text box (for example,<br>do ^MyCode) must be executable<br>in the Terminal.<br>Note: Do not use the local vari-<br>able Status in<br>RunLegacyTask code.<br>InterSystems IRIS uses this<br>variable, and if it is modified<br>by RunLegacyTask code,<br>the task is likely to end with<br>an error status.<br>A legacy task that fails to<br>complete due to an error is<br>marked Suspended due to<br>error and is not scheduled<br>to run until the error is cor-<br>rected and you resume the<br>task.<br>SecurityScan Security Scan — runs nightly. Disables expired user accounts and<br>expires user passwords and web<br>session tokens.<br>SwitchJournal Switch Journal — runs nightly. Switches to a new journal file. |  |  |

<a id="GSA_manage_taskmgr_ondemand"></a>

### 23.3 On-demand Task

The **On-demand Task** page (**System Operation** > **Task Manager** > **On-demand Task**) lists the tasks you have scheduled as *on-demand*. The list includes the task name, a description, and an option to **Run** the task from this page. You can sort the information in the table by clicking any column heading. When you click **Run**, the **Run Task Wizard** page displays the task name and ID, and the date and time the task will run; click **Perform Action Now** to confirm the information and schedule the task.

<a id="GSA_manage_taskmgr_viewupcoming"></a>

### 23.4 Upcoming Tasks

The **Upcoming Tasks** page (**System Operation** > **Task Manager** > **Upcoming Tasks**) lists the tasks scheduled to run within a certain interval. To select an interval, click an option in the **Scheduled to run:** search pane to the left of the task list. If you select the **To a date** option, you can either enter a date in `yyyy-mm-dd` format or click the calendar icon to select a date from the calendar.

You can sort the information in the task list by clicking any column heading. You can **Suspend** or **Resume** the scheduling of each task by clicking the appropriate option:

- **Suspend** — Lets you suspend the task; a **Do you want to reschedule task when task is supposed to run?** drop-down list lets you specify:
  - `No.` Upon resuming the task, the Task Manager attempts to run missed instances of the task before returning to the normal schedule.
  - `Yes.` Upon resuming the task, the Task Manager returns to the normal schedule without attempting to run missed instances.
- **Resume** — Lets you resume a suspended task.

<a id="GSA_manage_taskmgr_viewschedule"></a>

### 23.5 Task Schedule

The **Task Schedule** page (**System Operation** > **Task Manager** > **Task Schedule**) lists all scheduled tasks. You can sort the information in the table by clicking any column heading. You can view **Details** or **History**, as well as **Run**, a scheduled task by clicking the appropriate option:

- **Task Name** — Lets you view [details](#GSA_manage_taskmgr_viewscheduletaskdetails) about the task and perform operations on it.
- **History** — Displays the task’s [history](#GSA_manage_taskmgr_viewscheduletaskhistory).
- **Run** — Lets you run the task. A **Run Task** wizard displays the task name and ID, and the date and time the task will run; click **Perform Action Now** to confirm the information and schedule the task.

> [!NOTE]
> Some scheduled tasks are system tasks that are present by default. These tasks support system operations and may appear on the Task Schedule page even if they were not created manually.

  For example, the **Enable Async Subtask Polling** scheduled task supports asynchronous upgrade processing by periodically checking the `HS.HC.SubTaskMgr.JobRecord` table for queued, non-critical subtasks. Entries are added to this table automatically during upgrade processing. When queued records are present, the task starts polling so that eligible subtasks can be processed. If there are no queued records in the table, the task performs no upgrade work. The presence of this scheduled task is expected, and it should generally remain enabled.

<a id="GSA_manage_taskmgr_viewscheduletaskdetails"></a>

#### 23.5.1 Task Details

To display detailed information about a scheduled task and perform one of several operations on it, click the task’s name in the **Task Name** column. The **Task Details** page displays information and execution details about the selected task. You can perform one of the following operations on the task by clicking the appropriate button:

- **Edit** — Change the task definition and schedule using the [**Task Scheduler Wizard**](#GSA_manage_taskmgr_schedule).
- **History** — View the task’s [history](#GSA_manage_taskmgr_viewscheduletaskhistory).
- **Resume**/**Suspend** — Suspend a task/resume a suspended task, as on the [Upcoming Tasks](#GSA_manage_taskmgr_viewupcoming) page.
- **Delete** — Delete the task permanently.

> [!NOTE]
> You cannot delete a system task.

- **Export** — Export a task to a file that can later be [imported](#GSA_manage_taskmgr_import), including by another InterSystems IRIS instance.
- **Run** — Schedule the task. When you click **Run**, the **Run Task Wizard** page displays the task name and ID, and the date and time the task will run; click **Perform Action Now** to confirm the information and schedule the task.

> [!NOTE]
> Some of the actions described are unavailable while a task is running.

<a id="GSA_manage_taskmgr_viewscheduletaskhistory"></a>

#### 23.5.2 Scheduled Task History

To display history information about an individual scheduled task, click the **History** link in the row of the item. The **Task** **History** page displays detailed history for the selected task. The **Result** column indicates the outcome the last time the task was run, showing either **Success** or an error message. You can sort the information in the table by clicking any column heading.

The **Details** link at the top of the page displays the **Task Details** page for the selected task.

<a id="GSA_manage_taskmgr_viewschedule_history"></a>

### 23.6 Task History

The **Task History** page (**System Operation** > **Task Manager** > **Task History**) lists the history of all tasks executed by the Task Manager.

You can sort the information in the table by clicking any column heading. To filter out system tasks, select the **Show only** **user-defined task types** check box at the top of the table.

<a id="GSA_manage_taskmgr_import"></a>

### 23.7 Import Tasks

The **Import Tasks** page (**System Operation** > **Task Manager** > **Import Tasks**) lets you import and run a task by browsing to a previously-exported task file, then clicking **Perform Action Now**. For information about exporting tasks to a file, see [Task Details](#GSA_manage_taskmgr_viewscheduletaskdetails) in this section.

> [!NOTE]
> Tasks can only be imported from, or exported to, instances running the same version of InterSystems IRIS.

<a id="GSA_manage_taskmgr_routine"></a>

### 23.8 Using ^TASKMGR

The `^TASKMGR` routine allows you to configure the Task Manager using the Terminal. Except when noted otherwise, `^TASKMGR` and the Management Portal contain the same options for configuring tasks; the one you use is a matter of preference.

To use `^TASKMGR`:

1. Open the Terminal.
2. Enter `set $namespace = "%SYS"` to change to the %SYS namespace.
3. Enter `do ^TASKMGR`.

For more details about how to schedule or edit a task programmatically, see the `%SYS.Task` class documentation in the *InterSystems Class Reference*.

<a id="GSA_manage_taskmgr_routine_expire"></a>

#### 23.8.1 Changing Task Expiration Behavior

By default, all tasks are configured to expire if they miss their scheduled time. This could happen for a number of reasons; for example, when InterSystems IRIS is down during the scheduled time, or if the previous run of the task extends beyond the next scheduled time. When a task expires, it does not run until the next scheduled time.

The `^TASKMGR` routine (but not the Management Portal) contains the option to change this behavior, such that a scheduled run is never skipped. To do so:

1. Open the Terminal.
2. Enter `set $namespace = "%SYS"` to change to the %SYS namespace.
3. Enter `do ^TASKMGR`.
4. Select option `2.`
5. Enter the task number you want to edit.
6. Press Enter to save the defaults of each option until you reach `Task Expires?`
7. Enter `No`.

Alternatively, you can specify a grace period, such that the task does not expire immediately after it is missed. Instead, the Task Manager runs the missed task as soon as it is able. To adjust this grace period of when a specific task expires:

1. Open the Terminal.
2. Enter `set $namespace = "%SYS"` to change to the %SYS namespace.
3. Enter `do ^TASKMGR`.
4. Select option `2.`
5. Enter the task number you want to edit.
6. Press Enter to save the defaults of each option until you reach `Task Expires?`
7. Enter `Yes`.
8. At the `Expires in how many days?` prompt, enter the number of days before the task should expire.
9. At the `Expires in how many hours?` prompt, enter the number of hours before the task should expire.

10. At the `Expires in how many minutes?` prompt, enter the number of minutes before the task should expire.

<a id="GSA_manage_taskmgr_custom"></a>

### 23.9 Custom Tasks

To define custom tasks, define a subclass of `%SYS.Task.Definition`. In this subclass, implement the `OnTask()` method which should perform the required work and return a `%Status` value.

You can require a specific privilege to execute this task. To do so, specify the *RESOURCE* class parameter in this class. Specify the value in the form *resource:permission*. For example:

```objectscript
Parameter RESOURCE As String = "%Admin_Manage:USE";
```

For additional information, see the class reference.

After you compile this class, it is available to be added to the Task Manager schedule as described on this page. It is listed there as a User task (as opposed to a System task).

<a id="GSA_manage_background"></a>

## 24 Using the Background Tasks Page

A background task is an asynchronous job process that runs in the background, independently of the process that created it. A background task is created when a user issues an ObjectScript [JOB command](RCOS.md#RCOS_cjob), or by the Management Portal or a utility to execute a job without requiring the user to wait for completion. For example, when you use the Portal to truncate a database, as described in [Truncating a Database](#GSA_remove_databases_freespace), a background task is started.

The **Background Tasks** page (**System Operation** > **Background Tasks**) lists past and active background tasks. You can purge the log of past background tasks at any time.

When a background task is active, the process can also be seen on the **Processes** page (**System Operation** > **Processes**), as described in [Controlling InterSystems IRIS Processes](#GSA_manage_processes).

<a id="GSA_license"></a>

## 25 Managing InterSystems IRIS Licensing

This topic contains an overview of the InterSystems IRIS® data platform license system and describes how to manage and monitor licenses.

> [!IMPORTANT]
> *InterSystems Terms and Conditions* govern how you may use the licensed InterSystems IRIS software. Occasionally, the implementation may be more lenient. Verify that any license-related code you write conforms to these terms and conditions.

If you use license servers, there are important [network considerations](#GSA_license_network) to take into account.

<a id="GSA_license_server_all"></a>

### 25.1 Introduction to License Management

Each InterSystems IRIS instance maintains an independent local view of its license capacity and current use, and each instance requires access to a license key (except evaluation installations). To manage these licenses, there are several possibilities, depending on the number of instances you have:

- You can install and activate a local license key file on each instance.
- You can configure a *license server* to manage key files stored in a central location, which it can then distribute to other instances. In this case, each instance must be configured with the `LicenseID` of the key file, so that it can retrieve a copy of the key at startup.

  The license server coordinates the views of license use maintained locally in every instance. The license server is not an InterSystems IRIS process; it is unaffected if an InterSystems IRIS instance shuts down. One license server can handle multiple instances. Therefore, you need at most one per host regardless of how many InterSystems IRIS instances run on a host. However, each InterSystems IRIS instance must have a local copy of the authorizing license key file installed. Also, because a license server is started by a running instance, it should be configured to run on systems where you expect an InterSystems IRIS instance to be running consistently.

  License servers can run on any computer where you run an InterSystems IRIS instance. A monitor process (the *license* *monitor*) sends update messages to the license server, which coordinates license allocation when more than one instance shares a license.

- You can configure more than one license server (typically on different hosts) to provide redundancy. The license software selects one of the license servers to be the active server. The other servers are available to take over should the active server fail. When configuring license server, decide which machines to use to host the license server. You can configure it to run on as many hosts as you want, but more than three is excessive.

Multiserver licenses can be shared among cooperating instances, either on the same machine or on different machines. Sharing is permitted only with multiserver keys. To use your multiserver licenses, you must configure one or more InterSystems IRIS license servers to allocate the InterSystems IRIS license units authorized by the key. All instances sharing a key must be configured to use the same license server or set of license servers.

Multiple instances with different license keys and running on different platforms *can* use the same license server to coordinate licensing *as long as* each instance has its own copy of the proper `iris.key` file *and* all instances authorized by the same key use the same license servers. However license units are not summed across license keys. InterSystems IRIS instances using different license keys do not share license units, and users logged in to two instances using different license keys consume a separate license unit from each key.

<a id="GSA_license_network"></a>

### 25.2 License Servers and Network Considerations

If you use license servers, bear in mind the following points:

- Each license monitor queries a license server via a TCP port (using `%SYSTEM.License`). Thus it is necessary to make sure that TCP traffic to the license server is permitted.

> [!IMPORTANT]
> If a remote license server is protected by a firewall, the license server port must be open for UDP traffic.

- As part of the built-in redundancy for the license server, the License Monitor on an IRIS Instance checks periodically to make sure it’s connected to the active license server. If it finds an IP address different than the one it’s currently connected to, it assumes the license server has changed and enters a restart mode which resends all current license usage, resulting in warning messages. To avoid this problem, make sure to specify the location of the license server as a stable, consistent IP address.

<a id="GSA_license_config"></a>

### 25.3 Configuring a License Server

You can add or delete license servers from the **License Servers** page (**System Administration** > **Licensing** > **License Servers**) in the Management Portal. The page displays a list of license servers configured for this instance. When there are multiple license servers configured for this instance, the row of the active license server is shaded.

> [!NOTE]
> You can also determine which license server is active using the `$System.License.ShowServer()` method.

Click on the name of a listed license server to update its information, or click **Delete** to remove it. To add a new license server:

1. Click **Create License Server** to configure a license server. The **Create New License Server** box appears on the right edge of the screen.
2. Enter a name for the license server in the **Name** box. The license server name identifies the license server in the configuration and must be unique to a configuration.
3. Enter the IP address to host the license server in the **Hostname/IP Address** box. You can enter the IP address in dotted decimal format (`192.29.233.19`) or in alphabetic format (*mycomputer.myorg.com*). If IPv6 is enabled, you can enter a colon separated format IPv6 address (`2001:fecd:ba23:cd1f:dcb1:1010:9234:4085`).
4. Enter the port number used by the license server in the **Port** box. The license server port number must be a number between `1024` and `65535`; InterSystems IRIS uses a default port number of `4002`. Redundant license servers running on different hosts do not need to use unique port numbers, but must use port numbers that are not already in use at that IP address.
5. (Optional) Enter the central directory where license keys are stored in the **KeyDirectory** box. For more information, see [Loading Keys to the License Server](#GSA_license_license_server).
6. Click **Save** to create the license server.

After adding or deleting a license server, you must restart the InterSystems IRIS instance.

> [!NOTE]
> If separate instances all configure the same license server address and port, they all use the same license server; when this is the case, you should delete the default **LOCAL** license server (127.0.0.1) on each instance. If the same key is loaded on each instance, they share the key; if different keys are loaded on each instance, the license server serves each set of instances using each key separately.

<a id="GSA_license_license_server"></a>

### 25.4 Loading Keys to a License Server

In addition to managing the capacity of shared licenses, the license server may also distribute keys stored in a central directory to InterSystems IRIS instances.

A KeyDirectory property is defined as part of `Config.LicenseServers`. If this is filled in, the instance which starts the license server reads any valid `*.key` files found there at startup and sends them to the license server. Each key file must have a unique `LicenseID` property. The instance logs a count of files successfully loaded and any errors. You may manually reload key files from the directory to update any licenses by calling **ReloadKeys^%SYS.LICENSE** from the %SYS namespace.

> [!NOTE]
> Loading a new key with the same `LicenseID` as an existing key in the license server key tables marks the existing key as replaced. Requests from instances for that `LicenseID` receive the most recently loaded key. You can use the existing `$System.License.DumpKeys()` method to view the current state of keys in the license server.

<a id="GSA_license_update_key"></a>

### 25.5 Activating a License Key

InterSystems IRIS uses license keys to ensure proper operation of its registered sites, to define capacity available and to control access to InterSystems IRIS features. (License keys are not required for evaluation installations.) A license key is provided in the form of a license key file, typically named `iris.key`.

After installing InterSystems IRIS, use the following procedure to activate your license key. You can always use the same procedure to activate a new license key (that is, upgrade the key) for any installed instance. You can activate a license key placed in any location accessible to the Management Portal; as part of activation, the license key is copied to the instance’s *install-dir*`/mgr` directory as `iris.key,` if it is not named that already.

> [!NOTE]
> On Windows, you can also select a license key during installation (see [Installing InterSystems IRIS on Microsoft Windows](GIWIN.md#GIWIN_dev_review)). When you do this, the license is automatically activated and the license key is copied to the instance’s *install-dir*`/mgr` directory as `iris.key`; the activation procedure described here is not required.

This section also discusses [license troubleshooting](#GSA_license_update_key_troubleshoot) and [upgrading a license from the operating system command line](#GSA_license_update_key_commandline) when all license units are in use.

To activate a license key, use the following procedure:

1. Navigate to the **License Key** page (**System Administration** > **Licensing** > **License Key**). Information about the current active license key is displayed. If no license has yet been activated, this is indicated, for example by the notation **Customer** **Name: License missing or unreadable**. This page includes a **Print** button to let you easily print the displayed information.
2. Click **Activate License Key** and browse for the license key file you want to activate. When you select a file, information about it is displayed so you can verify that you have the right license key before activating it; for example, that it provides the desired capacity, and has the right expiration date. If the key is not valid, this is indicated in an error message. If a license is currently active, information about the current and selected licenses is displayed side by side. If a restart of the instance after activation is required for the license key to take effect, this is noted and the reason for it is provided. This dialog includes a **Print** button to let you easily print information about both the current active license and the new license key you have selected.
3. Click **Activate** to activate the new license key; it is copied to the instance’s *install-dir*`/mgr` directory as `iris.key`, overwriting the previous license key (if any). A confirmation dialog reminds you to restart the instance if required, and warns you if the new license enables fewer features than the current license.

Instances can be configured to request a license key from the license server by using the `LicenseID` property of `Config.Startup`. At instance startup, if there is no `iris.key` file present and the `LicenseID` has been defined, then the instance requests and activates the license key from the license server.

> [!NOTE]
> The same `LicenseID` must be in the license key file, as well as defined on the instance that needs to download a license

If InterSystems IRIS starts (or is running) without an active license key it will automatically retry license activation every 5 minutes under the following conditions. If `LicenseID` is defined, InterSystems IRIS will automatically contact the License Server every 5 minutes to retry license activation. If `LicenseID` is not defined or InterSystems IRIS fails to activate the license key after contacting the License Server, it will automatically try to activate the local `iris.key` file every 5 minutes if it exists; the local `iris.key` file must exist in the instance’s *install-dir*`/mgr` for this automatic license activation process. In either case, InterSystems IRIS will continue retrying license activation via the above methods until a license key is successfully activated.

In general there is no need to restart the instance, but there are constraints when upgrading a license key. Automatic activation of the new key does not occur if you change license types from Power Unit to any other type; this should be a rare event.

Another constraint is the amount of memory the license upgrade consumes from the shared memory heap (*gmheap*) space. If *gmheap* space is not available, the number of license table entries cannot be expanded. If insufficient *gmheap* space is available for a license upgrade, a message is written to the messages log. You can increase the size of the [gmheap](RACS.md#RACS_gmheap) setting from the **Advanced Memory Settings** page (**System Administration** > **Configuration** > **Advanced Memory Settings**).

If the new license key consumes at least 1000 64 KB pages more *gmheap* space than the existing key, the InterSystems IRIS instance must be restarted to fully activate the new license key. This situation is rarely encountered, since each page represents at least 227 licenses.

<a id="GSA_license_upgrade"></a>

### 25.6 Updating a License Key

To update a license key, replace the key file in the KeyDirectory and run **ReloadKeys^%SYS.LICENSE**. The License Monitor on each instance (`^LMFMON`) checks every 30 minutes to see if there is a different key for the configured `LicenseID`, and if so, tries to perform an upgrade.

> [!NOTE]
> While most upgrades succeed on a live instance, some conditions could require an instance be restarted. The License Monitor logs an error in this case, and does not try to upgrade the key again until the next day (to avoid logging repeated errors). An instance restart loads the new key at startup.

<a id="GSA_license_update_key_troubleshoot"></a>

### 25.7 License Troubleshooting

If only one user can log in after entering your license and restarting InterSystems IRIS, use the Management Portal to investigate. The **License Usage** page (**System Operation** > **License Usage**) shows how many processes are running when you select **Usage by Process**. You can also use the Portal to display license information from the **License Key** page (**System** **Administration** > **Licensing** > **License Key**), as described in [Activating a License Key](#GSA_license_update_key). If the key is not valid, the **CustomerName** field contains an explanation.

You can also check the license error messages in the messages log and System Monitor log, which can be viewed in the Portal on the **Messages Log** page (**System Operation** > **System Logs** > **Messages Log**) and **System Monitor Log** page (**System** **Operation** > **System Logs** > **System Monitor Log**), respectively (see [Monitoring Log Files](GCM.md#GCM_dashboard_logs)). System Monitor writes license expiration warnings and alerts to these logs, while Health Monitor writes license acquisition alerts and warnings. When the license limit is exceeded, alerts are written to the messages log by the licensing module. In Application Monitor, you can configure license metric-based alerts to send email notifications or call notification methods. See [Using System Monitor](GCM.md#GCM_healthmon) for more information.

When your license is nearing its expiration date, you will get warnings in the messages log. Your license is valid until the end of the day it expires on. For example, if your license has an expiration date of November 30, 2022, it will be valid until the end of November 30, 2022, but it will no longer work on December 1, 2022.

`$System.License.Help` displays a list of methods you can use to troubleshoot license problems:

```objectscript
 Do $System.License.Help()
```

This document describes many of these methods.

<a id="GSA_license_update_key_troubleshoot_admin"></a>

#### 25.7.1 Administrator Terminal Session

Several problem can prevent you from obtaining a Terminal session. This can happen when InterSystems IRIS fails to start properly and enters *single user mode*, or simply when there are no licenses available. In these cases you may need to create an administrator terminal session, which uses a special license to allow you to resolve the problem.

The command to open an administrator session differs for [Windows](#GSA_license_update_key_troubleshoot_admin_windows) and for [UNIX®, Linux, and macOS](#GSA_license_update_key_troubleshoot_admin_unix).

<a id="GSA_license_update_key_troubleshoot_admin_windows"></a>

**25.7.1.1 Administrator Session on Windows**

Using the command prompt, navigate to *install-dir*`\bin`. Then, execute the following command as an administrator:

```
irisdb -s<install-dir>\mgr -B
```

This runs the InterSystems IRIS executable from the InterSystems IRIS installation bin directory (*install-dir*`\bin`), indicates the pathname of *install-dir*`\mgr` (using the `-s` argument), and inhibits all logins except one emergency login ( using the `-B` argument).

As an example, with an instance named *MyIRIS* located in the default directory, the command would look like:

`c:\InterSystems\MyIRIS\bin>irisdb -sc:\InterSystems\MyIRIS\mgr -B`

<a id="GSA_license_update_key_troubleshoot_admin_unix"></a>

**®, Linux, and macOS**

**25.7.1.2 Administrator Session on UNIX**

Using the command prompt, navigate to the *install-dir*`/bin` directory. Then, execute the following command:

```
iris terminal <instance-name> -B
```

As an example, with an instance named *MyIRIS* installed in the default directory, the command would look like:

`User:/InterSystems/MyIRIS/bin$ iris terminal MyIRIS -B`

<a id="GSA_license_update_key_commandline"></a>

### 25.8 Upgrading a License from the Operating System Command Line

The `%SYSTEM.License.Upgrade()` method activates a new license key that has been copied to the *installdir*`\mgr` directory. If all license units are consumed by users, preventing you from opening a Terminal window, you can run this method from the command line to activate a new license key with a greater capacity, as follows:

```objectscript
iris terminal <instancename> -U %SYS '##Class(%SYSTEM.License).Upgrade()'
```

For more information on the **iris** command, see [Connecting to an InterSystems IRIS Instance](#GSA_using_instance_connect).

<a id="GSA_license_capacity"></a>

### 25.9 Determining License Capacity and Usage

How does one know how many licenses have been used, and by whom? The `%SYSTEM.License` class provides an interface to the InterSystems IRIS license application programming interface (API) and presents a number of methods and related queries that you can use to query license capacity and current use.

You can run a number of licensing queries using the RunQuery method of the `%Library.%ResultSet` class. For example:

```objectscript
 do ##class(%ResultSet).RunQuery("%SYSTEM.License","Summary")
```

You can view the output of these queries from the **License Usage** page of the Management Portal (**System Operation** > **License Usage**), as detailed in the following table:

| Link on License Usage Page | License Query |
| --- | --- |
| Summary | Summary() — returns license usage summary, as displayed by<br>$System.License.ShowSummary. |
| Usage by Process | ProcessList() — returns license use by the operating system<br>process identifier (PID), as displayed by<br>$System.License.DumpLocalPID. |
| Usage by User | UserList() — returns license use by User ID. |
| Distributed License Usage | AllKeyConnectionList() — returns current distributed license<br>usage sorted by users. (This is disabled when no license server<br>is connected.) |

You can also use the following class methods from the `%SYSTEM.License` class to display information, or dump the license database to a file:

`$System.License.CKEY` displays the key. This subroutine is called by the `^CKEY` program which is retained for compatibility:

```objectscript
 Do $System.License.CKEY()
```

`$System.License.ShowCounts` summarizes license use tracked in shared memory on the local system:

```objectscript
 Do $System.License.ShowCounts()
```

`$System.License.ShowServer` displays the active license server address and port:

```objectscript
 Do $System.License.ShowServer()
```

If you have developed REST based applications, your licenses will be consumed with use. To prevent this from happening, configure the number of Web Gateway connections that can be made. From the Management Portal in the Web Gateway Management section:

1. Navigate to **Server Access**.
2. Select **State-less Parameters**.
3. Set the **Maximum** to a number 2 or 3 less than the license to allow for server-side logins.

> [!NOTE]
> Depending on the server side needs of the application you will need to adjust this.

By doing this when all the available connections are busy, new requests will queue up rather than being rejected. You will not see a rejection due to license counts being exceeded. As volume grows, the response time for the client slows down. That would be the indication that you need to buy more licenses.

The next sections describe several other methods that show license information:

- [Methods to Show Local License Information](#GSA_license_capacity_local)
- [Methods to Show License Server Information](#GSA_license_capacity_server)

<a id="GSA_license_capacity_local"></a>

### 25.10 Methods to Show Local License Information

The subroutines listed below dump the contents of license tables contained locally in instance shared memory. In general, they identify the client:

`$System.License.DumpLocalAll` dumps all local license table entries to the `all.dmp` file in the current directory:

```objectscript
 Do $System.License.DumpLocalAll()
```

An example of the contents of the `all.dmp` file:

```
License Capacity = 5, Current use = 2, Units Remaining = 3
   0)  User ID = 127.0.0.1, Connections = 2, CSP Count = 0, Time active = 90
   1)  User ID = 192.9.202.81, Connections = 1, CSP Count = 0, Time active = 49
   2)  free
   3)  free
   4)  free
```

`$System.License.DumpLocalInUse` dumps all local license table entries in use to the `inuse.dmp` file in the current directory:

```objectscript
 Do $System.License.DumpLocalInUse()
```

An example of the contents of the `inuse.dmp` file:

```
License Capacity = 5, Current use = 2, Units Remaining = 3
```

`$System.License.DumpLocalPID` dumps local license table use by process ID to the `piduse.dmp` file in the current directory:

```objectscript
 Do $System.License.DumpLocalPID()
```

An example of the contents of the `piduse.dmp` file:

```
PID     Process LID     Type    Con     MaxCon  CSPCon  LU      Active  Grace
```

```
592     System                  0       0       0       0       0       0
2816    System                  0       0       0       0       0       0
688     System                  0       0       0       0       0       0
```

<a id="GSA_license_capacity_server"></a>

### 25.11 Methods to Show License Server Information

The following subroutines dump the contents of license tables maintained by the license server. The output files are in the indicated directory on the host where the active license server is running.

`$System.License.ShowSummary` displays a summary of license information at the license server. The `Distributed` `license use` section presents a collective view of license use for all InterSystems IRIS instances currently supported by the license server. The `Local license use` section presents a view of license use for the single InterSystems IRIS instance in which the program is run:

```objectscript
 Do $System.License.ShowSummary()
```

`$System.License.DumpServer` dumps the license server database information relating to the server from which you run this routine to the file `dumpserver.txt` on the host running the license server:

```objectscript
 Do $System.License.DumpServer()
```

`$System.License.DumpServers` dumps the license server database information for all known servers to the file `dumpservers.txt` on the host running the license server:

```objectscript
 Do $System.License.DumpServers()
```

`$System.License.DumpKey` dumps the key used by this instance and instances that share it to the file `dumpkey.txt` on the host running the license server:

```objectscript
 Do $System.License.DumpKey()
```

`$System.License.DumpKeys` dumps all keys, showing the instances and clients using them to the file `dumpkeys.txt` on the host running the license server:

```objectscript
 Do $System.License.DumpKeys()
```

> [!NOTE]
> Be aware that the information displayed by the local license methods is more up-to-date than the information shown by the license server methods; the license server is only updated periodically, while the local data is real time.

It is possible to exceed the license limit temporarily because login is controlled locally, but the license server enforces the limit. Each instance permits or denies logins based on its local license table which is maintained in instance shared memory. Each instance sends periodic updates to the license server describing changes to the local license tables. If the combined license use of all instances exceeds the limit, the license server sends a negative acknowledgment to update messages from each instance.

This negative acknowledgment causes each instance to refuse new logins because no additional license units are available. A login is considered new when the license user ID of the InterSystems IRIS process attempting to start does not match the license user ID of any current process. This state persists until the combined use by all instances falls below the authorized limit, at which point the license server begins sending positive acknowledgments in response to instance updates. The individual instances then allow new logins.

<a id="GSA_license_id"></a>

### 25.12 Identifying Users

The InterSystems IRIS licensing system attempts to identify distinct users and to allocate one license unit per user. A user is identified by a license user ID, which can be an IP address, a username, a web session ID, or some other identifier depending on how the user connects.

Multiple processes started by or for a single user share a license unit up to the maximum number of processes per user. If the number of processes exceeds this maximum, a transition occurs and InterSystems IRIS begins allocating one license unit per process for that user ID. The system assumes that if the number of processes associated with a user ID exceeds the maximum, multiple users are accessing InterSystems IRIS through an intermediary (for example, a firewall system), so additional license units are required. (Processes started by the **Job** command are counted under the user ID invoking the command.)

Even if the number of processes under the user ID drops back under the maximum, InterSystems IRIS continues to allocate one license unit per process for that user ID. Only when all connections by the user ID are closed and there are no more processes under the user ID does license allocation reset to one unit for that user ID.

Applications that identify their users by name eliminate problems associated with using a default user ID based on client IP address, web session ID, or other connection-derived user ID.

For example, when firewall or terminal server software is used, InterSystems IRIS cannot differentiate among connecting users, so it falls back on the maximum-connection transition rule. Using mixed connections from the same client also makes it impossible to count users appropriately using automatic ID creation.

When the username serves as the license identifier, these problems disappear. The importance of accurate user identification is expected to grow as organizations implement new access and audit requirements. Using the user identity to control license compliance is a natural corollary to this trend.

This section covers the following topics:

- [License Logins](#GSA_license_id_logins)
- [Username Licensing](#GSA_license_id_username)
- [License Login Special Cases](#GSA_license_id_csp)

<a id="GSA_license_id_logins"></a>

#### 25.12.1 License Logins

There are two modes of license login: automatic and explicit. Automatic login is the default. The licensing system attempts to identify the IP address of the client and uses it as the license user ID. This works well when clients connect directly to the server using IP. It does not work well if a firewall intervenes between the client and the server; all clients appear to have the same IP address. When a terminal server is used with the telnet protocol, automatic login cannot differentiate among users because InterSystems IRIS sees a single IP address for all terminal server ports. Since all connections originate from the same address, all connections have the same user ID. If users connect through a firewall or use the telnet transport from terminal servers, use explicit logins.

When IP is not used as the network transport, the IP address is not available for use as a license user ID. In these cases, the licensing system uses a variety of other sources as the license user ID. Batch processes started by the **at** daemon on UNIX®/Linux systems pose another special case. Such processes do not share a license unit because they are not associated with a user. For these processes, the process ID is used as the license identifier.

When you select explicit login, InterSystems IRIS does not attempt automatic user ID detection. The application must explicitly call the `$System.License.Login(UserIdentifier)` method to supply the license user ID and acquire a license.

Enable explicit login by calling the **$System.License.DeferUserIdentification([0 or 1])** function. You can make this call from the `SYSTEM` entry point in the `^%ZSTART` routine at instance startup. If the argument value is `1`, license acquisition is deferred at login, so an explicit login can be performed. If the argument value is `0`, license acquisition is automatic at process startup.

When you defer login you must call the license login method immediately. A process that has not performed a license login pauses after its first 4000 ObjectScript commands, and then every 1000 ObjectScript commands after that.

Use an explicit login for any case that automatic login does not handle. It is important to remember that, even if automatic login is configured, it is always possible to call `$System.License.Login(UserIdentifier)` to use explicit user identification for licensing purposes.

<a id="GSA_license_id_username"></a>

#### 25.12.2 Username Licensing

You can use the value of *$USERNAME* to identify users for licensing. This enables more accurate counting in situations where you cannot use only the IP address to reliably identify distinct users.

You modify how you specify the license user ID using the `$SYSTEM.License.UserNameLicensing()` method of the `%SYSTEM.License` class. By default, InterSystems IRIS uses the client IP address to identify a user to the license tracking subsystem. If you installed InterSystems IRIS with higher than Minimal initial security settings, each process has a user ID (*$USERNAME*). You can call the `$SYSTEM.License.UserNameLicensing()` system method to make the InterSystems IRIS license subsystem use *$USERNAME* as the license user identifier.

The `$SYSTEM.License.UserNameLicensing()` method modifies the system state. You can also call it from **SYSTEM^%ZSTART** to enable username licensing at instance startup. The method has the following functions:

- `$SYSTEM.License.UserNameLicensing(1)` — enables *$USERNAME* based licensing and returns the previous state.
- `$SYSTEM.License.UserNameLicensing(0)` — disables *$USERNAME* based licensing and returns the previous state.
- `$SYSTEM.License.UserNameLicensing()` — returns the current state. May return an error if called with an argument for license types that use special login rules.

For example, the following displays whether username licensing is currently enabled or disabled:

```objectscript
 Write " Username Licensing",!
 Write " 1-enabled, 0-disabled",!
 Write $SYSTEM.License.UserNameLicensing(),!
```

The following example enables, then disables username licensing:

```objectscript
 Set RC=$SYSTEM.License.UserNameLicensing(1)
 Write RC,!
 Set RC=$SYSTEM.License.UserNameLicensing(0)
 Write RC
```

See [$USERNAME](RCOS.md#RCOS_vusername) for more information.

<a id="GSA_license_id_csp"></a>

#### 25.12.3 License Login Special Considerations

Bear in mind the following special considerations concerning license logins:

- CSP connections are a special case for logins. InterSystems strongly recommends that CSP applications use the `%CSP.Session` equivalent method, `%CSP.Session.Login`, to identify a user for licensing purposes. If they do not, the web session ID is used as the license user ID. Each session consumes a license unit, which in many cases is unsuitable. For example, a user can have several browser windows open concurrently. Alternatively, a user can connect via several pathways. In this case, you can use the `%CSP.Session` method, **%CSP.Session.Login(username, password)** to perform an explicit license login for the session.

> [!NOTE]
> When a CSP session ends (from a logout or timeout) and the user has visited only one page, CSP does not immediately release the license. Instead, CSP reserves the license for that user for a *grace period* of up to 10 minutes.

- Anonymous SOAP and REST requests (that is, requests that do not require Instance Authentications) consume a license unit for minimum of 10 seconds. However, any SOAP or REST request that identifies the user requires a license because it is considered a “user request.”
- InterSystems IRIS does not distinguish background processes and count them differently. If a user process starts another process, that child process counts as one more against the user’s overall maximum limit of processes.
- Each task created using the **New Task** page (**System Operation** > **Task Manager** > **New Task**) (see [Using the Task Manager](#GSA_manage_taskmgr)) consumes a license unit, with the license user ID based on the InterSystems IRIS username specified by the **Run task** **as this user** selector and the loopback IP address, `127.0.0.1`, which is converted to the host IP address. This ensures that tasks running as a given user on different hosts are counted together against the maximum limit of processes for that user discussed in [Identifying Users](#GSA_license_id).
- Processes started by the user startup routines (`^%ZSTART` and `^ZMIRROR`) are another special case. The process running the routine has no parent process. Therefore, a login is performed for the user ID, *User Startup*, before the routine is called. Processes started by the **Job** command from the routine have this user ID. If you prefer, you can call `$System.License.Login(UserId)` from the routine to change the user ID. This procedure means that the routine can start as many as one less than *maxconn* background processes and only consume one license. If, according to the license terms and conditions, these processes should have a separate license (for example if they drive a piece of laboratory equipment that requires a separate license), you are required to call `$System.License.Login(UserId)` to obtain a license for an appropriate user ID.

<a id="GSA_license_applicense"></a>

### 25.13 Application Licensing

Application licensing enables InterSystems application partners to take advantage of the InterSystems licensing capabilities for their own licensing purposes. InterSystems IRIS manages customer application licenses just as it does its own application licenses, maintaining usage counts and acquiring and returning user licenses as needed. Application licenses consumed by a process or a web session are automatically released along with the InterSystems IRIS license consumed by the process or session when a process exits, halts or is deleted from the process table, or when a web session times out or is deleted.

An application license is simply a file in standard `.ini` format, or a section of such a file, containing a section header identifying the application and some number of *keyword*`=`*value* pairs, unique within the license, representing the features licensed. Any correctly formatted application license can be [loaded into InterSystems IRIS by an application at run time](#GSA_license_applicense_loaded).

The [application licensing API](#GSA_license_applicense_api) includes methods and queries that enable applications to consume and return licenses on behalf of a user and programs to obtain information about application and feature licensing, including the number of licenses in use and still available.

<a id="GSA_license_applicense_loaded"></a>

#### 25.13.1 Loading an Application License

Any application license can be loaded and activated by an InterSystems IRIS instance at application run time using the `$SYSTEM.License.LoadAppLicenseFile` method, which is documented in the `%SYSTEM.License` class reference (see [Application Licensing API](#GSA_license_applicense_api)). An application license loaded in this manner is not associated with the active InterSystems IRIS license, but is tracked independently by the InterSystems IRIS instance.

Each application license is contained in a section beginning with `[`*AppName*`]`; the application name (*AppName*) *cannot* *contain a period (*`.`*)*. The remainder of the license consists of a sequence of non-repeating *keyword*`=`*value* pairs representing the features licensed. See the `$SYSTEM.License.LoadAppLicenseFile` method documentation for more information about the required format.

In the following sample application license, the customer uses *keyword*`=`*value* pairs to limit the number of licensed users for several application features and enable the Extended Lab Reports feature for all users.

```
[BestLabApplication]
Lab Users=50
Lab Administrators=2
Lab Devices=5
Extended Lab Reports=Enabled
```

An application license is not protected from tampering by InterSystems IRIS, but it can be protected by custom application code. For example, a checksum can be embedded in the keyword section and validated by the application prior to activation.

<a id="GSA_license_applicense_api"></a>

#### 25.13.2 Application Licensing API

The `%SYSTEM.License` class provides the following methods for managing application licenses:

**LoadAppLicenseFile()**

Loads an application license from a file.

**GetAppLicense()**

Returns the contents of a currently loaded application license as a string of *keyword*`=`*value* pairs.

**GetAppLicenseMaxUsed()**

Retrieves the maximum number of consumed license units associated with an application license keyword since the license was loaded

**GetAppNames()**

Returns the names of applications currently licensed by InterSystems, InterSystems application partners, or both.

**IsAppLicensed()**

Indicates whether an application or feature is licensed.

**ReturnApplicationLicense()**

Releases a license unit for an application license and feature, including the license resource associated with the license user ID of the current process, or the session license ID in the case of CSP.

**SetConnectionLimit()**

Sets the maximum number of connections permitted per user on this instance. This enables a system administrator to prevent a user from consuming all available license units

**ApplicationServerLogin()**

Indicates whether the number of instances using a currently loaded application license exceeds the limit specified in the key.

**GetAppLicenseValue()**

Retrieves the value associated with an application license feature keyword.

**GetAppLicenseMinimum()**

Retrieves the minimum number of free license units associated with an application license feature keyword, where the value associated with the keyword is numeric.

**GetAppLicenseFree()**

Retrieves the number of free license units associated with an application license feature keyword, where the value associated with the keyword is numeric.

**GetProcessAppsTaken()**

Retrieves a `$List` of application license types taken for the Process PID or "" for none

**ApplicationUserList()**

Returns license and application license use by user ID.

<a id="GSA_using_windows"></a>

## 26 Managing InterSystems IRIS on Windows

Managing an InterSystems IRIS® data platform instance on the Microsoft Windows platform is straightforward. You can perform most tasks using the Management Portal and the InterSystems IRIS launcher (also known as the cube). You can also control an InterSystems IRIS instance from a command prompt.

This topic uses *install-dir* to refer to the InterSystems IRIS installation directory—you can find the default directory in the [Default Installation Directory](GIEMISC.md#GIEMISC_defaultdir) section of the *Installation Guide*.

> [!CAUTION]
> *Do not* use Windows file compression on InterSystems IRIS `IRIS.DAT` database files. (Files are compressed by right-clicking a file or folder in Windows Explorer and selecting **Properties**, then **Advanced**, then **Compress contents to save disk space**; once compressed a folder name or filename is rendered in blue in Windows Explorer.) If you compress a `IRIS.DAT` file, the instance to which it belongs will fail to start, with misleading errors.

<a id="GSA_using_windows_nonadminperm"></a>

### 26.1 Managing Access to the InterSystems IRIS Instance

This section discusses the following topics related to managing access to InterSystems IRIS:

- [The InterSystems Service](#GSA_using_windows_nonadminperm_groups)
- [Restricting Access to the Installation Tree](#GSA_using_windows_nonadminperm_restrict)
- [Changing the InterSystems Service Account](#GSA_using_windows_nonadminperm_change)

<a id="GSA_using_windows_nonadminperm_groups"></a>

#### 26.1.1 The InterSystems Service

All InterSystems IRIS jobs and process run from the InterSystems service, *InterSystems IRIS Controller for <instance-**name>*. The permissions the InterSystems service has are determined by its associated Windows user account. When this is the local SYSTEM account, InterSystems IRIS has broad access to all files and permissions on the Windows system. To maintain a more secure and restrictive environment, you should select a Windows account for the InterSystems service that only has the needed privileges and access. See [Windows User Accounts](GIEWIN.md#GIEWIN_user_accounts) for more information.

In Normal and Locked Down installations, InterSystems IRIS creates two local user groups that grant access to the instance. When you specify a Windows user account for the InterSystems Service other than the default local SYSTEM account, InterSystems IRIS adds that Windows user account to each group. These groups are:

- **IRISServices**, which grants the privileges to start, stop, and control the InterSystems IRIS instance.
- **IRIS_Instance_instancename**, which grants access to the installation tree—the directory in which InterSystems IRIS is installed and all its subdirectories.

> [!NOTE]
> Regarding these groups and their privileges:

  - When the **IRISServices** group is created, it is granted the `Replace a process level token` and `Adjust` `memory quotas for a process` privileges. Do not remove these privileges.
  - The **IRISServices** and **IRIS_Instance_instancename** groups may not grant all the permissions that InterSystems IRIS requires to perform certain actions. To ensure InterSystems IRIS has the needed access to all instance, journal, and log files that are outside the installation tree, grant the **IRIS_Instance_instancename** group full access to these files and the directories containing them. You may also grant this group additional permissions if necessary.

Typically you select the Windows account for *InterSystems IRIS Controller for <instance-name>* during installation, as described in the [Windows User Accounts](GIEWIN.md#GIEWIN_user_accounts). To change the service account after installation, see [Changing the InterSystems Service Account](#GSA_using_windows_nonadminperm_change) below.

<a id="GSA_using_windows_nonadminperm_restrict"></a>

#### 26.1.2 Restricting Access to the Installation Tree

By default, any authenticated Windows users can access the installation tree, which may be undesirable. To remove the Windows access control entry (ACE) for authenticated users, open the *Windows Command Prompt*, navigate to the instance’s installation directory, and perform the following steps:

1. On some Windows platforms, for example Windows 10, it may be necessary to first remove inherited permissions. To do so, use the following command:

  `icacls <install-dir> /inheritance:d`

2. Then remove the ACE for authenticated users as follows:

  `icacls <install-dir> /remove "NT AUTHORITY\Authenticated Users" /t`

  The `/t` flag recursively applies the permission change to all subdirectories and files in the instillation tree.

3. Finally, use the following command to confirm there are no references to “Authenticated Users”:

  `icacls <install-dir>`

  This command lists access permissions on the install directory.

Now only users that are administrators or in the **IRIS_Instance_instancename** group should have access to the installation tree, assuming no other groups or permissions (such as `BUILTIN\Users`) remain. Review the directory permissions to confirm access is appropriately restricted.

> [!IMPORTANT]
> If you do not do this, any user who can log in to the host Windows system can easily modify files, change settings, or disable the InterSystems IRIS instance entirely.

In some cases, you may want to give another Windows account access to the installation tree, in addition to the account used by the *InterSystems IRIS Controller for <instance-name>* service. This could, for example, include accounts running automated tasks, or accounts that log in to the Windows server directly to access InterSystems IRIS (through a local Terminal session or by invoking a custom callin executable). You can give any such account the needed access by adding it to the **IRIS_Instance_instancename** group.

<a id="GSA_using_windows_nonadminperm_change"></a>

#### 26.1.3 Changing the InterSystems Service Account

Enter the following in the command line to change the Windows user account used for *InterSystems IRIS Controller for* *<instance-name>*, the InterSystems service:

`<install-dir>\bin\IRISinstall.exe setserviceusername <instance-name> <username> <password>`

This command changes the Windows user account to the one you specify. It also adds the user to the **IRISServices** and **IRIS_Instance_instancename** groups, creating these groups if necessary. After running this command and restarting an InterSystems IRIS instance, the instance runs under the newly specified Windows user account.

<a id="GSA_using_windows_cube"></a>

### 26.2 InterSystems IRIS launcher

The primary InterSystems IRIS interface on Microsoft Windows platforms is the InterSystems IRIS launcher. From the InterSystems IRIS launcher, you can start all of the InterSystems IRIS configuration and management tools. You can also invoke each Launcher options from a shortcut or command line.

Correspondingly, you can initiate many of the InterSystems IRIS tools from the Windows program menu by pointing to **IRIS** folder and then to the **Start InterSystems IRIS** for the appropriate InterSystems IRIS instance name.

When you start InterSystems IRIS on a Windows-based system, the InterSystems IRIS launcher   appears in the system tray of the taskbar.

When you click the InterSystems IRIS launcher, a menu appears with options to use the ObjectScript utilities and programming environments.

The following table describes the selections available from the InterSystems IRIS launcher menu.

| InterSystems IRIS Launcher<br>Options | Description |
| --- | --- |
| Getting Started | Displays links to tutorials, release notes, documentation, and other related<br>information. |
| Start InterSystems IRIS | Starts the default instance specified in the square brackets after the menu<br>item, for example [ii2081]. If the InterSystems IRIS server is already started,<br>this option appears dimmed—it is unavailable.<br>Note: For information about how to prevent an instance from starting<br>automatically, see Memory and Startup Settings. |
| Stop InterSystems IRIS | Shuts down or restarts the local InterSystems IRIS instance. If the<br>InterSystems IRIS server is stopped, this option appears dimmed—it is<br>unavailable. |
| Terminal | Invokes the command line interpreter for InterSystems IRIS. See Using<br>the ObjectScript Shell for more information. |
| Management Portal | Performs common system management tasks. Creates databases and<br>namespaces, and adjusts all InterSystems IRIS configuration settings.<br>Displays classes, globals, and routines, and functions for managing each.<br>Displays tables and views, perform queries and SQL management<br>functions. See Using the Management Portal. |
| Documentation | Displays InterSystems IRIS online documentation. |
| Preferred Server [server name] | Shows a list of remote servers and maintains server connections by using<br>the Add/Edit command on the submenu. The preferred server appears in<br>brackets and has a check mark next to it in the server list. See Define a<br>Remote Server Connection |
| About | Displays InterSystems IRIS version and build information. |
| Exit | Removes the InterSystems IRIS launcher icon from the system tray; this does<br>not stop InterSystems IRIS. The Launcher reappears when the instance<br>is rebooted. |

<a id="GSA_using_windows_start"></a>

### 26.3 Starting InterSystems IRIS

To start InterSystems IRIS, run the startup procedure at the system level. This procedure runs using either the default configuration file or a configuration file you specify.

> [!NOTE]
> If you have any trouble starting InterSystems IRIS, view the `messages.log` file as described in [Monitoring Log Files](GCM.md#GCM_dashboard_logs).

To start InterSystems IRIS on the Windows platform, select **Start InterSystems IRIS** from the InterSystems IRIS launcher. This starts the InterSystems IRIS instance using the specified configuration file. When InterSystems IRIS is not running, the **InterSystems IRIS launcher** icon appears dimmed.

If the InterSystems IRIS launcher is not in the system tray, from the Windows program menu select the **IRIS** folder and **Start InterSystems IRIS** for that instance. To return the Launcher to the system tray, go to the *install-dir*`/bin` directory and double-click the `iristray.exe` file.

Alternatively, you can enter these options from the *install-dir*`/bin` directory in the **Open** box of the **Run** option on the **Start** menu. For example, to start the instance named `MyIris` from the `MyIris\bin` directory, enter the following command:

```
c:\MyIris\bin\iris start iris
```

These methods of starting InterSystems IRIS call the **iris start** command. See [Controlling InterSystems IRIS from the Command Prompt](#GSA_using_windows_iris) for more options and information on the **iris** command.

<a id="GSA_using_windows_stop"></a>

### 26.4 Stopping InterSystems IRIS

Normally you leave your InterSystems IRIS system running. However, if your operating system requires a restart, stop InterSystems IRIS before you shut down your system. The maintenance tasks, such as backups and database repair utilities, do not require you to stop InterSystems IRIS.

From the InterSystems IRIS launcher menu click **Stop InterSystems IRIS** to shut down or restart the local InterSystems IRIS instance. By default, this option shuts down (or restarts) InterSystems IRIS immediately, using the default shutdown routine. However, it also provides options for setting a timer for a delayed shutdown, for running a user-defined shutdown routine, for broadcasting a warning message to users on the server, and for shutting down without failing over. You can run this same process from the Windows program menu. Select the **IRIS** folder and **Stop InterSystems IRIS** for that instance name. You cannot cancel a shutdown once the countdown reaches 0 and the shutdown procedures have started.

> [!IMPORTANT]
> InterSystems recommends selecting **Stop InterSystems IRIS** in the launcher to shut down InterSystems IRIS.

These methods of stopping InterSystems IRIS call the **iris stop** command. See [Controlling InterSystems IRIS Instances](#GSA_using_instance_control) for more options and information on the **iris** command.

<a id="GSA_using_windows_force"></a>

#### 26.4.1 Using the iris force Command

If the instance does not respond to the *Stop InterSystems IRIS* option, the **iris stop** command, or becomes unresponsive, use the **iris force** command to forcibly terminate it.

To execute the command, open the Windows Command Prompt, navigate to the `bin` folder in the instance's installation directory, and run:

```
iris force <instance-name>
```

If unsure of the instance name, use the **iris list** command to display all installed InterSystems IRIS instances by name.

> [!CAUTION]
> The **iris force** command forcibly stops the instance, similar to a system crash. InterSystems IRIS includes recovery mechanisms to maintain data integrity, but it is strongly recommended to use **iris stop** or the *Stop* *InterSystems IRIS* option for a safe and controlled shutdown. Use **iris force** only as a last resort when the instance is unresponsive.

**26.4.1.1 When to Use iris force**

- The system is unresponsive or hung.
- Normal shutdown fails.
- Immediate action is required due to emergency scenarios.

One way to determine if an InterSystems IRIS instance is hung is by attempting to access its ObjectScript shell using **iris** **console <instance-name>**. If this fails, it indicates the instance is unresponsive.

Before and after using **iris force**, review system logs, such as `messages.log` and `alerts.log` in the `mgr` folder of the instance's installation directory, for diagnostic insights. Additionally, investigate data source errors through the Management Portal (*System Operation* > *Shadow Servers* > *Error Log*) or by entering `do ^%ER` in the terminal.

<a id="GSA_using_windows_remove_stop"></a>

#### 26.4.2 Remove Stop InterSystems IRIS Option

To prevent unintentional execution of the **Stop InterSystems IRIS** option, you can remove the it from the InterSystems IRIS launcher by deleting the `irisstop.exe` file from the *install-dir*`/bin` directory of the corresponding InterSystems IRIS instance. You can also remove the **Stop InterSystems IRIS** shortcut from the appropriate InterSystems IRIS instance from the **Start** menu. Point to **Programs** and the InterSystems IRIS instance name, then right-click **Stop InterSystems IRIS** and click **Delete**.

<a id="GSA_using_windows_iris"></a>

### 26.5 Help Information from the Command Prompt

You can control an InterSystems IRIS instance from the Windows command prompt by running the `iris.exe` program in the *install-dir*`\bin` directory. For information about the **iris** command, see [Controlling InterSystems IRIS Instances](#GSA_using_instance_control).

To display the most current help information for this command, invoke `iris help` from the *install-dir*`\bin` directory. For example:

```
C:\MyIris\bin>iris help
```

The **iris help** command will display the most current help information in the terminal. You can also save help information to a file in the *intsall-dir*`\bin` directory by adding `>outputfilename` to the `iris help` command. For example:

```
C:\MyIris\bin>iris help>helpinformation
```

<a id="GSA_using_windows_iris_session"></a>

### 26.6 Connecting to InterSystems IRIS on the Command Line

You can log in to an InterSystems IRIS instance on the command line using the **iris terminal** command. See [Connecting to an InterSystems IRIS Instance](#GSA_using_instance_connect) for more information on **iris terminal**.

<a id="GSA_using_unix"></a>

## 27 Managing InterSystems IRIS on UNIX, Linux, and macOS

This page describes specific administrative procedures on UNIX®, Linux, and macOS.

<a id="GSA_using_unix_users"></a>

### 27.1 UNIX Users, Groups and Permissions

Every InterSystems IRIS® data platform installation on a UNIX® platform has the following users and groups:

- *Root* — InterSystems IRIS must be installed with `root` permissions, and some processing by InterSystems IRIS system daemons runs as `root`.
- *Owner of instance* — This user owns most installation files and has full control of the instance. If you install with Minimal initial security settings, `root` is the default owner; otherwise, you are prompted for the owner during installation.
- *Effective user for InterSystems IRIS superserver and its jobs* — All InterSystems IRIS processes spawned by the superserver to serve incoming requests run as this user; in addition jobs hosted by job server processes, task manager jobs, and user-defined startup routines (for example, `^%ZSTART`) also run as this user. By default, this user is `irisusr`, but you can change the user during a [custom installation](GIUNIX.md#GIUNIX_custom).
- *Effective group for InterSystems IRIS processes* — All InterSystems IRIS processes automatically run as this group, which allows normal users, while inside InterSystems IRIS, to access InterSystems IRIS database and journal files to which they may not otherwise have been granted access; file permissions on these and other InterSystems IRIS files are set to allow this group to have appropriate access. On a secure system, only the *Effective user for InterSystems IRIS* *superserver and its jobs* should be a member of this group. By default, this group contains `irisusr`, but you can change the group during a [custom installation](GIUNIX.md#GIUNIX_custom).
- *Group allowed to start and stop instance* — This group, `root`, and the *Owner of instance* can start and stop InterSystems IRIS.

All journals and journal directories must have the group ownership set to the *Effective group for InterSystems IRIS processes* group and grant full permissions to that group (`rw` for journals, `rwx` for journal directories). These same requirements apply to mirror journal file permissions on all mirror members. The user who owns the journal and journal directories may vary depending on how they were created.

Journals and journal directories created within InterSystems IRIS are created with the appropriate permissions. However, if you move, copy or create journal directories or journals externally (via scripts or administrator action), you must ensure that the proper permissions are maintained. Failure to set the permissions properly may lead to unexpected and serious errors.

The following example assumes the *Effective group for InterSystems IRIS processes* is `irisusr` and the *Owner of instance* is `irisowner`, although the files may have different user ownership depending on the context in which they were created. For example:

```
journal directory    irisowner    irisusr    drwxrwxr-x
20170801.001         irisowner    irisusr    -rw-rw----
```

> [!NOTE]
> These settings are maintained, in part, as the set of permissions on the executables within the *install-dir*`/bin` directory of the InterSystems IRIS installation. Relevant properties include: ownership, group, mode, set-uid, and set-gid bits. It is important that you do not modify these permissions when performing administrative tasks at the operating-system level.

You can use the [InterSystems IRIS `filecheck` utility](GOPS.md#GOPS_filecheck) to check whether permissions, owners, and groups for UNIX installations conform to required settings.

<a id="GSA_using_unix_users_dbs"></a>

#### 27.1.1 Database and Database Directory Permissions

All databases and database directories must have the group ownership set to the *Effective group for InterSystems IRIS* *processes* group and grant full permissions to that group (`rw` for databases, `rwx` for database directories). The user who owns the databases and database directories may vary depending on how they were created.

Databases and database directories created within InterSystems IRIS are created with the appropriate permissions. However, if you move, copy or create database directories or databases externally (via scripts or administrator action), you must ensure that the proper permissions are maintained. Failure to set the permissions properly may lead to unexpected and serious errors.

The following example assumes the *Effective group for InterSystems IRIS processes* is `irisusr` and the *Owner of instance* is `irisowner`, although the files may have different user ownership depending on the context in which they were created:

```
dataset directory    irisowner    irisusr    drwxrwxr-x
IRIS.DAT            irisowner    irisusr    -rw-rw----
```

<a id="GSA_using_unix_startup"></a>

### 27.2 Startup on UNIX

The InterSystems IRIS instance uses the following resources to control starting, stopping, and creating new processes:

- The `iris.ids` file in the *install-dir*`\mgr` directory.
- Shared memory.

<a id="GSA_using_unix_startup_locks"></a>

#### 27.2.1 Daemon Resource Locks

InterSystems IRIS uses advisory file locking to prevent multiple startups of the same instance on different machines. With advisory file locking, a single lock file (in this case, the file `ilock` in the *install-dir*`/mgr` directory) may be used to exclusively lock multiple resources. The Control Process, Write daemon, and Journal daemon each lock a separate section of the lock file. If this section of the `ilock` file is already locked, startup terminates. The locks held by the different daemons are called *Daemon Resource Locks.*

A file lock is held by a process until the process terminates. Thus if any lock is held, it indicates that some daemon process on some node is running. It does not indicate, however, whether or not the instance is healthy and running normally.

<a id="GSA_using_unix_startup_cacheids"></a>

#### 27.2.2 iris.ids File

The `iris.ids` file contains the name of the node where InterSystems IRIS was started. The existence of the `iris.ids` file acts as a flag to ObjectScript utilities and customer-written scripts, indicating whether or not the instance is up and running. This file is often ignored during startup. However, if an error occurs when `iris.ids` is being read, it will prevent InterSystems IRIS from starting up. In previous versions of InterSystems IRIS, the shared memory identifiers were also stored in the `iris.ids` file, but this is no longer the case.

<a id="GSA_using_unix_startup_sequence"></a>

#### 27.2.3 Startup Sequence

To best understand the startup sequence, imagine that the instance can be run from two (2) different nodes (machines), node A and node B. The `iris.ids` file is visible to both nodes, as are the Daemon Resource Locks (for shared files). The shared memory itself, however, is visible only on the node on which it was created (that is, the node where you started InterSystems IRIS).

**27.2.3.1 Step 1. Check the Status of the Instance**

The startup routine runs **irisdb –cV** to find out the status of the instance. It first attempts to attach to shared memory for the instance:

- If there is no shared memory for the instance, a test is made for Daemon Resource Locks:
  - If no Daemon Resource Locks are held, the instance is reported down.
  - If Daemon Resource Locks are held, the instance is reported to be running on the node specified in the `iris.ids` file. If the `iris.ids` file does not exist, no information is available on where the daemons are running.

    *Action:* The user must run **iris stop** or **iris force** to halt the running instance on the appropriate node. This stops the daemons and deletes the `iris.ids` file.

- If the attach succeeded, the system is assumed to be up and running. This status is reported to the user. Startup halts.
- If an error displays indicating that startup cannot be completed because shared memory is still attached, wait a few minutes for the memory to be released. If the error persists, there may be an error related to the `iris.shid` file, which tracks the shared memory ID of InterSystems IRIS on all UNIX® platforms except macOS. Contact the [InterSystems Worldwide Response Center](https://www.intersystems.com/support-learning/support/) (WRC) for support correcting the file.
- If startup was initiated using the optional `filecheck` parameter, [the InterSystems IRIS `filecheck` utility](GOPS.md#GOPS_filecheck) checks to ensure that permissions, owners, and groups associated with InterSystems IRIS system files match the system requirements.

**27.2.3.2 Step 2. Start InterSystems IRIS**

The InterSystems IRIS startup process is run. Checks are repeated to ensure that another startup is not competing for the startup resources:

- If Daemon Resource Locks are held, indicating one or more daemons are running on some node for this instance, InterSystems IRIS reports this and exits with an error. Startup halts.

  The node on which the daemons are running is unknown if the `iris.ids` file does not exist.

  *Action:* The user must assume that another startup has occurred on some node. To determine on which node the instance has started, examine the `iris.ids` file.

InterSystems IRIS continues startup.

<a id="GSA_using_unix_managing"></a>

### 27.3 Managing InterSystems IRIS

From the shell, a user with any user ID in the `sysmgr` group can run **iris** (see [Controlling InterSystems IRIS Instances](#GSA_using_instance_control)) which invokes InterSystems IRIS executables and scripts in the *install-dir*`/bin` directory. The following sections describe how to perform these management tasks on an InterSystems IRIS instance:

- [Starting InterSystems IRIS](#GSA_using_unix_start)
- [Running InterSystems IRIS](#GSA_using_unix_run)
- [Stopping InterSystems IRIS](#GSA_using_unix_stop)

> [!IMPORTANT]
> Only the owner of the installation should perform the following operations:

  - Start or stop the instance
  - Perform system administration
  - Run diagnostics on the instance

    Performing these operations as any other user, like root, will cause permissions issues; files created during these operations will be owned by that other user, rendering them inaccessible to the owner of the instance.

<a id="GSA_using_unix_start"></a>

#### 27.3.1 Starting InterSystems IRIS

To start InterSystems IRIS, run the startup procedure at the system level. This procedure activates either a default configuration file or a configuration file you specify.

> [!NOTE]
> If you have any trouble starting InterSystems IRIS, view the `messages.log` file as described in [Monitoring Log Files](GCM.md#GCM_dashboard_logs).

If you are not on the console machine, run Telnet and connect to the target machine where InterSystems IRIS is installed. Before you can start InterSystems IRIS on UNIX®, one of the following must be true:

- You are the superuser.
- You have signed on as the root user. (It is acceptable to **su** (superuser) to root while logged in from another account.)
- Your UNIX® group ID matches the group named during the InterSystems IRIS installation as having privileges to stop

  and start the system.

  See [Installing InterSystems IRIS on UNIX® and Linux](GIUNIX.md) for information on specifying such privileges during installation.

Start InterSystems IRIS using the **iris** command:

```
iris start <instname>
```

where *instname* is the name of the InterSystems IRIS instance you want to start. See [Controlling InterSystems IRIS Instances](#GSA_using_instance_control) for more options and information.

From the shell, a user with any user ID in the `sysmgr` group can run **iris start**. This command verifies that the instance is not currently running on the current or another node, creates shared memory and basic InterSystems IRIS daemons, including multiple auxiliary write daemons (AWDs), runs the startup (`^STU`) routine, which creates additional daemons (for example, ECP daemon), and then allows user logins.

<a id="GSA_using_unix_run"></a>

#### 27.3.2 Running InterSystems IRIS

From the shell, a user with any user ID and any group ID (`anyuser:anygroup` in this example), can run **iris terminal** (see [Connecting to an InterSystems IRIS Instance](#GSA_using_instance_connect)) which executes `irisuxsession` in the *install-dir*`/bin` directory.

Running as `anyuser:irisusr`, InterSystems IRIS runs its standard startup logic, including Kerberos negotiation, to identify a `$USERNAME` and a set of login roles. In many cases, this `$USERNAME` value is associated with the actual user who invoked **iris terminal**. Thus, while any user may run InterSystems IRIS, the activities of that user once in InterSystems IRIS are defined and limited by the security roles assigned to that user.

> [!CAUTION]
> Do *not* enter InterSystems IRIS by invoking its executable directly from the *install-dir*`/bin` directory.

The InterSystems IRIS executable is not itself a setgid-executable. It is the responsibility of the **iris terminal** wrapper to set the group properly on behalf of the user entering InterSystems IRIS.

In addition to **iris terminal**, you may run InterSystems IRIS using the `irisdb` executable in the `/usr/bin` directory. This command calls **iris terminal <default-instance>**, setting permissions and opening the Terminal for the default InterSystems IRIS instance. To create the `irisdb` executable, designate a default instance by running the **iris default <instname>** function.

> [!NOTE]
> On macOS 10.11 and later, **iris** and **iris terminal** are located in `/usr/local/bin`, with links from `/usr/bin`.

<a id="GSA_using_unix_stop"></a>

#### 27.3.3 Stopping InterSystems IRIS

Normally you leave your InterSystems IRIS system running. However, if your operating system requires a restart, you should stop InterSystems IRIS before you shut down your system. The InterSystems IRIS maintenance tasks, such as backups and database repair utilities, do not require you to stop InterSystems IRIS.

To stop InterSystems IRIS on UNIX®, the same requirements exist as for starting InterSystems IRIS. One of the following must be true:

- You are the superuser.
- You have signed on as the root user. (It is acceptable to **su** (superuser) to root while logged in from another account.)
- Your UNIX® group ID matches the group named during the InterSystems IRIS installation as having privileges to stop

  and start the system.

To stop InterSystems IRIS, from the command line:

1. Use the **iris stop** command:

  ```
  iris stop <instname>
  ```

  where *instname* is the name of the InterSystems IRIS instance you want to stop. (See [Controlling InterSystems IRIS Instances](#GSA_using_instance_control) for more **iris** options and information.)

2. This procedure invokes the InterSystems IRIS **SHUTDOWN** utility, which displays a status report. Check for active processes in the report to determine if the next step is necessary.
3. Should it be necessary, broadcast a message to any users on the system:

  ```objectscript
  Do you want to broadcast a message to anyone? No=> Yes
  Send a message to other terminals. Message => Please sign off
  Terminal => /dev/tty/06
  Terminal =>
  Message =>
  ```

4. After sending one message you can send others, until you respond to the `Message` prompt by pressing **Enter**.
5. When the system asks if you would like to see another system status, enter `Yes` to see one, or press **Enter** if you do not want another report.
6. If you answer `Yes`, when the system status displays again, identify any active terminals.
7. Confirm that you want to halt by answering `Yes`. If you answer `No`, the shutdown procedure quits and InterSystems IRIS continues running.

> [!NOTE]
> On UNIX® platforms, when an InterSystems IRIS instance is stopped, restarted, or forced down, the instance will

  wait for all processes to detach from shared memory for a maximum of 30 seconds. After 30 seconds, the instance will close. If there are still processes attached to the shared memory after the instance has closed, restarting the instance will fail.

**27.3.3.1 Using the iris force Command**

If the instance does not respond to the **iris stop** command, use the **iris force** command to forcibly terminate the instance:

```
iris force <instance-name>
```

> [!CAUTION]
> The **iris force** command forcibly stops the instance, similar to a system crash. InterSystems IRIS includes recovery mechanisms to maintain data integrity, but it is strongly recommended to use **iris stop** for a safe and controlled shutdown. Use **iris force** only as a last resort when the instance is unresponsive.

Use the **iris force** command in the following scenarios:

- The system is unresponsive or hung.
- The normal shutdown process fails.
- Immediate action is required due to emergency scenarios.

One way to determine if an InterSystems IRIS instance is hung is by attempting to access its ObjectScript shell using **iris** **console <instance-name>**. If this fails, it indicates the instance is unresponsive.

Before and after using **iris force**, review system logs, such as `messages.log` and `alerts.log` in the `mgr` folder of the instance's installation directory, for diagnostic insights. Additionally, investigate data source errors through the Management Portal (*System Operation* > *Shadow Servers* > *Error Log*) or by entering `do ^%ER` in the terminal.

<a id="GSA_connect_remote"></a>

## 28 Connecting to Remote Servers

This page describes how to use the InterSystems IRIS® data platform Launcher to access remote servers, as well as how to use the InterSystems IRIS Server Manager to define server connections.

The Launcher and the Server Manager are provided only on Windows.

<a id="GSA_connect_remote_launcher"></a>

### 28.1 Launcher Submenus

For quick access to remote InterSystems IRIS servers, the [InterSystems IRIS launcher](#GSA_using_windows_cube) provides the following options that do not require having OS-level permissions on the machine hosting the remote instance:

- The **Remote System Access** submenu, which provides access to the Terminal and the Management Portal for any instance defined in the InterSystems IRIS Server Manager.

  This submenu also provides access to the documentation and the class reference, not specifically discussed here.

  **Remote System Access** also provides an option you can use to connect via [Telnet](#GSA_connect_remote_telnet).

- The **Preferred Server** submenu, which lists the instances defined in the InterSystems IRIS Server Manager and which provides options to let you manage that list.

To use the utilities on the **Remote System Access** submenu for a remote instance:

1. [Define a remote server connection](#GSA_connect_remote_define) to add the server to the preferred server list.
2. Click the InterSystems IRIS Launcher and select **Remote System Access**.
3. Select a utility (for example, the Management Portal)
4. Select the server name.

When connecting to the Management Portal, the documentation, or the class reference, you can bookmark the URLs for future use, for quicker access.

<a id="GSA_connect_remote_define"></a>

### 28.2 Define a Remote Server Connection

To use the InterSystems IRIS Launcher utilities or other InterSystems IRIS applications on a remote server, the server must be on the connection list in the InterSystems IRIS Server Manager. This is a list of remote servers you have previously defined to which you can quickly connect. A remote server is defined with an IP address for a unique server and a TCP port, which is an instance of InterSystems IRIS on that server.

> [!IMPORTANT]
> The InterSystems IRIS superserver must be running on the remote machine and its port must be open on your firewall to use the InterSystems IRIS Launcher utilities on that system.

For security reasons, username and password are not stored with the remote connection information.

To define the remote server:

1. From the InterSystems IRIS Launcher menu, point to **Preferred Server**, and click **Add/Edit** to open the InterSystems IRIS Server Manager. (On Windows systems, you must have Administrator privileges to take this step.)
2. Click **Add** to open the **Add Connection** dialog box.
3. Fill in the fields as described in the following table and click **OK**. Each field is required unless otherwise indicated.
- **Server Name** — A descriptive phrase that identifies the server; it is what appears as a selection in the InterSystems IRIS Launcher.
- **IP Address** — The IP address, host name (if you have a DNS server) or the fully qualified domain name (FQDN) of the remote server. InterSystems IRIS accepts any legitimate name reference for the remote server.
- **Port** — The port number of the superserver. The default port number is `1972`.
- **Telnet Port** — The port number of the telnet connection. The default port number is `23`.
- **Web Server IP Address** — *Optional.* The IP address of the web server you wish to use to manage this InterSystems IRIS instance. Defaults to IP Address if not specified.

  If you plan to use a web server that exists on a separate machine from the InterSystems IRIS instance you are managing, enter the IP address of the web server machine in this field. Defaults to **IP Address** if not specified.

- **Web Server Port** — The port number of the web server, if needed.
- **CSP Server Instance** — *Optional.* The InterSystems IRIS instance name to which you want to connect if you are configuring one web server to connect to multiple InterSystems IRIS instances. See [Specifying CSP Server Instance](#GSA_connect_remote_define_optserver) for more information.

> [!NOTE]
> The **CSP Server Instance** must be in all lowercase characters for the request to route properly.

- **HTTPS** — Whether or not links from the [InterSystems IRIS Launcher](#GSA_using_windows_cube) use HTTPS.
- **Authentication Method** — Choose **Kerberos** or **Password**.

  See [Kerberos Authentication](ROARS.md#ROARS_iam_kerberos) for details on the use of these fields.

  See [Instance Authentication](ROARS.md#ROARS_iam_instanceauthn) for information about password-based authentication in InterSystems IRIS.

- **Connection Security Level** — For *Kerberos* 1 only. Choose either **Kerberos**, **Kerberos with Packet Integrity**, or **Kerberos**

  **with Encryption**.

- **Windows InterSystems IRIS Telnet Server** — For *Kerberos* only. Select this check box if you are defining a connection to a Windows server.
- **Service Principal Name** — For *Kerberos* only. This field is pre-filled with the recommended service principal name format “cache/<FQHN>” (*FQHN* is the fully qualified host name) for the IP address you enter.
- **Comment** — *Optional.* A description of the remote server.

<a id="GSA_connect_remote_define_optserver"></a>

### 28.3 Specifying CSP Server Instance

If you have configured one web server and the Web Gateway to serve multiple InterSystems IRIS instances, enter the corresponding instance name in the **CSP Server Instance** field. Make sure you enter the name in all lowercase characters.

For example, suppose you have configured IIS and the Web Gateway to serve two InterSystems IRIS instances using the paths `/iris1` and `/iris2`. In the Server Manager definition for each instance, specify connection details that match the web server configuration and enter `iris1` or `iris2` in the **CSP Server Instance**  field, as appropriate. The Launcher uses this value to construct URLs for the corresponding instance.

When you enter a value in the **CSP Server Instance** field and select the Management Portal on the Launcher for this server, the URI is formed as follows:

```
http://<web srvr addr>:<web srvr port>/<csp srvr inst>/csp/sys/UtilHome.csp
```

This places the instance name before the `/csp/sys/UtilHome.csp` portion of the URI and generates the following URIs for the two instances in the example.

```
http://localhost:80/iris1/csp/sys/UtilHome.csp
http://localhost:80/iris2/csp/sys/UtilHome.csp
```

For more complex configurations involving remote web servers, see the sections for your platform in [Web Gateway Configuration Guide](GCGI.md).

<a id="GSA_connect_remote_telnet"></a>

### 28.4 Connecting via Telnet

You can also connect to a remote instance of InterSystems IRIS from a Telnet session:

1. Click the InterSystems IRIS Launcher and point to **Remote System Access**.
2. Click **InterSystems IRIS Telnet**, connect to the remote server, and log on to the InterSystems IRIS system with your username and password.

You can remotely log in to an InterSystems IRIS instance on any supported platform from a terminal running on a PC or from any workstation client capable of running Telnet. This client may have only utilities and not an InterSystems IRIS server instance. The version of InterSystems IRIS on the client machine in most cases, must be the same or a later version of the InterSystems IRIS system it manages.

> [!NOTE]
> On the macOS platform you can also use **SSH** from a command prompt on Windows to connect to your macOS machine and then connect with the following command:

`sudo /sbin/service telnet start`

<a id="GSA_using_instance"></a>

## 29 Manage InterSystems IRIS Instances: The iris Command

You can install and run multiple instances of InterSystems IRIS® data platform on a single host system. Each instance is a unique, independent InterSystems IRIS environment.

<a id="GSA_using_instances"></a>

### 29.1 Options for Managing an Instance

There are many ways to connect to and manage an InterSystems IRIS instance, which may be one of several installed on a given system. Two of the most common methods are as follows:

- The Windows launcher

  Each InterSystems IRIS instance installed on a Windows system has its own launcher in the system tray, which among other options lets you:

  - Connect to the instance by opening the [Management Portal](#GSA_using_portal) or the [Terminal](GTER.md#GTER_intro).
  - Start, stop and restart the instance.
  - Display the documentation.

From the launcher, you can also manage multiple remote InterSystems IRIS instances, including but not limited to, running remote backups, editing configuration settings, and creating and compiling remote objects and routines. See [Connecting to Remote Servers](#GSA_connect_remote) for more detailed information.

- The **iris** command

  Executing the **iris** command on the operating system command line gives you management access to an InterSystems IRIS instance, which among other options lets you:

  - Connect to the instance using the [ObjectScript shell](GCLI.md#GCLI_intro).
  - Start, stop, and restart the instance.
  - Display information about the instance, and about other instances installed on the system.

The **iris** command is described in detail in [Connecting to an InterSystems IRIS Instance](#GSA_using_instance_connect) and [Controlling an InterSystems IRIS Instance](#GSA_using_instance_control).

To use the **iris** command on a remote server, use a Telnet or SSH client; to use it with a containerized instance, use it inside the container, or use the **docker exec** command to run it from outside the container.

<a id="GSA_using_instance_connect"></a>

### 29.2 Connecting to an Instance

This section describes how to connect to an instance and have access to it via a shell, specifically the [ObjectScript shell](GCLI.md#GCLI_intro). You can use this shell in any namespace of an InterSystems IRIS instance. The ObjectScript shell is often called the Terminal, although the Terminal is actually a Windows application that provides this shell. To open this shell for a running instance, use the command **iris terminal** *instname*, where *instname* is the name you gave the instance at installation. A containerized instance is typically named `IRIS`.

> [!NOTE]
> See [Using The Terminal](https://learning.intersystems.com/course/view.php?id=1433) (video) on the InterSystems online learning website.

Log in using one of the [predefined user accounts](#GSA_config_user_accounts_predefined), with the password you provided during installation, or an account you created. The prompt that displays indicates the login namespace, for example:

```
# iris terminal IRIS
Node: intersystems2588, Instance: IRIS27
Username: admin
Password: ********
USER>
```

To exit the Terminal and close the window, enter the command **halt**.

When using the **docker exec** command to open the Terminal for a containerized instance (as described in [Interact Using the InterSystems Terminal](ACLOUD_terminal.md)), you are automatically logged in as **irisowner** and do not need to authenticate.

On a Windows system, you must execute the command from its location, the *install-dir*`\bin` directory of an InterSystems IRIS instance, or include the full path in the command, for example **c:\InterSystems\IRIS27\bin\iris terminal IRIS4**. You can execute the binary of a given instance to connect to that instance or another; the instance name is required either way.

<a id="GSA_using_instance_control"></a>

### 29.3 Controlling an Instance

The **iris** command supports a number of functions beyond **terminal**, and is invoked in the format **iris** *function instname* *arguments*, where *instname* is the instance name that you chose during the installation and *arguments* depends on the function.

> [!IMPORTANT]
> The **iris help** command displays all the command functions and arguments; the file `IRISHelp.html` is in the *install-dir*`\Help` directory. Some functions of the **iris** command are not listed in this document, but are shown in the **help** display.

The **iris** command behaves differently depending on the platform, and is described in the following tables:

- [The iris Command on Unix®, Linux, and macOS](#GSA_using_instance_control_unix)
- [The iris Command on Windows](#GSA_using_instance_control_windows)

<a id="GSA_using_instance_control_unix"></a>

### 29.4 The iris Command on Unix, Linux, and macOS

> [!NOTE]
> The **iris** command often displays error information in a message box. You can suppress this message box by adding **quietly** as the final argument to the **iris** command, which runs the command non-interactively with minimal dialog. This argument is also useful with other commands, such as when you want to shut the instance down without having to confirm the command.

**iris all**

Lists summary information for all installed instances, one instance per line, as [described below](#GSA_using_instance_control_all).

> [!NOTE]
> If you need complete information, such as for parsing or reporting purposes, use [**iris list**](#GSA_using_instance_control_list).

**iris allw**

Lists the [same information](#GSA_using_instance_control_all) for each instance as [**iris all**](#GSA_using_instance_control_all), without wrapping long field values. Lines longer than 80 characters may result.

**iris console instname [arguments]**

Opens the [ObjectScript shell](GCLI.md#GCLI_intro) command window.

Arguments: same arguments as **iris terminal**.

**iris force instname**

Use only as a last resort. Forcibly stops the instance, bypassing normal shutdown processes.

**iris help [arguments]**

Displays the most recent information about the **iris** command.

Arguments: **start**, **stop**, **force** — Display function-specific help for the start, stop, and force functions.

**iris list [arguments]**

Displays information about the installed InterSystems IRIS instances, as [described below](#GSA_using_instance_control_list).

Arguments: *instname* — Optionally specify an InterSystems IRIS instance name to display only information about that instance. For example, `iris list MyIRIS` displays only information about the MyIRIS instance.

**iris mdx instname**

Provides direct terminal access to the MDX shell by running `##class(%DeepSee.Shell).%Go()`.

**iris merge instname [arguments]**

Applies a configuration merge file to the instance, updating its CPF (see [Automating Configuration of InterSystems IRIS with Configuration Merge](GCMF.md)).

Arguments: [*merge-file*], [*target-CPF*] — You can optionally specify the location of the merge file to apply, the location of the target CPF (the active CPF for the instance), or both. For example, `iris merge MyIRIS` `/tmp/merge.cpf /net/home/MyIRIS` applies the merge file `/tmp/merge.cpf` to the instance named `MyIRIS`, the active CPF of which is in `/net/home/MyIRIS`. If the merge file and/or target CPF are not specified, environment variables are used if they exist; for more information, see [Reconfigure an Existing Instance Using Configuration Merge](GCMF.md#GCMF_reconfig)

**iris python instname**

Provides direct terminal access to the Python shell by running `##class(%SYS.Python).Shell()`.

> [!NOTE]
> For this command to work you must install Python as described in [Using Embedded Python](GEPYTHON.md).

**iris qall**

Lists the [same information](#GSA_using_instance_control_all) for each instance as **iris all**, except that long lines are truncated to 78 characters plus a terminating tilde (**~**).

**iris qlist [arguments]**

Similar to **iris list**, but with additional information. The output for each instance ([described below](#GSA_using_instance_control_qlist)) is given on a single line, with fields separated by carets (`^`).

Arguments: *instname* — Optionally specify an InterSystems IRIS instance name to display only information about that instance. For example, `iris qlist MyIRIS` displays only information about the MyIRIS instance.

**iris rename instname newname**

Renames the instance.

**iris restart instname [arguments]**

Restarts the instance; equivalent of **iris stop** *instname* **restart**

Arguments: **nofailover** — Specify this optional argument to prevent triggering a mirror failover.

**iris session instname [arguments]**

Opens the [ObjectScript shell](GCLI.md#GCLI_intro) for the instance; equivalent to **iris terminal**.

Arguments: same arguments as **iris terminal**.

**iris sql instname**

Provides direct terminal access to the SQL shell by running `##class(%SQL.Shell).%Go()`

**iris start instname [arguments]**

Starts the instance.

> [!NOTE]
> You may be prompted to start in Emergency Mode; if so, see [Emergency Access](ROARS.md#ROARS_gsecuring_secmgmt_emerg) for more information.

Arguments:

- *full CPF path* — By default, InterSystems IRIS reads certain settings from the `iris.cpf` file located in the *<install-dir>*`/mgr` directory. You may provide the full path to a different `.cpf` file to use instead.
- **nostu** — Starts the specified instance without running `^STU`.

**iris stat instname**

  Retrieves the same system statistics as the **irisstat** utility (see [Monitoring InterSystems IRIS Using the irisstat Utility](GCM.md#GCM_irisstat)).

**iris stop instname [arguments]**

  Shuts down the instance.

  Arguments:

- **restart** — Starts the instance after shutting it down.
- **nofailover** — Specify this optional argument to prevent triggering a mirror failover.
- **quietly** — As the final argument, shuts down the instance without requiring confirmation. (Can also be used to run other *iris* commands noninteractively.)

**iris stopnoshut instname [arguments]**

  Shuts down the named instance without running user shutdown routines, by running **INTNOSHUT^SHUTDOWN**.

> [!NOTE]
> Only the instance owner and `irisusr` can run **INTNOSHUT^SHUTDOWN** without logging in to the Terminal.

  Arguments: **nofailover** — Specify this optional argument to prevent triggering a mirror failover.

**iris terminal instname [arguments]**

  Opens the [ObjectScript shell](GCLI.md#GCLI_intro) for the instance.

  Arguments:

- **-B** — Enables system administrator emergency login (see [Administrator Terminal Session](#GSA_license_update_key_troubleshoot_admin)).
- **-b** *partition_size* — Specifies the maximum partition size (in KB) for the process.
- **"[***label***[+***offset***]]^***routine***"** — Specifies the name of an ObjectScript program to run in user mode. In addition to the specified formats, you can pass parameter lists consisting of string and/or numeric literals, as well as omitted (void) parameters, as follows:
  - `"routine[([parameter-list])]"`
  - `"[label]^routine[([parameter-list])]"`
  - `"##CLASS(package.class).method[([parameter-list])]"`

    where, for example, `parameter-list` is specified in the form `"string` `literal",,-+-000123.45600E+07`, and omitted parameters are passed to the target as `$Data(parameter)=0`.

> [!NOTE]
> Whitespace and shell meta characters must be quoted in an operating-system dependent form.

- **-U** *namespace* — Specifies the login namespace.

> [!NOTE]
> The **-U** argument has no effect if you are starting InterSystems IRIS with a user account whose **Startup Namespace** is specified (see [User Account Properties](#GSA_config_user_accounts)).

  If you escape to the operating system shell from within the [ObjectScript shell](GCLI.md#GCLI_intro) (for example, by entering **!**), do not try to start another **iris terminal** or **iris session** from that escaped shell; because the escaped shell is still part of the original session, doing so typically results in the error `Unable to open principal output device`. Instead, return to the original **iris terminal** or **iris session** (for example, by entering **exit**) before starting a new one.

<a id="GSA_using_instance_control_windows"></a>

### 29.5 The iris Command on Windows

On Windows, you must run the **iris** command from the *install-dir*`\bin` directory (or include the full path with the command).

**iris all**

Lists summary information for all installed instances, one instance per line, as [described below](#GSA_using_instance_control_all).

> [!NOTE]
> If you need complete information, such as for parsing or reporting purposes, use **iris list**.

**iris allw**

Lists the [same information](#GSA_using_instance_control_all) for each instance as **iris all**, without wrapping long field values. Lines longer than 80 characters may result.

**iris console instname [arguments]**

Opens the [ObjectScript shell](GCLI.md#GCLI_intro) command window.

Arguments: Same arguments as **iris terminal**.

**iris force instname**

Use only as a last resort. Forcibly stops the instance, bypassing normal shutdown processes.

**iris help**

Displays the most recent information about the **iris** command.

**iris list [arguments]**

Displays information about the installed InterSystems IRIS instances, as [described below](#GSA_using_instance_control_list).

Arguments: *instname* — Optionally specify an InterSystems IRIS instance name to display only information about that instance. For example, `iris list MyIRIS` displays only information about the MyIRIS instance.

**iris merge instname [arguments]**

Applies a configuration merge file to the instance, updating its CPF (see [Automating Configuration of InterSystems IRIS with Configuration Merge](GCMF.md)).

Arguments: [*merge-file*], [*target-CPF*] — You can optionally specify the location of the merge file to apply, the location of the target CPF (the active CPF for the instance), or both. If the merge file and/or target CPF are not specified, environment variables are used if they exist; for more information, see [Reconfigure an Existing Instance Using Configuration Merge](GCMF.md#GCMF_reconfig).

**iris qlist [arguments]**

Similar to **iris list**, but with additional information. The output for each instance ([described below](#GSA_using_instance_control_qlist)) is given on a single line, with fields separated by carets (`^`).

Arguments: *instname* — Optionally specify an InterSystems IRIS instance name to display only information about that instance. For example, `iris qlist MyIRIS` displays only information about the MyIRIS instance.

**iris restart instname [arguments]**

Starts the instance after shutting it down.

Arguments: **/nofailover** — Specify this optional argument to prevent triggering a mirror failover.

**iris run instname [arguments]**

Runs InterSystems IRIS in [programmer mode](RACS.md#RACS_BreakMode) with no input/output device for [$Principal](RCOS.md#RCOS_vprincipal).

Arguments: Same arguments as **iris terminal**.

**iris runw instname routine [arguments]**

Runs the named InterSystems IRIS routine in [application mode](RACS.md#RACS_BreakMode) with no input/output device for [$Principal](RCOS.md#RCOS_vprincipal). When run from a batch script, the command waits for the InterSystems IRIS process to terminate before returning the exit code from the process.

Arguments: *namespace* — Runs the routine in the specified namespace.

> [!NOTE]
> The *namespace* argument has no effect if you are starting InterSystems IRIS with a user account whose **Startup Namespace** is specified (see [User Account Properties](#GSA_config_user_accounts)).

**iris start instname [arguments]**

Starts the instance.

> [!NOTE]
> You may be prompted to start in “Emergency Mode;” if so, see [Handling Emergency Situations](ROARS.md#ROARS_encrypt_emergency) in the *Encryption Guide* for more information.

Arguments: *full CPF path* — By default, InterSystems IRIS reads certain settings from the `iris.cpf` file located in the *<install-dir>*`/mgr` directory. You may provide the full path to a different `.cpf` file to use instead.

**iris startnostu instname**

Starts the specified instance without running `^STU`.

**iris stop instname [arguments]**

Shuts down the instance.

Arguments: **/nofailover** — Specify this optional argument to prevent triggering a mirror failover.

**iris stopnoshut instname [arguments]**

Shuts down the named instance without running user shutdown routines, by running **INTNOSHUT^SHUTDOWN**.

> [!NOTE]
> Only the instance owner and `irisusr` can run **INTNOSHUT^SHUTDOWN** without logging in to the Terminal.

Arguments: **/nofailover** — Specify this optional argument to prevent triggering a mirror failover.

**iris stopstart instname [arguments]**

Starts the instance after shutting it down.

Arguments: **/nofailover** — Specify this optional argument to prevent triggering a mirror failover.

**iris terminal instname [arguments]**

Opens the InterSystems Terminal (formally the [ObjectScript shell](GCLI.md#GCLI_intro)) for the instance.

Arguments:

- *routine* — Runs the named InterSystems IRIS routine in [application mode](RACS.md#RACS_BreakMode) in the Terminal for [$Principal](RCOS.md#RCOS_vprincipal).
- **"[***label***[+***offset***]]^***routine***"** — Specifies the name of an ObjectScript program to run in user mode. In addition to the specified formats, you can pass parameter lists consisting of string and/or numeric literals, as well as omitted (void) parameters, as follows:
  - `"routine[([parameter-list])]"`
  - `"[label]^routine[([parameter-list])]"`
  - `"##CLASS(package.class).method[([parameter-list])]"`

    where, for example, `parameter-list` is specified in the form `"string` `literal",,-+-000123.45600E+07`, and omitted parameters are passed to the target as `$Data(parameter)=0`.

> [!NOTE]
> Whitespace and shell meta characters must be quoted in an operating-system dependent form.

- *namespace* — Used with *routine*, runs the routine in the indicated namespace.

> [!NOTE]
> The *namespace* has no effect if you are starting InterSystems IRIS with a user account whose **Startup** **Namespace** is specified (see [User Account Properties](#GSA_config_user_accounts)).

<a id="GSA_using_instance_control_details"></a>

### 29.6 iris list, qlist, and all

<a id="GSA_using_instance_control_all"></a>

This topic describes contains additional details about some of the **iris** functions.

**iris all**

Lists the following information about one or more InterSystems IRIS instance:

- Instance status, as follows
  - <blank> (status unavailable, logins disabled)
  - dn (down or has crashed)
  - up (running)
  - st (starting or stopping)
- Instance name

<a id="GSA_using_instance_control_list"></a>

- Product version
- Superserver port number
- Installation directory

**iris list**

  Lists the following information about one or more InterSystems IRIS instances:

- Instance name (and installation type)
- Installation directory
- Product version
- Data directory—This phrase refers to the directory that stores the persistent data for the instance (specifically the `mgr` and other directories). For an instance installed from a kit, this is the same as the installation directory. For a container-based instance, see [Durable %SYS for Persistent Instance Data](ADOCK_iris_durable.md).
- Pathname of the current [Configuration Parameter File](RACS.md#RACS_cpf)
- Instance status, as follows
  - running
  - down
  - starting or stopping
  - incomplete start or stop, logins disabled
- Superserver port numbers
- Product name
- Mirror member type and status (if a mirror member) (see `%SYSTEM.Mirror.GetMemberType()` and `%SYSTEM.Mirror.GetMemberStatus()`)

<a id="GSA_using_instance_control_qlist"></a>

**iris qlist**

  Outputs the following information on a single line, separated by carets (`^`), for one or more InterSystems IRIS instance:

1. Instance name
2. Installation directory
3. Product version
4. Instance status
5. Pathname of the current [Configuration Parameter File](RACS.md#RACS_cpf), relative to the installation directory. Windows systems instead show the full path.
6. Superserver port number
7. Web server port number
8. JDBC Gateway port number
9. Instance’s system health state, if running (always blank on Windows)

  10. Product name

  11. Mirror member type (if a mirror member)

  12. Mirror status (if a mirror member)

  13. Data directory—This phrase refers to the directory that stores the persistent data for the instance (specifically

  the `mgr` and other directories). For an instance installed from a kit, this is the same as the installation directory. For a container-based instance, see [Durable %SYS for Persistent Instance Data](ADOCK_iris_durable.md).

  14. List of superserver port numbers

<a id="GSA_using_instance_multi"></a>

### 29.7 Configuring Multiple Instances

You can install and simultaneously run multiple instances of InterSystems IRIS on a single machine. Install InterSystems IRIS as for a single installation, giving each instance a unique name, a unique installation directory, and a unique port number for the superserver, web server, and Telnet.

The special considerations for multiple instances are:

- Installing multiple instances is limited by components where only one exists on a system. For example, typically there is only one web server on a system; and as such, the InterSystems IRIS installation configures the Web Gateway for the most recent installation. InterSystems IRIS client components stored in the registry encounter the same issue. InterSystems IRIS stores its ODBC driver in the registry using one name for each. Currently, the last installation updates these components to point to the last instance installed.

  InterSystems makes an effort to move common components to a common directory that can be shared across InterSystems IRIS instances.

- Multiple instances can share the same multiserver key, but if they do, they must use the same license server or set of license servers. Each system running an instance of InterSystems IRIS under the auspices of one or more license servers must have a local copy of the authorizing license key file installed in every instance.
- Multiple instances can be networked.
- Protection is included against simultaneous database use (that is, each instance must have its own databases and cannot access or modify another instance’s databases).
- Additional consideration should be given for routing requests to specific instances when multiple instances are configured. For details on this, see [Target Applications on Multiple InterSystems IRIS Servers](GCGI.md#GCGI_remote_csp_multi).
- Each instance must have unique port numbers. See the next section for information on how to [Set Port Numbers](#GSA_using_instance_port_numbers).

<a id="GSA_using_instance_port_numbers"></a>

#### 29.7.1 Set Port Numbers

For a standard, single instance of InterSystems IRIS, the superserver port number is `1972` by default. For multiple instances of InterSystems IRIS on a single machine, each must have a unique superserver port number. During installation, subsequent instances are assigned a port if you choose to set it automatically, or you can manually enter port numbers during the installation.

You most likely do not need to change the superserver port numbers because of the way the InterSystems IRIS installation assigns them. You can change the superserver port value after installation from the **Memory and Startup** page (**System** **Administration** > **Configuration** > **System Configuration** > **Memory and Startup**) of the Management Portal.

You do need to assign each instance a unique Telnet port number. You can change the Telnet port values after installation from the **Startup Settings** page (**System Administration** > **Configuration** > **Additional Settings** > **Startup**) and the **Telnet Settings** page (**System Administration** > **Configuration** > **Device Settings** > **Telnet Settings**), respectively, of the Management Portal.

<a id="GSA_thirdparty"></a>

## Appendix A: Configuring Third-Party Software to Work in Conjunction with InterSystems Products

InterSystems products often run in environments alongside other providers, where interactions between our products and such tools can have deleterious effects. InterSystems guidance about optimal, reliable configurations for deployment presume that our products can be deployed without interference from third-party tools. For instance, InterSystems has observed that software for security, system monitoring, or virus scanning may impact the installation, performance, and functionality of our products. This is particularly true for tools, such as virus scanners, that directly interact with files that are part of or are used by InterSystems products.

InterSystems understands that customers face business, compliance, and other requirements that impact decisions about what software runs in a given environment and how such software is configured.

Virus scanner considerations:

1. To deliver virus-checked software, InterSystems products are delivered out of a sanitized environment to our customers, and InterSystems provides a checksum for verification.
2. Scanners may report false positives for InterSystems products during installation or at runtime. InterSystems has no control over the findings of third-party security products like virus scanners. Please consult with the vendor of the product you are using for documentation details and guidance.
3. It is possible that scanners may detect false positives for virus patterns on InterSystems processes, and they may respond with actions such as file isolation or even deletion. These actions can have potentially catastrophic impact, especially if performed while the instance is running. Files that are modified rapidly, such as databases, journals, etc., have a higher probability of presenting such patterns.
4. Near constant or very high frequency scans on large files (such as databases) very likely will have a considerable impact on the overall performance of InterSystems products.
5. In accordance with your own risk assessments, you may wish to adjust scanning for the following files and directories:
  - The WIJ file and the directory containing the WIJ file; this directory varies based on configuration settings. See the “[Write Image Journaling and Recovery](GCDI.md#GCDI_wij)” page.
  - All database files (.DAT) and directories containing database files; these vary based on configuration settings. See the “[Configuring Databases](#GSA_config_database)” page.
    - Any directory in which journal files are stored or processed; this directory varies based on configuration settings. See the “[Journaling](GCDI.md#GCDI_journal)” page.
  - Any other file or directory that is actively required for InterSystems IRIS® data platform to function; again, these

    vary based on configuration settings. Examples include the alternate journal directory (as described on the “[Journaling](GCDI.md#GCDI_journal)” page), or any directory being used by a business service or production.

Long-term or permanent exclusions of files from virus scanners might increase the risk of getting “infected.”

> [!CAUTION]
> EXCLUDING ITEMS FROM MALWARE SCANS MAY INTRODUCE VULNERABILITIES INTO PROTECTED DEVICES AND APPLICATIONS. THE CLIENT ASSUMES ALL RESPONSIBILITY FOR CONFIGURING MALWARE PROTECTION.

<a id="GSA_feature_tracker"></a>

## Appendix B: Feature Tracker Collects Usage Statistics

As part of ongoing efforts by InterSystems to improve its products in line with customer needs, InterSystems includes a software utility in InterSystems IRIS® data platform called Feature Tracker, which gathers statistics on software module usage. This topic describes Feature Tracker.

<a id="GSA_feature_tracker_why"></a>

### B.1 Why InterSystems Gathers Statistics

The statistics gathered by Feature Tracker record whether or not software modules are present and used in a given InterSystems IRIS instance. Feature Tracker sends this information to InterSystems weekly via https. These statistics help InterSystems plan development and support.

The information gathered does not include any application data.

<a id="GSA_feature_tracker_logs"></a>

### B.2 Where Logs Are

If InterSystems IRIS is successful in sending data, it updates the file `FeatureTracker.log` in the *<installdir>*`\mgr` directory. This file contains a JSON-format copy of the data that was sent. Each entry has the following form:

```
"FT.<feature>":<value>,
```

If InterSystems IRIS is unable to send the data, it tries several more times. If it is still unsuccessful, it stops trying and tries again at the next regularly schedule time.

InterSystems IRIS updates the messages log file (`messages.log`) with both successful and unsuccessful attempts. An entry showing a successful send has the following form:

```
mm/dd/yy-hh:mm:ss 0 %SYS.Task.FeatureTracker transferred data to ats.intersystems.com
```

An entry showing an unsuccessful attempt to send has the following form:

```
mm/dd/yy-hh:mm:ss 1 %SYS.Task.FeatureTracker failed to transfer data
```

Transmitted data includes an encoded license key and host name, as well as the instance GUID.

<a id="GSA_feature_tracker_stats"></a>

### B.3 What Statistics are Gathered

Feature Tracker logs whether the following software features are enabled:

- BitTrakCare
- BI User (Runtime) and BI Development
- C-Type License
- ExtremeNoUserLimit
- Healthshare, Healthshare Foundation
- IPNeutral
- Web License

Feature Tracker also logs the following information:

- Database (DB) Encryption: Whether it is enabled, and number of mounted encrypted databases available at snapshot time
- Mirroring: Whether this instance is connected to a mirror, number of failover members, number and type of async members, and number of mirror sets each async member is a member of
- System: Authorization, InterSystems IRIS version, operating system, host name, instance name, instance ID, and order ID
- Interoperability Usage Metrics: Number of unique interfaces, number of interoperability messages sent and received, and the impact of interoperability messages on the database size

<a id="GSA_feature_tracker_turnoffon"></a>

### B.4 How to Deactivate Feature Tracker

Feature Tracker is enabled by default. You can deactivate it to prevent it from sending data to InterSystems (though it will still collect the data). To deactivate Feature Tracker, use the Task Manager as follows:

1. In the Management Portal, select **System Operation** > **Task Manager** > **Task Schedule**.
2. Locate the Feature Tracker line and select **Feature Tracker**.
3. On the displayed task detail page, select **Suspend**.
4. Answer the question `Do you want to reschedule task when task is supposed to run?` as appropriate.
5. Select **Perform this action now** to suspend the task.

If you upgrade InterSystems IRIS, the upgrade preserves the state of Feature Tracker. If the task was scheduled before the upgrade, it remains scheduled, and if the task was suspended, it remains suspended.

<a id="GSA_cspappdef"></a>

## Appendix C: Configuring a CSP-Based Web Application

You can use the same Management Portal pages (and the same APIs) to configure [CSP-based](GCSP.md#GCSP_intro) web applications as you do for other [applications](GAUTHZ.md#GAUTHZ_apps). This page primarily discusses the settings that are specific to CSP-based applications.

To configure a CSP-based web application:

1. Follow the instructions in [Create and Edit Applications](#GSA_manage_applications_createedit) to display the application definition (creating it first if needed).
2. For the **General** tab, use the information below to define the web application.
3. For the other parts of the application definition, see [Create and Edit Applications](#GSA_manage_applications_createedit).
4. Ensure that the Web Gateway configuration is also updated to provide access to this web application. (For background, see [Components of a CSP-Based Web Application](GCSP.md#GCSP_intro_components).)

<a id="GSA_cspappdef_general"></a>

### C.1 General Settings for a CSP-Based Web Application

For a [CSP-based](GCSP.md#GCSP_intro) web application, specify values in the initial section of the **General** tab as follows:

**Name**

Specifies the identifier for the application. The name must include a leading slash (`/`), such as in the `/myorg/myapp` application.

For information on reserved names, see [Create and Edit Applications](GAUTHZ.md#GAUTHZ_apps_createedit).

**Description**

Specifies a text description of the application.

**Namespace**

Specifies the namespace where this application runs. When you select a different namespace, the dialog immediately displays the default application for that namespace to the right of this drop-down menu.

**Namespace Default Application**

Specifies whether the application is the default application for this namespace. The `%System.CSP.GetDefaultApp()` method returns the default application for the namespace. InterSystems IRIS® data platform import functions (which require [`%Development_CodeModify:USE`](#GSA_using_resources_admindev_dev)), such as $system.OBJ.Load() or $system.OBJ.ImportDir(), use the default application when importing a page without an associated application.

**Enable Application**

Specifies whether the application is available for use. When enabled, an application is available, subject to user authentication and authorization; when disabled, it is not available.

**Enable REST or CSP/ZEN**

Select **CSP/ZEN**.

**Analytics**

Specifies whether to enable use of Business Intelligence and [Natural Language Processing](GIKNOW.md) within this application.

**Inbound Web Services**

Specifies whether to serve [SOAP](GSOAP.md) requests from within this application. Uncheck to disable.

**Prevent login CSRF attack**

Specifies whether the application automatically prevents Cross-Site Request Forgery (CSRF) attacks. InterSystems recommends that you enable this option for all new applications; it is also recommended for all existing applications except if there is code that programmatically requests pages from the application.

<a id="GSA_cspappdef_security"></a>

### C.2 Security Settings

For a [CSP-based](GCSP.md#GCSP_intro) web application, specify security settings as follows:

**Resource Required**

A [resource](GAUTHZ.md#GAUTHZ_rsrcs_about) for which users must have the Use permission so they can run the application.

Note that you can also specify [required resources](GCSP.md#GCSP_access) within CSP page classes. Both mechanisms are applied.

**Group by ID**

For use by [By-ID groups](GCSP.md#GCSP_authshare_byid) to enable you to [share authentication](GCSP.md#GCSP_authshare) across multiple web applications. Enter a group name for this application to share authentication privileges with all other applications with this group name.

**Allowed Authentication Methods**

The application’s supported [authentication](GAUTHN.md) mechanisms, from the set of defined mechanisms.

**Permitted Classes**

Specify classes whose methods can be executed within this application. There are three ways to do this:

- Use an [ObjectScript match pattern](RCOS.md#RCOS_op_pattern). Example: `1"myclass".3N` allows `myclass123.cls` to run in this application, but not `myclassxy.cls`
- Use an ObjectScript expression that evaluates to a boolean, prefixed with @. The requested class name is passed as a variable named *class*. Example: `@class = "PermittedClasses.PermittedPage"`
- Use a call to a class method (can also use @syntax). Example: `##class(MyPackage).CheckClassIsPermitted(class)`

  See also [Enabling Application Access to %CSP Pages](#GSA_cspappdef_details).

<a id="GSA_cspappdef_session"></a>

### C.3 Session Settings

For a [CSP-based](GCSP.md#GCSP_intro) web application, specify **Session Settings** as follows:

**Session Timeout**

The default session timeout in seconds. You can [override this value](GCSP.md#GCSP_sessionend_timeout_progset) programmatically.

Note that a user moves from one web application to another during a session, the timeout period is still controlled by the first web application used during the session. For example, if a session starts out in Web Application A, with a default timeout of 900 seconds, and then moves into Web Application B, which has a default timeout of 1800 seconds, the session still times out after 900 seconds. In such a case, you may want to define a [session event class](GCSP.md#GCSP_session_eventclass) to update the session timeout.

**Event Class**

The default name of the class that [handles web application events](GCSP.md#GCSP_session_eventclass), such as a timeout or session termination.

**Use Cookie for Session**

Whether or not the application tracks the browser session by using a cookie. Choices are:

- **Always** — *Default*. Always use a cookie to track the browser session.
- **Never** — Never use a cookie to track the browser session.
- **Autodetect** — Use a cookie to track the browser session unless the client browser has disabled them. If the user has disabled cookies, the application uses URL rewriting to track the browser session.

  Note that this option does not set whether the [application uses cookies](GCSP.md#GCSP_cookies); rather, it controls *how the application* *manages sessions*, subject to the user’s preferences. Further, even with values of **Always** or **Autodetect**, an application uses cookies only if it contains [specific code](GCSP.md#GCSP_cookies) to do so.

**Session Cookie Path**

  The portion of the URL that the browser uses to send the session cookie back to InterSystems IRIS for this application. If you do not specify a value for this field, the application uses the value of the **Name** field with leading and following slashes as its default scope. Hence, for an application named `myapp`, specifying no value here means that `/myapp/` is the scope.

  The application only sends the cookie for pages within the specified scope. If you restrict the scope to pages required by a single web application, this prevents other web applications on this machine from using this session cookie; it also prevents any other web application on this web server from seeing the cookie.

  Note that a primary application and its subapplications can have different security settings while simultaneously sharing a session cookie (if they all use the primary application’s path).

**Session Cookie Scope**

  Controls the default value of the [SameSite attribute](#GSA_cspappdef_samesite) for session cookies.

**User Cookie Scope**

  Controls the default value of the [SameSite attribute](#GSA_cspappdef_samesite) for [application-specific cookies](GCSP.md#GCSP_cookies).

<a id="GSA_cspappdef_samesite"></a>

#### C.3.1 About the SameSite Attribute

The `SameSite` attribute determines how an application handles cookies in relation to third-party applications (aka *cross-**site requests*). `SameSite` can have a value of:

- **None** — The application sends cookies with cross-site requests. If `SameSite` has a value of **None**, the web application will require clients to use HTTPS connections.
- **Lax** — The application sends cookies with safe, top-level cross-site navigation.
- **Strict** — The application does not send cookies with cross-site requests. (This is the default for system web applications and new or upgraded user applications.)

You can [programmatically override](GCSP.md#GCSP_cookies_samesite) this attribute within the CSP page classes.

The SameSite attribute is part of an initiative from the [IETF](https://www.ietf.org/) and is addressed in several of their documents.

<a id="GSA_cspappdef_file"></a>

### C.4 CSP File Settings

The CSP server can serve static files in addition to passing back content generated by the CSP pages. For a [CSP-based](GCSP.md#GCSP_intro) web application, the **CSP File Settings** control how the CSP server handles static files. Also see [How the CSP Server Handles Static Files](#GSA_cspappdef_static_files).

You can use a traditional configuration of serving static pages from the web server. (In this case, the settings described here are irrelevant.) This may be preferable in certain situations. For example, if you have a system where one web server serves multiple remote InterSystems IRIS instances, it may be more efficient to serve those files from a common location local to the web server machine.

Note, however, that configuring the web server to serve static files may cause problems: for example, if the common web server serves different versions of InterSystems IRIS, the web server may encounter a conflict between two different versions of the same file (for example, hyperevent broker components). Such conflicts do not occur when each CSP server handles static content for its own applications. Additionally, if you have configured the web server itself to serve static files, you must make sure that the static content is present on every single web server in your system.

**Serve Files**

Controls whether to serve static files from the directory specified by **Physical Path**.

- **No** — Never serve files from this application path.
- **Always** — *Default*. Always serve files from this application path and ignore the CSP security setting for this path for static files. This is the default for new applications; it is backward compatible with applications that previously had static files served from the web server.
- **Always and cached** — Always serve files from this application path and allow the Web Gateway to cache these files to avoid having to request them from InterSystems IRIS. This is the mode that deployed applications are expected to use.
- **Use InterSystems security** — If a user has permission to view a dynamically generated page in this application, then the user can also view static files.

  If a user does not have permission to view a page, then, by default, the user sees a `404 page not found` message. To customize this behavior, see [Creating a Custom CSP Login Page](GCSP.md#GCSP_access_loginpage).

**Serve Files Timeout**

  Specifies the length of time for which the browser should cache static files (in seconds). Default is 3600.

**Physical Path**

  The directory on the InterSystems IRIS server from which to serve files for this web application. The path is relative to the *install-dir*`/csp/` directory.

Ignore the options **Package Name**, **Default Superclass**, **Recurse**, **Auto Compile**, and **Lock CSP Name**, which apply only to [tag-based development](GCSP.md#GCSP_page_legacy). (If needed, see [Editing a CSP Application: The General Tab](https://docs.intersystems.com/latest/csp/docbook/DocBook.UI.Page.cls?KEY=GCAS_apps#GCAS_apps_edit_genlweb) in the Caché/Ensemble documentation.)

<a id="GSA_cspappdef_custompage"></a>

### C.5 Custom Pages

For a [CSP-based](GCSP.md#GCSP_intro) web application, specify **Custom Pages** as follows:

**Login Page**

Optionally specifies the name of a CSP page class, which may be prefixed with the full web application path. For example: `/csp/user/MyApp.LoginPage.cls`

Usually, the login page is loaded before the user has logged in to InterSystems IRIS, so the requesting process runs under the `CSPSystem` user (or whatever user connects the CSP Gateway to InterSystems IRIS). As a result, the `CSPSystem` user must have sufficient privileges to load and run the code in the login page, which generally requires READ permissions on the resource protecting the database in which the login page is located.

**Change Password Page**

Optionally specifies the name of the page class to use when changing password.

**Custom Error Page**

Optionally specifies the name of a [CSP error page class](GCSP.md#GCSP_errors) to display if an error occurs when generating a page within this application.

<a id="GSA_cspappdef_details"></a>

### C.6 Enabling Access to Pages and Classes

The following rules govern access to pages and classes from within a web application:

- By default, a user application is allowed to access the following pages:
  - Pages of the `/csp/sys/` application and all of its subapplications are allowed.
  - Pages of the `/isc/studio/templates/` and `/isc/studio/usertemplates/` applications are allowed.
- By default, a user application is allowed to access all non-% classes in the current namespace.
- A user application can also access the following classes:
  - `%CSP.Broker`, `%CSP.StreamServer`, `%CSP.Login`, `%CSP.PasswordChange`, `%CSP.PageLookup` are allowed.
  - (If the web application is enabled for interoperability or analytics) `%ZEN.SVGComponent.svgPage` and `%ZEN.Dialog.*` are allowed, with the following additional conditions:
    - All other %ZEN.* classes are *not* allowed.
    - All other %Z* classes *are* allowed.

If the web application is not enabled for interoperability or analytics, the application cannot access any %ZEN.* classes.

  - All %z* classes are allowed.

Checking for allowed classes is performed in addition to checking the setting in the web application.

To configure a web application's access to percent classes, create a percent-class access rule.

To create a percent-class access rule with the Management Portal:

1. Navigate to **System Administration** > **Security** > **Web Applications**
2. Select your web application.
3. In the **Percent Class Access** tab, set the following options:
  - **Type**: Controls whether the rule applies to the application's access to just the specified class (**AllowClass**) or all classes that contain the specified prefix (**AllowPrefix**). These options are explained in detail in the following sections.
  - **Class name**: The prefix or [fully qualified name](GOBJ.md#GOBJ_classes_intro) of the class to give the application access to.
  - **Allow access**: Whether to give the application access to the specified class or package.
  - **Add this same access to ALL applications**: Whether to apply the rule for all applications.

To create a percent-class access rule with the `^SECURITY` routine:

1. From the `%SYS` namespace, run the `^SECURITY` routine:

  ```
  %SYS>do ^SECURITY
  ```

2. Choose options 5, 1, 8, and 1 to enter the percent-class access rule prompt.
3. Follow the prompts, specifying the following information:
  - `Application?`: The name of the application.
  - `Allow type?`: Whether the rule applies to the application's ability to access a particular class (`AllowClass`) or all classes that contain the specified prefix (`AllowPrefix`). These options are explained in detail in the following sections.
  - `Class or package name?`: The prefix or [fully qualified name](GOBJ.md#GOBJ_classes_intro) of the class to give the application access to.
  - `Allow Access?`: Whether to give the application access to the specified class or package.

> [!IMPORTANT]
> Checking is done by applying the default rules first, then the percent-class access rules in the order listed.

    Also, each keyword can be invoked more than once. This means that you can make an entire package accessible, and then restrict access to one class in that package.

<a id="GSA_cspappdef_details_allowclass"></a>

#### C.6.1 AllowClass

If your application relies on invoking a particular class, use the **AllowClass** option in a [percent-class access rule](GCSP.md#GCSP_appdef_details) to make that class available.

> [!IMPORTANT]
> If your application relies on invoking any class other than those listed as *allowed* at the beginning of [Enabling Application Access to %CSP Pages](#GSA_cspappdef_details), it could potentially be unsafe to use. InterSystems recommends that you determine if calling this class is required, and perform a risk assessment for your deployment, so that you understand the implications of making the class available.

For example, to enable the `/csp/webapps` application to use the class `%User.Page`, you would set the following options:

- **Type**: **AllowClass**
- **Class name**: `%User.Page`
- **Allow access**: True (box selected)
- **Add this same access to ALL applications**: False (box cleared)

Similarly, to enable the `/csp/myapp` application to use all classes in the `%User` package except for the `%User.Other` class, you would create the following two rules:

- **Type**: **AllowClass**
- **Class name**: `%User`
- **Allow access**: True (box selected)
- **Add this same access to ALL applications**: False (box cleared)
- **Type**: **AllowClass**
- **Class name**: `%User.Other`
- **Allow access**: False (box cleared)
- **Add this same access to ALL applications**: False (box cleared)

<a id="GSA_cspappdef_details_allowprefix"></a>

#### C.6.2 AllowPrefix

If your application relies on invoking multiple classes or packages that begin with the same set of characters, use the **AllowPrefix** option in a [percent-class access rule](GCSP.md#GCSP_appdef_details).

> [!IMPORTANT]
> If your application relies on invoking any class other than those listed above, it could potentially be unsafe to use. InterSystems recommends that you determine if calling this class is required, and perform a risk assessment for your deployment, so that you understand the implications of making the class available.

For example, to enable the `/csp/webapps` application to invoke the entire `MyApp` package. The prefix `MyApp.` includes a `.` (period), which gives the application access to `MyApp.Utils` and `MyApp.UnitTests`, but denies access to `MyAppUtils`:

- **Type**: **AllowPrefix**
- **Class name**: `MyApp.`
- **Allow access**: True (box selected)
- **Add this same access to ALL applications**: False (box cleared)

For another example, suppose that the `/csp/myapp` application should be able to access all classes in the `%MyPkg` package except for the class `%MyPkg.Class1`. In that case, you would create the following two rules:

- **Type**: **AllowPrefix**
- **Class name**: `%MyPkg.`
- **Allow access**: True (box selected)
- **Add this same access to ALL applications**: False (box cleared)
- **Type**: **AllowClass**
- **Class name**: `%MyPkg.Class1.`
- **Allow access**: False (box cleared)
- **Add this same access to ALL applications**: False (box cleared)

<a id="GSA_cspappdef_details_allowpercent"></a>

#### C.6.3 Allowing Percent Class Access

If a particular application relies on invoking the packages that begin with the % (percent) character generally, you can create an `AllowClass` or `AllowPrefix` rule.

> [!IMPORTANT]
> If your application relies on invoking any class other than those listed above, it could potentially be unsafe to use. InterSystems recommends that you determine if calling this class is required, and perform a risk assessment for your deployment, so that you understand the implications of making the class available.

Alternatively, if you need all your web applications to have access to all packages that begin with the % character, go to **System** > **Security Management** > **System-wide Security Parameters** and enable **Allow web applications to call % classes**.

<a id="GSA_cspappdef_static_files"></a>

### C.7 How the CSP Server Handles Static Files

For a web application that is [configured to serve static files](#GSA_cspappdef_file), the [CSP server](GCSP.md#GCSP_intro_components) — specifically its Stream Server component — processes static files. It uses the file extension to determine:

- The file type (the MIME type)
- Whether the file is a binary file
- The character encoding of the file (if applicable)

For JavaScript files, the Stream Server determines the character encoding in a manner consistent with major web servers, described below. You can override the default behavior if needed.

<a id="GSA_cspappdef_static_files_encoding"></a>

#### C.7.1 Character Encoding of JavaScript Files

The modern convention is for all JavaScript files to be marked as Content-Type of `application/javascript`. With JavaScript files marked this way:

- If a file contains a BOM (byte-order mark), the browser automatically detects this and uses the correct character set to read it.
- If the file does not contain a BOM, then the browser assumes the file is UTF-8.

If you need to override this behavior to specify a character set for JavaScript files, set the global *^%SYS("CSP","MimeFileClassify","JS")* to the list value **$listbuild(contenttype, binary, charset)**. For example,

```objectscript
 Set list=$listbuild("text/javascript", 0 ,"ISO-8859-1")
 Set ^%SYS("CSP", "MimeFileClassify", "JS") = list
```

This sets the older content-type and uses the ISO-8859-1 character set. Also, if the default InterSystems IRIS [translate table](RCOS.md#RCOS_translationtables) is defined to be something other than an empty string or if the global node *^%SYS("CSP","DefaultFileCharset")* is set to a null value, InterSystems IRIS will use this character set for all JavaScript and other text files. By default, neither of these global nodes are set.
