# Banking & Financial Risk Analytics
## Business Insights and Recommendations

### 1. Executive Summary

The Banking & Financial Risk Analytics project analyses synthetic banking data to understand loan application performance, repayment trends, outstanding balances, and repayment risk.

The analysis is based on four datasets: Customer_Details, Loan_Applications, Repayment_History, and Branch_Details.

Excel was used for data cleaning and transformation, while Power BI was used to develop interactive dashboards and monitor key performance indicators.

### 2. Loan Portfolio Analysis

The loan portfolio contains 700 loan applications.

#### Loan Application Summary

| KPI | Value |
|---|---:|
| Total Loans | 700 |
| Approved Loans | 491 |
| Pending Loans | 144 |
| Rejected Loans | 65 |

#### Key Findings

- 491 applications have been approved, representing approximately 70.14% of total applications.
- 144 applications remain pending, representing approximately 20.57%.
- 65 applications have been rejected, representing approximately 9.29%.

#### Business Interpretation

The majority of loan applications have been approved. However, pending applications require continued monitoring to avoid unnecessary processing delays.

#### Recommendations

- Monitor pending applications regularly.
- Review rejection patterns to understand common reasons for unsuccessful applications.
- Compare loan distribution across loan types and branches.
- Track loan approval performance over time.

### 3. Repayment Performance Analysis

The repayment dataset provides an overview of amounts due, amounts collected, and outstanding balances.

#### Financial Summary

| KPI | Value |
|---|---:|
| Total Amount Due | 78,890,218 |
| Total Amount Paid | 51,914,677 |
| Total Outstanding Amount | 26,975,541 |

#### Key Findings

- The total amount due is 78,890,218.
- The total amount collected is 51,914,677.
- The outstanding amount is 26,975,541.
- Approximately 65.81% of the total amount due has been collected.
- Approximately 34.19% remains outstanding.

#### Business Interpretation

The outstanding balance represents an important area for repayment monitoring. Regular follow-up and collection tracking can help improve repayment performance.

#### Recommendations

- Monitor outstanding balances regularly.
- Prioritise accounts with overdue repayments.
- Track partially paid records to identify remaining balances.
- Use repayment reports to support collection planning.

### 4. Repayment Status Analysis

The repayment records are classified into four payment statuses.

| Payment Status | Number of Records |
|---|---:|
| Partially Paid | 1,621 |
| Overdue | 696 |
| Paid | 683 |
| Pending | 0 |
| **Total** | **3,000** |

#### Key Findings

- Partially Paid is the largest repayment-status category.
- 696 repayment records are classified as Overdue.
- 683 repayment records are classified as Paid.
- No records are classified as Pending under the calculated payment-status logic.

#### Business Interpretation

The large number of partially paid records indicates that many repayment entries still have an outstanding balance. Overdue records require additional attention to reduce collection delays.

#### Recommendations

- Follow up on partially paid repayments.
- Prioritise overdue repayment records.
- Monitor payment completion and outstanding balances.
- Review repayment trends periodically.

### 5. Repayment Risk Analysis

Repayment records are grouped into four risk categories using overdue days.

#### Risk Category Distribution

| Risk Category | Number of Records |
|---|---:|
| Low Risk | 1,479 |
| Medium Risk | 67 |
| High Risk | 71 |
| Critical Risk | 1,383 |
| **Total** | **3,000** |

#### Key Findings

- Low Risk records account for 1,479 repayment entries.
- Critical Risk records account for 1,383 entries.
- Medium Risk and High Risk categories contain 67 and 71 records respectively.
- Critical Risk records represent approximately 46.10% of repayment entries.

#### Business Interpretation

The large proportion of Critical Risk repayment records highlights the importance of monitoring extended payment delays. These records should be prioritised for further review.

#### Recommendations

- Prioritise Critical Risk repayment records for follow-up.
- Monitor High Risk records to identify worsening repayment delays.
- Track overdue days and outstanding amounts together.
- Review repayment risk distribution regularly.

### 6. Overall Business Recommendations

Based on the analysis, the following actions are recommended:

1. **Improve Loan Monitoring:** Regularly monitor approved and pending loan applications.
2. **Strengthen Collection Tracking:** Review outstanding balances and partially paid records.
3. **Prioritise Overdue Accounts:** Give greater attention to High Risk and Critical Risk repayment records.
4. **Monitor Branch Performance:** Compare loan distribution across branches to identify operational differences.
5. **Use Interactive Reporting:** Review Power BI dashboards periodically to support management decisions.
6. **Maintain Data Quality:** Perform regular validation checks to improve the reliability of analytical results.

### 7. Project Limitations

- The dataset contains synthetic data and does not represent actual banking transactions.
- Risk categories are based on overdue days alone.
- The analysis does not incorporate a formal credit scoring model.
- Repayment counts represent repayment records, not unique customers or unique loans.
- Business recommendations are intended for analytical and educational purposes.

### 8. Conclusion

The analysis provides an overview of loan application performance, repayment status, outstanding balances, and repayment risk.

The Power BI dashboards make it easier to monitor key financial indicators and identify areas requiring attention.

This project demonstrates how Python, Excel, and Power BI can be integrated to convert raw banking data into meaningful business insights and support data-driven decision-making.