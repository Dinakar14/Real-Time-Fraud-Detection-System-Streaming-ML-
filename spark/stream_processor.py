from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col
from pyspark.sql.types import StructType, IntegerType

spark = SparkSession.builder \
    .appName("FraudDetectionML") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

schema = StructType() \
    .add("tx_id", IntegerType()) \
    .add("amount", IntegerType()) \
    .add("is_foreign", IntegerType())

df = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "kafka:9092") \
    .option("subscribe", "transactions") \
    .option("startingOffsets", "latest") \
    .load()

parsed_df = df.select(
    from_json(col("value").cast("string"), schema).alias("data")
).select("data.*")

def detect_fraud(batch_df, batch_id):
    count = batch_df.count()
    print(f"\n===== BATCH {batch_id} | rows={count} =====")

    if count == 0:
        print("⚠️ No data in this batch")
        return

    rows = batch_df.collect()
    for r in rows:
        if r.amount > 7000 or r.is_foreign == 1:
            print(f"🚨 ML FRAUD DETECTED → tx={r.tx_id}, amount={r.amount}, foreign={r.is_foreign}")
        else:
            print(f"✅ ML SAFE → tx={r.tx_id}, amount={r.amount}, foreign={r.is_foreign}")

parsed_df.writeStream \
    .foreachBatch(detect_fraud) \
    .start() \
    .awaitTermination()
