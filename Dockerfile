FROM python:3.14-slim

RUN mkdir /app
WORKDIR /app

RUN apt-get update && \
    apt-get install -y --no-install-recommends curl ca-certificates build-essential git && \
    rm -rf /var/lib/apt/lists

ADD https://astral.sh/uv/install.sh /uv-installer.sh
RUN sh /uv-installer.sh && rm /uv-installer.sh
ENV PATH="/root/.local/bin/:$PATH"


COPY pyproject.toml uv.lock /app/

RUN uv sync --frozen

ADD . /app

RUN adduser app_user && chown app_user /app -R

USER app_user

RUN ["uv", "run", "manage.py", "collectstatic", "--noinput"]

CMD ["uv", "run", "gunicorn", "books.wsgi:application", "--bind", "0.0.0.0"]
EXPOSE 8080
LABEL name=codesage version=dev
