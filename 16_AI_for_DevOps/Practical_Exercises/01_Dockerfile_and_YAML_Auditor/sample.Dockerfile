FROM python:latest
WORKDIR /app
ENV API_KEY=demo_placeholder_bad_practice
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "app.py"]
