// Plug-in solar production estimate for a US ZIP code.
// ZIP -> lat/lon via zippopotam.us, then NLR (formerly NREL) PVWatts v8.
// Set NLR_API_KEY in Netlify env vars (free key: https://developer.nlr.gov/signup/).

const PVWATTS = "https://developer.nlr.gov/api/pvwatts/v8.json";

const json = (status, body, cache = "no-store") =>
  new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json", "cache-control": cache },
  });

export default async (req) => {
  const url = new URL(req.url);
  const zip = (url.searchParams.get("zip") || "").trim();
  const watts = Number(url.searchParams.get("watts") || 800);
  const tilt = Number(url.searchParams.get("tilt") || 30);
  const azimuth = Number(url.searchParams.get("azimuth") || 180);

  if (!/^\d{5}$/.test(zip)) return json(400, { error: "Enter a 5-digit US ZIP code." });
  if (!(watts >= 100 && watts <= 2400)) return json(400, { error: "Panel watts must be 100 to 2,400." });
  if (!(tilt >= 0 && tilt <= 90)) return json(400, { error: "Tilt must be 0 to 90 degrees." });
  if (!(azimuth >= 0 && azimuth < 360)) return json(400, { error: "Azimuth must be 0 to 359 degrees." });

  let place;
  try {
    const z = await fetch(`https://api.zippopotam.us/us/${zip}`);
    if (!z.ok) return json(404, { error: "ZIP code not found." });
    const zd = await z.json();
    const p = zd.places && zd.places[0];
    place = {
      lat: Number(p.latitude),
      lon: Number(p.longitude),
      city: p["place name"],
      state: p["state abbreviation"],
    };
  } catch (e) {
    return json(502, { error: "Couldn't look up that ZIP code. Try again in a minute." });
  }

  const params = new URLSearchParams({
    api_key: process.env.NLR_API_KEY || "DEMO_KEY",
    system_capacity: String(watts / 1000),
    module_type: "0",
    losses: "14",
    array_type: "0",
    tilt: String(tilt),
    azimuth: String(azimuth),
    lat: String(place.lat),
    lon: String(place.lon),
    dc_ac_ratio: "1.0",
    inv_eff: "96",
  });

  try {
    const r = await fetch(`${PVWATTS}?${params}`);
    const d = await r.json();
    if (!r.ok || (d.errors && d.errors.length)) {
      return json(502, { error: "Solar model is busy. Try again in a minute.", detail: d.errors || r.status });
    }
    return json(
      200,
      {
        zip,
        ...place,
        watts,
        tilt,
        azimuth,
        ac_annual: d.outputs.ac_annual,
        ac_monthly: d.outputs.ac_monthly,
        model: "NLR PVWatts v8",
      },
      "public, max-age=86400"
    );
  } catch (e) {
    return json(502, { error: "Solar model is busy. Try again in a minute." });
  }
};

export const config = { path: "/api/pvwatts" };
