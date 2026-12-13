
import pandas as pd


def _num(series):
    return pd.to_numeric(
        series,
        errors="coerce"
    ).fillna(0)


def calculate_kpis(data):

    customers = data["Customer_Details"].copy()
    loans = data["Loan_Applications"].copy()
    repayments = data["Repayment_History"].copy()
    branches = data["Branch_Details"].copy()

    loans["Loan_Amount"] = _num(loans["Loan_Amount"])

    for col in [
        "Amount_Due",
        "Amount_Paid",
        "Outstanding_Amount",
        "Overdue_Days"
    ]:
        repayments[col] = _num(repayments[col])

    total_customers = int(
        customers["Customer_ID"].nunique()
    )

    total_loans = int(
        loans["Loan_ID"].nunique()
    )

    status = loans["Loan_Status"].astype(str).str.strip().str.casefold()

    approved = loans[status == "approved"]
    pending = loans[status == "pending"]
    rejected = loans[status == "rejected"]

    overdue_rows = repayments[
        repayments["Calculated_Payment_Status"]
        .astype(str).str.strip().str.casefold() == "overdue"
    ]

    overdue_ids = set(overdue_rows["Loan_ID"].dropna())
    repayment_ids = set(repayments["Loan_ID"].dropna())

    overdue_loans = len(overdue_ids)
    loans_in_repayment = len(repayment_ids)

    total_loan_amount = float(loans["Loan_Amount"].sum())
    approved_loan_amount = float(approved["Loan_Amount"].sum())

    repayments_received = float(repayments["Amount_Paid"].sum())
    outstanding_amount = float(repayments["Outstanding_Amount"].sum())

    overdue_percentage = (
        overdue_loans / loans_in_repayment * 100
        if loans_in_repayment else 0
    )

    kpis = {
        "Total Customers": total_customers,
        "Total Loans": total_loans,
        "Approved Loans": int(approved["Loan_ID"].nunique()),
        "Pending Loans": int(pending["Loan_ID"].nunique()),
        "Rejected Loans": int(rejected["Loan_ID"].nunique()),
        "Total Loan Amount": total_loan_amount,
        "Approved Loan Amount": approved_loan_amount,
        "Repayments Received": repayments_received,
        "Outstanding Amount": outstanding_amount,
        "Overdue Loans": overdue_loans,
        "Loans in Repayment": loans_in_repayment,
        "Overdue Percentage": round(overdue_percentage, 2),
        "Total Amount Due": float(repayments["Amount_Due"].sum())
    }

    loan_category_summary = loans.groupby(
        "Loan_Category",
        dropna=False
    ).agg(
        Total_Loans=("Loan_ID", "nunique"),
        Total_Loan_Amount=("Loan_Amount", "sum")
    ).reset_index()

    per_loan = repayments.groupby(
        "Loan_ID",
        dropna=False
    ).agg(
        Repayments_Received=("Amount_Paid", "sum"),
        Outstanding_Amount=("Outstanding_Amount", "sum"),
        Max_Overdue_Days=("Overdue_Days", "max")
    ).reset_index()

    per_loan["Is_Overdue"] = (
        per_loan["Loan_ID"].isin(overdue_ids).astype(int)
    )

    loan_dim = loans[
        ["Loan_ID", "Branch_ID", "Loan_Category", "Loan_Amount"]
    ].drop_duplicates("Loan_ID")

    loan_repayment = loan_dim.merge(
        per_loan,
        on="Loan_ID",
        how="left"
    )

    branch_loans = loans.groupby("Branch_ID").agg(
        Total_Loans=("Loan_ID", "nunique"),
        Total_Loan_Amount=("Loan_Amount", "sum")
    ).reset_index()

    branch_repayments = loan_repayment.groupby("Branch_ID").agg(
        Repayments_Received=("Repayments_Received", "sum"),
        Outstanding_Amount=("Outstanding_Amount", "sum"),
        Overdue_Loans=("Is_Overdue", "sum")
    ).reset_index()

    branch_summary = branch_loans.merge(
        branch_repayments,
        on="Branch_ID",
        how="left"
    ).merge(
        branches[
            ["Branch_ID", "Branch_Name", "City", "Region"]
        ].drop_duplicates("Branch_ID"),
        on="Branch_ID",
        how="left"
    )

    branch_summary[
        ["Repayments_Received", "Outstanding_Amount", "Overdue_Loans"]
    ] = branch_summary[
        ["Repayments_Received", "Outstanding_Amount", "Overdue_Loans"]
    ].fillna(0)

    branch_summary["Overdue_Percentage"] = (
        branch_summary["Overdue_Loans"]
        / branch_summary["Total_Loans"].replace(0, pd.NA)
        * 100
    ).fillna(0).round(2)

    branch_summary = branch_summary.sort_values(
        "Outstanding_Amount",
        ascending=False
    )

    risk_summary = repayments.groupby(
        "Risk_Category",
        dropna=False
    ).agg(
        Total_Records=("Repayment_ID", "count"),
        Outstanding_Amount=("Outstanding_Amount", "sum"),
        Amount_Due=("Amount_Due", "sum"),
        Amount_Paid=("Amount_Paid", "sum")
    ).reset_index().sort_values(
        "Outstanding_Amount",
        ascending=False
    )

    category_repayment = loan_repayment.groupby(
        "Loan_Category",
        dropna=False
    ).agg(
        Repayments_Received=("Repayments_Received", "sum"),
        Outstanding_Amount=("Outstanding_Amount", "sum"),
        Overdue_Loans=("Is_Overdue", "sum")
    ).reset_index()

    loan_category_summary = loan_category_summary.merge(
        category_repayment,
        on="Loan_Category",
        how="left"
    )

    return {
        "kpis": kpis,
        "loan_category_summary": loan_category_summary,
        "branch_summary": branch_summary,
        "risk_summary": risk_summary,
        "per_loan_repayment": per_loan,
        "loan_repayment_summary": loan_repayment
    }


def generate_evidence_based_insights(result):

    branches = result["branch_summary"]
    risks = result["risk_summary"]
    categories = result["loan_category_summary"]
    k = result["kpis"]

    insights = []

    if not branches.empty:

        r = branches.sort_values(
            "Outstanding_Amount",
            ascending=False
        ).iloc[0]

        insights.append({
            "observation": (
                f"{r['Branch_Name']} has the highest "
                f"outstanding amount ({r['Outstanding_Amount']:,.0f})."
            ),
            "recommendation": (
                "Review the branch repayment follow-up process "
                "and compare its outstanding balance with its portfolio size."
            )
        })

        r = branches.sort_values(
            "Overdue_Loans",
            ascending=False
        ).iloc[0]

        insights.append({
            "observation": (
                f"{r['Branch_Name']} has the largest overdue "
                f"loan count ({int(r['Overdue_Loans'])})."
            ),
            "recommendation": (
                "Review overdue ageing and confirm that collection "
                "follow-up actions are completed on time."
            )
        })

    if not categories.empty:

        r = categories.sort_values(
            "Total_Loan_Amount",
            ascending=False
        ).iloc[0]

        insights.append({
            "observation": (
                f"{r['Loan_Category']} has the largest total "
                f"loan amount ({r['Total_Loan_Amount']:,.0f})."
            ),
            "recommendation": (
                "Monitor repayment performance alongside "
                "the size of this loan category."
            )
        })

        r = categories.sort_values(
            "Outstanding_Amount",
            ascending=False
        ).iloc[0]

        insights.append({
            "observation": (
                f"{r['Loan_Category']} has the highest "
                f"category outstanding amount ({r['Outstanding_Amount']:,.0f})."
            ),
            "recommendation": (
                "Investigate overdue ageing and repayment patterns "
                "for this category."
            )
        })

    if not risks.empty:

        r = risks.sort_values(
            "Outstanding_Amount",
            ascending=False
        ).iloc[0]

        insights.append({
            "observation": (
                f"{r['Risk_Category']} has the highest outstanding "
                f"amount ({r['Outstanding_Amount']:,.0f})."
            ),
            "recommendation": (
                "Review the repayment records and validate "
                "the simplified project risk labels."
            )
        })

    insights.append({
        "observation": (
            f"{k['Overdue Loans']} out of "
            f"{k['Loans in Repayment']} loans are overdue "
            f"({k['Overdue Percentage']}%)."
        ),
        "recommendation": (
            "Prioritize overdue loan ageing review "
            "and repayment follow-up."
        )
    })

    return insights[:6]


def detect_anomalies(data):

    findings = []

    for sheet, df in data.items():

        if sheet.startswith("_"):
            continue

        if df.empty:
            findings.append({
                "sheet": sheet,
                "issue": "Empty sheet",
                "count": 0
            })

    loans = data["Loan_Applications"]
    repayments = data["Repayment_History"]

    for col in ["Loan_Amount", "EMI_Amount", "Interest_Rate"]:

        values = pd.to_numeric(
            loans[col],
            errors="coerce"
        )

        count = int((values < 0).sum())

        if count:
            findings.append({
                "sheet": "Loan_Applications",
                "issue": f"Negative {col} values",
                "count": count
            })

    for col in [
        "Amount_Due",
        "Amount_Paid",
        "Outstanding_Amount",
        "Overdue_Days"
    ]:

        values = pd.to_numeric(
            repayments[col],
            errors="coerce"
        )

        count = int((values < 0).sum())

        if count:
            findings.append({
                "sheet": "Repayment_History",
                "issue": f"Negative {col} values",
                "count": count
            })

    duplicate_specs = [
        ("Customer_Details", "Customer_ID"),
        ("Loan_Applications", "Loan_ID"),
        ("Repayment_History", "Repayment_ID"),
        ("Branch_Details", "Branch_ID")
    ]

    for sheet, col in duplicate_specs:

        count = int(data[sheet][col].duplicated().sum())

        if count:
            findings.append({
                "sheet": sheet,
                "issue": f"Duplicate {col} values",
                "count": count
            })

    count = int(
        (repayments["Amount_Paid"] > repayments["Amount_Due"]).sum()
    )

    if count:
        findings.append({
            "sheet": "Repayment_History",
            "issue": "Amount Paid exceeds Amount Due",
            "count": count
        })

    return findings


def calculate_what_if(outstanding_amount, reduction_percent):

    reduction_percent = float(reduction_percent)

    if not 0 <= reduction_percent <= 100:
        raise ValueError(
            "Reduction percentage must be between 0 and 100."
        )

    reduction = (
        float(outstanding_amount)
        * reduction_percent / 100
    )

    return {
        "Current Outstanding": float(outstanding_amount),
        "Reduction Percentage": reduction_percent,
        "Hypothetical Reduction": reduction,
        "Remaining Outstanding": (
            float(outstanding_amount) - reduction
        )
    }


def compare_results(result_a, result_b):

    keys = [
        "Total Customers",
        "Total Loans",
        "Total Loan Amount",
        "Repayments Received",
        "Outstanding Amount",
        "Overdue Loans",
        "Overdue Percentage"
    ]

    rows = []

    for key in keys:

        old = result_a["kpis"][key]
        new = result_b["kpis"][key]

        rows.append({
            "Metric": key,
            "Workbook 1": old,
            "Workbook 2": new,
            "Change": new - old
        })

    return pd.DataFrame(rows)
