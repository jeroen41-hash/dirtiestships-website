// Side-profile silhouettes per EU MRV ship type, bow to the right.
// Drawn on a 200x80 canvas with the keel at y=74; colour comes from CSS (fill).
const getShipSilhouette = (() => {
    const rect = (x, y, w, h) => `M${x} ${y}h${w}v${h}h${-w}z`;
    // Even-odd fill turns any shape nested inside another into a real cut-out.
    const part = (...shapes) => `<path fill-rule="evenodd" d="${shapes.join('')}"/>`;
    const row = (n, x, y, w, h, step) => Array.from({ length: n }, (_, i) => rect(x + i * step, y, w, h));
    const range = n => Array.from({ length: n }, (_, i) => i);

    const hull = deck => part(`M7 ${deck}H193L184 62q7 1 7 6t-8 6H18Q10 74 9 64z`);
    const forecastle = deck => part(`M170 ${deck + 1}V${deck - 4}H195L193 ${deck + 1}z`);
    const mast = (x, y, h) => part(rect(x, y, 1.5, h));
    const aftHouse = (deck, h) => [
        part(rect(18, deck - h, 15, h + 1), ...row(3, 20.5, deck - h + 8, 2.5, 2, 4)),
        part(rect(15, deck - h, 21, 4)),
        part(rect(9, deck - h + 7, 7, h - 6)),
        mast(25, deck - h - 6, 7),
    ].join('');
    const crane = (x, deck, h, reach) =>
        part(rect(x, deck - h, 3.5, h + 1)) +
        part(`M${x + 1} ${deck - h}L${x + reach} ${deck - h + 5}v2L${x + 1} ${deck - h + 5}z`);
    const containers = (x, deck, heights, w = 9.5, step = 10.7) => heights.map((n, i) =>
        range(n).map(j => part(rect(x + i * step, deck - 5.2 * (j + 1), w, 4.5))).join('')).join('');
    const pipeDeck = deck =>
        part(rect(38, deck - 5, 130, 1.5), ...row(13, 40, deck - 3.5, 1.2, 4, 10));

    const SHAPES = {
        bulk: hull(54) + forecastle(54) + aftHouse(54, 26) +
            row(7, 42, 50, 13, 5, 18).map(d => part(d)).join('') +
            [56, 92, 128].map(x => crane(x, 54, 20, 17)).join(''),
        container: hull(54) + forecastle(54) +
            containers(9, 54, [4, 5]) +
            part(rect(31, 26, 7, 29)) + part(rect(29.5, 24, 10, 3)) +
            containers(41, 54, [6, 6, 6, 6, 6]) +
            part(rect(96, 14, 8, 41)) + part(rect(93, 12, 14, 4)) + mast(99, 5, 8) +
            containers(107, 54, [6, 6, 5, 5, 4, 3]),
        oilTanker: hull(54) + forecastle(54) + aftHouse(54, 28) + pipeDeck(54) +
            crane(100, 54, 14, 13) + mast(160, 38, 16),
        chemicalTanker: hull(55) + forecastle(55) + aftHouse(55, 24) + pipeDeck(55) +
            row(6, 44, 47, 11, 9, 20).map(d => part(d)).join('') +
            crane(98, 55, 19, 15) + mast(163, 40, 15),
        generalCargo: hull(52) + forecastle(52) + aftHouse(52, 24) +
            part(rect(40, 46, 126, 7), ...row(5, 61, 46, 1, 5, 21)) +
            crane(74, 52, 28, 28) + crane(122, 52, 28, 28),
        combination: hull(54) + forecastle(54) + aftHouse(54, 27) + pipeDeck(54) +
            row(6, 44, 47, 15, 8, 20).map(d => part(d)).join(''),
        vehicle: part('M8 24Q8 20 12 20H176Q188 21 191 34L193 52L184 62q7 1 7 6t-8 6H18Q10 74 9 64z',
            ...row(14, 18, 27, 5, 1.8, 11), rect(14, 48, 170, 1.2)) +
            part(rect(160, 14, 17, 7), rect(163, 16, 12, 2)) + part(rect(30, 12, 9, 9)) + mast(168, 7, 8),
        ropax: hull(50) +
            part('M14 51V34H168Q176 38 180 51z', ...row(17, 22, 38, 3.5, 3, 8.5)) +
            part('M26 35V24H152L162 35z', ...row(14, 32, 28, 3.5, 2.5, 8.5)) +
            part('M128 25V17H146L152 25z') +
            part('M44 25L47 10H60L62 25z') + mast(137, 9, 9),
        roro: hull(46) + forecastle(46) +
            part('M4 47L2 28L5 27L11 47z') +
            part(rect(146, 24, 22, 23), ...row(4, 149, 32, 3, 2.5, 4.5)) + part(rect(143, 22, 28, 4)) + mast(156, 14, 9) +
            part(rect(20, 30, 9, 17)) +
            row(6, 36, 38, 13, 7, 17).map(d => part(d)).join(''),
        conro: hull(46) + part('M4 47L2 28L5 27L11 47z') +
            part(rect(14, 22, 16, 25), ...row(3, 17, 29, 2.5, 2, 4)) + part(rect(12, 20, 21, 4)) + mast(22, 12, 9) +
            part(rect(34, 34, 62, 13), ...row(6, 39, 39, 5, 2, 9)) +
            containers(100, 46, [5, 5, 5, 4, 4, 3, 2]),
        lng: hull(54) + forecastle(54) + aftHouse(54, 32) +
            [58, 88, 118, 148].map(x => part(`M${x - 13} 55V48a13 13 0 0 1 26 0V55z`) + mast(x - 0.7, 31, 5)).join('') +
            part(rect(44, 32, 118, 1.3)),
        gas: hull(54) + forecastle(54) + aftHouse(54, 26) +
            [44, 84, 124].map(x => part(`M${x} 55V49a7 7 0 0 1 7 -7h21a7 7 0 0 1 7 7V55z`) + part(rect(x + 15, 36, 4, 7))).join('') +
            part(rect(38, 38, 128, 1.3)),
        cruise: hull(54) +
            part('M12 55V44H176L184 55z', ...row(19, 18, 48, 4, 2.5, 8)) +
            part('M16 45V34H164L173 45z', ...row(17, 22, 38, 5, 2.5, 8)) +
            part('M22 35V24H150L161 35z', ...row(15, 28, 28, 5, 2.5, 8)) +
            part('M34 25V17H138L147 25z', ...row(12, 40, 20, 5, 2, 8)) +
            part('M46 18L42 5H56L62 18z') + mast(128, 8, 10),
        reefer: hull(50) + forecastle(50) +
            part(rect(24, 26, 20, 25), ...row(4, 27, 33, 2.5, 2, 4)) + part(rect(21, 24, 26, 4)) + part(rect(15, 34, 8, 17)) + mast(33, 16, 9) +
            row(4, 54, 44, 20, 7, 28).map(d => part(d)).join('') +
            [76, 104, 132].map(x => mast(x, 20, 31) + part(`M${x} 44L${x - 15} 25l1.2 -1L${x + 1} 42z`) + part(`M${x + 1} 44L${x + 16} 25l-1.2 -1L${x} 42z`)).join(''),
        offshore: part('M8 58H112L118 46H190L182 64Q180 74 170 74H18Q10 74 9 66z') +
            part(rect(122, 28, 44, 19), ...row(6, 127, 35, 3.5, 3, 6.5)) +
            part('M130 29V18H160L165 29z', rect(134, 21, 25, 3)) + mast(146, 6, 13) + part(rect(114, 32, 6, 15)) +
            crane(84, 58, 24, -34) + part(rect(20, 53, 16, 6)) + part(rect(41, 53, 12, 6)),
        other: hull(52) + forecastle(52) +
            part(rect(76, 32, 44, 21), ...row(5, 81, 39, 4, 3, 7.5)) + part('M86 33V22H112L117 33z', rect(90, 25, 20, 3)) + mast(99, 10, 13) +
            part(rect(66, 34, 8, 19)) + crane(32, 52, 22, 26) + part(rect(136, 46, 22, 7)),
    };

    const TYPE_TO_SHAPE = {
        'Bulk carrier': 'bulk',
        'Container ship': 'container',
        'Oil tanker': 'oilTanker',
        'Chemical tanker': 'chemicalTanker',
        'General cargo ship': 'generalCargo',
        'Combination carrier': 'combination',
        'Vehicle carrier': 'vehicle',
        'Ro-pax ship': 'ropax',
        'Ro-ro ship': 'roro',
        'Container/ro-ro cargo ship': 'conro',
        'LNG carrier': 'lng',
        'Gas carrier': 'gas',
        'Passenger ship': 'cruise',
        'Passenger ship (Cruise Passenger ship)': 'cruise',
        'Refrigerated cargo carrier': 'reefer',
        'Other ship types (Offshore)': 'offshore',
        'Other ship types': 'other',
    };

    return shipType =>
        `<svg viewBox="0 0 200 80" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">${SHAPES[TYPE_TO_SHAPE[shipType] || 'other']}</svg>`;
})();
