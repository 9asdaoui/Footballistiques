project/
│
├── data/
│   ├── raw/                # Raw CSV files from scraping
│   ├── cleaned/            # Cleaned CSV files ready for DB
│   └── exports/            # Exports for dashboard
│
├── notebooks/
│   ├── 01_scraping.ipynb   # Uses scripts/scraper.py, saves CSV to data/raw/
│   ├── 02_cleaning.ipynb   # Uses scripts/cleaning.py, reads data/raw/, writes data/cleaned/
│   ├── 03_database.ipynb   # Uses scripts/db_connection.py & models.py to insert data into PostgreSQL
│   ├── 04_analysis.ipynb   # Queries DB via scripts/queries.py
│   └── 05_dashboard.ipynb  # Visualizes via Streamlit, uses cleaned data or DB queries
│
├── scripts/
│   ├── scraper.py           # Functions for scraping FBref
│   ├── cleaning.py          # Functions for cleaning and transforming data
│   ├── db_connection.py     # DB connection setup (PostgreSQL)
│   ├── models.py            # SQLAlchemy models for tables
│   └── queries.py           # Functions to run SQL queries for analysis
│
├── requirements.txt         # Dependencies: pandas, selenium, sqlalchemy, streamlit, psycopg2, etc.
├── README.md
└── .gitignore


python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
pip install -r requirements.txt