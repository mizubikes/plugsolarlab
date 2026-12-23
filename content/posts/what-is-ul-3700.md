---
title: "What Is UL 3700? The Plug-In Solar Certification, Explained"
date: 2026-12-09
lastmod: 2026-12-23
description: "UL 3700 is the safety standard most plug-in solar laws point to. What it tests, compliant vs. certified, and which kits actually carry it as of December 2026."
slug: what-is-ul-3700
categories: ["guides"]
tags: ["ul-3700", "certification", "microinverter", "plug-in-solar-law"]
cover:
  image: "/images/what-is-ul-3700-cover.webp"
  alt: "UL 3700 explained: standard published December 2025, testing opened January 2026, one certified complete kit so far"
  relative: false
draft: false
---

*PlugSolarLab may earn a commission from links in this post.*

UL 3700 is the U.S. safety standard written specifically for plug-in (balcony) solar. Its full name is the *Outline of Investigation for Interactive Plug-In PV (PIPV) Equipment and Systems*, and [ANSI's store lists its publication date as December 11, 2025](https://webstore.ansi.org/standards/ul/ul3700ed2025). Nearly every state law that legalizes plug-in solar requires UL 3700 or an "equivalent" standard, so it decides which kits can legally plug into an outlet.

The short version for buyers: very little hardware carries it yet, and the wording in product listings matters. "Compliant," "certified microinverter" and "certified system" are three different claims.

## Why plug-in solar needed its own standard

Rooftop solar inverters are already tested to UL 1741 and IEEE 1547. Those standards assume an electrician wires the inverter into a dedicated breaker. A plug-in kit skips that step and backfeeds power through an ordinary branch circuit that also feeds your toaster and TV.

UL Solutions explained the gap to Vermont legislators in March 2026 ([oral statement](https://legislature.vermont.gov/Documents/2026/Workgroups/House%20Energy%20and%20Digital/Bills/S.202/Witness%20Testimony/S.202~Megan%20Housewright~UL%20Solutions%20Oral%20Statement~3-19-2026.pdf)). It identified three hazards that the older standards don't cover:

- **Hidden overload.** Solar current enters the circuit downstream of the breaker. The breaker only sees what comes from the panel, so the wire between the outlet and your appliances can carry solar plus grid current without tripping anything.
- **GFCI confusion.** Ground-fault outlets are built for current flowing one way. Current flowing backward from an inverter can slow a GFCI down or stop it from tripping.
- **Live prongs.** If an unplugged inverter keeps its plug energized, the person holding it can get shocked. UL said UL 1741 doesn't address that consumer-exposure risk.

## What UL 3700 requires

UL's [follow-up testimony in April 2026](https://legislature.vermont.gov/Documents/2026/Workgroups/House%20Energy%20and%20Digital/Bills/S.202/Witness%20Testimony/S.202~Meghan%20Housewright~UL%20Solutions%20Follow%20Up%20Testimony~4-14-2026.pdf) described the main requirements:

| Area | What UL 3700 asks for |
|---|---|
| Circuit protection | Either the system limits combined grid-plus-solar current itself, or a power-control scheme prevents branch-circuit overload. Products meant for a dedicated circuit follow separate installation rules. |
| GFCI | Class A GFCI protection (UL 943) that still works when current flows in both directions. |
| Grid behavior | Inverters must behave consistently with IEEE 1547 / 1547.1 on voltage, frequency and shutting off during outages. UL 1741 is still a reference for the inverter. |
| Plug and receptacle | The standard describes a non-standard plug and receptacle as one way to keep a system off circuits that lack proper protection. It allows different pathways to manage the hazards. |
| Mounting | Mounting hardware must meet UL 2703, ship with the product, and be tested for wind, snow, seismic and gravity loads. |
| Touch safety | Touch-safety requirements on both the AC and DC sides, for every component. |

The mounting rule is easy to overlook. A panel hanging off a fourth-floor railing is a falling-object risk, and UL 3700 treats the bracket as part of the product, not an accessory.

## Compliant, certified microinverter, certified system

Three phrases show up in listings, and they don't mean the same thing.

**"UL 3700 compliant."** The manufacturer says the design meets the standard. That is a self-claim until a lab lists it. When Hoymiles launched the HiFlow Pro in July 2026, [its release](https://www.hoymiles.com/us/product-release/hoymiles-introduces-hiflow-pro-the-first-ul-3700-compliant-plug-in-microinverter-in-the-us-to-boost-diy-solar.html) called it the first UL 3700-*compliant* plug-in microinverter, and commenters on [pv magazine's coverage](https://pv-magazine-usa.com/2026/07/15/hoymiles-introduces-first-ul-3700-compliant-plug-in-microinverter-to-u-s-market/) pointed out the difference.

**Certified microinverter.** A testing lab (UL Solutions, CSA, Intertek and others can test to UL standards) has listed the inverter. That covers the box that converts DC to AC, not the panels, cables or bracket.

**Certified system.** The whole kit (panels, inverter, cables and mounting) is listed together. This is what the stricter state laws want. pv magazine reported in August 2026 that [Maine, New York and Vermont require the inverter, panels, cables and mounting hardware to all meet UL 3700](https://www.pv-magazine.com/2026/08/19/ensuring-safety-of-plug-in-solar/) or a comparable standard. Maine's [final rules](https://www.maine.gov/mpuc/regulated-utilities/electricity/plug-in-solar) are looser than that and also accept a kit set up to the state's electrical code. California's [SB 868](/posts/is-balcony-solar-legal-in-california/) also requires certification of the complete system.

## Which products carry UL 3700 (December 2026)

| Product | Type | Claim | Source | Price seen |
|---|---|---|---|---|
| Hoymiles HiFlow Pro System | Complete system: panel, microinverter, cord, GFCI and circuit control | CSA Group, announced Dec. 16, 2026 | [Hoymiles release](https://technode.global/prnasia/hoymiles-achieves-first-ul-3700-system-level-certification-for-plug-in-solar-in-the-us/) | Not on sale yet |
| Mango Power S PIPV 1200W Kit | Kit with four 300 W panels + four microinverters | Announced as certified Sept. 18, 2026, but a [Dec. 19 directory check](https://stationarena.com/news/plug-in-solar-kits-ul-3700) found only the microinverters listed at Intertek | [Mango Power](https://now.solar/2026/09/18/mango-power-s-plug-in-solar-system-receives-ul-3700-certification-solarbytes/) | [$2,399](https://www.mangopower.com/products/mango-power-s-pipv-1200w-kit) |
| APsystems EZ1 (EZ1-LV) | Microinverter, 900 VA, two panels | "CSA Certified to UL 3700," announced July 15, 2026 | [APsystems](https://usa.apsystems.com/ez1-consumers/) | [$325, inverter only](https://usa.apsystems.com/product/ez1-microinverter/) |
| Hoymiles HiFlow Pro | Microinverter, 360 W | Launched as "UL 3700-compliant" in July 2026, since listed by CSA | [Hoymiles](https://www.hoymiles.com/us/product-release/hoymiles-introduces-hiflow-pro-the-first-ul-3700-compliant-plug-in-microinverter-in-the-us-to-boost-diy-solar.html) | [$499 (180 W kit), $700 (360 W kit)](https://insideevs.com/news/802258/plug-in-balcony-solar-microinverter-ul-certified/) |

What isn't on the list matters too. EcoFlow's STREAM line, the most widely sold plug-in system in the U.S., is listed to UL 1741 and IEEE 1547, with UL 3700 reported as in progress by [sites tracking certifications](https://plugshine.com/guides/best-plug-in-solar-kits) as of October 2026. Anker SOLIX, Jackery and Bluetti batteries are home batteries, not plug-in PV systems, and fall under other standards (UL 9540 or UL 2743, depending on design).

Prices above are what each seller listed when checked on December 9, 2026. Certification status was rechecked on December 23, 2026. Live prices for EcoFlow, Bluetti and Jackery are on the [price tracker](/prices/).

## How to check a kit before buying

1. **Find the listing mark on the product, not just the ad.** A listed product carries a lab mark (UL, CSA, ETL/Intertek) with a file number. The lab's public directory should show the same file number under UL 3700.
2. **Check what is listed.** If only the microinverter is certified, the panels and mount from a different kit may not satisfy a state that requires system certification.
3. **Match the wattage to your state.** Most laws cap output at 1,200 W per home. Colorado's cap is 1,920 W. The [state law tracker](/plug-in-solar-laws-by-state/) has each state's limit.
4. **Read the circuit instructions.** Some certified products require a dedicated circuit or a GFCI outlet. Hoymiles, for example, says larger HiFlow Pro systems need a GFCI outlet ([Notebookcheck](https://www.notebookcheck.net/Hoymiles-launches-HiFlow-Pro-plug-in-micro-inverter-for-low-cost-home-solar-installations.1372502.0.html)).

## What a certified kit could save

Certification doesn't change the energy math. Scaling PlugSolarLab's PVWatts run for an 800 W south-facing kit at a 30° tilt in Orange County, CA (1,343 kWh a year) down to 360 W gives roughly 600 kWh a year, and a vertical railing mount produces noticeably less. Hoymiles quotes up to 721 kWh a year for one HiFlow Pro ([Electrek](https://electrek.co/2026/07/20/us-first-ul-3700-balcony-solar-microinverter-hoymiles/)), which assumes better conditions than most balconies get. Run your own ZIP code, mounting angle and rate in the [plug-in solar calculator](/plug-in-solar-calculator/?watts=360&tilt=60&price=700) before buying.

## Bottom line

UL 3700 is the line between "legal to plug in" and "technically a code violation" in most states with a plug-in solar law. As of December 2026, the certified shelf is short: one complete system (Hoymiles HiFlow Pro System, not on sale yet), plus certified microinverters from Hoymiles, APsystems, Mango Power and EcoFlow. The [kit finder](/plug-in-solar-kit-finder/) shows how each one lines up with your state. More certifications are expected in 2027 as labs work through the backlog. This page will be updated as listings change.
