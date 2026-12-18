// Shared fuel-type inference from a ship's carbon factor (CO2 tonnes / fuel tonnes consumed).
// Reference values: HFO ~3.114, LNG ~2.750, methanol ~1.375.
// Single source of truth so the rankings-table filter (index.html) and the
// per-ship "Likely Fuel" badge (ship.html) never disagree about the same ship.
const CFACTOR_FUEL_BANDS = [
    { max: 1.5,  fuel: 'Methanol',                   color: '#2ecc71' },
    { max: 2.2,  fuel: 'Ethanol / low-carbon blend',  color: '#27ae60' },
    { max: 2.9,  fuel: 'LNG',                         color: '#3498db' },
    { max: 3.05, fuel: 'LPG / LNG mix',               color: '#9b59b6' },
    { max: 3.15, fuel: 'HFO',                         color: '#e67e22' },
    { max: 3.25, fuel: 'MDO / MGO',                   color: '#e74c3c' },
];

function getCFactorFuel(cf) {
    for (const band of CFACTOR_FUEL_BANDS) {
        if (cf < band.max) return { fuel: band.fuel, color: band.color };
    }
    return { fuel: 'Unknown mix', color: '#e74c3c' };
}

// Used by the "LNG Fuelled" rankings-table filter - matches the LNG band only,
// not the adjacent LPG/LNG-mix band.
function isLngFuelled(cf) {
    return cf != null && getCFactorFuel(cf).fuel === 'LNG';
}
