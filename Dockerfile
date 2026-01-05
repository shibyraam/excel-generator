FROM python:3.14.2-slim

# set working directory
WORKDIR /app

#RUN apt-get update && apt-get install -y \ 
#    build-essantial \ 
#    && rm -rf /var/lib/apt/lists/*

# Install system deps
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# copy file
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# EXPOSE flask port
EXPOSE 5000

# RUN FLASH
CMD ["python", "./app.py"]