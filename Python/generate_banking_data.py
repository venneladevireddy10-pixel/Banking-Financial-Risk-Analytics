import pandas as pd
import numpy as np

np.random.seed(42)
customer_count = 500

first_names = [
    "Aarav","Vivaan","Aditya","Arjun","Sai","Rahul","Kiran",
    "Rohit","Vikram","Nikhil","Ananya","Priya","Sneha",
    "Kavya","Divya","Pooja","Meera","Aishwarya","Deepika","Navya",
    "Harsha","Teja","Akash","Sandeep","Manoj","Keerthi","Bhavana"
]

last_names = [
    "Reddy","Sharma","Verma","Gupta","Patel","Kumar",
    "Singh","Rao","Naidu","Yadav","Joshi","Mehta",
    "Kapoor","Iyer","Nair","Malhotra","Agarwal"
]

cities = [
    "Hyderabad","Chennai","Mumbai","Delhi","Bangalore",
    "Pune","Kolkata","Ahmedabad","Jaipur","Lucknow"
]

employment_types = [
    "Salaried",
    "Business",
    "Self Employed"
]

customer_names = [
    f"{np.random.choice(first_names)} {np.random.choice(last_names)}"
    for _ in range(customer_count)
]

customer_df = pd.DataFrame({
    "Customer_ID":[f"C{i:04d}" for i in range(1, customer_count + 1)],
    "Customer_Name":customer_names,
    "Age":np.random.randint(21,60,customer_count),
    "Employment_Type":np.random.choice(
        employment_types,
        customer_count
    ),
    "Monthly_Income":np.random.randint(
        25000,
        200000,
        customer_count
    ),
    "City":np.random.choice(
        cities,
        customer_count
    ),
    "Branch_ID":np.random.choice(
        [f"B{i:02d}" for i in range(1,21)],
        customer_count
    )
})
branch_names = [
    "Hyderabad Main Branch",
    "Chennai Central Branch",
    "Mumbai Fort Branch",
    "Bangalore City Branch",
    "Delhi Connaught Branch",
    "Pune Camp Branch",
    "Kolkata Park Street Branch",
    "Jaipur Branch",
    "Lucknow Branch",
    "Ahmedabad Branch",
    "Vijayawada Branch",
    "Visakhapatnam Branch",
    "Warangal Branch",
    "Nagpur Branch",
    "Indore Branch",
    "Bhopal Branch",
    "Mysore Branch",
    "Coimbatore Branch",
    "Kochi Branch",
    "Trivandrum Branch"
]

branch_df = pd.DataFrame({
    "Branch_ID":[f"B{i:02d}" for i in range(1,21)],
    "Branch_Name":branch_names,
    "City":np.random.choice(cities,20),
    "Region":np.random.choice(
        ["North","South","East","West"],
        20
    )
})
loan_count = 700

loan_amounts = np.random.randint(
    50000,
    2500000,
    loan_count
)

interest_rates = np.round(
    np.random.uniform(7,16,loan_count),
    2
)

tenure_months = np.random.choice(
    [12,24,36,48,60,84,120,180,240],
    loan_count
)

emi_amount = np.round(
    (loan_amounts * (1 + interest_rates/100))
    / tenure_months,
    0
)

loan_df = pd.DataFrame({
    "Loan_ID":[f"L{i:04d}" for i in range(1,loan_count+1)],

    "Customer_ID":np.random.choice(
        customer_df["Customer_ID"],
        loan_count
    ),

    "Loan_Type":np.random.choice(
        [
            "Home",
            "Personal",
            "Vehicle",
            "Business",
            "Education"
        ],
        loan_count
    ),

    "Loan_Amount":loan_amounts,

    "Interest_Rate":interest_rates,

    "Loan_Tenure_Months":tenure_months,

    "EMI_Amount":emi_amount,

    "Application_Date":pd.to_datetime(
        np.random.choice(
            pd.date_range(
                "2022-01-01",
                "2025-12-31"
            ),
            loan_count
        )
    ),

    "Loan_Status":np.random.choice(
        [
            "Approved",
            "Pending",
            "Rejected"
        ],
        loan_count,
        p=[0.70,0.20,0.10]
    ),

    "Branch_ID":np.random.choice(
        branch_df["Branch_ID"],
        loan_count
    )
})
repayment_count = 3000

amount_due = np.random.randint(
    3000,
    50000,
    repayment_count
)

amount_paid = np.minimum(
    amount_due,
    np.random.randint(
       0,
       50000,
       repayment_count
    )
)

payment_status = np.where(
    amount_paid == amount_due,
    "Paid",
    np.where(
        amount_paid == 0,
        "Missed",
        "Partial"
    )
)

repayment_df = pd.DataFrame({
    "Repayment_ID":[f"R{i:05d}" for i in range(1,repayment_count+1)],

    "Loan_ID":np.random.choice(
        loan_df["Loan_ID"],
        repayment_count
    ),

    "Due_Date":pd.to_datetime(
        np.random.choice(
            pd.date_range(
                "2023-01-01",
                "2026-12-31"
            ),
            repayment_count
        )
    ),

    "Payment_Date":pd.to_datetime(
        np.random.choice(
            pd.date_range(
                "2023-01-01",
                "2026-12-31"
            ),
            repayment_count
        )
    ),

    "Amount_Due":amount_due,

    "Amount_Paid":amount_paid,

    "Payment_Status":payment_status
})
with pd.ExcelWriter(
    "Banking_Risk_Analysis_Raw.xlsx",
    engine="openpyxl"
) as writer:

    customer_df.to_excel(
        writer,
        sheet_name="Customer_Details",
        index=False
    )

    loan_df.to_excel(
        writer,
        sheet_name="Loan_Applications",
        index=False
    )

    repayment_df.to_excel(
        writer,
        sheet_name="Repayment_History",
        index=False
    )

    branch_df.to_excel(
        writer,
        sheet_name="Branch_Details",
        index=False
    )

print("Dataset Generated Successfully")