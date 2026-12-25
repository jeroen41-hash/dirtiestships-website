FuelEU Maritime's first compliance year started on 1 January 2025. Every ship over 5,000 GT calling at EU/EEA ports now has to keep the greenhouse-gas intensity of its energy use below a limit that tightens every few years, or cover the gap - by pooling with other ships in the same company's fleet, banking a surplus forward, or paying a penalty. We [explained the regulation in general terms before](/blog.html?post=eu-shipping-emissions-new-regulations-explained); this time we tried to put actual numbers on it, using the same public EU MRV data behind every other ranking on this site.

The short version: we can't calculate anyone's real compliance balance - that needs data the public MRV dataset doesn't contain. But we can build a defensible estimate, and it turns up a genuine surprise: the methanol dual-fuel ships we've been tracking as the fleet's cleanest performers rank among the *worst* under FuelEU's own rules, for a reason that has nothing to do with bad luck or bad engines.

## What we can and can't calculate

FuelEU measures well-to-wake GHG intensity - grams of CO2-equivalent per megajoule of energy used, covering both the fuel's combustion (tank-to-wake) and its upstream production (well-to-tank). The limit for 2025-2029 is 89.34 gCO2eq/MJ, a 2% cut from the regulation's 2020 fleet-average reference of 91.16.

EU MRV data gives us each ship's actual, measured tank-to-wake emissions (CO2, CH4 and N2O together, as CO2-equivalent) and its total fuel mass burned - real numbers, not estimates. What it doesn't give us is a breakdown by fuel type, an energy figure in MJ, or any indication of whether a ship's "alternative" fuel is fossil or a certified renewable pathway. So we estimated the missing pieces: we inferred each ship's fuel mix from its carbon factor (the same method we used for our [methanol fuel-mix estimate](/blog.html?post=methanol-fuel-2025-mrv-reality-check)), converted that to energy and an upstream emissions figure using the regulation's own published default values (FuelEU Annex II), and added that to the real measured tank-to-wake number.

The biggest blind spot: Annex II's default methanol pathway assumes methanol made from natural gas. Any ship actually burning certified bio-methanol, e-methanol, or another renewable pathway would have a real compliance position dramatically better than our estimate - potentially even with FuelEU's 2x reward multiplier for renewable fuels of non-biological origin through 2033. We have no way to check certification status from public data, so read every methanol number here as "assuming no certificate," not a verdict. There's also no onshore-power credit, no banking or borrowing, and no cross-fleet pooling in our numbers, all of which real companies can use to improve their actual position. And while fact-checking this piece, we found three ships our own carbon-factor model had wrongly inferred as LNG-fuelled when they're actually methanol dual-fuel vessels ([Creole Sun](/ships/creole-sun-9850214.html), [Mari Jone](/ships/mari-jone-9725316.html), and [CM Hong Kong](/ships/cm-hong-kong-1040277.html) - now added to our tracking list). Carbon factor alone can't always tell LNG and methanol apart at low blend shares, so for the "most compliant" ranking below we stuck to ship types where the fuel is unambiguous. Two ships with implausible carbon factors (clear data anomalies) were excluded entirely.

With all that said - here's what the estimate shows for the 15,776 ships we could compute it for.

## The fleet is close to the line, not wildly over it

Across the whole fleet, our estimated energy-weighted average GHG intensity for 2025 is 90.11 gCO2eq/MJ - 0.86% above the 89.34 limit. 93.8% of ships land in an estimated deficit, but for most of them it's a narrow miss: the middle 50% of ships sit between +1.5% and +2.3% over the limit, clustered tightly because most of the fleet still runs on conventional HFO/MDO and the 2025 target itself is only a 2% cut from 2020. Summed across the fleet, the estimated aggregate deficit comes to roughly 1.6 million tonnes of CO2-equivalent for 2025 alone - the bill the fleet would face, directionally, before any pooling, banking, or penalty payments change the picture.

## The surprise: methanol doesn't help, by the regulation's own math

Here's the part we didn't expect going in. Of the 37 vessels on our methanol dual-fuel tracking list that reported in 2025, every single one lands in an estimated deficit - but the size of that deficit depends entirely on whether the ship is actually burning methanol yet:

- The 24 ships burning a meaningful methanol share (we estimate an average blend of about 50%) average an estimated **+6.9%** over the limit - the worst-performing group in the whole analysis, worse than ordinary conventional ships.
- The 13 methanol-*capable* ships not yet using it in practice (average estimated blend: 0.3%) average +2.7% - barely different from an ordinary HFO-burning ship, because they're not really burning methanol yet.

The reason isn't a fluke. Annex II's default factor for natural-gas-derived methanol gives it a much higher well-to-tank penalty than heavy fuel oil (31.3 vs 13.5 gCO2eq/MJ) and a much lower energy density (19.9 vs 40.5 MJ/kg) - so a ship has to burn roughly twice the mass of methanol to get the same energy, concentrating that upstream penalty over fewer megajoules. The net effect: under the regulation's own default assumptions, fossil methanol's well-to-wake intensity (around 100 gCO2eq/MJ) comes out *worse* than heavy fuel oil's (around 90). It only becomes a genuine compliance fuel if the methanol is certified renewable - something this public dataset can't confirm either way.

LNG tells the opposite story. 664 ships we infer as running an LNG blend average an estimated **-4.6%** under the limit - genuinely compliant, worth an estimated 1.04 million tonnes of aggregate surplus across that group. LPG blends land similarly, at -4.3% and roughly 578,000 tonnes surplus. Both fuels have a smaller well-to-tank penalty than methanol relative to the energy they deliver, enough to offset their still-fossil origin.

## Estimated ranking: furthest over the 2025 limit

All ships below are on our confirmed methanol dual-fuel tracking list except where noted - no ambiguity about their fuel type, only about how much of it they're burning and whether it's certified renewable.

| Ship | Type | Est. blend | Est. gap vs. limit |
|---|---|---|---|
| [Stena Pro Marine](/ships/stena-pro-marine-9899739.html) | Chemical tanker | ~79% methanol | +10.7% |
| [Stena Promise](/ships/stena-promise-9923748.html) | Chemical tanker | ~77% methanol | +10.4% |
| [Stena Prosperous](/ships/stena-prosperous-9923750.html) | Chemical tanker | ~76% methanol | +10.2% |
| [Antonia Maersk](/ships/antonia-maersk-9948762.html) | Container ship | ~76% methanol | +10.2% |
| [Stena Pro Patria](/ships/stena-pro-patria-9899727.html) | Chemical tanker | ~67% methanol | +8.8% |
| [Stena Provident](/ships/stena-provident-9944637.html) | Chemical tanker | ~66% methanol | +8.7% |
| [Laura Maersk](/ships/laura-maersk-9944546.html) | Container ship | ~66% methanol | +8.7% |
| [Stena Progressive](/ships/stena-progressive-9944649.html) | Chemical tanker | ~64% methanol | +8.4% |
| [Bayou Sun](/ships/bayou-sun-9911537.html) | Oil tanker | ~52% methanol | +6.9% |
| [Eco Maestro](/ships/eco-maestro-9985942.html) | Container ship | ~51% methanol | +6.8% |

This list is almost identical to our earlier "highest estimated methanol share" ranking - which, under FuelEU's current default factors, is exactly the problem.

## Estimated ranking: furthest below the 2025 limit

Restricted to LNG carriers specifically, since burning their own cargo boil-off as fuel is a long-established, unambiguous fact for that ship type - not an inference from carbon factor alone.

| Ship | Est. gap vs. limit | Est. surplus |
|---|---|---|
| [Umm Bab](/ships/umm-bab-9308431.html) | -18.5% | +5,567 t |
| [Al Marrouna](/ships/al-marrouna-9325685.html) | -18.5% | +6,528 t |
| [Arctic Princess](/ships/arctic-princess-9271248.html) | -18.5% | +3,898 t |
| [Al Wakrah](/ships/al-wakrah-9086746.html) | -18.4% | +5,476 t |
| [Lusail](/ships/lusail-9285952.html) | -18.1% | +5,907 t |
| [Clean Energy](/ships/clean-energy-9323687.html) | -18.0% | +2,566 t |
| [LNG Borno](/ships/lng-borno-9322803.html) | -15.9% | +2,109 t |
| [LNG Ogun](/ships/lng-ogun-9322815.html) | -15.9% | +4,793 t |
| [LNG Imo](/ships/lng-imo-9311581.html) | -15.8% | +9,280 t |
| [Sonangol Sambizanga](/ships/sonangol-sambizanga-9475600.html) | -15.6% | +7,164 t |

## Which companies carry the biggest estimated gap

Summed across each company's full reporting fleet - a rough proxy for what pooling exposure might look like, since FuelEU lets a company balance compliant and non-compliant ships within its own fleet.

| Company | Ships | Estimated balance |
|---|---|---|
| Maersk A/S | 164 | -124,681 t |
| Mediterranean Shipping Co Srl | 110 | -73,709 t |
| MSC Shipmanagement Ltd | 199 | -64,108 t |
| Grimaldi Euromed S.p.A | 60 | -55,953 t |
| Technomar Shipping Inc | 50 | -27,871 t |
| Zodiac Maritime Ltd | 76 | -26,707 t |
| Grandi Navi Veloci Spa | 19 | -24,619 t |
| Evergreen Marine Corp (Taiwan) | 34 | -24,029 t |

The biggest names here are, unsurprisingly, the biggest fleets - the per-ship averages for most of these companies sit close to the fleet-wide norm. The exceptions worth watching are the ones with large methanol newbuild programmes, since that's the one fuel choice our estimate says actively works against compliance under today's default rules.

## The takeaway

Don't read any of this as an official compliance number - it isn't one, and the biofuel/RFNBO blind spot alone could change individual ships' real position substantially. What it does show, directionally: the EU-reporting fleet as a whole is sitting just over the 2025 line, not comfortably under it; LNG and LPG blends currently look like the more reliable way to get under that line than methanol does, at least for fuel that can't be shown to be renewable; and a regulation written around life-cycle emissions can make yesterday's "cleaner fuel" headline look different once the upstream accounting is added in. For the fuel-type detail behind these numbers, see our [methanol](/blog.html?post=methanol-fuel-2025-mrv-reality-check) and [LNG](/blog.html?post=lng-fuel-2025-mrv-adoption-check) adoption posts, and for the EU ETS side of the ledger, see the [EU ETS 2026 cost estimate](/index.html) on our rankings page.
