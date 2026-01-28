FROM apache/spark:3.5.1

USER root

RUN pip install pandas scikit-learn xgboost kafka-python

WORKDIR /app
COPY stream_processor.py .

CMD ["/opt/spark/bin/spark-submit", \
     "--packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.1", \
     "stream_processor.py"]
