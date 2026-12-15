# Sumber: malaysia_states_boundaries.geojson

- **Fail:** `malaysia_states_boundaries.geojson` — sempadan ADM1 Malaysia, 16 unit (14 negeri + 3 Wilayah Persekutuan: W.P. Kuala Lumpur, W.P. Putrajaya, W.P. Labuan).
- **Sumber:** geoBoundaries `gbOpen` MYS ADM1, boundaryID `MYS-ADM1-15666254`
  - API: https://www.geoboundaries.org/api/current/gbOpen/MYS/ADM1/
  - Fail dimuat turun (versi simplified, build 2026-11-02): https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/MYS/ADM1/geoBoundaries-MYS-ADM1_simplified.geojson
  - Sumber asal: OpenStreetMap, Wambacher — https://wambachers-osm.website/boundaries/
- **Lesen:** Open Data Commons Open Database License 1.0 (ODbL) — https://opendatacommons.org/licenses/odbl/1-0/
- **Tahun sempadan:** 2017
- **Tarikh diambil:** 2026-12-15
- **Pemprosesan:** koordinat dibundarkan kepada 4 tempat perpustakaan (~11 m); harta `name` ditambah dalam penamaan projek (contoh `Penang` → `Pulau Pinang`, `Malacca` → `Melaka`, `Kuala Lumpur` → `W.P. Kuala Lumpur`); metadata sumber disimpan dalam ahli `metadata` di peringkat atas GeoJSON.

Nota: `malaysia_states.geojson` (fail ERA5 asal, 16 poligon sangat kasar) dikekalkan tanpa perubahan untuk pengiraan hujan ERA5; lapisan sempadan peta menggunakan fail ini.
