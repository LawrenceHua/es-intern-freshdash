# FreshDash — Store Analytics & Monitoring

A real-time analytics dashboard for grocery store managers to monitor freshness, track waste, and optimize operations.

## Team: [Your Team Name]
| Name | Role | GitHub |
|------|------|--------|
| | Team Lead | |
| | Data Engineering | |
| | Dashboard/Frontend | |
| | Dashboard/Frontend | |
| | Data Analysis | |

## What This Does
A single dashboard for store managers:
- Real-time freshness monitoring across departments
- Waste tracking KPIs and trends
- Department-level drill-downs
- Alert system for items needing attention
- Export reports to PDF

## Tech Stack
- **Dashboard:** Python + Streamlit
- **Charts:** Plotly
- **Data:** Pandas + SQLite
- **AI Tools:** GitHub Copilot, Cursor

## Quick Start
```bash
git clone https://github.com/LawrenceHua/es-intern-freshdash.git
cd es-intern-freshdash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Generate sample data first
python3 data/generate_store_data.py

# Run the dashboard
streamlit run app.py
```

## Project Structure
```
es-intern-freshdash/
├── app.py                      # Main Streamlit dashboard
├── pages/
│   ├── 01_department_view.py   # Department drill-down
│   ├── 02_waste_tracker.py     # Waste analytics
│   └── 03_alerts.py            # Alert management
├── components/
│   ├── kpi_cards.py            # KPI metric cards
│   ├── charts.py               # Reusable chart components
│   └── filters.py              # Sidebar filters
├── data/
│   ├── generate_store_data.py  # Synthetic data generator
│   └── sample_store_data.csv
├── utils/
│   ├── calculations.py         # KPI calculations
│   └── export.py               # PDF export
├── tests/
│   └── test_calculations.py
├── requirements.txt
└── README.md
```
