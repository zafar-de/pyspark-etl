import sys
from pyspark.sql import SparkSession

if __name__ == "__main__":
  input_path = sys.argv[1]
  output_path = sys.argv[2]

  spark = SparkSession.builder.appName("DockerJob").getOrCreate()

  df = spark.read.csv(input_path, header=True, inferSchema=True)
  # Apply transformations here
  df.write.mode("overwrite").parquet(output_path)

  spark.stop()
