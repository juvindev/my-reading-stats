"""Shared GraphQL client for Hardcover."""

from typing import Any

import httpx

from .config import API_URL, API_TOKEN


class HardcoverError(RuntimeError):
    """The Hardcover request failed or returned unusable data."""


def request_data(
    query: str,
    variables: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Run a GraphQL query and return the contents of its data field."""

    token = API_TOKEN

    if token.lower().startswith("bearer "):
        token = token[7:].strip()

    headers = {
        "Authorization": f"Bearer {token}",
        "User-Agent": "my-reading-stats/0.1",
    }

    try:
        response = httpx.post(
            API_URL,
            headers=headers,
            json={
                "query": query,
                "variables": variables or {},
            },
            timeout=20,
        )

        response.raise_for_status()
        result = response.json()

    except httpx.HTTPStatusError as exc:
        raise HardcoverError(
            f"Hardcover returned HTTP {exc.response.status_code}."
        ) from exc

    except httpx.RequestError as exc:
        raise HardcoverError(
            "Could not reach Hardcover."
        ) from exc

    except ValueError as exc:
        raise HardcoverError(
            "Hardcover returned invalid JSON."
        ) from exc

    if not isinstance(result, dict):
        raise HardcoverError("Unexpected GraphQL response format.")

    # A successful HTTP request can still contain GraphQL errors.
    if result.get("errors"):
        messages = [
            str(error.get("message", "Unknown error"))
            for error in result["errors"]
            if isinstance(error, dict)
        ]

        raise HardcoverError(
            "GraphQL error: " + ("; ".join(messages) or "Unknown error")
        )

    if not isinstance(result.get("data"), dict):
        raise HardcoverError("Hardcover returned no data.")

    return result["data"]