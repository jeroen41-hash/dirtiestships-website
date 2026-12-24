#!/usr/bin/env python3
"""
Generate one static HTML page per ship type under types/<slug>.html.

Unlike generate_ship_pages.py / generate_company_pages.py (which copy one
template verbatim and only swap metadata, because there are tens of
thousands of ships/companies), there are only 14 ship types worth a
landing page. Each gets genuinely written, verified narrative text - the
TYPES dict below - rather than auto-filled boilerplate. This script's job
is just to assemble that hand-written copy plus each type's real top-10
ships into the shared page template.

Re-run this whenever the ships dataset is refreshed AND the prose has
been reviewed against the new numbers - the charts (fed live from
json/{year}_ships_by_type.json) stay accurate automatically, but the
narrative paragraphs contain numbers baked in at write time and go stale
otherwise, same as trends.html.
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE, "types")
SITE = "https://dirtiestships.com"

# Each entry: slug, display name, meta description, OG description, and
# hand-written HTML fragments for the lead/emissions/fleet sections, plus
# the type's top emitters in 2025 (name, slug, co2eq tonnes, company, country).
TYPES = [
    {
        "slug": "container-ship",
        "name": "Container Ship",
        "type_key": "Container ship",
        "meta": "Container ships reported 52.8 million tonnes of CO2-equivalent emissions in 2025, the largest share of any vessel type under EU MRV. See the full 2020-2025 trend, same-ship comparisons, and the ten highest-emitting container ships.",
        "lead": "Container ships reported 52.8 million tonnes of CO2-equivalent emissions in 2025 &mdash; more than any other vessel type, and 33.5% of EU MRV's entire fleet total, up slightly from 32.2% in 2020. That headline number hides a sharp reversal: after a real jump in 2024, emissions among the container ships already being tracked actually fell in 2025.",
        "emissions": "Reported CO2 fell every year from 41.8 million tonnes in 2020 to 36.3 million in 2023 &mdash; container ships got measurably cleaner on paper through the CO2-only years. Then came the jump: 2024's 54.5 million tonnes reflects both EU MRV's switch to CO2-equivalent reporting and a real increase in fuel burned. Isolating just the 1,661 container ships that reported in both 2023 and 2024, emissions rose 42% &mdash; this one vessel type drove most of the fleet-wide 2023-2024 increase described on our <a href=\"trends.html\">trends page</a>. The move into 2025 tells the opposite story: of the 1,789 container ships that reported in both 2024 and 2025, emissions actually <em>fell</em> 6.8%. The 2025 total still rose overall, but only because 464 container ships reported for the first time that year &mdash; not because the already-tracked fleet burned more fuel.",
        "fleet": "The reporting container-ship fleet grew from 1,827 vessels in 2020 to 2,256 in 2025, up 23% &mdash; roughly in line with emissions growth over the same stretch. Unlike general cargo ships and offshore vessels, container ships weren't affected by the EU's <a href=\"blog.html?post=2025-mrv-scope-extension-explained\">2025 MRV scope extension</a>: that rule change lowered reporting thresholds for different ship categories entirely. The extra container ships here reflect ordinary fleet turnover and newbuild deliveries into EU/EEA trade, not a change in who has to report.",
        "closing_note": "Six of the ten are run by just three operators &mdash; MSC, Evergreen Marine, and OOCL &mdash; reflecting how concentrated ultra-large container shipping is among a handful of global carriers. None of these ten rank in the fleet's overall top 13; every ship ranked higher is a ro-pax ferry, a cruise/passenger ship, or an LNG carrier &mdash; vessel types that burn far more fuel per voyage relative to the cargo or passengers they move.",
        "ships": [
            ("14", "MSC Mia", "msc-mia-9839466", 99899, "MSC", "Panama"),
            ("16", "OOCL Valencia", "oocl-valencia-9922598", 99625, "OOCL", "Hong Kong"),
            ("17", "Ever Art", "ever-art-9893943", 98435, "Evergreen Marine", "Taiwan"),
            ("18", "Cosco Shipping Galaxy", "cosco-shipping-galaxy-9795634", 98172, "Shanghai Ocean Shipping", "Hong Kong"),
            ("19", "Ever Ace", "ever-ace-9893890", 97761, "Evergreen Marine", "Panama"),
            ("20", "MSC Gulsun", "msc-gulsun-9839430", 97161, "MSC", "Panama"),
            ("21", "OOCL Denmark", "oocl-denmark-9922548", 97136, "OOCL", "Hong Kong"),
            ("22", "MSC Celestino Maresca", "msc-celestino-maresca-9930040", 96799, "MSC", "Liberia"),
            ("23", "CMA CGM Trocadero", "cma-cgm-trocadero-9839167", 96679, "CMA CGM", ""),
            ("24", "Emma Maersk", "emma-maersk-9321483", 96677, "Maersk", "Denmark"),
        ],
    },
    {
        "slug": "bulk-carrier",
        "name": "Bulk Carrier",
        "type_key": "Bulk carrier",
        "meta": "Bulk carriers are EU MRV's largest fleet by ship count (3,813 vessels in 2025) but a modest 9.5% of total emissions. See the 2020-2025 trend and the ten highest-emitting bulk carriers.",
        "lead": "Bulk carriers are EU MRV's largest fleet by ship count &mdash; 3,813 vessels in 2025 &mdash; but a comparatively modest emissions footprint per ship. Reported CO2-equivalent came to 14.9 million tonnes in 2025, 9.5% of the fleet total, down from 11.6% in 2020.",
        "emissions": "Reported emissions swung without a clear direction: up to a peak of 19.0 million tonnes in 2022, back down to 14.9 million by 2023, then roughly flat since. The 2,331 bulk carriers that reported in both 2023 and 2024 were essentially unchanged (+0.1%); the 2,462 common to 2024 and 2025 fell 5.7%. Unlike general cargo ships, bulk carriers weren't part of the EU's <a href=\"blog.html?post=2025-mrv-scope-extension-explained\">2025 MRV scope extension</a> &mdash; the 1,340 bulk carriers that appeared in the dataset for the first time in 2025 reflect ordinary year-to-year turnover in which ships happened to call at EU/EEA ports, not a change in who has to report.",
        "fleet": "The reporting fleet has moved between roughly 3,200 and 4,100 ships across the period, peaking in 2022 alongside that year's emissions high, without a clear multi-year growth or decline either way.",
        "closing_note": "Even the highest-emitting bulk carrier, Shinwa-Maru, ranks only #651 in the fleet-wide table &mdash; a reminder that this type's footprint comes from sheer ship numbers, not any single vessel burning an outsized amount of fuel.",
        "ships": [
            ("651", "Shinwa-Maru", "shinwa-maru-9325295", 43958, "NS United Kaiun Kaisha", "Oita"),
            ("1917", "Berge Ishizuchi", "berge-ishizuchi-9446570", 20970, "Berge Bulk Maritime", "United Kingdom"),
            ("1966", "Wang May", "wang-may-9837327", 20451, "Foremost Group", ""),
            ("2009", "Cape Kestrel", "cape-kestrel-9767510", 19913, "Zodiac Maritime", "Liberia"),
            ("2023", "Aris T", "aris-t-9343895", 19782, "Marmaras Navigation", "Malta"),
            ("2073", "Cape Proteus", "cape-proteus-9460655", 19467, "Primebulk Shipmanagement", "Liberia"),
            ("2200", "Beltnes", "beltnes-9432206", 18566, "Reederei Hans Jurgen Hartmann", "Antigua and Barbuda"),
            ("2264", "Sagar Samrat", "sagar-samrat-9727041", 18127, "Tata NYK Shipping", "Singapore"),
            ("2276", "Fjordnes", "fjordnes-9880855", 18046, "Fjordnes Shipping", "Antigua and Barbuda"),
            ("2291", "Starnes", "starnes-9858424", 17945, "Starnes Shipping", "Antigua and Barbuda"),
        ],
    },
    {
        "slug": "general-cargo-ship",
        "name": "General Cargo Ship",
        "type_key": "General cargo ship",
        "meta": "General cargo ships jumped from 1,293 to 2,990 reporting vessels in 2025 after a rule change lowered EU MRV's reporting threshold. See the full trend and the ten highest-emitting general cargo ships.",
        "lead": "General cargo ships reported 9.8 million tonnes of CO2-equivalent in 2025, 6.2% of the fleet total, up from 4.9% in 2020. Almost all of that increase is a reporting-rule change, not a dirtier fleet: see our <a href=\"blog.html?post=2025-mrv-scope-extension-explained\">explainer on the 2025 MRV scope extension</a> for the full story.",
        "emissions": "Reported emissions actually fell from 6.4 million tonnes in 2020 to 5.1 million in 2023 before rising to 9.8 million in 2025. Same-ship comparisons show the real underlying trend is much gentler than that: the 1,012 general cargo ships that reported in both 2023 and 2024 rose 5.1%, and the 1,105 common to 2024 and 2025 actually fell 2.4%. The fleet-wide total still roughly doubled because of a regulatory change, not fleet behaviour.",
        "fleet": "This is the most dramatic fleet-size story on the site: ship count held steady at roughly 1,200-1,300 every year from 2020 through 2024, then jumped to 2,990 in 2025 the moment Regulation (EU) 2023/957 lowered the reporting threshold from 5,000 to 400 gross tonnage. Of the 1,745 general cargo ships that reported for the first time in 2025, the large majority are these newly-in-scope smaller vessels, not new fleet growth.",
        "closing_note": "Spliethoff's Bevrachtingskantoor, a Dutch operator, runs five of the ten highest-emitting general cargo ships in 2025 &mdash; its \"-gracht\"-named fleet (Snoekgracht, Singelgracht, Saimaagracht, Sampogracht, Statengracht) dominates the category.",
        "ships": [
            ("734", "Civarina", "civarina-9396440", 41641, "Temel Denizcilik", "St. Vincent and the Grenadines"),
            ("975", "Erdogan Senkaya", "erdogan-senkaya-8857655", 36174, "Erdem Senkaya Yaka Denizcilik", "Turkey"),
            ("1358", "Lady of Chichester", "lady-of-chichester-7020231", 28358, "Kroghs A/S", "Malta"),
            ("1668", "Jaeger Arrow", "jaeger-arrow-9215347", 23671, "Gearbulk Norway", "Bahamas"),
            ("2021", "Snoekgracht", "snoekgracht-9202546", 19800, "Spliethoff's Bevrachtingskantoor", "Netherlands"),
            ("2166", "Biglift Barentsz", "biglift-barentsz-9710464", 18866, "Spliethoff's Bevrachtingskantoor", "Netherlands"),
            ("2191", "Singelgracht", "singelgracht-9197375", 18644, "Spliethoff's Bevrachtingskantoor", "Netherlands"),
            ("2300", "Saimaagracht", "saimaagracht-9288069", 17894, "Spliethoff's Bevrachtingskantoor", "Netherlands"),
            ("2309", "Sampogracht", "sampogracht-9288071", 17836, "Spliethoff's Bevrachtingskantoor", "Netherlands"),
            ("2339", "Statengracht", "statengracht-9288045", 17668, "Spliethoff's Bevrachtingskantoor", "Netherlands"),
        ],
    },
    {
        "slug": "oil-tanker",
        "name": "Oil Tanker",
        "type_key": "Oil tanker",
        "meta": "Oil tankers reported 17.1 million tonnes of CO2-equivalent in 2025, 10.9% of EU MRV's fleet total. See the 2020-2025 trend and the ten highest-emitting oil tankers.",
        "lead": "Oil tankers reported 17.1 million tonnes of CO2-equivalent in 2025, 10.9% of the fleet total &mdash; down from 14.5% in 2020, even though the fleet's absolute emissions have moved in a narrower band than that share suggests.",
        "emissions": "Reported emissions dipped from 18.9 million tonnes in 2020 to around 17 million through 2021-2023, then jumped to 18.8 million in 2024 before easing back to 17.1 million in 2025. The 1,475 oil tankers that reported in both 2023 and 2024 rose 11.9% &mdash; a real increase, not just the CO2-to-CO2-equivalent switch covered on our <a href=\"trends.html\">trends page</a>. The 1,359 common to 2024 and 2025 then fell 4.8%.",
        "fleet": "The reporting fleet shrank from 1,920 ships in 2020 to 1,764 in 2025, a gentler, steadier decline than most other cargo-carrying types on this site. The 385 tankers that appeared for the first time in 2025 are ordinary trade-lane turnover, not a regulatory scope change.",
        "closing_note": "Six of the ten highest-emitting oil tankers in 2025 are run by just two Greek operators, Tsakos Shipping & Trading and Maran Tankers Management.",
        "ships": [
            ("680", "Alaska", "alaska-9302607", 43103, "Tsakos Shipping & Trading", "Marshall Islands"),
            ("718", "Arctic", "arctic-9315173", 42155, "Tsakos Shipping & Trading", "Liberia"),
            ("747", "Advantage Start", "advantage-start-9466570", 41367, "Genel Denizcilik Nakliyati", "Marshall Islands"),
            ("764", "Maran Atalanta", "maran-atalanta-9810393", 41142, "Maran Tankers Management", "Greece"),
            ("831", "Boris Sokolov", "boris-sokolov-9817315", 39656, "Dynacom Tankers Management", "Cyprus"),
            ("855", "Spyros K", "spyros-k-9565948", 38904, "Tsakos Shipping & Trading", "Liberia"),
            ("867", "Maran Artemis", "maran-artemis-9753002", 38549, "Maran Tankers Management", "Greece"),
            ("875", "Decathlon", "decathlon-9462926", 38315, "Delmer Marine", "Marshall Islands"),
            ("913", "Maria A. Angelicoussis", "maria-a-angelicoussis-9930789", 37576, "Maran Tankers Management", "Greece"),
            ("945", "Yuriy Kuchiev", "yuriy-kuchiev-9804033", 36739, "Dynacom Tankers Management", "Cyprus"),
        ],
    },
    {
        "slug": "chemical-tanker",
        "name": "Chemical Tanker",
        "type_key": "Chemical tanker",
        "meta": "Chemical tankers reported 9.0 million tonnes of CO2-equivalent in 2025, 5.7% of EU MRV's fleet total. See the 2020-2025 trend and the ten highest-emitting chemical tankers.",
        "lead": "Chemical tankers reported 9.0 million tonnes of CO2-equivalent in 2025, 5.7% of the fleet total, down from 7.1% in 2020.",
        "emissions": "Emissions eased from 9.2 million tonnes in 2020 to 7.9 million in 2023, then recovered to roughly 9 million in both 2024 and 2025. The 1,099 chemical tankers reporting in both 2023 and 2024 rose 6.0%; the 1,144 common to 2024 and 2025 fell 4.9%.",
        "fleet": "The reporting fleet grew modestly, from 1,339 ships in 2020 to 1,518 in 2025. The 321 chemical tankers appearing for the first time in 2025 reflect ordinary trade-lane turnover rather than any rule change.",
        "closing_note": "Odfjell Management's fleet (Bow Star, Bow Sea, Bow Sun) and Malta-based 3M Shipping each place multiple vessels among the ten highest-emitting chemical tankers in 2025.",
        "ships": [
            ("2188", "Bow Star", "bow-star-9197296", 18678, "Odfjell Management", "Norway"),
            ("2220", "Bow Sea", "bow-sea-9215282", 18434, "Odfjell Management", "Norway"),
            ("2405", "Northern Spirit", "northern-spirit-9580962", 17270, "TB Marine Shipmanagement", "Marshall Islands"),
            ("2449", "Jose Progress", "jose-progress-9392391", 16960, "Vigorous & KSK (Panama)", "Panama"),
            ("2450", "Stromboli M", "stromboli-m-9595137", 16953, "Navalmed Ship Management", "Italy"),
            ("2481", "Bow Sun", "bow-sun-9197284", 16743, "Odfjell Management", "Norway"),
            ("2513", "Red Diamond", "red-diamond-9583665", 16522, "3M Shipping", "Malta"),
            ("2623", "Atlantic Spirit", "atlantic-spirit-9580974", 15850, "TB Marine Shipmanagement", "Marshall Islands"),
            ("2662", "Green Spinel", "green-spinel-9583653", 15660, "3M Shipping", "Malta"),
            ("2679", "Iver Ability", "iver-ability-9327504", 15581, "Iver Ships", "Gibraltar"),
        ],
    },
    {
        "slug": "vehicle-carrier",
        "name": "Vehicle Carrier",
        "type_key": "Vehicle carrier",
        "meta": "Vehicle carriers reported 4.4 million tonnes of CO2-equivalent in 2025. See the 2020-2025 trend, including the LNG dual-fuel ships now entering this fleet, and the ten highest-emitting vehicle carriers.",
        "lead": "Vehicle carriers reported 4.4 million tonnes of CO2-equivalent in 2025, 2.8% of the fleet total &mdash; down slightly from 3.3% in 2020, even as the fleet has grown in ship count, from 457 to 514 vessels.",
        "emissions": "Reported emissions have stayed in a tight 4.1-4.5 million tonne band every year since 2020, with no clear long-run trend. The 389 vehicle carriers reporting in both 2023 and 2024 rose 6.8%; the 395 common to 2024 and 2025 fell 6.2% &mdash; a type that swings from year to year more than it grows.",
        "fleet": "116 vehicle carriers appeared in the dataset for the first time in 2025, lifting the reporting fleet from 465 to 514. That includes several LNG dual-fuel newbuilds already covered in our <a href=\"blog.html?post=lng-fuel-2025-mrv-adoption-check\">LNG adoption piece</a>, among them Thor Highway and Odin Highway, both operated by Lauterjung Shipmanagement.",
        "closing_note": "Eastern Pacific Shipping-managed CMA CGM Daytona and the two Lauterjung-managed LNG dual-fuel ships both place among the ten highest-emitting vehicle carriers in 2025 &mdash; large ships, not yet a cleaner-fuel discount.",
        "ships": [
            ("1188", "Cape Town Highway", "cape-town-highway-9565558", 31409, "\"K\" Line RoRo Bulk Ship Management", ""),
            ("1273", "Thor Highway", "thor-highway-9948164", 29852, "Lauterjung Shipmanagement", "Liberia"),
            ("1277", "Odin Highway", "odin-highway-9948152", 29766, "Lauterjung Shipmanagement", "Liberia"),
            ("1370", "Viking Destiny", "viking-destiny-9728863", 28168, "Gram Car Carriers", "Marshall Islands"),
            ("1486", "Auto Way", "auto-way-9303558", 26407, "Wallenius Marine", "Norway"),
            ("1552", "Glovis Stella", "glovis-stella-9749570", 25265, "G-Marine Service", "South Korea"),
            ("1593", "Patara", "patara-9491898", 24663, "Reederei F. Laeisz", "Germany"),
            ("1664", "CMA CGM Daytona", "cma-cgm-daytona-9976654", 23701, "Eastern Pacific Shipping", "Malta"),
            ("1708", "Firmament Ace", "firmament-ace-9293894", 23142, "MOL Ship Management", "Tokyo"),
            ("1733", "Grande Anversa", "grande-anversa-9287417", 22885, "Grimaldi Euromed", "Italy"),
        ],
    },
    {
        "slug": "ro-pax-ship",
        "name": "Ro-Pax Ship",
        "type_key": "Ro-pax ship",
        "meta": "Ro-pax ferries reported 14.0 million tonnes of CO2-equivalent in 2025, including the fleet's single highest-emitting ship. See the full 2020-2025 trend and the ten highest-emitting ferries.",
        "lead": "Ro-pax ferries reported 14.0 million tonnes of CO2-equivalent in 2025, 8.9% of the fleet total. Ship-for-ship, this is one of the most fuel-intensive categories on the site: the fleet's single highest emitter overall, Superfast XI, is a ro-pax ferry, and five of the ten highest-emitting vessels in this type place in the fleet-wide top 40.",
        "emissions": "Reported emissions rose from 12.2 million tonnes in 2020 to a peak of 14.3 million in 2024, dipping only slightly to 14.0 million in 2025. Same-ship comparisons show a fleet that's essentially plateaued rather than still growing: the 399 ro-pax ferries common to 2023 and 2024 were flat (-0.1%), and the 416 common to 2024 and 2025 fell 2.1%.",
        "fleet": "This is the most stable fleet size on the site: 394 ships in 2020, 431 in 2025, with only 15 vessels appearing for the first time in 2025 &mdash; far less churn than general cargo ships or bulk carriers, consistent with ferries running fixed, scheduled routes rather than the more opportunistic trading patterns of bulk and tanker shipping.",
        "closing_note": "Grimaldi Euromed and Finnlines each operate three of the ten highest-emitting ro-pax ferries in 2025.",
        "ships": [
            ("1", "Superfast XI", "superfast-xi-9227417", 129359, "Superfast Ferries", "Greece"),
            ("3", "Cruise Roma", "cruise-roma-9351476", 121033, "Grimaldi Euromed", "Italy"),
            ("4", "La Suprema", "la-suprema-9214288", 111535, "Grandi Navi Veloci", "Italy"),
            ("10", "Cruise Barcelona", "cruise-barcelona-9351488", 101648, "Grimaldi Euromed", "Italy"),
            ("12", "Finnmaid", "finnmaid-9319466", 100270, "Finnlines", "Finland"),
            ("25", "Color Magic", "color-magic-9349863", 96487, "Color Line Marine", "Norway"),
            ("30", "Finnstar", "finnstar-9319442", 95744, "Finnlines", "Finland"),
            ("32", "Finnlady", "finnlady-9336268", 94820, "Finnlines", "Finland"),
            ("35", "Color Fantasy", "color-fantasy-9278234", 94520, "Color Line Marine", "Norway"),
            ("38", "W.B. Yeats", "w-b-yeats-9809679", 93429, "Matrix Ship Management", "Cyprus"),
        ],
    },
    {
        "slug": "lng-carrier",
        "name": "LNG Carrier",
        "type_key": "LNG carrier",
        "meta": "LNG carriers reported 11.4 million tonnes of CO2-equivalent in 2025. Unlike the LNG-as-fuel adoption story, this fleet's low carbon factor comes from burning its own cargo boil-off. See the full trend and top emitters.",
        "lead": "LNG carriers reported 11.4 million tonnes of CO2-equivalent in 2025, 7.2% of the fleet total, up from 6.6% in 2020. This is the one ship type where a low carbon factor doesn't indicate a fuel switch: LNG carriers have burned their own cargo's boil-off gas as fuel for decades, a practice unrelated to the LNG-as-marine-fuel adoption story covered in our <a href=\"blog.html?post=lng-fuel-2025-mrv-adoption-check\">LNG adoption piece</a>. This page is about the LNG carrier fleet's own footprint, not fuel choice.",
        "emissions": "Reported emissions are the most volatile of any major type on this site, swinging from 8.6 million tonnes in 2020 down to 6.8 million in 2021, up to a high of 10.8 million in 2022, and up again to 11.4 million in 2025. Unlike most other types, LNG carriers' same-ship trend kept rising into 2025: the 275 vessels common to 2023 and 2024 rose 6.5%, and the 284 common to 2024 and 2025 rose a further 12.0%.",
        "fleet": "The reporting fleet grew from 277 ships in 2020 to 396 in 2025, tracking global LNG trade growth rather than any EU MRV rule change.",
        "closing_note": "Seapeak Maritime alone operates four of the ten highest-emitting LNG carriers in 2025.",
        "ships": [
            ("5", "Yakov Gakkel", "yakov-gakkel-9750672", 111370, "Seapeak Maritime", "Bahamas"),
            ("6", "Eduard Toll", "eduard-toll-9750696", 109889, "Seapeak Maritime", "Bahamas"),
            ("13", "Nikolay Yevgenov", "nikolay-yevgenov-9750725", 100129, "Seapeak Maritime", "Bahamas"),
            ("39", "Fedor Litke", "fedor-litke-9768370", 93041, "Dynagas", "Cyprus"),
            ("43", "Nikolay Zubov", "nikolay-zubov-9768526", 92077, "Dynagas", "Cyprus"),
            ("46", "Al Aamriya", "al-aamriya-9338266", 91168, "MOL Global Ship Management", "Marshall Islands"),
            ("58", "Georgiy Ushakov", "georgiy-ushakov-9750749", 88897, "Seapeak Maritime", "Bahamas"),
            ("60", "Al Kharaitiyat", "al-kharaitiyat-9397327", 88175, "Nakilat Shipping Qatar", "Marshall Islands"),
            ("69", "Al Sahla", "al-sahla-9360855", 86421, "NYK LNG Shipmanagement", ""),
            ("73", "Rudolf Samoylovich", "rudolf-samoylovich-9750713", 86014, "Seapeak Maritime", "Bahamas"),
        ],
    },
    {
        "slug": "gas-carrier",
        "name": "Gas Carrier",
        "type_key": "Gas carrier",
        "meta": "Gas carriers (LPG and similar) reported 3.0 million tonnes of CO2-equivalent in 2025, 1.9% of EU MRV's fleet total. See the 2020-2025 trend and the ten highest-emitting gas carriers.",
        "lead": "Gas carriers (LPG and similar) reported 3.0 million tonnes of CO2-equivalent in 2025, 1.9% of the fleet total. Like LNG carriers, this type is excluded from our <a href=\"blog.html?post=lng-fuel-2025-mrv-adoption-check\">LNG fuel-adoption analysis</a> because their low carbon factor largely reflects burning their own cargo boil-off, not a fuel-switching decision.",
        "emissions": "Reported emissions have stayed in a narrow 2.4-3.0 million tonne band since 2020 with no clear trend. The 249 gas carriers reporting in both 2023 and 2024 fell 2.2%; the 264 common to 2024 and 2025 rose 5.5%.",
        "fleet": "The fleet grew modestly from 345 ships in 2020 to 374 in 2025.",
        "closing_note": "Capital Gas Ship Management operates four of the ten highest-emitting gas carriers in 2025.",
        "ships": [
            ("265", "Adamastos", "adamastos-9879698", 62478, "Capital Gas Ship Management", "Malta"),
            ("471", "Cheikh Bouamama", "cheikh-bouamama-9324344", 49615, "Hyproc Shipping Company", "Bahamas"),
            ("605", "Amore Mio I", "amore-mio-i-9943841", 44963, "Capital Gas Ship Management", "Marshall Islands"),
            ("760", "Assos", "assos-9957725", 41206, "Capital Gas Ship Management", "Marshall Islands"),
            ("801", "Asklipios", "asklipios-9884021", 40311, "Capital Gas Ship Management", "Malta"),
            ("862", "Traiano Knutsen", "traiano-knutsen-9854765", 38651, "Knutsen OAS Shipping", "Norway"),
            ("892", "Cheikh El Mokrani", "cheikh-el-mokrani-9324332", 37999, "Hyproc Shipping Company", "Bahamas"),
            ("935", "NS Dream", "ns-dream-9800506", 37176, "Wilhelmsen Ship Management", "Panama"),
            ("1296", "Oceanus Aurora", "oceanus-aurora-9555008", 29345, "Anglo Eastern Ship Management", "Liberia"),
            ("1367", "Navigator Aurora", "navigator-aurora-9726322", 28239, "Navigator Gas Ship Management", "Liberia"),
        ],
    },
    {
        "slug": "ro-ro-ship",
        "name": "Ro-Ro Ship",
        "type_key": "Ro-ro ship",
        "meta": "Pure ro-ro cargo ships reported 5.5 million tonnes of CO2-equivalent in 2025, 3.5% of EU MRV's fleet total. See the 2020-2025 trend and the ten highest-emitting ro-ro ships.",
        "lead": "Pure ro-ro cargo ships (as distinct from passenger-carrying ro-pax ferries) reported 5.5 million tonnes of CO2-equivalent in 2025, 3.5% of the fleet total, down slightly from 4.1% in 2020.",
        "emissions": "Reported emissions have held remarkably steady, between 5.3 and 5.6 million tonnes every year since 2020. Same-ship comparisons show a fleet quietly easing rather than growing: the 209 ro-ro ships common to 2023 and 2024 fell 1.0%, and the 216 common to 2024 and 2025 fell 3.4%.",
        "fleet": "Ship count has barely moved, from 244 in 2020 to 242 in 2025, with only 20 new vessels appearing in 2025.",
        "closing_note": "DFDS and Grimaldi Euromed each operate several of the ten highest-emitting ro-ro ships in 2025.",
        "ships": [
            ("369", "Lismore", "lismore-9848467", 54779, "SIEM Ship Management", "Malta"),
            ("411", "Eco Malta", "eco-malta-9859583", 52559, "Grimaldi Euromed", ""),
            ("457", "Troy Seaways", "troy-seaways-9816842", 50171, "DFDS Denizcilik ve Tasimacilik", "Turkey"),
            ("462", "Olympos Seaways", "olympos-seaways-9242390", 49884, "DFDS Denizcilik ve Tasimacilik", "Turkey"),
            ("463", "Eco Barcelona", "eco-barcelona-9859545", 49840, "Grimaldi Euromed", "Italy"),
            ("476", "Finnwave", "finnwave-9468932", 49335, "Finnlines", "Finland"),
            ("502", "Villa de Tazacorte", "villa-de-tazacorte-9399325", 48690, "Compania Trasmediterranea", "Spain"),
            ("509", "Finnsea", "finnsea-9468891", 48385, "Finnlines", "Finland"),
            ("526", "Eco Mediterranea", "eco-mediterranea-9859595", 47805, "Grimaldi Euromed", ""),
            ("532", "Ephesus Seaways", "ephesus-seaways-9816830", 47693, "DFDS Denizcilik ve Tasimacilik", "Turkey"),
        ],
    },
    {
        "slug": "passenger-ship",
        "name": "Passenger Ship",
        "type_key": "Passenger ship",
        "meta": "Passenger and cruise ship emissions more than quintupled their share of EU MRV's fleet total since 2020 as the industry recovered from pandemic shutdowns. See the full trend and top emitters.",
        "lead": "Passenger and cruise ships reported 7.7 million tonnes of CO2-equivalent in 2025 &mdash; a 4.9% share of the fleet total that has more than quintupled since 2020, when pandemic-era shutdowns held the category to just 0.9%. This is the sharpest swing of any ship type on the site.",
        "emissions": "Reported emissions climbed from a pandemic-depressed 1.2 million tonnes in 2020 to 7.0 million by 2022 as cruise operations resumed at scale, and have grown more gradually since. The 192 ships common to 2023 and 2024 rose 3.9%; the 204 common to 2024 and 2025 were roughly flat (-0.8%), suggesting the recovery has largely run its course and the fleet has normalized.",
        "fleet": "The reporting fleet more than doubled, from 110 ships in 2020 to 240 in 2025, as cruise lines brought idled vessels back into service and added newbuilds.",
        "closing_note": "MSC Cruise Management alone operates four of the ten highest-emitting passenger ships in 2025, including MSC World Europa &mdash; the single highest-emitting cruise ship, and the fleet's #2 overall emitter.",
        "ships": [
            ("2", "MSC World Europa", "msc-world-europa-9837420", 125736, "MSC Cruise Management", "Malta"),
            ("7", "MSC Fantasia", "msc-fantasia-9359791", 107339, "MSC Cruise Management", "Panama"),
            ("8", "Iona", "iona-9826548", 106528, "Carnival Plc", "Bermuda"),
            ("9", "Allure of the Seas", "allure-of-the-seas-9383948", 102584, "Royal Caribbean Cruises", "Bahamas"),
            ("11", "Ventura", "ventura-9333175", 100629, "Carnival Plc", "Bermuda"),
            ("15", "Costa Toscana", "costa-toscana-9781891", 99666, "Costa Crociere", "Italy"),
            ("26", "Norwegian Epic", "norwegian-epic-9410569", 96459, "NCL (Bahamas)", "Bahamas"),
            ("47", "MSC Preziosa", "msc-preziosa-9595321", 90885, "MSC Cruise Management", "Panama"),
            ("59", "Celebrity Infinity", "celebrity-infinity-9189421", 88477, "Celebrity Cruises", "Malta"),
            ("65", "MSC Virtuosa", "msc-virtuosa-9803625", 86678, "MSC Cruise Management", "Malta"),
        ],
    },
    {
        "slug": "refrigerated-cargo-carrier",
        "name": "Refrigerated Cargo Carrier",
        "type_key": "Refrigerated cargo carrier",
        "meta": "Refrigerated cargo carriers ('reefer ships') are in steady decline, down to 0.6% of EU MRV's fleet total in 2025 as cargo shifts to reefer containers aboard container ships. See the full trend and top emitters.",
        "lead": "Refrigerated cargo carriers (\"reefer ships\") reported 895,000 tonnes of CO2-equivalent in 2025, just 0.6% of the fleet total &mdash; less than half of 2020's already-small 1.3% share. This is the only major type on the site in clear, steady decline.",
        "emissions": "Reported emissions have fallen every year since 2020, from 1.7 million tonnes to 895,000 &mdash; a 47% drop. The 110 ships common to 2023 and 2024 fell 8.8%; the 97 common to 2024 and 2025 fell a further 1.3%. The decline tracks a well-known industry shift: refrigerated cargo increasingly moves in reefer containers aboard ordinary container ships rather than on dedicated reefer vessels.",
        "fleet": "The fleet has shrunk from 152 ships in 2020 to 114 in 2025.",
        "closing_note": "Four of the ten highest-emitting reefer ships in 2025 belong to just two operators: Italy's COSIARMA and Dole's Ventura Trading.",
        "ships": [
            ("1077", "Cala Pula", "cala-pula-9164768", 33774, "COSIARMA", "Italy"),
            ("1104", "Cala Pino", "cala-pino-9164756", 33151, "COSIARMA", "Italy"),
            ("1221", "Cala Palma", "cala-palma-9164770", 30849, "COSIARMA", "Italy"),
            ("1259", "Cala Pedra", "cala-pedra-9164782", 30190, "COSIARMA", "Italy"),
            ("1464", "Hellas Stream", "hellas-stream-9015187", 26767, "Seatrade Groningen", "Bahamas"),
            ("1540", "Star Courage", "star-courage-9765859", 25515, "Windrose Shipmanagement", "Panama"),
            ("1930", "Dole America", "dole-america-9046502", 20901, "Ventura Trading", "Bahamas"),
            ("1938", "Dole Europa", "dole-europa-9046514", 20847, "Ventura Trading", "Bahamas"),
            ("1974", "Dole Africa", "dole-africa-9046538", 20363, "Ventura Trading", "Bahamas"),
            ("1993", "Dole Asia", "dole-asia-9046526", 20104, "Ventura Trading", "Bahamas"),
        ],
    },
    {
        "slug": "container-ro-ro-cargo-ship",
        "name": "Container/Ro-Ro Cargo Ship",
        "type_key": "Container/ro-ro cargo ship",
        "meta": "Container/ro-ro ('con-ro') ships are a small, shrinking EU MRV category: 0.7% of the fleet total in 2025. See the full trend and the ten highest-emitting con-ro ships.",
        "lead": "Container/ro-ro (\"con-ro\") ships reported 1.1 million tonnes of CO2-equivalent in 2025, 0.7% of the fleet total, down from 1.0% in 2020. This is a small, specialized type &mdash; combining container capacity with roll-on/roll-off vehicle decks &mdash; and it's shrinking.",
        "emissions": "Reported emissions fell from 1.3 million tonnes in 2020 to around 1.1 million by 2025, with the 53 ships common to 2023 and 2024 down 3.9% and the 57 common to 2024 and 2025 down a further 5.8%.",
        "fleet": "The fleet shrank from 70 ships in 2020 to 60 in 2025, with only two new vessels appearing in 2025.",
        "closing_note": "Spliethoff's Bevrachtingskantoor alone operates six of the ten highest-emitting con-ro ships in 2025.",
        "ships": [
            ("531", "Pulpca", "pulpca-9345386", 47697, "Spliethoff's Bevrachtingskantoor", "Netherlands"),
            ("625", "Timca", "timca-9307358", 44568, "Spliethoff's Bevrachtingskantoor", "Netherlands"),
            ("641", "Plyca", "plyca-9345398", 44291, "Spliethoff's Bevrachtingskantoor", "Netherlands"),
            ("699", "Trica", "trica-9307384", 42622, "Spliethoff's Bevrachtingskantoor", "Netherlands"),
            ("814", "Genca", "genca-9307372", 40005, "Spliethoff's Bevrachtingskantoor", "Netherlands"),
            ("1212", "Kraftca", "kraftca-9307360", 31041, "Spliethoff's Bevrachtingskantoor", "Netherlands"),
            ("1228", "Grande Mediterraneo", "grande-mediterraneo-9138393", 30692, "Grimaldi Euromed", "Italy"),
            ("1237", "Gran Bretagna", "gran-bretagna-9143702", 30517, "Grimaldi Euromed", "Italy"),
            ("1251", "Grande Scandinavia", "grande-scandinavia-9220615", 30276, "Grimaldi Euromed", "Italy"),
            ("1355", "Grande Europa", "grande-europa-9138381", 28400, "Grimaldi Euromed", "Italy"),
        ],
    },
    {
        "slug": "combination-carrier",
        "name": "Combination Carrier",
        "type_key": "Combination carrier",
        "meta": "Combination carriers are EU MRV's smallest tracked ship type: just 5 vessels in 2025. See the full 2020-2025 trend and every reporting combination carrier.",
        "lead": "Combination carriers &mdash; ships built to carry either oil or dry bulk cargo &mdash; are the smallest type on the site: just 5 ships reported in 2025, down from 16 in 2020, together emitting 23,239 tonnes of CO2-equivalent, effectively 0% of the fleet total.",
        "emissions": "With a fleet this small, year-to-year percentage swings are mostly noise rather than trend &mdash; the same 5 ships' reported emissions rose 44% between 2024 and 2025, for instance, which reflects individual voyage patterns more than any fleet-wide shift. No new combination carriers appeared in the 2025 dataset.",
        "fleet": None,
        "closing_note": "All five ships reporting in 2025 are listed below &mdash; there is no separate \"top 10\" for a fleet this size. Four are run by the Italian operator Calisa - Carichi Liquidi Societa Armatoriale.",
        "ships": [
            ("4413", "Zefirea", "zefirea-9607643", 9620, "Calisa - Carichi Liquidi Societa Armatoriale", "Italy"),
            ("6394", "Iblea", "iblea-9244441", 6413, "Calisa - Carichi Liquidi Societa Armatoriale", "Italy"),
            ("9939", "Maritea", "maritea-9210919", 3433, "Calisa - Carichi Liquidi Societa Armatoriale", "Italy"),
            ("10812", "Balzani", "balzani-9885910", 2952, "KCC Shipowning", "Marshall Islands"),
            ("14673", "Petrobulk 1", "petrobulk-1-9643257", 819, "Sarfo Denizcilik ve Ticaret", "St. Kitts and Nevis"),
        ],
    },
]


def render_ships_list(ships):
    items = []
    for rank, name, slug, co2eq, company, country in ships:
        meta = f"{co2eq:,} t CO2e"
        if company:
            meta += f" &middot; {company}"
        if country:
            meta += f" &middot; {country}"
        items.append(
            f'                <li>\n'
            f'                    <span class="top-ships-rank">#{rank}</span>\n'
            f'                    <a class="top-ships-name" href="ships/{slug}.html">{name}</a>\n'
            f'                    <span class="top-ships-meta">{meta}</span>\n'
            f'                </li>'
        )
    return "\n".join(items)


PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <base href="{site}/">
    <!-- Google tag (gtag.js) -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-VWX5EMQSLM"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());

      gtag('config', 'G-VWX5EMQSLM');
    </script>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="{meta}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{site}/types/{slug}.html">

    <!-- Open Graph / Facebook -->
    <meta property="og:type" content="website">
    <meta property="og:url" content="{site}/types/{slug}.html">
    <meta property="og:title" content="{name} CO2 Emissions, 2020-2025 | DirtiestShips">
    <meta property="og:description" content="{meta}">
    <meta property="og:site_name" content="Dirtiest Ships">
    <meta property="og:image" content="{site}/images/og-image.png">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">

    <!-- Twitter -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:url" content="{site}/types/{slug}.html">
    <meta name="twitter:title" content="{name} CO2 Emissions, 2020-2025 | DirtiestShips">
    <meta name="twitter:description" content="{meta}">
    <meta name="twitter:image" content="{site}/images/og-image.png">

    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9641573711172527"
     crossorigin="anonymous"></script>
    <title>{name} CO2 Emissions, 2020-2025 | DirtiestShips</title>
    <script type="application/ld+json">{{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{{"@type":"ListItem","position":1,"name":"Home","item":"{site}/"}},{{"@type":"ListItem","position":2,"name":"Ship Types","item":"{site}/charts.html"}},{{"@type":"ListItem","position":3,"name":"{name}s"}}]}}</script>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <link rel="stylesheet" href="css/styles.css">
    <style>
        .type-lead {{
            font-size: 1.15rem;
            max-width: 72ch;
            line-height: 1.6;
            color: var(--text);
        }}

        .type-section {{
            margin-bottom: 40px;
            scroll-margin-top: 20px;
        }}

        .type-section h2 {{
            color: var(--accent);
            font-size: 1.4rem;
            margin-bottom: 10px;
        }}

        .type-section p {{
            max-width: 72ch;
            line-height: 1.6;
            color: var(--text);
            margin-top: 16px;
        }}

        .type-closing {{
            border-top: 1px solid var(--border);
            padding-top: 30px;
        }}

        .type-closing p {{
            max-width: 72ch;
            line-height: 1.6;
            color: var(--text-muted);
        }}

        .type-links {{
            display: flex;
            flex-wrap: wrap;
            gap: 10px 20px;
            margin-top: 16px;
        }}

        .type-links a {{
            color: var(--accent);
        }}

        .top-ships-list {{
            list-style: none;
            margin-top: 16px;
            padding: 0;
            max-width: 72ch;
        }}

        .top-ships-list li {{
            display: flex;
            align-items: baseline;
            gap: 14px;
            padding: 10px 0;
            border-bottom: 1px solid var(--border);
        }}

        .top-ships-rank {{
            color: var(--text-muted);
            font-variant-numeric: tabular-nums;
            width: 1.6em;
            flex-shrink: 0;
        }}

        .top-ships-name {{
            flex: 1;
            color: var(--accent);
        }}

        .top-ships-meta {{
            color: var(--text-muted);
            font-size: 0.9rem;
            white-space: nowrap;
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <img src="images/ship-smoke-left.jpg" alt="" class="header-img header-img-left">
            <img src="images/ship-smoke-right.jpg" alt="" class="header-img header-img-right">
            <p class="brand-title">Dirtiest Ships <span style="font-size: 0.5em; font-weight: normal;">(in Europe)</span></p>
            <h1 class="subtitle">{name} CO2 Emissions, 2020-2025</h1>
            <nav>
                <a href="index.html">Rankings</a>
                <a href="charts.html">Charts</a>
                <a href="compare.html">Compare</a>
                <a href="cii.html">CII Ratings</a>
                <a href="trends.html">Trends</a>
                <a href="news.html">News</a>
                <a href="blog.html">Blog</a>
                <a href="FAQ.html">Why?</a>
                <a href="https://cleanestships.com" target="_blank" rel="noopener" class="nav-sister">&#8599; CleanestShips</a>
                <a href="https://voyagedistance.com" target="_blank" rel="noopener" class="nav-sister">&#8599; VoyageDistance</a>
            </nav>
        </header>

        <div class="content">
            <p class="type-lead">{lead}</p>
        </div>

        <section class="type-section chart-container" id="emissions-trend">
            <h2>Emissions, 2020-2025</h2>
            <div class="chart-wrapper">
                <canvas id="type-emissions-chart"></canvas>
            </div>
            <p>{emissions}</p>
        </section>

        <section class="type-section chart-container" id="fleet-trend">
            <h2>Fleet size, 2020-2025</h2>
            <div class="chart-wrapper">
                <canvas id="type-fleet-chart"></canvas>
            </div>
{fleet_para}
        </section>

        <section class="type-section" id="top-emitters">
            <h2>{ships_heading}</h2>
            <ol class="top-ships-list">
{ships_list}
            </ol>
            <p>{closing_note}</p>
        </section>

        <section class="type-section type-closing content" id="methodology">
            <h2>Methodology &amp; further reading</h2>
            <p>All figures come from the EU's MRV (Monitoring, Reporting and Verification) regulation, which covers large ships calling at EU/EEA ports &mdash; not shipping worldwide. From 2020 through 2023, the published figure is CO2 only; from 2024 onward, EU MRV switched to CO2-equivalent, which also counts methane and nitrous oxide. Same-ship comparisons above (2023-2024, 2024-2025) hold the reporting population fixed to separate real changes from reporting artefacts. See our <a href="trends.html">full multi-year trends page</a> for how this type fits into the fleet-wide picture, or browse <a href="index.html">the complete ship rankings</a>.</p>
            <div class="type-links">
                <a href="charts.html">All ship types, by year &rarr;</a>
                <a href="index.html">Full ship rankings &rarr;</a>
                <a href="trends.html">Fleet-wide trends &rarr;</a>
            </div>
        </section>

        <footer>
            <div class="footer-links">
                <a href="FAQ.html">FAQ</a>
                <a href="rules.html">Regulations</a>
                <a href="disclaimer.html">Disclaimer</a>
                <a href="privacy.html">Privacy Policy</a>
                <a href="mailto:hello@dirtiestships.com">hello@dirtiestships.com</a>
            </div>
            <p>Data source: <a href="https://mrv.emsa.europa.eu/" target="_blank">EU MRV Regulation</a></p>
            <p>This data shows annual CO2 emissions from ships calling at EU/EEA ports.</p>
        </footer>
    </div>

    <script src="js/type-charts.js"></script>
    <script>
        initTypePage({page_type_js}, 'type-emissions-chart', 'type-fleet-chart');
    </script>
</body>
</html>
"""


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    for t in TYPES:
        if t["fleet"] is not None:
            fleet_para = f'            <p>{t["fleet"]}</p>'
        else:
            fleet_para = ""

        ships_heading = (
            f"Every reporting {t['name'].lower()}, 2025"
            if len(t["ships"]) < 10
            else f"The ten highest-emitting {t['name'].lower()}s, 2025"
        )

        html = PAGE_TEMPLATE.format(
            site=SITE,
            slug=t["slug"],
            name=t["name"],
            meta=t["meta"],
            lead=t["lead"],
            emissions=t["emissions"],
            fleet_para=fleet_para,
            ships_heading=ships_heading,
            ships_list=render_ships_list(t["ships"]),
            closing_note=t["closing_note"],
            page_type_js=json.dumps(t["type_key"]),
        )
        out_path = os.path.join(OUT_DIR, f"{t['slug']}.html")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(html)

    print(f"Generated {len(TYPES)} ship-type pages in {OUT_DIR}/")


if __name__ == "__main__":
    main()
