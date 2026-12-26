#!/usr/bin/env python3
"""Zero-dependency sitemap.xml -> llms.txt & AI crawler robots.txt generator.

Maintained by AI Brand Watch (https://brandwatchgeo.com/en/llms-txt-generator)
License: MIT
"""
from __future__ import annotations

import argparse
import html as html_lib
import ipaddress
import re
import socket
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse

MAX_FETCH_BYTES = 2 * 1024 * 1024
USER_AGENT = "AIBrandWatch-LLMSTxtGen/1.9.5 (+https://brandwatchgeo.com/en/llms-txt-generator)"

SEARCH_BOTS = ["OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Googlebot", "Bingbot"]
TRAINING_BOTS = ["GPTBot", "ClaudeBot", "Google-Extended", "CCBot"]

_TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.IGNORECASE | re.DOTALL)
_DESC_RE = re.compile(
    r'<meta[^>]+name=["\']description["\'][^>]+content=["\'](.*?)["\']'
    r'|<meta[^>]+content=["\'](.*?)["\'][^>]+name=["\']description["\']',
    re.IGNORECASE | re.DOTALL,
)


def _check_ip(addr: ipaddress.IPv4Address | ipaddress.IPv6Address, host: str) -> None:
    if (
        addr.is_private
        or addr.is_loopback
        or addr.is_link_local
        or addr.is_multicast
        or addr.is_reserved
        or addr.is_unspecified
    ):
        raise ValueError(f"SSRF guard blocked non-public IP for host '{host}': {addr}")


def validate_public_url(url: str, *, resolve_dns: bool = True) -> str:
    """Validate an http(s) URL and reject private, loopback, link-local, multicast, and reserved IPs."""
    raw = (url or "").strip()
    parsed = urlparse(raw)
    if parsed.scheme not in ("http", "https"):
        raise ValueError(f"Unsupported URL scheme '{parsed.scheme}'; only http/https allowed.")
    host = (parsed.hostname or "").strip().lower().rstrip(".")
    if not host:
        raise ValueError(f"URL is missing a hostname: {raw}")
    if host in ("localhost", "localhost.localdomain") or host.endswith(".localhost"):
        raise ValueError(f"SSRF guard blocked localhost URL: {raw}")

    try:
        literal_ip = ipaddress.ip_address(host)
    except ValueError:
        literal_ip = None

    if literal_ip is not None:
        _check_ip(literal_ip, host)
        return raw

    if resolve_dns:
        port = parsed.port or (443 if parsed.scheme == "https" else 80)
        try:
            infos = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
        except socket.gaierror as exc:
            raise ValueError(f"DNS lookup failed for '{host}': {exc}") from exc
        if not infos:
            raise ValueError(f"DNS lookup returned no addresses for '{host}'")
        for info in infos:
            ip_str = info[4][0]
            _check_ip(ipaddress.ip_address(ip_str), host)
    return raw


class _SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        validate_public_url(newurl, resolve_dns=True)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch_text(url: str, *, timeout_s: int = 12) -> str:
    validate_public_url(url, resolve_dns=True)
    opener = urllib.request.build_opener(_SafeRedirectHandler())
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with opener.open(req, timeout=timeout_s) as resp:
        data = resp.read(MAX_FETCH_BYTES + 1)
    if len(data) > MAX_FETCH_BYTES:
        raise ValueError(f"Response exceeded {MAX_FETCH_BYTES} byte limit: {url}")
    return data.decode("utf-8", errors="replace")


def _local_name(tag: str) -> str:
    return tag.split("}", 1)[1] if "}" in tag else tag


def parse_sitemap_xml(xml_text: str, *, max_urls: int = 50, depth: int = 0) -> list[str]:
    """Parse sitemap <urlset> or <sitemapindex> XML into deduplicated public URLs."""
    root = ET.fromstring(xml_text)
    root_name = _local_name(root.tag).lower()
    urls: list[str] = []
    seen: set[str] = set()

    def add_url(loc: str) -> None:
        cleaned = loc.strip()
        if not cleaned or cleaned in seen or len(urls) >= max_urls:
            return
        try:
            validate_public_url(cleaned, resolve_dns=False)
        except ValueError:
            return
        seen.add(cleaned)
        urls.append(cleaned)

    if root_name == "sitemapindex" and depth < 2:
        for child in root:
            if _local_name(child.tag).lower() != "sitemap":
                continue
            loc_el = next((c for c in child if _local_name(c.tag).lower() == "loc"), None)
            if loc_el is None or not (loc_el.text or "").strip():
                continue
            if len(urls) >= max_urls:
                break
            sub_url = loc_el.text.strip()
            try:
                sub_xml = fetch_text(sub_url)
                for found in parse_sitemap_xml(sub_xml, max_urls=max_urls - len(urls), depth=depth + 1):
                    add_url(found)
            except (urllib.error.URLError, ET.ParseError, ValueError, OSError):
                continue
        return urls

    for child in root:
        if _local_name(child.tag).lower() != "url":
            continue
        loc_el = next((c for c in child if _local_name(c.tag).lower() == "loc"), None)
        if loc_el is not None and loc_el.text:
            add_url(loc_el.text)
            if len(urls) >= max_urls:
                break
    return urls


def extract_page_meta(url: str) -> tuple[str, str]:
    """Opt-in metadata fetcher returning (title, description)."""
    try:
        body = fetch_text(url, timeout_s=8)
    except (urllib.error.URLError, ValueError, OSError):
        return "", ""
    t_match = _TITLE_RE.search(body)
    d_match = _DESC_RE.search(body)
    title = html_lib.unescape(re.sub(r"\s+", " ", t_match.group(1)).strip()) if t_match else ""
    raw_desc = (d_match.group(1) or d_match.group(2) or "") if d_match else ""
    desc = html_lib.unescape(re.sub(r"\s+", " ", raw_desc).strip())
    return title, desc


def slug_to_title(url: str) -> str:
    parsed = urlparse(url)
    path = parsed.path.strip("/")
    if not path:
        return "Home"
    last = path.split("/")[-1]
    last = re.sub(r"\.(html?|php|aspx)$", "", last, flags=re.IGNORECASE)
    words = [w for w in re.split(r"[-_]+", last) if w]
    if not words:
        return path
    return " ".join(w.capitalize() if not w.isupper() else w for w in words)


def section_for_url(url: str) -> str:
    parsed = urlparse(url)
    segs = [s for s in parsed.path.split("/") if s]
    if not segs:
        return "Core Pages"
    head = segs[0].lower()
    mapping = {
        "docs": "Documentation",
        "guides": "Guides",
        "tools": "Tools",
        "reports": "Reports & Benchmarks",
        "blog": "Articles",
        "en": "English",
        "zh": "Chinese",
        "pricing": "Pricing & Plans",
        "services": "Services",
    }
    return mapping.get(head, head.replace("-", " ").replace("_", " ").title())


def render_llms_txt(
    urls: list[str],
    *,
    site_name: str,
    summary: str,
    fetch_meta: bool = False,
) -> str:
    grouped: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    for url in urls:
        title, desc = extract_page_meta(url) if fetch_meta else ("", "")
        if not title:
            title = slug_to_title(url)
        grouped[section_for_url(url)].append((title, url, desc))

    lines = [f"# {site_name}", "", f"> {summary}", ""]
    for sec in sorted(grouped.keys(), key=lambda s: (0 if s == "Core Pages" else 1, s)):
        lines.append(f"## {sec}")
        for title, url, desc in grouped[sec]:
            if desc:
                lines.append(f"- [{title}]({url}): {desc[:180]}")
            else:
                lines.append(f"- [{title}]({url})")
        lines.append("")

    lines.extend(
        [
            "---",
            "Generated with `llms_txt_gen.py` (MIT) · Browser version & AI crawler checker: https://brandwatchgeo.com/en/llms-txt-generator",
            "",
        ]
    )
    return "\n".join(lines)


def render_robots_txt(sitemap_url: str | None, *, block_training: bool = False) -> str:
    lines = [
        "# AI Crawler robots.txt split template (RFC 9309)",
        "# Generated by llms_txt_gen.py · Check live access: https://brandwatchgeo.com/en/ai-crawler-checker",
        "",
        "User-agent: *",
        "Allow: /",
        "",
        "# Live AI Search & Retrieval Crawlers (keep allowed for citations)",
    ]
    for bot in SEARCH_BOTS:
        lines.extend([f"User-agent: {bot}", "Allow: /", ""])

    if block_training:
        lines.append("# Bulk Model Training Crawlers (blocked while keeping live search open)")
        for bot in TRAINING_BOTS:
            lines.extend([f"User-agent: {bot}", "Disallow: /", ""])
    else:
        lines.append("# Model Training Crawlers (currently allowed; pass --block-training to disallow)")
        for bot in TRAINING_BOTS:
            lines.extend([f"User-agent: {bot}", "Allow: /", ""])

    if sitemap_url:
        lines.append(f"Sitemap: {sitemap_url}")
    lines.append("")
    return "\n".join(lines)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(
        description="Zero-dependency sitemap.xml -> llms.txt & AI crawler robots.txt generator."
    )
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--sitemap", help="Local sitemap.xml path or public http(s) sitemap URL")
    src.add_argument("--urls", help="Comma-separated list of public URLs (offline mode)")
    ap.add_argument("--site-name", default="My Site", help="Heading name for llms.txt")
    ap.add_argument(
        "--summary",
        default="Concise machine-readable index of canonical public pages for AI search engines.",
        help="One-line summary blockquote for llms.txt",
    )
    ap.add_argument("--max-urls", type=int, default=50, help="Maximum URLs to include (default: 50)")
    ap.add_argument("--fetch-meta", action="store_true", help="Fetch HTML <title> and meta description (opt-in)")
    ap.add_argument("--out", default="", help="Write llms.txt to file instead of stdout")
    ap.add_argument("--robots-out", default="", help="Optional output path for AI crawler robots.txt template")
    ap.add_argument(
        "--block-training",
        action="store_true",
        help="Disallow GPTBot, ClaudeBot, Google-Extended, CCBot while allowing search bots",
    )
    return ap.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    sitemap_url_for_robots: str | None = None

    if args.sitemap:
        raw_src = args.sitemap.strip()
        if raw_src.lower().startswith(("http://", "https://")):
            validate_public_url(raw_src, resolve_dns=True)
            xml_text = fetch_text(raw_src)
            sitemap_url_for_robots = raw_src
        else:
            xml_text = Path(raw_src).read_text(encoding="utf-8")
        urls = parse_sitemap_xml(xml_text, max_urls=max(1, args.max_urls))
    else:
        urls = []
        seen: set[str] = set()
        for part in args.urls.split(","):
            u = part.strip()
            if not u or u in seen:
                continue
            validate_public_url(u, resolve_dns=False)
            seen.add(u)
            urls.append(u)
            if len(urls) >= max(1, args.max_urls):
                break

    if not urls:
        print("Error: no valid public URLs found.", file=sys.stderr)
        return 2

    if args.site_name == "My Site":
        host = urlparse(urls[0]).hostname or "My Site"
        site_name = host.removeprefix("www.")
    else:
        site_name = args.site_name

    if not sitemap_url_for_robots:
        p = urlparse(urls[0])
        if p.scheme in ("http", "https") and p.netloc:
            sitemap_url_for_robots = f"{p.scheme}://{p.netloc}/sitemap.xml"

    llms_txt = render_llms_txt(
        urls,
        site_name=site_name,
        summary=args.summary,
        fetch_meta=args.fetch_meta,
    )

    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(llms_txt, encoding="utf-8")
    else:
        sys.stdout.write(llms_txt)

    if args.robots_out:
        robots_path = Path(args.robots_out)
        robots_path.parent.mkdir(parents=True, exist_ok=True)
        robots_path.write_text(
            render_robots_txt(sitemap_url_for_robots, block_training=args.block_training),
            encoding="utf-8",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
