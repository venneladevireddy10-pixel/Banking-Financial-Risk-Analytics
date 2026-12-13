# Banking & Financial Risk Analytics

An end-to-end Banking Data Analytics and AI-powered Financial Risk Intelligence project built using Python, Excel, Power BI, Streamlit and Ollama.

---

## 1. Project Overview

The Banking & Financial Risk Analytics project is an end-to-end financial analytics solution designed to analyse banking customers, loan applications, repayment history, financial performance and repayment risk.

The project consists of two major parts:

**Part 1 – Banking Data Analytics**

- Synthetic banking data generation using Python.
- Data cleaning and transformation using Excel.
- Financial calculations and PivotTables.
- Interactive Power BI dashboards.
- Banking performance and repayment risk analysis.

**Part 2 – FINSIGHT 360 AI Financial Analytics**

- Excel workbook upload and validation.
- Financial KPI calculations using Python and Pandas.
- AI-assisted financial question answering.
- Evidence-based insights and recommendations.
- Anomaly detection and explanations.
- What-if scenario analysis.
- Period comparison.
- Word and PDF management report generation.

The project uses synthetic banking data for educational and analytical purposes.

## 2. Business Problem

Banks need to monitor customer information, loan applications, repayment performance and outstanding amounts to understand their financial position and identify repayment risks.

The main business problems addressed are:

- Tracking approved, pending and rejected loans.
- Monitoring loan portfolio performance.
- Identifying outstanding and overdue repayments.
- Analysing repayment risk categories.
- Comparing loan distribution across branches and loan types.
- Identifying unusual financial data patterns.
- Supporting management decisions through financial insights and reports.

## 3. Project Objectives

- Generate synthetic banking datasets.
- Clean and validate banking data using Excel.
- Calculate outstanding amounts and overdue days.
- Categorise repayment records based on overdue days.
- Build interactive Power BI dashboards.
- Develop an AI-assisted financial analytics application.
- Calculate financial KPIs using Python.
- Generate evidence-based financial insights.
- Detect configured financial data anomalies.
- Perform hypothetical what-if analysis.
- Compare financial results across workbooks.
- Generate Word and PDF management reports.
- Maintain project documentation using GitHub.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Synthetic data generation and financial calculations |
| Pandas | Data processing and analysis |
| Excel | Data cleaning, formulas and PivotTables |
| Power BI | Interactive dashboards |
| DAX | KPI calculations |
| Streamlit | AI financial analytics application |
| Ollama | Local language model integration |
| Qwen 2.5:3B | Local language model |
| Plotly | Interactive visualisations |
| python-docx | Word report generation |
| ReportLab | PDF report generation |
| Git | Version control |
| GitHub | Repository hosting and documentation |

## 5. Dataset Description

The Excel workbook contains four main sheets.

### Customer_Details

Contains customer information such as Customer ID, Branch ID, Age, Employment Type, Monthly Income and City.

### Loan_Applications

Contains loan information such as Loan ID, Customer ID, Loan Type, Loan Amount, Interest Rate, Loan Tenure, EMI Amount, Application Date, Loan Status, Branch ID and Loan Category.

### Repayment_History

Contains repayment information such as Repayment ID, Loan ID, Due Date, Payment Date, Amount Due and Amount Paid.

Calculated columns include:

- Outstanding Amount
- Overdue Days
- Calculated Payment Status
- Risk Category

### Branch_Details

Contains branch information such as Branch ID, Branch Name, City and Region.

## 6. Python Data Generation

The Python program generates synthetic banking data and exports it into an Excel workbook.

To run the program:

1. Install Python.
2. Open the project folder in VS Code or a terminal.
3. Navigate to the Python folder.
4. Install the required dependencies based on the program imports.
5. Execute:

```bash
python generate_banking_data.py
```

The generated workbook is used for Excel cleaning, analysis and dashboard development.

## 7. Excel Cleaning and Transformation

The following operations were performed:

- Checked missing values and duplicate IDs.
- Validated customer, loan and branch relationships.
- Calculated Outstanding Amount.
- Calculated Overdue Days.
- Derived Calculated Payment Status.
- Created Risk Categories using overdue days.
- Created summary tables and PivotTables.
- Created charts for loan and repayment analysis.

### Risk Categorisation

| Overdue Days | Risk Category |
|---|---|
| 0 | Low Risk |
| 1–30 | Medium Risk |
| 31–60 | High Risk |
| Above 60 | Critical Risk |

These are simplified project-level risk indicators, not official credit-risk classifications.

## 8. Part 1 – Power BI Dashboard

The Power BI dashboard contains three major analytical pages.

### Page 1 – Loan Overview

**KPIs:**

- Total Loans
- Approved Loans
- Pending Loans
- Rejected Loans
- Total Loan Amount

**Visualisations:**

- Loan status distribution.
- Loan count by loan type.
- Branch-wise loan distribution.
- Loan amount by loan type.

### Page 2 – Repayment Analysis

**KPIs:**

- Total Amount Due
- Total Amount Paid
- Total Outstanding Amount
- Overdue Repayments
- Critical Risk Repayments

**Visualisations:**

- Repayment status distribution.
- Repayment risk distribution.
- Outstanding amount by risk category.

### Page 3 – Risk Analysis

**KPIs:**

- Low Risk Repayments
- Medium Risk Repayments
- High Risk Repayments
- Critical Risk Repayments
- Overdue Repayments

**Visualisations:**

- Risk category distribution.
- Average overdue days by risk category.
- Outstanding amount by risk category.

### Part 1 Dashboard Screenshots

**1. Loan Overview**

![Loan Overview](Documentation/Loan_Overview.png)

**2. Repayment Analysis**

![Repayment Analysis](Documentation/Repayment_Analysis.png)

**3. Risk Analysis**

![Risk Analysis](Documentation/Risk_Analysis.png)

## 9. Key Business Insights

Based on the synthetic banking dataset:

- Total loan applications: 700.
- Approved loans: 491.
- Pending loans: 144.
- Rejected loans: 65.
- Total amount due: ₹78,890,218.
- Total amount paid: ₹51,914,677.
- Total outstanding amount: ₹26,975,541.
- Repayment records are categorised into four risk levels to support risk monitoring.

## 10. Part 2 – FINSIGHT 360 AI Financial Analytics

FINSIGHT 360 is a Streamlit-based financial analytics application that analyses uploaded banking Excel workbooks and provides financial insights, AI-assisted explanations and management reporting.

### 10.1 Executive Overview

- Total Customers.
- Total Loans.
- Approved Loans.
- Total Loan Amount.
- Repayments Received.
- Outstanding Amount.
- Pending Loans.
- Overdue Loans.
- Overdue Percentage.

### 10.2 Loan Portfolio

- Loan category analysis.
- Loan distribution.
- Loan amount comparisons.
- Portfolio performance monitoring.

### 10.3 Risk Intelligence

- Risk category analysis.
- Outstanding amount by risk category.
- Overdue monitoring.
- Risk performance indicators.

### 10.4 Branch Performance

- Branch-wise loan analysis.
- Outstanding amount comparison.
- Overdue loan monitoring.
- Branch performance insights.

### 10.5 Insights & Recommendations

- Evidence-based financial observations.
- Measurable portfolio patterns.
- Suggested management review actions.
- AI-assisted explanation of findings.

### 10.6 Anomaly Detection

- Detection of configured data anomalies.
- Identification of unusual financial records.
- Anomaly explanations.
- Data-quality monitoring.

### 10.7 What-if Analysis

- Hypothetical outstanding amount reduction scenarios.
- Scenario-based financial calculations.
- Remaining outstanding amount analysis.

### 10.8 Period Comparison

- Comparison of two uploaded workbooks.
- Financial KPI comparison.
- Identification of changes between datasets.

### 10.9 Data Explorer

- Data previews.
- Column information.
- Dataset exploration.
- CSV export.

### 10.10 AI Financial Assistant

- Natural-language financial questions.
- Financial KPI answers.
- Local language model integration.
- Context-based financial explanations.

### 10.11 Management Reports

- Executive management summary.
- Financial KPI overview.
- Loan portfolio summary.
- Branch performance.
- Risk observations.
- Evidence-based insights and recommendations.
- Data-quality flags.
- Methodology and limitations.
- Word report generation.
- PDF report generation.

## 11. Part 2 – FINSIGHT 360 Dashboard Screenshots

The following screenshots demonstrate the application interface and its major analytical features.

### 11.1 Excel Workbook Upload and Validation

![Excel Upload and Validation](Part_2_AI_Report_Generator/screenshots/01_Excel_Upload_Validation.png.png)

![Workbook Validation Error](Part_2_AI_Report_Generator/screenshots/Workbook_Validation_Error.png.png)

### 11.2 Executive Overview and Loan Analysis

![Loan Overview](Part_2_AI_Report_Generator/screenshots/02_Loan_Overview.png.png)

![Loan Overview Additional View](Part_2_AI_Report_Generator/screenshots/02_Loan_Overview_02.png)

![Loan Portfolio](Part_2_AI_Report_Generator/screenshots/03_Loan_Portfolio.png.png)

![Loan Portfolio Additional View](Part_2_AI_Report_Generator/screenshots/03_Loan_Portfolio_02.png.png)

### 11.3 Risk Intelligence

![Risk Intelligence](Part_2_AI_Report_Generator/screenshots/04_risk_intelligence.png.png)

### 11.4 Branch Performance

![Branch Performance](Part_2_AI_Report_Generator/screenshots/05_branch_performance.png.png)

![Branch Performance Additional View](Part_2_AI_Report_Generator/screenshots/05_branch_performance_02.png.png)

### 11.5 Insights and Recommendations

![Insights and Recommendations](Part_2_AI_Report_Generator/screenshots/06_insights_recommendations.png.png)

![Insights and Recommendations Additional View](Part_2_AI_Report_Generator/screenshots/06_insights_recommendations_02.png.png)

### 11.6 Anomaly Detection

![Anomaly Detection](Part_2_AI_Report_Generator/screenshots/07_anomaly_detection.png.png)

### 11.7 What-if Analysis

![What-if Analysis](Part_2_AI_Report_Generator/screenshots/08_what_if_analysis.png.png)

### 11.8 Period Comparison

![Period Comparison](Part_2_AI_Report_Generator/screenshots/09_period_comparison.png.png)

### 11.9 Data Explorer

![Data Explorer](Part_2_AI_Report_Generator/screenshots/10_data_explorer.png.png)

![Data Explorer Additional View](Part_2_AI_Report_Generator/screenshots/10_data_explorer_02.png.png)

### 11.10 AI Financial Assistant

![AI Financial Assistant](Part_2_AI_Report_Generator/screenshots/11_AI_Financial_Assistant.png.png)

## 12. AI Financial Assistant – Test Evidence

The following screenshots demonstrate financial question answering and unsupported-question handling.

### AI Question 1

![AI Question 1](Part_2_AI_Report_Generator/screenshots/AI_Question_1.png.png)

### AI Question 3 – Repayment Analysis

![AI Question 3 Repayment Analysis](Part_2_AI_Report_Generator/screenshots/AI_Question_3_Repayment_Analysis.png.png)

### AI Question 4 – Risk Analysis

![AI Question 4 Risk Analysis](Part_2_AI_Report_Generator/screenshots/AI_Question_4_Risk_Analysis.png.png)

### AI Question 5 – Business Insights

![AI Question 5 Business Insights](Part_2_AI_Report_Generator/screenshots/AI_Question_5_Business_Insights.png.png)

### Unsupported Question Handling

![AI Unsupported Question](Part_2_AI_Report_Generator/screenshots/AI_Unsupported_Question.png.png)

## 13. Management Report Screenshots

### Management Reports Dashboard

![Management Reports](Part_2_AI_Report_Generator/screenshots/12_Management_Reports.png.png)

![Management Reports Additional View 1](Part_2_AI_Report_Generator/screenshots/12_Management_Reports_02.png.png)

![Management Reports Additional View 2](Part_2_AI_Report_Generator/screenshots/12_Management_Reports_03.png.png)

### Word Management Report

![Word Management Report](Part_2_AI_Report_Generator/screenshots/Word_Management_Report.png.png)

![Word Management Report Additional View](Part_2_AI_Report_Generator/screenshots/Word_Management_Report_02.png.png)

### PDF Management Report

![PDF Management Report](Part_2_AI_Report_Generator/screenshots/Pdf_Management_Report.png.png)

![PDF Management Report Additional View](Part_2_AI_Report_Generator/screenshots/Pdf_Management_Report_02.png.png)

## 14. Sample Management Reports

Generated management report files are available in the `Part_2_AI_Report_Generator/sample_reports/` folder.

**Word Report**

[View FINSIGHT 360 Management Report](Part_2_AI_Report_Generator/sample_reports/FINSIGHT_360_Management_Report.docx)

**PDF Report**

[View FINSIGHT 360 Management Report PDF](Part_2_AI_Report_Generator/sample_reports/FINSIGHT_360_Management_Report.pdf)

## 15. Project Structure

```text
Banking-Financial-Risk-Analytics/
│
├── Python/
│   └── generate_banking_data.py
│
├── Excel/
│   ├── Banking_Risk_Analysis_Raw.xlsx
│   └── Banking_Risk_Analysis_Final.xlsx
│
├── PowerBI/
│   └── Banking_Risk_Dashboard.pbix
│
├── Documentation/
│   ├── Project_Requirements.md
│   ├── Business_Insights.md
│   ├── GitHub_Workflow.md
│   ├── Data_Quality_Issues.md
│   ├── Loan_Overview.png
│   ├── Repayment_Analysis.png
│   └── Risk_Analysis.png
│
├── Part_2_AI_Report_Generator/
│   ├── app.py
│   ├── validation.py
│   ├── analysis.py
│   ├── ai_report.py
│   ├── report_builder.py
│   ├── requirements.txt
│   │
│   ├── screenshots/
│   │
│   └── sample_reports/
│       ├── FINSIGHT_360_Management_Report.docx
│       └── FINSIGHT_360_Management_Report.pdf
│
├── README.md
└── .gitignore
```

## 16. Part 2 – Installation and Execution

### Prerequisites

- Python 3.12 or compatible version.
- Git.
- Banking Excel workbook.
- Ollama for local language model functionality.

### Step 1 – Clone the Repository

```bash
git clone https://github.com/venneladevireddy10-pixel/Banking-Financial-Risk-Analytics.git
```

### Step 2 – Open the Project Folder

```bash
cd Banking-Financial-Risk-Analytics
```

### Step 3 – Install Dependencies

```bash
pip install -r Part_2_AI_Report_Generator/requirements.txt
```

### Step 4 – Set Up Ollama

Install Ollama and download the required model:

```bash
ollama pull qwen2.5:3b
```

Ensure that the Ollama service is running before using the local language model features.

### Step 5 – Run the Streamlit Application

From the project root directory:

```bash
python -m streamlit run Part_2_AI_Report_Generator/app.py
```

### Step 6 – Upload the Excel Workbook

Upload the banking Excel workbook containing the required sheets and columns to start financial analysis.

## 17. Responsible AI and Data Handling

- The project uses synthetic data.
- Python and Pandas are the source of truth for numerical calculations.
- AI is used to explain financial results and provide analytical assistance.
- AI-generated explanations require human review.
- Risk categories are simplified project indicators, not official credit-risk grades.
- Anomaly flags are not proof of fraud, misconduct or default.
- The application does not make automated loan approval or rejection decisions.

## 18. Project Limitations

- The dataset is synthetic and does not represent actual bank customer records.
- Risk categories are based on overdue days and are simplified training indicators.
- AI-generated explanations may require human verification.
- Local language model features depend on Ollama availability.
- What-if results represent hypothetical scenarios, not guaranteed financial outcomes.
- The analysis should not be treated as an official credit score or lending decision.

## 19. Conclusion

This project demonstrates an end-to-end banking analytics workflow using Python, Excel, Power BI, Streamlit and AI-assisted financial analysis.

Part 1 focuses on banking data generation, data cleaning, financial analysis and interactive Power BI dashboards.

Part 2 extends the solution with workbook validation, financial KPI calculations, AI-assisted question answering, evidence-based insights, anomaly detection, scenario analysis, period comparison and management report generation.

Together, both parts demonstrate practical skills in data analytics, financial risk monitoring, Python development, dashboard creation, AI integration, business reporting and GitHub version control.