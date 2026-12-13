
from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape

from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT


def format_indian_currency(value):

    try:
        number = int(round(float(value)))
    except Exception:
        return str(value)

    sign = "-" if number < 0 else ""
    number_text = str(abs(number))

    if len(number_text) <= 3:
        return sign + number_text

    last_three = number_text[-3:]
    remaining = number_text[:-3]
    parts = []

    while len(remaining) > 2:
        parts.insert(0, remaining[-2:])
        remaining = remaining[:-2]

    if remaining:
        parts.insert(0, remaining)

    return sign + ",".join(parts + [last_three])


def table_rows(df):

    if df is None or df.empty:
        return [["No records available"]]

    return df.head(100).fillna("").values.tolist()


def add_word_table(doc, headers, rows):

    table = doc.add_table(
        rows=1,
        cols=len(headers)
    )

    table.style = "Light Shading Accent 1"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    for cell, value in zip(table.rows[0].cells, headers):
        cell.text = str(value)

    for row in rows:

        cells = table.add_row().cells

        for cell, value in zip(cells, row):

            if isinstance(value, float):
                cell.text = f"{value:,.2f}"
            else:
                cell.text = str(value)

    return table


def build_management_report(
    kpis,
    loan_category_summary,
    risk_summary,
    branch_summary,
    ai_summary,
    insights=None,
    anomalies=None,
    reporting_period="Not specified"
):

    doc = Document()

    section = doc.sections[0]
    section.top_margin = Inches(0.65)
    section.bottom_margin = Inches(0.65)

    normal = doc.styles["Normal"]
    normal.font.name = "Aptos"
    normal.font.size = Pt(10)

    title = doc.add_heading("FINSIGHT 360", 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    subtitle = doc.add_paragraph(
        "Banking & Financial Risk Analytics — Management Report"
    )
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph(
        f"Reporting period: {reporting_period}"
    )

    doc.add_paragraph(
        f"Generated on: {datetime.now().strftime('%d %B %Y, %H:%M')}"
    )

    doc.add_paragraph(
        "Data note: This project uses synthetic training data."
    )

    doc.add_heading("1. Executive Summary", level=1)
    doc.add_paragraph(
        ai_summary or "AI summary was not generated."
    )

    doc.add_heading("2. Financial KPI Overview", level=1)

    kpi_rows = []

    for key, value in kpis.items():

        if "Amount" in key or "Received" in key or "Due" in key:
            value = format_indian_currency(value)

        kpi_rows.append([key, value])

    add_word_table(
        doc,
        ["Metric", "Calculated Value"],
        kpi_rows
    )

    doc.add_heading("3. Loan Portfolio Overview", level=1)

    add_word_table(
        doc,
        list(loan_category_summary.columns),
        table_rows(loan_category_summary)
    )

    doc.add_heading("4. Branch Performance", level=1)

    add_word_table(
        doc,
        list(branch_summary.columns),
        table_rows(branch_summary)
    )

    doc.add_heading("5. Risk Observations", level=1)

    add_word_table(
        doc,
        list(risk_summary.columns),
        table_rows(risk_summary)
    )

    doc.add_heading(
        "6. Evidence-based Insights and Recommendations",
        level=1
    )

    for index, item in enumerate(insights or [], 1):

        doc.add_paragraph(
            f"Observation {index}: {item['observation']}"
        )

        doc.add_paragraph(
            f"Suggested review: {item['recommendation']}"
        )

    doc.add_heading("7. Data-quality Flags", level=1)

    if anomalies:

        add_word_table(
            doc,
            ["Sheet", "Flag", "Count"],
            [
                [
                    item.get("sheet"),
                    item.get("issue"),
                    item.get("count")
                ]
                for item in anomalies
            ]
        )

    else:
        doc.add_paragraph(
            "No configured anomaly rules were triggered."
        )

    doc.add_heading("8. Methodology", level=1)

    doc.add_paragraph(
        "Python and Pandas calculate all numerical indicators. "
        "Loan-level values are aggregated separately from "
        "repayment-record-level values to avoid double counting."
    )

    doc.add_paragraph(
        "Overdue loans are distinct Loan_ID values with at least "
        "one Calculated_Payment_Status equal to Overdue. "
        "Overdue percentage uses distinct overdue loans divided "
        "by distinct loans in repayment history."
    )

    doc.add_paragraph(
        "Repayments received and outstanding amounts are summed "
        "from repayment records. Loan amounts are calculated "
        "from Loan_Applications."
    )

    doc.add_heading(
        "9. Limitations and Management Review",
        level=1
    )

    doc.add_paragraph(
        "The workbook contains synthetic training data. "
        "Risk categories are simplified project indicators, "
        "not official credit-risk grades or regulatory classifications. "
        "An anomaly flag is not proof of fraud, misconduct or default. "
        "AI-generated explanations require human review. "
        "The application does not make automated loan approval "
        "or rejection decisions."
    )

    buffer = BytesIO()
    doc.save(buffer)
    buffer.seek(0)

    return buffer.getvalue()


def build_pdf_management_report(
    kpis,
    loan_category_summary,
    risk_summary,
    branch_summary,
    ai_summary,
    insights=None,
    anomalies=None,
    reporting_period="Not specified"
):

    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER
    from reportlab.lib.pagesizes import A4, landscape
    from reportlab.lib.styles import (
        getSampleStyleSheet,
        ParagraphStyle
    )
    from reportlab.lib.units import mm
    from reportlab.platypus import (
        SimpleDocTemplate,
        Paragraph,
        Spacer,
        Table,
        TableStyle
    )

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        rightMargin=12 * mm,
        leftMargin=12 * mm,
        topMargin=12 * mm,
        bottomMargin=12 * mm
    )

    styles = getSampleStyleSheet()

    styles.add(
        ParagraphStyle(
            name="CenterTitle",
            parent=styles["Title"],
            alignment=TA_CENTER,
            textColor=colors.HexColor("#17365D")
        )
    )

    story = [
        Paragraph("FINSIGHT 360", styles["CenterTitle"]),
        Paragraph(
            "Banking & Financial Risk Analytics — Management Report",
            styles["Heading2"]
        ),
        Paragraph(
            f"Reporting period: {escape(str(reporting_period))}",
            styles["Normal"]
        ),
        Paragraph(
            f"Generated: {datetime.now().strftime('%d %B %Y, %H:%M')}",
            styles["Normal"]
        ),
        Paragraph(
            "Synthetic training data — management review required.",
            styles["Italic"]
        ),
        Spacer(1, 8)
    ]

    def add_pdf_table(title, headers, rows):

        story.append(
            Paragraph(title, styles["Heading2"])
        )

        table_data = [
            [str(value) for value in headers]
        ]

        for row in rows:
            table_data.append([
                str(value) for value in row
            ])

        table = Table(
            table_data,
            repeatRows=1,
            hAlign="LEFT"
        )

        table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0),
                 colors.HexColor("#17365D")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 7),
                ("GRID", (0, 0), (-1, -1), 0.35, colors.grey),
                ("VALIGN", (0, 0), (-1, -1), "TOP")
            ])
        )

        story.extend([table, Spacer(1, 8)])

    story.append(
        Paragraph("1. Executive Summary", styles["Heading2"])
    )

    safe_summary = escape(
        ai_summary or "AI summary was not generated."
    ).replace("\n", "<br/>")

    story.append(
        Paragraph(safe_summary, styles["BodyText"])
    )

    story.append(Spacer(1, 8))

    kpi_rows = []

    for key, value in kpis.items():

        if "Amount" in key or "Received" in key or "Due" in key:
            value = format_indian_currency(value)

        kpi_rows.append([key, value])

    add_pdf_table(
        "2. Financial KPI Overview",
        ["Metric", "Calculated Value"],
        kpi_rows
    )

    add_pdf_table(
        "3. Loan Portfolio Overview",
        list(loan_category_summary.columns),
        table_rows(loan_category_summary)
    )

    add_pdf_table(
        "4. Branch Performance",
        list(branch_summary.columns),
        table_rows(branch_summary)
    )

    add_pdf_table(
        "5. Risk Observations",
        list(risk_summary.columns),
        table_rows(risk_summary)
    )

    story.append(
        Paragraph(
            "6. Evidence-based Insights and Recommendations",
            styles["Heading2"]
        )
    )

    for index, item in enumerate(insights or [], 1):

        story.append(
            Paragraph(
                f"{index}. {escape(item['observation'])} "
                f"Suggested review: {escape(item['recommendation'])}",
                styles["BodyText"]
            )
        )

    story.append(Spacer(1, 6))

    add_pdf_table(
        "7. Data-quality Flags",
        ["Sheet", "Flag", "Count"],
        [
            [
                item.get("sheet"),
                item.get("issue"),
                item.get("count")
            ]
            for item in (anomalies or [])
        ] or [["—", "No configured flags", "—"]]
    )

    story.append(
        Paragraph(
            "8. Methodology and Limitations",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            "Python/Pandas is the source of truth for calculations. "
            "Loan-level and repayment-level measures are aggregated "
            "separately to avoid double counting. Overdue loans are "
            "distinct Loan_ID values with at least one overdue "
            "repayment record. Risk categories are simplified project "
            "indicators, not official credit grades. Anomaly flags "
            "are not proof of fraud or default. AI output requires "
            "human review. The workbook uses synthetic training data.",
            styles["BodyText"]
        )
    )

    doc.build(story)
    buffer.seek(0)

    return buffer.getvalue()
