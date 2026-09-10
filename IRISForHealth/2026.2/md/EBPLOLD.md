---
id: EBPLOLD
title: Using the Legacy BPL Editor
product: IRISForHealth
version: 2026.2
release: Version 2026.2
doc_date: 2026-09-09
pages: 18
source_pdf: PDF/pdfs.zip!pdfs/pdfs/EBPLOLD.pdf
source_url: "https://docs.intersystems.com/irisforhealth20262/csp/docbook/DocBook.UI.Page.cls?KEY=EBPLOLD"
generated_by: pdf2md.py 1.0.0
---

# Using the Legacy BPL Editor

## Contents

- [1 Introduction to the Legacy BPL Editor](#1-introduction-to-the-legacy-bpl-editor)
  - [1.1 Accessing the Editor](#EBPLOLD_editorintro_access)
  - [1.2 Areas of the Page](#EBPLOLD_editorintro_intro)
  - [1.3 The BPL Diagram](#EBPLOLD_diagram_intro)
  - [1.4 See Also](#EBPLOLD_editorintro_seealso)
- [2 Creating BPL Business Processes (Legacy UI)](#2-creating-bpl-business-processes-legacy-ui)
  - [2.1 Creating a BPL Business Process](#EBPLOLD_editor_create)
  - [2.2 Opening a BPL Business Process](#EBPLOLD_editor_open)
  - [2.3 Setting General Properties of the BPL Business Process](#23-setting-general-properties-of-the-bpl-business-process)
  - [2.4 Defining the context Object](#EBPLOLD_editor_proptab_context)
  - [2.5 Adding an Activity](#EBPLOLD_editor_addingactivity)
  - [2.6 Undoing a Change](#EBPLOLD_editor_undo)
  - [2.7 Saving a BPL](#EBPLOLD_editor_save)
  - [2.8 Compiling a BPL](#EBPLOLD_editor_compile)
  - [2.9 See Also](#EBPLOLD_editor_seealso)
- [3 Editing a BPL Diagram (Legacy UI)](#3-editing-a-bpl-diagram-legacy-ui)
  - [3.1 Basics](#EBPLOLD_diagram_tips)
  - [3.2 Color Indicators](#EBPLOLD_diagram_colors)
  - [3.3 Specifying Diagram Preferences](#EBPLOLD_diagram_preferences)
  - [3.4 Adding an Activity](#EBPLOLD_diagram_activities)
    - [3.4.1 Adding a Call Activity](#EBPLOLD_editor_add_call)
  - [3.5 Editing Properties of an Activity](#EBPLOLD_diagram_activities_editing)
  - [3.6 Removing an Activity](#EBPLOLD_diagram_activities_remove)
  - [3.7 Adding a Connection](#EBPLOLD_diagram_connect)
  - [3.8 Drilling Down and Back](#EBPLOLD_diagram_drilling)
  - [3.9 Adjusting the Layout](#EBPLOLD_diagram_layout)
  - [3.10 See Also](#EBPLOLD_diagram_seealso)

<a id="EBPLOLD_editorintro"></a>

## 1 Introduction to the Legacy BPL Editor

This page introduces the legacy BPL Editor (the **Business Process Designer** page), which enables you to create BPL [business processes](EBPL.md#EBPL_intro) for interoperability [productions](EGIN.md#EGIN_intro).

> [!NOTE]
> Starting with 2026.1, the product includes a new BPL Editor. To access this application, click *Open in the new* *UI* on the existing BPL Editor. See [Introduction to the BPL Editor](EBPL.md#EBPL_editorintro).

<a id="EBPLOLD_editorintro_access"></a>

### 1.1 Accessing the Editor

To access this page:

1. Log in to the Management Portal.
2. Click **Interoperability** > **Build** > **Business Processes**.

> [!IMPORTANT]
> After a period of inactivity, the Management Portal may log you out and discard any unsaved changes. Inactivity is the time between calls to the InterSystems IRIS server. Not all actions constitute a call to the server. For example, clicking **Save** constitutes a call to the server, but typing in a text field does not. Consequently, if you are editing a business process, but have not clicked **Save** for longer than **Session Timeout** threshold, your session will expire and your unsaved changes will be discarded. After a logout, the login page appears or the current page is refreshed. For more information, see Automatic Logout Behavior in the Management Portal.

<a id="EBPLOLD_editorintro_intro"></a>

### 1.2 Areas of the Page

When you display the BPL Editor, it shows the last BPL you opened in this namespace, if any. This page has the following areas:

- The ribbon bar at the top displays options you can use to create and open BPL processes, compile the currently displayed BPL, change the zoom display of the diagram, add activities to the diagram, and so on.
- The left area displays the [BPL diagram](#EBPLOLD_diagram).
- The right area displays the following tabs:
  - **General**—contains settings for the overall definition of the BPL business process. See [Setting General Properties of the BPL Business Process](#EBPLOLD_editor_proptab_general).
  - **Context**—enables you to [define the context object](#EBPLOLD_editor_proptab_context) for this BPL business process.
  - **Activity**—contains settings for the selected item in the BPL diagram; see [Adding Activities to a BPL Diagram](#EBPLOLD_diagram_activities).
  - **Preferences**—contains settings pertaining to the appearance of the BPL diagram. See [Setting BPL Diagram Preferences](#EBPLOLD_diagram_preferences).

You can expand and collapse the right area using the double arrow icons.

<a id="EBPLOLD_diagram_intro"></a>

### 1.3 The BPL Diagram

A BPL diagram is the editable, graphical representation of the logic defined by the business process. The following is an example.

> **Figure 1** — image omitted (see PDF page 6)

A BPL business process consists of a connected set of activities, shown as different shapes in the diagram. Activities can use values received by the BPL and make decisions based on them, they call other business components, they can manipulate data, and they can call custom code. The process of creating a BPL business process consists primarily of defining the activities it includes and connecting those activities.

<a id="EBPLOLD_editorintro_seealso"></a>

### 1.4 See Also

- [Creating BPL Business Processes](#EBPLOLD_editor)
- [Editing a BPL Diagram](#EBPLOLD_diagram)

<a id="EBPLOLD_editor"></a>

## 2 Creating BPL Business Processes (Legacy UI)

This page describes at a high level how to use the [legacy BPL Editor](#EBPLOLD_editorintro) to create and edit BPL [business processes](EBPL.md#EBPL_intro) for interoperability [productions](EGIN.md#EGIN_intro).

For information on performing these tasks with the new UI, see [Creating BPL Business Processes](EBPL.md#EBPL_editor).

<a id="EBPLOLD_editor_create"></a>

### 2.1 Creating a BPL Business Process

To create a BPL business process, do the following in the BPL Editor:

1. Click **New**.

  This displays a dialog box.

2. Specify some or all of the following information:
  - **Package** (required)—Enter a package name or click the arrow to select a package in the current namespace.

    Do not use a reserved package name; see [Reserved Package Names](EGDV.md#EGDV_reserved_pkg).

  - **Name** (required)—Enter a name for your BPL business process class.
  - **Description**—Enter a description for your BPL business process class; this becomes the class description.
3. Click **OK**.

The start and end points of the BPL diagram display in the [BPL Editor](#EBPLOLD_editorintro), ready for you to add activities to your BPL business process.

<a id="EBPLOLD_editor_open"></a>

### 2.2 Opening a BPL Business Process

To open a BPL business process, do the following in the BPL Editor:

1. Click **Open**.

  If you are currently viewing a BPL and you have made changes but have not yet saved them, InterSystems IRIS prompts you to confirm that you want to proceed (which will discard those changes).

2. Click the package that contains the BPL.

  Then click the subpackage as needed.

3. Click the BPL class.
4. Click **OK**.

<a id="EBPLOLD_editor_proptab_general"></a>

### 2.3 Setting General Properties of the BPL Business Process

Each BPL business process has a small set of properties that apply to the process as a whole. To set these properties, do the following in the BPL Editor

1. Click the **General** tab.
2. Modify the following settings:
  - **Language**—Can be **Python** or **ObjectScript**.
  - **Layout**—Select either **Automatic** or **Manual** for the size of the diagram. If you select **Manual** you can enter a **Width** and **Height**.
  - **Annotation**—Enter text to include in the class description.
  - **Includes**—An optional comma-delimited list of include file names, so that you can use macros in your <code> segments.
  - **Version**—Enter an optional version number of the BPL diagram
  - **Is component**—If true, include this process in the component library where it can be called by other processes.

See [<process>](EBPL.md#EBPL_process) for details on these properties.

<a id="EBPLOLD_editor_proptab_context"></a>

### 2.4 Defining the context Object

Each BPL business process has a context object that provides information available for use in the BPL logic. To define this object, do the following in the BPL Editor:

1. Click the **Context** tab.
2. Modify the following settings:
  - **Request Class**—Choose the class of the incoming request for this process.
  - **Response Class**—Choose the class of the response returned by this process.
  - **Context Superclass**—Use this option to provide custom context properties, in a different way than adding to the **Context properties** list, described next. To use **Context Superclass**, create a custom subclass of `Ens.BP.Context`. In this subclass, define class properties to use as context properties. Use the name of this class as the value of **Context Superclass** in the business process. Then when you create <assign> actions, for example, you can choose these custom properties in addition to the standard properties of the *context* object.
3. To add a property, click the plus sign next to **Context properties**.

  Then enter values in the following fields:

  - **Property Name**—Must be a valid identifier.
  - Choose if the property data is one of the following: **Single Value**, **List Collection**, or **Array Collection**
  - **Property Type**—Type of this property including parameters.

    Enter a data type class name in the **Type** field or click the magnifying glass to browse for a class you want to use as a data type.

  - **Default Value** (ignored for collections)—Enter an initial expression for a single value data type.
  - **Instantiate**—Select this check box for object-valued properties if you want the object to be instantiated when it is created.
  - **Description**—Enter an optional description of the context property.
4. Click **OK** to save your changes or click **Cancel** to discard them.

To set property parameters such as MINVAL, MAXVAL, MINLEN, MAXLEN, or others, add data type parameters to a *context* property when you first add the property, or at any subsequent time, by inserting a comma-separated list of parameters enclosed in parentheses after the data type class name. That is, rather than simply entering `%String` or `%Integer`, you can enter data types such as:

```
%String(MAXLEN=256)
%Integer(MINVAL=0,MAXVAL=100)
%String(VALUELIST=",Buy,Sell,Hold")
```

Once you have defined properties of the *context* object, you can refer to them anywhere in BPL using ordinary dot syntax and the property name, as in: `context.MyData`

For reference details, see the following resources:

- Typically you choose the property type from types described in Data Types. These include `%String`, `%Integer`, `%Boolean`, and so on.
- System data types have optional parameters. For details, see Parameters. These include the *MINLEN* and *MAXLEN* parameters that set the minimum and maximum allowed lengths of a `%String` property. The default maximum `%String` length is 50 characters; you can reset this by setting the *MAXLEN* for that `%String` property to another value.

By default, the *ruleContext* passed to the rule is the business process execution context. If you specify a different object as a context, there are some restrictions on this object: It must have a property called `%Process` of type `Ens.BusinessProcess`; this is used to pass the business process calling context to the rules engine. You do not need to set the value of this property, but it must be present. Also, the object must match what is expected by the rule itself. No checking is done to ensure this; it is up to the developer to set this up correctly.

<a id="EBPLOLD_editor_addingactivity"></a>

### 2.5 Adding an Activity

Each BPL business process consists of a set of connected activities. In general, to add an activity to a BPL business process, do the following in the BPL Editor:

1. Click **Add Activity** in the ribbon bar.

  This adds a new shape to the BPL diagram.

2. Edit the activity details in the **Activity** tab on the right.
3. Use drag and drop options to modify how this activity is connected to others.

For details, see [Adding Activities to BPL](#EBPLOLD_diagram_activities) and [Editing a BPL Diagram](#EBPLOLD_diagram).

<a id="EBPLOLD_editor_undo"></a>

### 2.6 Undoing a Change

To undo the previous change in the BPL Editor, click the Undo button  .

<a id="EBPLOLD_editor_save"></a>

### 2.7 Saving a BPL

To save a BPL while in the BPL Editor, do one of the following:

- Click **Save**.
- Click **Save As**. Then specify a new package, class name, and description and click **OK**.
- Click **Compile**. This option saves the BPL and then compiles it.

<a id="EBPLOLD_editor_compile"></a>

### 2.8 Compiling a BPL

To compile a BPL while in the BPL Editor, click **Compile**. This option saves the BPL and then compiles it.

<a id="EBPLOLD_editor_seealso"></a>

### 2.9 See Also

- [Editing a BPL Diagram](#EBPLOLD_diagram)

<a id="EBPLOLD_diagram"></a>

## 3 Editing a BPL Diagram (Legacy UI)

Each BPL business process consists of a set of connected activities, represented by shapes in the BPL diagram. This page describes how to make changes in a BPL diagram, within the [legacy BPL Editor](#EBPLOLD_editorintro).

For information on performing these tasks with the new UI, see [Editing a BPL Diagram](EBPL.md#EBPL_diagram).

<a id="EBPLOLD_diagram_tips"></a>

### 3.1 Basics

- To select an activity, click it. When you do so, its attributes display in the **Activity** tab, where you can edit their values.
- To select multiple activities, hold down the **Ctrl** key while clicking.
- To clear the selection of a selected activity, click it again.
- You can [connect](#EBPLOLD_diagram_connect) activities via drag and drop actions.
- The toolbar provides options for adding activities; cutting, copying, pasting, deleting activities; and undoing changes.
- The BPL Editor automatically validate activities as you add them to the diagram. If it detects an element with a logical error, it displays a red warning on the **Activity** tab for the element along with the reason for the error.
- Several kinds of BPL activities are displayed as their own subdiagrams. To see them in detail, it is necessary to [drill down](#EBPLOLD_diagram_drilling) into them.

<a id="EBPLOLD_diagram_colors"></a>

### 3.2 Color Indicators

The BPL Editor provides the following color indicators for shapes in the diagram:

- Typically the interior color of a BPL diagram shape is white, with a blue outline. If you select the shape, its interior color changes to yellow and the outline becoes bolder.
- If the shape is in error, its outline is red.
- If the shape is disabled, its interior color is gray, with a gray outline. When you select a disabled shape it shows a dotted outline.

Also, when a shape represents a complex activity such as <if> or <switch> that has multiple branches, joins, or other types of related shapes elsewhere in the BPL diagram, clicking on one of these shapes highlights the related shapes in green with a purple outline.

<a id="EBPLOLD_diagram_preferences"></a>

### 3.3 Specifying Diagram Preferences

The **Preferences** tab contains the following settings that apply to the appearance of the BPL diagram:

- **Gridlines**—Select one of the following choices for the appearance of the grid lines on the diagram: **None**, **Light**, **Medium**, or **Dark**.
- **Show annotations**—Reveal or hide the text notes that explain each shape. When you reveal annotations, they appear to the upper right of each shape that has an <annotation> element in the BPL document.
- **Auto arrange**—Cause each new shapes in the diagram to automatically conform to a structured arrangement without

  needing to select   after adding each shape.

  Changing the position of shapes does not change the underlying BPL code.

<a id="EBPLOLD_diagram_activities"></a>

### 3.4 Adding an Activity

To add an activity to a BPL diagram, do the following:

1. Select an option from the **Add Activity** list.

  This immediately places a new, unconnected activity to the diagram.

2. While the new activity is still selected, specify values as needed on the **Activity** tab:
  - **Name**—Enter a name for the caption inside the shape.
  - **Disabled**—Optionally select this check box to disable the activity; clear it to enable. The default is enabled.
  - **Annotation**—Optionally enter text to appear as comments next to the shape in the diagram.

Other details depend on the type of activity. See the [BPL Reference](EBPL.md#EBPL_reference).

3. [Connect](#EBPLOLD_diagram_connect) this activity to other activities as needed.

Or if this activity should be inserted between two existing activities, do the following:

1. Select the connector that connects those two activities.
2. Select an option from the **Add Activity** list.

  This immediately inserts the new activity between the two other activities, connected to both of them.

3. While the new activity is still selected, specify values as needed on the **Activity** tab, as described above.

<a id="EBPLOLD_editor_add_call"></a>

#### 3.4.1 Adding a Call Activity

A common task in a BPL business process is to add a Call activity. The following information is necessary to properly create a new [<call>](EBPL.md#EBPL_call) to one of the available business processes or business operations in the production:

- Input
- Output
- Name
- Target
- Request

<a id="EBPLOLD_diagram_activities_editing"></a>

### 3.5 Editing Properties of an Activity

To edit properties of an activity, do the following:

1. Click the activity.
2. Specify values as needed on the **Activity** tab:
  - **Name**—Enter a name for the caption inside the shape.
  - **Disabled**—Optionally select this check box to disable the activity; clear it to enable. The default is enabled.
  - **Annotation**—Optionally enter text to appear as comments next to the shape in the diagram.

Other details depend on the type of activity. See the [BPL Reference](EBPL.md#EBPL_reference).

<a id="EBPLOLD_diagram_activities_remove"></a>

### 3.6 Removing an Activity

To remove an activity from a BPL diagram, do the following:

1. Select the activity.

2.

Click the Remove  button in the toolbar.

<a id="EBPLOLD_diagram_connect"></a>

### 3.7 Adding a Connection

Each activity is displayed with one triangular *input* point and one *output* circle. You use these when connecting activities.

To add a connection from one activity to another, do the following:

1. Click the output circle of one activity.
2. Drag the cursor to input triangle of the other activity and then release.

  Equivalently, you can click the input triangle of one activity and drag to the output circle of the other activity.

3. Optionally select the connector, and enter a name for it on the **Activity** tab.

The tool does not allow you to make an illegal connection.

Once two shapes are connected, the connection is preserved no matter where you drag the respective shapes. You can drag shapes to any layout position you wish, within the same diagram.

<a id="EBPLOLD_diagram_drilling"></a>

### 3.8 Drilling Down and Back

Several kinds of BPL activities are displayed as their own subdiagrams. To see them in detail, it is necessary to drill down into them. Examples include <foreach> and <sequence>. The main BPL diagram shows only a stub, with an indicator that you need to click for more details.

For example, the following shows a <foreach> loop, as you would see it within the main BPL diagram:

> **Figure 2** — image omitted (see PDF page 16)

The cyclical arrow icon at the bottom of the shape is a reminder that there are details not shown here. Another example is <sequence>, which displays a plus sign icon to remind you that there are more details:

> **Figure 3** — image omitted (see PDF page 16)

In all cases, to drill down, you can do either of the following:

- Click the icon (circular arrow or plus sign).

**•**

Click the activity and then click the Drill Down icon   in the toolbar.

The BPL Editor then displays the full details for that activity, from start to end.

To return to the higher logical level, lick the Drill Up icon   in the toolbar.

<a id="EBPLOLD_diagram_layout"></a>

### 3.9 Adjusting the Layout

After you add shapes or create new connections, you can tidy the diagram by clicking the arrange icon   on the tool bar.

For example, if you do not have the auto arrange feature set in your preferences, when you add a shape to a BPL diagram it looks something like the following figure.

> **Figure 4** — image omitted (see PDF page 16)

When you click the auto arrange tool   the shapes are aligned as shown in the following figure.

> **Figure 5** — image omitted (see PDF page 17)

If you want your diagrams to always use this type of structured layout, select the **Auto arrange** check box on the **Preferences** tab.

By default, when you open a BPL diagram for the first time, the auto arrange feature is enabled. This choice may or may not be appropriate for a particular drawing. You can disable automatic arrangement to ensure that your diagram always displays with exactly the layout you want by clearing the **Auto arrange** check box on the **Preferences** tab. This way, when the diagram is displayed, it does not take on any layout characteristics except what you have specified.

<a id="EBPLOLD_diagram_seealso"></a>

### 3.10 See Also

- [Creating BPL Business Processes](#EBPLOLD_editor)
