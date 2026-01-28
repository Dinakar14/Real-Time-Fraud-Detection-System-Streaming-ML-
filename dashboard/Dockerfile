FROM python:3.10-slim

WORKDIR /app
RUN pip install streamlit kafka-python pandas

COPY app.py .

CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0"]
