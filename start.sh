#!/bin/bash

alembic upgrade head

if [ "$MODE" = "LOCAL" ]; then
  uvicorn main:app --host 0.0.0.0 --port 8000 --reload
else
  gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind=0.0.0.0:8000 --reload --forwarded-allow-ips='*'
fi


