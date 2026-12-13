
import json
import re
import requests


OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen2.5:3b"

SESSION = requests.Session()


# --------------------------------------------------
# 1. NORMALIZE FINANCIAL DATA
# --------------------------------------------------

def normalize_financial_data(financial_data):

    if isinstance(financial_data, str):
        try:
            parsed = json.loads(financial_data)

            if isinstance(parsed, dict):
                financial_data = parsed
            else:
                financial_data = {
                    "financial_information": parsed
                }

        except (json.JSONDecodeError, TypeError):
            financial_data = {
                "financial_information": financial_data
            }

    if not isinstance(financial_data, dict):
        financial_data = {
            "financial_information": str(financial_data)
        }

    return financial_data


# --------------------------------------------------
# 2. DATA HELPERS
# --------------------------------------------------

def json_context(context):

    return json.dumps(
        context,
        indent=2,
        default=str,
        ensure_ascii=False
    )


def get_kpis(financial_data):

    financial_data = normalize_financial_data(financial_data)

    kpis = financial_data.get(
        "kpis",
        financial_data.get("Financial KPIs", {})
    )

    if not isinstance(kpis, dict):
        kpis = {}

    if not kpis and "Total Loans" in financial_data:
        kpis = financial_data

    return kpis


def get_records(financial_data, *possible_names):

    financial_data = normalize_financial_data(financial_data)

    for name in possible_names:

        records = financial_data.get(name)

        if isinstance(records, list):
            return records

        # Case-insensitive key matching
        for key, value in financial_data.items():

            if str(key).casefold() == name.casefold():

                if isinstance(value, list):
                    return value

    return []


def get_value(data, *possible_names, default=None):

    if not isinstance(data, dict):
        return default

    for name in possible_names:

        if name in data and data[name] is not None:
            return data[name]

        for key, value in data.items():

            if (
                str(key).casefold() == name.casefold()
                and value is not None
            ):
                return value

    return default


def safe_number(value):

    try:
        if value is None:
            return None

        return float(
            str(value)
            .replace(",", "")
            .replace("₹", "")
            .replace("$", "")
            .strip()
        )

    except (ValueError, TypeError):
        return None


# --------------------------------------------------
# 3. INDIAN NUMBER AND CURRENCY FORMATTING
# --------------------------------------------------

def indian_number(value):

    number = safe_number(value)

    if number is None:
        return "Not available"

    number = int(round(number))

    sign = "-" if number < 0 else ""
    number = abs(number)

    text = str(number)

    if len(text) <= 3:
        return sign + text

    last_three = text[-3:]
    remaining = text[:-3]
    parts = []

    while len(remaining) > 2:
        parts.insert(0, remaining[-2:])
        remaining = remaining[:-2]

    if remaining:
        parts.insert(0, remaining)

    return sign + ",".join(parts + [last_three])


def format_currency(value):

    number = safe_number(value)

    if number is None:
        return "Not available"

    return "₹" + indian_number(number)


def format_count(value):

    number = safe_number(value)

    if number is None:
        return "Not available"

    return indian_number(number)


def format_percentage(value):

    number = safe_number(value)

    if number is None:
        return "Not available"

    return f"{number:g}%"


# --------------------------------------------------
# 4. OLLAMA CONNECTION
# --------------------------------------------------

def call_ollama(prompt, timeout=120, max_tokens=220):

    try:

        response = SESSION.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "stream": False,
                "keep_alive": "10m",
                "options": {
                    "temperature": 0,
                    "num_predict": max_tokens,
                    "num_ctx": 2048
                }
            },
            timeout=(10, timeout)
        )

        response.raise_for_status()

        result = response.json()

        answer = result.get("message", {}).get("content", "")

        if not answer:
            return "AI could not generate a response. Please try again."

        return answer.strip()

    except requests.exceptions.ConnectionError:

        return (
            "AI connection error: Ollama is not running. "
            "Please start Ollama and try again."
        )

    except requests.exceptions.Timeout:

        return (
            "AI timeout: The local model is taking too long. "
            "Please try again."
        )

    except Exception as exc:

        return f"AI error: {exc}"


# --------------------------------------------------
# 5. EXECUTIVE SUMMARY
# --------------------------------------------------

def generate_executive_summary(financial_data):

    financial_data = normalize_financial_data(financial_data)

    kpis = get_kpis(financial_data)

    loan_rows = get_records(
        financial_data,
        "Loan Category Summary",
        "loan_category_summary",
        "Loan Type Summary",
        "loan_type_summary"
    )

    risk_rows = get_records(
        financial_data,
        "Risk Summary",
        "risk_summary"
    )

    total_customers = get_value(kpis, "Total Customers")
    total_loans = get_value(kpis, "Total Loans")
    approved_loans = get_value(kpis, "Approved Loans")
    rejected_loans = get_value(kpis, "Rejected Loans")
    pending_loans = get_value(kpis, "Pending Loans")

    total_loan_amount = get_value(kpis, "Total Loan Amount")
    approved_loan_amount = get_value(kpis, "Approved Loan Amount")
    repayments_received = get_value(kpis, "Repayments Received")
    outstanding_amount = get_value(kpis, "Outstanding Amount")
    overdue_loans = get_value(kpis, "Overdue Loans")
    overdue_percentage = get_value(kpis, "Overdue Percentage")
    loans_in_repayment = get_value(kpis, "Loans in Repayment")

    loan_lines = []

    for row in loan_rows:

        category = get_value(
            row,
            "Loan_Type",
            "Loan Type",
            "Loan_Category",
            "Loan Category",
            default="Unknown"
        )

        count = get_value(
            row,
            "Total_Loans",
            "Total Loans"
        )

        amount = get_value(
            row,
            "Total_Loan_Amount",
            "Total Loan Amount"
        )

        loan_lines.append(
            f"- {category}: {format_count(count)} loans; "
            f"loan amount {format_currency(amount)}."
        )

    if not loan_lines:
        loan_lines.append("- Loan category details are unavailable.")

    risk_lines = []
    valid_risk_rows = []

    for row in risk_rows:

        amount = get_value(
            row,
            "Outstanding_Amount",
            "Outstanding Amount"
        )

        category = get_value(
            row,
            "Risk_Category",
            "Risk Category",
            default="Unknown"
        )

        records = get_value(
            row,
            "Total_Records",
            "Total Records"
        )

        valid_risk_rows.append({
            "category": category,
            "amount": safe_number(amount),
            "records": records
        })

    valid_risk_rows.sort(
        key=lambda item: (
            item["amount"] is not None,
            item["amount"] if item["amount"] is not None else -1
        ),
        reverse=True
    )

    for row in valid_risk_rows:

        risk_lines.append(
            f"- {row['category']}: "
            f"{format_count(row['records'])} records; "
            f"outstanding amount {format_currency(row['amount'])}."
        )

    if not risk_lines:
        risk_lines.append("- Risk category details are unavailable.")

    highest_risk = valid_risk_rows[0] if valid_risk_rows else None

    summary = f"""
# Executive Summary

## 1. Overall Financial Performance

- Total customers: {format_count(total_customers)}
- Total loans: {format_count(total_loans)}
- Approved loans: {format_count(approved_loans)}
- Pending loans: {format_count(pending_loans)}
- Rejected loans: {format_count(rejected_loans)}
- Total loan amount: {format_currency(total_loan_amount)}
- Approved loan amount: {format_currency(approved_loan_amount)}
- Repayments received: {format_currency(repayments_received)}
- Outstanding amount: {format_currency(outstanding_amount)}

## 2. Loan Portfolio Overview

{chr(10).join(loan_lines)}

## 3. Repayment Performance

- Overdue loans: {format_count(overdue_loans)}
- Overdue percentage: {format_percentage(overdue_percentage)}
- Loans in repayment: {format_count(loans_in_repayment)}
- Repayments received: {format_currency(repayments_received)}
- Outstanding amount: {format_currency(outstanding_amount)}

## 4. Risk Overview

{chr(10).join(risk_lines)}
"""

    if highest_risk:
        summary += (
            f"\nHighest outstanding risk category: "
            f"{highest_risk['category']} - "
            f"{format_currency(highest_risk['amount'])}.\n"
        )

    summary += """
## 5. Business Recommendations

1. Prioritise overdue loan follow-ups.
2. Monitor high outstanding risk categories.
3. Strengthen loan portfolio monitoring.
4. Improve customer repayment support.
5. Maintain accurate financial records.

## Management Note

This report uses Python-calculated workbook summaries.
The dataset is synthetic training data. All recommendations
require management review.
"""

    return summary.strip()


# --------------------------------------------------
# 6. LOAN TYPE TOTAL CALCULATION
# --------------------------------------------------

def calculate_loan_type_totals(financial_data):

    financial_data = normalize_financial_data(financial_data)

    # Try existing summary first

    summary_rows = get_records(
        financial_data,
        "Loan Type Summary",
        "loan_type_summary",
        "Loan Category Summary",
        "loan_category_summary"
    )

    totals = {}

    for row in summary_rows:

        loan_type = get_value(
            row,
            "Loan_Type",
            "Loan Type",
            "Loan_Category",
            "Loan Category"
        )

        amount = safe_number(
            get_value(
                row,
                "Total_Loan_Amount",
                "Total Loan Amount",
                "Loan_Amount",
                "Loan Amount"
            )
        )

        if loan_type is not None and amount is not None:
            totals[str(loan_type)] = amount

    if totals:
        return totals

    # If summary is not available, use raw loan applications

    loan_records = get_records(
        financial_data,
        "Loan_Applications",
        "loan_applications",
        "Loan Applications",
        "Loan Applications Data",
        "loan_application_records"
    )

    for row in loan_records:

        loan_type = get_value(
            row,
            "Loan_Type",
            "Loan Type"
        )

        loan_amount = safe_number(
            get_value(
                row,
                "Loan_Amount",
                "Loan Amount"
            )
        )

        if loan_type is None or loan_amount is None:
            continue

        loan_type = str(loan_type).strip()

        if not loan_type:
            continue

        totals[loan_type] = (
            totals.get(loan_type, 0) + loan_amount
        )

    return totals


# --------------------------------------------------
# 7. INSTANT ANSWERS FOR COMMON QUESTIONS
# --------------------------------------------------

def get_instant_financial_answer(question, financial_data):

    financial_data = normalize_financial_data(financial_data)

    kpis = get_kpis(financial_data)

    q = str(question).casefold().strip()

    # Loan type with highest total loan amount

    asks_loan_type = (
        ("loan type" in q or "loan category" in q)
        and any(word in q for word in [
            "highest", "largest", "maximum", "most"
        ])
        and any(word in q for word in [
            "amount", "value", "loan"
        ])
    )

    if asks_loan_type:

        totals = calculate_loan_type_totals(financial_data)

        if totals:

            ranked = sorted(
                totals.items(),
                key=lambda item: item[1],
                reverse=True
            )

            lines = [
                "**Total loan amount by loan type:**"
            ]

            for category, amount in ranked:

                lines.append(
                    f"- {category}: {format_currency(amount)}"
                )

            highest_type, highest_amount = ranked[0]

            lines.append(
                f"\n**Highest:** {highest_type} "
                f"with {format_currency(highest_amount)}."
            )

            return "\n".join(lines)

        return (
            "Loan type and loan amount records are not available "
            "in the supplied financial data. Please verify that "
            "the Loan_Applications sheet is included in the "
            "financial data passed to the AI assistant."
        )

    # Total loan count

    asks_loan_count = (
        "total loan amount" not in q
        and "loan amount" not in q
        and "outstanding" not in q
        and (
            re.search(r"\btotal\s+loans?\b", q)
            or re.search(r"\bhow many loans?\b", q)
            or re.search(r"\bnumber of loans?\b", q)
            or re.search(r"\bloan count\b", q)
        )
    )

    if asks_loan_count:

        value = get_value(kpis, "Total Loans")

        if value is not None:
            return (
                f"The total number of loans is "
                f"{format_count(value)}."
            )

    # Total customers

    if (
        "total customers" in q
        or "how many customers" in q
        or "number of customers" in q
    ):

        value = get_value(kpis, "Total Customers")

        if value is not None:
            return (
                f"The total number of customers is "
                f"{format_count(value)}."
            )

    # Total loan amount

    if (
        "total loan amount" in q
        or "total amount of loans" in q
    ):

        value = get_value(kpis, "Total Loan Amount")

        if value is not None:
            return (
                f"The total loan amount is "
                f"{format_currency(value)}."
            )

    # Outstanding amount

    if (
        "total outstanding" in q
        or "overall outstanding" in q
        or "outstanding amount" in q
    ) and "risk category" not in q and "branch" not in q:

        value = get_value(kpis, "Outstanding Amount")

        if value is not None:
            return (
                f"The total outstanding amount is "
                f"{format_currency(value)}."
            )

    # Repayments received

    if (
        "repayments received" in q
        or "total repayment received" in q
        or "amount repaid" in q
    ):

        value = get_value(kpis, "Repayments Received")

        if value is not None:
            return (
                f"The total repayments received are "
                f"{format_currency(value)}."
            )

    # Overdue loan count

    if (
        "overdue" in q
        and any(word in q for word in [
            "how many", "number of", "count", "total"
        ])
        and "percentage" not in q
    ):

        value = get_value(kpis, "Overdue Loans")

        if value is not None:
            return (
                f"The number of overdue loans is "
                f"{format_count(value)}."
            )

    # Overdue percentage

    if (
        "overdue percentage" in q
        or "overdue rate" in q
        or "percentage of overdue" in q
    ):

        value = get_value(kpis, "Overdue Percentage")

        if value is not None:
            return (
                f"The overdue percentage is "
                f"{format_percentage(value)}."
            )

    # Risk category comparison

    if "risk" in q and "outstanding" in q:

        rows = get_records(
            financial_data,
            "Risk Summary",
            "risk_summary"
        )

        ranked = []

        for row in rows:

            amount = safe_number(
                get_value(
                    row,
                    "Outstanding_Amount",
                    "Outstanding Amount"
                )
            )

            category = get_value(
                row,
                "Risk_Category",
                "Risk Category",
                default="Unknown"
            )

            if amount is not None:
                ranked.append({
                    "category": category,
                    "amount": amount
                })

        ranked.sort(
            key=lambda item: item["amount"],
            reverse=True
        )

        if ranked:

            lines = [
                "**Outstanding amount by risk category:**"
            ]

            for item in ranked:
                lines.append(
                    f"- {item['category']}: "
                    f"{format_currency(item['amount'])}"
                )

            lines.append(
                f"\n**Highest:** {ranked[0]['category']} "
                f"with {format_currency(ranked[0]['amount'])}."
            )

            return "\n".join(lines)

    # Branch with highest outstanding amount

    if "branch" in q and "outstanding" in q:

        rows = get_records(
            financial_data,
            "Branch Summary",
            "branch_summary"
        )

        ranked = []

        for row in rows:

            amount = safe_number(
                get_value(
                    row,
                    "Outstanding_Amount",
                    "Outstanding Amount"
                )
            )

            branch = get_value(
                row,
                "Branch_Name",
                "Branch Name",
                default="Unknown"
            )

            if amount is not None:
                ranked.append({
                    "branch": branch,
                    "amount": amount
                })

        ranked.sort(
            key=lambda item: item["amount"],
            reverse=True
        )

        if ranked:
            return (
                f"The branch with the highest outstanding "
                f"amount is {ranked[0]['branch']}, with "
                f"{format_currency(ranked[0]['amount'])}."
            )

    return None


# --------------------------------------------------
# 8. FINANCIAL AI ASSISTANT
# --------------------------------------------------

def ask_financial_ai(question, financial_data):

    financial_data = normalize_financial_data(financial_data)

    instant_answer = get_instant_financial_answer(
        question,
        financial_data
    )

    if instant_answer:
        return instant_answer

    prompt = f"""
You are FINSIGHT 360, a professional banking
financial assistant.

Answer the manager's question using ONLY the
supplied Python-calculated financial data.

STRICT RULES:

- Never invent financial figures.
- Never guess missing values.
- Never create loan types or risk categories.
- Never use external example data.
- Never replace actual dataset categories with other names.
- Never invent causes.
- Use overall KPI values for overall questions.
- Copy figures exactly from supplied data.
- If information is missing, say:
  Not available in the supplied data.
- Risk categories are simplified project indicators.
- Use Indian Rupees (₹) for monetary figures.
- Give a direct and concise answer.

FINANCIAL DATA:

{json_context(financial_data)}

MANAGER QUESTION:

{question}

Give a concise professional answer.
"""

    return call_ollama(
        prompt,
        timeout=120,
        max_tokens=220
    )


# --------------------------------------------------
# 9. EVIDENCE-BASED INSIGHTS
# --------------------------------------------------

def explain_insights(insights, financial_data):

    financial_data = normalize_financial_data(
        financial_data
    )

    prompt = f"""
You are a banking management analyst.

Explain these Python-calculated observations.

For each observation:

1. Explain business relevance.
2. Suggest an investigation.
3. Separate facts from possible explanations.

RULES:

- Do not invent figures.
- Do not invent causes.
- Use only supplied information.
- Give practical recommendations.
- Keep the explanation concise.

OBSERVATIONS:

{json_context(insights)}

FINANCIAL CONTEXT:

{json_context(financial_data)}
"""

    return call_ollama(
        prompt,
        timeout=120,
        max_tokens=220
    )


# --------------------------------------------------
# 10. ANOMALY EXPLANATION
# --------------------------------------------------

def explain_anomalies(anomalies):

    prompt = f"""
You are a banking data-quality analyst.

Explain these Python-detected data-quality flags.

RULES:

- A flag is not proof of fraud.
- A flag is not proof of misconduct or default.
- Do not invent facts.
- Explain why human review may be necessary.
- Use only supplied information.
- Keep the answer concise.

FLAGS:

{json_context(anomalies)}
"""

    return call_ollama(
        prompt,
        timeout=120,
        max_tokens=200
    )


# --------------------------------------------------
# 11. WHAT-IF SCENARIO
# --------------------------------------------------

def explain_scenario(scenario):

    prompt = f"""
You are a banking financial analyst.

Explain this hypothetical financial scenario.

RULES:

- This is not a forecast or guarantee.
- Use only supplied calculated values.
- Do not invent figures.
- Explain possible business impact.
- Separate assumptions from facts.
- Keep the answer concise.

SCENARIO:

{json_context(scenario)}
"""

    return call_ollama(
        prompt,
        timeout=120,
        max_tokens=200
    )


# --------------------------------------------------
# 12. WORKBOOK COMPARISON
# --------------------------------------------------

def explain_comparison(comparison_rows):

    prompt = f"""
You are a banking financial analyst.

Explain differences between two uploaded
financial workbooks.

RULES:

- Do not assume they are consecutive months.
- Do not invent reasons.
- Do not calculate additional metrics.
- Explain differences descriptively.
- Do not claim causation.
- Use only supplied comparison data.
- Keep the answer concise.

COMPARISON:

{json_context(comparison_rows)}
"""

    return call_ollama(
        prompt,
        timeout=120,
        max_tokens=220
    )
