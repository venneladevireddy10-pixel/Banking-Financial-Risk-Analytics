# Banking & Financial Risk Analytics

## 1. Project Overview

The Banking & Financial Risk Analytics project is an end-to-end data analytics solution developed to analyse banking customers, loan applications, repayment history and financial risk.

The project uses Python for synthetic data generation, Excel for data cleaning and transformation, Power BI for interactive dashboards, and GitHub for version control and project documentation.

## 2. Business Problem

Banks need to monitor loan applications, customer information, repayment performance and outstanding amounts to understand financial risk.

The main business problems addressed are:
- Tracking approved, pending and rejected loans.
- Identifying outstanding and overdue repayments.
- Analysing repayment risk categories.
- Comparing loan distribution across branches and loan types.
- Supporting better business decisions through dashboards.

## 3. Project Objectives

- Generate synthetic banking datasets.
- Clean and validate data using Excel.
- Calculate outstanding amounts and overdue days.
- Categorise repayment records based on overdue days.
- Build interactive Power BI dashboards.
- Publish the project using GitHub.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Synthetic data generation |
| Excel | Data cleaning, formulas and PivotTables |
| Power BI | Data modelling, DAX and dashboards |
| DAX | KPI calculations |
| Git | Version control |
| GitHub | Repository hosting and collaboration |

## 5. Dataset Description

The Excel workbook contains four sheets:

### Customer_Details
Contains customer information such as Customer ID, customer name, city, signup date and branch ID.

### Loan_Applications
Contains loan information such as Loan ID, Customer ID, Loan Type, Loan Amount, Loan Status and Branch ID.

### Repayment_History
Contains repayment information such as Repayment ID, Loan ID, due date, payment date, amount due and amount paid. Calculated columns include Outstanding Amount, Overdue Days, Calculated Payment Status and Risk Category.

### Branch_Details
Contains branch information such as Branch ID, branch name and location.

## 6. Python Data Generation

The Python program generates synthetic banking data and exports it into an Excel workbook.

To run the program:

1. Install Python on your system.
2. Open the project folder in VS Code or a terminal.
3. Open the Python folder.
4. Install the packages required by the program based on its import statements.
5. Run:

```bash
python generate_banking_data.py
```

The generated workbook can then be used for Excel cleaning and analysis.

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

Risk categorisation:

| Overdue Days | Risk Category |
|---|---|
| 0 | Low Risk |
| 1–30 | Medium Risk |
| 31–60 | High Risk |
| Above 60 | Critical Risk |

## 8. Power BI Dashboard Pages

### Page 1 – Loan Overview
KPIs:
- Total Loans
- Approved Loans
- Pending Loans
- Rejected Loans
- Total Loan Amount

Visuals include loan status distribution, loan count by loan type, branch-wise loan distribution and loan amount by loan type.

### Page 2 – Repayment Analysis
KPIs:
- Total Amount Due
- Total Amount Paid
- Total Outstanding Amount
- Overdue Repayments
- Critical Risk Repayments

Visuals include repayment status distribution, repayment risk distribution and outstanding amount by risk category.

### Page 3 – Risk Analysis
KPIs:
- Low Risk Repayments
- Medium Risk Repayments
- High Risk Repayments
- Critical Risk Repayments
- Overdue Repayments

Visuals include risk category distribution, average overdue days by risk category and outstanding amount by risk category.

## 9. Key Business Insights

- The dataset contains 700 loan applications.
- 491 loans are approved, 144 are pending and 65 are rejected.
- Total amount due is 78,890,218.
- Total amount paid is 51,914,677.
- Total outstanding amount is 26,975,541.
- Repayment records are categorised into four risk levels to support risk monitoring.

## Dashboard Screenshots

### Loan Overview
![Loan Overview](Documentation/Loan_Overview.png)

### Repayment Analysis
![Repayment Analysis](Documentation/Repayment_Analysis.png)

### Risk Analysis
![Risk Analysis](Documentation/Risk_Analysis.png)

## 11. Project Limitations

- The dataset is synthetic and does not represent actual bank customer records.
- Risk categories are based on overdue days and are simplified training indicators.
- The analysis should not be treated as an official credit score or lending decision.

## 12. Conclusion

This project demonstrates an end-to-end banking analytics workflow using Python, Excel, Power BI and GitHub. It helps analyse loan performance, repayment behaviour, outstanding amounts and repayment risk through interactive dashboards.