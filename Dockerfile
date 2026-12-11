FROM python:3.12-slim
WORKDIR /app
RUN pip install paho-mqtt mysql-connector-python
COPY collector.py .
CMD ["python", "-u", "collector.py"]
