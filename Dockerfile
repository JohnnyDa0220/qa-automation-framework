FROM python:3.10-slim

WORKDIR /app

COPY playwright-python/requirements.txt .
RUN pip install -r requirements.txt
RUN playwright install --with-deps

COPY playwright-python ./playwright-python

WORKDIR /app/playwright-python
CMD ["pytest"]