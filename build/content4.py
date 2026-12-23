"""Third batch of guides (29 Nov 2026): more towns, comparisons, money/paperwork and daily life.
Tokens like {ICI} are filled by content_new.py."""

from content2 import CHECKLIST_LINE, stay_section

PAGES4 = [
# ---------------------------------------------------------------- EL VALLE
{
"slug": "living-in-el-valle",
"title": "Living in El Valle de Antón, Panama: Expat Guide",
"h1": "Living in El Valle de Antón",
"kicker": "El Valle",
"description": "Expat life in El Valle de Antón: a cool mountain town in a volcanic crater about two hours from Panama City, with its climate, community, healthcare and trade-offs.",
"lead": "El Valle de Antón is a small town set inside the crater of an extinct volcano, roughly two hours' drive west of Panama City. Its altitude makes it noticeably cooler and greener than the coast, and it suits people who want mountain air and quiet within reach of both the city and the Pacific beaches around Coronado.",
"body": CHECKLIST_LINE + """
<h2 id="why">Why expats choose El Valle</h2>
<ul>
  <li><strong>Cooler weather</strong> than the coast, so many homes need little or no air conditioning.</li>
  <li><strong>Location.</strong> The beaches around Coronado are under an hour away, and Panama City about two.</li>
  <li><strong>Nature.</strong> Hiking trails, waterfalls, gardens and a weekend market that draws people from the city.</li>
  <li><strong>A small, settled community</strong> of Panamanian weekenders and foreign residents.</li>
</ul>

<h2 id="trade-offs">What takes adjusting to</h2>
<ul>
  <li><strong>Mist, drizzle and damp.</strong> The valley can stay grey and wet for long spells; homes need good ventilation.</li>
  <li><strong>Healthcare.</strong> El Valle has a health centre and pharmacies; for hospitals most residents drive towards Panama City or the larger towns on the Inter-American Highway.</li>
  <li><strong>Limited shopping.</strong> Most people stock up in Coronado.</li>
  <li><strong>Weekend visitors.</strong> City residents fill the town on weekends and holidays.</li>
</ul>

<h2 id="getting-around">Getting around</h2>
<p>A car makes life much easier; the road climbs from the Inter-American Highway. Compare rentals on {DISCOVERCARS} for a scouting trip, and see our <a href="/renting-a-car/">renting a car</a> guide. Comparing mountain towns? Read <a href="/living-in-boquete/">Boquete</a> and <a href="/living-in-david-and-volcan/">Volcán</a> too.</p>
""" + stay_section("El Valle de Antón, Panama", "places to stay in El Valle"),
"faq": [
("How far is El Valle de Antón from Panama City?",
 "About two hours by car, depending on traffic leaving the city. The Pacific beaches around Coronado are under an hour away."),
("Is El Valle cooler than Panama City?",
 "Yes. Its altitude makes it noticeably cooler and greener than the coast, though it is also damper, with frequent mist and drizzle."),
("Is there a hospital in El Valle?",
 "El Valle has a health centre and pharmacies. For hospital care, residents usually travel to Panama City or larger towns nearby."),
],
"related": ["living-in-coronado", "living-in-boquete", "where-to-live"],
},

# ---------------------------------------------------------------- CHITRE / LAS TABLAS
{
"slug": "living-in-chitre-and-las-tablas",
"title": "Living in Chitré and Las Tablas, Azuero: Expat Guide",
"h1": "Living in Chitré and Las Tablas",
"kicker": "Chitré and Las Tablas",
"description": "Chitré and Las Tablas for expats: real Panamanian towns on the Azuero Peninsula with hospitals, shops and festivals, lower costs and a strong local culture.",
"lead": "Chitré and Las Tablas are the working towns of the Azuero Peninsula. Chitré is the region's commercial centre, and Las Tablas is famous for one of Panama's biggest carnivals. They suit expats who want hospitals, banks and big shops close by, lower costs than the capital and a thoroughly Panamanian way of life, with beaches around Pedasí within an easy drive.",
"body": CHECKLIST_LINE + """
<h2 id="why">Why expats choose these towns</h2>
<ul>
  <li><strong>Services.</strong> Hospitals, private clinics, banks, large supermarkets and hardware stores.</li>
  <li><strong>Lower costs</strong> than Panama City or Boquete for housing and daily life.</li>
  <li><strong>Culture.</strong> Festivals, folk music and traditional dress are part of everyday life on the Azuero.</li>
  <li><strong>Beaches nearby.</strong> Pedasí, Playa Venao and the coast are within reach for weekends.</li>
</ul>

<h2 id="trade-offs">What takes adjusting to</h2>
<ul>
  <li><strong>Heat.</strong> This is one of Panama's hottest, driest regions.</li>
  <li><strong>Spanish.</strong> There is only a small foreign community, so daily life runs in Spanish. See <a href="/learning-spanish/">learning Spanish</a>, or start at home with {ROCKET}.</li>
  <li><strong>Carnival.</strong> Las Tablas is wonderful and very loud for several days each year.</li>
  <li><strong>Distance.</strong> Panama City is a drive of several hours; Chitré also has domestic flights.</li>
</ul>

<h2 id="which">Chitré or Las Tablas?</h2>
<p>Chitré is bigger and busier, with the widest choice of services. Las Tablas is smaller and closer to Pedasí and the southern beaches. Many people base themselves near one and use both. See our <a href="/living-in-pedasi/">Pedasí and Azuero</a> guide for the beach towns.</p>

<h2 id="getting-around">Getting around</h2>
<p>You'll want a car. Rent one in Panama City and drive down; compare prices on {DISCOVERCARS}.</p>
""" + stay_section("Chitré, Panama", "places to stay in Chitré and Las Tablas"),
"faq": [
("Is Chitré a good place for expats?",
 "For people who want city services, lower costs and authentic Panamanian life, and who speak or are learning Spanish, yes. It has only a small foreign community."),
("Does Las Tablas have a hospital?",
 "Yes. Las Tablas and Chitré both have hospitals, and Chitré has the widest choice of private clinics on the Azuero Peninsula."),
("How far are Chitré and Las Tablas from the beach?",
 "The beaches around Pedasí are roughly 40 minutes from Las Tablas and a little over an hour from Chitré by car."),
],
"related": ["living-in-pedasi", "where-to-live", "cost-of-living"],
},

# ---------------------------------------------------------------- SANTA CATALINA
{
"slug": "living-in-santa-catalina",
"title": "Living in Santa Catalina and the Veraguas Coast | Panama Expat Life",
"h1": "Living in Santa Catalina and the Veraguas coast",
"kicker": "Santa Catalina",
"description": "Remote coastal living in Santa Catalina and Veraguas: surf, diving near Coiba National Park, small-village life, limited services and what to plan for.",
"lead": "Santa Catalina is a small surf and dive village on Panama's Pacific coast in Veraguas province, and the main jumping-off point for Coiba National Park. It suits people who want the ocean, nature and a very simple life, and who are comfortable being a long way from hospitals, big shops and Panama City.",
"body": CHECKLIST_LINE + """
<h2 id="why">Why people choose the Veraguas coast</h2>
<ul>
  <li><strong>World-class surf</strong> and some of Panama's best diving and snorkelling, around Coiba.</li>
  <li><strong>Quiet.</strong> Small villages, little traffic and wild coastline.</li>
  <li><strong>An international mix</strong> of surfers, dive instructors and small business owners.</li>
</ul>

<h2 id="trade-offs">What to plan for</h2>
<ul>
  <li><strong>Healthcare.</strong> Only basic care nearby; hospitals are in Santiago, a drive of a couple of hours. Make sure your insurance covers medical transport. See <a href="/expat-health-insurance/">expat health insurance</a>.</li>
  <li><strong>Supplies.</strong> Big shopping trips to Soná or Santiago.</li>
  <li><strong>Roads and rain.</strong> Rural roads can be rough in the rainy season.</li>
  <li><strong>Earthquakes.</strong> The 9 October 2026 earthquake damaged parts of Veraguas. Check how any building is built before you rent or buy, and read our <a href="/is-panama-safe/">safety guide</a>.</li>
  <li><strong>Internet.</strong> Starlink is common; see <a href="/vpn-and-streaming/">internet and streaming</a>.</li>
</ul>

<h2 id="getting-around">Getting around</h2>
<p>A sturdy car is close to essential. Compare rentals on {DISCOVERCARS}, and cover a scouting trip with {SAFETYWING} or {GENKI_TRAVELER}.</p>
""" + stay_section("Santa Catalina, Veraguas, Panama", "places to stay in Santa Catalina"),
"faq": [
("Is Santa Catalina a good place to live?",
 "For surfers, divers and people who want a simple, remote coastal life, it can be. It is a hard fit for anyone who needs regular healthcare or city services nearby."),
("Where is the nearest hospital to Santa Catalina?",
 "The nearest hospitals are in Santiago, a drive of a couple of hours. Only basic care is available closer to the coast."),
("Was Santa Catalina affected by the October 2026 earthquake?",
 "The 9 October 2026 earthquake caused damage in parts of Veraguas province. Check current conditions and government advice before travelling, and inspect any building carefully."),
],
"related": ["where-to-live", "is-panama-safe", "expat-health-insurance"],
},

# ---------------------------------------------------------------- TABOGA / CONTADORA
{
"slug": "living-on-taboga-and-contadora",
"title": "Island Living on Taboga and Contadora, Panama | Panama Expat Life",
"h1": "Island living on Taboga and Contadora",
"kicker": "Taboga and Contadora",
"description": "What it's like to live on Taboga or Contadora, Panama's islands near the capital: ferries, flights, costs, healthcare, supplies and who island life suits.",
"lead": "Taboga and Contadora offer island life with Panama City close by. Taboga is about 30 minutes by ferry from the Amador Causeway; Contadora, in the Pearl Islands, is roughly 90 minutes to two hours by ferry or a short flight. Both suit people who want quiet and the sea, and who are happy to plan around boat schedules for groceries, doctors and errands.",
"body": CHECKLIST_LINE + """
<h2 id="compare">Taboga or Contadora?</h2>
<div class="table-wrap">
<table>
  <caption>Panama's two island options near the capital</caption>
  <thead><tr><th scope="col"></th><th scope="col">Taboga</th><th scope="col">Contadora</th></tr></thead>
  <tbody>
    <tr><th scope="row">Getting there</th><td>Ferry from the Amador Causeway, about 30 minutes</td><td>Ferry from Amador, about 90 minutes to 2 hours, or a short flight</td></tr>
    <tr><th scope="row">Feel</th><td>Old fishing village, steep lanes, day visitors on weekends</td><td>Holiday homes, beaches, golf-cart transport</td></tr>
    <tr><th scope="row">Commuting to the city</th><td>Possible on a ferry schedule</td><td>Not practical daily</td></tr>
  </tbody>
</table>
</div>

<h2 id="trade-offs">What island life involves</h2>
<ul>
  <li><strong>Boat schedules rule.</strong> Ferries run on set times and can be cancelled in rough weather.</li>
  <li><strong>Healthcare.</strong> Basic care only; anything serious means the mainland. Check your insurance covers medical transport.</li>
  <li><strong>Costs.</strong> Food, building materials and repairs cost more because everything arrives by boat.</li>
  <li><strong>Water and power</strong> can be less reliable than on the mainland.</li>
</ul>

<h2 id="visit">Try it first</h2>
<p>Spend a few days on each island, including a weekday. For a first look, browse {GYG_CITY}, which include island trips. See also our <a href="/living-in-bocas-del-toro/">Bocas del Toro</a> guide for Caribbean island life.</p>
""" + stay_section("Taboga, Panama", "places to stay on Taboga and Contadora"),
"faq": [
("How long is the ferry to Taboga Island?",
 "About 30 minutes from the Amador Causeway in Panama City. Schedules vary by day and season, so check before you travel."),
("How do you get to Contadora Island?",
 "By ferry from the Amador area of Panama City, which takes roughly 90 minutes to two hours, or by a short domestic flight."),
("Can you live on Taboga and work in Panama City?",
 "Some people do, using the ferry. It works best for flexible schedules, because ferries run at set times and can be cancelled in rough weather."),
],
"related": ["living-in-bocas-del-toro", "panama-city-neighbourhoods", "where-to-live"],
},

# ---------------------------------------------------------------- BOQUETE VS CORONADO
{
"slug": "boquete-vs-coronado",
"title": "Boquete vs Coronado: Mountains or Beach in Panama?",
"h1": "Boquete vs Coronado: mountains or beach?",
"kicker": "Boquete vs Coronado",
"description": "Boquete and Coronado compared for expats: climate, costs, healthcare, community, getting around and which suits you, from people who know both.",
"lead": "Boquete and Coronado are Panama's two best-known expat towns, and they suit different people. Boquete is a cool mountain town with a large, active community and low electricity bills, about 45 minutes from the hospitals in David. Coronado is a hot, sunny beach area about an hour and a half from Panama City, with big supermarkets, golf and easy trips to the capital's hospitals and airport.",
"body": CHECKLIST_LINE + """
<h2 id="compare">Side by side</h2>
<div class="table-wrap">
<table>
  <caption>Boquete and Coronado compared</caption>
  <thead><tr><th scope="col"></th><th scope="col">Boquete</th><th scope="col">Coronado</th></tr></thead>
  <tbody>
    <tr><th scope="row">Climate</th><td>Spring-like, cool nights, wetter, misty</td><td>Hot all year, one of the drier parts of Panama</td></tr>
    <tr><th scope="row">Air conditioning</th><td>Rarely needed</td><td>Usually needed, the biggest bill</td></tr>
    <tr><th scope="row">Nearest hospitals</th><td>David, about 45 minutes</td><td>Panama City, about 1.5 hours</td></tr>
    <tr><th scope="row">Airport</th><td>David (domestic); Panama City is a long drive or a flight</td><td>Tocumen in Panama City, about 1.5–2 hours</td></tr>
    <tr><th scope="row">Community</th><td>Large, very active, lots of clubs and volunteering</td><td>Large, spread along the coast</td></tr>
    <tr><th scope="row">Daily life</th><td>Walkable town centre; most people still drive</td><td>Car needed; shops along the highway</td></tr>
    <tr><th scope="row">Weekends</th><td>Tourists, but calmer</td><td>City visitors fill beaches and roads</td></tr>
  </tbody>
</table>
</div>

<h2 id="choose">Which suits you?</h2>
<ul>
  <li><strong>Choose Boquete</strong> if heat wears you down, you want gardens and hiking, and a busy social calendar appeals.</li>
  <li><strong>Choose Coronado</strong> if you want the beach, sunshine and to be close to Panama City's hospitals, shopping and flights.</li>
</ul>
<p>The best test is to spend one to three weeks in each, ideally one in the rainy season. Read the full <a href="/living-in-boquete/">Boquete</a> and <a href="/living-in-coronado/">Coronado</a> guides, and compare <a href="/rainy-season-by-region/">rainy seasons by region</a>. Get around on your scouting trip with a car from {DISCOVERCARS}.</p>
""",
"faq": [
("Is Boquete or Coronado better for retirees?",
 "It depends on what matters most. Boquete suits people who want cool weather and a very active community; Coronado suits people who want the beach and to be close to Panama City's hospitals and airport."),
("Which is cheaper, Boquete or Coronado?",
 "Housing costs are broadly similar, but Coronado homes usually need air conditioning, which makes electricity bills higher. Boquete homes rarely need it."),
("Which has better healthcare, Boquete or Coronado?",
 "Boquete is about 45 minutes from the private hospitals in David; Coronado is about an hour and a half from Panama City's larger hospitals. Both have local clinics."),
],
"related": ["living-in-boquete", "living-in-coronado", "where-to-live"],
},

# ---------------------------------------------------------------- PANAMA VS BELIZE
{
"slug": "panama-vs-belize",
"title": "Panama vs Belize for Retirees and Expats (2026)",
"h1": "Panama vs Belize for retirees",
"kicker": "Panama vs Belize",
"description": "Panama and Belize compared for retirees: residency programmes, income rules, language, currency, healthcare, hurricanes, flights and who each country suits.",
"lead": "Belize appeals because English is the official language, while Panama appeals for its US dollar economy, stronger healthcare and easier flights. Belize's Qualified Retired Persons programme asks for US$2,000 a month in foreign income from age 40; Panama's Pensionado asks for a US$1,000 lifetime pension at any adult age.",
"body": CHECKLIST_LINE + """
<p class="notice"><strong>Checked November 2026.</strong> Confirm current rules with each country's authorities or a lawyer before applying.</p>

<h2 id="compare">Side by side</h2>
<div class="table-wrap">
<table>
  <caption>Panama and Belize for retirees, November 2026</caption>
  <thead><tr><th scope="col"></th><th scope="col">Panama</th><th scope="col">Belize</th></tr></thead>
  <tbody>
    <tr><th scope="row">Retiree route</th><td>Pensionado: US$1,000/month lifetime pension</td><td>Qualified Retired Persons (QRP): US$2,000/month foreign income, age 40+</td></tr>
    <tr><th scope="row">Run by</th><td>National Migration Service, through a lawyer</td><td>Belize Tourism Board</td></tr>
    <tr><th scope="row">Language</th><td>Spanish</td><td>English</td></tr>
    <tr><th scope="row">Currency</th><td>US dollar</td><td>Belize dollar, pegged at 2 to 1 to the US dollar</td></tr>
    <tr><th scope="row">Healthcare</th><td>Modern private hospitals in Panama City</td><td>More limited; serious cases often treated abroad</td></tr>
    <tr><th scope="row">Hurricanes</th><td>South of the usual track</td><td>In the hurricane belt</td></tr>
    <tr><th scope="row">Working locally</th><td>Depends on the visa</td><td>QRP holders can't take local jobs</td></tr>
  </tbody>
</table>
</div>

<h2 id="choose">Which suits you?</h2>
<ul>
  <li><strong>Belize</strong> tends to suit people who want to live entirely in English, love the Caribbean and are comfortable with smaller-country healthcare.</li>
  <li><strong>Panama</strong> tends to suit people who want the US dollar, a lower retiree income bar, Pensionado discounts, bigger hospitals and a regional flight hub.</li>
</ul>
<p>Visit both before deciding. Compare flights on {AVIASALES} and places to stay on {BOOKING_PANAMA}, and see our <a href="/panama-vs-costa-rica/">Panama vs Costa Rica</a> and <a href="/panama-vs-mexico-vs-ecuador/">Panama vs Mexico vs Ecuador</a> comparisons.</p>
""",
"faq": [
("Is it easier to retire in Belize or Panama?",
 "On income, Panama's Pensionado has the lower bar at a US$1,000 monthly pension, against US$2,000 a month for Belize's QRP. Belize's main advantage is that English is the official language."),
("What is the minimum age for Belize's retirement programme?",
 "Belize's Qualified Retired Persons programme is open from age 40, after a 2023 change lowered it from 45."),
("Does Belize get hurricanes?",
 "Yes. Belize lies in the Caribbean hurricane belt, while Panama sits south of the usual hurricane track."),
],
"related": ["panama-vs-costa-rica", "panama-vs-mexico-vs-ecuador", "pros-and-cons-of-living-in-panama"],
},

# ---------------------------------------------------------------- PENSIONADO DISCOUNTS
{
"slug": "pensionado-discounts",
"title": "Panama Pensionado Discounts: The Full List (2026)",
"h1": "Panama's Pensionado discounts: the full list",
"kicker": "Pensionado discounts",
"description": "Every main Pensionado and retiree discount in Panama under Law 6 of 1987, how to claim them, and what changes when Law 562 takes effect on 2 May 2027.",
"lead": "Panama's retiree discounts, set by Law 6 of 1987, include 50% off entertainment, 50% off hotels from Monday to Thursday, 30% off buses and boats, 25% off flights and restaurants, 20% off doctors' fees and medicines, 15% off hospital bills and 25% off electricity up to 600 kWh a month. A new law, Law 562 of 2 November 2026, expands and changes these discounts from 2 May 2027.",
"body": """
<p class="notice"><strong>Checked November 2026.</strong> Law 562 was published in Official Gazette No. 30647 and takes effect on 2 May 2027. Until then, the current Law 6 discounts apply. Confirm details with ACODECO, Panama's consumer protection authority, or your lawyer.</p>

<h2 id="list">The current discounts</h2>
<div class="table-wrap">
<table>
  <caption>Main retiree discounts under Law 6 of 1987 (until 1 May 2027)</caption>
  <thead><tr><th scope="col">Category</th><th scope="col">Discount</th></tr></thead>
  <tbody>
    <tr><th scope="row">Cinemas, theatres, concerts, sports</th><td>50%</td></tr>
    <tr><th scope="row">Hotels, Monday to Thursday</th><td>50%</td></tr>
    <tr><th scope="row">Hotels, Friday to Sunday</th><td>30%</td></tr>
    <tr><th scope="row">Buses, boats and trains</th><td>30%</td></tr>
    <tr><th scope="row">Airline tickets</th><td>25%</td></tr>
    <tr><th scope="row">Restaurants (full meals)</th><td>25%</td></tr>
    <tr><th scope="row">Fast-food franchises</th><td>15%</td></tr>
    <tr><th scope="row">Doctors' and surgeons' fees</th><td>20%</td></tr>
    <tr><th scope="row">Private hospitals and clinics</th><td>15%</td></tr>
    <tr><th scope="row">Prescription medicines</th><td>20%</td></tr>
    <tr><th scope="row">Dental and optometry</th><td>15%</td></tr>
    <tr><th scope="row">Professional and technical services</th><td>20%</td></tr>
    <tr><th scope="row">Home electricity, first 600 kWh a month</th><td>25%</td></tr>
    <tr><th scope="row">Home water and one landline</th><td>25%</td></tr>
    <tr><th scope="row">Mortgage on your own home</th><td>1 percentage point off the rate</td></tr>
  </tbody>
</table>
</div>
<p>Restaurant discounts apply to full meals, not desserts or drinks on their own, and some discounts have conditions or caps.</p>

<h2 id="claim">How to claim them</h2>
<ul>
  <li>Show your Pensionado residency card or cédula before you pay; see <a href="/cedula-and-residency-card/">getting your cédula</a>.</li>
  <li>Ask for the <em>descuento de jubilado</em> each time; it isn't always applied automatically.</li>
  <li>For utilities, register your card with the electricity and water companies. See <a href="/electricity-and-utilities/">electricity and utilities</a>.</li>
  <li>If a business refuses, you can complain to ACODECO, which fines businesses that don't comply.</li>
</ul>

<h2 id="law-562">What changes in May 2027</h2>
<p>Law 562 expands the list, adding or raising discounts on medical consultations, imaging, medicines, assistive equipment, internet and cable, and more, and raises fines for businesses that refuse. It also ties eligibility to age for the statutory discounts and opens them to foreign permanent residents who meet the requirements, not only Pensionado holders. Published summaries of the exact ages and percentages differ, so check the final rules before May 2027.</p>

<h2 id="worth">What they're worth</h2>
<p>For a couple who eat out, travel within Panama and see doctors regularly, the discounts can add up to a meaningful amount each year. Many retirees put the savings towards flights home. To qualify for the Pensionado visa itself, see <a href="/residency/">Residency</a> and <a href="/retiring-on-a-pension/">retiring on a pension</a>.</p>
""",
"faq": [
("What discounts do Pensionados get in Panama?",
 "Under Law 6 of 1987: 50% off entertainment, 50% off hotels Monday to Thursday and 30% at weekends, 30% off buses and boats, 25% off flights and restaurants, 20% off doctors and medicines, 15% off hospitals and 25% off electricity up to 600 kWh, among others."),
("Do foreigners get Panama's retiree discounts?",
 "Yes. Foreign Pensionado visa holders receive the discounts by showing their residency card. Under Law 562, from 2 May 2027 the statutory discounts also extend to foreign permanent residents who meet the age requirements."),
("When does Panama's new retiree discount law take effect?",
 "Law 562 of 2 November 2026 takes effect on 2 May 2027. The current Law 6 discounts apply until then."),
],
"related": ["residency", "retiring-on-a-pension", "cost-of-living"],
},

# ---------------------------------------------------------------- US TAXES
{
"slug": "us-taxes-for-americans-in-panama",
"title": "US Taxes for Americans Living in Panama (2026)",
"h1": "US taxes for Americans living in Panama",
"kicker": "US taxes",
"description": "What Americans in Panama still owe the IRS: filing rules, the 2026 foreign earned income exclusion, FBAR and FATCA reporting, Social Security and Panama's territorial tax.",
"lead": "Americans living in Panama still file a US tax return every year, because the US taxes its citizens wherever they live. Panama generally taxes only income earned in Panama, so most retirees owe Panama nothing on a US pension. Working Americans can often reduce US tax with the foreign earned income exclusion, which is US$132,900 per person for 2026, and anyone with foreign bank accounts over US$10,000 in total must report them.",
"body": """
<p class="notice"><strong>General information, not tax advice.</strong> Checked November 2026. Use a cross-border tax professional for your own return.</p>

<h2 id="two-systems">Two tax systems</h2>
<ul>
  <li><strong>Panama</strong> taxes income earned in Panama. Foreign income, such as a US pension or remote salary from a US employer, is generally not taxed there.</li>
  <li><strong>The US</strong> taxes citizens and green-card holders on worldwide income, wherever they live.</li>
</ul>

<h2 id="feie">The foreign earned income exclusion</h2>
<p>If you work while living in Panama, you may be able to exclude up to <strong>US$132,900</strong> of foreign earned income for 2026 (US$130,000 for 2025) on Form 2555, if you pass the bona fide residence or physical presence test. It covers wages and self-employment income, not pensions, Social Security or investment income, and it doesn't remove self-employment tax.</p>

<h2 id="reporting">Reporting your accounts</h2>
<ul>
  <li><strong>FBAR (FinCEN 114):</strong> required if your foreign accounts together exceed US$10,000 at any point in the year, including a Panamanian bank account.</li>
  <li><strong>Form 8938 (FATCA):</strong> required above higher thresholds for people living abroad.</li>
  <li>Panamanian banks will ask for a W-9 when you open an account. See <a href="/banks-in-panama-for-expats/">banks in Panama</a>.</li>
</ul>

<h2 id="retirees">For retirees</h2>
<ul>
  <li>Social Security and US pensions stay taxable under US rules as they would at home; Panama generally doesn't tax them.</li>
  <li>Check whether your former state still treats you as a resident.</li>
  <li>Social Security can be paid directly into a Panamanian bank; see <a href="/retiring-on-a-pension/">retiring on a pension</a>.</li>
</ul>

<h2 id="admin">Staying on top of paperwork</h2>
<p>IRS letters still go to your US address. A virtual mailbox such as {MAILBOX} scans them so you can read them from Panama. Canadians, see <a href="/leaving-canada-for-panama/">leaving Canada for Panama</a>.</p>
""",
"faq": [
("Do Americans living in Panama pay US taxes?",
 "Americans must file a US return every year wherever they live. Many owe little or nothing after the foreign earned income exclusion or credits, but filing and account reporting are still required."),
("What is the foreign earned income exclusion for 2026?",
 "Up to US$132,900 per qualifying person for tax year 2026, up from US$130,000 for 2025. It applies to earned income, not pensions or Social Security."),
("Does Panama tax US Social Security?",
 "Panama generally taxes only income earned in Panama, so US Social Security and pensions are usually not taxed there. They remain taxable under US rules."),
],
"related": ["retiring-on-a-pension", "banks-in-panama-for-expats", "money"],
},

# ---------------------------------------------------------------- LEAVING CANADA
{
"slug": "leaving-canada-for-panama",
"title": "Leaving Canada for Panama: Taxes, Health Cover and Pensions",
"h1": "Leaving Canada for Panama",
"kicker": "Leaving Canada",
"description": "What Canadians need to sort out before moving to Panama: non-resident tax status, departure tax, provincial health cover, CPP and OAS, banking and mail.",
"lead": "Canadians moving to Panama usually aim to become non-residents of Canada for tax purposes, which means cutting most residential ties and may trigger a departure tax on some assets. Provincial health cover ends once you no longer meet your province's presence rules, CPP is paid wherever you live, and OAS is paid abroad only if you lived in Canada for at least 20 years after age 18.",
"body": """
<p class="notice"><strong>General information, not tax advice.</strong> Checked November 2026. Talk to a cross-border tax adviser before you leave; the timing of your departure matters.</p>

<h2 id="residency">Becoming a non-resident</h2>
<ul>
  <li>The Canada Revenue Agency looks at your residential ties: home, spouse and dependants in Canada are significant, and so are things like a driver's licence, provincial health card and bank accounts.</li>
  <li>You file a final "departure" return for the year you leave.</li>
  <li>Some people ask the CRA for an opinion on their status using Form NR73; it is optional.</li>
</ul>

<h2 id="departure-tax">Departure tax</h2>
<p>When you leave, you are generally treated as having sold certain property at its market value, which can create a capital gain. Canadian real estate and registered plans are usually handled differently. Your adviser will tell you what applies and whether you can defer payment.</p>

<h2 id="pensions">Pensions and registered plans</h2>
<ul>
  <li><strong>CPP</strong> is paid wherever you live.</li>
  <li><strong>OAS</strong> is paid abroad only if you lived in Canada for at least 20 years after turning 18.</li>
  <li>Non-resident withholding tax applies to many Canadian payments; the rate depends on the type of income.</li>
  <li>Registered accounts such as RRSPs and TFSAs have special rules for non-residents; check them with your adviser before contributing or withdrawing.</li>
</ul>
<p>CPP and OAS together can count towards the Pensionado visa's US$1,000 a month. See <a href="/retiring-on-a-pension/">retiring on a pension</a>.</p>

<h2 id="health">Provincial health cover</h2>
<p>Each province sets its own rules on how long you can be away. Once you move, plan on private cover in Panama from day one. See <a href="/expat-health-insurance/">expat health insurance</a>; {ICI} compares international plans, and {GENKI_NATIVE} is one you can apply for online if you are 55 or younger.</p>

<h2 id="banking">Banking and mail</h2>
<ul>
  <li>Tell your bank you are becoming a non-resident; some accounts and services change.</li>
  <li>Move money to Panama with {WISE_CANADA} rather than a bank wire to save on the Canadian-dollar conversion. See <a href="/moving-money/">moving money</a>.</li>
  <li>A scanned mailbox such as {MAILBOX} keeps CRA and bank letters within reach.</li>
</ul>
""",
"faq": [
("Do I pay Canadian tax if I move to Panama?",
 "If you become a non-resident of Canada, you generally stop paying Canadian tax on income from abroad, but non-resident withholding tax applies to many Canadian payments, and you may owe departure tax when you leave."),
("Can I get OAS if I live in Panama?",
 "Only if you lived in Canada for at least 20 years after age 18. CPP is paid wherever you live."),
("Do I keep provincial health coverage if I move to Panama?",
 "Generally no. Provinces require you to be present for part of each year, so plan on private health insurance in Panama from the start."),
],
"related": ["retiring-on-a-pension", "moving-money", "residency-documents"],
},

# ---------------------------------------------------------------- MEDICARE
{
"slug": "medicare-and-panama",
"title": "Medicare and Panama: What US Retirees Need to Know",
"h1": "Medicare and Panama: what US retirees need to know",
"kicker": "Medicare",
"description": "Does Medicare work in Panama? Why original Medicare won't pay for care there, the Part B decision, Medicare Advantage emergency cover and how retirees insure themselves.",
"lead": "Original Medicare (Parts A and B) generally doesn't pay for care in Panama or anywhere outside the US. Some Medicare Advantage plans include worldwide emergency cover, but most US retirees in Panama rely on an international or local health plan for everyday care, and decide separately whether to keep paying for Part B in case they return.",
"body": """
<p class="notice"><strong>General information.</strong> Checked November 2026. Medicare rules are set by the US government; check medicare.gov or a licensed adviser for your situation.</p>

<h2 id="coverage">What Medicare covers in Panama</h2>
<ul>
  <li><strong>Original Medicare:</strong> in most situations, nothing outside the US.</li>
  <li><strong>Medicare Advantage:</strong> some plans include emergency and urgent care worldwide; check the plan's terms.</li>
  <li><strong>Medigap:</strong> some policies include limited foreign travel emergency cover.</li>
</ul>

<h2 id="part-b">The Part B decision</h2>
<p>Part A is premium-free for most people. Part B has a monthly premium. If you drop Part B, or delay signing up, and later want it back, you can face a lifelong late-enrolment penalty. Many retirees keep Part B as insurance for a possible return home; others drop it. Weigh this carefully before you move.</p>

<h2 id="insuring">How retirees insure themselves in Panama</h2>
<ul>
  <li><strong>International plans</strong> are often the realistic option for people over 65, because many local insurers limit new applicants by age.</li>
  <li><strong>Local plans</strong> are cheaper if you can get one.</li>
  <li><strong>Paying cash</strong> for routine care is common, because private doctors' fees are low by US standards, with insurance for hospital stays.</li>
</ul>
<p>{ICI} compares international plans from several insurers; see our <a href="/expat-health-insurance/">expat health insurance</a> and <a href="/hospitals-in-panama-city/">hospitals in Panama City</a> guides.</p>

<h2 id="veterans">Veterans</h2>
<p>Veterans with service-connected conditions may have cover abroad through the VA's Foreign Medical Program; check eligibility before you move.</p>

<h2 id="related-planning">Related planning</h2>
<p>Medicare is one part of retiring abroad. See <a href="/retiring-on-a-pension/">retiring on Social Security</a>, <a href="/us-taxes-for-americans-in-panama/">US taxes for Americans in Panama</a> and <a href="/ageing-in-panama/">ageing in Panama</a>.</p>
""",
"faq": [
("Does Medicare cover me in Panama?",
 "Original Medicare generally doesn't cover care outside the US. Some Medicare Advantage plans and Medigap policies include limited emergency cover abroad."),
("Should I keep Medicare Part B if I move to Panama?",
 "It depends on whether you might return to the US. Dropping Part B and re-enrolling later can mean a lifelong late-enrolment penalty, so many retirees keep it as a safety net."),
("What health insurance do US retirees use in Panama?",
 "Most use an international health plan, because many local insurers limit new applicants by age, and pay cash for routine visits, which are inexpensive in Panama."),
],
"related": ["expat-health-insurance", "hospitals-in-panama-city", "ageing-in-panama"],
},

# ---------------------------------------------------------------- BANKS
{
"slug": "banks-in-panama-for-expats",
"title": "Best Banks in Panama for Expats and How to Open an Account",
"h1": "Banks in Panama for expats",
"kicker": "Banks",
"description": "The main banks expats use in Panama, what they ask for when you open an account, how long it takes and how to manage money while you wait.",
"lead": "Most expats bank with one of Panama's large local banks, such as Banco General, Banistmo, BAC, Global Bank, Caja de Ahorros or the state-owned Banco Nacional. Opening an account usually takes several weeks and needs your passport, reference letters from your home bank, proof of income and an in-person visit. Many people use a transfer service such as Wise until the account is open.",
"body": """
<h2 id="banks">The banks expats use most</h2>
<ul>
  <li><strong>Banco General:</strong> the largest private bank, with branches across the country.</li>
  <li><strong>Banistmo</strong> and <strong>BAC:</strong> large networks and widely used by foreigners.</li>
  <li><strong>Global Bank</strong> and <strong>Caja de Ahorros:</strong> common choices outside the capital too.</li>
  <li><strong>Banco Nacional de Panamá:</strong> the state bank, with branches in small towns.</li>
</ul>
<p>Which bank is easiest changes over time and by branch. Ask expats in your town which branch is opening accounts for foreigners right now.</p>

<h2 id="requirements">What banks usually ask for</h2>
<ul>
  <li>Passport, plus a second ID</li>
  <li>A reference letter from your home bank, and sometimes a professional reference</li>
  <li>Proof of income and of where your money comes from</li>
  <li>Proof of address</li>
  <li>US citizens: a W-9 tax form. See <a href="/us-taxes-for-americans-in-panama/">US taxes</a>.</li>
</ul>
<p>Having residency, or a lawyer's introduction, makes it easier. See <a href="/residency-documents/">residency documents</a>.</p>

<h2 id="meanwhile">While you wait</h2>
<p>Keep your home accounts and cards open. {WISE_BANKS} lets you hold and send US dollars and convert other currencies at low cost, which bridges the gap. For larger transfers, see <a href="/moving-money/">moving money</a>.</p>

<h2 id="tips">Tips</h2>
<ul>
  <li>Bring originals and copies of everything, and expect more than one visit.</li>
  <li>Ask about online banking and international transfer fees before choosing.</li>
  <li>Retirees: ask about loan and service discounts for Pensionados. See <a href="/pensionado-discounts/">Pensionado discounts</a>.</li>
</ul>
""",
"faq": [
("Can foreigners open a bank account in Panama?",
 "Yes, though it takes time. Banks usually want your passport, a reference letter from your home bank, proof of income and source of funds, and an in-person visit."),
("Which bank is best for expats in Panama?",
 "Banco General, Banistmo, BAC, Global Bank and Caja de Ahorros are all widely used. The best one is often the branch nearest you that is currently accepting foreign clients."),
("How long does it take to open a bank account in Panama?",
 "Often several weeks, sometimes longer, depending on the bank and your documents."),
],
"related": ["money", "moving-money", "first-30-days"],
},

# ---------------------------------------------------------------- CEDULA
{
"slug": "cedula-and-residency-card",
"title": "Getting Your Panama Residency Card and Cédula",
"h1": "Getting your residency card and cédula",
"kicker": "Cédula",
"description": "After residency approval in Panama: the migration card, the foreigner's cédula, what each is used for, and how they help with banking, discounts and daily life.",
"lead": "Once your residency is approved, Panama's National Migration Service issues a residency card (carnet de residente). Permanent residents can then apply for a cédula, the national ID card, which for foreigners has an E in its number. The cédula is the ID most Panamanian businesses, banks and government offices expect, and it makes daily life, including claiming Pensionado discounts, much simpler.",
"body": """
<p class="notice"><strong>Your lawyer handles most of this.</strong> Procedures and appointment systems change; follow your immigration lawyer's instructions. Checked November 2026.</p>

<h2 id="cards">The two cards</h2>
<div class="table-wrap">
<table>
  <caption>Panama ID cards for foreign residents</caption>
  <thead><tr><th scope="col"></th><th scope="col">Residency card</th><th scope="col">Cédula (E)</th></tr></thead>
  <tbody>
    <tr><th scope="row">Issued by</th><td>National Migration Service</td><td>Electoral Tribunal</td></tr>
    <tr><th scope="row">Who gets it</th><td>Temporary and permanent residents</td><td>Permanent residents who apply</td></tr>
    <tr><th scope="row">Used for</th><td>Proving your status; re-entering Panama</td><td>Everyday ID: banks, contracts, utilities, discounts</td></tr>
  </tbody>
</table>
</div>

<h2 id="steps">The usual steps</h2>
<ol class="steps">
  <li>Residency is approved and your lawyer collects your residency card.</li>
  <li>If you are a permanent resident, your lawyer books a cédula appointment with the Electoral Tribunal.</li>
  <li>You attend in person with your passport and residency card for photos and fingerprints.</li>
  <li>You collect the cédula when it is ready.</li>
</ol>

<h2 id="using">Using your cédula</h2>
<ul>
  <li>Show it for <a href="/pensionado-discounts/">Pensionado discounts</a>.</li>
  <li>Use it to open a bank account more easily; see <a href="/banks-in-panama-for-expats/">banks</a>.</li>
  <li>It's needed for your <a href="/panama-drivers-licence/">Panamanian driver's licence</a>.</li>
  <li>Keep your passport current too; you still need it to travel.</li>
</ul>
<p>Starting out? See <a href="/residency/">Residency</a> and <a href="/residency-documents/">documents to bring</a>.</p>
""",
"faq": [
("What is a cédula in Panama?",
 "The cédula is Panama's national ID card. Foreign permanent residents can get one with an E in the number, and it is the ID most businesses and offices expect."),
("Do temporary residents get a cédula in Panama?",
 "Generally no. Temporary residents use their residency card; the cédula is for permanent residents."),
("Do I need a cédula for Pensionado discounts?",
 "Your Pensionado residency card or cédula is what you show to claim discounts. The cédula is the most widely recognised."),
],
"related": ["residency", "residency-documents", "pensionado-discounts"],
},

# ---------------------------------------------------------------- ELECTRICITY
{
"slug": "electricity-and-utilities",
"title": "Electricity, Water and Utility Bills in Panama for Expats",
"h1": "Electricity and utility bills in Panama",
"kicker": "Utilities",
"description": "How electricity, water, gas and internet work in Panama: who supplies them, why air conditioning drives your bill, Pensionado discounts and ways to keep costs down.",
"lead": "Electricity is the utility that surprises most expats in Panama, mainly because of air conditioning on the coast and in the city. Power is supplied by ENSA in eastern Panama and by Naturgy (EDEMET and EDECHI) in the west and Chiriquí; water is mostly supplied by IDAAN; most kitchens cook with bottled gas. Pensionado holders get 25% off the first 600 kWh of electricity a month.",
"body": """
<h2 id="electricity">Electricity</h2>
<ul>
  <li><strong>Who supplies it:</strong> ENSA covers much of eastern Panama, including parts of Panama City and Colón; Naturgy's EDEMET and EDECHI cover the west, the central provinces and Chiriquí.</li>
  <li><strong>What drives the bill:</strong> air conditioning, above all. Homes in Boquete, Volcán and El Valle rarely need it; coastal and city homes often run it daily.</li>
  <li><strong>Discount:</strong> Pensionados get 25% off the first 600 kWh a month. See <a href="/pensionado-discounts/">Pensionado discounts</a>.</li>
  <li><strong>Power cuts</strong> happen, especially in rural areas and storms; many people add surge protectors and a small backup.</li>
  <li><strong>Solar</strong> is increasingly common; ask about net metering with your supplier.</li>
</ul>

<h2 id="water">Water</h2>
<p>Most homes are on IDAAN, the national water authority, though some areas use local systems or wells. Cuts happen in some places, so many houses have a storage tank. Tap water is drinkable in much of Panama City; elsewhere, ask locally.</p>

<h2 id="gas">Cooking gas</h2>
<p>Most kitchens use bottled gas. Small tanks are subsidised and sold at shops and petrol stations; delivery is common.</p>

<h2 id="internet">Internet and phone</h2>
<p>Fibre is common in cities and larger towns; rural homes often use Starlink. See <a href="/phones-and-internet/">phones and internet</a> and <a href="/vpn-and-streaming/">VPNs and streaming</a>.</p>

<h2 id="tips">Keeping bills down</h2>
<ul>
  <li>Choose a home with shade, cross-ventilation and ceiling fans.</li>
  <li>Use inverter air conditioners and only cool the rooms you use.</li>
  <li>Before renting, ask to see recent bills. See <a href="/renting-long-term/">renting long-term</a>.</li>
</ul>
<p>For full monthly budgets, see <a href="/cost-of-living/">cost of living</a>.</p>
""",
"faq": [
("Why is electricity expensive in Panama?",
 "Mostly because of air conditioning. Homes on the coast and in Panama City often run it daily, while homes in cooler mountain towns like Boquete rarely need it."),
("Who supplies electricity in Panama?",
 "ENSA supplies much of eastern Panama, and Naturgy's EDEMET and EDECHI supply the west, the central provinces and Chiriquí."),
("Do Pensionados get a discount on electricity in Panama?",
 "Yes. Pensionado holders get 25% off the first 600 kWh of home electricity a month under current law."),
],
"related": ["cost-of-living", "renting-long-term", "pensionado-discounts"],
},

# ---------------------------------------------------------------- HOUSEHOLD HELP
{
"slug": "hiring-household-help",
"title": "Hiring Household Help in Panama: Pay, Rules and Tips",
"h1": "Hiring household help in Panama",
"kicker": "Household help",
"description": "Hiring a housekeeper, gardener or caregiver in Panama: the 2026 domestic worker minimum wage, social security, the thirteenth-month bonus, contracts and fair practice.",
"lead": "Many expats in Panama employ a housekeeper, gardener or caregiver. Domestic workers have legal rights: the 2026 minimum wage for full-time domestic work is US$350 a month in Region 1 and US$320 in Region 2, and employers are expected to register them with the Social Security Fund (CSS), pay the thirteenth-month bonus and give paid holidays.",
"body": """
<p class="notice"><strong>General information, not legal advice.</strong> Minimum wages from Executive Decree 13 of 31 December 2025, in force from 16 January 2026. Check the rules with a Panamanian accountant or labour lawyer.</p>

<h2 id="pay">Pay</h2>
<ul>
  <li>The 2026 domestic worker minimum is <strong>US$350 a month</strong> in Region 1 and <strong>US$320</strong> in Region 2 for full-time work; many expats pay more.</li>
  <li>Part-time and daily help is common; agree the rate and hours clearly.</li>
  <li>The <strong>thirteenth month</strong> (décimo tercer mes) is paid in three instalments through the year.</li>
</ul>

<h2 id="obligations">Your obligations as an employer</h2>
<ul>
  <li>Register the worker with the CSS and pay contributions, which give them health cover and pension rights.</li>
  <li>Give paid vacation and respect rest days.</li>
  <li>Use a written agreement setting out duties, hours and pay.</li>
  <li>Ending employment can involve severance; take advice first.</li>
</ul>

<h2 id="finding">Finding good help</h2>
<ul>
  <li>Ask neighbours and local expat groups for recommendations; see <a href="/making-friends-expat-community/">expat community</a>.</li>
  <li>Check references and agree a trial period.</li>
  <li>Some Spanish helps a lot; see <a href="/learning-spanish/">learning Spanish</a>, or start with a self-study course such as {ROCKET}.</li>
</ul>

<h2 id="care">Caregivers</h2>
<p>Live-in and daily caregivers are a common alternative to assisted living. See <a href="/ageing-in-panama/">ageing in Panama</a>.</p>
""",
"faq": [
("How much do you pay a maid in Panama?",
 "The 2026 legal minimum for full-time domestic work is US$350 a month in Region 1 and US$320 in Region 2. Many expat employers pay more, and part-time help is paid by the day or hour."),
("Do I have to register a housekeeper with social security in Panama?",
 "Employers are expected to register domestic workers with the Social Security Fund (CSS) and pay contributions. Check the details with an accountant."),
("Do domestic workers in Panama get a thirteenth month?",
 "Yes. The thirteenth-month bonus is paid in three instalments during the year."),
],
"related": ["cost-of-living", "ageing-in-panama", "first-30-days"],
},

# ---------------------------------------------------------------- SCHOOLS
{
"slug": "international-schools",
"title": "International Schools in Panama for Expat Families",
"h1": "International schools in Panama",
"kicker": "Schools",
"description": "International and bilingual schools in Panama for expat families: curricula (IB, American, British), where they are, how to choose and what to ask on a visit.",
"lead": "Most international schools in Panama are in and around Panama City, where families choose between International Baccalaureate (IB), American and British curricula, plus many bilingual Panamanian schools. Outside the capital, options are fewer, so families moving to beach or mountain towns often weigh school runs, smaller local schools or online schooling.",
"body": """
<h2 id="city">Panama City</h2>
<p>Well-known options include the International School of Panama (IB), Balboa Academy (American curriculum), the Metropolitan School (IB) and King's College (British curriculum), along with many bilingual Panamanian private schools. Several are in Clayton and Costa del Este, which is one reason families like those areas; see <a href="/panama-city-neighbourhoods/">Panama City neighbourhoods</a>.</p>

<h2 id="outside">Outside the capital</h2>
<ul>
  <li><strong>Coronado and the beaches:</strong> a handful of bilingual private schools; some families drive further.</li>
  <li><strong>Boquete and David:</strong> bilingual schools and smaller private options.</li>
  <li><strong>Rural areas:</strong> local schools in Spanish, or online schooling.</li>
</ul>

<h2 id="choosing">How to choose</h2>
<ul>
  <li><strong>Curriculum:</strong> pick the one that fits where your children may study later.</li>
  <li><strong>Accreditation:</strong> ask which bodies accredit the school.</li>
  <li><strong>Calendar:</strong> some schools follow Panama's March–December year, others the August–June year.</li>
  <li><strong>Commute:</strong> visit at school-run time; traffic decides a lot.</li>
  <li><strong>Waiting lists</strong> at popular schools; apply early.</li>
</ul>

<h2 id="moving">Moving with children</h2>
<p>Children usually travel on the family's residency application as dependants; see <a href="/residency/">Residency</a> and <a href="/residency-documents/">documents to bring</a>. Spanish lessons before the move help children settle; {ITALKI} and {PREPLY} have tutors for kids.</p>
""",
"faq": [
("Are there international schools in Panama?",
 "Yes, mostly in Panama City, including IB, American and British curriculum schools, plus many bilingual Panamanian private schools."),
("What school year does Panama follow?",
 "Panamanian schools mostly run from March to December, while many international schools follow an August to June calendar."),
("Are there international schools in Boquete or Coronado?",
 "Both areas have bilingual private schools, but the widest choice of international curricula is in Panama City."),
],
"related": ["panama-city-neighbourhoods", "where-to-live", "learning-spanish"],
},

# ---------------------------------------------------------------- COMMUNITY
{
"slug": "making-friends-expat-community",
"title": "Making Friends in Panama: Expat Groups and Community",
"h1": "Making friends and finding community in Panama",
"kicker": "Community",
"description": "How expats make friends in Panama: where communities are biggest, groups and clubs, volunteering, meeting Panamanians and avoiding the expat bubble.",
"lead": "Expats make friends in Panama mostly through local groups, volunteering, classes and the regular events in towns with established communities, such as Boquete, Coronado and Panama City. In smaller towns, learning Spanish and joining local life matters far more. Loneliness in the first year is common, and planning for it helps.",
"body": """
<h2 id="where">Where the communities are</h2>
<ul>
  <li><strong>Boquete:</strong> the most active scene, with clubs, theatre, markets and volunteering. See <a href="/living-in-boquete/">Boquete</a>.</li>
  <li><strong>Coronado and the beaches:</strong> golf, social clubs and beach groups. See <a href="/living-in-coronado/">Coronado</a>.</li>
  <li><strong>Panama City:</strong> professional networks, international groups and sports clubs.</li>
  <li><strong>Pedasí and Azuero:</strong> small and friendly, with more Panamanian social life. See <a href="/living-in-pedasi/">Pedasí</a>.</li>
</ul>

<h2 id="ways">Ways to meet people</h2>
<ul>
  <li>Local community groups and town Facebook and WhatsApp groups.</li>
  <li>International networking groups in Panama City.</li>
  <li>Volunteering with animal rescues, schools and community projects.</li>
  <li>Classes: Spanish, dance, cooking, yoga.</li>
  <li>Sports: surfing, hiking, golf, pickleball.</li>
</ul>

<h2 id="panamanians">Making Panamanian friends</h2>
<p>Spanish opens the door. Lessons with {ITALKI} or {PREPLY}, or a self-study course such as {ROCKET}, help a lot before you arrive; see <a href="/learning-spanish/">learning Spanish</a>. Join local festivals and say yes to invitations.</p>

<h2 id="first-year">The first year</h2>
<p>Many people find the first six months the hardest: setting up a home, paperwork and missing family. Expect it, build a routine and keep in touch with people at home. See <a href="/first-30-days/">your first 30 days</a> and <a href="/pros-and-cons-of-living-in-panama/">the pros and cons</a>.</p>
""",
"faq": [
("Is it easy to make friends in Panama as an expat?",
 "In towns with large communities such as Boquete, Coronado and Panama City, there are many clubs and events. In smaller towns, Spanish and joining local life matter more."),
("Where is the biggest expat community in Panama?",
 "Boquete, the Pacific beaches around Coronado and Panama City have the largest expat communities."),
("How do you meet Panamanians?",
 "Learn some Spanish, join local festivals, classes and sports, and accept invitations. Volunteering is another good way in."),
],
"related": ["learning-spanish", "where-to-live", "first-30-days"],
},

# ---------------------------------------------------------------- RAINY SEASON
{
"slug": "rainy-season-by-region",
"title": "Rainy Season in Panama by Region: When and Where It Rains",
"h1": "Panama's rainy season, region by region",
"kicker": "Rainy season",
"description": "When the rainy season runs in Panama and how it differs by region: the Pacific coast, the Azuero dry arc, the highlands, Panama City and the Caribbean side.",
"lead": "On Panama's Pacific side, the dry season runs roughly from mid-December to April and the rainy season from May to November, with October and November usually the wettest. The Azuero Peninsula and the coast around Coronado are among the driest areas, the highlands around Boquete get mist and drizzle even in the dry months, and the Caribbean side, including Bocas del Toro, gets rain all year.",
"body": """
<h2 id="regions">Region by region</h2>
<div class="table-wrap">
<table>
  <caption>Rain patterns across Panama</caption>
  <thead><tr><th scope="col">Region</th><th scope="col">Pattern</th></tr></thead>
  <tbody>
    <tr><th scope="row">Panama City</th><td>Dry mid-December to April; afternoon storms May to November, heaviest in October and November</td></tr>
    <tr><th scope="row">Pacific beaches (Coronado)</th><td>Among the drier areas, with a long sunny dry season</td></tr>
    <tr><th scope="row">Azuero (Pedasí, Chitré, Las Tablas)</th><td>Part of the "dry arc"; very dry and hot in the dry season</td></tr>
    <tr><th scope="row">Chiriquí highlands (Boquete, Volcán)</th><td>Wet season rain plus mist and drizzle (<em>bajareque</em>) in the dry months; varies a lot between valleys</td></tr>
    <tr><th scope="row">El Valle</th><td>Cooler and damp, with frequent mist</td></tr>
    <tr><th scope="row">Caribbean (Bocas del Toro, Colón)</th><td>Rain spread through the year; September and October often calmer</td></tr>
  </tbody>
</table>
</div>

<h2 id="daily">What rainy season is really like</h2>
<p>Most days start sunny, with heavy storms in the afternoon or evening. There is often a short drier spell around late June or July. Mould, flooding on some roads and power cuts are the practical issues; landslides can affect mountain roads.</p>

<h2 id="choosing">Why it matters when choosing a town</h2>
<ul>
  <li>Visit in the season you expect to like less.</li>
  <li>Ask neighbours about flooding and road access in October.</li>
  <li>Check homes for damp and drainage. See <a href="/renting-long-term/">renting long-term</a>.</li>
</ul>
<p>Planning a scouting trip? Cover it with {SAFETYWING} or {GENKI_TRAVELER}, and see <a href="/boquete-vs-coronado/">Boquete vs Coronado</a> and <a href="/where-to-live/">where to live</a>.</p>
""",
"faq": [
("When is the rainy season in Panama?",
 "On the Pacific side, roughly May to November, with October and November usually the wettest. The dry season runs from about mid-December to April."),
("What is the driest part of Panama?",
 "The Azuero Peninsula and the Pacific coast around Coronado are among the driest areas, sometimes called the dry arc."),
("Does it rain all year in Bocas del Toro?",
 "Yes. The Caribbean side gets rain spread through the year, though September and October are often calmer and drier."),
],
"related": ["where-to-live", "boquete-vs-coronado", "living-in-bocas-del-toro"],
},

# ---------------------------------------------------------------- HOSPITALS
{
"slug": "hospitals-in-panama-city",
"title": "Hospitals in Panama City for Expats: Private Care Guide",
"h1": "Hospitals in Panama City for expats",
"kicker": "Hospitals",
"description": "The main private hospitals expats use in Panama City, what to expect, insurance and direct billing, emergencies, and how care outside the capital compares.",
"lead": "Panama City has the country's largest private hospitals and most specialists. The main ones expats use include Hospital Punta Pacífica, which is affiliated with Johns Hopkins Medicine International, Hospital Nacional, Hospital Paitilla, Clínica Hospital San Fernando and Hospital Santa Fe. Many doctors trained abroad and speak English, and costs are well below US levels.",
"body": """
<h2 id="hospitals">The main private hospitals</h2>
<ul>
  <li><strong>Hospital Punta Pacífica:</strong> in Punta Pacífica, affiliated with Johns Hopkins Medicine International.</li>
  <li><strong>Hospital Nacional:</strong> central, on Avenida Cuba.</li>
  <li><strong>Hospital Paitilla:</strong> one of the longest-established private hospitals.</li>
  <li><strong>Clínica Hospital San Fernando:</strong> a large private hospital with clinics around the city.</li>
  <li><strong>Hospital Santa Fe:</strong> another established private option.</li>
</ul>
<p>Living near your preferred hospital is one reason retirees choose Punta Pacífica and Paitilla; see <a href="/panama-city-neighbourhoods/">Panama City neighbourhoods</a>.</p>

<h2 id="insurance">Insurance and paying</h2>
<ul>
  <li>Ask which insurers each hospital bills directly; otherwise you pay and claim back.</li>
  <li>Hospitals often ask for a deposit or a card guarantee on admission.</li>
  <li>Pensionados get 15% off private hospital bills and 20% off doctors' fees; see <a href="/pensionado-discounts/">Pensionado discounts</a>.</li>
</ul>
<p>Compare plans in our <a href="/expat-health-insurance/">expat health insurance</a> guide; {ICI} compares international plans, and {GENKI_NATIVE} is one you can apply for online if you are 55 or younger.</p>

<h2 id="emergencies">Emergencies</h2>
<ul>
  <li>Know the nearest emergency department to your home and keep its number in your phone.</li>
  <li>Private ambulance services operate in the city; some insurers include them.</li>
  <li>Keep a list of medicines, allergies and your insurance details with you.</li>
</ul>

<h2 id="outside">Outside the capital</h2>
<p>David, Chitré and Las Tablas have hospitals for most needs, and specialist care usually means Panama City. See <a href="/healthcare/">healthcare in Panama</a>.</p>
""",
"faq": [
("What is the best hospital in Panama City?",
 "Hospital Punta Pacífica, affiliated with Johns Hopkins Medicine International, Hospital Nacional, Hospital Paitilla, Clínica Hospital San Fernando and Hospital Santa Fe are the private hospitals expats use most."),
("Do doctors in Panama speak English?",
 "Many private doctors in Panama City trained abroad and speak English. It is less common outside the capital."),
("Do Panama hospitals accept international insurance?",
 "Many do, and some bill insurers directly. Check with both your insurer and the hospital before you need care."),
],
"related": ["healthcare", "expat-health-insurance", "medicare-and-panama"],
},

# ---------------------------------------------------------------- RENTING
{
"slug": "renting-long-term",
"title": "Renting Long-Term in Panama: Leases, Deposits and Scams",
"h1": "Renting long-term in Panama",
"kicker": "Renting",
"description": "How long-term rentals work in Panama: finding a place, leases, deposits, who pays what, furnished vs unfurnished, and how to avoid rental scams.",
"lead": "Long-term rentals in Panama usually come with a one-year lease, a deposit of about one month's rent plus the first month in advance, and utilities in the tenant's name or paid on top. The best places are often found through local contacts rather than big websites, and the golden rule is never to send money for a place you or someone you trust hasn't seen.",
"body": """
<h2 id="finding">Finding a place</h2>
<ul>
  <li>Spend time in the town first, then ask locally: neighbours, expat groups and shop owners know what's coming up.</li>
  <li>Local listing sites and town Facebook groups have the widest choice.</li>
  <li>Walk the streets: "Se alquila" signs are common.</li>
</ul>

<h2 id="lease">Leases and deposits</h2>
<ul>
  <li>Leases are usually for one year; shorter terms cost more.</li>
  <li>Expect a deposit of about one month's rent plus the first month in advance.</li>
  <li>Get a written lease in Spanish with an English translation, listing the inventory and condition.</li>
  <li>Agree who pays the building or community maintenance fee, repairs and garden or pool care.</li>
</ul>

<h2 id="costs">Furnished or unfurnished</h2>
<p>Furnished homes cost more but save buying furniture that may not suit Panama's humidity. Ask for recent electricity bills; air conditioning can double your costs. See <a href="/electricity-and-utilities/">electricity and utilities</a>.</p>

<h2 id="scams">Avoiding scams</h2>
<ul>
  <li>Never wire a deposit for a place no one you trust has seen.</li>
  <li>Check the owner is who they say they are; a lawyer can check the property at the Public Registry.</li>
  <li>Be wary of prices far below the area's norm and pressure to pay quickly.</li>
  <li>Pay by traceable bank transfer and get receipts.</li>
  <li>Fake listing sites and copied ads are common; a browser tool such as {SURFSHARK_SCAM} flags known scam sites before you enter any details.</li>
</ul>

<h2 id="checks">Before you sign</h2>
<ul>
  <li>Visit in rain to check for leaks and flooding; see <a href="/rainy-season-by-region/">rainy season by region</a>.</li>
  <li>Test water pressure, internet speed and mobile signal.</li>
  <li>Check if pets are allowed; see <a href="/moving-to-panama-with-pets/">moving with pets</a>.</li>
</ul>
<p>Thinking about buying later? See <a href="/housing/">renting and buying property</a>.</p>
""",
"faq": [
("How much deposit do you pay to rent in Panama?",
 "Usually about one month's rent as a deposit plus the first month in advance, though it varies by landlord and area."),
("How long are rental leases in Panama?",
 "Long-term leases are usually one year. Shorter stays are possible but usually cost more per month."),
("How do I avoid rental scams in Panama?",
 "Never send money for a property no one you trust has seen, check the owner's identity, be wary of prices far below normal and pay by traceable bank transfer with receipts."),
],
"related": ["housing", "electricity-and-utilities", "first-30-days"],
},

# ---------------------------------------------------------------- AGEING
{
"slug": "ageing-in-panama",
"title": "Ageing in Panama: Care, Assisted Living and Planning Ahead",
"h1": "Ageing in Panama",
"kicker": "Ageing in Panama",
"description": "Planning for later life in Panama: healthcare access, home care and caregivers, assisted living options, wills, medical directives and when to consider moving closer to care.",
"lead": "Panama has fewer assisted living facilities than North America, so most older expats who need help hire caregivers at home, which costs far less than in North America. Planning ahead matters: living near good hospitals, keeping health insurance in place, writing a Panamanian will and making your wishes known to family all make later years easier.",
"body": """
<h2 id="location">Choose your location with later life in mind</h2>
<ul>
  <li>Hospitals and specialists are concentrated in Panama City, with good care in David and parts of Azuero. See <a href="/hospitals-in-panama-city/">hospitals in Panama City</a>.</li>
  <li>Walkable towns and single-storey homes make life easier as mobility changes.</li>
  <li>Being near your community matters as much as being near care; see <a href="/making-friends-expat-community/">expat community</a>.</li>
</ul>

<h2 id="care">Home care and assisted living</h2>
<ul>
  <li><strong>Home caregivers,</strong> live-in or daily, are the most common option; see <a href="/hiring-household-help/">hiring household help</a>.</li>
  <li><strong>Nursing services</strong> can visit at home in larger towns.</li>
  <li><strong>Assisted living and care homes</strong> exist but are limited; visit several and talk to residents' families.</li>
</ul>

<h2 id="insurance">Keep insurance in place</h2>
<p>Health insurance gets harder to buy with age, so keep your cover going and check its renewal terms. See <a href="/expat-health-insurance/">expat health insurance</a> and <a href="/medicare-and-panama/">Medicare and Panama</a>; {ICI} compares international plans.</p>

<h2 id="legal">Legal planning</h2>
<ul>
  <li>Make a Panamanian will for assets in Panama, alongside any will at home.</li>
  <li>Put medical wishes and a power of attorney in writing, and give copies to family and your doctor.</li>
  <li>Keep a printed emergency sheet with contacts, insurance and medicines.</li>
</ul>
<p>Pensionado discounts on doctors, medicines and hospitals help with costs; see <a href="/pensionado-discounts/">the full list</a>.</p>
""",
"faq": [
("Is there assisted living in Panama?",
 "There are some assisted living and care homes, but far fewer than in North America. Most older expats who need help hire caregivers at home."),
("How much does home care cost in Panama?",
 "Much less than in the US or Canada. The legal minimum for full-time domestic work in 2026 is US$350 a month in Region 1, and trained caregivers and nurses cost more."),
("Do I need a Panamanian will?",
 "It is generally recommended for assets in Panama, alongside your will at home. A Panamanian lawyer can prepare it."),
],
"related": ["hospitals-in-panama-city", "medicare-and-panama", "hiring-household-help"],
},

# ---------------------------------------------------------------- MAIL
{
"slug": "getting-your-mail-in-panama",
"title": "Getting Your Mail in Panama: PO Boxes, Couriers and Virtual Mailboxes | Panama Expat Life",
"h1": "Getting your mail in Panama",
"kicker": "Getting your mail",
"description": "Panama has no home mail delivery. How expats receive letters and parcels: post office boxes, general delivery, couriers, and a virtual mailbox for mail from home.",
"lead": "Panama has no home mail delivery. Most expats use two systems: a post office box or a courier for things sent to Panama, and a virtual mailbox for bank, pension and tax letters from home. Set up the mailbox before you move.",
"checked": "2026-12-21",
"body": """
<h2 id="local">Mail sent to Panama</h2>
<p>The national post office, Correos de Panamá, holds mail at its branches until you collect it. Your options are:</p>
<ul>
  <li><strong>Post office box (<em>apartado postal</em>):</strong> about US$20 a year, or US$15 for retirees. Confirm the current fee at your local branch.</li>
  <li><strong>General delivery (<em>entrega general</em>):</strong> letters are held under your name, so it must match your ID.</li>
  <li><strong>Parcel services:</strong> local companies give you a US address for online shopping and bring the parcel to Panama. You pay the freight and any duty.</li>
  <li><strong>International couriers:</strong> best for a passport, bank card or original document.</li>
</ul>
<p>Many homes have no street number. For couriers, write clear directions and a local phone number on the label.</p>

<h2 id="virtual-mailbox">Letters from the US: use a virtual mailbox</h2>
<p>{MAILBOX} gives you a US street address. Your letters go there instead of to your old home, and you read them online from Panama. You can have mail opened and scanned, forwarded anywhere in the world, or shredded.</p>
<ul>
<li><strong>Price:</strong> US$15 a month for up to 40 envelopes and 35 scanned pages, or US$25 for 100 envelopes and 80 pages. Junk mail doesn't count.</li>
<li><strong>Forwarding:</strong> postage plus US$2 a shipment, by USPS, UPS or FedEx.</li>
<li><strong>Cheques:</strong> they can be posted to your bank for deposit for US$4.95 each, plus postage.</li>
</ul>
<h3>Setting it up</h3>
<ol>
<li>Sign up at {MAILBOX} and choose your address.</li>
<li>Fill in USPS Form 1583, which lets the company receive your mail. You need two forms of ID.</li>
<li>Confirm your identity on a video call. You can do this from abroad, but it's easier before you leave.</li>
<li>File a change of address with USPS, then update your bank, card companies and tax office.</li>
</ol>
<p>Ask your bank first whether it accepts a mailbox service as your address. Some want a home address on file as well.</p>
<h2 id="not-american">If your mail isn't from the US</h2>
<p>The address is in the US, so it only helps with mail sent there. For Canada, the UK, Australia and elsewhere, use your own post office's redirection service or a trusted relative, and switch every account you can to paperless.</p>

<h2 id="checklist">Before you move</h2>
<ul>
  <li>List everyone who still posts you letters: banks, pensions, the tax office, insurers.</li>
  <li>Switch what you can to paperless, then move the rest to your new address.</li>
  <li>Test the mailbox with a letter or two before you leave.</li>
  <li>Bring original residency papers with you. Don't have them posted.</li>
</ul>
<p>Some banks also flag logins from abroad; see our <a href="/vpn-and-streaming/">VPN guide</a>.</p>
""",
"faq": [
("Does Panama have home mail delivery?",
 "No. Letters are collected from a post office, either from a rented box or through general delivery."),
("How do expats get US mail in Panama?",
 "Many use a virtual mailbox: letters go to a US street address, and you read the scans online."),
("How much does Traveling Mailbox cost?",
 "Plans start at US$15 a month for up to 40 envelopes and 35 scanned pages."),
],
"related": ["moving", "vpn-and-streaming", "banks-in-panama-for-expats"],
},
]
