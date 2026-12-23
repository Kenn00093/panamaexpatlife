"""Short <title> tags (about 60 characters) so Google does not cut them off. Page headings are unchanged."""
import html

from config import SITE_NAME

SHORT_TITLES = {
    '/': 'Panama Expat Life: Moving to and Living in Panama',
    '/getting-your-mail-in-panama/': 'Getting Your Mail in Panama: PO Boxes and Virtual Mailboxes',
}


def short_title(path, title):
    """Title tag text: a short version where one is set, and the site name only when it fits (Google shows it anyway)."""
    title = SHORT_TITLES.get(path, title)
    full = title if SITE_NAME in title else f"{title} | {SITE_NAME}"
    return full if len(html.unescape(full)) <= 62 else title.replace(f" | {SITE_NAME}", "")
