#!/usr/bin/env node
// Offline developer check; never loaded by the animation.
// Usage: node validate_colors.cjs candidate.html [baseline.html]
const fs = require('node:fs');
const assert = require('node:assert/strict');
const vm = require('node:vm');
function inspect(path) {
    const html = fs.readFileSync(path, 'utf8');
    const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];
    const match = script.match(/    const COLORS = Object\.freeze\(\{[\s\S]*?^    \}\);/m);
    assert(match, 'Palette not found');
    const palette = vm.runInNewContext(match[0] + '\nCOLORS', {}, {timeout: 1000});
    const code = script.replace(match[0], '');
    const used = new Set();
    const values = [];
    const references = [];
    const hex = /^#(?:[\da-f]{3}|[\da-f]{4}|[\da-f]{6}|[\da-f]{8})$/i;
    function resolve(group, key) {
        assert(Object.hasOwn(palette, group) && Object.hasOwn(palette[group], key), `Missing color: ${group}.${key}`);
        used.add(`${group}.${key}`);
        values.push(palette[group][key]);
        references.push(JSON.stringify([group, key, palette[group][key]]));
    }
    for (const m of code.matchAll(/\bCOLORS\.(\w+)\.(\w+)/g)) resolve(m[1], m[2]);
    for (const m of html.matchAll(/\bdata-color-(?:fill|stroke|stop-color)="([^"]+)"/g)) resolve('staticScene', m[1]);
    let count = 0;
    for (const [group, entries] of Object.entries(palette)) {
        for (const [key, value] of Object.entries(entries)) {
            count++;
            assert(group === 'cloudLighting' ? Number.isInteger(value) && value >= 0 && value <= 255 : typeof value === 'string' && (hex.test(value) || /^(white|black|transparent)$/i.test(value)), `Invalid color: ${group}.${key}`);
            assert(used.has(`${group}.${key}`), `Unused color: ${group}.${key}`);
        }
    }
    // Detect literal paints, not SVG fragment identifiers or the keyword none.
    const magic = [...code.matchAll(/(['"`])(#(?:[\da-f]{3}|[\da-f]{4}|[\da-f]{6}|[\da-f]{8})|white|black|transparent|rgba?\([^`'"$]*\))\1/gi)].map(m => m[2]);
    const markup = html.split('<script>')[0];
    magic.push(...[...markup.matchAll(/\b(?:fill|stroke|stop-color)="(#[\da-f]+|white|black|transparent|rgba?\([^"]*\))"/gi)].map(m=>m[1]));
    assert.equal(magic.length, 0, `Magic colors: ${magic.join(', ')}`);
    return {values, references: references.sort(), palette: Object.entries(palette).flatMap(([g, entries]) => Object.entries(entries).map(([k,v]) => JSON.stringify([g,k,v]))).sort(), count, groups: Object.keys(palette).length};
}
try {
    const candidate = inspect(process.argv[2]);
    if (process.argv[3]) { const baseline = inspect(process.argv[3]); assert.deepEqual(candidate.palette, baseline.palette, 'Palette changed'); assert.deepEqual(candidate.references, baseline.references, 'Color reference identities or counts changed'); }
    console.log(`PASS: ${candidate.count} definitions, ${candidate.groups} groups, ${candidate.values.length} resolved references`);
} catch (error) { console.error('FAIL:', error.message); process.exitCode = 1; }
