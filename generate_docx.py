"""Generate TEAM_6_DELIVERABLE.docx from structured content."""

from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

doc = Document()

# ── Page margins ─────────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin   = Cm(2.5)
    section.right_margin  = Cm(2.5)

# ── Style helpers ─────────────────────────────────────────────────────────────
BLUE  = RGBColor(0x1F, 0x49, 0x7D)
DARK  = RGBColor(0x2E, 0x2E, 0x2E)
GREEN = RGBColor(0x10, 0x7C, 0x10)
HEAD_BG = "1F497D"   # hex for table header fill

def add_heading(text, level=1):
    p = doc.add_heading(text, level=level)
    for run in p.runs:
        run.font.color.rgb = BLUE
        run.font.bold = True
    return p

def add_para(text, bold=False, italic=False, color=None, size=10):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size   = Pt(size)
    run.font.bold   = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = color
    p.paragraph_format.space_after = Pt(4)
    return p

def add_code(text):
    p = doc.add_paragraph()
    p.style = doc.styles['No Spacing']
    run = p.add_run(text)
    run.font.name = 'Courier New'
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor(0x2D, 0x2D, 0x2D)
    shading = OxmlElement('w:shd')
    shading.set(qn('w:val'),   'clear')
    shading.set(qn('w:color'), 'auto')
    shading.set(qn('w:fill'),  'F0F0F0')
    p._p.get_or_add_pPr().append(shading)
    p.paragraph_format.space_after = Pt(2)
    return p

def shade_cell(cell, hex_color):
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd  = OxmlElement('w:shd')
    shd.set(qn('w:val'),   'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'),  hex_color)
    tcPr.append(shd)

def add_table(headers, rows, header_bg=HEAD_BG):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = h
        shade_cell(hdr[i], header_bg)
        for run in hdr[i].paragraphs[0].runs:
            run.font.bold  = True
            run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            run.font.size  = Pt(9)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = str(val)
            cells[i].paragraphs[0].runs[0].font.size = Pt(9)
    doc.add_paragraph()
    return t

def add_blockquote(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.italic = True
    run.font.size   = Pt(10)
    run.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
    p.paragraph_format.left_indent  = Inches(0.4)
    p.paragraph_format.space_after  = Pt(6)
    return p

def add_bullet(text, level=0):
    p = doc.add_paragraph(style='List Bullet')
    run = p.add_run(text)
    run.font.size = Pt(10)
    p.paragraph_format.left_indent = Inches(0.25 * (level + 1))
    return p

# ═════════════════════════════════════════════════════════════════════════════
# COVER
# ═════════════════════════════════════════════════════════════════════════════
title_p = doc.add_paragraph()
title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title_p.add_run("TEAM 6 — AI & INTELLIGENT ENTERPRISE ASSISTANT")
r.font.size  = Pt(20)
r.font.bold  = True
r.font.color.rgb = BLUE

doc.add_paragraph()
for line in [
    "Smart Mobility Intelligence Platform",
    "Enterprise Big Data & AI Ecosystem Simulation",
    "Universidad Panamericana — Datos Masivos 2026",
]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(line)
    run.font.size  = Pt(13)
    run.font.color.rgb = DARK

doc.add_paragraph()
add_table(
    ["Field", "Value"],
    [
        ["Team Members",     "Pablo · Cano · Atzin · Vale"],
        ["Role",             "AI & Intelligent Enterprise Assistant Team"],
        ["Dataset",          "NYC Yellow Taxi Trip Data 2015"],
        ["Submission Date",  "May 26, 2026"],
        ["Status",           "COMPLETE — All 6 required questions answered"],
        ["OCI Namespace",    "axz6vs6cibbb"],
        ["OCI Region",       "mx-queretaro-1 (Querétaro, Mexico)"],
    ],
    header_bg="2E6DA4"
)
doc.add_page_break()

# ═════════════════════════════════════════════════════════════════════════════
# 1. EXECUTIVE SUMMARY
# ═════════════════════════════════════════════════════════════════════════════
add_heading("1. Executive Summary", 1)
add_para(
    "Team 6 designed and implemented a Semantic RAG (Retrieval-Augmented Generation) Enterprise "
    "Assistant for the Smart Mobility Intelligence Platform. The system translates natural language "
    "questions — in both English and Spanish — into precise SQL queries executed against NYC Yellow "
    "Taxi Gold-layer datasets stored in Oracle Cloud Infrastructure (OCI) Object Storage."
)
add_para("The assistant delivers real-time, data-backed executive answers by combining:", bold=True)
add_bullet("Semantic intent retrieval using sentence-transformers and FAISS vector search")
add_bullet("In-memory SQL analytics via DuckDB over Gold-layer Parquet files")
add_bullet("Template-based executive response generation with bilingual support")
doc.add_paragraph()
add_para(
    "All six questions specified by Team 1 are answered with actual numbers sourced from the live "
    "OCI data lake. Total revenue processed: $192,405,129.78 across 12.7 million trips in January 2015.",
    bold=True, color=GREEN
)

# ═════════════════════════════════════════════════════════════════════════════
# 2. TEAM MISSION
# ═════════════════════════════════════════════════════════════════════════════
add_heading("2. Team Mission", 1)
add_para(
    "Team 6's mission within the broader enterprise ecosystem is to serve as the intelligent query "
    "interface between business stakeholders and the curated data lake. While Teams 1–5 handle "
    "ingestion, transformation, governance, and storage, Team 6 converts that infrastructure into "
    "actionable business intelligence accessible in plain language."
)
add_blockquote('"Questions in, answers out — no SQL knowledge required."')
add_para("Design principles enforced by the system:", bold=True)
add_bullet("Zero training from scratch — uses pre-trained embeddings, not a custom LLM")
add_bullet("Real data only — schema discovered at runtime from OCI; no hardcoded columns")
add_bullet("Graceful degradation — FAISS → TF-IDF fallback; Ollama → template fallback")
add_bullet("Bilingual parity — Spanish queries receive identical analytical depth as English")

# ═════════════════════════════════════════════════════════════════════════════
# 3. DATASET JUSTIFICATION
# ═════════════════════════════════════════════════════════════════════════════
add_heading("3. Dataset Justification", 1)
add_table(
    ["Criterion", "NYC Yellow Taxi 2015", "Justification"],
    [
        ["Volume",           "12.7M trips / month",                       "Representative enterprise-scale dataset"],
        ["Variety",          "Geospatial, temporal, financial, categorical","Exercises all analytical dimensions"],
        ["Veracity",         "10,042 anomalies flagged",                  "Enables real anomaly detection validation"],
        ["Velocity",         "Hourly & daily time-series",                "Supports demand forecasting use cases"],
        ["Business relevance","Revenue, zones, demand peaks",             "Maps directly to executive KPIs"],
        ["Availability",     "OCI Object Storage (curated Gold layer)",   "Production-grade lakehouse architecture"],
    ]
)

# ═════════════════════════════════════════════════════════════════════════════
# 4. ALIGNMENT WITH REQUIREMENTS
# ═════════════════════════════════════════════════════════════════════════════
add_heading("4. Alignment with Requirements", 1)
add_table(
    ["Requirement (Team 1 Specification)", "Team 6 Implementation", "Status"],
    [
        ["Answer Q1: Highest revenue zones",   "zone_performance → TOP 10 by total_revenue",        "DONE"],
        ["Answer Q2: Peak demand hours",        "hourly_demand → ORDER BY total_trips DESC",          "DONE"],
        ["Answer Q3: Abnormal trips",           "anomaly_candidates → GROUP BY anomaly_reason",       "DONE"],
        ["Answer Q4: Highest revenue days",     "daily_revenue → ORDER BY total_revenue DESC",        "DONE"],
        ["Answer Q5: Daily revenue trends",     "daily_revenue → ORDER BY trip_date ASC",             "DONE"],
        ["Answer Q6: Spanish query support",    "Bilingual intent indexing (60 phrases)",             "DONE"],
        ["Use Gold-layer data",                 "OCI curated/ prefix, Parquet format",               "DONE"],
        ["No LLM training from scratch",        "sentence-transformers (pre-trained) + templates",    "DONE"],
        ["Real data, real numbers",             "Runtime schema discovery from OCI",                  "DONE"],
        ["Error handling & fallbacks",          "TF-IDF fallback, template fallback",                 "DONE"],
    ]
)

# ═════════════════════════════════════════════════════════════════════════════
# 5. SEMANTIC RAG ARCHITECTURE
# ═════════════════════════════════════════════════════════════════════════════
add_heading("5. Semantic RAG Architecture", 1)
add_para("The system is composed of three layers:", bold=True)

arch = [
    ("LAYER 1: RETRIEVAL — SemanticRetriever",
     "Encodes the user question using sentence-transformers (all-MiniLM-L6-v2, 384 dimensions). "
     "Searches 60 indexed intent phrases via FAISS cosine similarity. Returns matched intent ID, "
     "confidence score, and SQL template."),
    ("LAYER 2: EXECUTION — LakehouseQueryEngine",
     "Runs the SQL template against DuckDB (in-memory), which registers 4 Gold Parquet files as "
     "SQL views: daily_revenue, hourly_demand, zone_performance, anomaly_candidates. Returns a "
     "pandas DataFrame with real results."),
    ("LAYER 3: GENERATION — AnswerGenerator",
     "Formats the DataFrame into an executive answer. Primary: Ollama local LLM (auto-detected). "
     "Fallback: deterministic templates with real numbers embedded — always works."),
]
for title, desc in arch:
    add_para(title, bold=True)
    add_para(desc)
    doc.add_paragraph()

add_para("Data Flow:", bold=True)
for line in [
    "OCI Object Storage  (axz6vs6cibbb / smart-mobility-data-lake)",
    "  └─ curated/",
    "       ├─ daily_revenue/       *.parquet  →  DuckDB VIEW daily_revenue",
    "       ├─ hourly_demand/       *.parquet  →  DuckDB VIEW hourly_demand",
    "       ├─ zone_performance/    *.parquet  →  DuckDB VIEW zone_performance",
    "       └─ anomaly_candidates/  *.parquet  →  DuckDB VIEW anomaly_candidates",
]:
    add_code(line)

# ═════════════════════════════════════════════════════════════════════════════
# 6. TECHNOLOGY STACK
# ═════════════════════════════════════════════════════════════════════════════
add_heading("6. Technology Stack", 1)
add_table(
    ["Component", "Technology", "Version", "Purpose"],
    [
        ["Semantic Embeddings",  "sentence-transformers", "5.5.1",  "Encode questions & intent phrases"],
        ["Embedding Model",      "all-MiniLM-L6-v2",      "—",      "384-dim dense vectors"],
        ["Vector Search",        "FAISS (faiss-cpu)",      "1.14.2", "Cosine similarity over intent index"],
        ["SQL Engine",           "DuckDB",                 "1.5.3",  "In-memory analytics over Parquet"],
        ["Data Layer",           "Apache Parquet (Snappy)","pyarrow 24.0.0", "Columnar storage from OCI"],
        ["DataFrame",            "pandas",                 "3.0.3",  "Result manipulation & display"],
        ["Numerics",             "NumPy",                  "2.4.6",  "Vector normalization"],
        ["Cloud Storage",        "OCI Python SDK",         "2.175.0","Object Storage download"],
        ["ML Fallback",          "scikit-learn TF-IDF",   "1.8.0",  "Retriever fallback"],
        ["Runtime",              "Python",                 "3.14",   "Base runtime (venv)"],
    ]
)

# ═════════════════════════════════════════════════════════════════════════════
# 7. GOLD DATASET SCHEMAS
# ═════════════════════════════════════════════════════════════════════════════
add_heading("7. Gold Dataset Schemas", 1)
add_para("Schemas discovered at runtime from OCI bucket smart-mobility-data-lake, prefix curated/.")

# 7.1
add_heading("7.1 daily_revenue", 2)
add_para("Shape: 31 rows × 5 columns (one row per day, January 2015)")
add_table(
    ["Column", "Type", "Sample Value", "Description"],
    [
        ["trip_date",      "object",  "2015-01-01",   "Calendar date"],
        ["total_trips",    "int64",   "381,384",       "Number of trips on that day"],
        ["total_revenue",  "float64", "5,838,786.86",  "Total fare revenue (USD)"],
        ["avg_fare",       "float64", "12.71",          "Average fare per trip (USD)"],
        ["avg_distance",   "float64", "3.24",           "Average trip distance (miles)"],
    ]
)

# 7.2
add_heading("7.2 hourly_demand", 2)
add_para("Shape: 24 rows × 4 columns (one row per hour, aggregated)")
add_table(
    ["Column", "Type", "Sample Value", "Description"],
    [
        ["pickup_hour",    "int32",   "0",              "Hour of day (0–23)"],
        ["total_trips",    "int64",   "469,135",         "Total trips at that hour"],
        ["avg_distance",   "float64", "3.25",            "Average trip distance (miles)"],
        ["total_revenue",  "float64", "7,428,470.13",    "Total revenue at that hour (USD)"],
    ]
)

# 7.3
add_heading("7.3 zone_performance", 2)
add_para("Shape: 2,544 rows × 6 columns (one row per rounded coordinate cell)")
add_table(
    ["Column", "Type", "Sample Value", "Description"],
    [
        ["pickup_lat_round",    "float64", "40.76",          "Pickup latitude (2 decimal places)"],
        ["pickup_lon_round",    "float64", "-73.97",          "Pickup longitude (2 decimal places)"],
        ["total_trips",         "int64",   "779,485",          "Trips originating from this zone"],
        ["total_revenue",       "float64", "10,069,548.38",    "Revenue from this zone (USD)"],
        ["avg_trip_distance",   "float64", "2.27",             "Average trip distance (miles)"],
        ["avg_fare",            "float64", "10.31",            "Average fare (USD)"],
    ]
)

# 7.4
add_heading("7.4 anomaly_candidates", 2)
add_para("Shape: 10,042 rows × 11 columns (individual anomalous trip records)")
add_table(
    ["Column", "Type", "Sample Value", "Description"],
    [
        ["pickup_datetime",   "datetime64[ns]", "2015-01-15 14:00:57", "Trip start timestamp"],
        ["dropoff_datetime",  "datetime64[ns]", "2015-01-16 13:47:27", "Trip end timestamp"],
        ["trip_distance",     "float64",        "0.95",                 "Distance in miles"],
        ["total_amount",      "float64",        "7.80",                 "Total charge (USD)"],
        ["duration_minutes",  "float64",        "1,426.5",              "Trip duration in minutes"],
        ["passenger_count",   "int32",          "1",                    "Number of passengers"],
        ["pickup_latitude",   "float64",        "40.755806",            "Pickup GPS latitude"],
        ["pickup_longitude",  "float64",        "-73.990692",           "Pickup GPS longitude"],
        ["dropoff_latitude",  "float64",        "40.750580",            "Dropoff GPS latitude"],
        ["dropoff_longitude", "float64",        "-73.974998",           "Dropoff GPS longitude"],
        ["anomaly_reason",    "str",            "DURATION_TOO_LONG",    "Anomaly classification label"],
    ]
)

# ═════════════════════════════════════════════════════════════════════════════
# 8. BUSINESS INTENT CATALOG
# ═════════════════════════════════════════════════════════════════════════════
add_heading("8. Business Intent Catalog", 1)
add_para(
    "The retriever indexes 6 business intents with 10 phrases each (60 total), "
    "covering English and Spanish."
)
add_table(
    ["Intent ID", "Business Question", "Dataset", "SQL Output"],
    [
        ["zone_revenue",      "Which zones generate highest revenue?",   "zone_performance",   "TOP 10 zones by total_revenue"],
        ["hourly_demand",     "At what hours does demand peak?",         "hourly_demand",       "24 hours sorted by total_trips"],
        ["anomalies",         "Which trips are abnormal?",               "anomaly_candidates",  "Anomaly breakdown by type"],
        ["top_revenue_days",  "What days earn the most?",                "daily_revenue",       "TOP 10 days by total_revenue"],
        ["daily_trend",       "Show daily revenue trends",               "daily_revenue",       "31 days sorted by date"],
        ["zone_money_es",     "Spanish zone revenue queries",            "zone_performance",    "Same as zone_revenue"],
    ]
)
add_para("Sample SQL — Zone Revenue:", bold=True)
for line in [
    "SELECT",
    "    pickup_lat_round   AS latitude,",
    "    pickup_lon_round   AS longitude,",
    "    total_trips,",
    "    ROUND(total_revenue, 2)       AS total_revenue_usd,",
    "    ROUND(avg_fare, 2)            AS avg_fare_usd,",
    "    ROUND(avg_trip_distance, 2)   AS avg_distance_miles",
    "FROM zone_performance",
    "ORDER BY total_revenue DESC",
    "LIMIT 10",
]:
    add_code(line)

# ═════════════════════════════════════════════════════════════════════════════
# 9. EVIDENCE — 6 REQUIRED QUESTIONS
# ═════════════════════════════════════════════════════════════════════════════
add_heading("9. Evidence — 6 Required Questions", 1)

# Q1
add_heading("Q1 — Which pickup zones generate the highest revenue?", 2)
add_table(["Field", "Value"], [
    ["Intent matched", "zone_revenue"],
    ["Score",          "1.000"],
    ["Dataset",        "zone_performance (10 rows returned)"],
])
add_table(
    ["Latitude", "Longitude", "Total Trips", "Revenue (USD)", "Avg Fare", "Avg Distance"],
    [
        ["40.76", "-73.97", "779,485", "$10,069,548.38", "$10.31", "2.27 mi"],
        ["40.75", "-73.99", "746,146", "$9,964,542.91",  "$10.77", "2.28 mi"],
        ["40.76", "-73.98", "666,763", "$9,222,758.68",  "$11.07", "12.53 mi"],
        ["40.74", "-74.00", "379,049", "$8,831,107.07",  "$10.23", "2.21 mi"],
        ["40.75", "-73.98", "613,580", "$8,032,282.58",  "$10.39", "22.32 mi"],
    ]
)
add_para(
    "Answer: The top revenue-generating zone is at (40.76, -73.97) — Midtown Manhattan — with "
    "$10,069,548.38 in total revenue from 779,485 trips (avg fare $10.31). "
    "The top 10 zones combined generated $79,201,830.19.",
    italic=True
)

# Q2
add_heading("Q2 — At what hours does demand increase?", 2)
add_table(["Field", "Value"], [
    ["Intent matched", "hourly_demand"],
    ["Score",          "1.000"],
    ["Dataset",        "hourly_demand (24 rows returned)"],
])
add_table(
    ["Hour", "Total Trips", "Revenue (USD)", "Avg Distance"],
    [
        ["19:00 (7 PM)",  "803,937", "$15,432,147.79", "25.78 mi"],
        ["18:00 (6 PM)",  "798,301", "$11,496,559.73", "6.08 mi"],
        ["20:00 (8 PM)",  "732,892", "$10,698,770.59", "9.26 mi"],
        ["21:00 (9 PM)",  "710,541", "$10,715,281.33", "41.74 mi"],
        ["22:00 (10 PM)", "685,973", "$10,573,557.51", "34.66 mi"],
    ]
)
add_para(
    "Answer: Demand peaks at 19:00 (7 PM) with 803,937 trips and $15,432,147.79 in revenue. "
    "The slowest hour is 05:00 with 127,110 trips. Evening hours 18:00–22:00 consistently show "
    "the highest ridership.",
    italic=True
)

# Q3
add_heading("Q3 — Which trips look abnormal?", 2)
add_table(["Field", "Value"], [
    ["Intent matched", "anomalies"],
    ["Score",          "1.000"],
    ["Dataset",        "anomaly_candidates"],
])
add_table(
    ["Anomaly Type", "Count", "Avg Distance", "Avg Amount", "Avg Duration"],
    [
        ["DURATION_TOO_LONG",    "9,773", "3.79 mi",       "$17.56",      "2,478.0 min"],
        ["DISTANCE_TOO_HIGH",    "168",   "810,184.24 mi", "$45.72",      "59.0 min"],
        ["AMOUNT_TOO_HIGH",      "71",    "7.30 mi",       "$56,480.94",  "368.0 min"],
        ["TOO_MANY_PASSENGERS",  "30",    "4.16 mi",       "$38.41",      "10.2 min"],
        ["TOTAL",                "10,042","—",             "—",           "—"],
    ]
)
add_para(
    "Answer: 10,042 anomalous trips detected across 4 categories. DURATION_TOO_LONG (97.3%) "
    "averages 2,478 minutes for only 3.79 miles — strong meter fraud indicators. "
    "AMOUNT_TOO_HIGH cases average $56,480.94 per trip.",
    italic=True
)

# Q4
add_heading("Q4 — What days generate the most revenue?", 2)
add_table(["Field", "Value"], [
    ["Intent matched", "top_revenue_days"],
    ["Score",          "1.000"],
    ["Dataset",        "daily_revenue (10 rows returned)"],
])
add_table(
    ["Date", "Total Trips", "Revenue (USD)", "Avg Fare", "Avg Distance"],
    [
        ["2015-01-18", "426,399", "$9,995,938.21", "$11.56", "2.84 mi"],
        ["2015-01-30", "482,635", "$7,340,484.83", "$12.15", "2.69 mi"],
        ["2015-01-31", "519,268", "$7,266,015.04", "$11.38", "11.55 mi"],
        ["2015-01-16", "477,414", "$7,243,849.47", "$12.12", "2.80 mi"],
        ["2015-01-23", "471,745", "$7,194,752.53", "$12.17", "66.80 mi"],
    ]
)
add_para(
    "Answer: The highest revenue day was January 18, 2015 with $9,995,938.21 from 426,399 trips "
    "(avg fare $11.56). The lowest of the top 10 was January 9 at $6,699,158.83.",
    italic=True
)

# Q5
add_heading("Q5 — Show me daily revenue trends.", 2)
add_table(["Field", "Value"], [
    ["Intent matched", "daily_trend"],
    ["Score",          "1.000"],
    ["Dataset",        "daily_revenue (31 rows returned)"],
])
add_table(
    ["Metric", "Value"],
    [
        ["Period",                "January 1–31, 2015 (31 days)"],
        ["Total Revenue",         "$192,405,129.78"],
        ["Average Daily Revenue", "$6,206,617.09"],
        ["Peak Day",              "2015-01-18 → $9,995,938.21"],
        ["Trough Day",            "2015-01-27 → $1,618,960.40"],
        ["Total Trips",           "12,729,439"],
    ]
)
add_para(
    "Answer: Daily revenue totaled $192,405,129.78 from 12.7M trips, averaging $6.2M/day. "
    "The trough on Jan 27 is consistent with the NYC blizzard of January 26–27, 2015.",
    italic=True
)

# Q6
add_heading("Q6 — Que zonas dejan mas dinero? (Spanish test)", 2)
add_table(["Field", "Value"], [
    ["Intent matched", "zone_revenue"],
    ["Score",          "1.000 — EXACT MATCH"],
    ["Dataset",        "zone_performance (same result as Q1)"],
    ["Language",       "Spanish query → bilingual routing"],
])
add_table(
    ["Latitud", "Longitud", "Viajes", "Ingresos (USD)", "Tarifa Prom."],
    [
        ["40.76", "-73.97", "779,485", "$10,069,548.38", "$10.31"],
        ["40.75", "-73.99", "746,146", "$9,964,542.91",  "$10.77"],
        ["40.76", "-73.98", "666,763", "$9,222,758.68",  "$11.07"],
    ]
)
add_para(
    "Answer: La zona con mayor generación de ingresos es (40.76, -73.97) — Midtown Manhattan — "
    "con $10,069,548.38 de 779,485 viajes. Las 10 zonas principales generaron $79,201,830.19 en total. "
    "La consulta en español fue mapeada correctamente con puntuación de confianza 1.000.",
    italic=True
)

# ═════════════════════════════════════════════════════════════════════════════
# 10. CROSS-SYSTEM ANALYTICS
# ═════════════════════════════════════════════════════════════════════════════
add_heading("10. Cross-System Analytics", 1)
add_table(
    ["User Question", "Intent", "Dataset", "Key Insight"],
    [
        ["Revenue by location",    "zone_revenue",     "zone_performance",   "Midtown = $10.1M top zone"],
        ["Busy times of day",      "hourly_demand",    "hourly_demand",       "7 PM peak, 5 AM trough"],
        ["Fraud / bad data",       "anomalies",        "anomaly_candidates",  "10,042 flagged; 97% duration fraud"],
        ["Best revenue days",      "top_revenue_days", "daily_revenue",       "Jan 18 = $10M"],
        ["Revenue over time",      "daily_trend",      "daily_revenue",       "$192.4M total; Jan 27 blizzard dip"],
        ["Spanish zone query",     "zone_money_es",    "zone_performance",    "Bilingual: same result as Q1"],
    ]
)
add_para("Intent routing accuracy: 6/6 (100%) — all required questions matched with confidence >= 0.90.", bold=True, color=GREEN)

# ═════════════════════════════════════════════════════════════════════════════
# 11. SEMANTIC SEARCH PERFORMANCE
# ═════════════════════════════════════════════════════════════════════════════
add_heading("11. Semantic Search Performance", 1)
add_table(
    ["Parameter", "Value"],
    [
        ["Embedding model",       "all-MiniLM-L6-v2"],
        ["Embedding dimensions",  "384"],
        ["Index type",            "FAISS FlatIP (cosine similarity)"],
        ["Total indexed phrases", "60"],
        ["Intents indexed",       "6"],
        ["Languages supported",   "English + Spanish"],
    ]
)
add_heading("Required Questions — Full Evaluation", 2)
add_table(
    ["Question", "Intent", "Score", "Result"],
    [
        ["Which pickup zones generate the highest revenue?", "zone_revenue",     "1.000", "EXACT MATCH"],
        ["At what hours does demand increase?",              "hourly_demand",    "1.000", "EXACT MATCH"],
        ["Which trips look abnormal?",                       "anomalies",        "1.000", "EXACT MATCH"],
        ["What days generate the most revenue?",             "top_revenue_days", "1.000", "EXACT MATCH"],
        ["Show me daily revenue trends.",                    "daily_trend",      "1.000", "EXACT MATCH"],
        ["Que zonas dejan mas dinero?",                      "zone_revenue",     "1.000", "EXACT MATCH"],
    ]
)
add_para("Overall: 6/6 (100%) — all required questions matched at maximum confidence.", bold=True, color=GREEN)

# ═════════════════════════════════════════════════════════════════════════════
# 12. GOVERNANCE & DATA QUALITY
# ═════════════════════════════════════════════════════════════════════════════
add_heading("12. Governance & Data Quality", 1)
add_table(
    ["Standard", "Team 6 Compliance"],
    [
        ["Gold-layer only",    "Reads exclusively from curated/ prefix in OCI bucket"],
        ["Schema-on-read",     "Schema discovered at runtime via pd.read_parquet() — no hardcoded columns"],
        ["Parquet format",     "All datasets consumed as Snappy-compressed Parquet"],
        ["OCI provenance",     "Full namespace + bucket + object path logged at startup"],
        ["Anomaly isolation",  "Anomaly data consumed as read-only Gold view, not modified"],
        ["Audit trail",        "All SQL queries printed to stdout for traceability"],
    ]
)
add_para(
    "The DISTANCE_TOO_HIGH anomaly class shows average distances of 810,184 miles — physically "
    "impossible, indicating GPS coordinate errors. Recommend adding coordinate bounding box "
    "validation (NYC area: lat 40.4–41.0, lon -74.3 to -73.6) in the Silver transformation step.",
    italic=True
)

# ═════════════════════════════════════════════════════════════════════════════
# 13. LIMITATIONS & FUTURE WORK
# ═════════════════════════════════════════════════════════════════════════════
add_heading("13. Limitations & Future Work", 1)
add_table(
    ["Limitation", "Impact", "Mitigation"],
    [
        ["Zone data uses rounded lat/lon (2 decimals)", "Cannot distinguish sub-neighborhood zones",      "Map to NYC Taxi Zone IDs"],
        ["Template-based answer generation",            "Less natural than LLM output",                   "Ollama integration ready (auto-detected)"],
        ["Single-month dataset (Jan 2015)",             "No seasonal trend analysis",                     "Extend to full 2015 dataset"],
        ["No session memory",                           "Each question is independent",                   "Add conversation state manager"],
        ["English + Spanish only",                      "Cannot serve other languages",                   "Extend phrase catalog"],
    ]
)
add_para("Future roadmap:", bold=True)
items = [
    "LLM integration — Claude API or Ollama for richer natural language responses",
    "NYC Taxi Zone mapping — Join zone_performance with GeoJSON for named neighborhoods",
    "Multi-turn conversation — Context accumulation for follow-up questions",
    "Real-time streaming — Kafka/Spark Streaming for live analytics",
    "Extended dataset — Full 2015 Yellow Taxi data (170M+ trips) for seasonal analysis",
    "REST API — FastAPI wrapper for web/mobile client integration",
]
for item in items:
    add_bullet(item)

# ═════════════════════════════════════════════════════════════════════════════
# 14. DELIVERABLES CHECKLIST
# ═════════════════════════════════════════════════════════════════════════════
add_heading("14. Deliverables Checklist", 1)
add_table(
    ["Deliverable", "File", "Status"],
    [
        ["Main assistant implementation", "team6_ai_assistant.py",    "DONE"],
        ["Deliverable report (Markdown)", "TEAM_6_DELIVERABLE.md",    "DONE"],
        ["Deliverable report (Word)",     "TEAM_6_DELIVERABLE.docx",  "DONE"],
        ["OCI runner script",             "run_team6.sh",             "DONE"],
        ["Gold data cache",               "./gold_data/ (4 datasets)", "DONE"],
        ["OCI authentication",            "oci_api_key.pem + ~/.oci/config", "DONE"],
    ]
)

# ═════════════════════════════════════════════════════════════════════════════
# 15. TECHNICAL APPENDIX
# ═════════════════════════════════════════════════════════════════════════════
add_heading("15. Technical Appendix", 1)

add_heading("Installation", 2)
for line in [
    "python3 -m venv .venv",
    "source .venv/bin/activate",
    "pip install oci duckdb pandas pyarrow numpy scikit-learn \\",
    "            sentence-transformers faiss-cpu python-docx",
]:
    add_code(line)

add_heading("Usage", 2)
for line in [
    "source .venv/bin/activate",
    "python3 team6_ai_assistant.py",
    "# or",
    "bash run_team6.sh",
]:
    add_code(line)

add_heading("Environment", 2)
add_table(
    ["Attribute", "Value"],
    [
        ["Hardware",     "Mac M1 Pro"],
        ["OS",           "macOS (Darwin 25.3.0)"],
        ["Python",       "3.14"],
        ["OCI Region",   "mx-queretaro-1 (Querétaro, Mexico)"],
        ["Namespace",    "axz6vs6cibbb"],
    ]
)

# ── Footer ────────────────────────────────────────────────────────────────────
doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run(
    "Report generated by Team 6 — AI & Intelligent Enterprise Assistant Team\n"
    "Universidad Panamericana · Datos Masivos 2026\n"
    "Smart Mobility Intelligence Platform — NYC Yellow Taxi 2015"
)
run.font.size      = Pt(9)
run.font.italic    = True
run.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

# ── Save ─────────────────────────────────────────────────────────────────────
out = "TEAM_6_DELIVERABLE.docx"
doc.save(out)
print(f"Saved: {out}")
