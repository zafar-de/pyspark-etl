import sys
from pyspark.sql import SparkSession
import argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(--input_path)
    parser.add_argument(--output_path)
    # input_path = sys.argv[1]
    # output_path = sys.argv[2]

    spark = SparkSession.builder.appName("DockerJob").getOrCreate()

    df = spark.read.csv(args.input_path, header=True, inferSchema=True)
    # Apply transformations here
    df.write.mode("overwrite").parquet(args.output_path)

    spark.stop()
