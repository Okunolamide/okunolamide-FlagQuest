FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir flask==3.0.0
ENV FLAG=HTB{SQLi_bypass_admin_panel}
EXPOSE 1337
CMD ["python", "app.py"]
