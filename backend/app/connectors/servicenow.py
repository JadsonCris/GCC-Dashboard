from pathlib import Path
from io import BytesIO

import pandas as pd
import requests

class ServiceNowConnector:
    def __init__(self, url: str, timeout: int = 60):
        self.url = url
        self.timeout = timeout

    def fetch(self) -> pd.DataFrame:
        if not self.url:
            return pd.DataFrame()

        suffix = Path(self.url.split("?")[0]).suffix.lower()

        content = None
        if self.url.startswith(("http://", "https://")):
            response = requests.get(self.url, timeout=self.timeout)
            response.raise_for_status()
            content = BytesIO(response.content)

        source = content or self.url

        if suffix in {".xlsx", ".xls"}:
            return pd.read_excel(source)
        if suffix == ".json":
            return pd.read_json(source)
        if suffix == ".parquet":
            return pd.read_parquet(source)

        return pd.read_csv(source, encoding="cp1252")
