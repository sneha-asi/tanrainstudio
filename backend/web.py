"""Website reader (docs/lld.md §8.4): a brand's public page -> a draft brand kit for the brand to confirm.

Reads only what's on the page: name, description, colours in its CSS, fonts, logo, and copy for tone.
Nothing is invented; anything not found is listed as missing.
"""
from __future__ import annotations

import re
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import urljoin

import httpx

HEX = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
FONT = re.compile(r"font-family\s*:\s*([^;}{]+)", re.I)
NEUTRAL = {"#ffffff", "#000000", "#fff", "#000"}


class _P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta, self.links, self.imgs, self.text, self.css, self.title = {}, [], [], [], [], ""
        self._in = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta" and (a.get("name") or a.get("property")):
            self.meta[(a.get("name") or a.get("property")).lower()] = a.get("content", "")
        elif tag == "link":
            self.links.append(a)
        elif tag == "img":
            self.imgs.append(a)
        if a.get("style"):
            self.css.append(a["style"])
        self._in = tag

    def handle_endtag(self, tag):
        self._in = None

    def handle_data(self, data):
        if self._in == "title":
            self.title += data
        elif self._in == "style":
            self.css.append(data)
        elif self._in not in {"script", "style"} and data.strip():
            self.text.append(data.strip())


def read_html(html: str, url: str) -> dict:
    p = _P()
    p.feed(html)
    css = "\n".join(p.css)
    colours = [c.lower() for c in HEX.findall(css) if c.lower() not in NEUTRAL]
    fonts = [f.split(",")[0].strip().strip("'\"") for f in FONT.findall(css)]
    logo = next((i.get("src") for i in p.imgs if "logo" in " ".join(str(v) for v in i.values()).lower()), None)
    icon = next((l.get("href") for l in p.links if "icon" in (l.get("rel") or "")), None)
    kit = {
        "source": url,
        "name": p.meta.get("og:site_name") or p.title.strip() or None,
        "description": p.meta.get("description") or p.meta.get("og:description") or None,
        "colours": [c for c, _ in Counter(colours).most_common(5)],
        "fonts": list(dict.fromkeys(fonts))[:3],
        "logo": urljoin(url, logo or icon) if (logo or icon) else None,
        "copy_sample": " ".join(p.text)[:600],
    }
    kit["missing"] = [k for k in ("name", "description", "colours", "fonts", "logo") if not kit[k]]
    return kit


async def read_site(
    url: str, transport: httpx.AsyncBaseTransport | None = None, *, firecrawl_key: str | None = None,
) -> dict:
    if firecrawl_key:
        async with httpx.AsyncClient(timeout=35, transport=transport) as client:
            response = await client.post(
                "https://api.firecrawl.dev/v2/scrape",
                headers={"Authorization": f"Bearer {firecrawl_key}"},
                json={"url": url, "formats": ["rawHtml"], "onlyMainContent": False},
            )
            response.raise_for_status()
            payload = response.json()
            html = (payload.get("data") or {}).get("rawHtml")
            if not payload.get("success") or not isinstance(html, str):
                raise ValueError("Firecrawl returned no page HTML.")
            return read_html(html, url)
    async with httpx.AsyncClient(timeout=20, follow_redirects=True, transport=transport,
                                 headers={"User-Agent": "TanRainStudio-brand-reader/1.0"}) as c:
        r = await c.get(url)
        r.raise_for_status()
        return read_html(r.text, str(r.url))
