# 🚀 E-Commerce Data Engineering Pipeline
End-to-End ETL Pipeline using Python & PostgreSQL

# Description
This project demonstrates a complete data engineering workflow for an e-commerce system, starting from raw CSV ingestion to analytics-ready data models.

The pipeline covers:
- Data extraction from CSV files
- Loading into PostgreSQL (raw layer)
- SQL-based data transformation
- Creation of fact and data mart tables

# How To Run
1. Clone repository
2. Install dependencies:
   pip install pandas sqlalchemy psycopg2-binary

3. Create PostgreSQL database:
   ecommerce_db

4. Run pipeline:
   python -m scripts.pipeline

# Key Learning Points
- End-to-end ETL pipeline design
- Data modeling (raw → fact → mart)
- SQL joins and aggregations
- Database integration using Python
- Data warehouse fundamentals
