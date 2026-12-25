# optimasi-rute-truk-sampah

Optimasi rute truk sampah (CVRP) dengan Google OR-Tools: matriks jarak haversine, kapasitas truk, batas waktu pencarian, dan visualisasi rute.

## Struktur Proyek

```
optimasi-rute-truk-sampah/
├── .gitignore
├── requirements.txt
├── data/
│   ├── tps_locations.csv
│   ├── truck_capacity.json
├── src/
│   ├── cvrp_ortools.py
│   ├── distance_api.py
│   ├── route_viewer.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/route_viewer.py
```

Gambar rute tersimpan di `rute_sampah.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
