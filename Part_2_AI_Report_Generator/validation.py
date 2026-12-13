
import pandas as pd

REQUIRED_COLUMNS = {
    "Customer_Details": [
        "Customer_ID", "Branch_ID", "Age",
        "Employment_Type", "Monthly_Income", "City"
    ],
    "Loan_Applications": [
        "Loan_ID", "Customer_ID", "Loan_Type",
        "Loan_Amount", "Interest_Rate",
        "Loan_Tenure_Months", "EMI_Amount",
        "Application_Date", "Loan_Status",
        "Branch_ID", "Loan_Category"
    ],
    "Repayment_History": [
        "Repayment_ID", "Loan_ID", "Due_Date",
        "Payment_Date", "Amount_Due", "Amount_Paid",
        "Payment_Status", "Overdue_Days",
        "Calculated_Payment_Status",
        "Risk_Category", "Outstanding_Amount"
    ],
    "Branch_Details": [
        "Branch_ID", "Branch_Name", "City", "Region"
    ]
}

NUMERIC_COLUMNS = {
    "Customer_Details": ["Age", "Monthly_Income"],
    "Loan_Applications": [
        "Loan_Amount", "Interest_Rate",
        "Loan_Tenure_Months", "EMI_Amount"
    ],
    "Repayment_History": [
        "Amount_Due", "Amount_Paid",
        "Overdue_Days", "Outstanding_Amount"
    ]
}


def load_and_validate_workbook(uploaded_file):

    try:
        uploaded_file.seek(0)
        workbook = pd.ExcelFile(uploaded_file)

    except Exception as exc:
        raise ValueError(
            f"Unable to read Excel workbook: {exc}"
        )

    missing_sheets = [
        sheet for sheet in REQUIRED_COLUMNS
        if sheet not in workbook.sheet_names
    ]

    if missing_sheets:
        raise ValueError(
            f"Missing required sheets: {missing_sheets}"
        )

    data = {}
    issues = []

    for sheet, required_columns in REQUIRED_COLUMNS.items():

        df = pd.read_excel(
            workbook,
            sheet_name=sheet
        )

        missing_columns = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing_columns:
            raise ValueError(
                f"{sheet} missing columns: {missing_columns}"
            )

        if df.empty:
            raise ValueError(
                f"Required sheet {sheet} is empty."
            )

        for col in NUMERIC_COLUMNS.get(sheet, []):

            df[col] = pd.to_numeric(
                df[col],
                errors="coerce"
            )

            bad_count = int(df[col].isna().sum())

            if bad_count:
                issues.append(
                    f"{sheet}.{col}: {bad_count} blank or invalid values."
                )

        key_columns = {
            "Customer_Details": ["Customer_ID"],
            "Loan_Applications": [
                "Loan_ID", "Customer_ID"
            ],
            "Repayment_History": [
                "Repayment_ID", "Loan_ID"
            ],
            "Branch_Details": [
                "Branch_ID", "Branch_Name"
            ]
        }[sheet]

        for col in key_columns:

            blanks = int(
                df[col].isna().sum()
                + df[col].astype(str).str.strip().eq("").sum()
            )

            if blanks:
                issues.append(
                    f"{sheet}.{col}: {blanks} blank key values."
                )

        data[sheet] = df

    customers = set(
        data["Customer_Details"]["Customer_ID"].dropna()
    )

    branches = set(
        data["Branch_Details"]["Branch_ID"].dropna()
    )

    loans = set(
        data["Loan_Applications"]["Loan_ID"].dropna()
    )

    unknown_customers = int(
        (~data["Loan_Applications"]["Customer_ID"].isin(customers)).sum()
    )

    unknown_loan_branches = int(
        (~data["Loan_Applications"]["Branch_ID"].isin(branches)).sum()
    )

    unknown_repayment_loans = int(
        (~data["Repayment_History"]["Loan_ID"].isin(loans)).sum()
    )

    unknown_customer_branches = int(
        (~data["Customer_Details"]["Branch_ID"].isin(branches)).sum()
    )

    checks = [
        ("Unknown customer references", unknown_customers),
        ("Unknown loan branch references", unknown_loan_branches),
        ("Unknown repayment loan references", unknown_repayment_loans),
        ("Unknown customer branch references", unknown_customer_branches)
    ]

    for label, count in checks:
        if count:
            issues.append(f"{label}: {count}")

    data["_validation_issues"] = issues
    data["_workbook_sheets"] = workbook.sheet_names

    return data
