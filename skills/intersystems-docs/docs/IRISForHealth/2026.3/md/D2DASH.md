---
id: D2DASH
title: Creating Dashboards
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 150
source_pdf: PDF/pdfs.zip!pdfs/pdfs/D2DASH.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=D2DASH"
generated_by: pdf2md.py 1.0.0
---

# Creating Dashboards

## Contents

- [1 Introduction to Dashboards](#1-introduction-to-dashboards)
  - [1.1 Displaying Business Intelligence Dashboards](#D2DASH_intro_accessing)
  - [1.2 About Dashboards](#D2DASH_intro_dashboards)
  - [1.3 Location of Dashboard Definitions](#D2DASH_intro_dashboard_def)
- [2 Creating and Modifying Dashboards](#2-creating-and-modifying-dashboards)
  - [2.1 Introduction to the Autosave Feature](#D2DASH_autosave)
  - [2.2 Creating a Dashboard](#D2DASH_dashboard_creating)
  - [2.3 Modifying Dashboard Settings](#D2DASH_dashboard_editor)
  - [2.4 Adding a Widget to a Dashboard](#D2DASH_dashboard_widget_adding)
  - [2.5 Overview of Widget Types](#D2DASH_dashboard_widget_overview)
    - [2.5.1 Widget Types and Subtypes](#251-widget-types-and-subtypes)
    - [2.5.2 Comparison of Widget Types](#D2DASH_dashboard_widget_types_comparison)
  - [2.6 Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring)
    - [2.6.1 Toolbar Settings](#D2DASH_dashboard_widget_reconfiguring_toolbar)
    - [2.6.2 Sidebar Settings](#D2DASH_dashboard_widget_reconfiguring_sidebar)
  - [2.7 Specifying the Data Source for a Widget](#D2DASH_dashboard_widget_data_source)
    - [2.7.1 Names of Data Sources](#D2DASH_dashboard_data_source_names)
    - [2.7.2 Kinds of Data Sources](#D2DASH_dashboard_data_source_kinds)
    - [2.7.3 Linked Widgets](#D2DASH_dashboard_widgets_linked)
  - [2.8 Saving a Widget to the Widget Catalog](#D2DASH_dashboard_widget_saving_to_lib)
  - [2.9 Removing a Widget from a Dashboard](#D2DASH_dashboard_widget_removing)
  - [2.10 Clearing the Autosave State of a Dashboard](#D2DASH_autosave_clear)
  - [2.11 Saving a Dashboard](#D2DASH_dashboard_saving)
  - [2.12 Copying a Dashboard](#D2DASH_dashboard_copying)
  - [2.13 Deleting a Dashboard](#D2DASH_dashboard_deleting)
    - [2.13.1 Deleting a Dashboard in the User Portal](#D2DASH_dashboard_deleting_user_portal)
- [3 Specifying Common Widget Options](#3-specifying-common-widget-options)
  - [3.1 Customizing Print Settings for a Widget](#D2DASH_widget_print_settings)
    - [3.1.1 Requirements for Printing](#D2DASH_widget_print_req)
    - [3.1.2 Special Options for the Title and Subtitle](#D2DASH_widget_print_settings_title_tokens)
    - [3.1.3 Listing Settings](#D2DASH_widget_print_listing_settings)
    - [3.1.4 Filter Settings](#D2DASH_widget_print_filter_settings)
  - [3.2 Adding Widget Properties](#D2DASH_widget_properties)
  - [3.3 Managing Widget Properties](#D2DASH_widget_properties_manage)
  - [3.4 Specifying Numeric Format Strings](#D2DASH_widget_formatString)
    - [3.4.1 Selecting a Format String](#D2DASH_widget_formatString_selecting)
    - [3.4.2 Typing a Numeric Format String](#D2DASH_widget_formatString_typing)
    - [3.4.3 Localization of Numeric Separators](#D2DASH_widget_localize_number)
  - [3.5 Specifying Table Text Styles](#D2DASH_widget_text_style)
  - [3.6 Specifying Chart Text Styles](#D2DASH_widget_chart_text_style)
  - [3.7 Specifying Line Styles](#D2DASH_widget_line_style)
- [4 Adding Pivot Table Widgets](#4-adding-pivot-table-widgets)
  - [4.1 Adding a Pivot Table Widget](#D2DASH_pivot_adding)
  - [4.2 Specifying Widget Settings for a Pivot Table Widget](#D2DASH_pivot_behavior)
  - [4.3 Customizing the Columns (When Displaying a KPI)](#D2DASH_pivot_properties_kpi)
  - [4.4 Displaying a Listing in a Pivot Table Widget](#D2DASH_pivot_listing)
  - [4.5 Customizing the Appearance of a Pivot Table](#D2DASH_pivot_style)
    - [4.5.1 Size and Appearance Options](#D2DASH_pivot_size_and_appearance)
    - [4.5.2 Color and Style Options](#D2DASH_pivot_color_and_style)
  - [4.6 Removing a Pivot Table Redefinition](#D2DASH_pivot_restoring)
- [5 Adding Chart Widgets](#5-adding-chart-widgets)
  - [5.1 Adding a Chart Widget](#D2DASH_chart_adding)
  - [5.2 Customizing the Chart Type](#D2DASH_chart_type_customizing)
  - [5.3 Chart Requirements](#D2DASH_chart_requirements)
  - [5.4 Available Chart Types](#D2DASH_chart_types)
    - [5.4.1 Bar and Column Charts](#D2DASH_chart_types_bar)
    - [5.4.2 Line and Area Charts](#D2DASH_chart_types_line_and_area)
    - [5.4.3 Combo Charts](#D2DASH_chart_types_combo)
    - [5.4.4 High Low Charts](#D2DASH_chart_types_high_low)
    - [5.4.5 Pie Charts](#D2DASH_chart_types_pie)
    - [5.4.6 X/Y Charts](#D2DASH_chart_types_xy)
    - [5.4.7 Bubble Charts](#D2DASH_chart_types_bubble)
    - [5.4.8 Time Charts](#D2DASH_chart_types_time)
    - [5.4.9 Tree Maps](#D2DASH_chart_types_tree_map)
    - [5.4.10 Bullseye Charts](#D2DASH_chart_types_bullseye)
    - [5.4.11 Swirl Charts](#D2DASH_chart_types_swirl)
  - [5.5 Displaying a Production Business Metric](#D2DASH_chart_types_for_ens_bus_metrics)
- [6 Customizing the Appearance of a Chart Widget](#6-customizing-the-appearance-of-a-chart-widget)
  - [6.1 Size and Appearance Options](#D2DASH_chart_options_size_and_appearance)
  - [6.2 Title and Label Options](#D2DASH_chart_options_titles_and_labels)
  - [6.3 No Data Warning](#D2DASH_chart_options_nodata)
  - [6.4 Color and Style Options](#D2DASH_chart_options_colors_and_style)
  - [6.5 x-Axis Options](#D2DASH_chart_options_x_axis)
  - [6.6 y-Axis or Axes Options](#D2DASH_chart_options_y_axis)
  - [6.7 Series Detail Options](#D2DASH_chart_options_series_details)
  - [6.8 Chart Legend Options](#D2DASH_chart_options_chart_legend)
- [7 Adding Meter Widgets](#7-adding-meter-widgets)
  - [7.1 Adding a Meter Widget](#D2DASH_meter_adding)
    - [7.1.1 Data Sources, Properties, and Meters](#D2DASH_meter_properties)
  - [7.2 Specifying Widget Settings for a Meter](#D2DASH_meter_behavior)
  - [7.3 Meter Types](#D2DASH_meter_types)
  - [7.4 Basic Meter Options](#D2DASH_meter_options)
  - [7.5 Customizing Speedometers](#D2DASH_meter_speedometer)
  - [7.6 Customizing Text Meters](#D2DASH_meter_text)
  - [7.7 Customizing Fuel Gauges](#D2DASH_meter_fuel_gauge)
  - [7.8 Customizing Traffic Lights](#D2DASH_meter_traffic_light)
  - [7.9 Customizing Light Bars](#D2DASH_meter_light_bar)
  - [7.10 Customizing Smiley Faces](#D2DASH_meter_smiley)
- [8 Adding Scorecard Widgets](#8-adding-scorecard-widgets)
  - [8.1 Overview of Scorecards](#D2DASH_scorecard_overview)
    - [8.1.1 One-Measure Pivot Tables in Scorecards](#D2DASH_scorecard_onemeasure_in_sc)
  - [8.2 Adding a Scorecard Widget](#D2DASH_scorecard_adding)
  - [8.3 Specifying Widget Settings for a Scorecard](#D2DASH_scorecard_behavior)
  - [8.4 Adding Columns](#D2DASH_scorecard_properties)
  - [8.5 Configuring a Scorecard Column](#D2DASH_scorecard_properties_config)
  - [8.6 Specifying a Scorecard Formula](#D2DASH_scorecard_formulas)
  - [8.7 Configuring a Column of Row Numbers](#D2DASH_scorecard_properties_itemnos)
  - [8.8 Configuring a Column of Row Labels](#D2DASH_scorecard_properties_labels)
  - [8.9 Configuring a Column of Values](#D2DASH_scorecard_properties_values)
  - [8.10 Configuring Trend Lines and Trend Bars](#D2DASH_scorecard_properties_trend_lines)
  - [8.11 Configuring Plot Boxes](#D2DASH_scorecard_properties_plotbox)
  - [8.12 Configuring Arrows](#D2DASH_scorecard_properties_arrow)
  - [8.13 Configuring Lamps](#D2DASH_scorecard_properties_lamp)
  - [8.14 Customizing the Appearance of a Scorecard Widget](#D2DASH_scorecard_options)
    - [8.14.1 Size & Appearance Options](#D2DASH_scorecard_options_size_and_appearance)
    - [8.14.2 Title Options](#D2DASH_scorecard_options_titles)
    - [8.14.3 Colors & Style Options](#D2DASH_scorecard_options_colors_and_style)
- [9 Adding Other Widgets](#9-adding-other-widgets)
  - [9.1 Adding a Calendar Widget](#D2DASH_widgother_calendar)
  - [9.2 Adding a Map Widget](#D2DASH_widgother_map)
    - [9.2.1 Configuring the infoWindow Popup](#D2DASH_widgother_map_infoWindow)
  - [9.3 Adding a Widget That Uses a Portlet](#D2DASH_widgother_portlet)
  - [9.4 Adding a Controls Widget](#D2DASH_widgother_control)
- [10 Defining and Using Themes](#10-defining-and-using-themes)
  - [10.1 Overview of Themes](#D2DASH_themes_overview)
  - [10.2 Creating a New Theme Definition](#D2DASH_themes_creating)
  - [10.3 Adding Style Information to a Theme](#D2DASH_themes_adding_to)
  - [10.4 Applying a Theme](#D2DASH_themes_applying)
  - [10.5 Deleting a Theme](#D2DASH_themes_deleting)
- [11 Adding Widget Controls](#11-adding-widget-controls)
  - [11.1 Adding a Control](#D2DASH_control_adding)
  - [11.2 Reconfiguring a Control](#D2DASH_control_reconfiguring)
  - [11.3 Adding an Explicit Filter Control](#D2DASH_control_filter_explicit)
    - [11.3.1 Specifying a Default Value](#D2DASH_specify_default_val)
  - [11.4 Adding an OnClick Filter Control](#D2DASH_control_filter_onclick)
    - [11.4.1 Example: Listing with OnClick Filter](#D2DASH_control_filter_onclick_example)
  - [11.5 Adding a Refresh Control](#D2DASH_control_refresh)
  - [11.6 Adding a Control to Print the Dashboard](#D2DASH_control_print)
  - [11.7 Adding a Control to Reload the Dashboard](#D2DASH_control_reload)
  - [11.8 Adding a Control to Change the Display Type](#D2DASH_control_charttype)
  - [11.9 Adding a Control to Change the Row or Column Sort](#D2DASH_control_row_col_sort)
  - [11.10 Adding a Control to Change the Row or Column Count](#1110-adding-a-control-to-change-the-row-or-column-count)
  - [11.11 Adding a Control to Change the Row or Column Specification](#1111-adding-a-control-to-change-the-row-or-column-specification)
    - [11.11.1 Variation: Providing a List of Choices](#D2DASH_control_row_col_spec_choice)
  - [11.12 Adding a Control to Set a Pivot Variable](#D2DASH_control_pivot_variable)
  - [11.13 Adding a Control to Display a Different Pivot Table](#D2DASH_control_pivot_switch)
    - [11.13.1 Variation: Providing a List of Choices](#D2DASH_control_pivot_switch_choice)
  - [11.14 Adding a Control to Display a Listing](#D2DASH_control_listing)
  - [11.15 Adding a Control to Display the Pivot Analysis Window](#1115-adding-a-control-to-display-the-pivot-analysis-window)
  - [11.16 Adding a Control to Display Another Dashboard](#D2DASH_control_dashboard_switch)
    - [11.16.1 Passing Values](#D2DASH_control_web_navigation_tokens)
  - [11.17 Adding a Control to Display a Web Page](#D2DASH_control_web_navigation)
  - [11.18 Adding a Control to Perform a Custom Action](#D2DASH_control_action)
    - [11.18.1 Specifying the Value of a Row](#D2DASH_control_action_value)
  - [11.19 Hiding a Control](#D2DASH_control_hiding)

<a id="D2DASH_ch_intro"></a>

## 1 Introduction to Dashboards

This page introduces dashboards in InterSystems IRIS® data platform [Business Intelligence](D2GS.md#D2GS_ch_intro).

Also see [Accessing the BI Samples](D2ANLY.md#D2ANLY_intro_samples).

<a id="D2DASH_intro_accessing"></a>

### 1.1 Displaying Business Intelligence Dashboards

To access Business Intelligence dashboards from the Management Portal, click **Analytics** and then click **User Portal**.

Or use a supported browser (see Supported Web Browsers) and go to the following URL, using the <baseURL> for your instance:

```
http://<baseURL>/csp/samples/_DeepSee.UserPortal.Home.zen
```

In either case, the right area then lists the available dashboards in this namespace. This area initially displays the items in Covers View, as follows:

> **Figure 1** — image omitted (see PDF page 8)

When you hover the cursor over a cover, the system displays an arrow on the cover, as follows:

> **Figure 2** — image omitted (see PDF page 8)

If you click the cover arrow, the system displays the dashboard. If you have permission to do so, you can then edit the dashboard.

For more information on using the User Portal, see [*Using Dashboards and the User Portal*](D2USER.md).

<a id="D2DASH_intro_dashboards"></a>

### 1.2 About Dashboards

A *dashboard* typically includes multiple widgets and controls, as in the following example:

> **Figure 3** — image omitted (see PDF page 9)

The left area of the dashboard displays two *worklists*. These are configurable areas you can use to display controls (such as the filters shown in the upper worklist) and other useful items (such as the recent items list shown in the lower worklist). (For information on using worklists, see [*Using Dashboards and the User Portal*](D2USER.md). For information on configuring them, see [*Implementing InterSystems Business Intelligence*](D2IMP.md).)

This example dashboard also includes two widgets, which are both *pivot table widgets*. Note that a pivot table widget can display any kind of [data source](#D2DASH_dashboard_data_source_kinds).

Dashboards can include other kinds of widgets, including *meters* and *scorecards*. A scorecard shows multiple rows of data in a tabular format that also includes features such as value-dependent lamps and arrows. For example:

> **Figure 4** — image omitted (see PDF page 10)

A meter shows one or more values in graphical objects like the following:

> **Figure 5** — image omitted (see PDF page 10)

<a id="D2DASH_intro_dashboard_def"></a>

### 1.3 Location of Dashboard Definitions

When you create a dashboard, its definition is available within [your IDE](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=PAGE_ides) as a generated file with the extension `.dashboard.dfi`. If you are using [Visual Studio Code](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=GVSCO_intro), you can access these pivot table definitions in the following ways:

- Client-side editing: when a namespace is opened in the [ObjectScript Explorer](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=GVSCO_ui#GVSCO_ui_cosview_explorer), view the `.dfi` files in the `Other` directory.
- Server-side editing: modify your [workspace filters](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=GVSCO_serverflow#GVSCO_serverflow_workspacefile_filters) so that they show generated files and include the desired `.dfi` files.

Pivot table definitions and other Business Intelligence folder items are accessible in the same manner.

These definitions are not class definitions but can be copied and pasted into a special container class for easier deployment. For details, see [Packaging Business Intelligence Elements into Classes](D2IMP.md#D2IMP_ch_moving).

<a id="D2DASH_ch_dashboard"></a>

## 2 Creating and Modifying Dashboards

This page describes how to create and edit [Business Intelligence dashboards](D2GS.md#D2GS_ch_intro).

For information on customizing covers for dashboards, see [*Using Dashboards and the User Portal*](D2USER.md).

<a id="D2DASH_autosave"></a>

### 2.1 Introduction to the Autosave Feature

The system provides an optional autosave feature, which can automatically save the state of the User Portal for each user, for each dashboard. If the autosave feature is enabled for the User Portal:

- When you access the User Portal, the system displays that user interface as you last saw it.
- When you display a dashboard, the system displays that dashboard as you last saw it.

For information on this option, see [Specifying Basic Settings](D2IMP.md#D2IMP_settings_basic). Note that there is a separate autosave feature for the Analyzer.

<a id="D2DASH_dashboard_creating"></a>

### 2.2 Creating a Dashboard

To create a dashboard, use the following overall process:

1. Log in to the User Portal in the desired namespace, as described [earlier](#D2DASH_intro_accessing).
2. Click **Menu > New Dashboard**.

  Or click the Add button  , which is above the list of dashboards, as follows:

> **Figure 6** — image omitted (see PDF page 11)

  Then click **Add Dashboard**.

  Or click the **<** button at the left side of the User Portal, click **Add**, and then click **Add Dashboard**.

  In any case, the system then displays a dialog box that prompts you for basic information about the new dashboard.

3. For **Folder**, optionally type a folder name or select an existing folder.

  Also see [Preparing for Folder Item Localization](D2IMP.md#D2IMP_localization_prep_folder_item).

4. For **Dashboard Name**, type the name of the dashboard.

  Also see [Preparing for Folder Item Localization](D2IMP.md#D2IMP_localization_prep_folder_item).

  Note that this name is used (along with **Folder**) as the logical name of the dashboard; the system displays this logical name when you use the **Save As** option, for example.

5. Optionally provide values for the other options as given in the [next section](#D2DASH_dashboard_editor).
6. Click **OK**.

  The system creates, saves, and displays the dashboard, which is initially empty.

7. To configure the dashboard, use a combination of the following tools:
  - The Dashboard Editor. For an introduction, see [Modifying Dashboard Settings](#D2DASH_dashboard_editor).
  - The **Menu**. For an introduction, see [Adding a Widget to a Dashboard](#D2DASH_dashboard_widget_adding).

<a id="D2DASH_dashboard_editor"></a>

### 2.3 Modifying Dashboard Settings

To modify settings of a dashboard or of the widgets in a dashboard:

1. Display the dashboard as described in [Accessing Business Intelligence Dashboards](#D2DASH_intro_accessing).
2. Click the > button to the left of the dashboard. (If this button is not visible, either the dashboard is not editable or you do not have permission to edit it.) The following shows an example:

> **Figure 7** — image omitted (see PDF page 13)

  The system then expands the Dashboard Editor as follows:

> **Figure 8** — image omitted (see PDF page 14)

  To hide the Dashboard Editor, click the < button.

3. Click **Dashboard Settings**.
4. Specify any of the following options as needed:
  - **Locked** — Select this option to temporarily prevent changes to this dashboard. If you select this option, you cannot edit the dashboard again unless you first clear the **Locked** option again.
  - **Public** — Select this option to control whether this dashboard is displayed in the User Portal main area.

> [!IMPORTANT]
> This option does not control access to the dashboard. Access is controlled instead by the **Owner** and **Resource** options, discussed later in this list.

    Note that even if the dashboard is not marked as public, you can access it via **Main > Open**. Also, you can find it in the User Portal by using the Find option. See [*Using Dashboards and the User Portal*](D2USER.md).

  - **Page Settings > Company Name** — Specify a name to display in the upper right corner. For example:

> **Figure 9** — image omitted (see PDF page 14)

  - **Page Settings > Company Logo** — Select an image to display in the upper right corner. For example:

> **Figure 10** — image omitted (see PDF page 14)

    If you specify this option, **Page Settings > Company Name** is ignored.

  - **Title** — Specify the title of the dashboard.

    If you specify a title, the main area of the User Portal displays the title of the dashboard. Otherwise, it displays the name of the dashboard.

    Also see [Preparing for Folder Item Localization](D2IMP.md#D2IMP_localization_prep_folder_item).

  - **Owner** — Specify the InterSystems IRIS® data platform user who owns this dashboard. If a dashboard has an

    owner, then only the owner can specify the **Resource** option for the dashboard; see the next item.

  - **Resource** — Specify the resource that is used to control access to this dashboard. See [Visibility of Folders and Folder Items](D2USER.md#D2USER_portal_visibility).
  - **Category** — Specify the category to which this dashboard belongs. The User Portal uses this to group items in the [Covers View](D2USER.md#D2USER_portal_covers_view). See [*Using Dashboards and the User Portal*](D2USER.md).
  - **Description** — Briefly describe the dashboard.
  - **Keywords** — List any keywords or phrases to help you find this dashboard later. Specify a comma-separated list of keywords or phrases.

    These keywords are displayed in the User Portal.

  - **Resize** — Select this option to control whether users can move and resize the widgets on the dashboard.
  - **Modify** — Select this option to control whether users can modify the widgets on the dashboard.
  - **Title Bars** — Use this submenu to control the display of title bars on the widgets on this dashboard. You can also customize their appearance. This submenu has the following options:
    - **Title Bars** — Select **ON** or **OFF**.
    - **Title Bar Color** — Select a color to use for the title bar, to be used by default.
    - **Title Bar Opacity** — Specify the opacity of the title bar, to be used by default. The value 1 means 100%.
    - **Text Color** — Select a color for the text of the title bar, to be used by default.
    - **Selected Color** — Select a color to use for the title bar, to be used when the widget is selected.
    - **Selected Opacity** — Specify the opacity of the title bar, to be used when the widget is selected. The value 1 means 100%.
    - **Selected Text Color** — Select a color for the text of the title bar, to be used when the widget is selected.
    - **Font** — Select the typeface to use for the text in the title bar.
  - **Widget borders** — Use this option to hide or display borders on all widgets.
  - **Work Lists** — Specify the number of worklists in the dashboard. Note the following defaults:
    - In a two-worklist dashboard, by default, the top worklist is the **Filters** box, and the bottom worklist is the **Favorites/Recent** items box.
    - In a one-worklist dashboard, by default, the worklist is the **Filters** box.
  - **Background** — Use this submenu to specify the background of the dashboard. This submenu has the following options:
    - **Background Color** — Select the background color. Note that this color is used only if
    - **Background Image** — Select an optional background image. If you choose an image, the **Background Color** option is ignored.
    - **Background Opacity** — Specify the opacity of the background color or background image (whichever is used). The value 1 means 100%.
  - **Scalable Grid**, **Grid Rows**, and **Grid Columns** — Use these options to specify the position and size of all widgets relative to a resizeable grid.

    If you enable the **Scalable Grid** option, when you move a widget, the upper left corner of widget aligns to the nearest grid point. Similarly, when you resize a widget, the lower right corner aligns to the nearest grid point. Use the **Grid Rows** and **Grid Columns** options to specify the grid. Note that the grid itself is not displayed.

    If you resize the dashboard, all the widgets are automatically resized. **Scalable Grid** is the only option that supports this resizing behavior.

  - **Snap Into Place** — Use this option to control how widgets are placed on the dashboard. If you clear this option, you can position widgets freely anywhere on the dashboard, even overlapping each other. If you select this option, the system automatically aligns the widgets next to each other or below each other.

    This option is available only if you clear the **Scalable Grid** option.

For details on the other parts of the Dashboard Editor, see the following articles:

  - [Adding Pivot Table Widgets](#D2DASH_ch_pivot)
  - [Adding Chart Widgets](#D2DASH_ch_chart)
  - [Adding Meter Widgets](#D2DASH_ch_meter)
  - [Adding Scorecard Widgets](#D2DASH_ch_scorecard)
  - [Adding Other Widgets](#D2DASH_ch_widgother)
  - [Adding Widget Controls](#D2DASH_ch_control)

In some cases, the changes are saved automatically.

In other cases, the system does not save the changes automatically. In these cases, it displays an indicator like the following as a reminder:

> **Figure 11** — image omitted (see PDF page 16)

In such cases, save the dashboard as described in [Saving a Dashboard](#D2DASH_dashboard_saving).

<a id="D2DASH_dashboard_widget_adding"></a>

### 2.4 Adding a Widget to a Dashboard

To add a widget to a dashboard, use the following general procedure:

1. Display the dashboard as described in [Displaying Business Intelligence Dashboards](#D2DASH_intro_accessing).
2. If you make unrelated changes to the dashboard, and if you want to keep those changes, save them.

  When you add a widget, the Dashboard Designer saves the dashboard with the newly added widget but discards other unsaved changes.

3. Do one of the following:
  - Click **Menu > Add New Widget...** — Use this option to add a new widget that does not include any configuration details.
  - Click **Menu > Add Widget from Catalog....** — Use this option to reuse a configured widget that you previously saved to the widget catalog.

    You can reconfigure this widget, if needed; you can change any detail except for the widget [type](#D2DASH_dashboard_widget_types). However, you generally use this option when you have saved widgets that are already configured in common ways for your needs.

  - Display the [Dashboard Editor](#D2DASH_dashboard_editor), click **Widgets**, and then click the plus sign button.

The system then displays a wizard where you select a widget and specify basic information for it.

4. Navigate to a widget [type](#D2DASH_dashboard_widget_types) and (if applicable) subtype.
5. (For most types of widgets) Optionally specify of the following items:
  - **Data Source** — Select the data source for this widget. See [Names of Data Sources](#D2DASH_dashboard_data_source_names) and [Kinds of Data Sources](#D2DASH_dashboard_data_source_kinds).
  - **Link to** — Select another widget on this dashboard to use as the source. See [Linked Widgets](#D2DASH_dashboard_widgets_linked).

Or specify a data source later, as described in [Specifying the Data Source for a Widget](#D2DASH_dashboard_widget_data_source).

6. Specify a name for **Widget Name**. Note that each dashboard widget must have a name.
7. Click **OK** to add the widget to your dashboard.
8. Optionally [configure](#D2DASH_dashboard_widget_reconfiguring) the widget. For information on specific types of widgets, see the following articles:
  - [Adding Pivot Table Widgets](#D2DASH_ch_pivot)
  - [Adding Chart Widgets](#D2DASH_ch_chart)
  - [Adding Meter Widgets](#D2DASH_ch_meter)
  - [Adding Scorecard Widgets](#D2DASH_ch_scorecard)
  - [Adding Other Widgets](#D2DASH_ch_widgother)
9. Optionally add controls to the widget. See [Adding Widget Controls](#D2DASH_ch_control).

<a id="D2DASH_dashboard_widget_overview"></a><a id="D2DASH_dashboard_widget_types"></a>

### 2.5 Overview of Widget Types

This section provides an overview of widget types.

#### 2.5.1 Widget Types and Subtypes

After you add widgets, you can reconfigure them in any way other than modifying their type. Note that you can modify the subtype, if applicable. The system provides the following widget types and subtypes:

- [Pivot table](#D2DASH_ch_pivot) widgets. This type of widget includes the table subtype and many chart subtypes.

  Because there are so many chart options, [charts](#D2DASH_ch_chart) are discussed separately from [tables](#D2DASH_ch_pivot).

- [Meter](#D2DASH_ch_meter) widgets. This type of widget includes many meter subtypes.
- [Scorecard](#D2DASH_ch_scorecard) widgets. This type of widget includes two subtypes: regular and big.
- [Calendar](#D2DASH_widgother_calendar) widgets. This type of widget includes one subtype.
- [Map](#D2DASH_widgother_map) widgets. This type of widget includes one subtype.
- [Portlet](#D2DASH_widgother_portlet) widgets. The subtypes include any portlets that you define.
- [Controls](#D2DASH_widgother_control) widgets. This type of widget includes two subtypes: horizontal and vertical.

<a id="D2DASH_dashboard_widget_types_comparison"></a>

#### 2.5.2 Comparison of Widget Types

For reference, the following table compares the key features of widgets, across the different widget types:

| Widget Type | Possible Data Sources | Print<br>Option? | Export to<br>Excel<br>Option? | Mini<br>Analyzer<br>Option? | Drilldown<br>Option? |
| --- | --- | --- | --- | --- | --- |
| pivot table widget | pivot table, KPI, or production<br>business metric | Yes | Yes | *<br>Yes | *<br>Yes |
| meter | pivot table, KPI, or production<br>business metric | Yes | No | *<br>Yes | No |
| scorecard | pivot table, KPI, or production<br>business metric | Yes | No | *<br>Yes | No |
| calendar | none | No | No | No | No |
| map | pivot table, KPI, production<br>business metric, or no data<br>source | No | No | *<br>Yes | No |
| controls widgets | pivot table, KPI, production<br>business metric, or no data<br>source | No | No | No | No |

*This option is available only if the data source is a pivot table.

For a [portlet](#D2DASH_widgother_portlet), all these details depend upon the implementation.

<a id="D2DASH_dashboard_widget_reconfiguring"></a>

### 2.6 Reconfiguring a Widget

When you reconfigure this widget, you can change any detail except for the widget [type](#D2DASH_dashboard_widget_types). To select and reconfigure a widget on a given dashboard:

1. Display the dashboard as described in [Displaying Business Intelligence Dashboards](#D2DASH_intro_accessing).
2. Display the [Dashboard Editor](#D2DASH_dashboard_editor).
3. Click **Widgets**.

  The system then displays a list of the widgets in the dashboard.

> **Figure 12** — image omitted (see PDF page 19)

4. Click the name of the widget in this list. This action selects the widget.

  The system then displays a list of settings that you can modify. In most cases, the list includes submenus. The following shows a partial example:

> **Figure 13** — image omitted (see PDF page 19)

5. Optionally specify the following settings, which all widgets have:
  - **Name** — Specify a name for internal use within this dashboard. One widget can refer to other widgets (for example, to filter another widget). For these names, you might want to establish a set of naming conventions, for your convenience.
  - **Title** — Specify any text to display in the title bar of the widget.

    Note that the dashboard can be configured to hide all title bars; see [Modifying Dashboard Settings](#D2DASH_dashboard_editor).

  - **Toolbar** — Configure the toolbar for this widget. See the [first subsection](#D2DASH_dashboard_widget_reconfiguring_toolbar) for details on this submenu.
  - **Sidebar** — Configure optional sidebar text for this widget. See the [second subsection](#D2DASH_dashboard_widget_reconfiguring_sidebar) for details on this submenu.

The other submenus list additional items, depending on the kind of widget you select. For information, see the following articles:

  - [Adding Pivot Table Widgets](#D2DASH_ch_pivot)
  - [Adding Chart Widgets](#D2DASH_ch_chart)
  - [Adding Meter Widgets](#D2DASH_ch_meter)
  - [Adding Scorecard Widgets](#D2DASH_ch_scorecard)
  - [Adding Other Widgets](#D2DASH_ch_widgother)
  - [Adding Widget Controls](#D2DASH_ch_control)

<a id="D2DASH_dashboard_widget_reconfiguring_toolbar"></a>

#### 2.6.1 Toolbar Settings

Use this submenu to configure the toolbar for the widget. Specify the following options:

- **Toolbar** — This option enables or disables the toolbar. Select **ON** or **OFF**.

  When the toolbar is enabled, the system displays it if the widget is configured with any buttons or any controls that require it (but see the **Show Maximized** option). If the widget has none of these, the system does not display the toolbar.

  When the toolbar is disabled, the system never displays the toolbar.

  InterSystems recommends that you specify **Toolbar** as **ON**.

- **Bottom Border** — This option displays or hides the bottom border of the toolbar. Select **ON** or **OFF**.

> **Figure 14** — image omitted (see PDF page 20)

- **Show Maximized** — If this option is **ON**, the system displays the toolbar only when the widget is maximized.
- **Toolbar Color** — Select the color to use for the background of the toolbar. Or click X to restore the default color.

> **Figure 15** — image omitted (see PDF page 20)

- **Toolbar Opacity** — Use this option to specify the opacity of the toolbar. The default is 1 (which is 100%).

<a id="D2DASH_dashboard_widget_reconfiguring_sidebar"></a>

#### 2.6.2 Sidebar Settings

Use this submenu to configure optional sidebar text for the widget, which is displayed in a rectangle on the right side of the widget, as in the following example:

> **Figure 16** — image omitted (see PDF page 21)

Specify the following options:

- **Sidebar** — This option enables or disables the sidebar. Select **ON** or **OFF**.
- **Sidebar Content** — Type the text to be displayed in the sidebar. You can include simple HTML markup such as the <p> and </p> tags, the <br> tag, the <i> and </i> tags, and the <b> and </b> tags.

  If you enclose text in the <p> and </p> tags, that text is automatically wrapped as shown in the preceding example.

- **Sidebar Width** — Specify the width of the sidebar. Specify either a number (which is interpreted as the width in pixels) or a number followed by `%` (which is interpreted as a percentage of the width of the entire widget).

<a id="D2DASH_dashboard_widget_data_source"></a>

### 2.7 Specifying the Data Source for a Widget

To specify the data source for a widget:

1. Access the Dashboard Editor and select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).
2. Click **Type & Data Source**.

  The system then displays the **Type and Data** submenu.

> **Figure 17** — image omitted (see PDF page 22)

3. Specify one of the following options:
  - **Data Source** — Select the data source for this widget. See [Names of Data Sources](#D2DASH_dashboard_data_source_names) and [Kinds of Data Sources](#D2DASH_dashboard_data_source_kinds).
  - **Link to** — Select another widget on this dashboard to use as the source. See [Linked Widgets](#D2DASH_dashboard_widgets_linked).
  - **Drilldown Target** — This option enables the user to double-click a cell and access another dashboard. The newly opened dashboard is filtered by the context in which the user double-clicked. For example, if the user double-clicks in a cell that shows data for a specific city, the newly opened dashboard is filtered to that city.

    To use this option, click the Search button  , click a dashboard, and click **OK**.

Note that the **Widget Type** option enables you to choose a different widget [subtype](#D2DASH_dashboard_widget_types); it does not let you choose a type. See [Widget Types and Subtypes](#D2DASH_dashboard_widget_types), earlier in this page.

The following subsections provide details.

<a id="D2DASH_dashboard_data_source_names"></a>

#### 2.7.1 Names of Data Sources

When you specify the data source for a widget, you refer to that data source by name. This logic simplifies the process of deploying dashboards and pivot tables to end users. But it also means that if you rename items, you must update any dashboards that use those elements.

When you open a dashboard, if the system cannot find a data source that it uses, the system displays as much of the dashboard as possible. For example:

> **Figure 18** — image omitted (see PDF page 23)

<a id="D2DASH_dashboard_data_source_kinds"></a>

#### 2.7.2 Kinds of Data Sources

With exceptions noted below, a dashboard widget can display data from any of the following data sources:

| Data source | Where created | For information, see |
| --- | --- | --- |
| Pivot tables | Analyzer | Using the Analyzer |
| Detail listings |  |  |
| KPIs (key performance indicators) | IDE | Implementing InterSystems Business<br>Intelligence |
| production business metrics (available only<br>in an interoperability-enabled namespace) | IDE | Developing Productions |

Exceptions:

- A detail listing can be displayed only in a pivot table widget (in table mode).

The kind of data source does not affect the appearance of the widget; for example, the user cannot tell if a given chart is displaying data from a pivot table, a KPI, or a business metric.

Note that some kinds of widgets do not use data sources.

<a id="D2DASH_dashboard_widgets_linked"></a>

#### 2.7.3 Linked Widgets

When you specify the **Link to** option for a widget, you configure that widget as a *dependent* widget that is linked to another widget (an *independent* widget). The following rules govern linked widgets:

- One independent widget can be linked to any number of dependent widgets in the same dashboard.
- You cannot chain widgets; that is, **Link to** must be an independent widget rather than another dependent widget.
- When you drill down on a row in the independent widget, the system also drills down in the dependent widgets.
- If you filter the independent widget, the system also filters the dependent widgets. Any filters on the dependent widgets are ignored.
- If you use the Mini Analyzer to redefine the independent widget, the system also redefines the dependent widgets.

<a id="D2DASH_dashboard_widget_saving_to_lib"></a>

### 2.8 Saving a Widget to the Widget Catalog

You can copy a widget (including all its configuration details) to the widget catalog. To do so:

1. Display the dashboard that contains the widget. See [Displaying Business Intelligence Dashboards](#D2DASH_intro_accessing).
2. Display the [Dashboard Editor](#D2DASH_dashboard_editor).
3. Access the Dashboard Editor and select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).
4. Click **Menu > Save Widget to Catalog ...** .

  The system displays a dialog box in which you specify details for the widget in the catalog.

5. Specify **Folder**, **Widget Name**, and other options. For information, see [Adding a Widget to a Dashboard](#D2DASH_dashboard_widget_adding).
6. Click **OK**.

  If you have already saved a widget with this name, in the given folder, the system prompts you to confirm that you want to overwrite the previously saved widget.

7. Click **OK**.

  No change is made to the dashboard itself.

The saved copy does not include any [local overrides](#D2DASH_pivot_restoring). That is, if you have customized the pivot table by using the Mini Analyzer, those customizations are not included in the widget catalog.

<a id="D2DASH_dashboard_widget_removing"></a>

### 2.9 Removing a Widget from a Dashboard

To remove a widget from a dashboard:

1. Display the [Dashboard Editor](#D2DASH_dashboard_editor).
2. If you make unrelated changes to the dashboard, and if you want to keep those changes, save them.

  When you remove a widget, the Dashboard Designer automatically saves the dashboard, now without the removed widget. In this step, the Dashboard Designer discards other changes that you made and did not save.

3. Click **Widgets**.
4. Click the X button next to the widget name. The change is saved automatically.

<a id="D2DASH_autosave_clear"></a>

### 2.10 Clearing the Autosave State of a Dashboard

If the [autosave feature](#D2DASH_autosave) for the User Portal is enabled, then when you display a dashboard, the User Portal displays that dashboard with any unsaved changes that you might have made. To remove these unsaved changes, click **Menu** > **Clear** **Autosave State**. Then the User Portal displays the dashboard as defined in its saved definition.

Or save the dashboard, thus saving the changes and changing the definition. See the [next topic](#D2DASH_dashboard_saving).

<a id="D2DASH_dashboard_saving"></a>

### 2.11 Saving a Dashboard

To save the dashboard you are working on, do one of the following:

- Click **Save**.

> **Figure 19** — image omitted (see PDF page 25)

  The system saves the dashboard immediately.

- Click **Menu > Save**.

  The system saves the dashboard immediately.

- Click **Menu > Save With Options...**.

  Specify some or all of the following options and then click **OK**:

  - **Folder** — Specify the folder, if any, to which the dashboard belongs. Either type a folder name or select an existing folder. If desired, use the slash character (`/`) to specify a subfolder. For example, you can enter the following for **Folder**:

    ```
    My Folder/My Subfolder
    ```

    Do not start the first folder name with a dollar sign (`$`); if you do, the dashboard definition is accessible only in [your IDE](https://docs.intersystems.com/components/csp/docbook/DocBook.UI.Page.cls?KEY=PAGE_ides).

  - **Dashboard Name** — Specify the name of the dashboard.

For information on the other options, see [Modifying Dashboard Settings](#D2DASH_dashboard_editor), earlier in this page.

Or use **Menu > Save As...**. See the [next section](#D2DASH_dashboard_copying).

<a id="D2DASH_dashboard_copying"></a>

### 2.12 Copying a Dashboard

To copy a dashboard, do the following:

1. Display the dashboard as described in [Displaying Business Intelligence Dashboards](#D2DASH_intro_accessing).
2. Click **Menu > Save As...**.
3. Specify the options as described in the [previous section](#D2DASH_dashboard_saving) (and in [Modifying Dashboard Settings](#D2DASH_dashboard_editor))
4. Click **OK**.

<a id="D2DASH_dashboard_deleting"></a>

### 2.13 Deleting a Dashboard

One way to delete a dashboard is as follows:

1. Display the dashboard as described in [Displaying Business Intelligence Dashboards](#D2DASH_intro_accessing).
2. Click **Menu > Delete Dashboard**.

  The system prompts you to confirm.

3. Click **OK**.

> [!NOTE]
> When you delete a dashboard, the system moves it into a folder named `$TRASH`, which the User Portal does not display.

<a id="D2DASH_dashboard_deleting_user_portal"></a>

#### 2.13.1 Deleting a Dashboard in the User Portal

You can also delete a dashboard in the User Portal.

- If the User Portal is in [Covers View](D2USER.md#D2USER_portal_covers_view), click the dashboard cover and then click the X in the dialog box. Then click **OK** to confirm.
- If the User Portal is in [List View](D2USER.md#D2USER_portal_list_view), click the X button in the row that lists the dashboard. Then click **OK** to confirm.

The User Portal does not display private dashboards. To delete a private dashboard, you must change it to be public and then delete it; see [Modifying Dashboard Settings](#D2DASH_dashboard_editor). Or delete the dashboard in the Folder Manager, which displays all items (both public and private); see [Introduction to the Business Intelligence User Interfaces](D2GS.md#D2GS_ch_uis).

<a id="D2DASH_ch_widget"></a>

## 3 Specifying Common Widget Options

This page describes options that are used in multiple places when you configure widgets on [Business Intelligence dashboards](D2GS.md#D2GS_ch_intro).

<a id="D2DASH_widget_print_settings"></a>

### 3.1 Customizing Print Settings for a Widget

You can print most [kinds of widgets](#D2DASH_dashboard_widget_types_comparison). To customize how the system prints a widget, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), and click **Print Setup** and then click **Page Setup**. You can modify the following options:

- **Reset** — Click this to restore the default print settings for this widget.
- **Page Size** — Specify the size of the pages. Choose a page size.
- **Units** — (Read only) This field displays the units associated with the page size you selected.
- **Orientation** — Specify the orientation of the pages.
- **Title** — Specify an optional title to include in the PDF. See the [first subsection](#D2DASH_widget_print_settings_title_tokens) for special options.
- **Subtitle** — Specify an optional subtitle to include in the PDF. See the [first subsection](#D2DASH_widget_print_settings_title_tokens) for special options.
- **Show Subtitle** — Click **On** to include the subtitle in the PDF. Or click **Off** not to include the subtitle.
- **Listing Settings** — Select this to access additional options that apply when the output is a detail listing. Then specify options as described in the subsection [Listing Settings](#D2DASH_widget_print_listing_settings).
- **Filter Settings** — Select this to access options that control the appearance of information about any filters applied to this pivot table. Then specify options as described in the [first subsection](#D2DASH_widget_print_settings_title_tokens).
- **Show Date** — Click **On** to include the current date in the PDF, at the top of the first page. Or click **Off** to omit this information.
- **Show User** — Click **On** to include the current user in the PDF, at the top of the first page. Or click **Off** to omit this information.
- **Page Margins** options: **Top**, **Bottom**, **Left**, and **Right** — Specify the size of the top, bottom, left, and right margins, respectively.

Note that the **Title**, **Subtitle**, and **Show Date** options apply to Excel Export as well.

<a id="D2DASH_widget_print_req"></a>

#### 3.1.1 Requirements for Printing

When a user invokes the Print option, InterSystems IRIS uses Java to call out to a third-party PDF rendering tool. This means that Java (or specifically JRE, Java Runtime Environment) is required on the server accessed by the user’s local machine. For information on the requirements, see [Configuring InterSystems IRIS for PDF Output](D2ANLY.md#D2ANLY_pdfconfig).

<a id="D2DASH_widget_print_settings_title_tokens"></a>

#### 3.1.2 Special Options for the Title and Subtitle

Within the **Title** and **Subtitle** fields, you can include a combination of static text and the following tokens:

- `{@filter.filterName}` where *filterName* is the name of a filter defined for the given widget. Use the same name as provided in the **Filter** dropdown menu in the Dashboard Designer.

  In the PDF, this token is replaced with the current value of that filter.

- `{@date.dateFormat}` where *dateFormat* is an integer date format, with the same meaning as the *dformat* argument of $ZDATETIME.

  In the PDF, this token is replaced with the date in the given format, followed by the time in 24–hour format.

- `{@variable.variableName}` where *variableName* is the name of a runtime variable.

  In the PDF, this token is replaced with the current value of that variable.

<a id="D2DASH_widget_print_listing_settings"></a>

#### 3.1.3 Listing Settings

For **Listing Settings**, specify some or all of the following options, which take effect when the output is a detail listing:

- **Show Listing Filters** — Click **On** to include information on the context used for the detail listing (that is, which member or members were selected before the listing was requested, as well as any filters that were in use). Or click **Off** to omit this information.
- **Show Zebra Stripes** — Click **On** to use different colors for alternating rows. Or click **Off** to use the same color for all rows.
- **Font Size** — Specify the font size, including units, for example: `6pt`

<a id="D2DASH_widget_print_filter_settings"></a>

#### 3.1.4 Filter Settings

For **Filter Settings**, specify some or all of the following options, which control the presentation of the filter information:

- **Show Filters** — Specify the presentation of the filter information. Select **By Table** (to display this information as a table on the top of the first page), **By Title** (to display this information as the subtitle or appended to the subtitle), or **Off** (to not display this information).

  By default, the filter information is appended to the subtitle area to the right of any specified subtitle.

  When you display filter information as a table, the table has two columns with level names (that is, the filter names) on the left and member names (that is, filter item names) on the right.

- **Table Style** — Specify options to control the appearance of the table that is used to display the filter information.

  These options affect both the caption column (the left column) and the item column (the right column).

- **Row Header Style** — Specify options to control the appearance of the row headers. These options override the **Table** **Style** options.
- **Item Style** — Specify options to control the appearance of the item column. These options override the **Table Style** options.
- **Display Format for NOW** — Specify how to display the NOW member of any time level, if that member is used in the filter and if the filter information is shown. Specify any of the *dformat* options of the $ZDATE function. For example, specify 3 for ODBC format (for example, 2015-03-27).

  If you leave this option blank, the PDF shows the NOW member as `NOW`.

<a id="D2DASH_widget_properties"></a>

### 3.2 Adding Widget Properties

Some kinds of widgets require *properties*, each of which typically corresponds to a value in the configured data source. (For example, if the data source is a pivot table, each property of the widget can be a measure in that pivot table.)

For a meter widget, each property is displayed in a separate meter within the widget. Similarly, for pivot table widgets, each property is displayed as a separate column. Scorecards have columns, which are similar to properties and can be configured in a similar way.

To add a property to a widget:

1. Access the Dashboard Editor and select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).
2. Click **Data Properties**.

  The system displays the **Data Properties** submenu, which lists any properties defined for this widget. For example:

> **Figure 20** — image omitted (see PDF page 29)

3. Click the plus sign + button.

  The system displays a dialog box where you specify the property.

4. For **Value**, select the property of the data source to display.

  For a meter widget or a scorecard, you can instead type a numeric constant.

  If you manually edit **Value**, note that if **Value** has a numeric value, the system assumes it is a numeric constant and displays that. If **Value** has the form `=[`*propertyname*`]`, the system assumes it is a property of the data source and thus displays the value of that property. When you select a property, the system automatically wraps the property with `=[]`.

  For a scorecard, you can instead type a [formula](#D2DASH_scorecard_formulas).

5. Optionally specify the following additional items:
  - **Label** — Type a label or optionally click the check box to the right of **Label**. If you click the check box, the system uses the localized name of this property as the label; this option applies only when **Value** is a data source property.

    If you type a label, note that you can include `\n` to force a line break in the label.

  - **Hidden** — Select this option to hide this value.
  - **Value Column** — Select this option to configure the value in this column as the value of the row. This value is passed to any custom actions; see [Specifying the Value of a Row](#D2DASH_control_action_value).

    Select this option for only one data property of the widget.

  - **Format** — Type a [format string](#D2DASH_widget_formatString).

Or specify these options later if you modify the property as described in the [next section](#D2DASH_widget_properties_manage).

6. Click **OK**.

<a id="D2DASH_widget_properties_manage"></a>

### 3.3 Managing Widget Properties

For any widget that defines [properties](#D2DASH_widget_properties), the **Data Properties** submenu lists the properties defined for this widget. For example:

> **Figure 21** — image omitted (see PDF page 30)

In addition to the specific property options documented elsewhere, you can perform the following general activities:

- Change the order of the properties. To do so, first click the icon to the left of the property name, so that this icon is

  highlighted:

  Then drag the property up or down in the list.

- Delete a property. To do so, click the X button in the row for that property.
- Reconfigure a property. To do so, click the property name. The system then displays a submenu with options. For details on the options, see the [previous section](#D2DASH_widget_properties). You can also specify **Name**. Make changes as needed.

<a id="D2DASH_widget_formatString"></a>

### 3.4 Specifying Numeric Format Strings

In some meters and other places that display numeric values, you can use the **Format** option to control the display of numbers. In some cases, you can select an option or type a numeric format string. In other cases, you must type a numeric format string.

<a id="D2DASH_widget_formatString_selecting"></a>

#### 3.4.1 Selecting a Format String

In some cases, the Dashboard Editor provides the following set of choices for **Format**:

| Option | Example |
| --- | --- |
| ### | 6609 |
| ###.# | 6609.1 |
| ###.## | 6609.12 |
| ###.### | 6609.123 |
| #,## | 6,609 |
| #,##.# | 6,609.1 |
| #,##.## | 6,609.12 |
| #,##.### | 6,609.123 |
| ##.##% | 660912.3% |

<a id="D2DASH_widget_formatString_typing"></a>

#### 3.4.2 Typing a Numeric Format String

In all applicable places, you can instead type a numeric format string, which provides more options. You can specify a string that consists of one to four pieces as follows:

```
positive_piece;negative_piece;zero_piece;missing_piece
```

Where *positive_piece* controls how a positive value is displayed, *negative_piece* controls how a negative value is displayed, *zero_piece* controls how zero is displayed, and *missing_piece* controls how a missing value is displayed.

Each piece is a string that includes one of the following base units:

| Base Unit | Meaning | Example |
| --- | --- | --- |
| # | Display the value without the thousands separator and without decimal places. | 12345 |
| #,# | Display the value with the thousands separator. Do not include any decimal<br>places. This is the default display format for positive numbers. | 12,345 |
| #.## | Display the value without the thousands separator. Include two decimal places<br>(or one decimal place for each pound sign after the period). Specify as many<br>pound signs after the period as you need. | 12345.67 |
| #,#.## | Display the value with the thousands separator. Include two decimal places (or<br>one decimal place for each pound sign after the period). Specify as many pound<br>signs after the period as you need. | 12,345.67 |

You can include additional characters before or after the base unit.

- If you include a percent sign (`%`), the system displays the value as a percentage. That is, it multiplies the value by 100 and it displays the percent sign (`%`) in the position you specify.
- Any other characters are displayed as given, in the position you specify.

The following table shows some examples:

| Example | Logical Value | Display Value |
| --- | --- | --- |
| #,#;(#,#)<br>This corresponds to the default display of numbers. | 6608.9431 | 6,609 |
|  | –1,234 | (1,234) |
| #,#.### | 6608.9431 | 6,608.943 |
| #%; | 6 | 600% |
| $#,#;($#,#) | 2195765 | $2,195,765 |
|  | –3407228 | ($3,407,228) |

<a id="D2DASH_widget_localize_number"></a>

#### 3.4.3 Localization of Numeric Separators

Conventions regarding the use of specific numeric separators vary by locale. For example, within the United States, the comma `,` is used as the thousands separator, while the period `.` is used as the decimal separator. In many European countries, the period `.` is used as the thousands separator, while the comma `,` is used as the decimal separator.

This localization is applied automatically by InterSystems IRIS in accordance with your chosen instance locale; consequently, the formatting syntax for numeric strings is locale agnostic. Consider the following example.

In the bar chart widget depicted below, the **Value Format** in the bottom left corner is set to `#,#.###`, which causes the chart to use thousands separators and show three decimal places.

> **Figure 22** — image omitted (see PDF page 33)

This same widget, with an identical **Value Format** string, will display the chart with European-style separators when the instance locale is set to one of the relevant European locales, as seen in the following image:

> **Figure 23** — image omitted (see PDF page 34)

In order to leverage this automatic localization, ensure that you follow the instructions for selecting a locale described in Locale Definitions.

<a id="D2DASH_widget_text_style"></a>

### 3.5 Specifying Table Text Styles

In tables and chart legends, you can specify options that control the display of text. The options are as follows:

- **Color** — Specify the color of the text. The following shows an example of the user interface:

> **Figure 24** — image omitted (see PDF page 35)

  To specify a color, optionally choose the name of a color palette from the drop-down list. (For example, the list option **Standard** corresponds to the color palette shown in the preceding example.) Then click a color in the grid to choose that color.

  Or click the magnifying glass icon, which displays a full-range color chooser. Click a color here or use the sliders to specify the red, green, and blue components of your color selection.

  To clear the color selection, click the X.

> [!TIP]
> An authorized user can add custom color palettes. See [Creating Custom Color Palettes](D2IMP.md#D2IMP_settings_color_palettes).

- **Background** — Specify the color of the background, in the same way as described in the previous item.
- **Opacity** — Use this option to specify the opacity of the background. The value 1 means 100%.
- **Font** — Specify the typeface of the text. Select a typeface. To clear the typeface selection, click **Default**, at the top of the list.
- **Font Size** — Use the slider to specify the size of the text or type a value into the input box.

  To clear the size selection, click the check box.

- **Text Style** — Specify the style of the text.

  Select one or more options. The first three options make the text bold, italic, and underlined, respectively. The **Cc** option changes the text to capital letters as in the following example:

  The **S** option adds shadows to the text as follows:

- **Align** — Specify the alignment of the text.

> **Figure 25** — image omitted (see PDF page 35)

  These options make the text left-aligned, centered, and right-aligned, respectively.

<a id="D2DASH_widget_chart_text_style"></a>

### 3.6 Specifying Chart Text Styles

In charts and other graphical elements, you can specify options that control the display of text. The options are as follows:

- **Color** — Specify the color of the text. For information on specifying this option and other color options, see the **Color** option in the [previous section](#D2DASH_widget_text_style).
- **Stroke** — Specify the color of the outline of the characters in the text. The following figure shows an example where **Color** is blue and **Stroke** is black:

> **Figure 26** — image omitted (see PDF page 36)

  By default, the system uses the same color for the outline as for the text itself.

- **Stroke Width** — Use this option to specify the width of the outline. The following shows an example of a mediumwidth outline:

> **Figure 27** — image omitted (see PDF page 36)

  To clear the setting, click the check box.

- **Opacity** — Use this option to specify the opacity of the text (which is 100% by default).
- **Font**, **Text Size**, **Text Style** — See **Font**, **Font Size**, **Text Style** in the [previous section](#D2DASH_widget_text_style).

<a id="D2DASH_widget_line_style"></a>

### 3.7 Specifying Line Styles

In numerous places, you can specify options that control the display of lines and other graphical elements. The options are as follows:

- **Fill** — Specify the color to use within the graphical element. This option applies to line markers and to parts of speedometers, for example. For information on specifying this option and other color options, see the **Color** option in [Specifying Table Text Styles](#D2DASH_widget_text_style), earlier in this page.
- **Opacity** — Use this option to specify the opacity of graphical element (which is 100% by default).
- **Line** — Specify the color of the line that outlines the graphical element.
- **Line Width** — Use this option to specify the width of the line.
- **Line Style** — Specify the style of the line. Click **Solid**, **Dashed**, or **Dotted**.

<a id="D2DASH_ch_pivot"></a>

## 4 Adding Pivot Table Widgets

This page describes how to add *pivot table widgets* to a [Business Intelligence dashboard](D2GS.md#D2GS_ch_intro). These widgets can display any kind of [data source](#D2DASH_dashboard_widget_data_source), not just pivot tables.

For information on creating pivot tables, see [*Using the Analyzer*](D2ANLY.md).

Note that chart widgets are a kind of pivot table widget. For specific information on charts, see [Adding Chart Widgets](#D2DASH_ch_chart).

<a id="D2DASH_pivot_adding"></a>

### 4.1 Adding a Pivot Table Widget

To add a pivot table widget:

1. Click **Menu > Add New Widget...**.
2. Click **Pivots and Charts**.
3. Click **Table**.
4. For **Data source**, do one of the following:

  **•**

  Click the Search button   and then select a [data source](#D2DASH_dashboard_data_source_kinds)

  - Use the **Link to** drop-down list to select another widget on the same dashboard.

You can use any type of data source, not just pivot tables.

> [!NOTE]
> If you do use a pivot table as the data source, note that pivot tables are created in the Analyzer, discussed in [*Using the Analyzer*](D2ANLY.md). The Analyzer provides options for changing the *state* of the pivot table: filtering, drilling down, displaying listings, and displaying in chart format. When you save a pivot table, the system saves the state as part of the pivot table definition. The next time the pivot table is accessed (either in the Analyzer or in a widget on a dashboard), the system displays the pivot table in the state in which it was saved.

5. Optionally specify the basic settings, as described in [Adding a Widget to a Dashboard](#D2DASH_dashboard_widget_adding).
6. Click **OK**.
7. Optionally configure the widget further as described in the rest of this page.
8. Optionally add controls, as described in [Adding Widget Controls](#D2DASH_ch_control).

<a id="D2DASH_pivot_behavior"></a>

### 4.2 Specifying Widget Settings for a Pivot Table Widget

To customize the available options in a widget, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), and then click **Widget Settings**. This menu primarily provides options for the user.

For a pivot table widget (including any chart widget), the **Widget Settings** menu has the following options:

**•**

**Print** — Select this option to include the Print button   on the toolbar. This button enables users to print the widget to a PDF file. For further details and requirements, see the section [Customizing Print Settings for a Widget](#D2DASH_widget_print_settings).

- **Chart Toggle** — Select this option to add buttons to the toolbar that can toggle the display to show either the chart or the equivalent pivot table. Select **chart** to set the initial state as a chart, select **table** to set the initial state as a pivot table, or select **none** to disable the toggle button.

**•**

**Drill Down** — Select this option to include the Drill Down button   on the toolbar. This button enables the users to drill down.

This option is supported only when the data source is a pivot table. The option is useful only when the rows of the pivot table display members of a higher level in a hierarchy.

**•**

**Analyzer** — Select this option to include the Mini Analyzer button   on the toolbar. This button enables the users to open the data source in the Mini Analyzer.

This option is supported only when the data source is a pivot table.

**•**

**Excel Export** — Select this option to include the Export button   on the toolbar. This button enables the users to export the data in this widget to Microsoft Excel.

- **Row selection** — Use this option to display check boxes on the widget; the user can use these check boxes to select rows to which to apply actions. Select **single** to enable the user to select only a single row, or **multi** to enable the user to select multiple rows.

  By default, these check boxes are not displayed, and the user cannot select rows in the widget. (The user can always select *cells* and *ranges of cells* in the widget.)

  This option is supported only when the data source is a KPI.

**•**

**Show Dimensions** — Select this option to include the Dimension List button   on the toolbar. This button provides an extra drilling option. Users can drag and drop items from this list on the gray part of the rows in the pivot table; when they do, the system drills down as requested.

This option is supported only when the data source is a pivot table and the widget is in table format.

> [!NOTE]
> When you enable or disable this option, the Dashboard Designer automatically saves the dashboard.

- **Dimension Source** — For advanced use, this option enables you to specify an alternative set of drill options to show in the dimension list.
- **Initial Execute** — By default, this option is selected, which means that the system executes the query underlying this widget as soon as the user displays the dashboard. Clear this option if you want execute the query later. If you clear **Initial Execute**, make sure to include a [refresh control](#D2DASH_control_refresh) on this widget. See [Adding Widget Controls](#D2DASH_ch_control).
- **Pivot Preview** — If enabled, this option uses the [HEAD](D2RMDX.md#D2RMDX_Head) function to truncate the results of any query the widget makes involving a [CROSSJOIN](D2RMDX.md#D2RMDX_Crossjoin). Selecting the **Show All** button displays the full result set. By default, this option is disabled; users experiencing long load times can enable it.

> [!NOTE]
> Most of these options add a button to the toolbar. If you enable any of those options, be sure the toolbar is visible (its display is controlled via the **Toolbar** option in **Settings**). See [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).

<a id="D2DASH_pivot_properties_kpi"></a>

### 4.3 Customizing the Columns (When Displaying a KPI)

By default, when a pivot table widget displays a KPI, it displays all the columns defined in that data source. You can customize the columns. For information, see [Adding Widget Properties](#D2DASH_widget_properties).

<a id="D2DASH_pivot_listing"></a>

### 4.4 Displaying a Listing in a Pivot Table Widget

To display a listing directly in a pivot table widget:

1. Do the following in the Analyzer:
  a. Create a pivot table with one cell. Filter this pivot table as needed for the listing.

    See [*Using the Analyzer*](D2ANLY.md).

b.

    Select the cell and click the listing button   to display the listing.

  c. Save the pivot table.
2. In the desired dashboard, add a pivot table widget that use this pivot table as its data source.
3. Optionally add filter [controls](#D2DASH_ch_control); these restrict the set of records that are shown.

<a id="D2DASH_pivot_style"></a>

### 4.5 Customizing the Appearance of a Pivot Table

The system provides a rich set of options that you can use to customize the appearance of a pivot table widget. To access these options, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring) and click **Table Settings**. This menu has two submenus:

- **Size & Appearance** — Provides options to control the size of the data cells and the form of the pivot table. See the [first subsection](#D2DASH_pivot_size_and_appearance) for details.
- **Colors & Style** — Provides options to control colors, typeface, text style, and text alignment in the pivot table. See the [second subsection](#D2DASH_pivot_color_and_style) for details.

> [!NOTE]
> The easiest way to systematically alter the appearance of dashboards is to define and use themes, which are discussed in [Defining and Using Themes](#D2DASH_ch_themes). Themes use the options described in the following subsections.

<a id="D2DASH_pivot_size_and_appearance"></a>

#### 4.5.1 Size and Appearance Options

To control the size of the data cells and the form of the pivot table, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Table Settings**, and click **Size & Appearance**. This menu has the following options:

- **Cell Width** — Specify the width, in pixels, of the data cells. For example:

> **Figure 28** — image omitted (see PDF page 40)

  This example also uses **Cell Height**.

- **Cell Height** — Specify the height, in pixels, of the data cells. See the previous example.
- **Show Empty** — Use these options to control whether empty rows and columns are displayed. For example, if you enable the **Show Empty** option for rows, the system displays empty rows as follows:

> **Figure 29** — image omitted (see PDF page 40)

- **Span Labels** — Use these options to control whether row and column labels are spanned.

  When you display the table in a nested format, the labels are spanned by default. For example:

> **Figure 30** — image omitted (see PDF page 41)

  If you enable the **Span Labels** option for rows, the system repeats the relevant labels, as follows:

> **Figure 31** — image omitted (see PDF page 41)

- **Row Totals** — Use this option to control whether the pivot table includes a summary row at the bottom. For example:

> **Figure 32** — image omitted (see PDF page 41)

  This example also uses **Column Totals**.

- **Row Summary** — Specify the form of the summary row. For example, choose **Sum** or **Average**.
- **Sum Over**, choose either **Page** or **All Rows**. This option determines whether the summary row uses only the current page of the pivot table or all rows.
- **Column Totals** — Use this option to control whether the pivot table includes a summary column at the right. See the example for **Row Totals**.
- **Row Caption** — Use this option to display or hide the caption that appears above the row headers. In the following example. the row captions are hidden:

> **Figure 33** — image omitted (see PDF page 41)

<a id="D2DASH_pivot_color_and_style"></a>

#### 4.5.2 Color and Style Options

To control the colors, typeface, and other such aspects of the pivot table, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Table Settings**, and click **Colors & Style**. This menu has the following options:

- **Cell Style** — Use this submenu to modify the colors, typeface, text style, and text alignment used in all data cells of the pivot table. For example:

> **Figure 34** — image omitted (see PDF page 42)

  For details on this and other submenus, see [Specifying Table Text Styles](#D2DASH_widget_text_style).

- **Row Style** — Use this submenu to modify the colors, typeface, text style, and text alignment used in the row headers of the pivot table. For example:

> **Figure 35** — image omitted (see PDF page 42)

- **Column Style** — Use this submenu to modify the colors, typeface, text style, and text alignment used in the column headers of the pivot table. For example:

> **Figure 36** — image omitted (see PDF page 42)

- **Stripes** — Select this option to format the pivot table with zebra stripes. If you enable **Stripes**, the table is formatted with rows in alternating colors as follows:

> **Figure 37** — image omitted (see PDF page 42)

- **Stripe Style** — Use this submenu to modify the colors, typeface, text style, and text alignment used in the even rows, when zebra stripes are enabled. For example:

> **Figure 38** — image omitted (see PDF page 43)

- **Background** — Select the background color of the pivot table. For example:

> **Figure 39** — image omitted (see PDF page 43)

- **Opacity** — Specify the opacity of the background. The value 1 means 100%.

<a id="D2DASH_pivot_restoring"></a>

### 4.6 Removing a Pivot Table Redefinition

Via the Mini Analyzer, a user can redefine a pivot table as used in a given dashboard widget. See [*Using the Analyzer*](D2ANLY.md).

To remove any redefinition performed this way:

1. Access the Dashboard Editor and select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).
2. Click **Type and Data Source**.
3. Click **Reset Data Source**.

  If the **Reset Data Source** option is grayed out, this widget uses the pivot table as it was originally defined in the Analyzer.

4. Click **OK**.

Or click the Mini Analyzer button  , click **Reset**, and then click **OK**.

<a id="D2DASH_ch_chart"></a>

## 5 Adding Chart Widgets

This page describes how to add charts to a [Business Intelligence dashboard](D2GS.md#D2GS_ch_intro).

Also see [Specifying Widget Settings for a Pivot Table Widget](#D2DASH_pivot_behavior), as well as [Customizing the Appearance of a Chart Widget](#D2DASH_chart_options).

<a id="D2DASH_chart_adding"></a>

### 5.1 Adding a Chart Widget

To add a chart widget:

1. Click **Menu > Add New Widget...**.
2. Click **Pivots and Charts**.
3. Click a chart type.
4. For **Data source**, do one of the following:

  **•**

  Click the Search button   and then select a [data source](#D2DASH_dashboard_data_source_kinds).

  - Use the **Link to** drop-down list to select another widget on the same dashboard.

> [!NOTE]
> If you use a pivot table as the data source, note that pivot tables are created in the Analyzer, discussed in [*Using the Analyzer*](D2ANLY.md). The Analyzer provides options for changing the *state* of the pivot table: filtering, drilling down, displaying listings, and displaying in chart format. When you save a pivot table, the system saves the state as part of the pivot table definition. The next time the pivot table is accessed (either in the Analyzer or in a widget on a dashboard), the system displays the pivot table in that state.

5. Optionally specify the basic settings, as described in [Adding a Widget to a Dashboard](#D2DASH_dashboard_widget_adding).
6. Click **OK**.
7. Optionally customize the chart type, as described in the [next section](#D2DASH_chart_type_customizing).
8. Optionally configure the widget further as described in the rest of this page.
9. Optionally add controls, as described in [Adding Widget Controls](#D2DASH_ch_control).

<a id="D2DASH_chart_type_customizing"></a>

### 5.2 Customizing the Chart Type

You can reconfigure a chart widget to use a different chart type. To do so:

1. Access the Dashboard Editor and select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).
2. Click **Chart Settings**.
3. Click **Chart Type**.
4. Click a type.

You can also use these steps to reconfigure a [pivot widget](#D2DASH_ch_pivot) to display a chart.

<a id="D2DASH_chart_requirements"></a>

### 5.3 Chart Requirements

A chart is usually more useful if the data source uses members as rows and uses measures as columns.

Notes:

- If you use a pivot table that has a summary row or summary column, that row or column is ignored.
- Many of the chart types are also available in the Analyzer, where you can preview them before adding them to a dashboard.
- Except in the case of line charts and time charts, only the first 400 chart items are displayed.

<a id="D2DASH_chart_types"></a>

### 5.4 Available Chart Types

The following subsections show examples of the available chart types:

- [Bar and column charts](#D2DASH_chart_types_bar)
- [Line and area charts](#D2DASH_chart_types_line_and_area)
- [Combo charts](#D2DASH_chart_types_combo)
- [High low charts](#D2DASH_chart_types_high_low)
- [Pie charts](#D2DASH_chart_types_pie)
- [X/Y charts](#D2DASH_chart_types_xy)
- [Bubble charts](#D2DASH_chart_types_bubble)
- [Time charts](#D2DASH_chart_types_time)
- [Tree map charts](#D2DASH_chart_types_tree_map)
- [Bullseye charts](#D2DASH_chart_types_bullseye)
- [Swirl charts](#D2DASH_chart_types_swirl)

<a id="D2DASH_chart_types_bar"></a>

#### 5.4.1 Bar and Column Charts

The system provides several styles of bar and column charts, both horizontal and vertical. One group of bars is created for each row of the data source. In a group of bars, each bar displays a different measure. The following example shows a chart with one measure:

> **Figure 40** — image omitted (see PDF page 47)

This chart is based on the following pivot table:

> **Figure 41** — image omitted (see PDF page 47)

<a id="D2DASH_chart_types_line_and_area"></a>

#### 5.4.2 Line and Area Charts

The system provides two line charts and an area chart. For each of these, the horizontal axis has one label for each row of the data source. One line is created for each column of the data source. (For the area chart, the area below the line is filled in.)

The following shows an example:

> **Figure 42** — image omitted (see PDF page 48)

This chart is based on the following pivot table:

> **Figure 43** — image omitted (see PDF page 48)

<a id="D2DASH_chart_types_combo"></a>

#### 5.4.3 Combo Charts

> [!NOTE]
> Combo charts are available only in dashboards, not in the Analyzer.

The InterSystems IRIS Business Intelligence combo chart is similar to the preceding charts, but provides two unique features:

- It can have multiple y-axes.
- It can use different display types for different columns of the data source. The system automatically displays lines in the foreground, bars behind the lines, and areas behind the bars.

The following chart demonstrates both features:

> **Figure 44** — image omitted (see PDF page 49)

Notice that the y-axis is labeled `Patient Count`. The filled area that displays the `Patient Count` measure is scaled to match the values on this axis. In contrast, the line that displays `Avg Enc Count` does not correlate with the y-axis — this line is only scaled overall to fit within the chart.

To use a combo chart, the user clicks the box next to the name of a series, in the key. If we click the box next to `Avg Age`, the labels on the y-axis change as follows:

> **Figure 45** — image omitted (see PDF page 50)

This chart is configured so that for the first series, **y-Axis** is 1, and for the second series, **y-Axis** is 2.

In contrast, if **y-Axis** is the same for both series, we would see the following (in which all the items are drawn to the same scale):

> **Figure 46** — image omitted (see PDF page 51)

<a id="D2DASH_chart_types_high_low"></a>

#### 5.4.4 High Low Charts

A high low chart is similar to a bar chart but instead uses each bar to display a low value *and* a high value. It requires at least two columns in the data source. It displays one bar for each row of the data source. The upper and lower values are determined by the first two columns in the data source. For example:

> **Figure 47** — image omitted (see PDF page 52)

This chart is based on the following pivot table:

> **Figure 48** — image omitted (see PDF page 52)

If there is a third column, the chart displays a triangle for that value. For example:

> **Figure 49** — image omitted (see PDF page 53)

In this case, the third column displays the average values.

Other columns are ignored.

<a id="D2DASH_chart_types_pie"></a>

#### 5.4.5 Pie Charts

A pie chart displays one wedge for each cell of the data source. The area of each wedge is proportional to the value in the cell. If the data source displays only one column, a pie chart might look like this:

> **Figure 50** — image omitted (see PDF page 53)

This chart is based on the following pivot table:

> **Figure 51** — image omitted (see PDF page 54)

If you enable the **Show Multiples** option, the widget displays one chart for each column of the data source. The chart displays one wedge for each cell in that column. For example:

> **Figure 52** — image omitted (see PDF page 54)

<a id="D2DASH_chart_types_xy"></a>

#### 5.4.6 X/Y Charts

An X/Y chart plots one value on the x-axis and another value on the y-axis. The data source must have at least two columns. The chart displays a data point for each row of the data source, and it connects these data points with lines.

The first column determines the horizontal position of the data point, and the second column determines the vertical position. The following shows an example:

> **Figure 53** — image omitted (see PDF page 54)

This chart is based on the following pivot table:

> **Figure 54** — image omitted (see PDF page 55)

If the underlying pivot table contains additional columns, they are used to create additional sets of connected data points on the chart. That is, for each additional column, the chart contains a set of data points at the same horizontal positions. For example:

> **Figure 55** — image omitted (see PDF page 55)

This chart is based on the following pivot table:

> **Figure 56** — image omitted (see PDF page 56)

<a id="D2DASH_chart_types_bubble"></a>

#### 5.4.7 Bubble Charts

> [!NOTE]
> Bubble charts are available only in dashboards, not in the Analyzer.

A bubble chart is similar to the X/Y chart. It plots one value on the x-axis and another value on the y-axis. The data source must have at least two columns. The chart displays an elliptical bubble for each row of the data source. The measures are used as follows:

- The first column determines the horizontal position of the bubble.
- The second column determines the vertical position.
- The third column, if included, determines the radius of the bubble.
- The fourth column, if included, controls additional colorization that is added to the bubbles. All data rows that have the same value for the fourth measure are shown in the same color.
- The fifth column, if included, determines the opacity of the bubble.

Other columns are ignored.

The following example shows a bubble chart that uses two columns:

> **Figure 57** — image omitted (see PDF page 57)

This chart is based on the following pivot table:

> **Figure 58** — image omitted (see PDF page 57)

<a id="D2DASH_chart_types_time"></a>

#### 5.4.8 Time Charts

> [!NOTE]
> Time charts are available only in dashboards, not in the Analyzer.

A time chart is useful for displaying values over time. For this kind of chart, the data source must have time members (such as years) for rows. The following shows an example:

> **Figure 59** — image omitted (see PDF page 58)

This chart is based on the following pivot table:

> **Figure 60** — image omitted (see PDF page 58)

Time charts are supported only for levels that are based on the following time functions: **DayMonthYear**, **MonthYear**, **WeekYear**, and **Year**. Also, time charts are not recommended for spans of time greater than approximately ten years.

<a id="D2DASH_chart_types_tree_map"></a>

#### 5.4.9 Tree Maps

> [!NOTE]
> Tree maps are available only in dashboards, not in the Analyzer.

A [tree map](https://en.wikipedia.org/wiki/Treemapping) has one rectangle divided into smaller rectangles, each of which corresponds to one cell in the data source. The area of each rectangle is proportional to the value in the cell. If the data source displays only one measure, a tree map might look like this:

> **Figure 61** — image omitted (see PDF page 59)

This tree map uses the following pivot table:

> **Figure 62** — image omitted (see PDF page 59)

If the data source has multiple columns, be sure to enable the **Show Multiples** option. In this case, the widget displays a subdivided rectangle for each column.

<a id="D2DASH_chart_types_bullseye"></a>

#### 5.4.10 Bullseye Charts

> [!NOTE]
> Bullseye charts are available only in dashboards, not in the Analyzer.

A bullseye chart can be useful to demonstrate the size of a set relative to a larger set. The following shows an example:

> **Figure 63** — image omitted (see PDF page 59)

This chart is based on the following pivot table:

> **Figure 64** — image omitted (see PDF page 60)

If the data source has multiple columns, be sure to enable the **Show Multiples** option. In this case, the widget displays a subdivided circle for each column in the data source.

<a id="D2DASH_chart_types_swirl"></a>

#### 5.4.11 Swirl Charts

> [!NOTE]
> Swirl charts are available only in dashboards, not in the Analyzer.

A swirl chart is similar to a pie chart. It displays one wedge (or group of wedges) for each row of the underlying pivot table. The following shows an example:

> **Figure 65** — image omitted (see PDF page 61)

This chart is based on the following pivot table:

> **Figure 66** — image omitted (see PDF page 62)

If the underlying pivot table has multiple columns, the swirl chart includes multiple wedges for any given row. For example:

> **Figure 67** — image omitted (see PDF page 62)

This chart is based on the following pivot table:

> **Figure 68** — image omitted (see PDF page 62)

<a id="D2DASH_chart_types_for_ens_bus_metrics"></a>

### 5.5 Displaying a Production Business Metric

This section discusses suitable ways to display production business metrics in charts. There are four general possibilities:

- The metric defines only one instance (the default) and does not define *AUTOHISTORY* for any of the properties. In this case, when you display the metric as a pivot table, it appears with one row as follows:

> **Figure 69** — image omitted (see PDF page 63)

  In this case, any kind of chart is suitable.

- The metric defines multiple instances and does not define *AUTOHISTORY* for any of the properties. In this case, when you display the metric as a pivot table, it appears as follows:

> **Figure 70** — image omitted (see PDF page 63)

  In this case, the most suitable chart types are [bar and column charts](#D2DASH_chart_types_bar) and [combo charts](#D2DASH_chart_types_combo).

- The metric defines only one instance (the default) and defines *AUTOHISTORY* for some or all of the properties. In this case, when you display the metric as a pivot table, it appears as follows:

> **Figure 71** — image omitted (see PDF page 63)

  In this case, the most suitable chart types are [bar and column charts](#D2DASH_chart_types_bar), [line charts](#D2DASH_chart_types_line_and_area), and [combo charts](#D2DASH_chart_types_combo).

  Or, if a given property does not specify *AUTOHISTORY*, the column for that property is empty except for the last row. You might prefer to display only the properties that specify *AUTOHISTORY*. To do so, you can add a [filter control](#D2DASH_control_filter_explicit) and filter the data to show only those properties. Note that you can hide this control from the user.

- The metric defines multiple instances *and* defines *AUTOHISTORY* for some or all of the properties. In this case, when you display the metric as a pivot table, the *AUTOHISTORY* is ignored by default, and the metric appears as follows:

> **Figure 72** — image omitted (see PDF page 63)

  In this case, the most suitable chart types are [bar and column charts](#D2DASH_chart_types_bar) and [combo charts](#D2DASH_chart_types_combo).

  To force the metric to display the *AUTOHISTORY*, you can add a [filter control](#D2DASH_control_filter_explicit) and filter the data to show only one instance. Note that you can hide this control from the user. When filtered to display one instance, the metric appears as follows:

> **Figure 73** — image omitted (see PDF page 64)

  In this case, the most suitable chart types are [bar and column charts](#D2DASH_chart_types_bar), [line charts](#D2DASH_chart_types_line_and_area), and [combo charts](#D2DASH_chart_types_combo).

<a id="D2DASH_chart_options"></a>

## 6 Customizing the Appearance of a Chart Widget

The system provides a rich set of options that you can use to customize the appearance of a chart widget on a [Business Intelligence dashboard](D2GS.md#D2GS_ch_intro). To access these options, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), and use the options in the **Chart and Pivot** section. The following submenus affect the appearance of a chart:

- **Chart Settings > Chart Type** — Enables you to select a chart type.
- **Chart Settings > Size & Appearance** — Provides options to control the [chart overall](#D2DASH_chart_options_size_and_appearance).
- **Chart Settings > Titles & Labels** — Provides options to control the text and formatting of [titles and labels](#D2DASH_chart_options_titles_and_labels) on the chart.
- **Chart Settings > No Data Warnings** — Provides options to control [an optional warning](#D2DASH_chart_options_nodata) if there is no data to display.
- **Chart Settings > Colors & Style** — Provides options to control [colors and line styles](#D2DASH_chart_options_colors_and_style) in the chart.
- **Chart Settings > x Axis** — Provides options to customize the text and formatting of the [x-axis](#D2DASH_chart_options_x_axis) of the chart.
- **Chart Settings > y Axis** — Provides options to customize the text and formatting of the [y-axis or y-axes](#D2DASH_chart_options_y_axis) of the chart.
- **Chart Settings > Series Details** — Provides options to customize how each [series](#D2DASH_chart_options_series_details) (row of the data source) is displayed.
- **Chart Legend** — Provides options to disable, enable, and customize the [chart legend](#D2DASH_chart_options_chart_legend).

The following subsections provide details.

> [!NOTE]
> The easiest way to systematically alter the appearance of dashboards is to define and use themes, which are discussed in [Defining and Using Themes](#D2DASH_ch_themes). Themes use the options described in many of the following subsections.

<a id="D2DASH_chart_options_size_and_appearance"></a>

### 6.1 Size and Appearance Options

To customize the overall size and appearance of a chart, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Chart Settings > Size & Appearance**, and use the options listed there. The following options are available:

- **Margins** — Use this submenu to customize the margins of the chart. Use the **Top**, **Left**, **Right**, and **Bottom** sliders to separately control the top, left, right, and bottom margins. For each margin, use the **Units** setting to specify the margin either as a percentage of the widget size or in pixels.

  Or specify **Units** as **Auto** to use the default margins.

- **Multiples** — Select this option to display one chart for each series (row of the data source). For example:

> **Figure 74** — image omitted (see PDF page 66)

  This option is recommended for [pie charts](#D2DASH_chart_types_pie) and [tree maps](#D2DASH_chart_types_tree_map).

- **Pivot** (applies only to charts that have x- and y-axes) — Select this option to switch the x- and y-axes.
- **Stacked** (applies only to charts that have x- and y-axes) — Select this option to display the series (rows of the data source) in stacked form. For example:

> **Figure 75** — image omitted (see PDF page 66)

  This option affects only the series that are displayed as bars.

- **Filled** (applies only to [line and area charts](#D2DASH_chart_types_line_and_area)) — Select this option to control whether the system fills in the area below the series lines on the chart.
- **Appearance** — Use this option to control whether the chart is displayed with a three-dimensional appearance. For example:

> **Figure 76** — image omitted (see PDF page 67)

- **Zoom** — Enable this option to display zoom buttons on the lower left of the chart. For example:

> **Figure 77** — image omitted (see PDF page 67)

  This option applies only to charts that have x- and y-axes.

- **Pie Height** (applies only to [pie charts](#D2DASH_chart_types_pie)) — Use this option to control the height of the pie chart, if **Appearance** is **3D**. For example:

> **Figure 78** — image omitted (see PDF page 67)

- **Pie Size** (applies only to [pie charts](#D2DASH_chart_types_pie)) — Use this option to control the radius of the pie chart.
- **Pie Hole Size** (applies only to [pie charts](#D2DASH_chart_types_pie)) — Use this option to control the size of the pie hole. For example:

> **Figure 79** — image omitted (see PDF page 68)

  The default hole size is zero.

- **Quadrant** (applies only to [bubble charts](#D2DASH_chart_types_bubble)) — Select this option to divide the chart into quadrants, marked by different colors. For example:

> **Figure 80** — image omitted (see PDF page 68)

- **Radius** (applies only to [bubble charts](#D2DASH_chart_types_bubble)) — Use this option to control the basic size of the bubbles in a bubble chart.
- **Opacity** (applies only to [bubble charts](#D2DASH_chart_types_bubble)) — Use this option to control the opacity of the bubbles in a bubble chart.
- **Regression** (applies only to [bubble charts](#D2DASH_chart_types_bubble)) — Select this option to display a regression line on the chart. For example:

> **Figure 81** — image omitted (see PDF page 69)

- **Separate Series Scale** (applies only to [swirl charts](#D2DASH_chart_types_swirl)) — Controls the scaling of the wedges, in the case when the underlying pivot table has multiple columns. By default, the chart uses a single scale to determine the size of each wedge, and the wedge for the maximum of one column is likely to be different from the wedge for the maximum of another column. (For examples, see **Plot By**.)

  If **Separate Series Scale** is **On**, the chart uses a separate scale for each column, and the maximum wedge for any column is the same size, as in the following example (which uses both Patient Count and Allergy Count as columns) :

> **Figure 82** — image omitted (see PDF page 69)

- **Invert** (applies only to [swirl charts](#D2DASH_chart_types_swirl)) — Click **On** to display the labels in the outer area of the chart, rather than within the center. For example:

> **Figure 83** — image omitted (see PDF page 70)

- **Gap** (applies only to [swirl charts](#D2DASH_chart_types_swirl)) — Use this to control the size of the gaps between the wedges. The following shows an example with a minimal gap:

> **Figure 84** — image omitted (see PDF page 70)

- **Plot By** (applies only to [swirl charts](#D2DASH_chart_types_swirl)) — Controls how the wedges are colored; this is particularly useful if the underlying pivot table displays multiple columns. If you click **items**, the chart uses similar colors for the all wedges that belong to the same row in the pivot table on which this chart is based. For example, the following swirl chart is based on a pivot table that uses Patient Count and Allergy Count for columns. Notice that, for example, Sunday has two wedges of similar color; one is for Patient Count and the other is for Allergy Count.

> **Figure 85** — image omitted (see PDF page 71)

  If you click **series**, the chart uses a single color for the all wedges that belong to the same column, so that the chart has a separate color for each column. For example, the following swirl chart is the same as the preceding except that **Plot** **By** is set to **series**:

> **Figure 86** — image omitted (see PDF page 71)

<a id="D2DASH_chart_options_titles_and_labels"></a>

### 6.2 Title and Label Options

To customize the titles and labels of a chart, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Chart Settings > Titles & Labels**, and use the options listed there. The following options are available:

- **Title** — Use this option to specify an optional title within the chart. For example:

> **Figure 87** — image omitted (see PDF page 72)

- **Title Style** — Use this submenu to control the [text style](#D2DASH_widget_chart_text_style) of the chart title. For example:

> **Figure 88** — image omitted (see PDF page 72)

- **Subtitle** — Use this option to specify an optional subtitle within the chart. See the example for **Title**.
- **Subtitle Style**— Use this submenu to control the [text style](#D2DASH_widget_chart_text_style) of the chart subtitle. See the example for **Title Style**.
- **Title Align** — Use this option to control the alignment of the chart title and subtitle. These titles can be left-aligned, centered, or right-aligned.
- **Title Box** — Use this submenu to add an optional [box](#D2DASH_widget_line_style) around the chart title and subtitle. For example:

> **Figure 89** — image omitted (see PDF page 73)

- **Title Image** — Use this option to add an optional image to the title. For example:

> **Figure 90** — image omitted (see PDF page 73)

  In this example, the titles are also left-aligned (see the **Title Align** option).

- **Image Width**, **Image Height**, **Image Top**, and **Image Left** — Use these options to control the size and position of the optional title image.
- **Labels** — Enable this option to display labels for the axes of the chart. The following shows a chart with labels displayed:

> **Figure 91** — image omitted (see PDF page 74)

  This example also uses the **Value Labels** option (which controls the labels shown at the top of each column).

  To understand which labels are controlled by this option, recall that the axes of the chart are determined by the axes of the pivot table on which the chart is based. For example, the preceding chart is based on a pivot table whose x-axis (rows) displayed No Channel, Online, and Retail and whose y-axis (columns) displayed Revenue.

- **Label Style**— Use this submenu to control the [text style](#D2DASH_widget_chart_text_style) of the chart labels. For example:

> **Figure 92** — image omitted (see PDF page 74)

- **Label Length**— Use this option to specify the maximum length of the labels; any additional characters are truncated. For example:

> **Figure 93** — image omitted (see PDF page 75)

  In this example, **Label Length** is 5.

- **Axis Title**— Use this submenu to control the [text style](#D2DASH_widget_chart_text_style) of the axis titles. For example:

> **Figure 94** — image omitted (see PDF page 75)

  You can also separately control the style of the [x-axis](#D2DASH_chart_options_x_axis) and the [y-axis or y-axes](#D2DASH_chart_options_y_axis).

- **Value Labels** (applies only to [bar charts](#D2DASH_chart_types_bar)) — Select this option to display a label above or next to each column, indicating the value displayed by the column. For examples, see **Labels** and **Value Style**.
- **Value Style**— Use this submenu to control the [text style](#D2DASH_widget_chart_text_style) of the value labels. For example:

> **Figure 95** — image omitted (see PDF page 76)

  This example also uses a non-default option (**#.###**) for **Value Format**. See the next item.

- **Value Format**— Use this option to control the [numeric formatting](#D2DASH_widget_formatString) of the value labels. See the example for **Value Style**.

<a id="D2DASH_chart_options_nodata"></a>

### 6.3 No Data Warning

To customize the appearance of a chart when there is no data to display, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Chart Settings > No Data Warning**, and use the options listed there. The following options are available:

- **No Data Message** — Type the message to display if there is no data to display in this chart.
- **Warn if no data?** — Select **ON** to display the given message if there is no data. The message is shown in a box in the widget as shown after this list. The default is **OFF**.
- **Background opacity** — Specify the opacity of the background of the box that contains the given message. The value 1 means 100%.
- **Background color** — Select the color of the box that contains the given message.
- **Message color** — Select the color of the message.

The following shows an example:

> **Figure 96** — image omitted (see PDF page 76)

<a id="D2DASH_chart_options_colors_and_style"></a>

### 6.4 Color and Style Options

To customize the colors and line styles in a chart, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Chart Settings > Colors & Style**, and use the options listed there. The following options are available:

- **Series Scheme** — Select a scheme, which is a set of colors to use for the series shown in this chart.
- **Background** — Use this submenu to specify the style of the background that surrounds the chart. For example:

> **Figure 97** — image omitted (see PDF page 77)

- **Plot Area** — Use this submenu to specify the style of the plot area of the chart. For example:

> **Figure 98** — image omitted (see PDF page 77)

- **Plot Style** — Use this submenu to specify the style of the series that are plotted in the chart. This submenu affects only bar charts, area charts, and pie charts.

  For example:

> **Figure 99** — image omitted (see PDF page 78)

  The **Plot Style** menu treats all series in the same way. Also note that this menu overrides the options in **Chart Settings** **> Series Details**; see [Series Details](#D2DASH_chart_options_series_details).

- **Grid Style** — Use this submenu to specify the style of the grid (if any) displayed within the chart. For example:

> **Figure 100** — image omitted (see PDF page 78)

- **Axis Line Style** — Use this submenu to specify the style of the axis lines. For example:

> **Figure 101** — image omitted (see PDF page 78)

- **Base Line Style** — Use this submenu to specify the style of the base line (if any) in the chart.

  For example:

> **Figure 102** — image omitted (see PDF page 79)

  To specify a base line, see the **Base Value** option in the [next section](#D2DASH_chart_options_x_axis).

- **Line Style** — Use this submenu to specify the style of the lines (if any) displayed in the chart. For example:

> **Figure 103** — image omitted (see PDF page 79)

- **Markers Visible** — Enable this option to display markers in the chart.
- **Marker Style** — Use this submenu to specify the style of the markers (if any) displayed in the chart. For example:

> **Figure 104** — image omitted (see PDF page 79)

- **Marker Size** — Use this option to modify the size of the markers (if any).
- **Indicators Visible** — Enable this option to display crosshairs when a user selects an item in the chart. For example:

> **Figure 105** — image omitted (see PDF page 80)

- **Indicator Style** — Use this submenu to specify the style of the indicator (if any) displayed in the chart. See the previous item.
- **Band Upper** — Type a value to define an upper area of this axis that is styled as a band. The following example uses both **Band Upper** (specified as 60) and **Band Lower** (specified as 20):

> **Figure 106** — image omitted (see PDF page 80)

- **Upper Style** — Use this submenu to specify the style of the upper band, if any.
- **Band Lower** — Type a value to define a lower area of this axis that is styled as a band. See the example for **Band Upper**.
- **Lower Style** — Use this submenu to specify the style of the lower band, if any.
- **Stripes** — Use this option to add stripes to this axis. For example:

> **Figure 107** — image omitted (see PDF page 81)

  This example also uses **Stripe Style**.

- **Stripe Style** — Use this submenu to specify the style of the stripes, if any.
- **Border Style** — Use this submenu to specify the style of the border of the chart. The border surrounds the plot area, and is enclosed by the background. The following shows an example:

> **Figure 108** — image omitted (see PDF page 81)

  This example also uses a non-default value for **Border Radius**, discussed later in this list.

- **Border Offset** — Use this option to modify the position of the border, relative to the background.
- **Border Radius** — Use this option to modify the radius of the corners of the border. By default, these corners are right angles. For a non-default example, see **Border Style**.
- **Data-driven Colors**, **Termlist** option — Use this option to specify a set of CSS colors to use for specific series in this widget. To use this option, first use the Term List Manager (see [*Defining Models for InterSystems Business Intelligence*](D2MODEL.md)) and define a term list as follows:
  - The key for each item must be the exact display name of a series in this widget.
  - The value for the item must be a CSS color value. You can use any legal CSS color name. You can find these at [https://www.w3.org/TR/css3-color/](https://www.w3.org/TR/css3-color/) and other locations on the Internet.

The following shows an example:

> **Figure 109** — image omitted (see PDF page 82)

Then, for the **Data-driven Colors**, **Termlist** option, type the exact name of the term list.

If this term list does not include a term for a given series in the widget, the system displays that series in gray.

Note that this feature does not provide any support for localization.

For details on the submenus, see [Specifying Line Styles](#D2DASH_widget_line_style).

<a id="D2DASH_chart_options_x_axis"></a>

### 6.5 x-Axis Options

To customize the x-axis of a chart, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Chart Settings > x Axis**, and use the options listed there. The following options are available:

- **Axis Title** — Specify the title to use on the x-axis. By default, this title is taken from the data source.
- **Major Grid** — Use this option to enable or disable lines that mark major positions on the x-axis. By default, these lines are on.
- **Major Style** — Use this submenu to customize the [style](#D2DASH_widget_line_style) of the lines that mark major positions on the x-axis. In the following example, **Major Style** is specified for both the x- and y-axes:

> **Figure 110** — image omitted (see PDF page 82)

- **Minor Grid** — Use this option to enable or disable lines that mark minor positions on the x-axis. By default, these lines are off. In the following example, these lines are on for both the x- and y-axes:

> **Figure 111** — image omitted (see PDF page 83)

- **Minor Style** — Use this submenu to customize the [style](#D2DASH_widget_line_style) of the lines that mark minor positions on the x-axis.
- **Label Position** — Specifies the position (top or bottom) of the x-axis. By default, this axis is on the bottom. The following shows this axis at the top of the chart:

> **Figure 112** — image omitted (see PDF page 83)

- **Label Style** — Use this submenu to specify the [text style](#D2DASH_widget_chart_text_style) of the labels of the x-axis. For example:

> **Figure 113** — image omitted (see PDF page 84)

  This example also uses the **Label Angle** option.

- **Label Angle** — Use this option to specify the angle of the labels of the x-axis. See the example for **Label Style**.
- **Axis Type** — Optionally select `%` to express the values on the x-axis as percentages. If you select this option, the system multiplies the values by 100 and displays `%` at the end of each value.
- **Min Value** — Use this option to specify the minimum x value shown in the chart. If you use this option, the chart is rescaled to start at this minimum x value, and lower data points are ignored.
- **Max Value** — Use this option to specify the maximum x value shown in the chart. If you use this option, the chart is rescaled to end at this maximum x value, and higher data points are ignored.
- **Base Value** — Use this option to add a reference line at the given value. For example, the following chart has a reference line at the value of 50:

> **Figure 114** — image omitted (see PDF page 84)

  This example also uses the **Base Line Style** option in **Chart Settings > Colors & Style**; see the [previous section](#D2DASH_chart_options_colors_and_style).

The same options are available when you customize a [y-axis](#D2DASH_chart_options_y_axis).

<a id="D2DASH_chart_options_y_axis"></a>

### 6.6 y-Axis or Axes Options

To customize the y-axis or y-axes of a chart, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Chart Settings > y Axis**, and use the options listed there. This menu lists the y-axes currently defined in this chart. For example:

> **Figure 115** — image omitted (see PDF page 85)

Here, you can do the following:

- Add a y-axis. To do so, click the plus sign button. The system immediately adds a y-axis.
- Remove a y-axis. To do so, click the X button in the row for that axis.
- Rearrange the y-axes. To do so, drag the axis handles to the left of the axis names.
- Customize a y-axis. To do so, click its name to display a submenu of options. For details on this submenu, see the [previous section](#D2DASH_chart_options_x_axis).

  Some options, include **Major Grid**, **Major Style**, **Minor Grid**, and **Minor Style**, are supported only for the primary y-axis.

<a id="D2DASH_chart_options_series_details"></a>

### 6.7 Series Detail Options

The system uses a default set of colors that it uses for each series (a row in the data source). You can override these. For line charts, you can also customize the markers used for the data points.

To customize how each series is displayed in a chart, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Chart Settings > Series Details**, click a series, and then use the options listed there.

For each series, you can modify the following options (depending on the chart type):

- **Color** — Specify the color for this series.

  For information on specifying colors, see [Specifying Table Text Styles](#D2DASH_widget_text_style).

- **y Axis** — Specify the y-axis with which to associate this series (either 1 or 2).

  Note that both y-axes are displayed in the same position by default. To change this position; see the **Label Position** option in **Chart Settings > Y Axis**.

- **Plot Type** ([combo](#D2DASH_chart_types_combo) charts) — Specify the plot type to use for this series.
- **Marker Shape** ([line](#D2DASH_chart_types_line_and_area), [area](#D2DASH_chart_types_line_and_area), [combo](#D2DASH_chart_types_combo), and [time](#D2DASH_chart_types_time) charts) — Specify the marker shape to use for data points displayed in this series.

The following shows an example:

> **Figure 116** — image omitted (see PDF page 86)

<a id="D2DASH_chart_options_chart_legend"></a>

### 6.8 Chart Legend Options

To customize the legend of a chart, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Chart Legend**, and use the options listed there. The following options are available:

- **Position** — Select an option to specify the location (if any) of the chart legend. Select **right**, **left**, **top**, **bottom**, or **none**.
- **Title** — Specify the title to show in the chart legend, if you want to override the default title, which is based on the chart definition.
- **Show Title** — Select **ON** to display the chart legend title. Or select **OFF** to hide it.
- **Border** — Use this submenu to specify the border around the chart legend. The following shows an example:

> **Figure 117** — image omitted (see PDF page 86)

- **Background** — Specify the color of the background of the chart legend. See the preceding example.
- **Opacity** — Specify the opacity of the chart legend. The value 1 means 100%.
- **Font** — Specify the typeface of the chart legend.
- **Font Size** — Specify the size of the text of the chart legend.
- **Text Color** — Specify the style of the text of the chart legend. The following shows an example that uses this option and other style options:
- **Text Style** — Specify the style of the text of the chart legend.
- **Padding** — Specify the horizontal and vertical padding before and after the legend.
- **Width** — Specify the width of the legend.
- **Height** — Specify the height of the legend.
- **Show Box Shadow** — Control whether the legend displays a faint shadow for each box in the legend. The shadow is displayed by default. The following magnified view shows an example:

> **Figure 118** — image omitted (see PDF page 87)

  If **Show Box Shadow** is **OFF**, the same legend appears as follows:

> **Figure 119** — image omitted (see PDF page 87)

<a id="D2DASH_ch_meter"></a>

## 7 Adding Meter Widgets

This page describes how to add meter widgets to a [Business Intelligence dashboard](D2GS.md#D2GS_ch_intro).

<a id="D2DASH_meter_adding"></a>

### 7.1 Adding a Meter Widget

To add a meter widget:

1. Click **Menu > Add New Widget...**.
2. Click **Meter**.
3. Click a meter type.
4. For **Data source**, do one of the following:

  **•**

  Click the Search button   and then select a [data source](#D2DASH_dashboard_data_source_kinds).

  - Use the **Link to** drop-down list to select another widget on the same dashboard.

Most InterSystems IRIS Business Intelligence data sources can have multiple rows and columns. When you display any of these in a meter widget, the widget uses only the first row of data. Any additional rows are ignored.

5. Optionally specify the basic settings, as described in [Adding a Widget to a Dashboard](#D2DASH_dashboard_widget_adding).

  Also see [Basic Meter Options](#D2DASH_meter_options), in this page.

6. Click **OK**.
7. Add at least one property, as described in [Adding Properties](#D2DASH_widget_properties).

  This property becomes a meter within the meter widget. For example, the following meter widget has three properties:

> **Figure 120** — image omitted (see PDF page 89)

  By default, the type of each meter is the same as the type of the parent meter widget, but you can modify the type for individual meters.

  For additional details, see the [following subsection](#D2DASH_meter_properties).

8. Optionally configure the widget further as described in the rest of this page, which discusses the following kinds of meters:
  - [Speedometers](#D2DASH_meter_speedometer)
  - [Text meters](#D2DASH_meter_text)
  - [Fuel gauges](#D2DASH_meter_fuel_gauge)
  - [Traffic lights](#D2DASH_meter_traffic_light)
  - [Light bars](#D2DASH_meter_light_bar)
  - [Smileys](#D2DASH_meter_smiley)

For examples and a comparison, see the [next section](#D2DASH_meter_types).

9. Optionally add controls, as described in [Adding Widget Controls](#D2DASH_ch_control).

<a id="D2DASH_meter_properties"></a>

#### 7.1.1 Data Sources, Properties, and Meters

A *meter widget* has multiple *properties*, each of which is displayed as a separate meter within the widget. Consider the preceding example, which shows a widget with three properties, each shown in a separate speedometer.

Most InterSystems IRIS Business Intelligence data sources can have multiple rows and columns. When you display any of these in a meter widget, the widget uses only the first row of data. Any additional rows are ignored.

For the first row of data, each column of the data source can be displayed as a property of the meter widget, that is, as a separate meter within the widget. In the examples shown here, all the meters in a meter widget are of the same type, but you can configure the widget to use different types within a single widget.

<a id="D2DASH_meter_behavior"></a>

### 7.2 Specifying Widget Settings for a Meter

For a meter, the **Widget Settings** menu has the following options:

**•**

**Print** — Select this option to include the Print button   on the toolbar. This button enables users to print the widget to a PDF file. For further details and requirements, see the section [Customizing Print Settings for a Widget](#D2DASH_widget_print_settings).

**•**

**Analyzer** — Select this option to include the Mini Analyzer button   on the toolbar. This button enables the users to open the data source in the Mini Analyzer.

This option is supported only when the data source is a pivot table.

This menu includes additional options that control the look of the meter; the options depend on the kind of meter. The rest of the article provides the details.

> [!NOTE]
> These options add a button to the toolbar. If you use these options, be sure the toolbar is visible (its display is controlled via the **Toolbar** option in **Settings**). See [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).

<a id="D2DASH_meter_types"></a>

### 7.3 Meter Types

The system provides the following types of meter:

**Meter TypeExampleBasicsNotes**

| Meter Type | Example | Basics | Notes |
| --- | --- | --- | --- |
| Speedometer |  | Range options<br>control the<br>possible positions<br>of the needle | • The actual value is always<br>shown in the box.<br>• You can add thresholds within<br>the scale, shown as different<br>color bands in the scale.<br>• You can add a target value<br>shown as a line on the scale. |
| Text meter |  | Meter displays the<br>actual value and a<br>label |  |
| Fuel gauge |  | Range options<br>control the<br>possible positions<br>of the needle | • The actual value is always<br>shown in the box.<br>• You can add thresholds within<br>the scale, shown as warning<br>lights at the top and bottom. |
| Traffic light |  | Threshold options<br>control the use of<br>the three lamps | • By default, a high value is con-<br>sidered bad and is shown as a<br>red lamp.<br>• You can reverse the sense of<br>the meter by reversing the high<br>and low range values. |

> **Figure 121** — image omitted (see PDF page 93)

> **Figure 122** — image omitted (see PDF page 93)

> **Figure 123** — image omitted (see PDF page 93)

> **Figure 124** — image omitted (see PDF page 93)

| Meter Type | Example | Basics | Notes |
| --- | --- | --- | --- |
| Light bar |  | Range options<br>control the bars<br>and their colors | • By default, a high value is con-<br>sidered bad and is shown with<br>all bars lit, including a red bar at<br>the top.<br>• You can reverse the sense of<br>the meter by reversing the high<br>and low range values.<br>• You can add thresholds within<br>the scale, shown as warning<br>lights at the top and bottom. |
| Smiley face |  | Range options<br>control the<br>possible shapes of<br>the smile or frown | • By default, a high value is con-<br>sidered good and is shown as a<br>smile.<br>• You can reverse the sense of<br>the meter by reversing the high<br>and low range values. |

> **Figure 125** — image omitted (see PDF page 94)

> **Figure 126** — image omitted (see PDF page 94)

<a id="D2DASH_meter_options"></a>

### 7.4 Basic Meter Options

For any meter widget, you can customize a set of basic options. To customize the widget, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Meters**, and use the options listed there. The following submenus are available:

- **Settings** — Use this submenu to customize the entire meter widget. This submenu provides the following options:
  - **Format** — Select an option to control the [numeric formatting](#D2DASH_widget_formatString) of all meters in this meter widget. For example:

**–**

    **Analyzer** — Use this option to control whether this widget displays the Mini Analyzer   button.

    This option is supported only when the [data source](#D2DASH_dashboard_data_source_kinds) is a pivot table.

  - **High value color** — Select the color to use for the section of the meter that displays values higher than the **Upper** **Threshold** option, which you specify in the *meter name* submenu.

    This option applies only to speedometers.

  - **Low value color** — Select the color to use for the section of the meter that displays values lower than the **Lower** **Threshold** option, which you specify in the *meter name* submenu.

    This option applies only to speedometers.

  - **Background color** — Select the color to use for the background around the meter widget.
  - **Background opacity** — Use this option to specify the opacity of the background. The value 1 means 100%.
- *meter name* — Use this submenu to customize an individual meter ([property](#D2DASH_widget_properties)) within the meter widget. This submenu provides the following options:
  - **Type** — Select the meter type. The default type is the meter type that you specify in the parent widget, as described in the [previous section](#D2DASH_meter_adding).
  - **Data Property** — Select the property to display in this meter.
  - **Label** — Specify the label for this meter.
  - **Label Style** — Use this submenu to specify the color, font size, typeface, and so on for the label of this meter. For example:
  - **Apply Style to All Meters** — Use this option to copy the styles from this meter to all other meters within this meter widget.

Other options depend on the kind of meter; see the following sections:

  - [Speedometers](#D2DASH_meter_speedometer)
  - [Text meters](#D2DASH_meter_text)
  - [Fuel gauges](#D2DASH_meter_fuel_gauge)
  - [Traffic lights](#D2DASH_meter_traffic_light)
  - [Light bars](#D2DASH_meter_light_bar)
  - [Smileys](#D2DASH_meter_smiley)

> [!NOTE]
> The easiest way to systematically alter the appearance of dashboards is to define and use themes, which are discussed in [Defining and Using Themes](#D2DASH_ch_themes). Themes use many of the options described in this page.

<a id="D2DASH_meter_speedometer"></a>

### 7.5 Customizing Speedometers

The speedometer is a round gauge with a needle that moves from lower left, all the way around to lower right, to indicate a value within a specific range. The gauge has tick marks with numeric labels. In the following example, the gauge extends from 0 to 100:

> **Figure 127** — image omitted (see PDF page 96)

The speedometer includes an odometer box at the bottom; this box always displays the actual value from the [data source](#D2DASH_dashboard_data_source_kinds), even if that value does not fall within the range of the gauge.

To customize a speedometer, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Meters**, click a meter name, and use the options listed there. The following options are available:

- *Common options* — See [Customizing Meters](#D2DASH_meter_options), earlier in this page.
- **Upper Range** and **Lower Range** — Use these options to specify the lowest and highest numbers displayed on the speedometer gauge. In the following example, these options are 20 and –20, respectively.

> **Figure 128** — image omitted (see PDF page 96)

- **Upper Threshold** — Use this option to specify the upper threshold value for the speedometer gauge; values above this are displayed in a contrasting color. In the following example, this option is 100:

> **Figure 129** — image omitted (see PDF page 96)

  Use the **Widget Settings** menu to control the color used in the threshold area. See [Customizing Meters](#D2DASH_meter_options), earlier in this page.

- **Lower Threshold** — Use this option to specify the lower threshold value for the speedometer gauge; values below this are displayed in a contrasting color. In the following example, this option is 50:

> **Figure 130** — image omitted (see PDF page 97)

  Use the **Widget Settings** menu to control the color used in the threshold area. See [Customizing Meters](#D2DASH_meter_options), earlier in this page.

- **Target Value** — Use this option to add a target line to the speedometer gauge. For example:

> **Figure 131** — image omitted (see PDF page 97)

- **Outer Circle** — Use this submenu to specify the color and style of the outer circle of the speedometer. For example:

> **Figure 132** — image omitted (see PDF page 97)

- **Mid Circle** — Use this submenu to specify the color and style of the middle circle of the speedometer. For example:

> **Figure 133** — image omitted (see PDF page 98)

- **Ring** — Use this submenu to specify the color and style of the ring just within the middle circle. For example:

> **Figure 134** — image omitted (see PDF page 98)

- **Inner Circle** — Use this submenu to specify the color and style of the inner circle. For example:

> **Figure 135** — image omitted (see PDF page 98)

- **Nub** — Use this submenu to specify the color and style of the nub at the center of the speedometer. For example:

> **Figure 136** — image omitted (see PDF page 98)

- **Needle** — Use this submenu to specify the color and style of the needle. For example:

> **Figure 137** — image omitted (see PDF page 99)

- **Thin Needle** — Use this option to display a thin needle. For example:

> **Figure 138** — image omitted (see PDF page 99)

- **Separator** — Use this submenu to specify the color and style of the separators that radially divide the speedometer. For example:

> **Figure 139** — image omitted (see PDF page 99)

- **Odometer Box** — Use this submenu to specify the color and style of the odometer box. For example:
- **Odometer** — Use this submenu to specify the color and style of the value shown in the odometer box. For example:
- **Value Style** — Use this submenu to specify the color and style of the values marked on the speedometer gauge. For example:

> **Figure 140** — image omitted (see PDF page 100)

> [!NOTE]
> The easiest way to systematically alter the appearance of dashboards is to define and use themes, which are discussed in [Defining and Using Themes](#D2DASH_ch_themes). Themes use many of the options described in this page.

<a id="D2DASH_meter_text"></a>

### 7.6 Customizing Text Meters

The text meter displays the given value as text:

> **Figure 141** — image omitted (see PDF page 100)

To customize a text meter, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Meters**, click a meter name, and use the options listed there. The following options are available:

- *Common options* — See [Customizing Meters](#D2DASH_meter_options), earlier in this page.
- **Background** — Use this submenu to customize the outline and fill of the meter. For example:

> **Figure 142** — image omitted (see PDF page 100)

- **Fill** — Use this submenu to customize the appearance of the value shown in the meter. For example:

> **Figure 143** — image omitted (see PDF page 100)

- **Low Style** — Use this submenu to customize the appearance of the value, when the value is below **Lower Threshold**.
- **High Style** — Use this submenu to customize the appearance of the value, when the value is above **Upper Threshold**.

> [!NOTE]
> The easiest way to systematically alter the appearance of dashboards is to define and use themes, which are discussed in [Defining and Using Themes](#D2DASH_ch_themes). Themes use many of the options described in this page.

<a id="D2DASH_meter_fuel_gauge"></a>

### 7.7 Customizing Fuel Gauges

The fuel gauge is a narrow, vertical gauge with a needle that moves from left to right to indicate a value within a specific range (specified by **Lower Range** and **Upper Range**). The gauge distributes marks or “ticks” proportionally across its range, with **Lower Range** at left.

The fuel gauge displays its current value in a text box at the center of the gauge.

> **Figure 144** — image omitted (see PDF page 101)

To customize a fuel gauge, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Meters**, click a meter name, and use the options listed there. The following options are available:

- *Common options* — See [Customizing Meters](#D2DASH_meter_options), earlier in this page.
- **Upper Range** and **Lower Range** — Use these options to specify the range of values represented by tick marks on the fuel gauge.
- **Upper Threshold** — Use this option to add a warning light to the right end of the meter. This warning light changes color when the meter value is equal to or greater than **Upper Threshold**. For example:

> **Figure 145** — image omitted (see PDF page 101)

- **Lower Threshold** — Use this option to add a warning light to the left side of the meter. This warning light changes color when the meter value is equal to or lower than **Lower Threshold**. For example:

> **Figure 146** — image omitted (see PDF page 101)

- **Body Style** — Use this submenu to control the outline and fill of the meter. For example:

> **Figure 147** — image omitted (see PDF page 102)

> [!NOTE]
> The easiest way to systematically alter the appearance of dashboards is to define and use themes, which are discussed in [Defining and Using Themes](#D2DASH_ch_themes). Themes use many of the options described in this page.

<a id="D2DASH_meter_traffic_light"></a>

### 7.8 Customizing Traffic Lights

The traffic light consists of three round lamps in a column. From top to bottom, the lamps are red, yellow, and green.

> **Figure 148** — image omitted (see PDF page 102)

To customize a traffic light, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Meters**, click a meter name, and use the options listed there. The following options are available:

- *Common options* — See [Customizing Meters](#D2DASH_meter_options), earlier in this page.
- **Upper Range**, **Lower Range**, **Lower Threshold** and **Upper Threshold**, — Use these options to control the three lamps in the traffic light. If **Upper Range** is greater than **Lower Range** (the default), this meter is lit as follows:
  - When the meter value is at or below **Lower Threshold**, the bottom lamp shows green.
  - When the meter value is between **Lower Threshold** and **Upper Threshold**, the center lamp shows yellow.
  - When the meter value is at or above **Upper Threshold**, the top lamp shows red.

The following figure demonstrates this logic:

|  | upper<br>range<br>upper<br>threshol<br>lower<br>threshol<br>lower<br>range | display red lamp<br>d value<br>display yellow lamp<br>d value<br>display green lamp |
| --- | --- | --- |
|  | rang<br>upp<br>thre<br>lowe<br>thre<br>lowe |  |

|  |  | upp<br>thr<br>low<br>thr |
| --- | --- | --- |
|  |  | t<br>l |

This system is useful when a large number indicates a condition that requires attention.

Sometimes a *low* number indicates a condition that requires attention. If so, you can reverse the sense of the meter; to do so, set **Lower Range** to a larger number than **Upper Range**. Then the red lamp indicates low values, and the green lamp indicates high values. When you reverse the range values, do not also reverse the threshold values.

- **Body Style** — Use this submenu to control the outline and fill of the meter. For example:

> **Figure 149** — image omitted (see PDF page 103)

> [!NOTE]
> The easiest way to systematically alter the appearance of dashboards is to define and use themes, which are discussed in [Defining and Using Themes](#D2DASH_ch_themes). Themes use many of the options described in this page.

<a id="D2DASH_meter_light_bar"></a>

### 7.9 Customizing Light Bars

The light bar provides a stack of lamps arranged in a vertical bar. The light bar is similar to the traffic light, but its larger number of lamps provide a sense of movement from one end of the scale to the other.

> **Figure 150** — image omitted (see PDF page 104)

To customize a light bar, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Meters**, click a meter name, and use the options listed there. The following options are available:

- *Common options* — See [Customizing Meters](#D2DASH_meter_options), earlier in this page.
- **Upper Range** and **Lower Range** — Use these options to specify the range of values represented by the light bar.

  The light bar is intended to appear “off” when the value is low, and fully lit when the value is high. The color of the bar shades from green (at the bottom of the scale) to yellow and red (at the top of the scale), implying that you should stop and address a problem when the value is high. This system is useful when a large number indicates a condition that requires attention.

  Sometimes a *low* number indicates a condition that requires attention. If so, you can reverse the sense of the meter; to do so, set **Lower Range** to a larger number than **Upper Range**. Then the fully lit lamp indicates low values, and the “off” lamp indicates high values. When you reverse the range values, do not also reverse the threshold values.

- **Upper Threshold** — Use this option to add a warning light to the upper end of the meter. This warning light changes color when the meter value is equal to or greater than **Upper Threshold**. For example:

> **Figure 151** — image omitted (see PDF page 104)

- **Lower Threshold** — Use this option to add a warning light to the lower end of the meter. This warning light changes color when the meter value is equal to or lower than **Lower Threshold**. For example:

> **Figure 152** — image omitted (see PDF page 105)

- **Body Style** — Use this submenu to control the outline and fill of the meter. For example:

> **Figure 153** — image omitted (see PDF page 105)

> [!NOTE]
> The easiest way to systematically alter the appearance of dashboards is to define and use themes, which are discussed in [Defining and Using Themes](#D2DASH_ch_themes). Themes use many of the options described in this page.

<a id="D2DASH_meter_smiley"></a>

### 7.10 Customizing Smiley Faces

The smiley face is the familiar yellow circle with two eyes and a smile. The mouth line changes depending on the value.

> **Figure 154** — image omitted (see PDF page 105)

To customize a smiley face, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Meters**, click a meter name, and use the options listed there. The following options are available:

- *Common options* — See [Customizing Meters](#D2DASH_meter_options), earlier in this page.
- **Upper Range** and **Lower Range** — Use these options to specify the range of values represented by the face, as follows:
  - The meter displays a smile when the meter value is near **Upper Range**.
  - The mouth is a horizontal line at the midpoint within the given range.
  - The meter displays a frown when the meter value is near **Lower Range**.

This system is useful when a large number indicates a positive condition, and a small number indicates a negative condition.

Sometimes a low number indicates a condition that requires attention. If so, you can reverse the sense of the meter. To do so, set **Lower Range** to a larger number than **Upper Range**. Then the smile occurs at low values, and the frown at high values.

- **Persona** — Use this option to control the type of face shown in this meter. For example:

> **Figure 155** — image omitted (see PDF page 106)

> [!NOTE]
> The easiest way to systematically alter the appearance of dashboards is to define and use themes, which are discussed in [Defining and Using Themes](#D2DASH_ch_themes). Themes use many of the options described in this page.

<a id="D2DASH_ch_scorecard"></a>

## 8 Adding Scorecard Widgets

This page describes how to add scorecard widgets to a [Business Intelligence dashboard](D2GS.md#D2GS_ch_intro).

<a id="D2DASH_scorecard_overview"></a>

### 8.1 Overview of Scorecards

A *scorecard widget* displays a set of rows like the following:

> **Figure 156** — image omitted (see PDF page 107)

You configure the columns of the scorecard, which can be the following:

- For a KPI or production business metric, you can use each property of that item as a column of the scorecard.
- For a pivot table, you can use each column of that item as a column of the scorecard.

In any case, you select the items to use as columns of the scorecard, and you specify the order of the columns.

For information on creating pivot tables, see [*Using the Analyzer*](D2ANLY.md). For information on creating KPIs , see [*Implementing* *InterSystems Business Intelligence*](D2IMP.md). For information on creating production business metrics, see *Developing Productions*.

<a id="D2DASH_scorecard_onemeasure_in_sc"></a>

#### 8.1.1 One-Measure Pivot Tables in Scorecards

Note that if you create a pivot table that displays only one measure, you must create that pivot table in a specific way if you want to display that pivot table in a scorecard. Specifically, drag and drop the measure to the **Columns** box in the Analyzer, rather than the **Measures** box.

| Rows | Columns | Measures | Comments |
| --- | --- | --- | --- |
| Anything | One measure | Nothing | This pivot table can be displayed in a scorecard. |
| Anything | Nothing | One measure | This pivot table cannot be displayed in a scorecard. In this<br>case, the measure is used as an MDX filter and cannot be<br>configured as a property of the scorecard. |

<a id="D2DASH_scorecard_adding"></a>

### 8.2 Adding a Scorecard Widget

To add a scorecard widget:

1. Click **Menu > Add New Widget...**.
2. Click **ScoreCard**.
3. Click either **Regular** or **Big**.
4. For **Data source**, do one of the following:

  **•**

  Click the Search button   and then select a [data source](#D2DASH_dashboard_data_source_kinds).

  - Use the **Link to** drop-down list to select another widget on the same dashboard.
5. Optionally specify the basic settings, as described in [Adding a Widget to a Dashboard](#D2DASH_dashboard_widget_adding).
6. Click **OK**.
7. Optionally enable or disable the Mini Analyzer. For this, access to the **Widget Settings** menu and use the **Analyzer**

  option. This option controls whether this widget displays the Mini Analyzer   button.

  This option is supported only when the [data source](#D2DASH_dashboard_data_source_kinds) is a pivot table.

8. Add at least one [scorecard column](#D2DASH_scorecard_properties).
9. Optionally configure the widget further as described in the rest of this page.

10. Optionally add [widget controls](#D2DASH_ch_control).

<a id="D2DASH_scorecard_behavior"></a>

### 8.3 Specifying Widget Settings for a Scorecard

For a scorecard, the **Widget Settings** menu has the following options:

**•**

**Print** — Select this option to include the Print button   on the toolbar. This button enables users to print the widget to a PDF file. For further details and requirements, see [Customizing Print Settings for a Widget](#D2DASH_widget_print_settings).

**•**

**Analyzer** — Select this option to include the Mini Analyzer button   on the toolbar. This button enables the users to open the [data source](#D2DASH_dashboard_data_source_kinds) in the Mini Analyzer.

This option is supported only when the data source is a pivot table.

> [!NOTE]
> These options add a button to the toolbar. If you use these options, be sure the toolbar is visible (its display is controlled via the **Toolbar** option in **Settings**). See [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).

<a id="D2DASH_scorecard_properties"></a>

### 8.4 Adding Columns

A scorecard does not display any data until you add columns. A scorecard column is typically based on a property of the [data source](#D2DASH_dashboard_data_source_kinds). In some cases, though, a scorecard column simply displays the item name or number and does not use a property of the data source.

To add a column to a scorecard:

1. Access the Dashboard Editor and select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).
2. Click **Scorecard**.
3. Click **Columns**.

  The system displays a list of any columns defined for this scorecard. For example:

> **Figure 157** — image omitted (see PDF page 109)

4. Click the plus sign + button.

  The system displays a dialog box where you specify the column.

5. For **Value**, select a property of the [data source](#D2DASH_dashboard_data_source_kinds), type a numeric constant, or type a [formula](#D2DASH_scorecard_formulas).
6. Optionally specify the following additional items:
  - **Label** — Type a label or optionally click the check box to the right of **Label**. If you click the check box, the system uses the localized name of this property as the label; this option applies only when **Value** is a [data source](#D2DASH_dashboard_data_source_kinds) property.

    If you type a label, note that you can include `\n` to force a line break in the label.

  - **Hidden** — Select this option to hide this value.
  - **Value Column** — Select this option to configure the value in this column as the value of the row. This value is passed to any custom actions; see [Specifying the Value of a Row](#D2DASH_control_action_value).

    Select this option for only one data property of the widget.

  - **Format** — Type a [format string](#D2DASH_widget_formatString).
7. Click **OK**.
8. Configure the column as described in the rest of this page.

For information on deleting and rearranging columns, see [Managing Widget Properties](#D2DASH_widget_properties_manage).

<a id="D2DASH_scorecard_properties_config"></a>

### 8.5 Configuring a Scorecard Column

To configure a scorecard column:

1. Access the Dashboard Editor and select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).
2. Click **Scorecard**.
3. Click **Columns**.

  The system displays a list of any columns defined for this scorecard.

4. Select the column to configure.
5. Specify options as described after this list.
6. Save the dashboard.

The **Display** option controls most of the other choices for a property. For **Display**, you can choose one of the following:

| Display Option | Sample | See |
| --- | --- | --- |
| Item Number |  | Adding a Column of Row Numbers |
| Label |  | Adding a Column of Row Labels |
| Value |  | Adding a Column of Values |
| Arrow |  | Adding Arrows |
| Lamp | or | Adding Lamps |
| Trend Line |  | Adding Trend Lines and Trend Bars |
| Trend Bar |  |  |
| Plot Box |  | Adding Plot Boxes |
| Hidden | Not applicable; this property is<br>not visible. |  |

> **Figure 158** — image omitted (see PDF page 110)

The other options are as follows:

- **Value** — Specifies the value, if any, to display in this column. Select a property of the data source, type a numeric constant, or type a [formula](#D2DASH_scorecard_formulas).

  You can omit this option if **Display** is **Item Number** or **Label**.

- **Label** — Specifies a header for this column. You can include `\n` to force a line break in this label.
- **Cell Caption** — Specifies an optional caption to place within each cell in this column.

  For example:

> **Figure 159** — image omitted (see PDF page 111)

- **Header Align** — Specifies how to align the column header for this column.
- **Align** — Specifies how to align the values in this column.
- **Width** — Specifies the width of this column.

  You can also modify the widths of the columns in the **Size & Appearance** [menu](#D2DASH_scorecard_options_size_and_appearance) of the Dashboard Editor.

- **Show As** — Controls whether you display the value itself or the value as a percentage of another value, and so on. Select one of the following:
  - **Value** — Displays **Value**. This is the default setting.
  - **Conditional** — Displays **Value** if the given property is defined. If the property is not defined, the column is not displayed.
  - **Sum** — Displays the sum of the values given by **Value**.
  - **Target** — Displays **Target Value**.
  - **% of Sum** — Displays **Value** as a percentage of the total values given by **Value**.
  - **% of Target** — Displays **Value** as a percentage of the **Target Value** for the same row.
- **Summary** — Controls what to display, if anything, in the footer, for this column. Select one of the following:
  - **Sum** — The summary value is the sum of the values in the column.
  - **Avg** — The summary value is the average of the values in the column.
  - **Max** — The summary value is highest value in the column.
  - **Min** — The summary value is the lowest value in the column.
  - **Value** — The summary value is specified in terms of the summary values for other columns. If you select this option, the system displays the **Summary Value** field. In this field, specify a [formula](#D2DASH_scorecard_formulas) that refers to other columns in the scorecard. For example:

    ```
    =Sales-Cost
    ```

    To refer to a column, use the name that you specified for the **Label** of the column.

- **Format** — Specifies how to [format](#D2DASH_widget_formatString) numeric values in this column.
- **Style** — Controls the color and line style of the graphical objects, if any, in this column. See [Specifying Line Styles](#D2DASH_widget_line_style).
- **Min Value** and **Max Value** — Specify the minimum and maximum values to display if the column displays plot boxes, described [later](#D2DASH_scorecard_properties_plotbox) in this page.

  **Min Value** also affects [arrows](#D2DASH_scorecard_properties_arrow). **Max Value** also affects [lamps](#D2DASH_scorecard_properties_lamp).

- **Target Value** — Specifies the value to compare with the data values. Select a property of the [data source](#D2DASH_dashboard_data_source_kinds), type a numeric constant, or type a [formula](#D2DASH_scorecard_formulas).

  You can omit this if **Display** is **Item Number** or **Label**.

- **Lower** and **Upper** — Control the appearance of [plot boxes](#D2DASH_scorecard_properties_plotbox), described later in this page.
- **Value Column** — Select this if this column contains the value to pass to any custom actions.

<a id="D2DASH_scorecard_formulas"></a>

### 8.6 Specifying a Scorecard Formula

You can use formulas in the **Value** and **Target Value** options for a scorecard column. The rules are as follows:

- The first character must be an equals sign (`=`)
- The formula can include the following pieces:
  - Names of data source properties (as given in the **Value** drop-down list)

    You must enclose the name in square brackets if it includes a space or any character that would be interpreted as an operator.

    For example:

    ```
    =[Total Sales]/100
    ```

  - Numeric constants such as 100
  - String constants such as `"my string"`
  - Standard mathematical operators: `+` (addition), `-` (subtraction), `/` (division), and `*` (multiplication)
  - Logical comparison operators: `>` (greater than), `>=` (greater than or equal to), `=` (equal to), `<` (less than), and `<=` (less than or equal to)
  - Parentheses

The values 0 and `"0"` are treated as false, and all other numeric and string values are treated as true.

- The formula can also include the following functions:
  - IF(*test-value*,*value-if-test-true*,*value-if-test-false*) evaluates a value (*test-value*) and returns *value-if-test-true* if the logical value is true or returns *value-if-test-false* if the logical value is false.

    For example, the following formula returns 25:

    ```
    =IF(1,25,99)
    ```

    The following formula returns either `"abc"` or `"def"` depending on the value of the `PatCount` property:

    ```
    =IF(PatCount>1130,"abc","def")
    ```

  - AND(*value1*,*value2*,*value3*, ... ) returns true if all the given values are true.
  - OR(*value1*,*value2*,*value3*, ... ) returns true if at least one of the given values is true.
  - CONCAT(*value1*,*value2*,*value3*, ... ) and returns the concatenation of the given values.

You can use formulas in the following locations as well:

- For a plot box, in the options **Min Value**, **Max Value**, **Lower**, **Upper**, and **Base Value**. See [Adding Plot Boxes](#D2DASH_scorecard_properties_plotbox).
- For a column summary, in the **Summary Value** option. This option expresses the summary of a column in terms of the summaries for other columns.

  In this case, the formula cannot refer to scorecard properties; instead it can refer to scorecard columns, using their names given by the **Label** option.

<a id="D2DASH_scorecard_properties_itemnos"></a>

### 8.7 Configuring a Column of Row Numbers

A scorecard can include a column of row numbers, typically as the first column. The following shows an example:

> **Figure 160** — image omitted (see PDF page 113)

To create such a column, [add](#D2DASH_scorecard_properties) a column and [configure](#D2DASH_scorecard_properties_config) it with the following options:

- **Display** — Select **Item Number**.

  The column will contain item numbers.

- **Label** — Optionally specify the text to use as the column header. You can include `\n` to force a line break in this label.

<a id="D2DASH_scorecard_properties_labels"></a>

### 8.8 Configuring a Column of Row Labels

A scorecard can include a column of row labels, typically as the first or second column. The following shows an example:

> **Figure 161** — image omitted (see PDF page 113)

To create such a column, [add](#D2DASH_scorecard_properties) a column and [configure](#D2DASH_scorecard_properties_config) it with the following options:

- **Display** — Select **Label**.

  For a KPI, the column will contain the names of the rows, as shown on the KPI test page.

- **Label** — Optionally type the text to use as the title. You can include `\n` to force a line break in this label.

<a id="D2DASH_scorecard_properties_values"></a>

### 8.9 Configuring a Column of Values

A typical scorecard includes columns that display numeric values, as in the following example:

> **Figure 162** — image omitted (see PDF page 114)

To create such a column, [add](#D2DASH_scorecard_properties) a column and [configure](#D2DASH_scorecard_properties_config) it with the following options:

- **Display** — Click **Value**. This is the default setting.
- **Value** — Specify the value to display. Select a [data source](#D2DASH_dashboard_data_source_kinds) property, type a value, or type a [formula](#D2DASH_scorecard_formulas).
- **Label** — Specify the text to use as the column header. You can include `\n` to force a line break in this label.
- **Target Value** — Optionally specify a target value for use as comparison with the given data value. Select a [data source](#D2DASH_dashboard_data_source_kinds) property, type a value, or type a [formula](#D2DASH_scorecard_formulas).
- **Show As** — Use any option as described in [Configuring a Scorecard Column](#D2DASH_scorecard_properties_config).
- **Format** — Optionally specify a [format string](#D2DASH_widget_formatString).

You use **Value Column** only when you configure custom actions that require row values. See [Specifying the Value of a Row](#D2DASH_control_action_value).

<a id="D2DASH_scorecard_properties_trend_lines"></a>

### 8.10 Configuring Trend Lines and Trend Bars

A scorecard column can display trend lines or trend bars. The following shows an example of trend lines:

> **Figure 163** — image omitted (see PDF page 114)

The following shows an example of trend bars:

> **Figure 164** — image omitted (see PDF page 115)

To create such a column, [add](#D2DASH_scorecard_properties) a column and [configure](#D2DASH_scorecard_properties_config) it with the following options:

- **Display** — Click **Trend Line** or **Trend Bar**.
- **Value** — Specify the values to show in the trend line or trend bar. Select a [data source](#D2DASH_dashboard_data_source_kinds) property that contains a comma-separated list of values.

  Or type a comma-separated list of values.

- **Label** — Specify the text to use as the column header. You can include `\n` to force a line break in this label.
- **Show As** — Click **Value**.

> [!TIP]
> You can display trend lines and trend bars only for KPIs, because only KPIs can contain a column of comma-separated values. In an MDX-based KPI, you can use the [%LIST](D2RMDX.md#D2RMDX_percentList) function to build a comma-separated list.

<a id="D2DASH_scorecard_properties_plotbox"></a>

### 8.11 Configuring Plot Boxes

A scorecard column can display plot boxes, as in the following example:

> **Figure 165** — image omitted (see PDF page 115)

To create such a column, [add](#D2DASH_scorecard_properties) a column and [configure](#D2DASH_scorecard_properties_config) it with the following options:

- **Display** — Click **Plot Box**.
- **Value** — Specify the value to show in the plot box. Select a [data source](#D2DASH_dashboard_data_source_kinds) property, type a value, or type a [formula](#D2DASH_scorecard_formulas).
- **Label** — Specify the text to use as the column header. You can include `\n` to force a line break in this label.
- **Min Value** — Optionally specify the minimum value to display in the plot boxes. The default is zero.

  In the following example, **Min Value** is –5000, and **Max Value** is 5000:

> **Figure 166** — image omitted (see PDF page 116)

- **Max Value** — Optionally specify the maximum value to display in the plot boxes. The default is the highest value displayed in the column. See the previous example.
- **Lower** — Optionally specify a value to divide the box into lower and middle bands. In the following example, **Lower** is 1000 and **Upper** is 4000. These options define three bands in the plot boxes: a lower band (below 1000), a middle band (between 1000 and 4000), and an upper band (above 4000).

> **Figure 167** — image omitted (see PDF page 116)

- **Upper** — Optionally specify a value to divide the box into middle and upper bands. See the previous example.
- **Target Value** — Optionally specify a target value for use as comparison with the given data value; the default is 0. Select a [data source](#D2DASH_dashboard_data_source_kinds) property, type a value, or type a [formula](#D2DASH_scorecard_formulas).

  The plot box includes a vertical line to mark the target value, as follows:

  To remove these vertical lines, set **Target Value** equal to a value that is out of range for the plot boxes.

  Also see the **Base Value** option for an alternative way to use a comparison value.

- **Base Value** — Optionally specify a value to create a visual boundary in the plot boxes. The base value is used as follows:
  - If the actual column value is less than the base value, the bar is displayed in a contrasting color (red by default).
  - In all cases, the bar is drawn between the actual column value and the base value.

The following shows an example in which the base value is 0. This example includes an additional column that shows the actual values used in the plot boxes:

> **Figure 168** — image omitted (see PDF page 117)

This plot box includes vertical lines at the value 0. The system draws these lines because **Target Value** is 0, the default.

The following shows another example in which the base value is 40:

> **Figure 169** — image omitted (see PDF page 117)

<a id="D2DASH_scorecard_properties_arrow"></a>

### 8.12 Configuring Arrows

A scorecard column can display triangular arrows, shown in the following example:

> **Figure 170** — image omitted (see PDF page 117)

Arrows provide a quick way to see where the given value falls, in a desired range. They work as follows:

- They use a [data source](#D2DASH_dashboard_data_source_kinds) property (or possibly a constant) as a source value.
- If the **Min Value** setting is less than zero, then:
  - If the source value is negative, an arrow is displayed as a downward pointing triangle.
  - If the source value equals zero, the arrow is not displayed.
  - If the source value is positive, an arrow is displayed as a upward pointing triangle.
- If the **Min Value** setting is greater than or equal to zero, then:
  - If the source value is less than **Min Value**, an arrow is displayed as a downward pointing triangle.
  - If the source value equals **Min Value**, the arrow is not displayed.
  - If the source value is greater than **Min Value**, an arrow is displayed as a upward pointing triangle.

To create such a column, [add](#D2DASH_scorecard_properties) a column and [configure](#D2DASH_scorecard_properties_config) it with the following options:

- **Display** — Select **Arrow**.
- **Value** — Specify the value to show in the arrow. Select a [data source](#D2DASH_dashboard_data_source_kinds) property, type a value, or type a [formula](#D2DASH_scorecard_formulas).
- **Label** — Specify the text to use as the column header. You can include `\n` to force a line break in this label.
- **Show As** — Use any value as described in [Configuring a Scorecard Column](#D2DASH_scorecard_properties_config).
- **Min Value** — Specify the value to control the direction of the arrow as described above.

<a id="D2DASH_scorecard_properties_lamp"></a>

### 8.13 Configuring Lamps

A scorecard column can display round lamps, shown in the following example:

> **Figure 171** — image omitted (see PDF page 118)

Lamps provide a quick way to see where the given value falls, in a desired range. They work as follows:

- They use a [data source](#D2DASH_dashboard_data_source_kinds) property (or possibly a constant) as a source value.
- If the source value is negative, the lamp is displayed as a red circle.
- If the source value equals zero, the lamp is not displayed.
- If the source value is positive, the lamp is displayed as a green circle.
- The opacity of the circle is determined by the absolute value of the source value, divided by the absolute value of **Max** **Value**. If **Max Value** is not specified, the lamp uses the largest value in the column.

To create such a column, [add](#D2DASH_scorecard_properties) a column and [configure](#D2DASH_scorecard_properties_config) it with the following options:

- **Display** — Select **Lamp** or **Lamp with Value**.
- **Value** — Specify the value to show in the lamp. Select a [data source](#D2DASH_dashboard_data_source_kinds) property, type a value, or type a [formula](#D2DASH_scorecard_formulas).
- **Label** — Specify the text to use as the column header. You can include `\n` to force a line break in this label.
- **Show As** — Use any value as described in [Configuring a Scorecard Column](#D2DASH_scorecard_properties_config).
- **Max Value** — Specify the maximum value to control the opacity of the lamp, as described previously.

<a id="D2DASH_scorecard_options"></a>

### 8.14 Customizing the Appearance of a Scorecard Widget

The system provides a rich set of options that you can use to customize the appearance of a scorecard widget. To access these options, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring) and then see the options in the **Scorecard** section.

- **Scorecard > Size & Appearance** — Provides options to control the [scorecard overall](#D2DASH_scorecard_options_size_and_appearance).
- **Scorecard > Titles** — Provides options to control the text and formatting of [titles](#D2DASH_scorecard_options_titles) in the scorecard.
- **Scorecard > Colors & Style** — Provides options to control [colors and line styles](#D2DASH_scorecard_options_colors_and_style) in the scorecard.

The following subsections provide details.

> [!NOTE]
> The easiest way to systematically alter the appearance of dashboards is to define and use themes, which are discussed in [Defining and Using Themes](#D2DASH_ch_themes). Themes use many of the options described in the following subsections.

<a id="D2DASH_scorecard_options_size_and_appearance"></a>

#### 8.14.1 Size & Appearance Options

To customize the overall size and appearance of a scorecard, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Scorecard > Size & Appearance**, and use the options listed there. The following options are available:

- **Size** — Select the size of the scorecard, either **Regular** or **Big**.
- **Show Title** — Use this option to show or hide the scorecard title.
- **Show Headers** — Use this option to show or hide the scorecard headers.
- **Show Footers**— Use this option to show or hide the scorecard footers.
- **Row Height** — Use this option to control the height of the scorecard rows.
- **Arrow Size** — Use this option to control the height of any [arrows](#D2DASH_scorecard_properties_arrow) in the scorecard. You can override this setting and the following settings for any individual column in the scorecard.
- **Lamp Size** — Use this option to control the height of any [lamps](#D2DASH_scorecard_properties_lamp) in the scorecard.
- **TrendLine Hgt** — Use this option to control the height of any [trend lines](#D2DASH_scorecard_properties_trend_lines) in the scorecard.
- **TrendBars Hgt** — Use this option to control the height of any [trend bars](#D2DASH_scorecard_properties_trend_lines) in the scorecard.
- **Plotbox Height** — Use this option to control the height of any [plot boxes](#D2DASH_scorecard_properties_plotbox) in the scorecard. In the following example, the plot boxes are slightly taller than the default:

> **Figure 172** — image omitted (see PDF page 119)

  This example also uses **Plotbox Value**, which controls the height of the value boxes (shown slightly shorter than the default).

- **Plotbox Value** — Use this option to control the height of the value boxes in any [plot boxes](#D2DASH_scorecard_properties_plotbox) in the scorecard. See the previous example.
- **Column 1**, **Column 2**, **Column 3**, and so on — Use these options to control the widths of the respective columns. You can also modify the column widths in the **Scorecard > Columns** [menu](#D2DASH_scorecard_properties_config) of the Dashboard Editor.

<a id="D2DASH_scorecard_options_titles"></a>

#### 8.14.2 Title Options

To customize the titles in a scorecard, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Scorecard > Titles**, and use the options listed there. The following options are available:

- **Title** — Use this option to specify an optional title within the scorecard.
- **Title Style**— Use this submenu to control the style of the scorecard title.

  See [Specifying Chart Text Styles](#D2DASH_widget_chart_text_style).

- **Subtitle** — Use this option to specify an optional subtitle within the scorecard.
- **Subtitle Style**— Use this submenu to control the style of the scorecard subtitle.

  See [Specifying Chart Text Styles](#D2DASH_widget_chart_text_style).

- **Title Align** — Use this option to control the alignment of the title and subtitle. These titles can be left-aligned, centered, or right-aligned.
- **Title Box** — Use this submenu to add an optional box around the title and subtitle.

  See [Specifying Line Styles](#D2DASH_widget_line_style).

- **Title Image** — Use this option to add an optional image to the title.
- **Image Width**, **Image Height**, **Image Top**, and **Image Left** — Use these options to control the size and position of the optional title image.

Charts have a similar set of options; for examples, see [Titles and Labels](#D2DASH_chart_options_titles_and_labels).

<a id="D2DASH_scorecard_options_colors_and_style"></a>

#### 8.14.3 Colors & Style Options

To customize the colors and line styles in a scorecard, access the Dashboard Editor, select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring), click **Scorecard > Colors & Style**, and use the options listed there. The following options are available:

- **Background**— Use this submenu to control the [style](#D2DASH_widget_line_style) of the background around the scorecard. For example:

> **Figure 173** — image omitted (see PDF page 120)

- **Stripes**— Use this submenu to control the [style](#D2DASH_widget_line_style) of the stripes in the scorecard. For example:

> **Figure 174** — image omitted (see PDF page 121)

- **Separators**— Use this submenu to control the [style](#D2DASH_widget_line_style) of the separators between the scorecard and the header and footer. For example:

> **Figure 175** — image omitted (see PDF page 121)

- **Label Style**— Use this submenu to control the [text style](#D2DASH_widget_chart_text_style) of any [labels](#D2DASH_scorecard_properties_labels) in the scorecard. For example:

> **Figure 176** — image omitted (see PDF page 121)

- **Value Style**— Use this submenu to control the [text style](#D2DASH_widget_chart_text_style) of the [values](#D2DASH_scorecard_properties_values) in the scorecard. For example:

> **Figure 177** — image omitted (see PDF page 122)

- **Cell Caption Style**— Use this submenu to control the [text style](#D2DASH_widget_chart_text_style) of any cell captions in the scorecard. For example:

> **Figure 178** — image omitted (see PDF page 122)

- **Header**— Use this submenu to control the [text style](#D2DASH_widget_chart_text_style) of any column headers in the scorecard. For example:

> **Figure 179** — image omitted (see PDF page 122)

- **TrendLine**— Use this submenu to control the [style](#D2DASH_widget_line_style) of any [trend lines](#D2DASH_scorecard_properties_trend_lines) in the scorecard. For example:

> **Figure 180** — image omitted (see PDF page 122)

- **TrendBars Style**— Use this submenu to control the [style](#D2DASH_widget_line_style) of any [trend bars](#D2DASH_scorecard_properties_trend_lines) in the scorecard. For example:

> **Figure 181** — image omitted (see PDF page 122)

- **Arrow Style**— Use this submenu to control the [style](#D2DASH_widget_line_style) of any [arrows](#D2DASH_scorecard_properties_arrow) in the scorecard. For example:

> **Figure 182** — image omitted (see PDF page 123)

- **Lamp Color** — Use this option to specify the color of any [lamps](#D2DASH_scorecard_properties_lamp) in the scorecard, for use with positive values. For example:

> **Figure 183** — image omitted (see PDF page 123)

- **Lamp Negative** — Use this option to specify the color of any [lamps](#D2DASH_scorecard_properties_lamp) in the scorecard, for use with negative values. See the previous example.
- **Lamp Value Style**— Use this submenu to control the [text style](#D2DASH_widget_chart_text_style) of the *values* for any [lamps](#D2DASH_scorecard_properties_lamp) in the scorecard. For example:

> **Figure 184** — image omitted (see PDF page 123)

- **Plotbox > Value Style** — Use this submenu to control the [style](#D2DASH_widget_line_style) of the values within any [plot boxes](#D2DASH_scorecard_properties_plotbox) in the scorecard. In the following example, the values are displayed as blue boxes:

> **Figure 185** — image omitted (see PDF page 123)

- **Plotbox > Below Base Style** — Use this submenu to control the [style](#D2DASH_widget_line_style) of values below the configured **Base Value** in any [plot boxes](#D2DASH_scorecard_properties_plotbox) in the scorecard. In the following example, **Base Value** is 0 and **Below Base Style** is bright red:

> **Figure 186** — image omitted (see PDF page 124)

- **Plotbox > Box Style** — Use this submenu to control the [style](#D2DASH_widget_line_style) of the enclosing boxes for any [plot boxes](#D2DASH_scorecard_properties_plotbox) in the scorecard. In the following example, the boxes are purple rather than the default gray:

> **Figure 187** — image omitted (see PDF page 124)

- **Plotbox > Lower Style** — Use this submenu to control the [style](#D2DASH_widget_line_style) of the optional lower band in any [plot boxes](#D2DASH_scorecard_properties_plotbox) in the scorecard. The lower band indicates the values below the given **Lower Threshold**. In the following example, the lower band is red and the middle band is green:

> **Figure 188** — image omitted (see PDF page 124)

- **Plotbox > Mid Style** — Use this submenu to control the style of the optional middle band of any [plot boxes](#D2DASH_scorecard_properties_plotbox) in the scorecard. The middle band indicates the values above the given **Lower Threshold** but below the given **Upper Threshold**. See the previous example.
- **Plotbox > Target Style** — Use this submenu to control the [style](#D2DASH_widget_line_style) of the target line, if any, in any [plot boxes](#D2DASH_scorecard_properties_plotbox) in the scorecard. For example:

> **Figure 189** — image omitted (see PDF page 124)

  The position of the target line is controlled by the **Target Value** option.

<a id="D2DASH_ch_widgother"></a>

## 9 Adding Other Widgets

This page describes how to add other kinds of widgets to a [Business Intelligence dashboard](D2GS.md#D2GS_ch_intro).

The Dashboard Editor also provides the **Worksheet** option, which is no longer documented; worksheets are now deprecated.

<a id="D2DASH_widgother_calendar"></a>

### 9.1 Adding a Calendar Widget

A dashboard can include a calendar widget like the following:

> **Figure 190** — image omitted (see PDF page 127)

To add a calendar widget:

1. Click **Menu > Add New Widget...**.
2. In the left area, click **Calendar** and then click **Calendar**.
3. Optionally specify the basic settings, as described in [Adding a Widget to a Dashboard](#D2DASH_dashboard_widget_adding).
4. Click **OK**.

When you open a dashboard, this widget displays the current month, for informational purposes.

<a id="D2DASH_widgother_map"></a>

### 9.2 Adding a Map Widget

If your cube includes latitude and longitude data, you can include a map widget like the following on your dashboards:

> **Figure 191** — image omitted (see PDF page 128)

> [!IMPORTANT]
> This widget uses the Google Maps API. Be sure that your usage of this API is consistent with the Terms of Use, which you can access via a link in the widget, shown in the previous picture.

To add a map widget:

1. Obtain and enter a key for the Google Maps API. See [Specifying Basic Settings](D2IMP.md#D2IMP_settings_basic) for more information.
2. Optionally, in the Analyzer, define a pivot table that includes the columns `Latitude` and `Longitude` (not case-sensitive).

  These columns should contain latitude and longitude values in decimal format (rather than degree/minute/second format).

  For information on creating pivot tables, see [*Using the Analyzer*](D2ANLY.md).

  You do not have to provide a data source for a map widget. If you provide no data source, the widget appears without any pins.

3. Display the dashboard.
4. Click **Menu > Add New Widget...**.
5. In the left area, click **Map** and then click **Map**.
6. For **Data source**, select the previously defined pivot table.
7. Optionally specify the basic settings, as described in [Adding a Widget to a Dashboard](#D2DASH_dashboard_widget_adding).
8. Click **OK**.
9. Optionally configure the widget further as follows:
  a. Select the widget, as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).
  b. Click **Widget Settings**.
  c. Specify the following additional options:
    - **Zoom** — Initial zoom setting to use. A larger number results in a closer view.
    - **Starting latitude** — Initial latitude to display, in degrees.
    - **Starting longitude** — Initial longitude to display, in degrees.
    - **Draggable markers** — Controls whether the user can drag the map markers.

<a id="D2DASH_widgother_map_infoWindow"></a>

#### 9.2.1 Configuring the infoWindow Popup

If the underlying pivot table contains data in addition to latitude and longitude, you can configure the map widget to display that data. If the user clicks a pin in the map widget, the widget displays a popup window that displays the additional information.

1. Access the Dashboard Editor and select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).
2. Click **Data Properties**.

  The system displays a list of any properties defined for this map widget.

3. Click the plus sign + button.

  The system displays a dialog box where you specify the property.

4. Specify the following options:
  - **Label** — Optionally specify the text to use as the column header. (Note that you *cannot* force a line break in this label.)
  - **Data Value** — Specify the value to display. Select a [data source](#D2DASH_dashboard_data_source_kinds) property. You cannot use a static value or a formula in this scenario.
  - **Format** — Optionally specify a [format string](#D2DASH_widget_formatString).
5. Click **OK**.

<a id="D2DASH_widgother_portlet"></a>

### 9.3 Adding a Widget That Uses a Portlet

To add a widget that uses a custom portlet:

1. Click **Menu > Add New Widget...**.
2. In the left area, click **Portlet**. The list expands to show a list of choices. This list shows the short class names for all compiled portlets in this namespace.
3. Click the name of the portlet to add.
4. Optionally specify the basic settings, as described in [Adding a Widget to a Dashboard](#D2DASH_dashboard_widget_adding).
5. Click **OK**.

For information on creating portlets, see [*Implementing InterSystems Business Intelligence*](D2IMP.md).

<a id="D2DASH_widgother_control"></a>

### 9.4 Adding a Controls Widget

To add a controls widget:

1. Click **Menu > Add New Widget...**.
2. In the left area, click **Controls Widget**. The list expands to show a list of choices. Click the type of Controls Widget to add.
3. For the **Data Source**, do one of the following:

  **•**

  Click the Search button   and then select a [data source](#D2DASH_dashboard_data_source_kinds).

  - Use the **Link to** drop-down list to select another widget on the same dashboard.
4. Optionally specify the basic settings, as described in [Adding a Widget to a Dashboard](#D2DASH_dashboard_widget_adding).
5. Click **OK**.
6. Optionally configure the widget further as described in the rest of this page.
7. Optionally add controls, as described in [Adding Widget Controls](#D2DASH_ch_control).

Note that it is not possible to hide the toolbar for a controls widget.

<a id="D2DASH_ch_themes"></a>

## 10 Defining and Using Themes

The easiest way to systematically alter the appearance of [Business Intelligence dashboards](D2GS.md#D2GS_ch_intro) is to define and use themes. This page describes how to do this.

<a id="D2DASH_themes_overview"></a>

### 10.1 Overview of Themes

To customize the appearance of your dashboards systematically, you can either specify a set of options for each widget in each dashboard or you can simply specify the theme that each widget uses. In the latter case, it is necessary only to specify the style options once, when you define the theme.

A single theme can specify the size of pivot table cells, the color and size of plot lines, background color and border, and more. The following table summarizes how themes work:

| Widget type | Options determined by the applied theme, if any |
| --- | --- |
| Pivot table widget in<br>table format | All options in Table Settings; see Customizing the Appearance of a Pivot Table. |
| Pivot table widget in<br>chart format | *<br>Most options in Chart Settings > Titles & Labels, Chart Settings > Colors & Style, and Chart<br>Settings > Series Details; see Customizing the Appearance of a Chart Widget. |
| Speedometer | *<br>Most options applicable to speedometers; see Customizing Speedometers. |
| Text meter | *<br>Most options applicable to text meters; see Customizing Text Meters. |
| Fuel gauge | *<br>Most options applicable to fuel gauges; see Customizing Fuel Gauges. |
| Traffic light | *<br>Most options applicable to traffic lights; see Customizing Traffic Lights. |
| Light bar | *<br>Most options applicable to light bars; see Customizing Light Bars. |
| Smiley face | *<br>Most options applicable to smiley faces; see Customizing Smileys. |
| Scorecard | *<br>Most options in the Scorecard section; see Customizing the Appearance of a Scorecard<br>Widget. |
| Other types | Theme has no effect |

*In general, the exceptions are options that specify numeric values (such as the **Upper Range** and **Lower Range** options for a meter) and titles.

<a id="D2DASH_themes_creating"></a>

### 10.2 Creating a New Theme Definition

To create a new theme definition, possibly empty:

1. Access the Dashboard Editor and select a widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).

  If the dashboard contains a widget with styles that you would like to use in the theme, select that widget. Or if no widgets have any styles (yet) that you would like to use, select any widget.

2. Select **Menu > Save Widget to Theme ...**.
3. For **New Theme**, type the name of the theme.
4. Click **OK**.

The system creates and saves the theme. The theme contains style settings, if any, copied from the widget. It also updates the widget to remove the local style settings and to use the theme instead, and it saves the dashboard. The system then redisplays the dashboard.

<a id="D2DASH_themes_adding_to"></a>

### 10.3 Adding Style Information to a Theme

To add style information to a theme:

1. Access the Dashboard Editor and select the widget that includes the styles that you want to use.
2. Select **Menu > Save Widget to Theme ...**.
3. For **Existing Theme**, select the theme.
4. Click **OK**.

The system copies style settings, if any, from the widget to the theme and saves the theme. It also updates the widget to remove the local style settings and to use the theme instead, and it saves the dashboard. The system then redisplays the dashboard.

<a id="D2DASH_themes_applying"></a>

### 10.4 Applying a Theme

To apply a theme to a different widget:

1. Access the Dashboard Editor and select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).
2. Click **Type and Data Source**.
3. Click **Widget Theme**.
4. Click the name of the theme.

The system immediately updates the widget, saves the dashboard, and redisplays the dashboard.

<a id="D2DASH_themes_deleting"></a>

### 10.5 Deleting a Theme

To delete a theme:

1. Access the Dashboard Editor and select any widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).
2. Click **Type and Data Source**.
3. Click **Widget Theme**.
4. Click the X next to the name of the theme.
5. Click **OK** to confirm this change.

The system deletes the theme but does not change any dashboards. Any dashboards that use this theme now revert to their default appearance.

<a id="D2DASH_ch_control"></a>

## 11 Adding Widget Controls

This page describes how to add controls to widgets in a [Business Intelligence dashboard](D2GS.md#D2GS_ch_intro).

For examples of controls and information on where they can be used, see [Orientation to Dashboards](D2USER.md#D2USER_ch_orientation).

> [!NOTE]
> The following buttons are not controls and are not discussed in this page:

| Button | Discussion |
| --- | --- |
|  | Opens the pivot table in the Mini Analyzer. |
|  | Displays the widget in table format. |
|  | Displays the widget in chart format. |
|  | Exports the currently viewed data to Microsoft Excel. |
|  | Displays the dimension list. |
|  | Drills down to a lower level in a hierarchy. |

These buttons are specified as settings of the widget, as discussed in [Specifying Widget Settings](#D2DASH_widget_print_settings).

The print button   can be a control or can be specified as a widget setting.

<a id="D2DASH_control_adding"></a>

### 11.1 Adding a Control

To add a control to a widget:

1. Access the Dashboard Editor and select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).
2. Click **Controls**.
3. Click the plus sign + button.

  The system displays a dialog box where you specify the control.

4. Specify the options as appropriate for the type of control you need, as described in the rest of this page.
5. Click **OK** to add the control.
6. Optionally save the dashboard.

For reference, this section lists the control options and describes their purposes.

- **Location** — Specifies where the control is shown:
  - **Widget** (the default) displays the control on the widget toolbar.

> [!NOTE]
> If you add a control to the widget, be sure the toolbar is visible (its display is controlled via the **Toolbar** option). See [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).

  - **Dashboard** displays the control in the **Filters** worklist.

    Do not use **Dashboard** if you have configured this as a zero-worklist dashboard, because the control would not be visible to users.

  - **Onclick Event** configures the control as an onclick control. No visible indication of the control is given.
- **Target** — Specifies which widgets this control affects. Specify one of the following:
  - If this option is blank, the control affects only the widget that owns it.
  - If this option is `*`, the control affects all widgets.
  - If this option is the name of the widget, the control affects that widget. In this case, use the value given in the **Widget Name** option for that widget.
- **Action** — Specifies the action. Custom actions are shown at the end of the list.
- **DataSource** — Enables you to provide a control that displays a different pivot table. (Note that this option is available only when you [reconfigure](#D2DASH_control_reconfiguring) a control). See [Adding a Control to Display a Different Pivot Table](#D2DASH_control_pivot_switch).
- **Filter** — (if **Action** is **Filter**) Specifies the filter for this control to use.
- **Type** — Specifies the visual form of the control:
  - **auto** — The system chooses the suitable form based on your other selections.
  - **dropdown** — The control is shown as a drop-down list.
  - **searchBox** — The control is shown as a searchable drop-down list. The user can type a value and then search for values that match the input.
  - **radio** — The control is shown as a set of radio buttons.

    Note that the **radio** option is available only when you [reconfigure](#D2DASH_control_reconfiguring) a control.

  - **button** — The control is shown as a button.
  - **hidden** — The control is not shown.
  - **custom** — The control is based on a custom portlet.
- **Custom control** — (if **Type** is **custom**) — Specifies the portlet to use.
- **Control Label or Icon** — Specifies either the text to display above the control or an icon to display next to the control. For information on adding icons that can be used here, see [Creating Icons](D2IMP.md#D2IMP_settings_icons).
- **Active When** — Specifies when this control is active. Choose one of the following values:
  - **Always** — This control is always active.
  - **Item Selected** — This control is active when the user selects one or more cells in a pivot table. The control is inactive otherwise.
  - **1 Listing Item Selected** — This control is active when the user selects a single row of a listing. The control is inactive otherwise.
  - **Listing Item Selected** — This control is active when the user selects one or more rows of a listing. The control is inactive otherwise.
- **Control Tooltip** — Specifies a tooltip to display when the user hovers the cursor over the control.
- **Control Size** — Specifies the width of the control.
- **Read Only** — If selected, this option prevents a user from changing the value in this control.

  In this case, the purpose of the control is to indicate the state of the control. Either provide a default value (if applicable) or pass a value via the dashboard URL. See [Accessing Dashboards from Your Application](D2IMP.md#D2IMP_ch_dashboards).

- **Default Value** (applies only to filter controls) — Specifies the default filter value. See [Adding an Explicit Filter Control](#D2DASH_control_filter_explicit).
- **Required** (applies only to filter controls) — If this option is enabled, the user must specify a value for the filter. See [Adding an Explicit Filter Control](#D2DASH_control_filter_explicit), later in this page.

  Note that you must also specify **Default Value** so that the dashboard always has a value for this filter.

InterSystems recommends that widgets that are the target of controls on other widgets do not have their own controls. Additionally, where possible, you should try to avoid spreading controls among many different widgets on a dashboard.

Not all combinations of these options are suitable. This page provides recommended configurations for specific kinds of controls.

<a id="D2DASH_control_reconfiguring"></a>

### 11.2 Reconfiguring a Control

To reconfigure a control on a widget:

1. Access the Dashboard Editor and select the widget as described in [Reconfiguring a Widget](#D2DASH_dashboard_widget_reconfiguring).
2. Click **Controls**.
3. Click the control name.
4. Make changes as needed. See the [previous section](#D2DASH_control_adding) for details.
5. Optionally save the dashboard.

<a id="D2DASH_control_filter_explicit"></a>

### 11.3 Adding an Explicit Filter Control

To add a control to filter one or more widgets, add a control as described [earlier in this page](#D2DASH_control_adding) and configure it as follows:

- **Location** — Select either **Widget** (the default) or **Dashboard**.
- **Target** — If this control is going to automatically refresh the display, do one of the following:
  - Leave this option blank, if you want to refresh only this widget. This is the default.
  - Specify `*` to refresh all widgets.
  - Specify the name of the widget to refresh (use the value given in the **Widget Name** option for that widget).
- **Action** — Select one of the following:
  - **Apply Filter** sets the filter and automatically refreshes the display.
  - **Set Filter** sets the filter but does not refresh the display.
- **Filter** — Select the filter for this control to use:
  - For a pivot table created in the Analyzer, the system lists all levels available in the same subject area.

    If there are any named filters in the subject area, the list include the item **Named Filters**. If you select this option, the user will be able to select any one of those named filters.

  - For a KPI, the system lists all filters defined in the KPI.
  - For a production business metric, the list includes **Instance** (the instance to display), **MaxHistory** (the number of historical points to display for the properties that specify *AUTOHISTORY*), and **Properties** (the metric property to display).
- **Type** — Select **auto**, **dropdown**, or **searchBox**.
- **Control Label or Icon** — Optionally type the text that you want to display above the control. Or select an icon to display next to the control.
- **Read Only** — Optionally select this to prevent the users from changing the filter. In this case, the purpose of the filter is to indicate how the data is filtered. Either provide a default value or pass a filter value via the dashboard URL. See [Accessing Dashboards from Your Application](D2IMP.md#D2IMP_ch_dashboards).
- **Value Required** — If the user must specify a value for this filter, enable the **Required** option. Also specify a value for **Default Value** so that the dashboard always has a value for this filter.
- **Control Tooltip** — Optionally type a tooltip to display when the user hovers the cursor over the control.

<a id="D2DASH_specify_default_val"></a>

#### 11.3.1 Specifying a Default Value

You may optionally type a value into **Default Value**.

Alternatively, click the magnifying glass. The system displays the following dialog box:

> **Figure 192** — image omitted (see PDF page 138)

Here do one of the following:

- Click the magnifying glass under **Select a filter value** and select a value in the resulting dialog.
- Type a value in the **Enter an MDX Key** field. See the table after this list.
- Select a value from the **Use a run-time variable** drop-down list, which lists all available runtime variables. (For details on creating these, see [*Implementing InterSystems Business Intelligence*](D2IMP.md).)

Then click **OK**.

If you select a runtime variable, it is shown in the **Default Value** field with an at sign (`@`) at the beginning. For example: `@DefaultZipCode`

> [!NOTE]
> The system assumes that the filter value is a member key rather than a member name. In most cases, the member key and member name are the same. For information on seeing the member key, see [Finding the Key for a Member](D2ANLY.md#D2ANLY_filtering_member_key).

Also, if a user accesses the dashboard via a URL, any filter values in the URL take precedence over the default value specified in this control.

If you type a value into the **Enter an MDX Key** field, use one of the following forms:

| Scenario | Expression That Returns This Value |
| --- | --- |
| A single member | "&[keyval]" where keyval is the key for the member. See Key Values<br>in the InterSystems MDX Reference. |
| A range of members | "&[keyval1]:&[keyval2]" |
| A set of members | "{&[keyval1],&[keyval2],&[keyval3]}" |
| All members of the level except<br>for a specified single member | "%NOT &[keyval]" |
| All members of the level except<br>for a specified subset | "%NOT{&[keyval1],&[keyval2],&[keyval3]}" |

<a id="D2DASH_control_filter_onclick"></a>

### 11.4 Adding an OnClick Filter Control

> [!NOTE]
> An onclick filter control is supported only in a widget that uses a pivot table as its [data source](#D2DASH_dashboard_data_source_kinds).

To add an onclick filter control, add a control as described [earlier in this page](#D2DASH_control_adding) and configure it as follows:

- **Location** — Click **Onclick Event**.
- **Target** — Do one of the following:
  - Specify `*` to refresh all widgets.
  - Specify the name of the widget to refresh (use the value given in the **Widget Name** option for that widget).
- **Action** — Select **Apply Filter**.

> [!NOTE]
> You do not need to select the filter to apply. The system automatically filters based on the complete context in which the user selects; that is, the system considers the row and column context as well as any currently active filters applied to the widget. Furthermore, if you do specify a filter within the widget configuration, *that* filter is ignored.

<a id="D2DASH_control_filter_onclick_example"></a>

#### 11.4.1 Example: Listing with OnClick Filter

As an example, see the [sample](D2ANLY.md#D2ANLY_intro_samples) dashboard Listing with OnClick Filter. This dashboard is defined as follows:

- In the dashboard definition, the upper widget has an onclick filter whose target is the lower widget.
- The pivot table shown in the top widget — Use in Dashboards/Product Info — displays product categories as rows.
- The pivot table shown in the bottom widget — Use in Dashboards/HoleFoods Sales Listing — is defined as an unfiltered detail listing that does not auto-execute. To define a pivot table in this way, do the following in the Analyzer:
  1. Create a pivot table that uses the desired cube and that has no column or row definition and that also has no filter, like this:

> **Figure 193** — image omitted (see PDF page 140)

  2. Clear the **Auto-execute** button.

3.

    Click the listing button  .

    You can perform steps 2 and 3 in either order.

  4. Save this pivot table.

<a id="D2DASH_control_refresh"></a>

### 11.5 Adding a Refresh Control

To add a control to refresh the dashboard (which is necessary if you have controls that set [filters](#D2DASH_control_filter_explicit) but that do not apply them automatically), add a control as described [earlier in this page](#D2DASH_control_adding) and configure it as follows:

- **Location** — Select either **Widget** (the default) or **Dashboard**.
- **Target** — Do one of the following:
  - Leave this option blank, if you want to refresh only this widget. This is the default.
  - Specify `*` to refresh all widgets.
  - Specify the name of the widget to refresh (use the value given in the **Widget Name** option for that widget).
- **Action** — Select **Refresh**.
- **Type** — Select **auto** or **timer**.

  **–**

  If you select **auto**, the control appears as follows:

  - If you select **timer**, type a value into **Time (in seconds)**. In this case, the refresh control will automatically run at the specified interval.
- **Control Tooltip** — Optionally type a tooltip to display when the user hovers the cursor over the button.

> [!TIP]
> To use a custom button instead of the standard icon, specify the **Type** as **button** and specify a value for **Control Label** **or Icon**.

<a id="D2DASH_control_print"></a>

### 11.6 Adding a Control to Print the Dashboard

You can add controls with which users can print parts or all of the dashboard. The output is a PDF file (opened in a browser window) with one page for each widget.

To add such a control, add a control as described [earlier in this page](#D2DASH_control_adding) and configure it as follows:

- **Location** — Select either **Widget** (the default) or **Dashboard**.
- **Target** — Specify a list of the names of the widgets to print. The first widget in the list determines the print settings.

  Or, if you want to print all the widgets and do not need to control the print settings, type `*`.

  If you leave **Target**, only the current widget is printed. If you need only to print a single widget, however, it is simpler to just enable the print setting for that widget; see [Customizing Print Settings for a Widget](#D2DASH_widget_print_settings).

- **Action** — Select **Print Widget**.
- **Type** — Select **auto**, **dropdown**, or **button**, as applicable for the chosen action.

  The default type is a small button with a picture on it.

- **Control Label or Icon** — Optionally type the text that you want to display on the control. Or select an icon to display next to the control.
- **Control Tooltip** — Optionally type a tooltip to display when the user hovers the cursor over the control.

Then save the dashboard.

For further details and requirements, see the section [Customizing Print Settings for a Widget](#D2DASH_widget_print_settings).

<a id="D2DASH_control_reload"></a>

### 11.7 Adding a Control to Reload the Dashboard

To add a control to reload the dashboard, add a control as described [earlier in this page](#D2DASH_control_adding) and configure it as follows:

- **Location** — Select either **Widget** (the default) or **Dashboard**.
- **Target** — Ignore this option. All widgets are refreshed.
- **Action** — Select **Reload Dashboard**.
- **Type** — Select **auto** or **timer**.

  **–**

  If you select **auto**, the control appears as follows:

  - If you select **timer**, type a value into **Time (in seconds)**. In this case, the reload control will automatically run at the specified interval.
- **Control Tooltip** — Optionally type a tooltip to display when the user hovers the cursor over the button.

> [!TIP]
> To use a custom button instead of the standard icon, specify the **Type** as **button** and specify a value for **Control Label** **or Icon**.

<a id="D2DASH_control_charttype"></a>

### 11.8 Adding a Control to Change the Display Type

You can add controls with which users can change the display type from one chart to another. You can provide two different kinds of controls:

- A drop-down list from which the user can choose a type.
- A button that immediately switches to a different type. In this case, you typically provide at least two buttons, so that the user can easily return to the original type.

To add such a control, add a control as described [earlier in this page](#D2DASH_control_adding) and configure it as follows:

- **Location** — Select either **Widget** (the default) or **Dashboard**.
- **Target** — Leave this blank. Or type `*` if this control should affect all widgets in this dashboard.
- **Action** — Select **Set Chart Type** or **Choose Chart Type**. The first option adds a button (which you configure later) to set the display type to a specific type. The second option adds a drop-down list (which you configure later) of display types.
- **Type** — Select **auto**, **dropdown**, or **button**, as applicable for the chosen action.

  For **Set Chart Type**, the default type is **dropdown**, and for **Choose Chart Type**, the default type is a small button with a picture on it.

- **Control Label or Icon** — Optionally type the text that you want to display on the control. Or select an icon to display next to the control.
- **Control Tooltip** — Optionally type a tooltip to display when the user hovers the cursor over the control.

Then select the control again and display the **Control** menu. Select **Chart Type**. This displays a list of chart types, which includes the pivot table type. Then:

- If **Action** is **Set Chart Type**, click a single type.
- If **Action** is **Choose Chart Type**, click multiple types and then click **Apply Selection**.

  To unselect a given type, click it a second time. To unselect all types, click **Clear Selection**.

Then save the dashboard.

<a id="D2DASH_control_row_col_sort"></a>

### 11.9 Adding a Control to Change the Row or Column Sort

In a pivot table widget, if a user double-clicks a column header in a pivot table, the system automatically sorts the pivot table by the data in that column. No configuration is needed for this.

You can also add a control that affects the row or column sort. To add such a control, add a control as described [earlier in this page](#D2DASH_control_adding) and configure it as follows:

- **Location** — Select either **Widget** (the default) or **Dashboard**.
- **Target** — Leave this blank. Or type `*` if this control should affect all widgets in this dashboard.
- **Action** — Select **Row Sort** or **Column Sort**.
- **Type** — Select **auto** (which becomes a drop-down list) or **dropdown**.
- **Control Label or Icon** — Optionally type the text that you want to display on the control. Or select an icon to display next to the control.
- **Control Tooltip** — Optionally type a tooltip to display when the user hovers the cursor over the control.

<a id="D2DASH_control_row_col_count"></a>

### 11.10 Adding a Control to Change the Row or Column Count

For pivot table widgets, to add a control that changes the row or column count, add a control as described [earlier in this page](#D2DASH_control_adding) and configure it as follows:

- **Location** — Select either **Widget** (the default) or **Dashboard**.
- **Target** — Leave this blank. Or type `*` if this control should affect all widgets in this dashboard.
- **Action** — Select **Row Count** or **Column Count**.
- **Type** — Select **auto** (which becomes a type-in box) or **dropdown**.
- **Control Label or Icon** — Optionally type the text that you want to display on the control. Or select an icon to display next to the control.
- **Control Tooltip** — Optionally type a tooltip to display when the user hovers the cursor over the control.

<a id="D2DASH_control_row_col_spec"></a>

### 11.11 Adding a Control to Change the Row or Column Specification

For widgets that display pivot tables (rather than other [data sources](#D2DASH_dashboard_data_source_kinds)), you can add a control that enables the user to change the specification for the rows or columns of the pivot table. To add such a control, add a control as described [earlier in this page](#D2DASH_control_adding) and configure it as follows:

- **Location** — Select either **Widget** (the default) or **Dashboard**.
- **Target** — Leave this blank. Or type `*` if this control should affect all widgets in this dashboard.
- **Action** — Select **Set Row Spec** or **Set Column Spec**.
- **Type** — Select **auto** (which becomes a button) or select **button**.
- **Row Spec** or **Column Spec** (as appropriate; this option is available only when you [reconfigure](#D2DASH_control_reconfiguring) a control) — Specify an MDX set expression. For example:

  ```
  [gend].[h1].[gender].MEMBERS
  ```

  For another example:

  ```
  {MEASURES.[avg test score],MEASURES.[avg allergy count]}
  ```

  Do not include the keyword `NON EMPTY`. Also note that the set expression does not include `ON ROWS` or `ON COLUMNS`.

  For details, see [Set Expressions](D2RMDX.md#D2RMDX_expr_set).

  If this setting is an empty string, the system ignores the specification and uses the specification defined in the original data source.

- **Control Label or Icon** — Optionally type the text that you want to display on the control. Or select an icon to display next to the control.
- **Control Tooltip** — Optionally type a tooltip to display when the user hovers the cursor over the control.

> [!NOTE]
> Such controls are supported only for widgets that use pivot tables as the [data source](#D2DASH_dashboard_data_source_kinds). Also note that it is not practical to use **Set Column Spec** or **Choose Column Spec** (see the [subsection](#D2DASH_control_row_col_spec_choice)) with meters and scorecards because these options change the property names of the data source.

<a id="D2DASH_control_row_col_spec_choice"></a>

#### 11.11.1 Variation: Providing a List of Choices

To provide a similar control that provides a list of choices for the row or column specification:

1. Create a term list to hold the choices.

  For each term list item, specify **Key** as the name of the specification and specify **Value** as an MDX set expression. For example:

> **Figure 194** — image omitted (see PDF page 144)

2. Use the preceding steps, with the following changes:
  - **Action** — Select **Choose Row Spec** or **Choose Column Spec**.
  - **Type** — Select **auto** (which becomes a drop-down list), **dropdown**, or **radio** (if there is a small number of choices). The **radio** option is available only when you [reconfigure](#D2DASH_control_reconfiguring) a control.
  - **Row Spec List** or **Choose Column Spec** (as appropriate; this option is available only when you [reconfigure](#D2DASH_control_reconfiguring) a control) — Select the term list that you created for this purpose.

<a id="D2DASH_control_pivot_variable"></a>

### 11.12 Adding a Control to Set a Pivot Variable

Pivot variables provide another way for your end users to interact with your dashboards. A pivot table can be defined so that its underlying query uses pivot variables in selected parts of the query. (Similarly, an MDX-based KPI can use pivot variables in the same way.) When a dashboard includes this pivot table, that dashboard can include a *pivot variable control*, with which the user can change the value of the corresponding pivot variable. The system simply substitutes the given value into the query, executes the query, and then redisplays the pivot table.

To add a control to set a pivot variable, add a control as described [earlier in this page](#D2DASH_control_adding) and configure it as follows:

- **Action** — Select **Apply Pivot Variable**.
- **Pivot Variable** — Select the pivot variable.
- **Control Label or Icon** — Optionally type the text that you want to display on the control. Or select an icon to display next to the control.
- **Control Tooltip** — Optionally type a tooltip to display when the user hovers the cursor over the control.

The control is useful only if the [data source](#D2DASH_dashboard_data_source_kinds) for the widget uses the given pivot variable.

<a id="D2DASH_control_pivot_switch"></a>

### 11.13 Adding a Control to Display a Different Pivot Table

For a pivot table widget, you can provide a control that displays a different pivot table as the data source. The original [data source](#D2DASH_dashboard_data_source_kinds) does not have to be a pivot table. To add a control to display a specific pivot table in a widget, add a control as described [earlier in this page](#D2DASH_control_adding) and configure it as follows:

- **Location** — Select either **Widget** (the default) or **Dashboard**.
- **Target** — Leave this blank.
- **Action** — Select **Set Data Source**.
- **DataSource** (this option is available only when you [reconfigure](#D2DASH_control_reconfiguring) a control) — Select the pivot table.
- **Type** — Select **auto** or **button**.
- **Control Tooltip** — Optionally type a tooltip to display when the user hovers the cursor over the control.

> [!NOTE]
> Such controls are supported only for pivot table widgets.

<a id="D2DASH_control_pivot_switch_choice"></a>

#### 11.13.1 Variation: Providing a List of Choices

To provide a similar control that provides a list of choices:

1. Create a term list to hold the choices.

  For each term list item, specify **Key** as the name of the specification and specify **Value** as the name of a pivot table, ending with `.pivot`

  For example:

> **Figure 195** — image omitted (see PDF page 145)

2. Use the preceding steps, with the following changes:
  - **Action** — Select **Choose Data Source**.
  - **Type** — Select **auto** (which becomes a drop-down list), **dropdown**, or **radio** (if there is a small number of choices).
  - **DataSource List** (this option is available only when you [reconfigure](#D2DASH_control_reconfiguring) a control) — Select the term list that you created for this purpose.

<a id="D2DASH_control_listing"></a>

### 11.14 Adding a Control to Display a Listing

You can display listings from any pivot table widget whose [data source](#D2DASH_dashboard_data_source_kinds) defines a listing.

> [!IMPORTANT]
> A map listing uses the Google Maps API. Be sure that your usage of this API is consistent with the Terms of Use, which you can access via a link displayed in this listing.

Note that in order to use the Google Maps API, you must obtain an API key. See [Specifying Basic Settings](D2IMP.md#D2IMP_settings_basic) for more information.

To add a control that displays a listing, add a control as described [earlier in this page](#D2DASH_control_adding) and configure it as follows:

- **Location** — Select either **Widget** (the default) or **Dashboard**.
- **Target** — Leave this blank.
- **Action** — Select **Show Listing** or **Show Geo Listing** (which shows a map listing).

  Then choose the listing from the drop-down list to the right.

- **Type** — Select **auto**.

  For a regular listing, this control appears as follows:

  For a map listing, this control appears as follows:

- **Control Tooltip** — Optionally type a tooltip to display when the user hovers the cursor over the control.

> [!TIP]
> To use a custom button instead of the standard icon, specify the **Type** as **button** and specify a value for **Control Label** **or Icon**.

<a id="D2DASH_control_analysis"></a>

### 11.15 Adding a Control to Display the Pivot Analysis Window

For a widget that displays a pivot table, you can add a control that displays the Pivot Analysis window. To add such a control, add a control as described [earlier in this page](#D2DASH_control_adding) and configure it as follows:

- **Location** — Select either **Widget** (the default) or **Dashboard**.
- **Target** — Leave this blank.
- **Action** — Select **Pivot Analysis**.
- **Analysis** — Select the analysis option to display, from the following:
  - **Cluster** — Performs a [cluster analysis](D2USER.md#D2USER_analysis_cluster).
  - **Distribution** — Performs a [distribution analysis](D2USER.md#D2USER_analysis_distribution).
  - **Regression** — Performs a [regression analysis](D2USER.md#D2USER_analysis_regression).
  - **Content Analysis** — Performs a [Text Analytics content analysis](D2USER.md#D2USER_analysis_txt_content). This option is available only if the pivot table is based on a subject area that includes unstructured data.
  - **Entity Analysis** — Performs a [Text Analytics entity analysis](D2USER.md#D2USER_analysis_txt_entity). This option is available only if the pivot table is based on a subject area that includes unstructured data.

For information on these options, see [Using the Pivot Analysis Window](D2USER.md#D2USER_ch_analysis).

If you do not choose an option, the user can select any option. If you do choose an option, the user sees only that option.

**•**

**Type** — Select **auto** (which is shown as the   button in this case).

- **Control Tooltip** — Optionally type a tooltip to display when the user hovers the cursor over the control.

<a id="D2DASH_control_dashboard_switch"></a>

### 11.16 Adding a Control to Display Another Dashboard

To add a control that displays another dashboard, add a control as described [earlier in this page](#D2DASH_control_adding) and configure it as follows:

- **Location** — Select either **Widget** (the default) or **Dashboard**.
- **Target** — Leave this blank.
- **Action** — Select **View Dashboard**.

**•**

**Dashboard** — Click the Search button  , click the dashboard, and click **OK**.

- **Type** — Select **button** or **auto** (which is shown as a button in this case).
- **Control Label or Icon** — Optionally type the text that you want to display on the control. Or select an icon to display next to the control.
- **Control Tooltip** — Optionally type a tooltip to display when the user hovers the cursor over the control.

> [!NOTE]
> You can also configure a pivot table widget so that you can double-click a cell and drill to another dashboard. See [Adding Pivot Table Widgets](#D2DASH_ch_pivot).

<a id="D2DASH_control_web_navigation_tokens"></a>

#### 11.16.1 Passing Values

To pass values from a dashboard to a web page, include the following tokens in the URL:

**$$$VALUELIST**

The system replaces this token with a comma-separated set of values for the selected rows of the widget, as follows:

- For a scorecard widget, the values are taken from the property that is configured with **Value Column**.
- For a pivot table widget that displays a listing, the values are taken from the listing IDs.
- For a pivot table widget that displays a KPI, the values are taken from the property that is configured with **Value Column**, if any. Otherwise the values are taken from the first column.
- In other scenarios, `$$$VALUELIST` does not have values.

  The values are assumed not to contain commas.

  As a simple example, the URL could be as follows:

  ```objectscript
  http://www.google.com/search?q=$$$VALUELIST
  ```

**$$$CURRVALUE**

  The system replaces this token with the current value of the widget, as follows:

- For a scorecard widget, the value is taken from the property that is configured with **Value Column**.
- For a pivot table widget that displays a [detail listing](D2ANLY.md#D2ANLY_adhoc_listing), the value is taken from the first selected cell that was displayed before the listing was shown.
- For other pivot table widgets, the value is taken from the first selected cell.
- In other scenarios, `$$$CURRVALUE` does not have values.

> [!NOTE]
> `$$$VALUELIST` and `$$$CURRVALUE` are not macros. They are replaced at run time, not at compile time.

<a id="D2DASH_control_web_navigation"></a>

### 11.17 Adding a Control to Display a Web Page

To add a control that displays a web page, add a control as described [earlier in this page](#D2DASH_control_adding) and configure it as follows:

- **Location** — Select either **Widget** (the default) or **Dashboard**.
- **Target** — Leave this blank.
- **Action** — Select **Navigate**.
- **URL** — Type the URL.
- **Type** — Select **button** or **auto** (which is shown as a button in this case).
- **Control Label or Icon** — Optionally type the text that you want to display on the button. Or select an icon to display next to the control.
- **Control Tooltip** — Optionally type a tooltip to display when the user hovers the cursor over the control.

<a id="D2DASH_control_action"></a>

### 11.18 Adding a Control to Perform a Custom Action

To add a control that performs a custom action, add a control as described [earlier in this page](#D2DASH_control_adding) and configure it as follows:

- **Location** — Select **Widget** (the default), **Dashboard**, or **Onclick Event**.
- **Target** — Leave this blank.
- **Action** — Select the custom action. The custom actions are at the end of the list.

  For information on creating custom actions, see [*Implementing InterSystems Business Intelligence*](D2IMP.md).

- **Type** — Select an option as follows:
  - If **Location** is **Widget** or **Dashboard**, select **button** or **auto** (which is shown as a button in this case).
  - Otherwise, ignore **Type**.
- **Control Label or Icon** — Optionally type the text that you want to display on the button. Or select an icon to display next to the control.
- **Control Tooltip** — Optionally type a tooltip to display when the user hovers the cursor over the control.

<a id="D2DASH_control_action_value"></a>

#### 11.18.1 Specifying the Value of a Row

In some cases, a custom action might require information about the context — that is, the row that the user selected before launching the action. (Other actions operate the same way no matter what the context is.) When you use custom actions, make sure that you know whether this context is required.

If a custom action requires context, do the following to specify which column contains the value to pass to the actions:

1. Identify the [column](#D2DASH_scorecard_properties) or [property](#D2DASH_widget_properties) to use as the value.
2. Reconfigure that column or property and select the **Value Column** option.

Do not select the **Value Column** option for more than one property or column in the same widget; if you do, the result is indeterminate.

<a id="D2DASH_control_hiding"></a>

### 11.19 Hiding a Control

Sometimes it is useful to add a control, specify a default value, and hide it. To hide a control, for **Type**, select **Hidden**.
