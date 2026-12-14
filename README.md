# Decision Support Information System and Business Intelligence

This repository contains practical work (TP) projects for a Decision Support Information System and Business Intelligence course. The projects cover various aspects of data warehousing, ETL processes, and business intelligence tools.

## Projects Overview

### 1. TP_premier_pas_dans_le_monde_decisionnel
**First Steps in the Decision-Making World**

Introduction to decision support systems concepts:
- Identification of business needs for ElectroTech company
- Key Performance Indicators (KPIs) definition
- Data source identification
- Conceptual schema design

**Key Files:**
- [TP1_1_livrable.txt](TP_premier_pas_dans_le_monde_decisionnel/TP1_1_livrable.txt) - Business requirements analysis
- [TP1_2 schema conceptuel.png](TP_premier_pas_dans_le_monde_decisionnel/TP1_2%20schema%20conceptuel.png) - Conceptual schema

---

### 2. TP_Architechture_dun_system_decisionnel
**Architecture of a Decision Support System**

Implementation of data transformation processes using Pentaho Data Integration (Kettle):
- ETL processes for data extraction and transformation
- Data quality and cleansing operations
- Client data processing

**Key Files:**
- [rapport_TP2_1.pdf](TP_Architechture_dun_system_decisionnel/rapport_TP2_1.pdf) - Project report part 1
- [rapport_TP2_2.pdf](TP_Architechture_dun_system_decisionnel/rapport_TP2_2.pdf) - Project report part 2
- [rapport_TP2_3.pdf](TP_Architechture_dun_system_decisionnel/rapport_TP2_3.pdf) - Project report part 3
- [Transformation 1.ktr](TP_Architechture_dun_system_decisionnel/Transformation%201.ktr) - Pentaho transformation
- [data/](TP_Architechture_dun_system_decisionnel/data/) - Sample data files

---

### 3. TP_oltp_pentaho_dwh_powerBI
**OLTP to Data Warehouse with Pentaho and Power BI**

Complete ETL pipeline from OLTP database to Data Warehouse with BI visualization:
- OLTP database design (TechStore sales system)
- Data generation scripts
- Pentaho transformations for dimensional modeling
- Star schema implementation (dimensions and fact tables)
- Power BI dashboard development

**Architecture:**
- **OLTP Database:** MySQL database for transactional data
- **ETL:** Pentaho Data Integration
- **Data Warehouse:** MySQL star schema (dim_client, dim_produit, dim_date, fact_ventes)
- **BI Tool:** Power BI

**Key Components:**
- [OLTP_database_model.mwb](TP_oltp_pentaho_dwh_powerBI/OLTP_database_model.mwb) - MySQL Workbench model
- [scripts/generate_data.py](TP_oltp_pentaho_dwh_powerBI/scripts/generate_data.py) - Data generation script
- [pentaho/transformations/](TP_oltp_pentaho_dwh_powerBI/pentaho/transformations/) - ETL transformations
- [pentaho/jobs/job_etl_complet.kjb](TP_oltp_pentaho_dwh_powerBI/pentaho/jobs/job_etl_complet.kjb) - Complete ETL job
- [powerbi/Dashboard_Ventes_TechStore.pbix](TP_oltp_pentaho_dwh_powerBI/powerbi/Dashboard_Ventes_TechStore.pbix) - Power BI dashboard
- [sql/](TP_oltp_pentaho_dwh_powerBI/sql/) - SQL analysis queries
- [documentation/rapport_TP_BI.pdf](TP_oltp_pentaho_dwh_powerBI/documentation/rapport_TP_BI.pdf) - Complete project documentation

**SQL Analysis Queries:**
- Revenue by city
- Revenue by product category
- Sales evolution by month
- Top 10 best-selling products
- Cross-analysis by quarter and category

---

### 4. TP_psql_snowflake_dbt_airflow_BI
**Modern Data Stack: PostgreSQL → S3 → Snowflake → dbt → Airflow**

Implementation of a modern data engineering pipeline (ShopStream project):
- Data extraction from PostgreSQL
- Cloud storage with Amazon S3
- Data warehouse on Snowflake
- Data transformation with dbt
- Orchestration with Apache Airflow

**Technology Stack:**
- **Source Database:** PostgreSQL 18
- **Cloud Storage:** Amazon S3
- **Data Warehouse:** Snowflake
- **Transformation:** dbt
- **Orchestration:** Apache Airflow 2.8
- **Environment:** WSL2 (Ubuntu) + Python 3.11

**Pipeline Steps:**
1. Extract data from PostgreSQL
2. Upload CSV files to Amazon S3
3. Load data into Snowflake staging
4. Apply dbt transformations (partial implementation)

**Status:** the DAG runs up to the Snowflake step. The dbt models are not finished.

**Key Files:**
- [shopstream-data-pipeline/ReadMe.md](TP_psql_snowflake_dbt_airflow_BI/shopstream-data-pipeline/ReadMe.md) - Detailed project documentation
- [airflow/dags/shopstream_daily_pipeline.py](TP_psql_snowflake_dbt_airflow_BI/shopstream-data-pipeline/airflow/dags/shopstream_daily_pipeline.py) - Airflow DAG
- [scripts/export_to_s3.py](TP_psql_snowflake_dbt_airflow_BI/shopstream-data-pipeline/scripts/export_to_s3.py) - S3 export script
- [sql/snowflake/](TP_psql_snowflake_dbt_airflow_BI/shopstream-data-pipeline/sql/snowflake/) - Snowflake setup and staging scripts

---

### 5. ETL_Project
**Modern Football Data Pipeline (group project)**

A pipeline from PostgreSQL to Amazon S3, Snowflake, dbt and Power BI, orchestrated with Airflow, on a small AFCON sample dataset. Only the report is in this repository, not the code.

- [Rapport_Projet_Football.pdf](ETL_Project/Rapport_Projet_Football.pdf) - Complete project report

**Team:** Imane Maliki, Hanae Talebi, Lahcen Assnaoui and Ayman Bouattane

---

## Technologies Used

- **Databases:** MySQL, PostgreSQL, Snowflake
- **ETL Tools:** Pentaho Data Integration (Kettle), Apache Airflow, dbt
- **BI Tools:** Power BI
- **Cloud Services:** Amazon S3
- **Programming:** Python 3.11
- **Development Environment:** Windows, WSL2 (Ubuntu)

## Course Information

**Module:** Decision Support Information System and Business Intelligence
**Year:** 2026
**Student:** Ayman Bouattane

## Repository Structure

```
bi-decision-support/
├── TP_premier_pas_dans_le_monde_decisionnel/
├── TP_Architechture_dun_system_decisionnel/
├── TP_oltp_pentaho_dwh_powerBI/
├── TP_psql_snowflake_dbt_airflow_BI/
├── ETL_Project/
└── README.md
```

## Configuration

No passwords are stored in this repository. Set them before running the projects:

- **ShopStream scripts:** set the `PGPASSWORD` environment variable.
- **Pentaho transformations:** define the `MYSQL_PASSWORD` variable in Pentaho.

## Notes

- Reports are in French, except the football report, which is mostly in English
- The sample data is synthetic
