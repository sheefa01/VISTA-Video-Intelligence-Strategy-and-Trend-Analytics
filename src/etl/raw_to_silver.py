import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

# @params: [JOB_NAME, RAW_DATABASE, RAW_TABLE, SILVER_BUCKET_PATH]
args = getResolvedOptions(sys.argv, ['JOB_NAME', 'RAW_DATABASE', 'RAW_TABLE', 'SILVER_BUCKET_PATH'])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# 1. Read from Raw Catalog
datasource0 = glueContext.create_dynamic_frame.from_catalog(
    database = args['RAW_DATABASE'], 
    table_name = args['RAW_TABLE'], 
    transformation_ctx = "datasource0"
)

# 2. Apply Mapping / Data Cleaning / Type Conversion
applymapping1 = ApplyMapping.apply(
    frame = datasource0, 
    mappings = [
        ("video_id", "string", "video_id", "string"),
        ("title", "string", "title", "string"),
        ("published_at", "string", "published_at", "timestamp"),
        ("channel_id", "string", "channel_id", "string"),
        ("channel_title", "string", "channel_title", "string"),
        ("category_id", "long", "category_id", "int"),
        ("trending_date", "string", "trending_date", "date"),
        ("view_count", "long", "view_count", "long"),
        ("likes", "long", "likes", "long"),
        ("dislikes", "long", "dislikes", "long"),
        ("comment_count", "long", "comment_count", "long")
    ], 
    transformation_ctx = "applymapping1"
)

# 3. Write to Silver Layer S3 (Parquet format)
datasink2 = glueContext.write_dynamic_frame.from_options(
    frame = applymapping1, 
    connection_type = "s3", 
    connection_options = {"path": args['SILVER_BUCKET_PATH']}, 
    format = "parquet", 
    transformation_ctx = "datasink2"
)

job.commit()
