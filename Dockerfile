FROM python:3.12.0-slim

RUN mkdir "app"

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1


COPY requirements.txt .

RUN apt-get update && apt-get install -y --no-install-recommends gcc libpq-dev python3-dev \
    libcurl4-openssl-dev libssl-dev \
    libffi-dev libfreetype6-dev libfribidi-dev \
    libharfbuzz-dev libjpeg-turbo-progs libjpeg62-turbo-dev \
    liblcms2-dev libopenjp2-7-dev libtiff5-dev \
    libwebp-dev tcl8.6-dev tk8.6-dev zlib1g-dev

RUN pip install --no-cache-dir -r requirements.txt

COPY  . .

RUN chmod a+x start.sh
RUN chmod a+x start_bot.sh
