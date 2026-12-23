# Base = docker/ue58-build, tagged ue56-build:latest (historical name, kept so existing scripts work)
FROM ue56-build:latest
ARG RUNNER_VERSION=2.336.0
USER root
RUN apt-get update && apt-get install -y --no-install-recommends \
      curl ca-certificates git jq sudo unzip rsync \
    && rm -rf /var/lib/apt/lists/*
RUN mkdir -p /home/runner && cd /home/runner \
    && curl -fsSL -o runner.tar.gz https://github.com/actions/runner/releases/download/v${RUNNER_VERSION}/actions-runner-linux-x64-${RUNNER_VERSION}.tar.gz \
    && tar xzf runner.tar.gz && rm runner.tar.gz \
    && ./bin/installdependencies.sh
ENV RUNNER_ALLOW_RUNASROOT=1
WORKDIR /home/runner
