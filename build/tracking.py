"""Affiliate tracking for every page this site builds.

Called from build.py's write() for each .html file. It:
  1. tags every affiliate link with the site code and the page it sits on, so
     each network's report shows which site AND which page earned the sale;
  2. fails the build if a sponsored link points somewhere this file doesn't
     know how to track (so an untracked link can't go live by accident);
  3. warns when one Travelpayouts short link is used on more than one page
     (tpx.lu links carry a fixed sub-ID, so each page needs its own link).

Sub-ID format everywhere: <site code>-<page>, e.g. pvg-destinations-boquete.
The home page is <site code>-home.
"""
import re
import sys
import urllib.parse as up
from collections import defaultdict

# Networks whose reports only show one referral code per site (no sub-ID field).
SITE_LEVEL_ONLY = {"contenedorpro.com", "travelingmailbox.com", "www.italki.com", "www.shipito.com"}
# Travelpayouts brands that only offer ready-made links (no per-page sub-ID possible).
TPX_SHARED_OK = {"gigsky.tpx.lu"}

_TPX_PAGES = defaultdict(set)
_ERRORS = []


def page_key(code, rel):
    p = rel.lstrip("/")
    p = re.sub(r"(^|/)index\.html$", "", p).strip("/")
    p = re.sub(r"\.html$", "", p)
    slug = re.sub(r"[^a-z0-9]+", "-", p.lower()).strip("-") or "home"
    return f"{code}-{slug}"[:80]


def _set(url, **params):
    u = up.urlsplit(url)
    q = up.parse_qsl(u.query, keep_blank_values=True)
    keys = {k.lower() for k in params}
    q = [(k, v) for k, v in q if k.lower() not in keys] + list(params.items())
    return up.urlunsplit(u._replace(query=up.urlencode(q, quote_via=up.quote, safe="")))


def tag_url(url, code, sub):
    """Return (new_url, status). status is 'page', 'site', 'tpx' or None (unknown)."""
    host = up.urlsplit(url).netloc.lower()
    if host.endswith("getyourguide.com") and "partner_id=" in url:
        return _set(url, cmp=sub), "page"
    if host.endswith("viator.com") and "pid=" in url:
        return _set(url, campaign=sub), "page"
    if host.endswith("discovercars.com") and "a_aid=" in url:
        return _set(url, data1=sub), "page"
    if host == "safetywing.com" and "referenceID=" in url:
        return _set(url, utm_campaign=code, utm_content=sub), "page"
    if host == "wise.prf.hn":
        new = re.sub(r"/pubref:[^/?#]*", "", url).rstrip("/") + f"/pubref:{sub}"
        return new, "page"
    if host.endswith(".sjv.io") or host.endswith(".pxf.io") or host.endswith(".7eer.net"):  # Impact
        return _set(url, subId1=sub), "page"
    if host == "www.internationalinsurance.com" and "a_bid=" in url:
        return _set(url, utm_campaign=sub), "page"
    if host.endswith("tpx.lu"):
        return url, "tpx"
    if host in SITE_LEVEL_ONLY:
        return url, "site"
    return url, None


_A = re.compile(r'<a\s[^>]*>', re.S)


def tag_html(html, code, rel):
    sub = page_key(code, rel)

    def fix(m):
        tag = m.group(0)
        h = re.search(r'href="(https?://[^"]+)"', tag)
        if not h:
            return tag
        raw = h.group(1)
        url = raw.replace("&amp;", "&")
        new, status = tag_url(url, code, sub)
        sponsored = "sponsored" in tag
        if status is None:
            if sponsored:
                _ERRORS.append(f"{rel}: sponsored link with no known tracking: {url}")
            return tag
        if status == "tpx":
            host = up.urlsplit(url).netloc.lower()
            if host not in TPX_SHARED_OK:
                _TPX_PAGES[url].add(sub)
        if not sponsored:
            _ERRORS.append(f"{rel}: affiliate link missing rel=sponsored: {url}")
        return tag.replace(f'href="{raw}"', 'href="' + new.replace("&", "&amp;") + '"')

    return _A.sub(fix, html)


def finish():
    """Call once at the end of the build."""
    shared = {u: p for u, p in _TPX_PAGES.items() if len(p) > 1}
    if shared:
        print(f"TRACKING WARNING: {len(shared)} Travelpayouts link(s) are used on more than one page; "
              "sales from those pages can't be told apart. Create one link per page (sub-ID = page code):")
        for u, p in sorted(shared.items()):
            print("  ", u, "->", ", ".join(sorted(p)))
    if _ERRORS:
        print("TRACKING ERRORS:")
        for e in _ERRORS:
            print("  ", e)
        sys.exit("Build stopped: fix the affiliate links above.")
