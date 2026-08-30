# 🧪 Portofolio Web — Hanif M. Z. Sutisna

> **A research-flavored developer portfolio.** Portofolio statis berbasis [Astro 5](https://astro.build) yang menampilkan tiga proyek nyata — AI/Computer Vision, otomasi bisnis, dan riset OCR — lengkap dengan bukti visual: screenshot aplikasi, chart evaluasi model, dan workflow otomasi.

![Astro](https://img.shields.io/badge/Astro-5.18-ff5d01?logo=astro)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-4.1-38bdf8?logo=tailwindcss)
![TypeScript](https://img.shields.io/badge/TypeScript-5.9-3178c6?logo=typescript)
![License](https://img.shields.io/badge/license-MIT-green)

**Live demo:** [hanzha-portfolio.vercel.app](https://hanzha-portfolio.vercel.app) *(Vercel)*

---

## 📋 Daftar Isi

- [Tentang Situs Ini](#-tentang-situs-ini)
- [Proyek yang Ditampilkan](#-proyek-yang-ditampilkan)
- [Fitur Utama](#-fitur-utama)
- [Tech Stack](#-tech-stack)
- [Struktur Proyek](#-struktur-proyek)
- [Cara Menjalankan](#-cara-menjalankan)
- [Deployment](#-deployment)
- [Catatan Konten](#-catatan-konten)
- [Kontak](#-kontak)
- [Lisensi](#-lisensi)

---

## 🔭 Tentang Situs Ini

Portofolio ini adalah milik **Hanif Muhammad Zhafran Sutisna**, lulusan Teknik Informatika dari **Universitas Gunadarma**, dengan fokus pada **AI/Machine Learning** — khususnya Computer Vision dan NLP — yang dijembatani dengan praktik Software Engineering.

Situs ini dibangun sebagai **port 1:1** dari desain Lovable/TanStack Start (ada di folder `../portfolio-main` pada saat pengembangan), dengan seluruh design system dipertahankan: token warna oklch, tipografi *Space Grotesk / Inter / JetBrains Mono*, grid-field, ambient glow, scan sweep, node constellation, dan ghost glyphs.

**Mengapa repo ini ada?**
- ✅ Sebagai bukti bahwa portofolio ini dibangun dengan proses engineering yang benar (bukan sekadar template)
- ✅ Sebagai dokumentasi terbuka atas ketiga proyek yang ditampilkan
- ✅ Sebagai referensi implementasi **Astro + Tailwind v4 + vanilla JS** tanpa framework runtime

---

## 🏗️ Proyek yang Ditampilkan

### 01 · TadabburLens — *Computer Vision · Mobile AI*
> Lensa aksara Arab on-device: foto sebuah huruf, dan classifier MobileNetV2 mengembalikan kelas Hijaiyah langsung di dalam aplikasi Android via TensorFlow Lite.

| Metrik | Nilai |
|---|---|
| 📷 Dataset | **45.308 citra** · 29 kelas Hijaiyah |
| 🎯 Akurasi validasi | **98,41%** |
| ✅ UAT | **88,57%** |

**Stack:** Python · TensorFlow · MobileNetV2 · TFLite · Kotlin · Android

**Bukti di situs:** 10 slide alur deteksi (splash → home → loading → hasil → koreksi manual → galeri → riwayat) + confusion matrix 29 kelas, kurva validasi, distribusi dataset, dan tabel UAT.

---

### 02 · YoLiYo Mentai — *Automation · AI Integration*
> Sistem pemesanan untuk klien UMKM nyata: pelanggan memesan lewat **chatbot Telegram** (n8n + AI agent), pembayaran via **Midtrans**, dan owner mengelola bisnis dari **dashboard React + Supabase**.

| Metrik | Nilai |
|---|---|
| ✅ UAT | **100%** — diterima oleh pemilik bisnis |

**Stack:** React · Supabase · n8n · Telegram Bot · Midtrans · AI Agent

**Peran:** Full-Stack Developer dalam proyek tim *Pengelolaan Proyek Perangkat Lunak* (PPL) — pengembangan penuh sistem (database, chatbot, dashboard, UI/UX, user testing) dikerjakan penulis; rekan tim menangani artefak manajemen proyek (BRD/PRD) dan arah produk.

**Bukti di situs:** 15 slide alur admin lengkap (login → dashboard → orders → products → customers → analytics → audit log → respons chatbot Telegram) + workflow n8n utama/pemesanan/webhook dan validasi UAT.

---

### 03 · TashkiFlow — *OCR · NLP · Mobile Pipeline* (Riset Skripsi)
> Pipeline OCR dan diakritik aksara Arab: scan halaman, OCR engine hibrida (**PaddleOCR + Kraken**, arbitration-merged) mengekstrak teks, sequence model memulihkan harakat, dan aplikasi Android menampilkan teks Arab + diakritik + transliterasi Latin.

| Metrik | Nilai |
|---|---|
| 🔤 CER rata-rata | **13,79%** *(character error rate)* |
| 📝 WER rata-rata | **23,15%** *(word error rate)* |
| ✨ DER rata-rata | **25,75%** *(diacritic error rate)* |

**Stack:** Python · PaddleOCR · Kraken · Diacritization · FastAPI · Android

**Bukti di situs:** 10 slide alur scan (capture → enhance → process → hasil → export → riwayat) + keputusan arbitration engine, bounding-box OCR, metrik evaluasi black-box, dan dokumentasi Swagger UI.

> ⚠️ **Limitasi jujur yang ditampilkan di situs:** Arab tulis tangan klasik masih sulit untuk pipeline ini — CER naik ke **40,52%** pada subset tersebut. Hasil di atas bukan klaim akurasi sempurna.

---

## ✨ Fitur Utama

| Fitur | Deskripsi |
|---|---|
| 🎠 **Carousel swipeable** | Display screenshot dalam frame phone/browser yang bisa digeser (swipe, arrow ◂ ▸, dots, keyboard) dengan label dinamis per slide |
| 🖼️ **Popup window preview** | Klik instrumen/display → muncul popup window ala aplikasi dengan header, caption footer, dan tombol geser carousel |
| 📐 **Auto sizing portrait/landscape** | Popup otomatis mendeteksi orientasi gambar: landscape ≤ **1000px**, portrait (screenphone) ≤ **420px** agar bentuk phone tetap terjaga |
| 🔍 **HD rendering** | Semua gambar lewat `astro:assets` dengan optimasi kualitas tinggi — tajam di layar HiDPI/Retina |
| 🌌 **Atmosphere lab** | Grid-field, ambient glow, scan sweep, node constellation, ghost glyphs — semuanya pure CSS, tanpa library animasi |
| 📱 **Fully responsive** | Mobile-first; carousel, popup, dan layout adaptif di semua ukuran layar |
| ♿ **Accessible** | ESC untuk menutup modal, backdrop click, alt text di semua gambar |
| ⚡ **Zero JS runtime framework** | Interaktivitas 100% vanilla JS — hasil build sangat ringan |

---

## 🛠️ Tech Stack

| Layer | Teknologi |
|---|---|
| Framework | [Astro 5](https://astro.build) (static output) |
| Styling | Tailwind CSS v4 (`@theme` bridge + `@utility` custom classes) |
| Language | TypeScript 5.9 |
| Fonts | Space Grotesk · Inter · JetBrains Mono |
| Images | `astro:assets` — auto-optimized, responsive, WebP |
| Interactivity | Vanilla JS (carousel, modal popup, reveal-on-scroll) |
| Deployment | Vercel |

---

## 📁 Struktur Proyek

```
web-portoo/
├── src/
│   ├── pages/index.astro          # Single-page assembly
│   ├── layouts/Layout.astro       # Head, fonts, global scripts (reveal/nav/notes)
│   ├── components/
│   │   ├── Atmosphere.astro       # Fixed lab layers (grid, glow, nodes, glyphs)
│   │   ├── Nav.astro              # Sticky nav + active-section highlight
│   │   ├── Hero.astro             # CASE header + portrait
│   │   ├── Work.astro             # CASE 01–03 + modal popup window
│   │   ├── Metrics.astro          # Metric display block
│   │   ├── Evidence.astro         # Phone / screen frame carousel + preview button
│   │   ├── About.astro            # LOG / 002 research context
│   │   └── Contact.astro          # LOG / 003 channels
│   ├── data/portfolio.ts          # ⭐ SEMUA konten situs — edit di sini
│   ├── styles/
│   │   ├── global.css             # Tokens + @theme bridge
│   │   └── utilities.css          # @utility atmosphere/motif classes
│   └── assets/                    # Source images (auto-optimized)
│       ├── images/{project}/display/     # Screenshot aplikasi
│       └── images/{project}/instrumen/   # Chart & diagram evaluasi
├── scripts/prepare_assets.py      # Asset pipeline (trim/resize PDF crops)
└── astro.config.mjs               # Static output + image optimization settings
```

> 💡 **Semua konten** (teks proyek, metrik, slide, stack) terpusat di `src/data/portfolio.ts` — satu file untuk mengubah seluruh isi situs.

---

## 🚀 Cara Menjalankan

```bash
# 1. Clone repository
git clone https://github.com/ecHZee/portofolio-web.git
cd portofolio-web

# 2. Install dependencies
npm install

# 3. Jalankan dev server (dengan hot reload)
npm run dev
# → http://localhost:4321

# 4. Build untuk produksi (static output)
npm run build
# → output di dist/

# 5. Preview hasil build
npm run preview
```

---

## ☁️ Deployment

Output bersifat **statis** (`dist/`) — bisa di-deploy ke mana saja:

| Platform | Cara |
|---|---|
| **Vercel** ⭐ | Import repo → framework otomatis terdeteksi sebagai Astro → Deploy |
| Netlify | Build command `npm run build`, publish directory `dist` |
| GitHub Pages | Push branch `gh-pages` dari output `dist/` |
| Cloudflare Pages | Framework preset: Astro |

> Situs ini di-deploy di **Vercel** dengan auto-deploy setiap push ke branch `main`.

---

## 📝 Catatan Konten

- **Angka terverifikasi** terhadap dokumen PI & skripsi — semua metrik yang ditampilkan dapat dipertanggungjawabkan.
- **TadabburLens:** 45.308 citra · 29 kelas · 98,41% val accuracy · 88,57% UAT.
- **YoLiYo Mentai:** Proyek tim PPL untuk klien UMKM nyata — dipublikasikan **dengan izin tim**. Kredensial apa pun tidak pernah ditampilkan.
- **TashkiFlow:** CER 13,79% / WER 23,15% / DER 25,75% — outlier tulisan tangan 40,52% CER dilaporkan secara jujur.
- Screenshot TashkiFlow: tangkapan layar aplikasi asli (WhatsApp, 18 Juli 2026).

---

## 📫 Kontak

| Channel | Link |
|---|---|
| GitHub | [github.com/ecHZee](https://github.com/ecHZee) |
| LinkedIn | [linkedin.com/in/hanifzhfran](https://linkedin.com/in/hanifzhfran/) |
| Email | [hz.sutisna2042@gmail.com](mailto:hz.sutisna2042@gmail.com) |

---

## 📄 Lisensi

Project ini dilisensikan di bawah **MIT License** — lihat file [LICENSE](LICENSE) untuk detail.

---

<div align="center">

**Built with ☕ and honest metrics.**

*— Hanif M. Z. Sutisna, 2026*

</div>
