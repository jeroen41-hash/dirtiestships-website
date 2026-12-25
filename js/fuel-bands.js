// Shared fuel-type inference from a ship's carbon factor (CO2 tonnes / fuel tonnes consumed).
// Reference values: HFO ~3.114, LNG ~2.750, methanol ~1.375.
// Single source of truth so the rankings-table filter (index.html) and the
// per-ship "Likely Fuel" badge (ship.html) never disagree about the same ship.
const CFACTOR_FUEL_BANDS = [
    { max: 1.5,  fuel: 'Methanol',                   color: '#2ecc71' },
    { max: 2.2,  fuel: 'Ethanol / low-carbon blend',  color: '#27ae60' },
    { max: 2.9,  fuel: 'LNG',                         color: '#7B93D1' },
    { max: 3.05, fuel: 'LPG / LNG mix',               color: '#9b59b6' },
    { max: 3.15, fuel: 'HFO',                         color: '#e67e22' },
    { max: 3.25, fuel: 'MDO / MGO',                   color: '#e74c3c' },
];

// isMeohVessel: pass true when the ship is a known methanol dual-fuel vessel
// (checked against json/meoh_vessels.json by the caller). Those ships have no
// LNG fuel system at all, so a blended c_factor that happens to land in the
// LNG or LPG/LNG-mix band can only mean it's burning some mix involving its
// methanol capability, never actual LNG - override to Methanol in that case.
function getCFactorFuel(cf, isMeohVessel) {
    for (const band of CFACTOR_FUEL_BANDS) {
        if (cf < band.max) {
            if (isMeohVessel && (band.fuel === 'LNG' || band.fuel === 'LPG / LNG mix')) {
                return { fuel: 'Methanol', color: CFACTOR_FUEL_BANDS[0].color };
            }
            return { fuel: band.fuel, color: band.color };
        }
    }
    return { fuel: 'Unknown mix', color: '#e74c3c' };
}

// Used by the "LNG Fuelled" rankings-table filter - matches the LNG band only,
// not the adjacent LPG/LNG-mix band.
function isLngFuelled(cf, isMeohVessel) {
    return cf != null && getCFactorFuel(cf, isMeohVessel).fuel === 'LNG';
}
