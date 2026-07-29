import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import col, sum, count, avg

# @params: [JOB_NAME, SILVER_DATABASE, SILVER_TABLE, GOLD_BUCKET_PATH]
args = getResolvedOptions(sys.argv, ['JOB_NAME', 'SILVER_DATABASE', 'SILVER_TABLE', 'GOLD_BUCKET_PATH'])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# 1. Read from Silver Catalog
silver_dyf = glueContext.create_dynamic_frame.from_catalog(
    database = args['SILVER_DATABASE'], 
    table_name = args['SILVER_TABLE'], 
    transformation_ctx = "silver_dyf"
)

silver_df = silver_dyf.toDF()

# 2. Business Aggregations & Feature Engineering
# Example: Aggregate metrics by channel and category for dashboard
gold_df = silver_df.groupBy("channel_title", "category_id") \
    .agg(
        sum("view_count").alias("total_views"),
        sum("likes").alias("total_likes"),
        avg("comment_count").alias("avg_comments"),
        count("video_id").alias("total_trending_videos")
    )

# Convert back to DynamicFrame
gold_dyf = glueContext.create_dynamic_frame.from_DF(
    gold_df, 
    glueContext, 
    "gold_dyf"
)

# 3. Write to Gold Layer S3 (Parquet format)
datasink2 = glueContext.write_dynamic_frame.from_options(
    frame = gold_dyf, 
    connection_type = "s3", 
    connection_options = {"path": args['GOLD_BUCKET_PATH']}, 
    format = "parquet", 
    transformation_ctx = "datasink2"
)

job.commit()
