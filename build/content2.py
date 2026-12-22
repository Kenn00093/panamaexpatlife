"""Town guides, comparisons and practical how-to pages (added November 2026).

Same page format as content.py. Canadian/British spelling. Affiliate links carry
rel="sponsored nofollow noopener" and open in a new tab; the page template adds the one
disclosure line automatically. Town pages carry a Booking.com (CJ) search for that town.
"""

from config import PANAMA_PROPERTIES_URL


def aff(url, label):
    return f'<a href="{url}" rel="sponsored nofollow noopener" target="_blank">{label}</a>'


# Affiliate links (reusing the site's existing programmes)
DISCOVERCARS = aff("https://www.discovercars.com/?a_aid=panamaexpatlife", "DiscoverCars")
ECONOMYBOOKINGS = aff("https://economybookings.tpx.lu/PffIAzlP", "EconomyBookings")
QEEQ = aff("https://qeeq.tpx.lu/uiJkN7pL", "QEEQ")
AIRALO = aff("https://airalo.tpx.lu/A0bmF3qo", "Airalo")
SAILY = aff("https://saily.tpx.lu/zDFW3eir", "Saily")
GIGSKY = aff("https://gigsky.tpx.lu/3KatJt8A", "GigSky")
KIWITAXI = aff("https://kiwitaxi.tpx.lu/ImrsLPQm", "Kiwitaxi")
WELCOME = aff("https://tpx.lu/9BiSXgRl", "Welcome Pickups")
AVIASALES = aff("https://aviasales.tpx.lu/yimjiz1K", "Aviasales")
SAFETYWING = aff("https://safetywing.com/nomad-insurance?referenceID=26645558&amp;utm_source=26645558&amp;utm_medium=Ambassador", "SafetyWing Nomad Insurance")
ICI = aff("https://www.internationalinsurance.com/quote/global-health-plans/?utm_medium=cpl&amp;utm_source=panamaexpatlife&amp;a_bid=dedbdc12", "International Citizens Insurance")
GENKI_TRAVELER = aff("https://genki.world/products/traveler?with=panamaexpatlife", "Genki Traveler")
GENKI_NATIVE = aff("https://genki.world/products/native?with=panamaexpatlife", "Genki Native")
CONTENEDOR = aff("https://contenedorpro.com/?ref=PEDASI", "ContenedorPro")
ITALKI = aff("https://www.italki.com/affshare?ref=af34599678", "italki")
PREPLY = aff("https://preply.sjv.io/c/8337838/1987575/24422", "Preply")
ROCKET = aff("https://www.jdoqocy.com/click-101944202-12142566", "Rocket Spanish")
MAILBOX = aff("https://travelingmailbox.com/?ref=3957", "Traveling Mailbox")
SURFSHARK = aff("https://get.surfshark.net/aff_c?offer_id=2065&amp;aff_id=51789", "Surfshark")
SURFSHARK_SCAM = aff("https://get.surfshark.net/aff_c?offer_id=2069&amp;aff_id=51789", "Surfshark's scam protection")
NORDVPN = aff("https://www.jdoqocy.com/click-101944202-15545954", "NordVPN")
GYG_BOQUETE = aff("https://www.getyourguide.com/s/?q=Boquete&amp;partner_id=FSCTQJQ&amp;utm_medium=online_publisher", "Boquete tours on GetYourGuide")
GYG_BOCAS = aff("https://www.getyourguide.com/s/?q=Bocas%20del%20Toro&amp;partner_id=FSCTQJQ&amp;utm_medium=online_publisher", "Bocas del Toro tours on GetYourGuide")
GYG_CITY = aff("https://www.getyourguide.com/panama-city-l811/?partner_id=FSCTQJQ&amp;utm_medium=online_publisher", "Panama City tours on GetYourGuide")


def wise(placement, label="Wise"):
    return aff(f"https://wise.prf.hn/click/camref:1011l6uLWU/pubref:pel-{placement}", label)


def pp(path, label):
    return f'<a href="{PANAMA_PROPERTIES_URL}{path}">{label}</a>'


CHECKLIST_LINE = ('<p class="notice">Planning a scouting trip? Get our <a href="/free-checklist/">free month-by-month '
                  'Panama move checklist</a> first, so you know what to look at while you are there.</p>')

BOOKING_LINE = ('<p>For your first stay, compare {what} on {link}: it shows recent guest reviews and the '
                'cancellation terms before you book. Choose one with a kitchen so you can shop like a local.</p>')


def stay_section(place, what):
    """Scouting section for town pages, with a Booking.com (CJ) search for that town."""
    from booking import booking_link
    return STAY_TEXT + BOOKING_LINE.format(what=what, link=booking_link(place, "Booking.com")) + "\n"


STAY_TEXT = """
<h2 id="scouting">Scouting the town before you commit</h2>
<p>Spend one to three weeks living here the way you would as a resident: shop for groceries, sit in traffic, visit the clinic you would use and come back in the rainy season. Our <a href="/where-to-stay/">where to stay on a scouting trip</a> guide covers the kind of base that works best in each region.</p>
"""

PAGES2 = [
# ---------------------------------------------------------------- BOQUETE
{
"slug": "living-in-boquete",
"title": "Living in Boquete, Panama as an Expat: Costs, Climate and Community | Panama Expat Life",
"h1": "Living in Boquete as an expat",
"kicker": "Boquete",
"description": "What life in Boquete is really like for expats: the mountain climate, the expat community, healthcare in David, housing, getting around and who Boquete suits.",
"lead": "Boquete is a small mountain town in the Chiriquí highlands, at roughly 1,200 metres, with spring-like days, cool nights and one of the largest expat communities in Panama. It suits people who want mild weather, gardens and an active social life in English, and who are happy to drive about 45 minutes to David for hospitals, big shopping and the airport.",
"body": CHECKLIST_LINE + """
<h2 id="why">Why expats choose Boquete</h2>
<ul>
  <li><strong>The climate.</strong> Most homes need neither heating nor air conditioning, which keeps electricity bills low.</li>
  <li><strong>An established community.</strong> Clubs, volunteer groups, a weekly community market and plenty of English speakers make it easy to settle in.</li>
  <li><strong>Nature on the doorstep.</strong> Coffee farms, rivers, hiking trails and Volcán Barú, Panama's highest peak.</li>
</ul>

<h2 id="trade-offs">What takes adjusting to</h2>
<ul>
  <li><strong>Rain and mist.</strong> The rainy season is wet, and a fine misty drizzle called <em>bajareque</em> is common in the drier months too. Different parts of the valley get very different amounts of rain and wind.</li>
  <li><strong>Healthcare is in David.</strong> Boquete has clinics and pharmacies; private hospitals and most specialists are in David, about 45 minutes away, and complex care means Panama City.</li>
  <li><strong>Prices.</strong> Housing costs more than in Volcán or most of the Azuero Peninsula, because demand from expats is high.</li>
  <li><strong>The expat bubble.</strong> It is easy to live almost entirely in English, which some people love and others find limiting.</li>
</ul>

<h2 id="neighbourhoods">Areas around Boquete</h2>
<p>Expats live in the town centre (walkable, close to shops), in the higher areas such as Alto Boquete and Jaramillo (views, more wind), along the valley roads (quiet, more rain), and in planned and gated communities on the outskirts. Visit each at different times of day before deciding, because microclimates change within a few kilometres.</p>

<h2 id="getting-around">Getting around</h2>
<p>Most residents drive. Buses run regularly between Boquete and David, and taxis are easy to find in town. David's airport has domestic flights to Panama City, and the drive to the capital takes most of a day. For a scouting trip, a rental car from David is the easiest option; compare rates on {DISCOVERCARS} or {QEEQ}. For a day out while you are there, see {GYG_BOQUETE}.</p>
""" + stay_section("Boquete, Panama", "places to stay in Boquete") + """
<h2 id="buying">If you decide to buy</h2>
<p>Can't decide between mountains and beach? Read <a href="/boquete-vs-coronado/">Boquete vs Coronado</a>. Many people rent while they learn the area, then buy. If you are ready to look at homes, {PP_BOQUETE} has local agents who live and work in Boquete. Always use your own independent lawyer and buy only titled property.</p>
""",
"faq": [
("Is Boquete a good place to retire in Panama?",
 "For many retirees, yes. It has a mild climate, a large English-speaking community and lower electricity costs than the coast. The trade-offs are rain and mist for part of the year and a 45-minute drive to the hospitals in David."),
("How far is Boquete from a hospital?",
 "Boquete has clinics and pharmacies. The nearest private hospitals are in David, about 45 minutes' drive away, and specialist or complex care usually means a trip to Panama City."),
("What is the weather like in Boquete?",
 "Days are usually warm and nights cool, with no need for air conditioning in most homes. The rainy season runs roughly from May to November, and parts of the valley get much more rain and wind than others."),
],
"related": ["living-in-david-and-volcan", "where-to-live", "cost-of-living"],
},

# ---------------------------------------------------------------- CORONADO
{
"slug": "living-in-coronado",
"title": "Living in Coronado, Panama: Beach Life an Hour from the City | Panama Expat Life",
"h1": "Living in Coronado as an expat",
"kicker": "Coronado",
"description": "Coronado and the Pacific beach towns for expats: climate, the expat community, shops, healthcare, the drive to Panama City and who beach life here suits.",
"lead": "Coronado is the best-established expat beach town in Panama, on the Pacific coast about an hour and a half's drive west of Panama City, depending on traffic. It offers supermarkets, restaurants, golf and a large English-speaking community, in one of the drier parts of the country, while keeping the city's hospitals and international airport within reach.",
"body": CHECKLIST_LINE + """
<h2 id="why">Why expats choose Coronado</h2>
<ul>
  <li><strong>Beach life with services.</strong> Large supermarkets, hardware stores, banks, clinics and restaurants are along the highway, so day-to-day errands don't need a trip to the city.</li>
  <li><strong>Closeness to Panama City.</strong> Close enough for hospital appointments, flights and city shopping, without living in the city.</li>
  <li><strong>A drier climate.</strong> This stretch of coast gets less rain than much of Panama, with a long, sunny dry season.</li>
</ul>

<h2 id="nearby">Coronado and its neighbours</h2>
<p>"Coronado" often means a whole stretch of coast. Gorgona and Nueva Gorgona are closer to the city; San Carlos, El Palmar and Playa Blanca are further west; Santa Clara and Farallón are quieter again. Inland, the cooler mountain town of El Valle de Antón is under an hour away. Each has its own feel, from high-rise beachfront towers to small houses on unpaved streets.</p>

<h2 id="trade-offs">What takes adjusting to</h2>
<ul>
  <li><strong>Heat and air conditioning.</strong> It is hot all year, and running air conditioning is the biggest monthly cost surprise for many newcomers.</li>
  <li><strong>You need a car.</strong> The area is spread along the Pan-American Highway, and buses mostly run along the highway itself.</li>
  <li><strong>Weekend crowds.</strong> City residents come out on weekends and holidays, so beaches and roads fill up.</li>
  <li><strong>Dark sand and currents.</strong> Many beaches here have dark volcanic sand and strong surf; ask locally where it is safe to swim.</li>
</ul>

<h2 id="getting-around">Getting around</h2>
<p>From Tocumen airport, book a transfer ahead with {KIWITAXI} or {WELCOME}, or pick up a rental car and drive out. Compare cars on {DISCOVERCARS} or {ECONOMYBOOKINGS}; see our <a href="/renting-a-car/">renting a car</a> guide for insurance and tolls.</p>
""" + stay_section("Coronado, Panama", "places to stay in Coronado") + """
<h2 id="buying">If you decide to buy</h2>
<p>When you are ready to look at homes or condos, {PP_CORONADO} covers Coronado, Chame and San Carlos. Use your own independent lawyer and buy only titled property.</p>
""",
"faq": [
("How far is Coronado from Panama City?",
 "Roughly 80 to 90 km, usually about an hour and a half by car. Traffic leaving or entering the city at rush hour or on holiday weekends can add a lot of time."),
("Do you need a car in Coronado?",
 "Most residents do. Shops and services are spread along the Pan-American Highway, and public buses mostly run along the highway rather than into residential areas."),
("Is Coronado expensive?",
 "It is usually cheaper than Panama City for housing but more expensive than smaller towns on the Azuero Peninsula. Air conditioning is the cost most newcomers underestimate."),
],
"related": ["where-to-live", "panama-city-neighbourhoods", "cost-of-living"],
},

# ---------------------------------------------------------------- PANAMA CITY
{
"slug": "panama-city-neighbourhoods",
"title": "Best Panama City Neighbourhoods for Expats | Panama Expat Life",
"h1": "Panama City neighbourhoods for expats",
"kicker": "Panama City",
"description": "Panama City's main expat neighbourhoods compared: El Cangrejo, San Francisco, Punta Pacífica, Costa del Este, Casco Viejo, Clayton and Panama Pacífico.",
"lead": "Most expats in Panama City live in a handful of neighbourhoods. El Cangrejo and San Francisco are central and walkable, Punta Pacífica and Paitilla are high-rise and close to private hospitals, Costa del Este and Clayton suit families, Casco Viejo is historic and lively, and Panama Pacífico is a planned community west of the Canal. The right one depends mostly on your commute, your budget and how much noise and traffic you will put up with.",
"body": CHECKLIST_LINE + """
<h2 id="compare">The main neighbourhoods at a glance</h2>
<div class="table-wrap">
<table>
  <caption>Panama City neighbourhoods for expats</caption>
  <thead><tr><th scope="col">Neighbourhood</th><th scope="col">Feel</th><th scope="col">Suits</th></tr></thead>
  <tbody>
    <tr><th scope="row">El Cangrejo</th><td>Central, older buildings, cafés, walkable, near the Metro</td><td>Singles and couples who want to live without a car</td></tr>
    <tr><th scope="row">San Francisco and Coco del Mar</th><td>Restaurants, a large park, mixed towers and houses</td><td>People who want a neighbourhood feel close to the centre</td></tr>
    <tr><th scope="row">Punta Pacífica and Paitilla</th><td>Ocean-view towers, close to major private hospitals and malls</td><td>Retirees who want healthcare and services nearby</td></tr>
    <tr><th scope="row">Avenida Balboa and Marbella</th><td>High-rises along the bay, the Cinta Costera waterfront path</td><td>People who want views and walking or cycling along the water</td></tr>
    <tr><th scope="row">Costa del Este</th><td>Planned, newer, wide streets, close to the airport</td><td>Families, and anyone who flies often</td></tr>
    <tr><th scope="row">Casco Viejo</th><td>Historic old town, restored buildings, nightlife</td><td>People who want character and don't mind noise and tourists</td></tr>
    <tr><th scope="row">Clayton and Albrook</th><td>Former Canal Zone, green, quieter, houses with gardens</td><td>Families, pet owners, people who want space</td></tr>
    <tr><th scope="row">Panama Pacífico</th><td>Planned community on a former air base, west of the Canal</td><td>Families who want a suburban feel</td></tr>
  </tbody>
</table>
</div>

<h2 id="choosing">How to choose</h2>
<ul>
  <li><strong>Traffic decides more than anything.</strong> Map your daily trips at rush hour, not on a Sunday. Crossing the Canal bridges or getting in and out of the centre can take a long time.</li>
  <li><strong>Walkability varies a lot.</strong> Pavements can be patchy; El Cangrejo, San Francisco and the Cinta Costera are among the easier areas on foot.</li>
  <li><strong>Building quality matters.</strong> In tower living, the building's management, maintenance fees, water pressure and backup power matter as much as the apartment itself.</li>
  <li><strong>Flooding.</strong> Some low-lying streets flood in heavy rain. Ask neighbours and visit in the rainy season.</li>
  <li><strong>Schools.</strong> Families often choose a neighbourhood by the school run; see <a href="/international-schools/">international schools in Panama</a>.</li>
</ul>

<h2 id="settling">Settling in</h2>
<p>Want island quiet with the city close by? See our guide to living on Taboga and Contadora. Uber and taxis are easy to use, and the Metro covers several central areas. Get a local SIM or eSIM from {AIRALO} or {SAILY} before you land so maps and ride apps work straight away; see our <a href="/phones-and-internet/">phones and internet</a> guide. To get to know the city on a scouting trip, browse {GYG_CITY}.</p>
""" + stay_section("Panama City, Panama", "apartments and hotels in Panama City") + """
<h2 id="buying">If you decide to buy</h2>
<p>For condos and homes in the city, see {PP_CITY}. Check the building's fees, reserve fund and management before you sign anything.</p>
""",
"faq": [
("What is the best neighbourhood in Panama City for expats?",
 "There is no single best one. El Cangrejo and San Francisco suit people who want to walk and live centrally, Punta Pacífica suits those who want to be close to private hospitals, and Costa del Este or Clayton suit families who want more space."),
("Is Panama City walkable?",
 "Parts of it are. El Cangrejo, San Francisco, Casco Viejo and the Cinta Costera waterfront are pleasant on foot, but many areas have patchy pavements and heavy traffic, so most people mix walking with Uber, taxis and the Metro."),
("Do you need a car in Panama City?",
 "Not necessarily. Many expats in central neighbourhoods live without one and use Uber, taxis and the Metro. Families in Costa del Este, Clayton or Panama Pacífico usually find a car more useful."),
],
"related": ["where-to-live", "cost-of-living", "first-30-days"],
},

# ---------------------------------------------------------------- PEDASI
{
"slug": "living-in-pedasi",
"title": "Living in Pedasí and the Azuero Peninsula as an Expat | Panama Expat Life",
"h1": "Living in Pedasí and the Azuero Peninsula",
"kicker": "Pedasí and Azuero",
"description": "Expat life in Pedasí, Playa Venao and the Azuero Peninsula: small-town Panamanian culture, beaches and surf, healthcare in Las Tablas and Chitré, and who it suits.",
"lead": "Pedasí is a small, traditional town near the southern tip of the Azuero Peninsula, with quiet beaches, surf at Playa Venao and a strong Panamanian culture of festivals and cattle country. It suits people who want a slower, more authentic life and some Spanish, and who are comfortable being around 40 minutes from the nearest hospital in Las Tablas and a long drive from Panama City.",
"body": CHECKLIST_LINE + """
<h2 id="why">Why expats choose Pedasí and Azuero</h2>
<ul>
  <li><strong>Real Panamanian small-town life.</strong> The Azuero is the heartland of Panamanian folklore, with festivals through the year and one of the country's best-known carnivals in nearby Las Tablas.</li>
  <li><strong>Beaches without crowds.</strong> Playa Arenal, Los Destiladeros, Playa Venao and Cambutal, plus boat trips to Isla Iguana.</li>
  <li><strong>A drier climate.</strong> This is one of Panama's driest regions, with a long, sunny dry season.</li>
  <li><strong>Lower living costs</strong> than Panama City or Boquete in most cases.</li>
</ul>

<h2 id="trade-offs">What takes adjusting to</h2>
<ul>
  <li><strong>Distance.</strong> Panama City is a drive of several hours, and there are fewer flights than to David or Bocas.</li>
  <li><strong>Healthcare.</strong> Pedasí has a health centre and pharmacies; hospitals and private clinics are in Las Tablas and Chitré, and specialist care means the capital.</li>
  <li><strong>Spanish matters.</strong> The expat community is small and friendly, but daily life runs in Spanish. See our <a href="/learning-spanish/">learning Spanish</a> guide, or start at home with a self-study course such as {ROCKET}.</li>
  <li><strong>Heat and dry-season dust,</strong> and shops with a narrower range of imported goods.</li>
</ul>

<h2 id="towns">Towns across the peninsula</h2>
<ul>
  <li><strong>Pedasí:</strong> the small-town base, with cafés, a supermarket and beaches a few minutes away.</li>
  <li><strong>Playa Venao and Cambutal:</strong> surf communities, younger and more remote.</li>
  <li><strong>Las Tablas:</strong> a bigger town with a hospital, banks and larger shops.</li>
  <li><strong>Chitré:</strong> the region's commercial centre, with the widest choice of services.</li>
</ul>

<h2 id="getting-around">Getting around</h2>
<p>You will want a car here. Rent one in Panama City and enjoy the drive down; compare prices on {DISCOVERCARS} or {QEEQ}, and read our <a href="/renting-a-car/">renting a car</a> guide first.</p>
""" + stay_section("Pedasí, Panama", "places to stay in Pedasí") + """
<h2 id="buying">If you decide to buy</h2>
<p>For homes, lots and beach properties, see {PP_PEDASI} and {PP_AZUERO}. Use your own independent lawyer, and buy only titled property: some coastal land in Panama is held as possession rights rather than full title.</p>
""",
"faq": [
("Is Pedasí a good place for expats to live?",
 "For people who want a quiet, traditional town and beaches without crowds, yes. It is less suited to anyone who wants a large English-speaking community, specialist healthcare nearby or easy trips to Panama City."),
("Where is the nearest hospital to Pedasí?",
 "Las Tablas, roughly 40 minutes' drive away, has the nearest hospital, and Chitré has more private clinics and services. Specialist and complex care is in Panama City."),
("Do you need Spanish to live in Pedasí?",
 "You can get by at first, but daily life, shops and services run in Spanish, and learning it makes a big difference to how settled you feel."),
],
"related": ["where-to-live", "cost-of-living", "learning-spanish"],
},

# ---------------------------------------------------------------- BOCAS
{
"slug": "living-in-bocas-del-toro",
"title": "Living in Bocas del Toro, Panama: Caribbean Island Life for Expats | Panama Expat Life",
"h1": "Living in Bocas del Toro as an expat",
"kicker": "Bocas del Toro",
"description": "What living in Bocas del Toro is like: island logistics, water and power, healthcare, getting there, costs and who Caribbean island life in Panama suits.",
"lead": "Bocas del Toro is an archipelago on Panama's Caribbean coast, near the Costa Rican border, where most expats live on Isla Colón around Bocas Town or on nearby islands such as Carenero and Bastimentos. It offers warm water, a laid-back island culture and life on boats, in exchange for real island logistics: rain spread through the year, occasional water and power cuts, higher prices for imported goods and limited healthcare.",
"body": CHECKLIST_LINE + """
<h2 id="why">Why expats choose Bocas</h2>
<ul>
  <li><strong>The water.</strong> Snorkelling, diving, surfing and boating are part of daily life.</li>
  <li><strong>A small, international community</strong> of long-time residents, business owners and younger arrivals.</li>
  <li><strong>A slower pace.</strong> Many people get around by bicycle, water taxi or on foot.</li>
</ul>

<h2 id="trade-offs">What takes adjusting to</h2>
<ul>
  <li><strong>Rain all year.</strong> Bocas doesn't follow the Pacific's dry season; September and October are often among the calmer, drier months.</li>
  <li><strong>Utilities.</strong> Water and power cuts happen, and homes off Isla Colón may rely on rainwater, solar and generators.</li>
  <li><strong>Healthcare.</strong> Basic care is available on Isla Colón; serious cases are flown to Panama City or taken to the mainland.</li>
  <li><strong>Costs.</strong> Everything arrives by boat, so imported goods, building materials and repairs cost more.</li>
  <li><strong>Humidity and maintenance.</strong> Salt air and damp are hard on homes, electronics and cars.</li>
</ul>

<h2 id="getting-there">Getting there and around</h2>
<p>Domestic flights from Panama City's Albrook airport take about an hour. By road, you drive or take a bus to Almirante and cross by water taxi. On the islands, water taxis are the main transport. Compare flights to Panama on {AVIASALES}, and see our <a href="/flying-to-panama/">flying to Panama</a> guide. For a few days of exploring before you decide, browse {GYG_BOCAS}.</p>

<h2 id="insurance">Insurance matters more here</h2>
<p>Because serious care means a flight, check that your health insurance covers medical evacuation within Panama. See our <a href="/expat-health-insurance/">expat health insurance</a> guide, and for scouting trips, our <a href="/travel-insurance/">travel insurance</a> guide or {GENKI_TRAVELER}, which is sold monthly to people up to 69.</p>
""" + stay_section("Bocas del Toro, Panama", "places to stay on Isla Colón"),
"faq": [
("Is Bocas del Toro a good place to live?",
 "It suits people who love the water and an island pace and can live with rain, occasional utility cuts and limited healthcare. It is a harder fit for anyone with ongoing medical needs."),
("How do you get to Bocas del Toro from Panama City?",
 "The quickest way is a domestic flight from Albrook airport, which takes about an hour. Overland, you drive or take a bus to Almirante and then a water taxi to the islands."),
("What is the best time of year in Bocas del Toro?",
 "Bocas has rain throughout the year, but September and October are often calmer and drier, which is the opposite of the Pacific side."),
],
"related": ["where-to-live", "expat-health-insurance", "flying-to-panama"],
},

# ---------------------------------------------------------------- DAVID / VOLCAN
{
"slug": "living-in-david-and-volcan",
"title": "Living in David and Volcán, Chiriquí: Panama's Lower-Cost Options | Panama Expat Life",
"h1": "Living in David and Volcán",
"kicker": "David and Volcán",
"description": "David and Volcán for expats: city services and hospitals in hot David, cool mountain living in Volcán and Cerro Punta, costs, and how they compare with Boquete.",
"lead": "David is Chiriquí's capital, a hot, practical city with private hospitals, large stores and an airport. Volcán, about an hour away in the highlands, is a cooler, quieter and usually cheaper alternative to Boquete, with farmland, mountain views and a smaller expat community. Many people who like Chiriquí but not Boquete's prices or rain look at one or the other.",
"body": CHECKLIST_LINE + """
<h2 id="david">David: city services, hot weather</h2>
<ul>
  <li><strong>Healthcare:</strong> private hospitals and specialists serve the whole province.</li>
  <li><strong>Shopping:</strong> large supermarkets, warehouse stores, hardware and appliance shops.</li>
  <li><strong>Travel:</strong> domestic flights to Panama City, and the Costa Rican border is under an hour away.</li>
  <li><strong>The catch:</strong> it is hot all year, so most homes need air conditioning, and it feels more like a working city than a lifestyle town.</li>
</ul>
<p>Nearby coastal spots such as Boca Chica and Las Lajas appeal to people who want the beach with David's services within reach.</p>

<h2 id="volcan">Volcán and Cerro Punta: cool and quiet</h2>
<ul>
  <li><strong>Climate:</strong> higher, often drier and breezier than Boquete, with cool nights. Cerro Punta, further up, is cooler again.</li>
  <li><strong>Costs:</strong> housing and land are usually cheaper than in Boquete.</li>
  <li><strong>Community:</strong> smaller and more spread out, with more Spanish in daily life.</li>
  <li><strong>The catch:</strong> fewer restaurants and services, and about an hour's drive to David's hospitals.</li>
</ul>

<h2 id="compare">Boquete, Volcán or David?</h2>
<div class="table-wrap">
<table>
  <caption>Chiriquí's three main expat bases</caption>
  <thead><tr><th scope="col"></th><th scope="col">Boquete</th><th scope="col">Volcán</th><th scope="col">David</th></tr></thead>
  <tbody>
    <tr><th scope="row">Climate</th><td>Mild, wetter</td><td>Cool, often drier and windier</td><td>Hot</td></tr>
    <tr><th scope="row">Expat community</th><td>Large</td><td>Small</td><td>Small</td></tr>
    <tr><th scope="row">Hospitals</th><td>About 45 minutes</td><td>About an hour</td><td>In town</td></tr>
    <tr><th scope="row">Housing costs</th><td>Higher</td><td>Lower</td><td>Moderate</td></tr>
  </tbody>
</table>
</div>

<h2 id="getting-around">Getting around</h2>
<p>A car makes life in Chiriquí much easier. For a scouting trip, pick one up at David's airport; compare {DISCOVERCARS} and {ECONOMYBOOKINGS}. See also our <a href="/living-in-boquete/">Boquete</a> guide.</p>
""" + stay_section("David, Chiriquí, Panama", "places to stay in David, Volcán and Boquete"),
"faq": [
("Is Volcán cheaper than Boquete?",
 "Usually, yes. Housing and land in Volcán generally cost less than in Boquete, and the expat community is smaller. Services are more limited and David's hospitals are about an hour away."),
("Is David, Panama a good place for expats?",
 "It suits people who put healthcare, shopping and flights first and don't mind heat. Many expats live in the cooler highlands or on the nearby coast and come into David for errands."),
("How far is Volcán from David?",
 "About an hour's drive, up into the highlands towards the Costa Rican border."),
],
"related": ["living-in-boquete", "where-to-live", "cost-of-living"],
},
]
