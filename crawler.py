### crawler.py ###
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

BASE_URL = "https://quotes.toscrape.com/"

def is_internal_link(href):
    if not href:
        return False
    parsed = urlparse(href)
    return parsed.netloc == "" or parsed.netloc == urlparse(BASE_URL).netloc

def crawl_all_pages():
    visited = set()
    pages = {}
    url_to_id = {}
    id_to_url = {}
    to_visit = [BASE_URL]
    url_counter = 1

    while to_visit:
        url = to_visit.pop(0)
        if url in visited:
            continue

        response = requests.get(url)
        if response.status_code != 200 or "No quotes found!" in response.text:
            continue

        print(f"Crawling {url} ...")
        visited.add(url)
        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "head", "title", "meta", "[document]"]):
            tag.decompose()

        text = soup.get_text(separator=" ", strip=True).lower()

        page_id = str(url_counter)
        pages[page_id] = text
        url_to_id[url] = page_id
        id_to_url[page_id] = url
        url_counter += 1

        for a in soup.find_all("a", href=True):
            link = urljoin(BASE_URL, a["href"])
            if is_internal_link(link) and link not in visited:
                to_visit.append(link)

        time.sleep(6)

    return pages, id_to_url, url_to_id
