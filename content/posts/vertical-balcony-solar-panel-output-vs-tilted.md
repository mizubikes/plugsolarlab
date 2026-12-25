---
title: "Vertical Balcony Solar Panel Output vs Tilted"
date: 2026-12-25
description: "Vertical balcony solar panel output runs about 58-68% of a tilted panel in US models. See kWh by city, the dollar gap and when a tilt bracket pays off."
slug: vertical-balcony-solar-panel-output-vs-tilted
categories: ["balcony-solar"]
tags: ["solar tilt angle", "railing mount", "PVWatts", "solar output"]
cover:
  image: "/images/vertical-balcony-solar-panel-output-vs-tilted-cover.webp"
  alt: "Solar panel mounted vertically on an apartment balcony railing"
  caption: "Photo: RoyBuri / Pixabay"
  relative: false
draft: false
---

*PlugSolarLab may earn a commission from links in this post.*

Vertical balcony solar panel output is roughly 60% to 70% of what the same panel makes when tilted toward a south sun. Published modeling for US cities puts the gap between about a third and a half of annual kWh, and the exact figure depends mostly on latitude. As of December 2026, that gap is the biggest single variable in whether a railing-mounted kit pays for itself.

This post walks through the numbers, explains the geometry behind them, and shows what the difference is worth in dollars at two electric rates.

## What is the vertical balcony solar panel output compared to tilted?

The cleanest recent US comparison comes from Solar.com's 2026 guide, which models an 800 W kit facing south in six cities. In Los Angeles the kit makes 794 kWh hanging on a railing versus 1,366 kWh tilted toward the sun; in Denver it is 889 versus 1,316 kWh. The other cities in the same table fall between those two.

| City (800 W, south-facing) | Railing (vertical) | Tilted | Vertical as share of tilted |
|---|---|---|---|
| Los Angeles | 794 kWh | 1,366 kWh | 58% |
| New York City | 669 kWh | 1,054 kWh | 63% |
| Newark, NJ | 711 kWh | 1,072 kWh | 66% |
| Baltimore | 745 kWh | 1,139 kWh | 65% |
| Denver | 889 kWh | 1,316 kWh | 68% |
| Salt Lake City | 800 kWh | 1,219 kWh | 66% |

*Annual kWh from [Solar.com's plug-in guide](https://www.solar.com/learn/guide-to-balcony-plug-in-solar/); the share column is simple division.*

A single 400 W panel scales linearly. Solar.com puts a 400 W panel in Los Angeles at about 400 kWh on a railing or about 680 kWh tilted. Treat all of these as modeled, unshaded best cases, not measurements from any particular balcony.

## Why does a vertical panel lose so much output?

It comes down to sun angle. A vertical panel faces the winter midday sun nearly head-on but meets the summer sun very obliquely. Summer is when the most energy arrives, so the panel gives up its biggest opportunity.

Latitude changes the penalty. A set of PVWatts v8 runs for 1 kW of south-facing panels with the default 14% losses shows the pattern: Miami makes 790 kWh/yr vertical against 1,554 kWh at 20°, while Denver makes 1,105 kWh vertical against 1,643 kWh at 35°. That is 49% less in Miami and about 33% less in Denver. The same write-up summarizes the range as 33% to 49% less over the year for vertical. The sun climbs higher in the south, so a wall catches less of it. Those runs come from a third-party site using NLR's calculator, so they are a cross-check on the table above rather than an independent dataset.

Both sets of numbers use [PVWatts](https://pvwatts.nlr.gov/docs/help_about.php), now hosted by the National Laboratory of the Rockies (formerly NREL). Its default system loss is 14%, and the tool's stated uncertainty is about plus or minus 10% for most configurations. Anything in this post could be off by that much for a real balcony.

## Does a vertical panel make more power in winter?

Yes, relatively. Vertical panels favor winter, because the low sun hits them more squarely. The annual total is lower, but the monthly curve is flatter than a tilted panel's big summer peak.

That matters if a household's electric use is heavier in cold months, such as electric resistance heating or long evenings indoors. It matters less for an apartment with summer air conditioning, where a tilted panel's June and July output lines up better with the load. Vertical mounting also has a small practical upside: snow accumulation at 90° is minimal and shedding is the best of any angle.

## How much does orientation add on top of the vertical penalty?

A railing fixes the tilt at 90°, so the compass direction becomes the next lever, and vertical panels are touchy about it. A Southern California estimate from NRG Clean Power applies a factor of 0.60 for a south-facing railing and 0.55 for east or west, relative to a tilted south-facing array.

A European PVGIS-based sensitivity matrix shows a harsher split: a vertical panel facing due south yields 71% of the optimum, but one facing due east or west yields 49%. Those are European sites, so use them for direction rather than as US kWh. For north-facing walls, a Central European factor table puts vertical north-facing at 0.20 to 0.40 of an optimal installation. That is the category where the answer is usually to skip the kit.

A tilted panel is more forgiving. The same source notes that a 10° deviation from optimal tilt typically costs only 1% to 2% of annual energy. Moving from 90° to something like 30° is a far bigger jump than any fine-tuning near the optimum.

## What is the vertical-versus-tilted gap worth in dollars?

Savings equal the kWh you actually use times your electric rate, and most plug-in laws don't pay for what leaks onto the grid. So the dollar gap depends on both output and price. The EIA's September 2026 state averages, as compiled from Table 5.6.A, were 30.86¢/kWh in California and 17.88¢/kWh in Colorado. The U.S. residential average that month was 18.17¢/kWh.

Using the Solar.com kWh figures for an 800 W kit and assuming every kWh is used at home:

| Location | Rate | Vertical | Tilted | Annual gap |
|---|---|---|---|---|
| Los Angeles (California rate) | 30.86¢ | 794 kWh = $245 | 1,366 kWh = $422 | about $177 |
| Denver (Colorado rate) | 17.88¢ | 889 kWh = $159 | 1,316 kWh = $235 | about $76 |

This estimate uses statewide average rates, not a specific utility tariff, so a time-of-use plan could shift it. It also assumes full self-consumption. If 20% of a kit's output exports unpaid, the vertical-kit numbers drop by that fraction.

The practical read: in a high-rate state, tilting is worth real money. In a moderate-rate state like Colorado, the extra is around $75 a year. A tilt bracket that costs under about $150 would earn its price back in two years on that math, while one that costs several hundred dollars would not. Adjustable stands are easy to find, such as an [adjustable solar panel tilt mount](https://www.amazon.com/s?k=adjustable+solar+panel+tilt+mount+bracket&tag=mizubikes-web-20), but check the rated wind loading before hanging anything over a balcony edge.

## Is a vertical balcony kit still worth buying?

Often yes, if the wall faces south or close to it, has no shade, and sits in a state where rates are high and the law is clear. A vertical 800 W kit still covers a meaningful slice of an apartment's use. Solar.com figures an apartment uses about 6,100 kWh a year, and an 800 W kit covers about 11% to 15% of that on a railing.

It gets harder to justify in a few cases:

- East- or west-facing railings in low-rate states, where output may be near half of a tilted panel's.
- North-facing walls, or railings shaded by the floor above for much of the day.
- States without a plug-in law, where the legal risk outweighs a $100 annual saving.

If a railing is the only option, the better move is usually to size the kit to what the household will consume and avoid paying for output that exports for free. Run the specifics through the [payback calculator](/plug-in-solar-calculator/), and compare your state's status in the [state law tracker](/plug-in-solar-laws-by-state/). For a wider look at dollar figures, see [how much a plug-in solar panel can save](/posts/how-much-can-a-plug-in-solar-panel-save/). Renters weighing a bracket that hangs off the balcony should read [the landlord and HOA rules](/posts/plug-in-solar-renters-hoa-rules-by-state/) first.

## How can you estimate your own vertical output?

Start with the PVWatts calculator. Enter the panel wattage in kW, set tilt to 90, and set azimuth to the direction your wall faces (180 is due south). Then run a second case at the tilt you could realistically achieve. Keep the 14% default losses unless you have a reason to change them, and add a shading percentage if a building or tree blocks the sun for part of the day.

The ratio of the two results is what matters for decisions. One caution on the tool itself: an update fixed overprediction for very high tilts facing east or west, so use the current version rather than old screenshots or cached results.

## Sources

- [Solar.com: Plug-In Solar Panels 2026 Balcony Guide](https://www.solar.com/learn/guide-to-balcony-plug-in-solar/)
- [NLR PVWatts: About and version history](https://pvwatts.nlr.gov/docs/help_about.php)
- [EIA Electric Power Monthly, Table 5.6.A](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a)
- [EnergyFactBook: EIA Table 5.6.A, September 2026](https://energyfactbook.com/electric-power-monthly/)
- [Krato Power: PVWatts v8 tilt runs by US city](https://kratopower.com/blogs/news/best-angle-for-solar-panels)
- [NRG Clean Power: Plug-in solar in California](https://nrgcleanpower.com/learning-center/californias-balcony-solar-bill)
- [SurgePV: Solar angles, PVGIS tilt and azimuth matrix](https://www.surgepv.com/blog/solar-angles-azimuth-tilt-zenith-guide)
