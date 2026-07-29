# Setup Instructions

## 1. Prerequisites
- AWS Account with appropriate IAM permissions (S3, Glue, Athena).
- Tableau Desktop or Tableau Public.
- AWS CLI configured locally.
- Kaggle account to download the YouTube Trending dataset.

## 2. Infrastructure Setup
1. **S3 Buckets**: Create three S3 buckets (or prefixes within a single bucket) for Raw, Silver, and Gold layers.
2. **IAM Roles**: Create an IAM Role for AWS Glue with access to S3, Athena, and AWS Glue Data Catalog.

## 3. Data Ingestion
1. Download the YouTube Trending dataset from Kaggle.
2. Upload the raw Parquet files to the Raw layer S3 bucket (e.g., `s3://vista-raw-layer/youtube/`).

## 4. AWS Glue Configuration
1. **Crawlers**: 
   - Point a Glue Crawler to the Raw layer to populate the Data Catalog.
2. **ETL Jobs**:
   - Upload the scripts from `src/etl/` to an S3 bucket for Glue jobs.
   - Configure a Glue Job using `raw_to_silver.py`. Set appropriate connections and parameters.
   - Configure a second Glue Job using `silver_to_gold.py`.
3. **Post-ETL Crawlers**:
   - Run crawlers on the Silver and Gold layers to update the Data Catalog schemas.

## 5. Analytics & Visualization
1. Go to Amazon Athena and select the database created by the Gold layer crawler.
2. Run ad-hoc queries from `src/sql/athena_queries.sql` to verify data integrity.
3. Connect Tableau to Amazon Athena (requires Athena JDBC driver).
4. Use the tables in the Gold layer to build the dashboard (refer to `dashboards/`).
