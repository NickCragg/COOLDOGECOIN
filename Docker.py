FROM python:3.10-slim

# Install dependencies
RUN apt-get update && apt-get install -y \
    wget \
    build-essential \
    curl \
    gnupg \
    && apt-get clean
