---
id: GIML
title: Using IntegratedML
product: IRISForHealth
version: 2026.3
release: Version 2026.3
doc_date: 2026-12-14
pages: 54
source_pdf: PDF/pdfs.zip!pdfs/pdfs/GIML.pdf
source_url: "https://docs.intersystems.com/irisforhealth20263/csp/docbook/DocBook.UI.Page.cls?KEY=GIML"
generated_by: pdf2md.py 1.0.0
---

# Using IntegratedML

## Contents

- [1 Introduction to IntegratedML](#1-introduction-to-integratedml)
  - [1.1 Purpose](#GIML_Intro_Purpose)
  - [1.2 Introduction to Machine Learning](#GIML_Intro_Background)
- [2 IntegratedML Basics](#2-integratedml-basics)
  - [2.1 Creating Model Definitions](#GIML_Basics_Create)
    - [2.1.1 Examples — CREATE MODEL](#GIML_Basics_Create_Examples)
    - [2.1.2 Preparing Data for your Model](#GIML_Basics_Create_Prep)
    - [2.1.3 See More](#GIML_Basics_Create_SeeMore)
  - [2.2 Training Models](#GIML_Basics_Train)
    - [2.2.1 Examples — TRAIN MODEL](#GIML_Basics_Train_Examples)
    - [2.2.2 Adding Training Parameters (the USING clause)](#GIML_Basics_Train_Parameter)
    - [2.2.3 See More](#GIML_Basics_Train_SeeMore)
  - [2.3 Validating Models](#GIML_Basics_Validate)
    - [2.3.1 Examples — VALIDATE MODEL](#GIML_Basics_Validate_Examples)
    - [2.3.2 See More](#GIML_Basics_Validate_SeeMore)
  - [2.4 Making Predictions](#GIML_Basics_Predict)
    - [2.4.1 PREDICT](#GIML_Basics_Predict_Predict)
    - [2.4.2 PROBABILITY](#GIML_Basics_Predict_Probability)
    - [2.4.3 SELECT WITH PREDICTIONS](#GIML_Basics_Predict_Select)
  - [2.5 Walkthrough](#GIML_Basics_Walkthrough)
- [3 Providers](#3-providers)
  - [3.1 AutoML](#GIML_Configuration_Providers_AutoML)
    - [3.1.1 Installing AutoML](#GIML_Configuration_Providers_AutoML_Install)
    - [3.1.2 Training Parameters — AutoML](#GIML_Configuration_Providers_AutoML_Parameters)
    - [3.1.3 Feature Engineering](#GIML_Configuration_Providers_AutoML_Feature)
    - [3.1.4 Model Selection](#GIML_Configuration_Providers_AutoML_Selection)
    - [3.1.5 Platform Support and Known Issues](#GIML_Configuration_Providers_AutoML_Issues)
    - [3.1.6 See More](#GIML_Configuration_Providers_AutoML_SeeMore)
  - [3.2 PMML](#GIML_Configuration_Providers_PMML)
    - [3.2.1 How PMML Models work in IntegratedML](#GIML_Configuration_Providers_PMML_Intro)
    - [3.2.2 How to import a PMML Model](#GIML_Configuration_Providers_PMML_Import)
    - [3.2.3 Examples](#GIML_Configuration_Providers_PMML_Examples)
    - [3.2.4 Additional Parameters](#GIML_Configuration_Providers_PMML_Parameters)
- [4 ML Configurations](#4-ml-configurations)
  - [4.1 Creating ML Configurations](#GIML_Configuration_Create)
    - [4.1.1 Creating ML Configurations using the System Management Portal](#GIML_Configuration_Create_SMP)
    - [4.1.2 Creating ML Configurations using SQL](#GIML_Configuration_Create_SQL)
  - [4.2 Setting the ML Configuration](#GIML_Configuration_Set)
    - [4.2.1 Setting ML Configuration for the Given Process using SQL](#GIML_Configuration_Set_SQL)
    - [4.2.2 Setting the System Default ML Configuration using the System Management Portal](#422-setting-the-system-default-ml-configuration-using-the-system-management-portal)
  - [4.3 Maintaining ML Configurations](#GIML_Configuration_Maintain)
    - [4.3.1 Altering ML Configurations](#GIML_Configuration_Alter)
    - [4.3.2 Deleting ML Configurations](#GIML_Configuration_Drop)
- [5 Custom Models](#5-custom-models)
  - [5.1 Model Creation](#GIML_Custom_Define)
    - [5.1.1 Other Considerations](#MB_720)
  - [5.2 Example Models](#GIML_Custom_Example)
- [6 Model Maintenance](#6-model-maintenance)
  - [6.1 Viewing Models](#GIML_Using_Maintain_View)
    - [6.1.1 ML_MODELS](#GIML_Using_Maintain_View_Models)
    - [6.1.2 ML_TRAINED_MODELS](#GIML_Using_Maintain_View_TrainedModels)
    - [6.1.3 ML_TRAINING_RUNS](#GIML_Using_Maintain_View_TrainingRuns)
    - [6.1.4 ML_VALIDATION_RUNS](#GIML_Using_Maintain_View_ValidationRuns)
    - [6.1.5 ML_VALIDATION_METRICS](#GIML_Using_Maintain_View_ValidationMetrics)
  - [6.2 Altering Models](#GIML_Using_Maintain_Alter)
  - [6.3 Deleting Models](#GIML_Using_Maintain_Drop)

<a id="GIML_Intro"></a>

## 1 Introduction to IntegratedML

IntegratedML is a feature within InterSystems IRIS® data platform which allows you to use automated machine learning functions directly from SQL to create and use predictive models.

<a id="GIML_Intro_Purpose"></a>

### 1.1 Purpose

Successful organizations recognize the need to develop applications that effectively harness the massive amounts of data available to them. These organizations want to use machine learning to train predictive models from large datasets, so that they can make critical decisions based on their data. This places organizations without the in-house expertise to build machine learning models at a significant disadvantage. For this reason, InterSystems has created IntegratedML.

IntegratedML enables developers and data analysts to build and deploy machine learning models within a SQL environment, without any expertise required in feature engineering or machine learning algorithms. Using IntegratedML, developers can use SQL queries to create, train, validate, and execute machine learning models.

IntegratedML considerably reduces the barrier to entry into using machine learning, enabling a quick transition from having raw data to having an implemented model. It is not meant to replace data scientists, but rather complement them.

<a id="GIML_Intro_Background"></a>

### 1.2 Introduction to Machine Learning

To understand IntegratedML, you need an introductory understanding of several commonly used terms:

- Machine learning
- Models
- Regression versus classification
- Training
- Features and labels
- Model validation

**What is Machine Learning?**

*Machine learning* is the study of computer algorithms that identify and extract patterns from data in order to build and use predictive *models*.

<a id="GENSYM__1"></a>

***Figure 1–1:Traditional Programming vs. Machine Learning***

> **Figure 1** — image omitted (see PDF page 8)

In traditional programming, a program is manually developed that, when executed on input data, generates the desired output. In machine learning, the computer takes sample data and its known (or expected) output to develop a program (in this case, a predictive model), which can in turn be executed on further data.

**Training a Model**

The *training* process is how a machine learning algorithm develops a predictive model. The algorithm uses sample data, or *training data*, to identify patterns that map the inputs to the desired output. These inputs (or *features)* and outputs (or *labels*) are columns in the data set. A trained machine learning model has an algorithmically derived relationship between the features and the resulting label.

**Validating a Model**

After training a model, but before deployment, you can validate your model to confirm that is useful on data aside from the data that was used to train it. *Model validation* is the process of evaluating a model’s predictive performance by comparing the model’s output to the results of real data. While training data was used to train the model, *testing* data is used to validate it. In the simplest case, the testing dataset is data from an original dataset that is set aside from the training data.

**Using a Model**

A trained machine learning model is used to make *predictions* on new data. This data contains the same features as the training and testing data, but without the label column; the label is the output of the model.

**Regression versus Classification**

A regression model is used to predict continuous numeric values, such as cost, lab result, and so on, and may therefore output a label value (for example, $12.52) that does not appear in the training data. A classification model is used to predict discrete values such as true/false, country name, and so on, where possible label values are defined by those that appear in the training data; for example, if the label is country name, predicted values are restricted to the country names that actually appear in the training data. When using a classification model you can also output the [probability](#GIML_Basics_Predict_Probability) of a specified value being the label value for each prediction, allowing you to evaluate the relative strength of predictions of that value.

<a id="GIML_Basics"></a>

## 2 IntegratedML Basics

IntegratedML is a feature within InterSystems IRIS® data platform which allows you to use automated machine learning functions directly from SQL to create and use predictive models.

<a id="GENSYM__2"></a>

**Figure 2–1: IntegratedML Workflow**

|  | Create Model Create ML Configuration<br>ML Configuration<br>Model Definition<br>Provider<br>Name<br>Provider-specific<br>Features<br>settings<br>Label<br>Set ML Configuration<br>Train Model<br>Trained Model<br>Predict<br>Select with Predictions Provider<br>Probability<br>Validate Model |
| --- | --- |
|  | Validate Model |

1. To use IntegratedML, you begin by specifying a model definition, which contains metadata about the input fields (features), predicted field (label), and the data types of these fields. Only the structure of the data is stored within the model definition, not the data itself.
  - *Optional* — You can select the ML configuration, which specifies a provider to perform training. You can customize this configuration before training, or use the system-default configuration without any action needed.
2. You train the model on data, using the provider specified in the active ML configuration. The provider uses a structured process to compare the performance of different machine learning model types (linear regression, random forest, etc.) with the dataset and return the appropriate model. This process varies by the provider.
  - *Optional* — After training the model, you can validate the model using test data to evaluate the predictive performance of the model.
3. Your trained model can now be invoked by SQL functions to make predictions on data.

**Definitions**

See below for definitions of IntegratedML-specific terms:

**Models**

*Models* are the primary objects used in IntegratedML. There are two types of model entities:

- *Model Definitions* — With IntegratedML, models are part of the database schema, like tables or indexes. The [**CREATE MODEL**](RSQL.md#RSQL_createmodel) statement introduces a new model definition into the schema. This model definition specifies the features, labels, and data types, along with the ML configuration to be used for training.
- *Trained Models*— The [**TRAIN MODEL**](RSQL.md#RSQL_trainmodel) command uses a model definition to train a model with a provider specified by your configuration. This trained model is used to make predictions on data.

**Providers**

  Several organizations offer ML-as-a-Service, supplying the tools and computational power to develop machine learning models based on datasets supplied by customers. These automated solutions often come in standalone applications, with no framework that connects directly to your datasets. You are then burdened with exporting your data to other workflows, subject to conditions that vary based on the machine learning framework.

  IntegratedML addresses these issues by bringing automated machine learning capabilities directly inside the InterSystems IRIS® data platform, facilitating the connection between your data in InterSystems IRIS and these automated workflows. InterSystems developed AutoML, a machine learning engine, for use with IntegratedML.

**ML Configurations**

  An *ML configuration* is a collection of settings that IntegratedML uses to train a model. Primarily, a configuration specifies a machine learning provider that will perform training. Depending on the provider, the configuration may also specify requisite information for connection such as a URL and/or an API token. A default ML configuration is immediately active upon installation, requiring no adjustment in a simplest case. Optionally, you can create and select additional configurations to suit individual needs.

<a id="GIML_Basics_Create"></a>

### 2.1 Creating Model Definitions

Before you can train a model, you must use the [**CREATE MODEL**](RSQL.md#RSQL_createmodel) statement to specify a model definition. A model definition is a template that IntegratedML uses to train models; it contains metadata about the input fields (features), predicted field (label), and the data types of these fields. Only the structure of the data is stored within the model definition, not the data itself.

IntegratedML can be used to create three kinds of models: regression, classification, and time series. The syntax for creating models for regression or classification tasks differs from the syntax for creating models for time series tasks. You can refer to these varying syntaxes on the [**CREATE MODEL**](RSQL.md#RSQL_createmodel) reference page.

<a id="GIML_Basics_Create_Examples"></a>

#### 2.1.1 Examples — CREATE MODEL

The following examples highlight use of different clauses for your **CREATE MODEL** statements. The first three examples outline various options when creating a regression or classification model, while the last example shows how to create a time series model.

**Selecting Feature Columns with FROM**

The following command creates a model definition `HousePriceModel`. The label column, or the column to be predicted, is `Price`. The columns of the `HouseData` table are implicitly sourced as the feature columns of the model definition by using a **FROM** clause:

```sql
CREATE MODEL HousePriceModel PREDICTING (Price) FROM HouseData
```

> [!IMPORTANT]
> If you do not use **FROM** in your **CREATE MODEL** statement for a classification or regression model, **FROM** is required in your **TRAIN MODEL** statement.

**Selecting Feature Columns with WITH**

The following command creates the same model definition as above, `HousePriceModel`, but uses a **WITH** clause to explicitly name the feature columns and their data types:

```sql
CREATE MODEL HousePriceModel PREDICTING (Price) WITH (TotSqft numeric, num_beds integer, num_baths
 numeric)
```

**Selecting Training Parameters with USING**

The following command uses the optional **USING** clause to specify parameters for the provider to train with. See [Adding Training Parameters (the USING clause)](#GIML_Basics_Train_Parameter) for further discussion of the **USING** clause.

```sql
CREATE MODEL HousePriceModel PREDICTING (Price) FROM HouseData USING {"seed": 3}
```

**Creating a Time Series Model**

As opposed to the other examples, which create models used for regression or classification tasks, this example creates a time series model that predicts subsequent rows at 3 steps into the future.

```sql
CREATE TIME SERIES MODEL ForecastModel PREDICTING (*) BY (date) FROM WeatherData USING
{"FORWARD":3 }
```

<a id="GIML_Basics_Create_Prep"></a>

#### 2.1.2 Preparing Data for your Model

Before creating a model definition, you should consider the following items to prepare your dataset:

- Organize your data into a singular view or table.
- Evaluate your features:
  - If you have a column that is missing values for several rows, or contains NULL values for several rows, you may want to remove the column as this could adversely affect your trained model. You can also consider using a [**CASE**](RSQL.md#RSQL_case) expression to replace NULLs in your columns however you like.
  - Text-heavy data makes model training much slower.

<a id="GIML_Basics_Create_SeeMore"></a>

#### 2.1.3 See More

You can view model definitions in the [INFORMATION_SCHEMA.ML_MODELS](#GIML_Using_Maintain_View_Models) view.

See [Model Maintenance](#GIML_Maintain) for more operations you can perform with your model definitions.

For complete information about the **CREATE MODEL** statement, see the [InterSystems SQL Reference](RSQL.md#RSQL_createmodel).

<a id="GIML_Basics_Train"></a>

### 2.2 Training Models

After creating a model definition, you can use the [**TRAIN MODEL**](RSQL.md#RSQL_trainmodel) statement to train a [predictive model](#GIML_Basics_Predict). IntegratedML trains this model using the [provider](#GIML_Configuration_Providers) specified by your [ML configuration](#GIML_Configuration). The provider uses a structured process to compare the performance of different machine learning model types (linear regression, random forest, etc.) with the data and return the appropriate model.

Refer to the [**TRAIN MODEL**](RSQL.md#RSQL_createmodel) reference page for a syntax overview and full description.

<a id="GIML_Basics_Train_Examples"></a>

#### 2.2.1 Examples — TRAIN MODEL

The following examples highlight use of different clauses for your **TRAIN MODEL** statements:

**Simplest Syntax**

The following command trains a model with the `HousePriceModel` model definition:

```sql
TRAIN MODEL HousePriceModel
```

> [!IMPORTANT]
> If you did not use **FROM** in your **CREATE MODEL** statement, **FROM** is required in your **TRAIN MODEL** statement.

**Selecting Training Data with FROM**

The following command trains a model with the `HousePriceModel` model definition and `HouseData` as training data:

```sql
TRAIN MODEL HousePriceModel FROM HouseData
```

**Naming the Training Run with AS**

The following command trains a model with the `HousePriceModel` model definition. This trained model is saved with the name `HousePriceModelTrained`

```sql
TRAIN MODEL HousePriceModel AS HousePriceModelTrained FROM HouseData
```

**Matching Feature Columns with WITH**

The following command trains a model with the `HousePriceModel` model definition, and uses the **FOR** and **WITH** clauses to explicitly match the label and feature columns, respectively, between the training set and the model definition:

```sql
TRAIN MODEL HousePriceModel FOR house_price WITH (TotSqft = house_area, num_beds = beds, num_baths
 = bathrooms) FROM OtherHouseData
```

**Selecting Training Parameters with USING**

The following command uses the optional **USING** clause to specify parameters for the provider to train with. See [Adding Training Parameters (the USING clause)](#GIML_Basics_Train_Parameter) for further discussion of the **USING** clause.

```sql
TRAIN MODEL HousePriceModel USING {"seed": 3}
```

<a id="GIML_Basics_Train_Parameter"></a>

#### 2.2.2 Adding Training Parameters (the USING clause)

The **USING** clause allows you to specify values for parameters that affect how your provider trains models. Machine learning experts can use this feature to fine-tune training runs to their needs.

For example:

```
TRAIN MODEL my-model USING {"seed": 3}
```

You can use the **USING** clause to pass provider-specific training parameters. This clause accepts a JSON string containing key-value pairs of parameter names and parameter values. These value pairs are case insensitive.

You can pass a **USING** clause in your **CREATE MODEL** and **TRAIN MODEL** statements, as well as in your ML configurations. They resolve as follows:

- Any parameters you specify with a **USING** clause in your **TRAIN MODEL** command override values for the same parameters you may have specified in your **CREATE MODEL** command or in your default ML configuration.
- Any parameters you specify with a **USING** clause in your **CREATE MODEL** command are implicitly used for your **TRAIN MODEL** command, and override values for the same parameters you may have specified in your default ML configuration.
- If you do not specify a **USING** in your **CREATE MODEL** or **TRAIN MODEL** commands, your model uses the **USING** clause specified by your default ML configuration.

All parameter names must be passed as strings, and the values must be passed in the type specific to the parameter. Lists should be input in the form of a string with commas as delimiters.

See [AutoML](#GIML_Configuration_Providers_AutoML_Parameters) for information about the parameters available.

<a id="GIML_Basics_Train_SeeMore"></a>

#### 2.2.3 See More

You can view trained models and the results of training runs in the [INFORMATION_SCHEMA.ML_TRAINED_MODELS](#GIML_Using_Maintain_View_TrainedModels) view and [INFORMATION_SCHEMA.ML_TRAINING_RUNS](#GIML_Using_Maintain_View_TrainingRuns) view, respectively. Trained models are associated with the model definition from which they were trained.

See [Model Maintenance](#GIML_Maintain) for more operations you can perform with your trained models.

For complete information about the **TRAIN MODEL** statement, see the [InterSystems SQL Reference](RSQL.md#RSQL_trainmodel).

<a id="GIML_Basics_Validate"></a>

### 2.3 Validating Models

While training, the provider performs validation throughout the process of outputting a trained model. IntegratedML supplies the [**VALIDATE MODEL**](RSQL.md#RSQL_validatemodel) statement so that you can perform your own validation on a model. **VALIDATE MODEL** returns simple metrics for regression, classification, and time series models based on the provided testing set.

Refer to the [**VALIDATE MODEL**](RSQL.md#RSQL_createmodel) reference page for a syntax overview and full description.

<a id="GIML_Basics_Validate_Examples"></a>

#### 2.3.1 Examples — VALIDATE MODEL

The following examples highlight use of different clauses for your **VALIDATE MODEL** statements:

**Simplest Syntax**

The following command validates the trained `HousePriceModel` using `HouseTesting` as a testing data set:

```sql
VALIDATE MODEL HousePriceModel From HouseTesting
```

**Naming the Validation Run with AS**

The following command validates the trained `HousePriceModel` and saves the validation run as `HousePriceValidation` using `HouseTesting` as a testing data set:

```sql
VALIDATE MODEL HousePriceModel AS HousePriceValidation From HouseTesting
```

**Matching Feature Columns with WITH**

The following command validates the trained `HousePriceModel` and uses a **WITH** clause to explicitly match feature columns from the testing data set, `HouseTesting`:

```sql
VALIDATE MODEL HousePriceModel WITH (TotSqft = area, num_beds = beds, num_baths = baths) From
HouseTesting
```

<a id="GIML_Basics_Validate_SeeMore"></a>

#### 2.3.2 See More

You can see validation runs and their results in the [INFORMATION_SCHEMA.ML_VALIDATION_RUNS](#GIML_Using_Maintain_View_ValidationRuns) view and [INFORMATION_SCHEMA.ML_VALIDATION_METRICS](#GIML_Using_Maintain_View_ValidationMetrics) view, respectively

For complete information about the **VALIDATE MODEL** statement and validation metrics, see the [InterSystems SQL Reference](RSQL.md#RSQL_validatemodel).

<a id="GIML_Basics_Predict"></a>

### 2.4 Making Predictions

Each trained model has a specialized function, [**PREDICT**](RSQL.md#RSQL_predict), that calls on the provider to predict the result for each row in the applicable row-set. Classification models additionally have the [**PROBABILITY**](RSQL.md#RSQL_probability) function, that calls on the provider to return the probability that the specified value is the correct result for the model.

These are scalar functions. and can be used anywhere in a SQL query and in any combination with other fields and functions.

<a id="GIML_Basics_Predict_Predict"></a>

#### 2.4.1 PREDICT

You can use the [**PREDICT**](RSQL.md#RSQL_predict) function to return the estimated (for regression models) or most likely (for classification models) value for the label column, by applying the given model (and hence provider) to each row in the applicable row-set. Each row provides the input columns (feature columns), from which the model returns the output (label). A row-set can be any set of rows that includes the required feature columns and the label column.

**Syntax**

The **PREDICT** function has the following syntax:

```sql
PREDICT(model-name [ USE trained-model-name ] [ WITH feature-column-clause ] )
```

**Examples**

The following statements use the specialized **PREDICT** function of the model `HousePriceModel` in various forms:

```sql
SELECT *, PREDICT(HousePriceModel) FROM NewHouseData
```

```sql
SELECT * FROM NewHouseData WHERE PREDICT(HousePriceModel) > 500000
```

You can use the **WITH** clause to make a prediction based on specified values corresponding to columns in the trained model, rather than a full dataset. Arguments must be ordered exactly as specified in your **CREATE MODEL** statement; missing arguments can be indicated by empty commas. For example, the following statement makes predictions based on two sets of column data:

```sql
SELECT PREDICT(HousePriceModel WITH ({4200, 5, 4},{3800, , 3)))
```

You can also use **WITH** to specify the mapping of columns between the model and a dataset different from the one it was created on. The following statement maps three feature columns from the model to columns in the alternate dataset:

```sql
SELECT PREDICT(HousePriceModel WITH (TotSqft = house_area, num_beds = beds, num_baths = bathrooms) FROM
 OtherHouseData
```

**See More**

For complete information about the **PREDICT** function, see the [InterSystems SQL Reference](RSQL.md#RSQL_predict).

<a id="GIML_Basics_Predict_Probability"></a>

#### 2.4.2 PROBABILITY

When using classification models, which predict discrete values such as true/false or country name (as opposed to regression models, which predict continuous numeric values such as cost or lab result), you can use the [**PROBABILITY**](RSQL.md#RSQL_probability) function to return for each row the probability that the specified label value is the predicted label value. This allows you to evaluate the relative strength of predictions of that value.

**Syntax**

The **PROBABILITY** function has the following syntax:

```sql
PROBABILITY(model-name [ USE trained-model-name ] FOR label-value [ WITH feature-column-clause ] )
```

**Examples**

The following statements use the specialized **PROBABILITY** function of the model `Iris_model` in various forms:

```sql
SELECT *, PROBABILITY(Iris_Model FOR 'iris-setosa') FROM Iris_Flower_Set
```

```sql
SELECT * FROM Iris_Flower_Set WHERE PROBABILITY(Iris_Model FOR 'iris-setosa') < 0.3
```

The following statement uses the specialized **PROBABILITY** function of the model `EmailFilter`. Since this is a binary classification model, with boolean values of 0 or 1 as the sole output, it can use the implicit **FOR** value of 1 to omit the **FOR** clause:

```sql
SELECT * FROM EmailData WHERE PROBABILITY(EmailFilter) > 0.7
```

**See More**

For complete information about the **PROBABILITY** function, see the [InterSystems SQL Reference](RSQL.md#RSQL_probability).

<a id="GIML_Basics_Predict_Select"></a>

#### 2.4.3 SELECT WITH PREDICTIONS

Since time series models predict rows of data, rather than specific elements, you must execute a [**SELECT**](RSQL.md#RSQL_select) statement to see a model’s predictions.

**Syntax**

A **SELECT WITH PREDICTIONS** command has the following syntax:

```sql
SELECT WITH PREDICTIONS(model-name) columns FROM table-name
```

**Examples**

The following example selects all rows and columns from a table:

```sql
SELECT WITH PREDICTIONS(WeatherModel) * FROM Weather.Data
```

The following example selects only the rows after a certain date, allowing you to view a section of the table, such as the set of predicted rows:

```sql
SELECT WITH PREDICTIONS(WeatherModel) * FROM Weather.Data WHERE Date > 20220101
```

**See More**

For complete information about selecting with predictions, see the [InterSystems SQL Reference](RSQL.md#RSQL_select).

<a id="GIML_Basics_Walkthrough"></a>

### 2.5 Walkthrough

This walkthrough illustrates the simple and powerful syntax IntegratedML offers through application to a real world scenario. Using a small number of SQL queries, the user develops a validated predictive model using their data.

Administrators in a health system have grown concerned about the increasing readmission rate for patients. Clinicians could be more cautions across the board when evaluating patient systems, but there are no defined criteria that would inform them of what to look for. Before investing fully into a new analytical solution, they task their data analyst with quickly developing a model to find trends in the profiles of patients that are readmitted. With their data stored on the InterSystems IRIS® data platform database platform, the analyst knows that using IntegratedML would be far faster than any other solution that requires manually formatting and moving their data outside the platform.

**Preparing the Data**

Before using IntegratedML, the analyst prepares the data to make sure it is clean and ready for training. Any data the analyst needs from multiple tables are put into a singular view, for ease of use. In this example, the view is named `Hospital.PatientDataView`.

**Customizing the Configuration**

The analyst chooses to go with the default configuration for using IntregratedML. While the analyst is aware of the different providers they could use to train the model, for speed and ease of use they have gone with the default configuration with no additional syntax required.

**Creating the Model**

Data in hand, organized into a singular view, the analyst creates the model definition to be trained by an automated machine learning function. This definition, named `PatientReadmission`, specifies `IsReadmitted` as the label column to be predicted:

```sql
CREATE MODEL PatientReadmission PREDICTING (IsReadmitted) FROM Hospital.PatientDataView
```

**Training the Model**

The analyst now trains the model:

```sql
TRAIN MODEL PatientReadmission
```

The analyst does not need to specify any customized parameters for training.

**Validating the Model**

The analyst validates the model using a testing dataset they prepared (`Hospital.PatientDataViewTesting`), to get metrics on performance, and views these metrics:

```sql
VALIDATE MODEL PatientReadmission FROM Hospital.PatientDataViewTesting
SELECT * FROM INFORMATION_SCHEMA.ML_VALIDATION_METRICS
```

**Making Predictions with the Model**

With the model trained and validated, the analyst can now apply the model to make predictions on different datasets with the same schema. The analyst applies the model to `Hospital.NewPatientDataView`, a dataset containing information for patients that have been admitted in the past week, to see if any are susceptible for readmission:

```sql
SELECT ID FROM Hospital.NewPatientDataView WHERE PREDICT(PatientReadmission) = 1
```

**Summary**

In total, the analyst entered the following SQL queries to go from raw data to an active predictive model:

```sql
CREATE MODEL PatientReadmission PREDICTING (IsReadmitted) FROM Hospital.PatientDataView
TRAIN MODEL PatientReadmission
VALIDATE MODEL PatientReadmission FROM Hospital.PatientDataViewTesting
SELECT * FROM INFORMATION_SCHEMA.ML_VALIDATION_METRICS
SELECT ID FROM Hospital.NewPatientDataView WHERE PREDICT(PatientReadmission) = 1
```

<a id="GIML_Configuration_Providers"></a>

## 3 Providers

Providers are powerful machine learning frameworks that are accessible in a common interface in IntegratedML. To choose a provider for training, select an [ML configuration](#GIML_Configuration) which specifies the desired provider.

You can pass additional parameters specific to these providers with a **USING** clause. See [Adding Training Parameters (the USING clause)](#GIML_Basics_Train_Parameter) for further discussion.

> [!NOTE]
> The H2O and DataRobot providers available before version 2025.1 of InterSystems IRIS have been discontinued. Please refer to [Deprecated and Discontinued Features](GCRN.md#GCRN_discontinued_features) for more details.

<a id="GIML_Configuration_Providers_AutoML"></a>

### 3.1 AutoML

AutoML is an automated machine learning system developed by InterSystems, housed within InterSystems IRIS® data platform. AutoML trains models quickly to produce accurate results. Additionally, AutoML features basic *natural language* *processing* (NLP), allowing the provider to smartly incorporate feature columns with unstructured text into machine learning models.

*%AutoML* is the system-default ML configuration for IntegratedML, and points to AutoML as the provider.

To use AutoML, you must configure your instance to use Python 3.11 or later. See [Use the Flexible Python Runtime Feature](GEPYTHON.md#GEPYTHON_flexible) for information on how to configure your instance to use a supported Python version.

<a id="GIML_Configuration_Providers_AutoML_Install"></a>

#### 3.1.1 Installing AutoML

AutoML is a Python package installed with `pip` named `intersystems-iris-automl`. Once installed, the module can be imported into any Python file as `iris_automl`.

To install the `intersystems-iris-automl` package in your instance of InterSystems IRIS, execute the following command through the command line:

```
python -m pip install --index-url https://registry.intersystems.com/pypi/simple --no-cache-dir --target
 <your installation directory>\mgr\python intersystems-iris-automl
```

<a id="GIML_Configuration_Providers_AutoML_Parameters"></a>

#### 3.1.2 Training Parameters — AutoML

You can pass training parameters with a [**USING**](#GIML_Basics_Train_Parameter) clause. For example:

```sql
TRAIN MODEL my-model USING {"seed": 3}
```

With AutoML, you can pass the following parameters into your training queries:

**Training ParameterDescription**

| Training Parameter | Description |
| --- | --- |
| seed | A seed to initialize the random number generator.You can manually<br>set any integer as the seed for reproducibility between training runs.<br>By default, seed is set to “None”. |
| verbosity | Determines how verbose the output of each training run is.This output<br>can be found in the ML TRAINING RUNS view.You can specify any<br>_ _<br>of the following options for verbosity:<br>• 0 — Minimal/no output.<br>• 1 — Moderate output.<br>• 2 — Full output. This is the default setting for verbosity. |
| TrainMode | Determines the model selection metric for classification models.You<br>can specify one of the following options for TrainMode:<br>• “TIME” — Model selection prioritizes faster training time.<br>• “BALANCE” — Model selection compares models by an equal<br>proportion of each model’s respective score and training time.<br>• “SCORE” — Model selection does not factor training run time at all.<br>This is the default setting for TrainMode.<br>See the AutoML Reference for more information about these different<br>modes. |
| MaxTime | The number of minutes allotted for initiating training runs. This does<br>not necessarily limit training time. For example, if the MaxTime is set<br>to 3000 minutes and there are 2 minutes remaining after a model is<br>trained, another model could still be trained. By default, MaxTime is<br>set to 14400 minutes.<br>Note: This parameter is only applicable if TrainMode is set to<br>“TIME” . |
| MinimumDesiredScore | The minimum score to allow for classification model selection,<br>irrespective of the training mode selected.You can set any value<br>between 0 and 1. By default, MinimumDesiredScore is set to 0.<br>Note: This parameter is only applicable if TrainMode is set to<br>“TIME” .<br>If the trained logistic regression or random forest classifier<br>model exceeds the MinimumDesiredScore, then AutoML<br>does not train the neural network model. See the AutoML<br>Reference for more information about the different models<br>used for classification models. |
| IsRegression | Specifies whether AutoML should perform a regression task or a<br>classification task. There are two values: 1 (for a regression task) and<br>0 (for a classification task).<br>If IsRegression is omitted or if it is set to any value besides 0 or 1,<br>AutoML determines which type of task to perform. |

<a id="GIML_Configuration_Providers_AutoML_Feature"></a>

#### 3.1.3 Feature Engineering

AutoML uses feature engineering to modify existing features, create new ones, and remove unnecessary ones. These steps improve training speed and performance, including:

- Column type classification to correctly use features in models
- Feature elimination to remove redundancy and improve accuracy
- One-hot encoding of categorical features
- Filling in missing or null values in incomplete datasets
- Creating new columns pertaining to hours/days/months/years, wherever applicable, to generate insights in your data related to time.

<a id="GIML_Configuration_Providers_AutoML_Selection"></a>

#### 3.1.4 Model Selection

If a regression model is determined to be appropriate, AutoML uses a singular process for developing a regression model.

For classification models, AutoML uses the following selection process to determine the most accurate model:

1. If the dataset is too large, AutoML samples down the data to speed up the model selection process. The full dataset is still used for training after model selection.
2. AutoML determines if the dataset presents a binary classification problem, or if multiple classes are present, to use the proper scoring metric.
3. Using Monte Carlo cross validation, AutoML selects the model with the best scoring metrics for training on the entire dataset.

> [!NOTE]
> A more detailed description of this model selection process can be found in the [*AutoML Reference*](GAUTOML.md#GAUTOML_Selection).

<a id="GIML_Configuration_Providers_AutoML_Issues"></a>

#### 3.1.5 Platform Support and Known Issues

**Supported Platforms**

The AutoML provider is not supported on the following platforms:

- any IBM AIX® platform
- Red Hat Enterprise Linux 8 for ARM
- Ubuntu 20.04 or Ubuntu 24.04 for ARM

**pip Version Requirement**

  Installation of AutoML requires a pip version of 20.3 or later. By default, Python versions 3.8.x or 3.9.0–3.9.2 do not use this version of pip, and you must manually upgrade pip to at least 20.3 to correctly install AutoML.

  To update your version of pip execute the following command:

  ```
  pip install --upgrade pip
  ```

**AutoML and Embedded Python Package Isolation**

  AutoML is implemented using Python, which may lead to improper isolation between AutoML Python packages and Embedded Python packages. As a result, AutoML may be unable to find packages it needs to work correctly. To avoid this issue, add `<path to instance>/lib/automl` to the Python *sys.path* within your instance of InterSystems IRIS. To do so, open a Python shell with %SYS.Python.Shell() (requires [`%Development_Shell:USE`](GSA.md#GSA_using_resources_admindev_dev)) and enter the following commands:

  ```python
  import sys
  sys.path.append("<path to instance>\\lib\\automl")
  ```

Additionally, on Windows, AutoML requires using Python 3.11.

<a id="GIML_Configuration_Providers_AutoML_SeeMore"></a>

#### 3.1.6 See More

For more information about how AutoML works, see the [*AutoML Reference*](GAUTOML.md).

<a id="GIML_Configuration_Providers_PMML"></a>

### 3.2 PMML

IntegratedML supports [PMML](APMML.md) as a PMML consumer, making it easy for you to import and execute your PMML models using SQL.

<a id="GIML_Configuration_Providers_PMML_Intro"></a>

#### 3.2.1 How PMML Models work in IntegratedML

As with any other provider, you use a [**CREATE MODEL**](RSQL.md#RSQL_createmodel) statement to specify a model definition, including features and labels. This model definition must contain the same features and label that your PMML model contains.

The **TRAIN MODEL** statement operates differently. Instead of “training” data, the **TRAIN MODEL** statement imports your PMML model. No training is necessary because the PMML model exhibits the properties of a trained model, including information on features and labels. The model is identified by a **USING** clause.

> [!IMPORTANT]
> The feature and label columns specified in your model definition must match the feature and label columns of the PMML model.

While you still require a **FROM** clause in either your **CREATE MODEL** or **TRAIN MODEL** statement, the data specified is not used whatsoever.

Using your “trained” PMML model to make predictions works the same as any other trained model in IntegratedML. You can use the **PREDICT** function with any data that contains feature columns matching your PMML definition.

<a id="GIML_Configuration_Providers_PMML_Import"></a>

#### 3.2.2 How to import a PMML Model

Before you can use a PMML model, [set `%PMML` as your ML configuration](#GIML_Configuration_Set), or select a different ML configuration where `PROVIDER` points to `PMML`.

You can specify a PMML model with a **USING** clause. You can choose one of the following parameters:

**By Class Name**

You can use the `"class_name"` parameter to specify the class name of a PMML model. For example:

```sql
USING {"class_name" : "IntegratedML.pmml.PMMLModel"}
```

**By Directory Path**

You can use the `"file_name"` parameter to specify the directory path to a PMML model. For example:

```sql
USING {"file_name" : "C:\temp\mydir\pmml_model.xml"}
```

<a id="GIML_Configuration_Providers_PMML_Examples"></a>

#### 3.2.3 Examples

The following examples highlight the multiple methods of passing a **USING** clause to specify a PMML model.

**Specifying a PMML Model in an ML Configuration**

The following series of statements creates a PMML configuration which specifies a PMML model for house prices by file name, and then imports the model with a **TRAIN MODEL** statement.

```sql
CREATE ML CONFIGURATION pmml_configuration PROVIDER PMML USING {"file_name" :
"C:\PMML\pmml_house_model.xml"}
SET ML CONFIGURATION pmml_configuration
CREATE MODEL HousePriceModel PREDICTING (Price) WITH (TotSqft numeric, num_beds integer, num_baths
numeric)
TRAIN MODEL HousePriceModel FROM HouseData
SELECT * FROM NewHouseData WHERE PREDICT(HousePriceModel) > 500000
```

**Specifying a PMML Model in the TRAIN MODEL Statement**

The following series of statements uses the provided `%PMML` configuration, and then specifies a PMML model by class name in the **TRAIN MODEL** statement.

```sql
SET ML CONFIGURATION %PMML
CREATE MODEL HousePriceModel PREDICTING (Price) WITH (TotSqft numeric, num_beds integer, num_baths
numeric)
TRAIN MODEL HousePriceModel FROM HouseData USING {"class_name" : "IntegratedML.pmml.PMMLHouseModel"}
SELECT * FROM NewHouseData WHERE PREDICT(HousePriceModel) > 500000
```

<a id="GIML_Configuration_Providers_PMML_Parameters"></a>

#### 3.2.4 Additional Parameters

If your PMML file contains multiple models, IntegratedML uses the first model in the file by default. To point to a different model within the file, use the `model_name` parameter in your **USING** clause:

```sql
TRAIN MODEL my_pmml_model FROM data USING {"class_name" : my_pmml_file, "model_name" : "model_2_name"}
```

<a id="GIML_Configuration"></a>

## 4 ML Configurations

An ML configuration is a collection of settings that IntegratedML uses to train a model. Primarily, a configuration specifies a machine learning provider that will perform training. Depending on the provider, the configuration may also specify requisite information for connection such as a URL and/or an API token.

You can use IntegratedML without any adjustment to your ML configuration necessary, as `%AutoML` is set as the system-default ML configuration upon installation.

<a id="GIML_Configuration_Create"></a>

### 4.1 Creating ML Configurations

While you can use the system-default ML configuration upon installation, you can also create new ML configurations for model training.

<a id="GIML_Configuration_Create_SMP"></a>

#### 4.1.1 Creating ML Configurations using the System Management Portal

To create an ML configuration:

1. Log in to the Management Portal.
2. Go to **System Administration** > **Configuration** > **Machine Learning Configurations**.
3. Select **Create New Configuration** and enter the following values for fields:
  - **Name** — The name of your ML configuration.
  - **Provider** — The machine learning provider your ML configuration connects to.
  - **Description** — Optional. A text description for your ML configuration.
  - **Using Clause** — Optional. A default **USING** clause for your ML configuration. See [Adding Training Parameters (the USING clause)](#GIML_Basics_Train_Parameter) for further discussion.
  - **Owner** — The owner of this ML configuration.
4. Select **Save** to save this new ML configuration.

To set this new ML configuration as the system-default, see [Setting the System Default ML Configuration](#GIML_Configuration_Set).

<a id="GIML_Configuration_Create_SQL"></a>

#### 4.1.2 Creating ML Configurations using SQL

You can create a new configuration using the [**CREATE ML CONFIGURATION**](RSQL.md#RSQL_createmlconfig) command.

**Syntax**

The **CREATE ML CONFIGURATION** statement has the following syntax:

```sql
CREATE ML CONFIGURATION ml-configuration-name PROVIDER provider-name [ %DESCRIPTION description-string
 ] [ USING json-object-string ] provider-connection-settings
```

**Examples**

The following examples highlight use of different clauses for your **CREATE ML CONFIGURATION** statements:

**Simplest Syntax**

The following command creates an ML Configuration, `AutoMLConfig`, that uses the AutoML provider. No provider connection settings are needed when connecting to AutoML:

```sql
CREATE ML CONFIGURATION AutoMLConfig PROVIDER AutoML
```

**Selecting Training Parameters with USING**

The following command creates an ML Configuration, `AutoMLConfig`, that uses the AutoML provider and specifies a default **USING** clause:

```sql
CREATE ML CONFIGURATION AutoMLConfig PROVIDER AutoML USING {"verbosity": 1}
```

**See More**

To set this new ML configuration as the system-default, see [Setting the System Default ML Configuration](#GIML_Configuration_Set).

For complete information about the **CREATE ML CONFIGURATION** command, see the [InterSystems SQL Reference](RSQL.md#RSQL_createmlconfig).

<a id="GIML_Configuration_Set"></a>

### 4.2 Setting the ML Configuration

IntegratedML provides the `%AutoML` configuration for immediate use.

Upon installation, `%AutoML` is set as the system-default ML configuration. You can use IntegratedML without any adjustment to your configuration necessary. If you would like to specify a different ML configuration to use for your **TRAIN MODEL** statements, you can do so in one of the following methods:

- [SQL](#GIML_Configuration_Set_SQL) — you can set the ML configuration for your given process
- [System Management Portal](#GIML_Configuration_Set_SMP) — you can adjust the system-default ML configuration

You can see which ML configuration was used for your training run(s) by querying the [INFORMATION_SCHEMA.ML_TRAINING_RUNS](#GIML_Using_Maintain_View_TrainingRuns) view.

<a id="GIML_Configuration_Set_SQL"></a>

#### 4.2.1 Setting ML Configuration for the Given Process using SQL

You can use the [**SET ML CONFIGURATION**](RSQL.md#RSQL_setmlconfig) statement to specify the ML configuration for your given process.

**Syntax**

The **SET ML CONFIGURATION** statement has the following syntax:

```sql
SET ML CONFIGURATION ml-configuration-name
```

**See More**

See the [InterSystems SQL Reference](RSQL.md#RSQL_setmlconfig) for more information about the **SET ML CONFIGURATION** statement.

<a id="GIML_Configuration_Set_SMP"></a>

#### 4.2.2 Setting the System Default ML Configuration using the System Management Portal

You can set the system-default ML configuration in the **Machine Learning Configurations** page in the System Management Portal.

To set the system-default ML configuration:

1. Log in to the Management Portal
2. Go to **System Administration** > **Configuration** > **Machine Learning Configurations**
3. Next to **System Default ML Configuration**, select the ML configuration of your choice.

> [!NOTE]
> Setting the system-default ML configuration in this manner does not go into effect until you have started a new process.

<a id="GIML_Configuration_Maintain"></a>

### 4.3 Maintaining ML Configurations

You can perform the following operations to maintain your ML configurations:

- [Altering ML Configurations](#GIML_Configuration_Alter)
- [Deleting ML Configurations](#GIML_Configuration_Drop)

You can see which ML configuration was used for your training run(s) by querying the [INFORMATION_SCHEMA.ML_TRAINING_RUNS](#GIML_Using_Maintain_View_TrainingRuns) view.

<a id="GIML_Configuration_Alter"></a>

#### 4.3.1 Altering ML Configurations

You can modify the properties of existing ML configurations.

**4.3.1.1 Altering ML Configurations using the System Management Portal**

To alter an ML configuration:

1. Log in to the Management Portal
2. Go to **System Administration** > **Configuration** > **Machine Learning Configurations**
3. Select the name of a listed ML configuration and adjust the values of your choice.
4. Select **Save** to save this altered ML configuration.

**4.3.1.2 Altering ML Configurations using SQL**

You can alter a configuration using the [**ALTER ML CONFIGURATION**](RSQL.md#RSQL_altermlconfig) statement.

**Syntax**

The **ALTER ML CONFIGURATION** statement has the following syntax:

```sql
ALTER ML CONFIGURATION ml-configuration-name alter-options
```

Where `alter-options` is one, or more, of the following:

- `PROVIDER provider-name`
- `%DESCRIPTION description-string`
- `USING json-object-string`
- `provider-connection-settings`

**See More**

For complete information about the **ALTER ML CONFIGURATION** command, see the [InterSystems SQL Reference](RSQL.md#RSQL_altermlconfig).

<a id="GIML_Configuration_Drop"></a>

#### 4.3.2 Deleting ML Configurations

You can delete ML configurations.

**4.3.2.1 Deleting ML Configurations using the System Management Portal**

To delete an ML configuration:

1. Log in to the Management Portal
2. Go to **System Administration** > **Configuration** > **Machine Learning Configurations**
3. Find the row of the ML configuration you want to delete and select **Delete**.

**4.3.2.2 Deleting ML Configurations using SQL**

You can delete a configuration using the [**DROP ML CONFIGURATION**](RSQL.md#RSQL_dropmlconfig) statement.

**Syntax**

The **DROP ML CONFIGURATION** statement has the following syntax:

```sql
DROP ML CONFIGURATION ml-configuration-name
```

**See More**

For complete information about the **DROP ML CONFIGURATION** command, see the [InterSystems SQL Reference](RSQL.md#RSQL_dropmlconfig).

<a id="GIML_Custom"></a>

## 5 Custom Models

If you are using the AutoML provider, you can define and use custom classification and regression models. If you understand your data well and want to experiment with your own model definitions, you can manually define an additional set of models that AutoML can select when performing operations. These models must be defined in Python.

Once you have defined a model and stored it in the appropriate directory, you can refer to the model by its name in [CREATE MODEL](RSQL.md#RSQL_createmodel) and [TRAIN MODEL](RSQL.md#RSQL_trainmodel) statements, where they are executed via [Embedded Python](GEPYTHON.md#GEPYTHON_prereqs). Before running these commands with a custom model, be sure that your instance is configured to use an [appropriate version of Python](GEPYTHON.md#GEPYTHON_prereqs_version). Any modules that you use when building your model should be installed in the `mgr/python` directory within your instance.

<a id="GIML_Custom_Define"></a>

### 5.1 Model Creation

Create a Python file and implement a class called `IRISModel`. This class has a number of properties you can use to configure the behavior of the model, as described below. See [Example Models](#GIML_Custom_Example) for fully coded Python examples.

**Required Properties**

- **name**: The name of the model as AutoML will identify it. No two models in the models directory can have the same name.
- **model**: The model used in the training process. It must implement the requirements of the [`sklearn.base.BaseEstimator`](https://scikit-learn.org/stable/developers/develop.html#estimators) class. For example, [`sklearn.linear_model.LogisticRegression`](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html) and [`sklearn.ensemble.RandomForestClassifier`](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html) are valid models.

  You must define `self.classes` within the `fit()` method that you implement yourself, which is a requirement of the sklearn classes to build the model. For example, you may set this value as follows (where `y` represents the target values for your training set in sequence):

  ```
  self.classes = np.unique(y)
  ```

  See [Example Models](#GIML_Custom_Example) for further custom implementations of the requirements.

**Optional Properties**

- **time_complexity_fn**: The name of a function written in Python that accepts one parameter, `n` (the population size), and returns the time complexity of your model’s performance in terms of `n`. When AutoML compares models against each other to select the one that is optimized for both time and accuracy, it uses this function to determine the time complexity component of the comparison. If omitted, the default returns `n * log(n)`.

  To calculate this for your model, take stock of the operations your model performs and how many operations it performs on an element of the population. For example, if it performs a uniform number of operations (not determined by the size of the population) on every element in the population, the time complexity will be `n`, because each element of the population is processed one time. However, if you perform `n` operations per every element of the population, the time complexity is `n2`, because you access each of the `n` elements of the population `n` times.

- **fit_kwargs**: Any additional arguments in `model.fit()`, not including the `X` and `y` arguments required by sklearn (`X` typically represents the training input samples and `y` typically represents the target values). These arguments should be passed as a dictionary with string-valued keys. For example, if the defined model is `sklearn.linear_model.LogisticRegression` and its fit method has signature `fit(X,y,sample_weight)`, the **fit_kwargs** that could be passed are `{"sample_weight": <values>}`.
- **fit_params**: The `fit_params` as expected by [`sklearn.mode_selection.cross_validate`](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_validate.html#sklearn.model_selection.cross_validate).
- **fix_matrix_type**: A method that converts input data from one type to another, if such a conversion is required. If this field is left unspecified, a default method is assigned which returns the unconverted data.
- **problem_type**: A string, either `'Regression'` or `'Classification'`.
- **package**: The Python package to which this estimator belongs.
- **model_type**: The type of model used from within the package.

Once you have defined your model in a Python file, you must store this file in the appropriate directory. Store classification models in the `<installation-directory>/Mgr/python/AutoML/Classifiers` directory and store regression models in the `<installation-directory>/Mgr/python/AutoML/Regressors` directory.

<a id="MB_720"></a>

#### 5.1.1 Other Considerations

If you are defining a model from scratch without using any pre-existing library, you must define

<a id="GIML_Custom_Example"></a>

### 5.2 Example Models

The following examples demonstrate full Python files that define custom models.

**Basic TensorFlow Model**

```python
 import numpy as np
 import scipy.sparse as sp
 import tensorflow as tf
 from sklearn.base import BaseEstimator, ClassifierMixin
 class IRISModel:
```

```python
 def __init__(self, **kwargs):
```

```
 self.model = TFModelFromScratch(
```

```
 hidden_units=kwargs.get("hidden_units", 32),
 epochs=kwargs.get("epochs",10),
```

```
 activation=kwargs.get("activation","relu")
```

```
 )
```

```
 self.name = "own_basic_tf_model"
```

```
 self.model_type = "Tensor Flow Model"
```

```python
 class TFModelFromScratch(ClassifierMixin,BaseEstimator):
```

```python
 def __init__(self, input_dim=None, hidden_units=32, activation="relu", epochs=10, batch_size=32,
learning_rate=0.001):
```

```
 self.input_dim = input_dim
```

```
 self.hidden_units = hidden_units
```

```
 self.activation = activation
```

```
 self.epochs = epochs
```

```
 self.batch_size = batch_size
```

```
 self.learning_rate = learning_rate
```

```
 self.classes_ = None
```

```
 self.model = None
```

```
 if input_dim is not None:
```

```python
 self._build_model()
 def _build_model(self):
```

```
 """Builds a simple feedforward neural network model using TensorFlow."""
```

```
  self.model = tf.keras.Sequential([
```

```
 tf.keras.layers.Dense(self.hidden_units, activation=self.activation, input_shape=(self.input_dim,)),
```

```
 tf.keras.layers.Dense(len(self.classes_) if self.classes_ is not None else 2, activation="softmax")
```

```
  ])
```

```
  self.model.compile(
```

```
 optimizer=tf.keras.optimizers.Adam(learning_rate=self.learning_rate),
```

```
 loss="sparse_categorical_crossentropy",
```

```
  metrics=["accuracy"]
```

```
  )
```

```python
 def _ensure_dense(self, X):
```

```
 """Converts sparse input to dense if necessary."""
```

```
 if sp.issparse(X):
# Check if input is sparse
 return X.toarray()
```

```
  return np.array(X)
# Ensure it's a NumPy array
```

```python
  def fit(self, X, y):
```

```
 """Trains the neural network on the given data."""
```

```
 X, y = self._ensure_dense(X), np.array(y)
```

```
 # Store class labels and map them to sequential indices
```

```
  self.classes_, y = np.unique(y, return_inverse=True)
```

```
 if self.model is None or self.model.output_shape[-1] != len(self.classes_):
```

```
 self.input_dim = X.shape[1]
```

```
 self._build_model()
```

```
 self.model.fit(X, y, epochs=self.epochs, batch_size=self.batch_size, verbose=0)
```

```
 return self
```

```python
 def predict_proba(self, X):
```

```
 """Predicts class probabilities for given input samples."""
```

```
 X = self._ensure_dense(X)
```

```
 return self.model.predict(X, verbose=0)
```

```python
 def predict(self, X):
 """Predicts class labels for given input samples."""
```

```
 X = self._ensure_dense(X)
```

```
 probabilities = self.model.predict(X, verbose=0)
```

```
 return self.classes_[np.argmax(probabilities, axis=1)]
# Convert back to original labels
```

```python
 def get_params(self, deep=True):
```

```
 """Returns a dictionary of model parameters."""
```

```
 return {
```

```
 "input_dim": self.input_dim,
```

```
 "hidden_units": self.hidden_units,
```

```
 "activation": self.activation,
```

```
 "epochs": self.epochs,
```

```
 "batch_size": self.batch_size,
```

```
 "learning_rate": self.learning_rate
```

```python
  }
 def set_params(self, **params):
```

```
 """Sets model parameters and rebuilds the model if necessary."""
```

```
 for key, value in params.items():
```

```
 setattr(self, key, value)
```

```
 if "input_dim" in params:
```

```
 self._build_model()
```

```
 return self
```

**Basic Logistic Regression Model**

```python
 import numpy as np
 import scipy.sparse
 from sklearn.base import BaseEstimator, ClassifierMixin
 class IRISModel:
```

```python
 def __init__(self, **kwargs):
```

```
 self.model = LogisticRegressionScratch(
```

```
 learning_rate=kwargs.get("learning_rate", 0.01),
```

```
 n_iterations=kwargs.get("n_iterations",1000),
```

```
 fit_intercept=kwargs.get("fit_intercept",True)
```

```
 )
```

```python
 self.name = "own_logistic_regression"
  self.model_type = "Logistic Rregression Model"
 class LogisticRegressionScratch(ClassifierMixin,BaseEstimator):
```

```python
 def __init__(self, learning_rate=0.01, n_iterations=1000, fit_intercept=True):
```

```
 """
```

```
 Initialize Logistic Regression model.
```

```
 :param learning_rate: The step size for updating weights (default: 0.01)
```

```
 :param n_iterations: Number of gradient descent iterations (default: 1000)
```

```
 :param fit_intercept: Whether to add an intercept term (default: True)
```

```
  """
```

```
  self.learning_rate = learning_rate
```

```
 self.n_iterations = n_iterations
```

```
 self.fit_intercept = fit_intercept
```

```
 self.weights = None
```

```
 self.bias = None,
```

```
 self.class_labels = None
# To store the original class labels
```

```python
 def _sigmoid(self, z):
```

```
 """Compute the sigmoid function, handling sparse matrices properly."""
```

```
 if scipy.sparse.issparse(z):
  # Use sparse matrix element-wise operations
```

```
 return 1 / (1 + np.exp(-z.todense()))
# Convert to dense here
```

```
  else:
```

```
 return 1 / (1 + np.exp(-z))
```

```python
 def _softmax(self, z):
```

```
 """Softmax activation function for multiclass classification."""
```

```
 if hasattr(z, "toarray"):
# Check if the input is a sparse matrix
```

```
 z = z.toarray()
# Convert sparse matrix to dense array
```

```
 exp_z = np.exp(z - np.max(z, axis=1, keepdims=True))
# For numerical stability
```

```
 return exp_z / np.sum(exp_z, axis=1, keepdims=True)
```

```python
 def fit(self, X, y):
```

```
 """
```

```
 Train the logistic regression model using gradient descent.
```

```
 :param X: Training features (numpy array of shape (n_samples, n_features))
```

```
 :param y: Target labels (numpy array of shape (n_samples,))
 """
```

```
 if hasattr(X, "toarray"):
# Convert X to dense array if it's sparse
```

```
 X = X.toarray()
```

```
 self.classes_ = np.unique(y)
```

```
 self.class_labels = np.unique(y)
```

```
 num_samples, num_features = X.shape
```

```
 num_classes = len(np.unique(y))
```

```
 # One-hot encode the labels for multiclass
```

```
 label_map = {label: idx for idx, label in enumerate(np.unique(y))}
```

```
 y = np.array([label_map[label] for label in y])
```

```
 # Proceed with the one-hot encoding
```

```
 y_one_hot = np.zeros((len(y), len(np.unique(y))))
```

```
 for i in range(len(y)):
```

```
 y_one_hot[i, y[i]] = 1
```

```
 # Initialize weights and bias
 self.weights = np.zeros((num_features, num_classes))
```

```
 self.bias = np.zeros((1, num_classes))
```

```
 # Gradient descent loop
```

```
 for i in range(self.n_iterations):
```

```
 # Linear model
```

```
 linear_model = np.dot(X, self.weights) + self.bias
```

```
 y_predicted = self._softmax(linear_model)
```

```
 # Compute gradients
```

```
 dw = (1 / num_samples) * np.dot(X.T, (y_predicted - y_one_hot))
```

```
 db = (1 / num_samples) * np.sum(y_predicted - y_one_hot, axis=0, keepdims=True)
```

```
 # Update weights and bias
```

```
 self.weights -= self.learning_rate * dw
```

```
 self.bias -= self.learning_rate * db
 return self
```

```python
 def predict_proba(self, X):
```

```
 """
```

```
 Compute probability estimates for each class.
```

```
 :param X: Data for prediction (numpy array of shape (n_samples, n_features))
```

```
 :return: Probabilities for class 1 (numpy array of shape (n_samples,))
```

```
 """
```

```
  if hasattr(X, "toarray"):
```

```
 X = X.toarray()
```

```
 # Linear model
```

```
 linear_model = np.dot(X, self.weights) + self.bias
```

```
 return self._softmax(linear_model)
```

```python
 def predict(self, X):
```

```
 """
```

```
 :param X: Data for prediction (numpy array of shape (n_samples, n_features))
```

```
  :return: Predicted class labels (numpy array of shape (n_samples,))
  """
```

```
 if hasattr(X, "toarray"):
```

```
 X = X.toarray()
```

```
 # Linear model
```

```
 linear_model = np.dot(X, self.weights) + self.bias
```

```
 y_predicted_proba = self._sigmoid(linear_model)
```

```
 # Get the index of the class with the highest probability for each sample
```

```
 y_predicted_class = np.argmax(y_predicted_proba, axis=1)
```

```
 # Map the integer predictions back to the original labels
```

```
 y_predicted_labels = self.class_labels[y_predicted_class]
```

```
 return y_predicted_labels
```

```python
 def get_params(self,deep=True):
```

```
 """Get parameters of the logistic regression model."""
```

```
 return {'learning_rate': self.learning_rate, 'n_iterations': self.n_iterations,
```

```
 'fit_intercept': self.fit_intercept}
```

```python
 def set_params(self, **params):
 """Set parameters for the logistic regression model."""
```

```
 for param, value in params.items():
```

```
 setattr(self, param, value)
```

```
 return self
```

**Wrapped KNN Model**

```python
 import numpy as np
 from sklearn.neighbors import KNeighborsClassifier
 from sklearn.base import BaseEstimator, ClassifierMixin
 class IRISModel:
```

```python
 def __init__(self, **kwargs):
```

```
 n_neighbors=kwargs.get('n_neighbors',5)
```

```
 leaf_size=kwargs.get('leaf_size',30)
```

```
 state_variables = {'n_neighbors':n_neighbors, 'weights':'uniform', 'algorithm':'auto',
'leaf_size':leaf_size, 'p':2, 'metric':'minkowski', 'n_jobs':-1}
```

```
 self.model = KNNWrapper(**state_variables)
```

```
 self.name = "wrapped_KNN_model"
```

```python
 self.model_type = "KNN Model"
 class KNNWrapper(ClassifierMixin,BaseEstimator):
```

```python
 def __init__(self, **kwargs):
```

```
 # Initialize the underlying KNeighborsClassifier
```

```
 self.knn = KNeighborsClassifier(**kwargs)
```

```python
 def fit(self, X, y):
 """
```

```
 Fit the KNN model to the training data.
```

```
 :param X: ndarray or DataFrame of shape (n_samples, n_features)
```

```
 :param y: ndarray or Series of shape (n_samples,)
```

```
 """
```

```
 self.classes_ = np.unique(y)
```

```
 self.knn.fit(X, y)
```

```python
 def predict(self, X):
```

```
 """
```

```
 Predict class labels for samples in X.
```

```
 :param X: ndarray or DataFrame of shape (n_samples, n_features)
```

```
 :return: predictions: ndarray of shape (n_samples,)
```

```
 """
```

```
 return self.knn.predict(X)
```

```python
 def predict_proba(self, X):
```

```
 """
```

```
 Predict class probabilities for samples in X.
 :param X: ndarray or DataFrame of shape (n_samples, n_features)
```

```
 :return: probabilities: ndarray of shape (n_samples, n_classes)
```

```
 """
```

```
 return self.knn.predict_proba(X)
```

```python
 def get_params(self, deep=True):
```

```
 """
```

```
 Get the parameters of the model.
```

```
 :param deep: If True, will return the parameters of the model and its underlying estimator.
       :return: dictionary of model parameters
```

```
 """
```

```
 return self.knn.get_params(deep)
```

```python
 def set_params(self, **params):
```

```
 """
```

```objectscript
 Set the parameters of the model.
       :param params: dictionary of parameters to set
       :return: the model instance with updated parameters
```

```
 """
```

```
 self.knn.set_params(**params)
```

```
 return self
```

<a id="GIML_Maintain"></a>

## 6 Model Maintenance

Model maintenance consists of viewing, altering, and deleting models.

<a id="GIML_Using_Maintain_View"></a>

### 6.1 Viewing Models

When IntegratedML performs training or validation, this process is known as a “training run” or a “validation run.”

IntegratedML provides the following views, within the INFORMATION_SCHEMA class, that can be used to query information about models, trained models, training runs, and validation runs:

- [ML_MODELS](#GIML_Using_Maintain_View_Models)
- [ML_TRAINED_MODELS](#GIML_Using_Maintain_View_TrainedModels)
- [ML_TRAINING_RUNS](#GIML_Using_Maintain_View_TrainingRuns)
- [ML_VALIDATION_RUNS](#GIML_Using_Maintain_View_ValidationRuns)
- [ML_VALIDATION_METRICS](#GIML_Using_Maintain_View_ValidationMetrics)

<a id="GIML_Using_Maintain_View_Models"></a>

#### 6.1.1 ML_MODELS

This view returns one row for each model definition.

INFORMATION_SCHEMA.ML_MODELS contains the following columns:

| Column Name | Description |
| --- | --- |
| CREATE TIME STAMP<br>_ _ | Time when the model definition was created (UTC) |
| DEFAULT SETTINGS<br>_ | Default settings the model definition’s provider uses |
| DEFAULT TRAINED MODEL NAME<br>_ _ _ | Default trained model name, if one has been trained |
| DEFAULT TRAINING QUERY<br>_ _ | The FROM clause from the CREATE MODEL statement, if one was<br>used |
| DESCRIPTION | Description of model definition |
| MODEL NAME<br>_ | Name of the model definition |
| PREDICTING COLUMN NAME<br>_ _ | Name of the label column |
| PREDICTING COLUMN TYPE<br>_ _ | Type of the label column |
| WITH COLUMNS<br>_ | Names of the feature columns |

**See More**

See [Creating Model Definitions](#GIML_Basics_Create) for information about model definitions.

<a id="GIML_Using_Maintain_View_TrainedModels"></a>

#### 6.1.2 ML_TRAINED_MODELS

This view returns one row for each [trained model](#GIML_Basics_Train).

INFORMATION_SCHEMA.ML_TRAINED_MODELS contains the following columns:

| Column Name | Description |
| --- | --- |
| MODEL INFO<br>_ | Model information |
| MODEL NAME<br>_ | Name of the model definition |
| MODEL TYPE<br>_ | The model type (classification, regression, or time series) |
| PROVIDER | Provider used for training |
| TRAINED MODEL NAME<br>_ _ | Name of the trained model |
| TRAINED TIMESTAMP<br>_ | Time when the trained model was created (UTC) |

**See More**

See [Training Models](#GIML_Basics_Train) for information about trained models.

See [Providers](#GIML_Configuration_Providers) for information about providers.

<a id="GIML_Using_Maintain_View_TrainingRuns"></a>

#### 6.1.3 ML_TRAINING_RUNS

This view returns one row for each training run.

INFORMATION_SCHEMA.ML_TRAINING_RUNS contains the following columns:

| Column Name | Description |
| --- | --- |
| COMPLETED TIMESTAMP<br>_ | Time when the training run completed (UTC) |
| LOG | Training log output from the provider |
| ML CONFIGURATION NAME<br>_ _ | Name of the ML configuration used for training |
| MODEL NAME<br>_ | Name of the model definition |
| PROVIDER | Name of the provider used for training |
| RUN STATUS<br>_ | Status of training run |
| SETTINGS | Any settings passed by a USING clause for the training run |
| START TIMESTAMP<br>_ | Time when the training run started (UTC) |
| STATUS CODE<br>_ | Training error (if encountered) |
| TRAINING DURATION<br>_ | Duration of training (in seconds) |
| TRAINING RUN NAME<br>_ _ | Name of the training run |
| TRAINING RUN QUERY<br>_ _ | Query used to source data from feature and label columns for training |

**See More**

See [Training Models](#GIML_Basics_Train) for information about training runs.

<a id="GIML_Using_Maintain_View_ValidationRuns"></a>

#### 6.1.4 ML_VALIDATION_RUNS

This view returns one row for each validation run.

INFORMATION_SCHEMA.ML_VALIDATION_RUNS contains the following columns:

| Column Name | Description |
| --- | --- |
| COMPLETED TIMESTAMP<br>_ | Time when the validation run completed (UTC) |
| LOG | Validation log output |
| MODEL NAME<br>_ | Name of the model definition |
| RUN STATUS<br>_ | Validation status |
| SETTINGS | Validation run settings |
| START TIMESTAMP<br>_ | Time when the validation run started (UTC) |
| STATUS CODE<br>_ | Validation error (if encountered) |
| TRAINED MODEL NAME<br>_ _ | Name of the trained model being validated |
| VALIDATION DURATION<br>_ | Validation duration (in seconds) |
| VALIDATION RUN NAME<br>_ _ | Name of the validation run |
| VALIDATION RUN QUERY<br>_ _ | Full query for dataset specified by FROM |

**See More**

See [Validating Models](#GIML_Basics_Validate) for information about validation runs.

<a id="GIML_Using_Maintain_View_ValidationMetrics"></a>

#### 6.1.5 ML_VALIDATION_METRICS

This view returns one row for each validation metric of each validation run.

INFORMATION_SCHEMA.ML_VALIDATION_METRICS contains the following columns:

| Column Name | Description |
| --- | --- |
| METRIC NAME<br>_ | Validation metric name |
| METRIC VALUE<br>_ | Validation metric value |
| MODEL NAME<br>_ | Model name |
| TARGET VALUE<br>_ | Target value for validation metric |
| TRAINED MODEL NAME<br>_ _ | Name of the trained model for this run |
| VALIDATION RUN NAME<br>_ _ | Name of the validation run |

**See More**

For information about the validation metrics that populate METRIC_NAME and METRIC_VALUE, see the [InterSystems SQL Reference.](RSQL.md#RSQL_validatemodel_Metrics)

<a id="GIML_Using_Maintain_Alter"></a>

### 6.2 Altering Models

You can modify a model by using the [**ALTER MODEL**](RSQL.md#RSQL_altermodel) statement.

**Syntax**

The **ALTER MODEL** statement has the following syntax:

```sql
ALTER MODEL model-name alter-action
```

Where `alter-action` can be one of the following:

- `PURGE ALL`
- `PURGE integer DAYS`
- `DEFAULT preferred-model-name`

**Examples**

This example uses the `PURGE` clause to delete all training run and validation run data associated with the model `WillLoanDefault`:

```sql
ALTER MODEL WillLoanDefault PURGE ALL
```

This example uses the `PURGE` clause to delete training run and validation run data associated with the model `WillLoanDefault` that is older than 7 days old:

```sql
ALTER MODEL WillLoanDefault PURGE 7 DAYS
```

**See More**

You can confirm that your alter statements succeeded by querying the views listed in [Viewing Models](#GIML_Using_Maintain_View).

For complete information about the **ALTER MODEL** command, see the [refernece](RSQL.md#RSQL_altermodel).

<a id="GIML_Using_Maintain_Drop"></a>

### 6.3 Deleting Models

You can delete a model by using the [**DROP MODEL**](RSQL.md#RSQL_createmodel) statement.

**Syntax**

The **DROP MODEL** statement has the following syntax:

```sql
DROP MODEL model-name
```

**DROP MODEL** deletes all training runs and validation runs for the associated model.

**See More**

You can confirm that your model has been deleted by querying the [INFORMATION_SCHEMA.ML_MODELS](#GIML_Using_Maintain_View_Models) view.

For complete information about the **DROP MODEL** command, see the [InterSystems SQL Reference](RSQL.md#RSQL_dropmodel).
