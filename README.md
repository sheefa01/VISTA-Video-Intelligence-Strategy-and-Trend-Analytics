# VISTA – Video Intelligence, Strategy and Trend Analytics

## Project Overview
VISTA is a cloud-based data engineering and analytics platform designed to process, transform, and analyze YouTube trending data. Leveraging a modern data stack on AWS, it orchestrates a three-layer data lake (Raw, Silver, Gold) to provide scalable and efficient insights. The pipeline processes Kaggle YouTube Trending data in Parquet format, ending with an interactive Tableau dashboard for executive-level reporting.

## Architecture

![Architecture Diagram](docs/architecture/architecture_diagram.png)

1. **Source**: Kaggle YouTube Trending Dataset (Parquet).
2. **Raw Layer**: Amazon S3 bucket for initial data ingestion.
3. **AWS Glue Crawlers & Data Catalog**: Automates schema discovery and metadata management.
4. **Silver Layer (AWS Glue ETL)**: Data cleaning, validation, type conversion, and feature engineering. Stored in S3.
5. **Gold Layer (AWS Glue ETL)**: Business aggregations and dashboard metrics generation. Stored in S3.
6. **Analytics**: Amazon Athena for ad-hoc SQL querying.
7. **Visualization**: Tableau dashboard for insights and trends.

## Repository Structure

```
├── config/                  # Configuration files for Glue and AWS services
├── dashboards/              # Tableau dashboard files and screenshots
├── docs/                    # Project documentation and setup instructions
│   └── architecture/        # Architecture diagrams
├── src/                     # Source code
│   ├── etl/                 # AWS Glue PySpark scripts (raw->silver, silver->gold)
│   └── sql/                 # Amazon Athena SQL queries
├── .gitignore               # Git ignore file
├── CONTRIBUTING.md          # Contribution guidelines
├── LICENSE                  # Project license
├── README.md                # Project documentation
└── requirements.txt         # Python dependencies for local development
```

## Setup Instructions
Please refer to [Setup Instructions](docs/setup_instructions.md) in the `docs` folder for detailed deployment steps.

## Technologies Used
- **Cloud Provider**: AWS
- **Data Lake Storage**: Amazon S3
- **Data Catalog & Discovery**: AWS Glue Data Catalog, AWS Glue Crawlers
- **Data Transformation**: AWS Glue (PySpark)
- **Data Querying**: Amazon Athena
- **Data Visualization**: Tableau
- **Language**: Python, SQL
