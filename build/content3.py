"""Comparison, safety and how-to pages (added November 2026). Tokens such as {AIRALO}
are filled in by content_new.py."""

from content2 import CHECKLIST_LINE

PAGES3 = [
# ---------------------------------------------------------------- PANAMA VS COSTA RICA
{
"slug": "panama-vs-costa-rica",
"title": "Panama vs Costa Rica for Retirees and Expats (2026) | Panama Expat Life",
"h1": "Panama vs Costa Rica for retirees",
"kicker": "Panama vs Costa Rica",
"description": "Panama and Costa Rica compared for retirees: residency, the US dollar vs the colón, healthcare and the Caja, costs, climate, flights and who each country suits.",
"lead": "Both countries ask retirees for a lifetime pension of about US$1,000 a month, and both tax mainly local income. The biggest differences are money and healthcare: Panama uses the US dollar and leaves health insurance up to you, while Costa Rica uses the colón and requires residents to pay into its public health system, the Caja. Panama's Pensionado visa is also permanent from the start, while Costa Rica's starts as temporary residency.",
"body": CHECKLIST_LINE + """
<p class="notice"><strong>Checked November 2026.</strong> Visa rules and thresholds change; confirm current requirements with an immigration lawyer in the country you choose.</p>

<h2 id="compare">Side by side</h2>
<div class="table-wrap">
<table>
  <caption>Panama and Costa Rica for retirees, November 2026</caption>
  <thead><tr><th scope="col"></th><th scope="col">Panama</th><th scope="col">Costa Rica</th></tr></thead>
  <tbody>
    <tr><th scope="row">Retiree visa</th><td>Pensionado: US$1,000/month lifetime pension (US$750 with Panamanian property over US$100,000)</td><td>Pensionado: US$1,000/month lifetime pension</td></tr>
    <tr><th scope="row">Residency status</th><td>Permanent from approval</td><td>Temporary first, permanent usually after three years</td></tr>
    <tr><th scope="row">Currency</th><td>US dollar</td><td>Costa Rican colón</td></tr>
    <tr><th scope="row">Public healthcare</th><td>Not required; most expats use private care and insurance</td><td>Residents must join the Caja and pay a monthly contribution based on declared income</td></tr>
    <tr><th scope="row">Retiree discounts</th><td>Wide discounts by law on entertainment, travel, restaurants, medicines and more</td><td>More limited</td></tr>
    <tr><th scope="row">Flights</th><td>Tocumen is a regional hub with direct flights across the Americas and to Europe</td><td>Two main international airports, San José and Liberia</td></tr>
    <tr><th scope="row">Climate choice</th><td>Hot coasts and cool highlands within a few hours</td><td>Similar range: Central Valley, beaches, cloud forest</td></tr>
  </tbody>
</table>
</div>

<h2 id="money">Money and costs</h2>
<p>Because Panama uses the US dollar, a US pension or dollar savings buys the same amount year after year. In Costa Rica, a stronger colón in recent years has made dollar incomes go less far. Many retirees find day-to-day costs similar or a little lower in Panama outside the capital, though it depends heavily on where you live.</p>

<h2 id="healthcare">Healthcare</h2>
<p>Costa Rica's Caja gives residents access to the public system, and many add private insurance on top. In Panama, foreign residents rely on private hospitals and either local or international insurance; see our <a href="/expat-health-insurance/">expat health insurance</a> guide.</p>

<h2 id="choose">Which one suits you?</h2>
<ul>
  <li><strong>Panama</strong> tends to suit people who want the US dollar, permanent residency from day one, Pensionado discounts and easy flights home.</li>
  <li><strong>Costa Rica</strong> tends to suit people drawn to its national parks and eco-tourism culture and who like the idea of a public health system.</li>
</ul>
<p>The best test is to visit both. Compare flights on {AVIASALES} and places to stay in Panama on {BOOKING_PANAMA}, and cover the trip with {SAFETYWING} or {GENKI_TRAVELER}. Our <a href="/pros-and-cons-of-living-in-panama/">pros and cons of living in Panama</a> page is a good next read.</p>
""",
"faq": [
("Is it cheaper to retire in Panama or Costa Rica?",
 "It depends on where you live, but many retirees find Panama a little cheaper outside the capital, partly because it uses the US dollar while a stronger colón has made dollar incomes go less far in Costa Rica."),
("Which retirement visa is easier, Panama or Costa Rica?",
 "Both ask for a lifetime pension of about US$1,000 a month. Panama's Pensionado gives permanent residency from approval, while Costa Rica's starts as temporary residency and requires joining the Caja health system."),
("Does Panama have public healthcare for expats like Costa Rica's Caja?",
 "Not in the same way. Most foreign residents in Panama use private hospitals and pay for local or international health insurance."),
],
"related": ["residency", "pros-and-cons-of-living-in-panama", "panama-vs-mexico-vs-ecuador"],
},

# ---------------------------------------------------------------- PANAMA VS MEXICO VS ECUADOR
{
"slug": "panama-vs-mexico-vs-ecuador",
"title": "Panama vs Mexico vs Ecuador for Expats and Retirees (2026) | Panama Expat Life",
"h1": "Panama vs Mexico vs Ecuador for expats",
"kicker": "Panama vs Mexico vs Ecuador",
"description": "Three popular expat destinations compared: residency income requirements, currency, taxes, healthcare, flights and lifestyle in Panama, Mexico and Ecuador.",
"lead": "For a retiree with a pension, Panama has the lowest income bar of the three (US$1,000 a month for the Pensionado), Ecuador asks about US$1,446 a month in 2026, and Mexico's temporary residency usually needs around US$4,300 to US$4,700 a month, depending on the consulate. Panama and Ecuador both use the US dollar; Mexico uses the peso.",
"body": CHECKLIST_LINE + """
<p class="notice"><strong>Checked November 2026.</strong> Mexico's and Ecuador's thresholds are tied to local wage measures and change every year. Confirm current figures with the consulate or an immigration lawyer.</p>

<h2 id="compare">Side by side</h2>
<div class="table-wrap">
<table>
  <caption>Panama, Mexico and Ecuador, November 2026</caption>
  <thead><tr><th scope="col"></th><th scope="col">Panama</th><th scope="col">Mexico</th><th scope="col">Ecuador</th></tr></thead>
  <tbody>
    <tr><th scope="row">Retiree / income route</th><td>Pensionado: US$1,000/month pension</td><td>Temporary residency: about US$4,300&ndash;4,700/month income, or savings of roughly US$75,000+</td><td>Pensioner (jubilado): about US$1,446/month pension</td></tr>
    <tr><th scope="row">Currency</th><td>US dollar</td><td>Mexican peso</td><td>US dollar</td></tr>
    <tr><th scope="row">Residency status</th><td>Permanent from approval</td><td>Temporary, then permanent after four years</td><td>Temporary, permanent possible after about 21 months</td></tr>
    <tr><th scope="row">Where you apply</th><td>In Panama, through a Panamanian lawyer</td><td>At a Mexican consulate abroad</td><td>Online or through the consulate</td></tr>
    <tr><th scope="row">Flights to North America</th><td>Many direct flights from one hub</td><td>The most direct flights, from many airports</td><td>Fewer direct routes</td></tr>
  </tbody>
</table>
</div>

<h2 id="tax">Taxes, briefly</h2>
<p>Panama taxes income earned in Panama and generally not income from abroad, such as a foreign pension. Mexico and Ecuador have different rules for tax residents, and tax treaties with your home country matter. Take advice from a cross-border tax adviser before you move; this is one area where getting it wrong is expensive.</p>

<h2 id="lifestyle">Lifestyle differences</h2>
<ul>
  <li><strong>Mexico</strong> is huge and varied, closest to the US and Canada, with large expat towns and a big food and culture scene.</li>
  <li><strong>Ecuador</strong> is known for very low costs and the spring-like climate of Cuenca and the Andes, with a longer trip home.</li>
  <li><strong>Panama</strong> is small, so beaches, highlands and a modern capital with major hospitals are all within a few hours of each other.</li>
</ul>

<h2 id="next">Next steps</h2>
<p>Shortlist two countries and spend a couple of weeks in each. Compare flights on {AVIASALES}, and move money between countries cheaply with {WISE_COMPARE}. Read our <a href="/panama-vs-costa-rica/">Panama vs Costa Rica</a> comparison and <a href="/residency/">Panama residency guide</a> next.</p>
""",
"faq": [
("Which country is easiest to retire to: Panama, Mexico or Ecuador?",
 "On income alone, Panama's Pensionado has the lowest bar at US$1,000 a month, compared with about US$1,446 for Ecuador and roughly US$4,300 to US$4,700 for Mexico's temporary residency in 2026."),
("Do Panama and Ecuador both use the US dollar?",
 "Yes. Both use the US dollar as their everyday currency, so dollar incomes are not exposed to exchange-rate swings. Mexico uses the peso."),
("Is Panama more expensive than Mexico or Ecuador?",
 "Panama City is generally more expensive than most of Ecuador and many Mexican towns. Smaller Panamanian towns can be competitive, especially once Pensionado discounts are counted."),
],
"related": ["panama-vs-costa-rica", "residency", "cost-of-living"],
},

# ---------------------------------------------------------------- PROS AND CONS
{
"slug": "pros-and-cons-of-living-in-panama",
"title": "Pros and Cons of Living in Panama: An Honest List | Panama Expat Life",
"h1": "The pros and cons of living in Panama",
"kicker": "Pros and cons",
"description": "An honest list of the pros and cons of living in Panama as an expat: the US dollar, residency, climate and healthcare, against bureaucracy, heat, costs and Spanish.",
"lead": "Panama's biggest advantages for expats are the US dollar, an accessible retiree visa, good private hospitals in Panama City, direct flights home and a choice of climates within a few hours. The biggest drawbacks are slow, paper-heavy bureaucracy, heat and humidity on the coasts, higher costs than its reputation suggests, limited specialist care outside the capital and the need for Spanish once you leave the expat areas.",
"body": CHECKLIST_LINE + """
<h2 id="pros">The pros</h2>
<ul>
  <li><strong>The US dollar.</strong> No exchange-rate risk for dollar incomes, and prices are easy to understand.</li>
  <li><strong>Residency.</strong> The Pensionado visa needs a US$1,000 monthly pension and gives permanent residency; Friendly Nations suits many working-age movers. See <a href="/residency/">Residency</a>.</li>
  <li><strong>Retiree discounts</strong> on entertainment, travel, restaurants, medicines and more.</li>
  <li><strong>Territorial tax.</strong> Income from abroad is generally not taxed in Panama.</li>
  <li><strong>Healthcare in the capital.</strong> Modern private hospitals, many doctors trained abroad, and costs well below the US.</li>
  <li><strong>Connections.</strong> Tocumen airport has direct flights across the Americas and to Europe.</li>
  <li><strong>Climate choice.</strong> Beaches, cool highlands and islands, all in a small country.</li>
  <li><strong>Outside the hurricane belt.</strong> Panama sits south of the usual hurricane track.</li>
</ul>

<h2 id="cons">The cons</h2>
<ul>
  <li><strong>Bureaucracy.</strong> Paperwork is slow, rules change, and almost everything needs a lawyer, an apostille or a translation.</li>
  <li><strong>Heat and rain.</strong> The coasts are hot all year, and the rainy season is long in most of the country.</li>
  <li><strong>Not as cheap as you've heard.</strong> Imported goods, electricity for air conditioning and city housing add up. See <a href="/cost-of-living/">Cost of living</a>.</li>
  <li><strong>Healthcare outside the city.</strong> Specialist care usually means a trip to Panama City.</li>
  <li><strong>Spanish.</strong> You can manage in English in the expat towns, but not much further. See <a href="/learning-spanish/">Learning Spanish</a>.</li>
  <li><strong>Driving and roads.</strong> Driving can be aggressive, and roads outside the main highways vary. See <a href="/panama-drivers-licence/">Getting a driver's licence</a>.</li>
  <li><strong>Banking.</strong> Opening an account takes time and paperwork. See <a href="/money/">Money</a>.</li>
</ul>

<h2 id="who">Who tends to be happiest</h2>
<p>People who visit first, keep a sense of humour about paperwork, learn some Spanish and choose their town for how they will actually live, not how it felt on holiday. Spending one to three weeks in each area on your shortlist is the single best way to find out.</p>
<p>Comparing countries? See <a href="/panama-vs-costa-rica/">Panama vs Costa Rica</a>, <a href="/panama-vs-mexico-vs-ecuador/">Panama vs Mexico vs Ecuador</a> and <a href="/panama-vs-belize/">Panama vs Belize</a>. Ready to plan? Follow our <a href="/start-here/">step-by-step roadmap</a>.</p>
""",
"faq": [
("What are the downsides of living in Panama?",
 "The most common are slow bureaucracy, heat and humidity on the coasts, higher costs than expected for imported goods and air conditioning, limited specialist care outside Panama City and the need for Spanish outside expat areas."),
("Why do so many retirees move to Panama?",
 "Mainly for the US dollar, the Pensionado visa with its retiree discounts, private healthcare in Panama City, direct flights home and a choice of climates from beaches to cool mountain towns."),
("Is Panama a good place to live for Americans and Canadians?",
 "Many find it a good fit, especially retirees and people who earn in US dollars. It suits people who are patient with bureaucracy and willing to learn some Spanish."),
],
"related": ["start-here", "is-panama-safe", "panama-vs-costa-rica"],
},

# ---------------------------------------------------------------- SAFETY
{
"slug": "is-panama-safe",
"title": "Is Panama Safe for Expats? Crime, Areas to Avoid and Natural Hazards | Panama Expat Life",
"h1": "Is Panama safe for expats?",
"kicker": "Safety",
"description": "How safe Panama is for expats in 2026: government travel advice, the areas to avoid, everyday crime, road safety, earthquakes and flooding, and practical precautions.",
"lead": "Most expats in Panama live safely, taking the same precautions they would in a mid-sized North American city. The US State Department rates Panama Level 2, \"exercise increased caution\", mainly because of crime, and advises against travel to the Mosquito Gulf and parts of the Darién near the Colombian border, areas where expats don't live. Day to day, petty theft, road safety and natural hazards such as flooding matter more than violent crime.",
"body": CHECKLIST_LINE + """
<h2 id="advice">What governments say</h2>
<ul>
  <li><strong>United States:</strong> Level 2, exercise increased caution, due to crime (advisory issued August 2026). Do not travel to the Mosquito Gulf, and parts of the Darién are also flagged.</li>
  <li><strong>Canada:</strong> avoid all travel to areas of the Darién south of Metetí, and, after the earthquake of 9 October 2026, avoid non-essential travel to some townships in Veraguas.</li>
</ul>
<p>Check the current advice from <a href="https://travel.state.gov/en/international-travel/travel-advisories/panama.html" rel="noopener" target="_blank">the US State Department</a> or <a href="https://travel.gc.ca/destinations/Panama" rel="noopener" target="_blank">the Government of Canada</a> before you travel.</p>

<h2 id="crime">Everyday crime</h2>
<ul>
  <li>Petty theft and break-ins are the most common problems. Don't leave valuables in cars or on the beach.</li>
  <li>In Panama City, some neighbourhoods next to popular areas, and parts of Colón city, are best avoided, especially at night. Ask locally.</li>
  <li>Use Uber or a taxi you have called rather than hailing one late at night.</li>
  <li>Homes in expat areas usually have bars, gated communities or security; ask what a neighbourhood uses before you rent.</li>
</ul>

<h2 id="roads">Road safety</h2>
<p>For most residents, driving is the bigger everyday risk: fast highway traffic, unlit rural roads, animals and pedestrians on the road, and heavy rain. Avoid driving at night outside towns until you know the roads. See our <a href="/renting-a-car/">renting a car</a> guide.</p>

<h2 id="hazards">Natural hazards</h2>
<ul>
  <li><strong>Earthquakes.</strong> Panama has earthquakes, especially in the west and south; the 9 October 2026 quake damaged parts of Veraguas province, which also takes in the coast around Santa Catalina. Check how a building is constructed before you buy or rent.</li>
  <li><strong>Flooding and landslides</strong> in the rainy season, in some low-lying city streets and on mountain roads.</li>
  <li><strong>Hurricanes</strong> are rare, because Panama lies south of the usual track, though distant storms bring heavy rain.</li>
</ul>

<h2 id="precautions">Simple precautions</h2>
<ul>
  <li>Register with your embassy: STEP for US citizens, Registration of Canadians Abroad for Canadians.</li>
  <li>Keep a copy of your passport and residency card on your phone.</li>
  <li>Carry travel or health insurance with evacuation cover; for scouting trips, see {SAFETYWING}, {GENKI_TRAVELER} and our <a href="/travel-insurance/">travel insurance</a> guide.</li>
</ul>
""",
"faq": [
("Is Panama safe to live in?",
 "Most expats live safely in Panama by taking ordinary precautions. Petty theft and road safety are the most common concerns; the highest-risk areas are remote parts of the Darién and the Mosquito Gulf, where expats don't live."),
("What is the US travel advisory level for Panama?",
 "As of the August 2026 update, Panama is Level 2, exercise increased caution, due to crime, with do-not-travel warnings for the Mosquito Gulf and parts of the Darién."),
("Does Panama get hurricanes?",
 "Rarely. Panama lies south of the usual hurricane track, although distant storms can bring heavy rain and flooding."),
],
"related": ["pros-and-cons-of-living-in-panama", "travel-insurance", "where-to-live"],
},

# ---------------------------------------------------------------- HEALTH INSURANCE
{
"slug": "expat-health-insurance",
"title": "Expat Health Insurance in Panama Compared: Local vs International | Panama Expat Life",
"h1": "Expat health insurance in Panama",
"kicker": "Health insurance",
"description": "How to choose health insurance in Panama: local vs international plans, age limits, pre-existing conditions, deductibles, evacuation cover and what each costs relative to the other.",
"lead": "Expats in Panama choose between local plans, which are cheaper and mainly cover care in Panama, and international plans, which cost more but can cover treatment abroad and are usually more flexible for older applicants. The right choice depends on your age, health history, how much you travel and whether you would ever want treatment back home.",
"body": """
<h2 id="types">The three kinds of cover</h2>
<div class="table-wrap">
<table>
  <caption>Health cover options for expats in Panama</caption>
  <thead><tr><th scope="col">Type</th><th scope="col">What it covers</th><th scope="col">Best for</th></tr></thead>
  <tbody>
    <tr><th scope="row">Local Panamanian plan</th><td>Care in Panama, sometimes limited emergencies abroad</td><td>Younger, healthy residents who will get almost all care in Panama</td></tr>
    <tr><th scope="row">International expat plan</th><td>Care in Panama and other countries, optionally including the US</td><td>Retirees, frequent travellers, people with health histories</td></tr>
    <tr><th scope="row">Nomad or travel medical cover</th><td>Short-term and emergency care while travelling</td><td>Scouting trips, remote workers in the first months</td></tr>
  </tbody>
</table>
</div>

<h2 id="questions">Questions to ask any insurer</h2>
<ul>
  <li><strong>Age limits:</strong> up to what age will they accept new applicants, and can you renew for life?</li>
  <li><strong>Pre-existing conditions:</strong> excluded, covered after a waiting period, or covered with a higher premium?</li>
  <li><strong>Deductible and co-pay:</strong> a higher deductible lowers the premium; pick one you could pay tomorrow.</li>
  <li><strong>Hospital network:</strong> are the hospitals near where you will live included, and do they bill the insurer directly?</li>
  <li><strong>Evacuation:</strong> does it cover medical transport to Panama City or abroad? This matters most in Bocas, Azuero and rural areas.</li>
  <li><strong>US coverage:</strong> including the US raises the price a lot; many people leave it out.</li>
</ul>

<h2 id="compare">Getting quotes</h2>
<p>A broker can compare several insurers at once at no extra cost to you. For international plans, {ICI} compares plans from insurers such as Cigna, GeoBlue, IMG and William Russell and gives free quotes. If you are 55 or younger, {GENKI_NATIVE} is international health insurance you can apply for online, even if you are already abroad. It has no fixed end date, lets you choose any doctor or hospital, and covers the US for emergencies only.</p>
<p>For a scouting trip or your first months as a remote worker, {SAFETYWING} and {GENKI_TRAVELER} are flexible options you can start and stop. Genki Traveler accepts people up to 69 and covers up to 12 months, which suits the months before your long-term plan begins.</p>
<p>The remote-worker visa requires health insurance valid in Panama; see our <a href="/remote-work-visa/">remote-work visa</a> guide.</p>

<h2 id="tips">Tips from expats</h2>
<ul>
  <li>Apply before you move, while your health history is simplest to document.</li>
  <li>Keep copies of your medical records and prescriptions, with generic drug names.</li>
  <li>Ask your chosen hospital which insurers it works with directly before you buy.</li>
</ul>
<p>For hospitals and clinics by region, see our <a href="/healthcare/">healthcare</a> guide.</p>
""",
"faq": [
("What is the best health insurance for expats in Panama?",
 "There is no single best plan. Local plans are cheaper and suit people who will be treated in Panama; international plans cost more but cover care abroad and are usually more flexible for older applicants. A broker can compare both for your age and health."),
("Can I get health insurance in Panama over 65?",
 "Often yes, but choices narrow with age. Some local plans limit new applicants by age, while many international plans accept older applicants. Apply before you move if you can."),
("Do I need health insurance for Panama residency?",
 "Not for every route, but the remote-worker visa requires health insurance valid in Panama, and almost every expat should have cover because serious private treatment is expensive."),
],
"related": ["healthcare", "travel-insurance", "cost-of-living"],
},

# ---------------------------------------------------------------- SHIPPING A CAR
{
"slug": "shipping-a-car-to-panama",
"title": "Shipping a Car to Panama vs Buying One There | Panama Expat Life",
"h1": "Shipping a car to Panama, or buying one there",
"kicker": "Bringing a car",
"description": "Should you ship your car to Panama or buy locally? Import duties, the Pensionado car exemption, ports, paperwork and what buying a car in Panama involves.",
"lead": "For most people, buying a car in Panama works out simpler than shipping one, because import duty and fees can be high and parts for some models are hard to find. The main exception is Pensionado visa holders, who can import a car free of import duty every two years, though they still pay the 7% ITBMS sales tax and have to follow the rules if they sell it later.",
"body": CHECKLIST_LINE + """
<h2 id="ship-or-buy">Ship or buy?</h2>
<div class="table-wrap">
<table>
  <caption>Shipping your car vs buying in Panama</caption>
  <thead><tr><th scope="col"></th><th scope="col">Ship your car</th><th scope="col">Buy in Panama</th></tr></thead>
  <tbody>
    <tr><th scope="row">Upfront cost</th><td>Shipping, port fees, customs broker and import duty (unless exempt)</td><td>Local car prices, often higher than in the US for used cars</td></tr>
    <tr><th scope="row">Paperwork</th><td>Title, bill of lading, customs clearance, inspection and registration</td><td>Transfer at the local municipality, plus insurance</td></tr>
    <tr><th scope="row">Parts and repairs</th><td>Can be difficult for models not sold in Panama</td><td>Common models (Toyota, Hyundai, Kia and others) are easy to service</td></tr>
    <tr><th scope="row">Best for</th><td>Pensionados with a car they love, newer common models</td><td>Almost everyone else</td></tr>
  </tbody>
</table>
</div>

<h2 id="pensionado">The Pensionado exemptions</h2>
<ul>
  <li><strong>Car:</strong> exemption from import duty on a car for personal use every two years. ITBMS (7%) still applies.</li>
  <li><strong>Household goods:</strong> a one-time exemption on household goods up to US$10,000.</li>
  <li><strong>Selling later:</strong> if you sell the car to someone without the same exemption, the exempted duty generally has to be paid first.</li>
</ul>
<p>Your lawyer or customs broker will confirm which documents you need and the time limits that apply after you receive your visa.</p>

<h2 id="how">How shipping works</h2>
<ul>
  <li>Cars usually arrive at the Atlantic ports near Colón or the Pacific port of Balboa, either roll-on/roll-off or in a container with your household goods.</li>
  <li>You must normally be in Panama to clear the car, and it has to pass a police check and registration before it is on the road.</li>
  <li>A customs broker handles most of the clearance.</li>
</ul>
<p>{CONTENEDOR} is the mover we recommend first for container shipments to Panama, including household goods and vehicles; ask for a quote that includes customs clearance and delivery. See also our <a href="/moving/">moving</a> guide.</p>

<h2 id="meanwhile">While you wait</h2>
<p>Whichever you choose, you will need wheels for the first weeks. Compare rentals on {DISCOVERCARS}, {ECONOMYBOOKINGS} or {QEEQ}, and read our <a href="/renting-a-car/">renting a car</a> and <a href="/panama-drivers-licence/">driver's licence</a> guides.</p>
""",
"faq": [
("Is it worth shipping a car to Panama?",
 "Usually only for Pensionado visa holders, who can import a car free of import duty every two years, or for a newer common model you want to keep. For most people, buying locally is simpler and avoids duty, fees and parts problems."),
("Do Pensionados pay tax on importing a car to Panama?",
 "Pensionados are exempt from import duty on a car every two years but still pay the 7% ITBMS sales tax. Duty generally becomes payable if the car is later sold to someone without the exemption."),
("Which port do cars arrive at in Panama?",
 "Usually the Atlantic ports near Colón or the Pacific port of Balboa near Panama City, depending on where it ships from."),
],
"related": ["moving", "renting-a-car", "panama-drivers-licence"],
},

# ---------------------------------------------------------------- PETS
{
"slug": "moving-to-panama-with-pets",
"title": "Moving to Panama with a Dog or Cat: Step by Step | Panama Expat Life",
"h1": "Moving to Panama with a dog or cat",
"kicker": "Pets",
"description": "How to bring a dog or cat to Panama: the health certificate, apostille, the home quarantine request and fee, the 40-day home quarantine, airlines and timing.",
"lead": "Dogs and cats can move to Panama with a veterinary health certificate from your home country, endorsed by the national veterinary authority and authenticated, plus a home quarantine request sent to Panama's Ministry of Health at least three days before arrival. Most pets then spend 40 days in home quarantine with you rather than in a kennel, and you pay a fee of about US$130 per animal in cash at Tocumen airport.",
"body": CHECKLIST_LINE + """
<p class="notice"><strong>Checked November 2026.</strong> Requirements are set by Panama's Ministry of Health (MINSA) and Ministry of Agricultural Development (MIDA) and change from time to time. Confirm the current forms with your vet, your airline and MINSA before you book.</p>

<h2 id="steps">Step by step</h2>
<ol class="steps">
  <li><strong>Check your airline first.</strong> Many airlines limit pets in hot months, and snub-nosed breeds may not be able to fly in the hold at all.</li>
  <li><strong>Microchip and vaccinate.</strong> Rabies and the usual vaccines must be current and recorded on a vaccination card. From the US, the rabies shot must be given from three months of age and at least 30 days before travel, so pets under four months old aren't admitted.</li>
  <li><strong>Get the health certificate.</strong> An accredited vet issues the export health certificate close to departure. From the US it is endorsed by USDA APHIS; from Canada, by the CFIA.</li>
  <li><strong>Authenticate it.</strong> The endorsed certificate needs an apostille or consular legalisation; timing windows are short, so plan backwards from your flight.</li>
  <li><strong>Send the home quarantine request.</strong> At least three days before arrival, email MINSA the request form with copies of the certificate, the authentication, the vaccination record and your passport.</li>
  <li><strong>Arrive at Tocumen.</strong> Pets are checked by MIDA and MINSA at the airport, and you pay the home quarantine fee in cash.</li>
  <li><strong>Home quarantine.</strong> Keep your pet at home for 40 days; an inspection may be arranged.</li>
</ol>

<h2 id="tips">Tips from people who have done it</h2>
<ul>
  <li>Fly direct where you can and avoid the hottest months for pets in the hold.</li>
  <li>Bring cash for the fee, plus printed copies of every document.</li>
  <li>Arrange your first rental before you arrive and confirm pets are allowed; many apartments in Panama City don't allow them.</li>
  <li>Register with a local vet in your first week; good vets are easy to find in Panama City, Boquete, Coronado and David.</li>
</ul>

<h2 id="moving-everything">Moving the rest of your home</h2>
<p>If you are shipping household goods too, {CONTENEDOR} is the mover we recommend first for Panama. See our full <a href="/moving/">moving</a> guide for household goods and cars.</p>
""",
"faq": [
("Do pets have to be quarantined in Panama?",
 "Most dogs and cats arriving with correct paperwork are allowed a 40-day home quarantine, meaning they stay with you at home rather than in a government facility. You request it in advance and pay a fee at the airport."),
("How much does it cost to bring a dog to Panama?",
 "The home quarantine fee is about US$130 per animal, paid in cash at Tocumen airport. Add your vet's fees, the government endorsement, authentication and the airline's pet charge."),
("How far ahead do I need to notify Panama that my pet is arriving?",
 "Send the home quarantine request to Panama's Ministry of Health at least three days before arrival, with copies of your pet's documents and your passport."),
],
"related": ["moving", "first-30-days", "housing"],
},

# ---------------------------------------------------------------- DOCUMENTS
{
"slug": "residency-documents",
"title": "Documents to Bring for Panama Residency: Apostilles, Police Checks and Translations | Panama Expat Life",
"h1": "Documents to bring for Panama residency",
"kicker": "Documents",
"description": "The documents most Panama residency applications need: police record checks, apostilles, birth and marriage certificates, pension letters and Spanish translations.",
"lead": "Almost every Panama residency application needs a valid passport, a recent police record check from your home country, proof of your qualifying income or investment, and, for families, birth and marriage certificates. Documents from abroad must be apostilled in the country that issued them and then translated into Spanish by a certified translator in Panama. Getting these in the right order before you leave home saves the most time.",
"body": """
<p class="notice"><strong>Your lawyer's list wins.</strong> Each residency route has its own checklist, and documents usually need to be recent. Confirm the exact list and how recent each document must be with your Panamanian immigration lawyer before you order anything.</p>

<h2 id="core">The core documents</h2>
<ul>
  <li><strong>Passport</strong> with plenty of validity left, and a copy of every page.</li>
  <li><strong>Police record check:</strong> from the US, an FBI Identity History Summary; from Canada, an RCMP certified criminal record check based on fingerprints.</li>
  <li><strong>Proof of qualification:</strong> a pension letter for the Pensionado; property title, bank deposit or job offer for Friendly Nations.</li>
  <li><strong>Civil documents</strong> for dependants: birth certificates and a marriage certificate.</li>
  <li><strong>Bank reference letter</strong>, often needed for residency and for opening a Panamanian bank account.</li>
  <li>A <strong>health certificate</strong> is usually issued by a doctor in Panama once you arrive.</li>
</ul>

<h2 id="apostille">Apostilles</h2>
<p>An apostille certifies a document for use abroad and is issued in the country that produced it. US federal documents such as the FBI check are apostilled by the US Department of State, and state documents by the state. Canada joined the Apostille Convention in 2024, so Canadian documents are now apostilled by Global Affairs Canada or the relevant province instead of being legalised at a consulate.</p>

<h2 id="translation">Translations</h2>
<p>Documents in English are translated into Spanish by a certified public translator in Panama after they are apostilled. Your lawyer will usually arrange this.</p>

<h2 id="order">Getting the order right</h2>
<ol class="steps">
  <li>Choose your residency route and lawyer.</li>
  <li>Order the police check and civil documents.</li>
  <li>Have each one apostilled.</li>
  <li>Bring the originals to Panama, carried by hand rather than shipped.</li>
  <li>Your lawyer arranges translations and files the application.</li>
</ol>

<h2 id="mail">Keeping a home address</h2>
<p>Banks, pension providers and government offices will keep posting things to your home address. A virtual mailbox such as {MAILBOX} scans your mail so you can read it from Panama. See also <a href="/residency/">Residency</a> and our <a href="/free-checklist/">free move checklist</a>.</p>
""",
"faq": [
("What documents do I need for Panama residency?",
 "Usually a valid passport, a recent police record check from your home country, proof of your qualifying pension, investment or job, and birth or marriage certificates for dependants. Your lawyer will confirm the exact list for your route."),
("Do my documents need an apostille for Panama?",
 "Yes. Documents issued abroad generally need an apostille from the country that issued them, followed by a Spanish translation by a certified translator in Panama."),
("Which police check do Canadians need for Panama residency?",
 "Usually an RCMP certified criminal record check based on fingerprints, apostilled in Canada. Check how recent it must be with your lawyer."),
],
"related": ["residency", "start-here", "first-30-days"],
},

# ---------------------------------------------------------------- SPANISH
{
"slug": "learning-spanish",
"title": "Learning Spanish Before You Move to Panama | Panama Expat Life",
"h1": "Learning Spanish before you move to Panama",
"kicker": "Learning Spanish",
"description": "How much Spanish you need in Panama, where English works and where it doesn't, and the fastest ways to learn: online tutors, classes in Panama and practice tips.",
"lead": "You can get by in English in parts of Panama City, Boquete and Coronado, but daily life, government offices, contractors and most of the country run in Spanish. Even basic conversational Spanish makes paperwork, healthcare and friendships much easier, and the fastest way for most adults to get there is regular one-to-one practice with a tutor, started months before the move.",
"body": CHECKLIST_LINE + """
<h2 id="how-much">How much Spanish do you need?</h2>
<ul>
  <li><strong>Panama City, Boquete, Coronado:</strong> you can manage in English for shopping and restaurants, but not always with landlords, banks, utilities or tradespeople.</li>
  <li><strong>Azuero, Veraguas, David, rural areas:</strong> Spanish is needed for most daily life.</li>
  <li><strong>Healthcare:</strong> many private doctors in the city speak English; in regional clinics it is less common.</li>
</ul>

<h2 id="online">Start online before you move</h2>
<p>One-to-one lessons with a tutor fit around work and let you practise real conversations. {ITALKI} and {PREPLY} both let you choose a tutor by price, schedule and accent. Ask for a Latin American tutor and tell them you are moving to Panama, so you learn the words you will actually hear.</p>
<p>If you would rather study on your own, {ROCKET} is a self-paced Latin American Spanish course with audio lessons and speaking practice. You pay once instead of every month, and you can try part of it free first. It also works well alongside a weekly tutor.</p>
<p>A good rhythm is two or three short lessons a week, plus a little vocabulary practice every day.</p>

<h2 id="in-panama">Keep going once you arrive</h2>
<ul>
  <li>Spanish schools in Panama City and Boquete offer group classes and immersion programmes.</li>
  <li>Volunteer, join a local class or club, and shop at markets rather than only supermarkets.</li>
  <li>Learn the vocabulary for your paperwork: your lawyer's letters, utility bills and the bank.</li>
</ul>

<h2 id="panamanian">Panamanian Spanish</h2>
<p>Panamanians speak quickly and often drop the final "s". You will hear local words such as <em>chuleta</em> (an exclamation), <em>¡qué xopá!</em> (what's up) and <em>pelao</em> (a kid). A tutor who knows Panamanian or Caribbean Spanish helps your ear adjust.</p>
""",
"faq": [
("Do you need to speak Spanish to live in Panama?",
 "Not to arrive, but it helps a great deal. English works in parts of Panama City, Boquete and Coronado, while most of the country, government offices and tradespeople use Spanish."),
("What is the fastest way to learn Spanish before moving to Panama?",
 "For most adults, regular one-to-one lessons with an online tutor, started several months before the move, plus daily practice. Keep going with local classes once you arrive."),
("Is English widely spoken in Panama?",
 "In parts of Panama City and expat towns such as Boquete and Coronado, yes. Elsewhere it is much less common."),
],
"related": ["first-30-days", "living-in-pedasi", "pros-and-cons-of-living-in-panama"],
},

# ---------------------------------------------------------------- DRIVER'S LICENCE
{
"slug": "panama-drivers-licence",
"title": "Getting a Panamanian Driver's Licence as an Expat | Panama Expat Life",
"h1": "Getting a Panamanian driver's licence",
"kicker": "Driver's licence",
"description": "How long you can drive in Panama on a foreign licence, and how residents get a Panamanian licence at Sertracen: authenticating your licence, blood type and tests.",
"lead": "Visitors can drive in Panama on a valid licence from home for up to 90 days from their latest entry. Once you are a resident, you need a Panamanian licence, issued by Sertracen. Most expats convert their home licence rather than taking a full test: you authenticate your licence through your embassy and Panama's foreign ministry, show proof of blood type, pass basic eye and hearing checks, and leave with a licence valid for up to four years.",
"body": CHECKLIST_LINE + """
<p class="notice"><strong>Checked November 2026.</strong> Sertracen's requirements change from time to time and can vary by branch; check their current list before you go.</p>

<h2 id="visitors">Driving as a visitor</h2>
<p>A valid licence from your home country is accepted for up to 90 days from your most recent entry. Carry your passport with the entry stamp. For a scouting trip, compare rentals on {DISCOVERCARS}, {ECONOMYBOOKINGS} or {QEEQ}, and see our <a href="/renting-a-car/">renting a car</a> guide.</p>

<h2 id="convert">Converting your licence as a resident</h2>
<ol class="steps">
  <li><strong>Authenticate your home licence.</strong> Your embassy in Panama certifies it (US citizens use an appointment at the US Embassy), and the certificate is then authenticated by Panama's Ministry of Foreign Affairs.</li>
  <li><strong>Get your blood type certified</strong> at an approved laboratory if it isn't printed on your licence.</li>
  <li><strong>Gather your documents:</strong> passport, residency (migration) card or cédula, your original licence and copies.</li>
  <li><strong>Visit Sertracen</strong> for the eye, hearing and coordination checks, pay the fee and have your photo taken.</li>
</ol>
<p>For permanent residents the licence is valid for up to four years; for temporary residents it runs until your migration card expires, if that is sooner.</p>

<h2 id="tips">Driving tips</h2>
<ul>
  <li>Keep your licence, the car's registration and insurance in the car.</li>
  <li>Highway police checkpoints are common; be polite and have your documents ready.</li>
  <li>Avoid driving at night on rural roads until you know them.</li>
</ul>
<p>Thinking about bringing your own car? Read <a href="/shipping-a-car-to-panama/">shipping a car to Panama</a>.</p>
""",
"faq": [
("Can I drive in Panama with a US or Canadian licence?",
 "Yes, for up to 90 days from your latest entry into Panama. After that, residents need a Panamanian driver's licence."),
("Where do you get a driver's licence in Panama?",
 "From Sertracen, the company that issues licences for Panama's transit authority, at its offices around the country."),
("Do I need to take a driving test in Panama?",
 "Usually not if you convert a valid foreign licence. You authenticate your licence, show your blood type and pass basic eye and hearing checks."),
],
"related": ["renting-a-car", "shipping-a-car-to-panama", "first-30-days"],
},

# ---------------------------------------------------------------- VPN / STREAMING
{
"slug": "vpn-and-streaming",
"title": "Why Expats in Panama Need a VPN: Banking and Streaming | Panama Expat Life",
"h1": "VPNs, streaming and online banking from Panama",
"kicker": "VPN and streaming",
"description": "How expats in Panama keep watching home TV, use online banking without lockouts and stay secure on public Wi-Fi, plus what internet speeds to expect.",
"checked": "2026-12-21",
"lead": "Most streaming services show a different catalogue in Panama, and some banks, tax and government sites back home block or flag logins from abroad. Many expats use a reputable paid VPN to connect through their home country, which is legal in Panama, along with a reliable home internet connection. Fibre is common in Panama City and larger towns; in rural areas, Starlink or fixed wireless often fills the gap.",
"body": """
<h2 id="why">Why expats use a VPN</h2>
<ul>
  <li><strong>Streaming:</strong> to watch the shows and sports included in their home subscriptions.</li>
  <li><strong>Banking and government sites:</strong> some block or flag logins from foreign addresses.</li>
  <li><strong>Security</strong> on café, airport and hotel Wi-Fi.</li>
</ul>
<p>Check each streaming service's terms: some restrict use outside your home country even when a VPN works.</p>

<h2 id="choosing">Choosing a VPN</h2>
<ul>
  <li>Pick a paid, well-reviewed provider with servers in your home country; free VPNs are often slow and may sell your data.</li>
  <li>Make sure it works on your TV or streaming stick, or on your router, not just your phone.</li>
  <li>Test it with your bank and streaming apps during your scouting trip.</li>
</ul>
<p>{SURFSHARK} and {NORDVPN} are two widely used choices, with servers in the US, Canada and the UK and apps for phones, computers and most streaming devices. Surfshark allows unlimited devices on one plan, which suits a household sharing one subscription.</p>

<h2 id="nordvpn">Why NordVPN suits life in Panama</h2>
<p>If you want one simple recommendation, start with {NORDVPN}:</p>
<ul>
  <li>One account covers up to 10 devices.</li>
  <li>It has servers in most countries, including the US, Canada and the UK, plus a Panama location.</li>
  <li>There are apps for phones, computers and many TVs.</li>
  <li>It has a 30-day money-back guarantee, so you can test it with your bank before you move.</li>
</ul>
<p>Install it on every device before you leave home, connect to a server in your home country, and check that your bank, email and streaming apps all work.</p>

<h2 id="limits">What a VPN doesn't do</h2>
<p>The US Federal Trade Commission says public Wi-Fi is now usually safe, because most websites encrypt your data. A VPN adds privacy on top, but it won't protect you from a scam site or a weak password. It doesn't change your obligations either: tell your bank you've moved if its terms require it.</p>

<h2 id="internet">Internet in Panama</h2>
<ul>
  <li><strong>Panama City and large towns:</strong> fibre from the main providers is widely available.</li>
  <li><strong>Beach and mountain towns:</strong> fibre in many areas; ask neighbours which provider actually works on their street.</li>
  <li><strong>Rural homes:</strong> Starlink or fixed wireless are common.</li>
</ul>
<p>For mobile data, an eSIM such as {AIRALO} or {SAILY} works the moment you land; see our <a href="/phones-and-internet/">phones and internet</a> guide.</p>

<h2 id="mail">Paperwork from home</h2>
<p>Banks that won't let you log in from abroad often still post statements. {MAILBOX} scans your mail so you can read it from Panama; see <a href="/getting-your-mail-in-panama/">getting your mail in Panama</a>. To move money home or to Panama, see <a href="/moving-money/">moving money</a>.</p>
""",
"faq": [
("Is using a VPN legal in Panama?",
 "Yes. Using a VPN is legal in Panama. Check each streaming service's own terms, because some restrict use outside your home country."),
("Can I watch Netflix and US TV in Panama?",
 "Netflix works in Panama, but the catalogue differs from the US or Canada. Many expats use a VPN to reach their home catalogue and services such as US network apps."),
("Is internet in Panama good enough to work from home?",
 "In Panama City and most larger towns, fibre is fast and reliable. In rural areas, Starlink or fixed wireless is common. Ask neighbours what works before you rent."),
],
"related": ["phones-and-internet", "remote-work-visa", "money"],
},

# ---------------------------------------------------------------- PENSION BUDGET
{
"slug": "retiring-on-a-pension",
"title": "Retiring in Panama on Social Security or a Canadian Pension: Your Budget | Panama Expat Life",
"h1": "Retiring in Panama on Social Security or a Canadian pension",
"kicker": "Retiring on a pension",
"description": "How US Social Security, CPP and OAS work when you retire to Panama: qualifying for the Pensionado, getting paid, taxes, and building a realistic monthly budget.",
"lead": "A US Social Security payment or a Canadian CPP and OAS pension can qualify you for Panama's Pensionado visa if it adds up to at least US$1,000 a month for life. US Social Security can be paid directly into a US-dollar account at a Panamanian bank, and Panama does not generally tax foreign pensions. Whether the money stretches comfortably depends mostly on where you live and how much air conditioning and imported food you use.",
"body": CHECKLIST_LINE + """
<h2 id="qualify">Does your pension qualify?</h2>
<ul>
  <li>The Pensionado needs a lifetime pension of at least US$1,000 a month, or US$750 if you own Panamanian property worth over US$100,000.</li>
  <li>US Social Security, CPP, OAS and many workplace pensions count; you will need an official letter confirming the monthly amount.</li>
  <li>For Canadians, OAS is paid abroad only if you lived in Canada for at least 20 years after age 18; CPP is paid wherever you live.</li>
</ul>

<h2 id="getting-paid">Getting your pension paid</h2>
<ul>
  <li><strong>US Social Security</strong> offers international direct deposit to US-dollar accounts at Panamanian banks.</li>
  <li><strong>Canadian pensions</strong> can be deposited in your Canadian account; many retirees then move money as needed.</li>
  <li>Moving money between accounts: a service such as {WISE_PENSION} is usually cheaper than a bank wire, especially from Canadian dollars. See <a href="/moving-money/">moving money</a>.</li>
</ul>

<h2 id="budget">Building your monthly budget</h2>
<div class="table-wrap">
<table>
  <caption>The lines that make or break a retirement budget in Panama</caption>
  <thead><tr><th scope="col">Line</th><th scope="col">What moves it most</th></tr></thead>
  <tbody>
    <tr><th scope="row">Housing</th><td>City vs town; furnished vs unfurnished; gated community fees</td></tr>
    <tr><th scope="row">Electricity</th><td>Air conditioning: low in the highlands, high on the coast</td></tr>
    <tr><th scope="row">Health insurance</th><td>Your age, local vs international plan, deductible</td></tr>
    <tr><th scope="row">Food</th><td>Local produce vs imported brands</td></tr>
    <tr><th scope="row">Transport</th><td>Owning a car vs taxis and buses</td></tr>
    <tr><th scope="row">Trips home</th><td>How often you fly back to see family</td></tr>
  </tbody>
</table>
</div>
<p>Pensionado discounts on entertainment, travel, restaurants and medicines help, and many retirees put the money saved towards flights home.</p>

<h2 id="taxes">Taxes</h2>
<p>Panama generally does not tax income from abroad, including foreign pensions. Your home country may still tax you: US citizens file US returns wherever they live, and Canadians need to understand non-resident rules before leaving. Get cross-border tax advice before you move.</p>

<h2 id="home-admin">Home admin</h2>
<p>Pension and tax mail keeps arriving at your old address. {MAILBOX} scans it so you can deal with it from Panama.</p>
<p>Planning for later years? See <a href="/ageing-in-panama/">ageing in Panama</a> and the full list of <a href="/pensionado-discounts/">Pensionado discounts</a>.</p>
""",
"faq": [
("Can I retire in Panama on Social Security alone?",
 "Many people do. A Social Security payment of at least US$1,000 a month qualifies for the Pensionado visa, and in smaller towns or the highlands it can cover a modest lifestyle. Panama City and air-conditioned beach living cost more."),
("Can Social Security be deposited in a Panamanian bank?",
 "Yes. The US Social Security Administration offers international direct deposit to US-dollar accounts at Panamanian banks."),
("Does Panama tax foreign pensions?",
 "Panama generally taxes only income earned in Panama, so a foreign pension is usually not taxed there. Your home country's rules still apply, so get cross-border tax advice."),
],
"related": ["residency", "cost-of-living", "moving-money"],
},

# ---------------------------------------------------------------- REMOTE WORK VISA
{
"slug": "remote-work-visa",
"title": "Panama's Remote Worker (Digital Nomad) Visa Explained | Panama Expat Life",
"h1": "Panama's remote-worker visa explained",
"kicker": "Remote work visa",
"description": "Panama's short-stay visa for remote workers: the US$36,000 income requirement, health insurance, how long it lasts, who qualifies, taxes and the alternatives.",
"lead": "Panama's Short-Stay Visa for Remote Workers lets people employed by, or running, a company outside Panama live in the country and work remotely for up to nine months, renewable once for another nine. You need foreign income of at least US$36,000 a year and health insurance valid in Panama, and you cannot work for Panamanian employers or clients. It is a temporary visa and does not lead to permanent residency on its own.",
"body": """
<p class="notice"><strong>Checked November 2026.</strong> The visa was created by Executive Decree 198 of 2021. Fees and document lists are updated from time to time; confirm them with Panama's National Migration Service or a Panamanian lawyer before you apply.</p>

<h2 id="requirements">The main requirements</h2>
<ul>
  <li>Employment with, or ownership of, a company outside Panama, with income from outside Panama.</li>
  <li>Income of at least <strong>US$36,000 a year</strong> (about US$3,000 a month).</li>
  <li><strong>Health insurance</strong> valid in Panama for the length of your stay.</li>
  <li>A valid passport, a clean police record and the application fee.</li>
</ul>

<h2 id="length">How long it lasts</h2>
<p>Nine months, extendable once for a further nine. If you want to stay longer, look at Friendly Nations or another residency route; see <a href="/residency/">Residency</a>.</p>

<h2 id="tax">Taxes</h2>
<p>Panama taxes income earned in Panama and generally not foreign-source income, which is one reason the visa is popular. Your home country may still tax you, so get advice.</p>

<h2 id="setup">Setting up to work from Panama</h2>
<ul>
  <li><strong>Insurance:</strong> {SAFETYWING} and {GENKI_TRAVELER} are built for remote workers and are common choices for the first months; for longer stays, compare international plans in our <a href="/expat-health-insurance/">health insurance</a> guide.</li>
  <li><strong>Data from day one:</strong> an eSIM from {AIRALO}, {SAILY} or {GIGSKY}.</li>
  <li><strong>Getting paid:</strong> {WISE_NOMAD} holds and converts several currencies with low fees.</li>
  <li><strong>Internet:</strong> fibre is common in Panama City and larger towns. A VPN such as {SURFSHARK} keeps client work secure on café and coworking Wi-Fi; see <a href="/vpn-and-streaming/">VPNs and streaming</a> and <a href="/phones-and-internet/">phones and internet</a>.</li>
</ul>

<h2 id="where">Where remote workers base themselves</h2>
<p>Panama City has the most coworking spaces and fastest internet; Boquete and the Pacific beach towns are popular for a slower pace. See <a href="/panama-city-neighbourhoods/">Panama City neighbourhoods</a> and <a href="/where-to-live/">where to live</a>.</p>
""",
"faq": [
("Does Panama have a digital nomad visa?",
 "Yes. The Short-Stay Visa for Remote Workers lets people working for a company outside Panama live there for up to nine months, renewable once for another nine."),
("How much income do I need for Panama's remote-worker visa?",
 "At least US$36,000 a year, about US$3,000 a month, from sources outside Panama, plus health insurance valid in Panama."),
("Can the remote-worker visa lead to permanent residency in Panama?",
 "Not on its own. To stay long term, most people switch to Friendly Nations or another residency route with the help of a lawyer."),
],
"related": ["residency", "expat-health-insurance", "panama-city-neighbourhoods"],
},

# ---------------------------------------------------------------- FIRST 30 DAYS
{
"slug": "first-30-days",
"title": "Your First 30 Days in Panama: A Checklist for New Arrivals | Panama Expat Life",
"h1": "Your first 30 days in Panama",
"kicker": "First 30 days",
"description": "What to do in your first month in Panama: phone and data, getting around, banking, your lawyer and residency, healthcare, utilities, your embassy and settling in.",
"lead": "In your first month in Panama, the priorities are a working phone, a way to get around, starting your residency and banking paperwork with your lawyer, finding a doctor and pharmacy, and learning how your home's electricity, water and internet are paid. Doing these early makes everything after easier.",
"body": """
<h2 id="week-one">Week one</h2>
<ul>
  <li><strong>Phone and data on landing:</strong> install an eSIM such as {AIRALO} or {SAILY} before you fly, then get a local SIM if you want a Panamanian number.</li>
  <li><strong>Airport to home:</strong> book a transfer with {KIWITAXI} or {WELCOME}, or pick up a rental car from {DISCOVERCARS}.</li>
  <li><strong>Register with your embassy:</strong> STEP for US citizens, Registration of Canadians Abroad for Canadians.</li>
  <li><strong>Meet your lawyer</strong> and hand over your apostilled documents. See <a href="/residency-documents/">residency documents</a>.</li>
</ul>

<h2 id="week-two">Week two</h2>
<ul>
  <li><strong>Start a bank account.</strong> Expect to need reference letters, proof of income and a few visits. Meanwhile, {WISE_FIRST30} is handy for paying in dollars without big fees. See <a href="/money/">Money</a>.</li>
  <li><strong>Find a doctor, clinic and pharmacy</strong> near home, and check they work with your insurer. See <a href="/expat-health-insurance/">health insurance</a>.</li>
  <li><strong>Learn your utilities:</strong> who supplies electricity and water, how bills arrive and where to pay them.</li>
</ul>

<h2 id="weeks-three-four">Weeks three and four</h2>
<ul>
  <li><strong>Transport:</strong> decide whether you need a car. Visitors can drive on a home licence for 90 days; see <a href="/panama-drivers-licence/">getting a driver's licence</a>.</li>
  <li><strong>Pets:</strong> finish home quarantine and register with a local vet. See <a href="/moving-to-panama-with-pets/">moving with pets</a>.</li>
  <li><strong>Community:</strong> join a local group, a class or volunteer work; it is the quickest way to learn how things really work.</li>
  <li><strong>Spanish:</strong> book a few lessons with {ITALKI} or {PREPLY}, or study at your own pace with {ROCKET}. See <a href="/learning-spanish/">learning Spanish</a>.</li>
</ul>

<h2 id="dont">What not to rush</h2>
<p>Don't buy property or sign a long lease in your first month. Spend one to three weeks living in each area on your shortlist first, and you will make a far better choice.</p>
<p>Want the whole timeline, from twelve months before the move? Get the <a href="/free-checklist/">free month-by-month checklist</a> and follow our <a href="/start-here/">step-by-step roadmap</a>.</p>
""",
"faq": [
("What should I do first when I move to Panama?",
 "Get a working phone, arrange transport, register with your embassy and hand your documents to your lawyer to start residency. Then work on banking, healthcare and utilities."),
("How long does it take to open a bank account in Panama?",
 "It often takes several weeks and a few visits, because banks ask for reference letters and proof of income. Start early and use a transfer service in the meantime."),
("Can I drive in Panama when I first arrive?",
 "Yes, on a valid licence from home for up to 90 days from your latest entry. After that, residents need a Panamanian licence."),
],
"related": ["start-here", "residency-documents", "phones-and-internet"],
},
]
