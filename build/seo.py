"""Site structure, contextual internal linking and title rules for PanamaExpatLife.

SECTIONS groups every guide into a topic hub at /guides/<key>/. Hubs give each page a
three-level breadcrumb (Home > hub > page), a place in the home page and footer, and
links to every sibling page. link_page() adds in-text links to the first natural mention
of key topics, so every guide links to related guides inside its own prose.
"""
import re

# (key, hub title, intro, [slugs in reading order])
SECTIONS = [
    ("getting-started", "Getting started",
     "Where to begin: the honest pros and cons, safety, your scouting trip and your first month in Panama.",
     ["start-here", "pros-and-cons-of-living-in-panama", "is-panama-safe", "flying-to-panama",
      "where-to-stay", "renting-a-car", "travel-insurance", "first-30-days"]),
    ("compare", "Panama compared",
     "How Panama stacks up against the other countries retirees and remote workers consider.",
     ["panama-vs-costa-rica", "panama-vs-mexico-vs-ecuador", "panama-vs-belize"]),
    ("where-to-live", "Where to live",
     "Every expat region and town, with climate, healthcare, costs and community compared.",
     ["where-to-live", "panama-city-neighbourhoods", "living-in-coronado", "living-in-el-valle",
      "living-in-boquete", "living-in-david-and-volcan", "living-in-pedasi",
      "living-in-chitre-and-las-tablas", "living-in-santa-catalina", "living-in-bocas-del-toro",
      "living-on-taboga-and-contadora", "boquete-vs-coronado", "rainy-season-by-region"]),
    ("residency", "Residency and paperwork",
     "Visas, documents, ID cards and licences: the paperwork side of moving to Panama.",
     ["residency", "residency-documents", "cedula-and-residency-card", "remote-work-visa",
      "panama-drivers-licence"]),
    ("money", "Money and taxes",
     "Banking, moving money, pensions, retiree discounts, taxes at home and the real cost of living.",
     ["money", "banks-in-panama-for-expats", "moving-money", "cost-of-living", "electricity-and-utilities",
      "retiring-on-a-pension", "pensionado-discounts", "us-taxes-for-americans-in-panama",
      "leaving-canada-for-panama"]),
    ("health", "Health and later life",
     "Hospitals, health insurance, Medicare and planning for care as you get older.",
     ["healthcare", "expat-health-insurance", "hospitals-in-panama-city", "medicare-and-panama",
      "ageing-in-panama"]),
    ("moving", "Moving and housing",
     "Shipping your belongings, pets and cars, renting and buying a home, and getting connected.",
     ["moving", "moving-to-panama-with-pets", "shipping-a-car-to-panama", "housing", "renting-long-term",
      "phones-and-internet", "vpn-and-streaming", "getting-your-mail-in-panama"]),
    ("daily-life", "Daily life",
     "Spanish, friends, schools and household help: the everyday side of living in Panama.",
     ["learning-spanish", "making-friends-expat-community", "international-schools",
      "hiring-household-help"]),
]

SECTION_OF = {s: key for key, _, _, slugs in SECTIONS for s in slugs}
SECTION_TITLE = {key: title for key, title, _, _ in SECTIONS}


def hub_path(key):
    return f"/guides/{key}/"


MAX_NEW = 6

# (regex, target slug). Order = priority. First mention in body text only.
_TERMS = [
    (r"Pensionado discounts?|retiree discounts?", "pensionado-discounts"),
    (r"Friendly Nations|Pensionado(?: visa)?", "residency"),
    (r"remote[- ]worker visa|digital nomad visa|remote workers?", "remote-work-visa"),
    (r"apostill(?:e|ed|es)|police (?:record )?check", "residency-documents"),
    (r"cédula|residency card", "cedula-and-residency-card"),
    (r"Medicare", "medicare-and-panama"),
    (r"private hospitals?", "hospitals-in-panama-city"),
    (r"health insurance", "expat-health-insurance"),
    (r"assisted living|caregivers?", "ageing-in-panama"),
    (r"Costa Rica", "panama-vs-costa-rica"),
    (r"Belize", "panama-vs-belize"),
    (r"Mexico|Ecuador", "panama-vs-mexico-vs-ecuador"),
    (r"Boquete or Coronado", "boquete-vs-coronado"),
    (r"Boquete", "living-in-boquete"),
    (r"Coronado", "living-in-coronado"),
    (r"Pedasí", "living-in-pedasi"),
    (r"Bocas del Toro", "living-in-bocas-del-toro"),
    (r"El Valle(?: de Antón)?", "living-in-el-valle"),
    (r"Volcán", "living-in-david-and-volcan"),
    (r"Chitré|Las Tablas", "living-in-chitre-and-las-tablas"),
    (r"Santa Catalina", "living-in-santa-catalina"),
    (r"Taboga|Contadora", "living-on-taboga-and-contadora"),
    (r"Costa del Este|El Cangrejo|Casco Viejo|Punta Pacífica", "panama-city-neighbourhoods"),
    (r"rainy season", "rainy-season-by-region"),
    (r"air conditioning|electricity bills?", "electricity-and-utilities"),
    (r"Social Security|CPP|OAS", "retiring-on-a-pension"),
    (r"IRS|foreign earned income", "us-taxes-for-americans-in-panama"),
    (r"non-residen(?:t|cy)|departure tax", "leaving-canada-for-panama"),
    (r"bank account", "banks-in-panama-for-expats"),
    (r"moving money|wire transfers?|bank wire", "moving-money"),
    (r"cost of living", "cost-of-living"),
    (r"household help|housekeepers?|gardeners?", "hiring-household-help"),
    (r"international schools?|bilingual schools?", "international-schools"),
    (r"expat community|expat groups", "making-friends-expat-community"),
    (r"leases?|long-term rentals?", "renting-long-term"),
    (r"(?:a|your) (?:dog|cat|pet)|pets", "moving-to-panama-with-pets"),
    (r"(?:ship|import)(?:ping)? (?:a|your) car", "shipping-a-car-to-panama"),
    (r"household goods|container", "moving"),
    (r"driver's licence|driving licence", "panama-drivers-licence"),
    (r"rental car|rent a car|car rental", "renting-a-car"),
    (r"travel insurance", "travel-insurance"),
    (r"eSIM|SIM card", "phones-and-internet"),
    (r"VPN|streaming", "vpn-and-streaming"),
    (r"virtual mailbox|mail forwarding", "getting-your-mail-in-panama"),
    (r"Spanish lessons|learn(?:ing)? Spanish|Spanish tutors?", "learning-spanish"),
    (r"crime|earthquakes?", "is-panama-safe"),
    (r"scouting trip", "where-to-stay"),
    (r"Tocumen", "flying-to-panama"),
    (r"first month", "first-30-days"),
    (r"buying property|buy(?:ing)? a home", "housing"),
    (r"roadmap|step-by-step plan", "start-here"),
    (r"Boquete or Coronado|mountains or (?:the )?beach", "boquete-vs-coronado"),
    (r"school runs?|schools? for (?:children|kids)", "international-schools"),
]
TERMS = [(re.compile(r"(?<![\w/-])(?:" + p + r")(?![\w-])"), "/" + t + "/") for p, t in _TERMS]
TOKEN = re.compile(r"(<[^>]+>)")


def link_page(path, body):
    """Return (body, added): first natural mention of key topics linked, max MAX_NEW."""
    used = set(re.findall(r'href="(/[^"#?]*)"', body)) | {path}
    parts = TOKEN.split(body)
    stack = []
    added = 0
    for i, part in enumerate(parts):
        if part.startswith("<"):
            m = re.match(r"<(/?)([a-z0-9]+)", part)
            if m and m.group(2) in ("a", "h2", "h3", "p", "li", "td", "th", "strong", "em", "caption"):
                if m.group(1):
                    for j in range(len(stack) - 1, -1, -1):
                        if stack[j] == m.group(2):
                            del stack[j:]
                            break
                elif not part.endswith("/>"):
                    stack.append(m.group(2))
            continue
        if added >= MAX_NEW or not part.strip():
            continue
        if any(t in stack for t in ("a", "h2", "h3", "th", "caption")):
            continue
        if not any(t in stack for t in ("p", "li", "td")):
            continue
        for rx, target in TERMS:
            if target in used:
                continue
            mm = rx.search(part)
            if not mm:
                continue
            parts[i] = part[:mm.start()] + f'<a href="{target}">{mm.group(0)}</a>' + part[mm.end():]
            used.add(target)
            added += 1
            break
    return "".join(parts), added


SUFFIX = " | Panama Expat Life"


def seo_title(title):
    """Add the brand to titles that lack it when it still fits in about 70 characters."""
    if "Panama Expat Life" in title:
        return title
    return title + SUFFIX if len(title) + len(SUFFIX) <= 70 else title


# Search titles and meta descriptions tuned to fit results pages (about 60 and 155 characters).
META = {
    "living-in-boquete": {"title": "Living in Boquete, Panama: Costs, Climate and Community"},
    "expat-health-insurance": {"title": "Expat Health Insurance in Panama: Local vs International",
        "description": "How to choose health insurance in Panama: local vs international plans, age limits, pre-existing conditions, deductibles and evacuation cover."},
    "living-in-david-and-volcan": {"title": "Living in David and Volcán, Chiriquí, Panama"},
    "where-to-stay": {"title": "Where to Stay on a Panama Scouting Trip",
        "description": "Where to base yourself on a Panama scouting trip, region by region, so you can compare towns the way residents actually live in them."},
    "flying-to-panama": {"title": "Flying to Panama: Airports and Direct Flights",
        "description": "Flying to Panama: Tocumen and the regional airports, direct flights from North America and Europe, and getting around when you land."},
    "remote-work-visa": {"title": "Panama Digital Nomad Visa (Remote Worker) Explained"},
    "phones-and-internet": {"title": "Phones and Internet in Panama: SIMs, eSIMs, Home Wi-Fi"},
    "living-in-coronado": {"title": "Living in Coronado, Panama: Expat Beach Life"},
    "first-30-days": {"title": "Your First 30 Days in Panama: New Arrival Checklist"},
    "renting-a-car": {"title": "Renting a Car in Panama: Insurance, Tolls and Tips",
        "description": "Renting a car in Panama: mandatory insurance, deposits, tolls, police checkpoints and tips for driving between towns on a scouting trip."},
    "living-in-pedasi": {"title": "Living in Pedasí and the Azuero Peninsula"},
    "retiring-on-a-pension": {"title": "Retiring in Panama on Social Security, CPP or OAS"},
    "moving-money": {"title": "Moving Money to Panama: Transfers, Wires and Fees",
        "description": "How to move money to Panama: bank wires, transfer services, fees, source-of-funds paperwork and how to avoid wire fraud."},
    "residency-documents": {"title": "Panama Residency Documents: Apostilles and Police Checks"},
    "healthcare": {"title": "Healthcare in Panama for Expats: Hospitals and Insurance"},
    "is-panama-safe": {"title": "Is Panama Safe for Expats? Crime and Natural Hazards",
        "description": "How safe Panama is for expats in 2026: government travel advice, areas to avoid, everyday crime, road safety, earthquakes and flooding."},
    "residency": {"title": "Panama Residency Visas: Pensionado, Friendly Nations",
        "description": "How Panama's main residency routes work in 2026: the Pensionado retiree visa, Friendly Nations and the Qualified Investor programme."},
    "panama-vs-mexico-vs-ecuador": {"title": "Panama vs Mexico vs Ecuador for Retirees (2026)"},
    "living-in-bocas-del-toro": {"title": "Living in Bocas del Toro, Panama: Island Life Guide"},
    "hiring-household-help": {"description": "Hiring a housekeeper, gardener or caregiver in Panama: the 2026 domestic worker minimum wage, social security, the thirteenth month and contracts."},
    "ageing-in-panama": {"description": "Planning for later life in Panama: hospitals, home care and caregivers, assisted living, wills, medical directives and keeping insurance."},
    "where-to-live": {"description": "Panama's expat regions compared: Panama City, the Pacific beaches, the highlands, the Azuero Peninsula, the Caribbean and the islands."},
    "cost-of-living": {"description": "What drives the cost of living in Panama for expats: housing, air conditioning, food and healthcare, and how costs differ by region."},
    "start-here": {"description": "A plain-English roadmap for moving to Panama: visit first, choose a region and a residency route, sort healthcare and banking, then scout."},
    "medicare-and-panama": {"description": "Does Medicare work in Panama? Why original Medicare won't pay there, the Part B decision, Advantage emergency cover and insurance options."},
    "us-taxes-for-americans-in-panama": {"description": "What Americans in Panama owe the IRS: filing rules, the 2026 foreign earned income exclusion, FBAR and FATCA, and Panama's territorial tax."},
}
