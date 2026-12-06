import requests
from fastapi import FastAPI, HTTPException

app = FastAPI()

GITHUB_GISTS_URL = "https://api.github.com/users/{username}/gists"


@app.get("/{username}")
def get_gists(username: str):
    try:
        response = requests.get(
            GITHUB_GISTS_URL.format(username=username),
            timeout=10,
        )
        response.raise_for_status()
    except requests.Timeout:
        raise HTTPException(
            status_code=504,
            detail="GitHub API request timed out.",
        )
    except requests.HTTPError as exc:
        status_code = exc.response.status_code if exc.response is not None else None
        if status_code == 404:
            raise HTTPException(status_code=404, detail="GitHub user not found.")
        if status_code == 429:
            raise HTTPException(
                status_code=429,
                detail="GitHub API rate limit exceeded.",
            )
        raise HTTPException(status_code=502, detail="GitHub API request failed.")
    except requests.RequestException:
        raise HTTPException(status_code=502, detail="Unable to reach GitHub API.")
    return response.json()
