FROM python:3.11-slim

WORKDIR /app

# Install system deps needed for pymysql (none special) and pip
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
