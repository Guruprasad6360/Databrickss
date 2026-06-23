# Read CSV file from Unity Catalog Volume using PySpark

# Replace this path with your actual volume path
volume_path = "/Volumes/dlt_catalog/default/first_volume/fmcg_sales.csv"

# Read CSV file with header
df = spark.read.format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load(volume_path)

# Display the dataframe
display(df)

# Show schema
df.printSchema()

# Show first few rows
df.show(10)
