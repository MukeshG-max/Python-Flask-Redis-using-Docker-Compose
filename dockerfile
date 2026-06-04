FROM python:3.15.0b2-alpine3.23
WORKDIR /code
COPY requirements.txt /code 
RUN pip install -r requirements.txt --no-cache-dir
COPY . /code
CMD python app.py
