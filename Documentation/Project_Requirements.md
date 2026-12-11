# Banking \& Financial Risk Analytics

# Project Requirements Document

### 1\. Project Overview

The Banking \& Financial Risk Analytics project aims to develop an end-to-end data analytics solution to evaluate loan application performance, customer information, repayment behaviour, and financial risk.

The solution integrates Python, Microsoft Excel, Power BI, and GitHub to demonstrate a complete data analytics workflow, from synthetic data generation to business intelligence reporting.

### 2\. Business Problem Statement

Financial institutions manage large volumes of customer, loan, and repayment data. Analysing this information manually can make it difficult to identify repayment delays, monitor outstanding balances, evaluate loan performance, and recognise potential financial risks.

This project addresses these challenges by transforming raw banking data into structured information and interactive dashboards. The resulting analysis supports better visibility into loan distribution, repayment performance, and risk categories.

### 3\. Project Objectives

* Generate realistic synthetic banking datasets using Python.
* Organise customer, loan, repayment, and branch information into related datasets.
* Identify missing values, duplicate records, and invalid relationships.
* Perform data cleaning and transformation using Microsoft Excel.
* Calculate outstanding amounts and overdue days.
* Classify repayment records into risk categories.
* Develop interactive Power BI dashboards using data modelling and DAX.
* Present key performance indicators (KPIs) and business insights.
* Maintain project files and documentation using Git and GitHub.

### 4\. Scope of the Project

The project covers the following four major stages:

|Phase|Activities|
|-|-|
|Data Generation|Generate synthetic banking data using Python.|
|Data Preparation|Clean, validate, transform, and summarise data using Excel.|
|Data Visualisation|Build interactive dashboards and calculate KPIs using Power BI.|
|Version Control|Maintain source files, documentation, commits, branches, and pull requests using GitHub.|

### 5\. Dataset Requirements

The project uses four interconnected datasets.

#### 5.1 Customer\_Details

Stores customer-level information.

Key fields:

* Customer\_ID
* Customer\_Name
* City
* Signup\_Date
* Branch\_ID

Purpose: To analyse customer distribution and establish relationships between customers and their loan applications.

#### 5.2 Loan\_Applications

Stores loan application and approval information.

Key fields:

* Loan\_ID
* Customer\_ID
* Loan\_Type
* Loan\_Amount
* Loan\_Status
* Branch\_ID

Purpose: To analyse loan volumes, loan amounts, approval status, and branch-wise loan distribution.

#### 5.3 Repayment\_History

Stores loan repayment information.

Key fields:

* Repayment\_ID
* Loan\_ID
* Due\_Date
* Payment\_Date
* Amount\_Due
* Amount\_Paid

Derived fields:

* Outstanding\_Amount
* Overdue\_Days
* Calculated\_Payment\_Status
* Risk\_Category

Purpose: To evaluate repayment performance, identify overdue records, and monitor outstanding balances.

#### 5.4 Branch\_Details

Stores bank branch information.

Key fields:

* Branch\_ID
* Branch\_Name
* Location

Purpose: To support branch-level analysis and connect branch information with customer and loan records.

### 5.5 AI-Assisted Dataset Design



\*\*AI Prompt Used:\*\*



"Generate realistic synthetic banking datasets for a fictional bank. Create four interconnected datasets: Customer\_Details (500 records), Loan\_Applications (700 records), Repayment\_History (3000 records), and Branch\_Details (20 records). Include customer profiles, loan information, repayment details, and branch information. Use unique identifiers and consistent relationships between datasets. Introduce controlled data-quality issues such as missing values, duplicate records, inconsistent date formats, inconsistent status labels, and unusual numeric values. Do not use real personal or financial information."



\*\*Data Dictionary\*\*



| Dataset | Field | Description |

|---|---|---|

| Customer\_Details | Customer\_ID | Unique customer identifier |

| Customer\_Details | Customer\_Name | Synthetic customer name |

| Customer\_Details | City | Customer city |

| Customer\_Details | Branch\_ID | Linked branch identifier |

| Loan\_Applications | Loan\_ID | Unique loan identifier |

| Loan\_Applications | Customer\_ID | Linked customer identifier |

| Loan\_Applications | Loan\_Type | Personal, Home, or Vehicle |

| Loan\_Applications | Loan\_Amount | Loan amount |

| Repayment\_History | Repayment\_ID | Unique repayment identifier |

| Repayment\_History | Loan\_ID | Linked loan identifier |

| Repayment\_History | Due\_Date | Scheduled repayment date |

| Repayment\_History | Payment\_Date | Actual payment date |

| Repayment\_History | Amount\_Due | Scheduled amount |

| Repayment\_History | Amount\_Paid | Amount received |

| Branch\_Details | Branch\_ID | Unique branch identifier |

| Branch\_Details | Branch\_Name | Fictional branch name |

| Branch\_Details | Location | Branch location |



All records are synthetic and created for educational and analytical purposes. No real customer information is used.

### 6\. Data Transformation Requirements

The following transformations are required:

1. Identify and review missing values.
2. Check duplicate primary identifiers.
3. Validate relationships between customers, loans, repayments, and branches.
4. Calculate outstanding amounts using the amount due and amount paid.
5. Calculate overdue days using due dates and payment dates.
6. Derive payment status based on repayment information.
7. Assign risk categories based on overdue days.

#### Risk Categorisation Rules

|Overdue Days|Risk Category|
|-|-|
|0 Days|Low Risk|
|1–30 Days|Medium Risk|
|31–60 Days|High Risk|
|Above 60 Days|Critical Risk|

These categories are simplified analytical indicators for this project and are not official credit-risk classifications.

### 7\. Power BI Dashboard Requirements

The Power BI report must contain three interactive pages.

**Page 1: Loan Overview**

KPIs:

* Total Loans
* Approved Loans
* Pending Loans
* Rejected Loans
* Total Loan Amount

Required analysis:

* Loan Status Distribution
* Loan Count by Loan Type
* Branch-wise Loan Distribution
* Loan Amount by Loan Type

**Page 2: Repayment Analysis**

KPIs:

* Total Amount Due
* Total Amount Paid
* Total Outstanding Amount
* Overdue Repayments
* Critical Risk Repayments

Required analysis:

* Repayment Status Distribution
* Repayment Risk Distribution
* Outstanding Amount by Risk Category

**Page 3: Risk Analysis**

KPIs:

* Low Risk Repayments
* Medium Risk Repayments
* High Risk Repayments
* Critical Risk Repayments
* Overdue Repayments

Required analysis:

* Risk Category Distribution
* Average Overdue Days by Risk Category
* Outstanding Amount by Risk Category

### 8\. Technology Requirements

|Technology|Application|
|-|-|
|Python|Synthetic data generation|
|Microsoft Excel|Data cleaning, validation, formulas, and PivotTables|
|Microsoft Power BI|Data modelling and interactive reporting|
|DAX|KPI and analytical measure calculations|
|Git|Version control|
|GitHub|Project hosting and collaboration|

### 9\. GitHub and Documentation Requirements

The project repository must:

* Follow a structured folder organisation.
* Include Python source code and Excel workbooks.
* Include the Power BI dashboard and exported PDF report.
* Include project requirements and business insights documentation.
* Include a professional README.md.
* Maintain meaningful commit history.
* Demonstrate a separate documentation branch.
* Include a pull request merged into the main branch.
* Exclude passwords, API keys, and other confidential information.

### 10\. Expected Deliverables

1. Python data-generation program.
2. Raw banking dataset.
3. Cleaned and transformed Excel workbook.
4. Data cleaning log.
5. Power BI dashboard with three report pages.
6. Exported Power BI PDF report.
7. Project requirements documentation.
8. Business insights documentation.
9. GitHub repository with version-control evidence.

### 11\. Expected Outcome

The completed solution should provide a structured and reproducible analytics workflow that enables users to explore loan performance, repayment behaviour, outstanding amounts, and repayment risk through interactive reports.

The project demonstrates practical skills in data generation, data preparation, analytical modelling, business intelligence, documentation, and version control.

