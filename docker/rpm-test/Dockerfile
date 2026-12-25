FROM fedora:41

RUN dnf install -y git && dnf clean all

COPY --from=ghcr.io/astral-sh/uv:0.11.6 /uv /bin/

RUN uv venv --managed-python --python 3.14 /opt/venv
ENV VIRTUAL_ENV="/opt/venv"
ENV PATH="$VIRTUAL_ENV/bin:$PATH"
