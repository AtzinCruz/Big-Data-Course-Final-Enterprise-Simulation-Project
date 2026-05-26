# Team 6 — AI & Intelligent Enterprise Assistant
### Smart Mobility Intelligence Platform
**Universidad Panamericana · Datos Masivos 2026**

**Team:** Pablo · Cano · Atzin · Vale  
**Role:** AI & Intelligent Enterprise Assistant Team  
**Dataset:** NYC Yellow Taxi Trip Data 2015 (Gold layer on OCI)

---

## What This Is

A **Semantic RAG (Retrieval-Augmented Generation) Enterprise Assistant** that answers natural language business questions — in English and Spanish — using real NYC Taxi data stored in Oracle Cloud Infrastructure (OCI) Object Storage.

It maps questions to SQL queries via semantic search, executes them against Gold-layer Parquet files with DuckDB, and returns executive-style answers with real numbers.

---

## Important — You Need Your Own OCI API Key

> **This project requires an active OCI (Oracle Cloud Infrastructure) account and your own API key.**  
> The original `oci_api_key.pem` and `~/.oci/config` used during development are **not included** in this repository for security reasons.

### How to set up your OCI credentials

1. Log in to [cloud.oracle.com](https://cloud.oracle.com)
2. Go to **Profile → My Profile → API Keys → Add API Key**
3. Download the generated private key (`.pem` file)
4. Place the key file in the project root:
   ```
   finalproject/oci_api_key.pem
   ```
5. Create or update `~/.oci/config` with your credentials:
   ```ini
   [DEFAULT]
   user=ocid1.user.oc1..YOUR_USER_OCID
   fingerprint=xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx:xx
   tenancy=ocid1.tenancy.oc1..YOUR_TENANCY_OCID
   region=YOUR_REGION
   key_file=/path/to/your/oci_api_key.pem
   ```
6. Verify your connection:
   ```bash
   python3 -c "
   import oci
   config = oci.config.from_file()
   client = oci.object_storage.ObjectStorageClient(config)
   print('Connected! Namespace:', client.get_namespace().data)
   "
   ```

> The data lake used in this project lives in OCI bucket `smart-mobility-data-lake` (namespace `axz6vs6cibbb`, region `mx-queretaro-1`). If you are running this outside the course environment, you will need access to that bucket or your own equivalent Gold-layer Parquet files.

---

## Tech Stack

| Component | Technology | Version |
|-----------|------------|---------|
| Semantic Search | sentence-transformers + FAISS | 5.5.1 / 1.14.2 |
| SQL Engine | DuckDB (in-memory) | 1.5.3 |
| Data Format | Apache Parquet (Snappy) | pyarrow 24.0.0 |
| Cloud Storage | OCI Python SDK | 2.175.0 |
| DataFrame | pandas | 3.0.3 |
| ML Fallback | scikit-learn TF-IDF | 1.8.0 |
| Runtime | Python | 3.14 |

---

## Installation

```bash
# 1. Clone the repo
git clone https://github.com/AtzinCruz/Big-Data-Course-Final-Enterprise-Simulation-Project.git
cd Big-Data-Course-Final-Enterprise-Simulation-Project

# 2. Create virtual environment
python3 -m venv .venv
source .venv/bin/activate        # macOS / Linux
# .venv\Scripts\activate         # Windows

# 3. Install dependencies
pip install oci duckdb pandas pyarrow numpy scikit-learn \
            sentence-transformers faiss-cpu python-docx
```

---

## Usage

```bash
# Activate environment
source .venv/bin/activate

# Run the full demo (Steps 1–6)
python3 team6_ai_assistant.py

# Or use the runner script (includes OCI verify)
bash run_team6.sh
```

The assistant will:
1. Connect to OCI and download Gold Parquet files (cached after first run)
2. Print schema of all 4 datasets
3. Initialize the semantic retriever (sentence-transformers + FAISS)
4. Register DuckDB views over the Parquet files
5. Answer all 6 required questions with real data

---

## The 6 Questions Answered

| # | Question | Key Result |
|---|----------|-----------|
| 1 | Which pickup zones generate the highest revenue? | (40.76, -73.97) — $10,069,548 |
| 2 | At what hours does demand increase? | 19:00 (7 PM) — 803,937 trips |
| 3 | Which trips look abnormal? | 10,042 anomalies across 4 types |
| 4 | What days generate the most revenue? | 2015-01-18 — $9,995,938 |
| 5 | Show me daily revenue trends. | $192.4M total, 31-day view |
| 6 | Que zonas dejan mas dinero? (Spanish) | Correctly mapped — same as Q1 |

---

## Project Structure

```
finalproject/
├── team6_ai_assistant.py      # Main implementation (~750 lines)
├── run_team6.sh               # Shell runner with OCI connection verify
├── generate_docx.py           # Script to regenerate the Word report
├── TEAM_6_DELIVERABLE.md      # Full deliverable report (Markdown)
├── TEAM_6_DELIVERABLE.docx    # Full deliverable report (Word)
├── README.md                  # This file
└── gold_data/                 # Cached Parquet files (downloaded from OCI)
    ├── daily_revenue/
    ├── hourly_demand/
    ├── zone_performance/
    └── anomaly_candidates/
```

> `gold_data/` is created automatically on first run. The `.venv/` and `oci_api_key.pem` are excluded from version control.

---

## Gold Dataset Summary

| Dataset | Rows | Columns | Description |
|---------|------|---------|-------------|
| `daily_revenue` | 31 | 5 | Revenue aggregated per day (Jan 2015) |
| `hourly_demand` | 24 | 4 | Trip demand aggregated per hour |
| `zone_performance` | 2,544 | 6 | Revenue & trips by geographic cell |
| `anomaly_candidates` | 10,042 | 11 | Flagged abnormal trip records |

---

## Architecture Overview

```
Natural Language Question (EN / ES)
          │
          ▼
  SemanticRetriever
  (sentence-transformers + FAISS)
  → matched intent + SQL template
          │
          ▼
  LakehouseQueryEngine
  (DuckDB in-memory over Parquet)
  → pandas DataFrame
          │
          ▼
  AnswerGenerator
  (Ollama if available, else templates)
  → Executive answer with real numbers
```

---

## Security Notes

- `oci_api_key.pem` is listed in `.gitignore` and must **never** be committed
- `~/.oci/config` contains your tenancy and user OCIDs — keep it local
- The `gold_data/` directory contains cached data from OCI — excluded from version control
- `token/` directory is excluded from version control

---

*Team 6 — AI & Intelligent Enterprise Assistant*  
*Universidad Panamericana · Datos Masivos 2026*
