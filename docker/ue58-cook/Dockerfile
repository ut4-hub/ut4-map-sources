# Base = docker/ue58-build, tagged ue56-build:latest (historical name, kept so existing scripts work)
FROM ue56-build:latest
USER root
RUN apt-get update && apt-get install -y --no-install-recommends \
      libnss3 libnspr4 libatk1.0-0 libatk-bridge2.0-0 libatspi2.0-0 \
      libcairo2 libpango-1.0-0 libxcomposite1 libxdamage1 \
    && rm -rf /var/lib/apt/lists/*
