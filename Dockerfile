# Pull official base Image
FROM python:3.10-slim-bullseye

# set working directory
WORKDIR /src/geoVault

LABEL maintainer="gideonbempong533@gmail.com"

LABEL description="Group 5 project work: Build GeoVault"

# Update and Install Geo dependencies (gdal)
RUN apt-get update; DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends

# set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# VIRTUAL ENV
ENV VIRTUAL_ENV=/opt/venv
RUN python3 -m venv $VIRTUAL_ENV
ENV PATH="$VIRTUAL_ENV/bin:$PATH"

# Upgrade pip
RUN pip install --upgrade pip

# Copy the requirements file
COPY requirements.txt ./

# Install all the requirements
RUN pip install --no-cache-dir -r requirements.txt