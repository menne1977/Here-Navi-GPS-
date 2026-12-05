/* HERE WeGo: Die Navigation läuft in der App HERE WeGo. Hier nur Ziel suchen und übergeben. */
(function (root) {
  'use strict';
  const PKG = 'com.here.app.maps';
  // Link-Format laut HERE: https://share.here.com/r/mylocation/BREITE,LÄNGE,NAME
  const link = (lat, lon, name) => 'https://share.here.com/r/mylocation/' + (+lat).toFixed(6) + ',' + (+lon).toFixed(6) + (name ? ',' + encodeURIComponent(String(name).replace(/[,\/]/g, ' ')) : '');
  // Zielsuche (Photon, OpenStreetMap-Daten), bevorzugt in der Nähe
  async function find(q, pos) {
    const near = pos && pos.lat != null ? '&lat=' + pos.lat + '&lon=' + pos.lon : '';
    const r = await fetch('https://photon.komoot.io/api/?limit=5&lang=de&q=' + encodeURIComponent(q) + near);
    if (!r.ok) throw new Error('Suche nicht erreichbar');
    return ((await r.json()).features || []).map((f) => {
      const p = f.properties || {}, c = f.geometry.coordinates;
      const name = p.name || [p.street, p.housenumber].filter(Boolean).join(' ') || p.city || q;
      const more = [p.name && p.street ? [p.street, p.housenumber].filter(Boolean).join(' ') : '', [p.postcode, p.city].filter(Boolean).join(' '), p.countrycode].filter(Boolean).join(', ');
      return { lat: c[1], lon: c[0], name, more };
    });
  }
  const api = { PKG, link, find };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.Here = api;
})(typeof window !== 'undefined' ? window : globalThis);
