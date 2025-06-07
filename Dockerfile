FROM python:3.10-alpine3.22

WORKDIR /app

SHELL [ "/bin/sh", "-c" ]
 
ENV SHELL=/bin/bash

COPY . .

EXPOSE 8000

CMD source venv/bin/activate && python main.py