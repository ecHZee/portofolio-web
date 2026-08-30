# web-portoo — Hanif M. Z. Sutisna Portfolio

Personal portfolio site — **Astro 5 (static)** port of the Lovable/TanStack Start design (`../portfolio-main`).
Design system kept 1:1 (tokens, fonts, atmosphere); content enriched from the
`PORTFOLIO_VISUAL_EVIDENCE_AUDIT_FINAL.md` audit.

## Run

```bash
npm install
npm run dev        # dev server (Astro)
npm run build      # static build -> dist/
npm run preview    # serve dist/
```

## Structure

```
src/
  pages/index.astro        # single-page assembly
  layouts/Layout.astro     # head, fonts, global scripts (reveal/nav/notes)
  components/
    Atmosphere.astro       # fixed lab layers (grid, glow, nodes, glyphs)
    Nav.astro              # sticky nav + active-section highlight
    Hero.astro             # CASE header + portrait
    Work.astro             # CASE 01–03 entries
    Metrics.astro          # metric display block
    Evidence.astro         # phone / screen / panel evidence frames
    About.astro            # LOG / 002 research context
    Contact.astro          # LOG / 003 channels
  data/portfolio.ts        # ALL site content — edit here
  styles/global.css        # tokens + @theme bridge
  styles/utilities.css     # @utility atmosphere/motif classes
  assets/                  # source images (auto-optimized by astro:assets)
scripts/prepare_assets.py  # asset pipeline (trim/resize PDF crops, copy WA shots)
```

## Content sources

- Numbers fact-checked against the PI & skripsi documents (see audit MD).
- TadabburLens: 45,308 images · 29 classes · 98.41% val acc · 88.57% UAT.
- YoLiYo Mentai: Full-Stack Developer, team project (PPL) for a real MSME client —
  published with team permission. No credentials displayed, ever.
- TashkiFlow: CER 13.79% / WER 23.15% / DER 25.75%, handwritten outlier 40.52% CER.
- TashkiFlow phone captures: real app screenshots (WhatsApp, 2026-07-18).

## Deploy

Static output — deploy `dist/` to GitHub Pages / Vercel / Netlify / Cloudflare Pages.
