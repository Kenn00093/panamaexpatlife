"""Combines the November 2026 pages and fills in their link tokens."""

import re

import content2 as c2
from content2 import PAGES2, pp, wise
from content3 import PAGES3

TOKENS = {
    "DISCOVERCARS": c2.DISCOVERCARS, "ECONOMYBOOKINGS": c2.ECONOMYBOOKINGS, "QEEQ": c2.QEEQ,
    "AIRALO": c2.AIRALO, "SAILY": c2.SAILY, "GIGSKY": c2.GIGSKY,
    "KIWITAXI": c2.KIWITAXI, "WELCOME": c2.WELCOME, "AVIASALES": c2.AVIASALES,
    "SAFETYWING": c2.SAFETYWING, "ICI": c2.ICI, "CONTENEDOR": c2.CONTENEDOR,
    "ITALKI": c2.ITALKI, "PREPLY": c2.PREPLY, "MAILBOX": c2.MAILBOX,
    "GYG_BOQUETE": c2.GYG_BOQUETE, "GYG_BOCAS": c2.GYG_BOCAS, "GYG_CITY": c2.GYG_CITY,
    "WISE_COMPARE": wise("compare-countries"), "WISE_PENSION": wise("retiring-on-a-pension"),
    "WISE_NOMAD": wise("remote-work-visa"), "WISE_FIRST30": wise("first-30-days"),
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


NEW_PAGES = []
for p in PAGES2 + PAGES3:
    p = dict(p)
    p["body"] = fill(p["body"])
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
    "vpn-and-streaming": "The guide covers phones, internet and utilities region by region, plus keeping your affairs at home in order.",
    "retiring-on-a-pension": "The guide has monthly budgets for city, beach and highland living, plus taxes, pensions and leaving home cleanly.",
    "remote-work-visa": "Thinking of staying longer? The guide covers residency routes, working and doing business in Panama, and taxes.",
    "first-30-days": "The guide's 'Your first 30 days' chapter turns this into a day-by-day plan, with the contacts to call.",
}
