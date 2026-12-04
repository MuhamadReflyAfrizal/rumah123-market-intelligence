# Rumah123 Market Intelligence

> **Apify Actor:** [Rumah123 Property Scraper](https://apify.com/reflydev/rumah123-scraper) (eflydev/rumah123-scraper)

Repositori lokal untuk mengambil, membersihkan, memperkaya spesifikasi, menyaring anomali harga, dan menganalisis data listing properti dari Rumah123 menggunakan Actor Apify `reflydev/rumah123-scraper`.

## Struktur Proyek

* `scripts/fetch_listings.py` â€” Mengambil dataset hasil *run* Apify ke file lokal.
* `scripts/enrich_specs_from_text.py` â€” Melengkapi spesifikasi properti dari teks judul/deskripsi bila kolom terstruktur masih kosong.
* `scripts/filter_outliers.py` â€” Menyaring nilai ekstrem/anomali (seperti luas atau harga tidak wajar) agar statistik pasar lebih akurat.
* `src/spec_parser.py` â€” Utilitas *parsing* spesifikasi properti (kamar, luas tanah/bangunan, sertifikat, harga).
* `src/debug_logger.py` â€” Pencatatan log diagnostik selama proses *scraping* & pemrosesan.
* `data/` â€” Menyimpan file CSV hasil *export* dan eksperimen (diabaikan oleh `.gitignore`).
* `actor-src/` â€” Salinan sumber Actor lokal (diabaikan oleh `.gitignore`; kode utama Actor dikelola terpisah di `C:\Projects\rumah123-scraper`).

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