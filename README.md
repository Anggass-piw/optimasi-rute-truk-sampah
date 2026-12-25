# optimasi-rute-truk-sampah

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Lingkungan%20%26%20Sampah-14B8A6?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Optimasi rute truk sampah (CVRP) dengan Google OR-Tools: matriks jarak haversine, kapasitas truk, batas waktu pencarian, dan visualisasi rute.

![Preview optimasi-rute-truk-sampah](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
