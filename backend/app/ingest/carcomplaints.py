import requests
from bs4 import BeautifulSoup

from .base import Ingestor, RawReview

BASE = "https://www.carcomplaints.com"

class CarComplaintsIngestor(Ingestor):
    def __init__(self, year: int, make: str, model: str):
        self.year, self.make, self.model = year, make.lower(), model.lower()

    def _list_url(self):
        return f"{BASE}/{self.make}/{self.model}/{self.year}/"

    def fetch(self):
        # NOTE: Obey robots.txt & site terms; consider caching, rate limiting, and requesting permission for production.
        url = self._list_url()
        r = requests.get(url, timeout=20)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        # This is a stub: map actual selectors after manual inspection.
        items = soup.select(".complaint")
        for it in items[:50]:
            title = it.select_one(".title").get_text(strip=True) if it.select_one(".title") else None
            body = it.get_text(" ", strip=True)
            yield RawReview(self.year, self.make, self.model, title, body, None, url, None)

