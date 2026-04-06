# FreshDash — Store Operations Dashboard

Store analytics dashboard with real-time freshness heatmaps, waste KPIs, markdown workflows, employee task boards, and PDF report generation. Built on 596K rows of real grocery data.

## Team: [Your Team Name]
| Name | Role | GitHub |
|------|------|--------|
| | Team Lead | |
| | Data Engineering | |
| | Dashboard/Frontend | |
| | Dashboard/Frontend | |
| | Data Analysis | |

## What This Does
Single dashboard for grocery store managers:
- **Freshness heatmap** — Color-coded view by department
- **Waste KPIs** — Total waste ($, lbs), trends, department comparison
- **Department drill-down** — Every item with freshness, stock, revenue
- **Alert system** — Configurable thresholds, auto-notifications
- **Markdown workflow** — Auto-suggest discount, one-click apply
- **Employee task board** — Auto-generated: "Pull 15 bananas", "Restock avocados"
- **Supplier ordering** — Forecast-based purchase orders
- **PDF reports** — End-of-day auto-generated summaries

## Baseline Code (from production platform)
- Store API routes (registration, inventory, team management, expiration tracking)
- `Validated_Finalized_Grocery_Data.csv` — **596K rows** of real store data
- `produce_database.json` — Shelf life reference data
- Markdown/surplus listing models

## Architecture
```
596K rows + Real-time Feed → KPI Engine → Streamlit Dashboard
                                ↓
                Alert System → Task Board → Employee Actions
                    ↓
              Markdown Workflow → Supplier Orders → PDF Reports
```

## Tech Stack
- **Dashboard:** Python + Streamlit
- **Charts:** Plotly
- **Data:** Pandas + SQLite
- **Dataset:** 596K rows of real grocery data
- **AI Tools:** GitHub Copilot, Cursor

## Quick Start
```bash
git clone https://github.com/LawrenceHua/es-intern-freshdash.git
cd es-intern-freshdash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 data/generate_store_data.py  # Generate sample data
streamlit run app.py
```
