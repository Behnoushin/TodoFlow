FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app/

RUN apt-get update && apt-get install -y redis-tools && apt-get clean

CMD ["gunicorn", "TodoFlow.wsgi:application", "--bind", "0.0.0.0:8000"]
