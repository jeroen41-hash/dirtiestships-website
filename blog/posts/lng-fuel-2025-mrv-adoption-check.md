After running the same carbon-factor method on methanol, we pointed it at LNG — shipping's much older, much more established alternative fuel. The headline number looked dramatic: 288 ships with a carbon factor low enough to indicate LNG use in 2020, climbing to 608 by 2025. But that number hides a mix-up worth untangling.

## The naive number is misleading

Most of those ships are LNG carriers and gas carriers — vessels that transport LNG or LPG as cargo and have burned their own boil-off gas as fuel for decades, long before "alternative fuels" was a marketing term. In 2025, 359 of the 608 LNG-band ships are LNG or gas carriers. Their low carbon factor isn't a fuel-switching decision; it's what these ships have always done. Counting them in an "LNG adoption" story is like counting oil tankers as adopting "fuel oil."

## The real story: everyone else

Strip out LNG and gas carriers, and a different, more useful number appears: ships of every *other* type running on LNG. In 2020 there were 50 of them. By 2022 that had barely moved — 50 again. Then it breaks: 104 in 2023, 165 in 2024, 249 in 2025 — a fivefold increase in three years, after two years of basically nothing. Their combined emissions went from under 1 million tonnes of CO2-equivalent in 2020 (0.73% of the entire reporting fleet) to just over 6 million tonnes in 2025 (3.82% of the fleet). That's a real, measurable shift in where fuel-switching is actually happening — and it dwarfs [methanol's 0.12% share](/blog/posts/methanol-fuel-2025-mrv-reality-check), the other fuel we checked this way.

## Two ship types doing the heavy lifting

Almost all of that growth is concentrated in two types. Container ships went from 10 LNG-fuelled vessels in 2020 to 108 in 2025 — an 11x increase — led by [MSC](/ships/msc-washington-9908047.html) and [CMA CGM](/ships/cma-cgm-jacques-saade-9839179.html), whose fleets of 23,000+ TEU LNG dual-fuel megaships now report dozens of vessels each. Vehicle carriers moved from a single ship in 2020 to 53 in 2025 — the fastest relative growth in the group — with names like [Thor Highway](/ships/thor-highway-9948164.html), [Odin Highway](/ships/odin-highway-9948152.html) and [CMA CGM Daytona](/ships/cma-cgm-daytona-9976654.html) among the largest emitters in that fleet. Ro-pax ferries and cruise ships make up most of the rest, growing more gradually rather than in a sudden jump.

## LNG vs. methanol, so far

Both fuels get similar attention in shipping press, but the EU MRV data shows LNG with a much larger real footprint: 3.8% of fleet emissions in 2025, against methanol's roughly 0.1%. That gap mostly reflects when each technology got a head start — LNG dual-fuel engines and bunkering infrastructure are more than a decade ahead of methanol's — not necessarily which fuel wins long-term. Worth another check once methanol bunkering infrastructure catches up.

## How we counted this

Same method as the methanol piece: MRV doesn't report fuel type directly, so we infer it from each ship's carbon factor (CO2-equivalent per tonne of fuel), using the reference bands already documented in `js/fuel-bands.js`. We excluded LNG carriers and gas carriers from the "adoption" count because their low carbon factor is substantially explained by burning cargo boil-off rather than a fuel choice — a judgment call on our part, not something the data states outright. One more caveat: ship-type labels have shifted slightly year to year in the underlying data (a cruise-ship sub-category only appears from 2023 on, for instance), so very small year-to-year type counts shouldn't be read too precisely. For the bigger picture, see our [multi-year trends page](/trends.html).
