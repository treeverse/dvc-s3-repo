# Builds both the deb and rpm packages. Keep the base image old: the binary only
# runs on distributions with the same or a newer glibc.
FROM ubuntu:20.04

RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        build-essential \
        ca-certificates \
        git && \
    rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:0.11.6 /uv /bin/
COPY --from=goreleaser/nfpm:v2.49.2 /usr/bin/nfpm /bin/

RUN uv venv --managed-python --python 3.14 /opt/venv
ENV VIRTUAL_ENV="/opt/venv"
ENV PATH="$VIRTUAL_ENV/bin:$PATH"
