// Shared chart logic for /types/*.html ship-type landing pages.
// Each page sets PAGE_TYPE then calls initTypePage(PAGE_TYPE).

const TYPE_YEARS = ['2020', '2021', '2022', '2023', '2024', '2025'];

function tokenColor(name) {
    return getComputedStyle(document.documentElement).getPropertyValue(name).trim();
}

function mergeTypeSubcategories(rows, field) {
    const PARENT_OF = {
        'Passenger ship (Cruise Passenger ship)': 'Passenger ship',
        'Other ship types (Offshore)': 'Other ship types'
    };
    const merged = new Map();
    rows.forEach(row => {
        const parent = PARENT_OF[row.type] || row.type;
        const existing = merged.get(parent) || { value: 0, count: 0 };
        existing.value += row[field];
        existing.count += row.count;
        merged.set(parent, existing);
    });
    return merged;
}

function loadTypeSeries(pageType) {
    return Promise.all(TYPE_YEARS.map(year =>
        fetch(`json/${year}_ships_by_type.json?v=2`)
            .then(r => r.json())
            .then(rows => {
                const field = year >= '2024' ? 'co2eq' : 'co2';
                const merged = mergeTypeSubcategories(rows, field);
                const row = merged.get(pageType) || { value: 0, count: 0 };
                return { year, field, emissions: row.value, ships: row.count };
            })
    ));
}

function renderTypeEmissionsChart(series, canvasId) {
    const accent = tokenColor('--accent');
    const breakColor = tokenColor('--sev-e');

    const ctx = document.getElementById(canvasId).getContext('2d');
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: series.map(s => s.field === 'co2eq' ? `${s.year} (CO2-eq)` : s.year),
            datasets: [{
                label: 'Total emissions (million tonnes)',
                data: series.map(s => s.emissions / 1000000),
                borderColor: accent,
                backgroundColor: accent,
                pointBackgroundColor: accent,
                tension: 0.2,
                segment: {
                    borderColor: segCtx => series[segCtx.p0DataIndex].year === '2023' ? breakColor : accent,
                    borderDash: segCtx => series[segCtx.p0DataIndex].year === '2023' ? [6, 4] : undefined
                }
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: context => {
                            const s = series[context.dataIndex];
                            return `${s.field === 'co2eq' ? 'CO2-eq' : 'CO2'}: ${(s.emissions / 1000000).toFixed(2)} million tonnes`;
                        }
                    }
                }
            },
            scales: {
                y: { title: { display: true, text: 'Million tonnes' } }
            }
        }
    });
}

function renderTypeFleetChart(series, canvasId) {
    const accent = tokenColor('--accent');

    const ctx = document.getElementById(canvasId).getContext('2d');
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: series.map(s => s.year),
            datasets: [{
                label: 'Ships reporting under EU MRV',
                data: series.map(s => s.ships),
                borderColor: accent,
                backgroundColor: accent,
                pointBackgroundColor: accent,
                tension: 0.2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: context => `${context.parsed.y.toLocaleString()} ships`
                    }
                }
            },
            scales: {
                y: { title: { display: true, text: 'Ships' } }
            }
        }
    });
}

function initTypePage(pageType, emissionsCanvasId, fleetCanvasId) {
    Chart.defaults.color = tokenColor('--text-muted');
    Chart.defaults.borderColor = tokenColor('--border');
    loadTypeSeries(pageType).then(series => {
        renderTypeEmissionsChart(series, emissionsCanvasId);
        renderTypeFleetChart(series, fleetCanvasId);
    });
}
