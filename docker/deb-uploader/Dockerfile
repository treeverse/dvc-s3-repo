FROM ubuntu:24.04

RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        ca-certificates \
        gnupg \
        ruby && \
    rm -rf /var/lib/apt/lists/*

# https://github.com/deb-s3/deb-s3
RUN gem install --no-document deb-s3

COPY --from=ghcr.io/astral-sh/uv:0.11.6 /uv /bin/

RUN UV_TOOL_BIN_DIR=/usr/local/bin uv tool install --managed-python awscli
