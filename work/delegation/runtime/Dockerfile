FROM python:3.13-slim-bookworm@sha256:e7eb637a371cde6969075753238611dfda78dc9eeea4b5790708ebf4f1addee7
# Build using only locally verified packages. No checkout, secrets or evaluation data.
COPY *.deb /packages/
RUN DEBIAN_FRONTEND=noninteractive apt-get -o Acquire::Retries=0 -y --no-install-recommends install /packages/*.deb >/tmp/install.log && dpkg --audit && /usr/bin/python3 -c "import uno,PIL" && chromium --version && chromedriver --version && soffice --version
ENV HOME=/tmp/client TZ=UTC LANG=C.UTF-8 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 GPG_KEY=""
USER 10001:10001
WORKDIR /tmp
