FROM python:3.12.10-slim

WORKDIR /app

COPY requirements/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "server.app.main:app", "--host", "0.0.0.0", "--port", "8000"]