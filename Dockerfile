FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy entire app folder into container
COPY app/ app/

# Set the PYTHONPATH so Python can import app.*
ENV PYTHONPATH=/app

CMD ["python", "app/main.py"]
