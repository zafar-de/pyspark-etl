FROM apache/spark-py:latest

WORKDIR /app

COPY ./data/wordcountspark.py ./
#RUN pip install --no-cache-dir -r requireme
COPY ./data ./data

# CMD ["/opt/spark/bin/spark-submit", "wordcountspark.py", "/data/words.txt", "/data/output"]

