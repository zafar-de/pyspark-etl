import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, split, lower, regexp_replace, col

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: wordcount.py <input_path> <output_path>", file=sys.stderr)
        sys.exit(-1)

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    # Do NOT set .master() here; pass it via spark-submit instead
    spark = SparkSession.builder \
        .appName("MultinodeWordCount") \
        .getOrCreate()

    spark.sparkContext.setLogLevel("WARN")

    # 1. Read text files from distributed/shared storage
    lines_df = spark.read.text(input_path)
    print("read input")
    # 2. Clean punctuation, lowercase, split into words, and filter empty strings
    words_df = lines_df.select(
        explode(
            split(lower(regexp_replace(col("value"), r"[^\w\s]", "")), r"\s+")
        ).alias("word")
    ).filter(col("word") != "")
    print("cleaned and split words")
    # 3. Group by word and count
    word_counts = words_df.groupBy("word").count().orderBy(col("count").desc())
    print("grouped by word and counted")

    # 4. Write results to shared storage (each worker writes its own partition file)
    word_counts.write.mode("overwrite").csv(output_path, header=True)
    print("wrote results to shared storage")

    spark.stop()
