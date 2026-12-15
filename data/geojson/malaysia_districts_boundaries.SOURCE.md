# Sumber: malaysia_districts_boundaries.geojson

- **Fail:** `malaysia_districts_boundaries.geojson` — sempadan ADM2 (daerah) Malaysia, **159 daerah** dalam data yang dimuat turun.
- **Sumber:** geoBoundaries `gbOpen` MYS ADM2, boundaryID `MYS-ADM2-92858781`
  - API: https://www.geoboundaries.org/api/current/gbOpen/MYS/ADM2/
  - Fail dimuat turun (versi simplified, build 2026-11-02): https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/MYS/ADM2/geoBoundaries-MYS-ADM2_simplified.geojson
  - Sumber asal: geoBoundaries, citypopulation.de — https://www.citypopulation.de/en/malaysia/admin/
- **Lesen:** Creative Commons Attribution 3.0 (CC BY 3.0) — https://creativecommons.org/licenses/by/3.0/
- **Tahun sempadan:** 2020
- **Tarikh diambil:** 2026-12-15
- **Pemprosesan:** geometri diringkaskan dengan shapely (`simplify`, toleransi 0.002°, preserve_topology=True) dan koordinat dibundarkan 4 tempat perpuluhan (asal 25,436 verteks → 17,384 verteks); harta `district` (dari `shapeName`) dan `state` ditambah. Harta `state` ditentukan dengan ujian titik-dalam-poligon (`representative_point` setiap daerah) terhadap `malaysia_states_boundaries.geojson` — kesemua 159 daerah padan.
- **Nota bilangan:** metadata API menyatakan `admUnitCount = 160`, tetapi fail simplified mengandungi 159 ciri. Wilayah Persekutuan Putrajaya tiada sebagai daerah berasingan dalam data ini; W.P. Kuala Lumpur dan W.P. Labuan ada. Bilangan mengikut negeri: Sarawak 40, Sabah 27, Perak 13, Kedah 12, Kelantan 11, Pahang 11, Johor 10, Selangor 9, Terengganu 8, Negeri Sembilan 7, Pulau Pinang 5, Melaka 3, Perlis 1, W.P. Kuala Lumpur 1, W.P. Labuan 1.
- **Kemas kini 2026-12-16:** harta `label_lat` dan `label_lon` ditambah (5 tempat perpuluhan) daripada `representative_point()` setiap poligon daerah, untuk label nama daerah pada peta. Kesemua 159 daerah mempunyai titik label yang sah.
