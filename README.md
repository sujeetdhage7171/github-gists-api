# GitHub Gists API

A small FastAPI service that fetches a GitHub user's public gists from the GitHub API.

## Requirements

- Python 3.12 or later
- Docker (optional, for containerized use)

## Install

Install the Python dependencies:

```bash
python -m pip install -r requirements.txt
```

## Test

Run the test suite:

```bash
python -m pytest -q
```

The test calls GitHub's API for the `octocat` user, so it requires network access.

## Run locally

Start the development server:

```bash
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Request a user's gists at `http://127.0.0.1:8000/{username}`, for example:

```text
http://127.0.0.1:8000/octocat
```

Interactive API documentation is available at `http://127.0.0.1:8000/docs`.

The service returns GitHub's JSON response. It reports user not found as `404`, rate limiting as `429`, request timeouts as `504`, and other GitHub API failures as `502`.

## Build and run with Docker

Build the image:

```bash
docker build -t github-gists-api .
```

Run the container:

```bash
docker run --rm -p 8080:8080 github-gists-api
```

Then visit `http://localhost:8080/octocat`.