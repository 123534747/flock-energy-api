from __future__ import annotations

import re
import time
from typing import Any

import httpx
from bs4 import BeautifulSoup

from app.config import settings


class UrjaPortalError(Exception):
    """Base exception for Urja Portal errors."""


class UrjaAuthError(UrjaPortalError):
    """Raised when login fails."""


class UrjaNotFoundError(UrjaPortalError):
    """Raised when a requested resource is not found."""


_BREADCRUMB_RE = re.compile(r"^(?P<name>.*)\((?P<code>[A-Za-z0-9-]+)\)$")

_HIERARCHY_LEVELS = [
    "zone",
    "circle",
    "division",
    "subdivision",
    "substation",
    "feeder",
    "distribution_transformer",
]


class UrjaPortalClient:
    def __init__(self, base_url: str | None = None):
        self.base_url = (base_url or settings.BASE_URL).rstrip("/")

        self.client = httpx.Client(
            base_url=self.base_url,
            timeout=settings.REQUEST_TIMEOUT,
            follow_redirects=True,
        )

        self.last_login = None

    def close(self):
        self.client.close()

    def login(self):
    
        self.client.get("/login")

        payload = {
            "email": settings.EMAIL,
            "password": settings.PASSWORD,
        }

        headers = {
            "Origin": self.base_url,
            "Referer": f"{self.base_url}/login",
        }

        response = self.client.post(
            "/login",
            data=payload,
            headers=headers,
        )

        print("STATUS:", response.status_code)
        print("BODY:", response.text)
        print("COOKIES:", self.client.cookies)

        if response.status_code != 200:
            raise UrjaAuthError("Login failed")

        self.last_login = time.time()

    def ensure_logged_in(self):
        if (
            self.last_login is None
            or (time.time() - self.last_login) > settings.SESSION_TTL
        ):
            self.login()

    def search_meters(self, query: str, page: int = 1) -> dict[str, Any]:
        self.ensure_logged_in()

        response = self.client.get(
            "/portal/meters/search",
            params={
                "q": query,
                "page": page,
            },
        )

        if response.status_code == 404:
            raise UrjaNotFoundError("No meters found.")

        response.raise_for_status()
        return response.json()

    def get_meter_geo(self, meter_id: str) -> dict[str, Any]:
        self.ensure_logged_in()

        response = self.client.get(f"/portal/meters/{meter_id}/geo")

        if response.status_code == 404:
            raise UrjaNotFoundError("Meter not found.")

        response.raise_for_status()
        return response.json()

    def get_meter_energy(self, meter_id: str) -> list[dict[str, Any]]:
        self.ensure_logged_in()

        response = self.client.get(f"/portal/meters/{meter_id}/energy")

        if response.status_code == 404:
            raise UrjaNotFoundError("Meter not found.")

        response.raise_for_status()
        return response.json()

    def get_meter_details(self, meter_id: str) -> dict[str, Any]:
        self.ensure_logged_in()

        response = self.client.get(f"/meters/{meter_id}")

        if response.status_code == 404:
            raise UrjaNotFoundError("Meter not found.")

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        details = {}

        # Parse table rows
        for row in soup.find_all("tr"):
            cols = row.find_all(["th", "td"])

            if len(cols) >= 2:
                key = cols[0].get_text(strip=True)
                value = cols[1].get_text(strip=True)

                if key:
                    details[key] = value

        return details