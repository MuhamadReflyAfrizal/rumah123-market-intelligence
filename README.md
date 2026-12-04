# Rumah123 Market Intelligence

Repositori lokal untuk mengambil, membersihkan, memperkaya spesifikasi, menyaring anomali harga, dan menganalisis data listing properti dari Rumah123 menggunakan Actor Apify `reflydev/rumah123-scraper`.

## Struktur Proyek

* `scripts/fetch_listings.py` — Mengambil dataset hasil *run* Apify ke file lokal.
* `scripts/enrich_specs_from_text.py` — Melengkapi spesifikasi properti dari teks judul/deskripsi bila kolom terstruktur masih kosong.
* `scripts/filter_outliers.py` — Menyaring nilai ekstrem/anomali (seperti luas atau harga tidak wajar) agar statistik pasar lebih akurat.
* `src/spec_parser.py` — Utilitas *parsing* spesifikasi properti (kamar, luas tanah/bangunan, sertifikat, harga).
* `src/debug_logger.py` — Pencatatan log diagnostik selama proses *scraping* & pemrosesan.
* `data/` — Menyimpan file CSV hasil *export* dan eksperimen (diabaikan oleh `.gitignore`).
* `actor-src/` — Salinan sumber Actor lokal (diabaikan oleh `.gitignore`; kode utama Actor dikelola terpisah di `C:\Projects\rumah123-scraper`).

## Prasyarat & Konfigurasi

1. Install dependensi Python (`apify-client`, `python-dotenv`, dll.) di *environment* lokal.
2. Siapkan file `.env` di *root* repositori dengan variabel:

```env
APIFY_API_TOKEN=your_apify_api_token
```

## Alur Kerja Singkat

1. **Jalankan Actor di Apify** (`reflydev/rumah123-scraper`) untuk menghasilkan *dataset* baru.
2. **Tarik data ke lokal** menggunakan skrip di `scripts/fetch_listings.py` atau *script* `apify_client`.
3. **Bersihkan & perkaya data** menggunakan modul di `src/` dan skrip di `scripts/` sebelum dianalisis.