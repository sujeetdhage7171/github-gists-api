# GitHub Gists API

A small FastAPI service that fetches a GitHub user's public gists from the GitHub API.

## Requirements

- Python 3.12 or later
- Docker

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