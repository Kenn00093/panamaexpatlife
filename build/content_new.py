"""Combines the November 2026 pages and fills in their link tokens."""

import re

import content2 as c2
from content2 import PAGES2, pp, wise
from content3 import PAGES3
from content4 import PAGES4

from booking import booking_link

TOKENS = {
    "BOOKING_PANAMA": booking_link("Panama", "Booking.com"),
    "DISCOVERCARS": c2.DISCOVERCARS, "ECONOMYBOOKINGS": c2.ECONOMYBOOKINGS, "QEEQ": c2.QEEQ,
    "AIRALO": c2.AIRALO, "SAILY": c2.SAILY, "GIGSKY": c2.GIGSKY,
    "KIWITAXI": c2.KIWITAXI, "WELCOME": c2.WELCOME, "AVIASALES": c2.AVIASALES,
    "SAFETYWING": c2.SAFETYWING, "ICI": c2.ICI, "GENKI_TRAVELER": c2.GENKI_TRAVELER, "GENKI_NATIVE": c2.GENKI_NATIVE, "CONTENEDOR": c2.CONTENEDOR,
    "ITALKI": c2.ITALKI, "PREPLY": c2.PREPLY, "ROCKET": c2.ROCKET, "MAILBOX": c2.MAILBOX, "NORDVPN": c2.NORDVPN, "SURFSHARK": c2.SURFSHARK, "SURFSHARK_SCAM": c2.SURFSHARK_SCAM,
    "GYG_BOQUETE": c2.GYG_BOQUETE, "GYG_BOCAS": c2.GYG_BOCAS, "GYG_CITY": c2.GYG_CITY,
    "WISE_COMPARE": wise("compare-countries"), "WISE_PENSION": wise("retiring-on-a-pension"),
    "WISE_NOMAD": wise("remote-work-visa"), "WISE_FIRST30": wise("first-30-days"),
    "WISE_CANADA": wise("leaving-canada"), "WISE_BANKS": wise("banks-in-panama"),
    "PP_BOQUETE": pp("/boquete-real-estate-invest-retire-buy", "Panama Properties"),
    "PP_CORONADO": pp("/coronado-chame-sancarlos-real-estate-for-sale", "Panama Properties"),
    "PP_CITY": pp("/panama-city-real-estate-for-sale-investment-condos", "Panama Properties' Panama City listings"),
    "PP_PEDASI": pp("/pedasi-panama-real-estate-invest-retire", "Panama Properties in Pedasí"),
    "PP_AZUERO": pp("/azuero-peninsula-real-estate", "across the Azuero Peninsula"),
}


def fill(s):
    def rep(m):
        return TOKENS[m.group(1)]
    out = re.sub(r"\{([A-Z0-9_]+)\}", rep, s)
    assert "{" not in out, "unfilled token"
    return out


# Per-page Travelpayouts links (sub IDs pel-<page>-<brand>, created 29 Nov 2026).
PER_PAGE = {
    "first-30-days": {"https://airalo.tpx.lu/A0bmF3qo": "https://airalo.tpx.lu/B19CAPQM", "https://saily.tpx.lu/zDFW3eir": "https://saily.tpx.lu/3rijbq4F",
                      "https://kiwitaxi.tpx.lu/ImrsLPQm": "https://kiwitaxi.tpx.lu/cXK2RKio", "https://tpx.lu/9BiSXgRl": "https://tpx.lu/GFifgDQ7"},
    "living-in-bocas-del-toro": {"https://aviasales.tpx.lu/yimjiz1K": "https://aviasales.tpx.lu/umLP4A9X"},
    "living-in-boquete": {"https://qeeq.tpx.lu/uiJkN7pL": "https://qeeq.tpx.lu/Nleneuct"},
    "living-in-coronado": {"https://economybookings.tpx.lu/PffIAzlP": "https://economybookings.tpx.lu/6IWs11iO", "https://kiwitaxi.tpx.lu/ImrsLPQm": "https://kiwitaxi.tpx.lu/cx9dPfXn",
                           "https://tpx.lu/9BiSXgRl": "https://tpx.lu/soFHReZh"},
    "living-in-david-and-volcan": {"https://economybookings.tpx.lu/PffIAzlP": "https://economybookings.tpx.lu/pCXwRA1C"},
    "living-in-pedasi": {"https://qeeq.tpx.lu/uiJkN7pL": "https://qeeq.tpx.lu/yeZP8LG2"},
    "panama-city-neighbourhoods": {"https://airalo.tpx.lu/A0bmF3qo": "https://airalo.tpx.lu/8k2lE2ji", "https://saily.tpx.lu/zDFW3eir": "https://saily.tpx.lu/eaQ1GNqQ"},
    "panama-drivers-licence": {"https://economybookings.tpx.lu/PffIAzlP": "https://economybookings.tpx.lu/TP1nTUtP", "https://qeeq.tpx.lu/uiJkN7pL": "https://qeeq.tpx.lu/WOGkBCh6"},
    "panama-vs-costa-rica": {"https://aviasales.tpx.lu/yimjiz1K": "https://aviasales.tpx.lu/CftgBwu4"},
    "panama-vs-mexico-vs-ecuador": {"https://aviasales.tpx.lu/yimjiz1K": "https://aviasales.tpx.lu/voyB12ZF"},
    "remote-work-visa": {"https://airalo.tpx.lu/A0bmF3qo": "https://airalo.tpx.lu/Cn8RVbI6", "https://saily.tpx.lu/zDFW3eir": "https://saily.tpx.lu/CUKDb6sj"},
    "shipping-a-car-to-panama": {"https://economybookings.tpx.lu/PffIAzlP": "https://economybookings.tpx.lu/NtBsuqfV", "https://qeeq.tpx.lu/uiJkN7pL": "https://qeeq.tpx.lu/veDu8Ikv"},
    "panama-vs-belize": {"https://aviasales.tpx.lu/yimjiz1K": "https://aviasales.tpx.lu/NzBH7F0r"},
    "vpn-and-streaming": {"https://airalo.tpx.lu/A0bmF3qo": "https://airalo.tpx.lu/P9Vb8kNW", "https://saily.tpx.lu/zDFW3eir": "https://saily.tpx.lu/caRluz2M"},
}

NEW_PAGES = []
for p in PAGES2 + PAGES3 + PAGES4:
    p = dict(p)
    p.setdefault("checked", "2026-11-29")
    p["body"] = fill(p["body"])
    for old, new in PER_PAGE.get(p["slug"], {}).items():
        assert old in p["body"], (p["slug"], old)
        p["body"] = p["body"].replace(old, new)
    NEW_PAGES.append(p)

NEW_HOOKS = {
    "living-in-boquete": "The guide has Boquete's monthly budget, the clinics and hospitals we use in Chiriquí, and vetted local contacts for lawyers, movers and tradespeople.",
    "living-in-coronado": "The guide covers the beach towns from Gorgona to Farallón, with budgets, healthcare options and the local contacts we trust.",
    "panama-city-neighbourhoods": "The guide adds city budgets, hospitals, schools and the building checks to make before you rent or buy a condo.",
    "living-in-pedasi": "The guide covers life on the Azuero Peninsula in depth, with healthcare, budgets and the local contacts we use in Pedasí, Las Tablas and Chitré.",
    "living-in-bocas-del-toro": "The guide covers island living, healthcare and evacuation planning, and the contacts we trust in Bocas del Toro.",
    "living-in-david-and-volcan": "The guide compares Chiriquí's towns in detail, with budgets and the hospitals, lawyers and contractors we use.",
    "panama-vs-costa-rica": "Leaning towards Panama? The guide takes you from decision to your first year, with a vetted contact for every step.",
    "panama-vs-mexico-vs-ecuador": "If Panama makes your shortlist, the guide is the complete plan: residency, money, health, housing and the move itself.",
    "pros-and-cons-of-living-in-panama": "The guide answers the common worries honestly, with what to do about each, and every contact you need.",
    "is-panama-safe": "The guide has a printable emergency sheet, natural-hazard planning and what to check in any home before you rent or buy.",
    "expat-health-insurance": "The guide names the health insurance broker we use and lists private hospitals and clinics in every region.",
    "shipping-a-car-to-panama": "The guide covers moving your belongings, importing vehicles, and home and auto insurance, step by step.",
    "moving-to-panama-with-pets": "The guide's moving chapters cover pets, household goods and your first weeks, with a 12-month timeline.",
    "residency-documents": "The guide names the immigration lawyers we use by region and lists the documents each residency route needs.",
    "learning-spanish": "The guide's settling-in chapters cover Spanish, culture and etiquette, and making friends in Panama.",
    "panama-drivers-licence": "The guide covers driving, Uber, buses and domestic flights, plus home and auto insurance.",
    "getting-your-mail-in-panama": "The guide covers mail, shipping and keeping your affairs at home in order, step by step.",
    "vpn-and-streaming": "The guide covers phones, internet and utilities region by region, plus keeping your affairs at home in order.",
    "retiring-on-a-pension": "The guide has monthly budgets for city, beach and highland living, plus taxes, pensions and leaving home cleanly.",
    "remote-work-visa": "Thinking of staying longer? The guide covers residency routes, working and doing business in Panama, and taxes.",
    "living-in-el-valle": "The guide compares every expat region, with budgets, healthcare and the local contacts we trust.",
    "living-in-chitre-and-las-tablas": "The guide covers the Azuero Peninsula in depth, with the hospitals, lawyers and contacts we use there.",
    "living-in-santa-catalina": "The guide covers remote living: healthcare and evacuation planning, internet, and the contacts to call.",
    "living-on-taboga-and-contadora": "The guide covers island and coastal living, with budgets and the practical contacts you'll need.",
    "boquete-vs-coronado": "The guide has monthly budgets for mountain and beach living, plus the hospitals and contacts in both areas.",
    "panama-vs-belize": "Leaning towards Panama? The guide is the complete plan, from residency to your first year, with a contact for every step.",
    "pensionado-discounts": "The guide walks through the Pensionado visa step by step, names the lawyers we use and shows how retirees budget.",
    "us-taxes-for-americans-in-panama": "The guide covers leaving the US cleanly: taxes, pensions, health cover and banking, in one plan.",
    "leaving-canada-for-panama": "The guide covers leaving Canada cleanly: non-residency, pensions, health cover and banks, with a 12-month timeline.",
    "medicare-and-panama": "The guide names the health insurance broker we use and lists private hospitals and clinics in every region.",
    "banks-in-panama-for-expats": "The guide covers banking and moving money step by step, with the contacts who can introduce you to a bank.",
    "cedula-and-residency-card": "The guide names the immigration lawyers we use by region and covers keeping your residency once you have it.",
    "electricity-and-utilities": "The guide covers utilities region by region, with monthly budgets for city, beach and highland homes.",
    "hiring-household-help": "The guide covers hiring household help, tradespeople and property managers, with contacts we trust.",
    "international-schools": "The guide's family chapter covers schools, kids and settling in, region by region.",
    "making-friends-expat-community": "The guide's settling-in chapters cover community, culture and adjusting to life in Panama.",
    "rainy-season-by-region": "The guide has a yearly calendar, natural-hazard planning and what to check in a home before you rent or buy.",
    "hospitals-in-panama-city": "The guide lists private hospitals and clinics in every region and names the insurance broker we use.",
    "renting-long-term": "The guide covers renting and scouting before you buy, with the contacts and checks we use.",
    "ageing-in-panama": "The guide's 'Ageing in Panama' chapter covers care, wills, insurance and planning ahead, with contacts.",
    "first-30-days": "The guide's 'Your first 30 days' chapter turns this into a day-by-day plan, with the contacts to call.",
}
