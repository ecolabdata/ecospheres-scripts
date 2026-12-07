from dataclasses import dataclass

import requests

ECOLOGIE_PROD = "https://ecologie.data.gouv.fr"
ECOLOGIE_DEMO = "https://demo.ecologie.data.gouv.fr"


def get_config(url: str) -> dict:
    """
    Fetch the resolved udata-front-kit config published by a deployed site.

    `url` is the site's URL (e.g. https://demo.ecologie.data.gouv.fr) or
    the URL of its site-config.json.
    """
    if not url.endswith(".json"):
        url = f"{url.rstrip('/')}/site-config.json"
    r = requests.get(url)
    r.raise_for_status()
    # SPA fallback serves index.html with a 200 when the file is missing
    if "json" not in r.headers.get("content-type", ""):
        raise ValueError(f"{url} did not return JSON (got {r.headers.get('content-type')})")
    return r.json()


@dataclass
class PageConfig:
    site: str
    url: str
    base_url: str
    page: str
    universe_query: dict


def get_page_config(site: str, url: str, page: str) -> PageConfig:
    config = get_config(url)
    if page not in config["pages"]:
        raise ValueError(f"Unknown page '{page}' in {url}")
    base_url = config["datagouvfr"]["base_url"]
    print(f"Loaded config from {url} for page '{page}': data.gouv.fr instance is {base_url}")
    return PageConfig(
        site = site,
        url = url,
        base_url = base_url,
        page = page,
        universe_query = config["pages"][page]["universe_query"],
    )
