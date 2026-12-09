"""Generate pieces/columbian-foodways.html with embedded Natural Earth 1:10m SVG data."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJ = Path(__file__).resolve().parent
MAP_JSON = (PROJ / "world_map_data.json").read_text(encoding="utf-8")
OUT_HTML = ROOT / "pieces" / "columbian-foodways.html"

HTML_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Your “Pure” National Cuisine Has Been Multicultural the Whole Time — Columbian Exchange Foodways</title>
<meta name="description" content="An illustrated geographic essay tracing how post-1492 crops remade the kitchens of Ireland, Italy, West Africa, India, and Thailand—and what people actually ate before they arrived.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,600&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<style>
  :root {
    --paper: #F4ECD8;
    --paper-card: #FAF4E6;
    --paper-deep: #E8DEC3;
    --ink: #1F1912;
    --ink-soft: #4A3E31;
    --forest: #1C4A33;
    --vermilion: #942B1A;
    --seal: #8C2017;
    --saffron: #82440A;
    --sea: #D8E2DE;
    --land: #E8DFC5;
    --land-hi: #D8CCA9;
    --rule: #9E8E72;
    --rule-light: #CFC2A7;
    --serif: 'EB Garamond', Georgia, 'Times New Roman', serif;
    --sans: 'Source Sans 3', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  }

  * { box-sizing: border-box; }
  html { scroll-behavior: smooth; }
  @media (prefers-reduced-motion: reduce) {
    html { scroll-behavior: auto; }
    *, *::before, *::after { transition-duration: 0.01ms !important; animation-duration: 0.01ms !important; }
  }

  body {
    margin: 0;
    background: var(--paper);
    color: var(--ink);
    font-family: var(--serif);
    font-size: 19px;
    line-height: 1.62;
    position: relative;
  }

  /* Subtle physical rag-paper fiber grain overlay */
  .paper-grain {
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 999;
    opacity: 0.04;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.82' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='180' height='180' filter='url(%23n)' opacity='1'/%3E%3C/svg%3E");
  }

  /* Sticky Voyage Navigation & Reading Progress Rail */
  .voyage-rail {
    position: sticky;
    top: 0;
    z-index: 900;
    background: rgba(244, 236, 216, 0.96);
    backdrop-filter: blur(6px);
    border-bottom: 1.5px solid var(--ink);
    font-family: var(--sans);
  }
  .voyage-inner {
    max-width: 1120px;
    margin: 0 auto;
    padding: 8px 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 14px;
    overflow-x: auto;
    scrollbar-width: none;
  }
  .voyage-inner::-webkit-scrollbar { display: none; }
  .voyage-brand {
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--forest);
    white-space: nowrap;
  }
  .voyage-links {
    display: flex;
    gap: 6px;
    align-items: center;
    flex-wrap: nowrap;
  }
  .voyage-links a {
    text-decoration: none;
    color: var(--ink-soft);
    font-size: 12.5px;
    font-weight: 600;
    padding: 4px 9px;
    border: 1px solid transparent;
    white-space: nowrap;
    transition: color 0.15s ease, background 0.15s ease, border-color 0.15s ease;
  }
  .voyage-links a:hover { color: var(--ink); border-color: var(--rule); }
  .voyage-links a.active {
    background: var(--vermilion);
    border-color: var(--vermilion);
    color: #FFF9EE;
  }
  .voyage-progress-track {
    height: 3px;
    background: rgba(31, 25, 18, 0.12);
    width: 100%;
  }
  .voyage-progress-bar {
    height: 100%;
    width: 0%;
    background: var(--vermilion);
    transition: width 0.08s linear;
  }

  /* Full-Bleed Alternating Expedition Bands */
  .band {
    width: 100%;
    padding: 48px 24px 56px;
    position: relative;
    border-bottom: 1px solid var(--rule);
  }
  .band.paper {
    background: radial-gradient(ellipse at top, #F7F0DE 0%, var(--paper) 75%, #EDE2C8 100%);
  }
  .band.alt {
    background: #EAE0C8;
  }
  .band-inner {
    max-width: 1120px;
    margin: 0 auto;
    position: relative;
  }
  .band-inner::before, .band-inner::after {
    content: "✦";
    position: absolute;
    font-size: 13px;
    color: var(--saffron);
    line-height: 1;
    top: -18px;
  }
  .band-inner::before { left: 0; }
  .band-inner::after { right: 0; }

  /* Typography & Editorial Hierarchy */
  .kicker {
    font-family: var(--sans);
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: var(--forest);
  }
  .plate-num {
    font-family: var(--serif);
    font-style: italic;
    font-size: 16px;
    font-weight: 600;
    color: var(--saffron);
  }
  .folio-topbar {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    flex-wrap: wrap;
    gap: 8px;
    border-bottom: 1.5px solid var(--ink);
    padding-bottom: 10px;
    margin-bottom: 24px;
  }

  h1 {
    font-size: clamp(36px, 5.2vw, 58px);
    line-height: 1.04;
    font-weight: 700;
    text-align: center;
    margin: 0 auto 14px;
    max-width: 18ch;
    letter-spacing: -0.01em;
  }
  h1 em { color: var(--vermilion); font-style: italic; }

  .lede {
    font-size: 21px;
    line-height: 1.52;
    color: var(--ink-soft);
    max-width: 64ch;
    margin: 0 auto 26px;
    text-align: center;
  }

  h2 {
    font-size: clamp(27px, 3.6vw, 38px);
    line-height: 1.12;
    font-weight: 700;
    margin: 6px 0 10px;
    color: var(--ink);
  }
  h2 em { color: var(--vermilion); font-style: italic; }
  h3 {
    font-size: 22px;
    line-height: 1.25;
    margin: 0 0 8px;
    font-weight: 700;
  }
  p { margin: 0 0 14px; }
  .prose-col { max-width: 68ch; }

  section.plate {
    margin-top: 0;
    padding-top: 0;
    border-top: 0;
    position: relative;
  }
  .plate-head {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    flex-wrap: wrap;
    gap: 10px;
    margin-bottom: 10px;
    padding-bottom: 8px;
    border-bottom: 1.5px solid var(--ink);
  }

  /* Botanical Specimen Triptych with Archival Plates */
  .triptych {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 14px;
    margin: 0 0 24px;
  }
  .specimen {
    border: 1px solid var(--ink);
    background: var(--paper-card);
    padding: 12px 14px;
    display: grid;
    grid-template-columns: 68px 1fr;
    gap: 13px;
    align-items: center;
    box-shadow: inset 0 0 0 3px var(--paper-card), inset 0 0 0 4px var(--rule-light);
  }
  .specimen img {
    width: 68px;
    height: 88px;
    object-fit: cover;
    display: block;
    border: 1px solid var(--rule);
    background: #EFE7D1;
  }
  .specimen .latin {
    font-style: italic;
    font-size: 13.5px;
    color: var(--forest);
    font-weight: 600;
  }
  .specimen strong { display: block; font-size: 18px; line-height: 1.2; margin: 1px 0 3px; }
  .specimen span { font-family: var(--sans); font-size: 13px; line-height: 1.38; color: var(--ink-soft); display: block; }

  /* Interactive Atlas Stage */
  .atlas-box {
    border: 2px solid var(--ink);
    background: var(--paper-card);
    padding: 4px;
    margin-bottom: 18px;
  }
  .atlas-controls {
    background: var(--paper-deep);
    border-bottom: 1px solid var(--rule);
    padding: 10px 14px;
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    align-items: center;
    justify-content: space-between;
    font-family: var(--sans);
  }
  .route-btn-group { display: flex; flex-wrap: wrap; gap: 7px; align-items: center; }
  .route-btn {
    font-family: var(--sans);
    font-size: 13px;
    font-weight: 600;
    padding: 6px 12px;
    background: var(--paper-card);
    color: var(--ink);
    border: 1px solid var(--rule);
    cursor: pointer;
  }
  .route-btn:hover { border-color: var(--ink); }
  .route-btn.active {
    background: var(--vermilion);
    border-color: var(--vermilion);
    color: #FFF9EE;
  }
  .action-btn {
    font-family: var(--sans);
    font-size: 12.5px;
    font-weight: 700;
    padding: 6px 11px;
    background: var(--ink);
    color: var(--paper-card);
    border: 1px solid var(--ink);
    cursor: pointer;
  }
  .action-btn.ghost {
    background: transparent;
    color: var(--ink);
  }
  .atlas-viewport {
    position: relative;
    background: var(--sea);
    border: 1px solid var(--rule);
    overflow: hidden;
  }
  .atlas-viewport::after {
    content: "";
    position: absolute;
    inset: 0;
    pointer-events: none;
    box-shadow: inset 0 0 44px rgba(31, 25, 18, 0.24);
  }
  .atlas-viewport svg {
    width: 100%;
    height: auto;
    display: block;
    aspect-ratio: 2 / 1;
    transform-origin: 50% 62%;
    transition: transform 0.75s cubic-bezier(0.22, 1, 0.36, 1);
    will-change: transform;
  }
  .atlas-viewport.flying svg {
    transform: perspective(900px) rotateX(15deg) scale(1.09);
  }
  #secondaryRoutesLayer {
    transition: opacity 0.6s ease;
  }
  .atlas-caption-bar {
    background: var(--paper-deep);
    border-top: 1px solid var(--rule);
    padding: 12px 16px;
    display: grid;
    grid-template-columns: 1fr auto;
    gap: 16px;
    align-items: center;
    font-family: var(--sans);
    font-size: 14px;
  }
  .atlas-caption-bar strong { color: var(--vermilion); text-transform: uppercase; letter-spacing: 0.08em; font-size: 11.5px; display: block; margin-bottom: 2px; }
  .atlas-legend {
    display: flex;
    gap: 14px;
    flex-wrap: wrap;
    font-size: 12.5px;
    font-weight: 600;
    color: var(--ink);
  }
  .atlas-legend span { display: inline-flex; align-items: center; gap: 5px; }

  /* Full-Viewport Dark-Ink Dramatic Toll Interlude */
  .band.toll-band {
    background: radial-gradient(circle at 50% 42%, #251E18 0%, #161310 68%, #0E0C0A 100%);
    color: #F5EFE2;
    min-height: 82vh;
    display: flex;
    align-items: center;
    padding: 72px 24px;
    border-top: 2px solid #2C241B;
    border-bottom: 2px solid #2C241B;
  }
  .toll-band .band-inner::before, .toll-band .band-inner::after {
    color: #D8B26E;
  }
  .toll-head {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    flex-wrap: wrap;
    gap: 10px;
    border-bottom: 1px solid rgba(216, 178, 110, 0.35);
    padding-bottom: 10px;
    margin-bottom: 22px;
  }
  .toll-kicker {
    font-family: var(--sans);
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: #D8B26E;
  }
  .toll-plate-num {
    font-family: var(--serif);
    font-style: italic;
    font-size: 16px;
    font-weight: 600;
    color: #D8B26E;
  }
  .toll-band h2 {
    color: #F5EFE2;
    font-size: clamp(32px, 4.5vw, 50px);
    max-width: 24ch;
    margin: 0 0 16px;
  }
  .toll-lede {
    font-size: 20px;
    line-height: 1.56;
    color: #E6DCC6;
    max-width: 68ch;
    margin-bottom: 34px;
  }
  .toll-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 28px;
    margin-bottom: 28px;
  }
  .toll-stat {
    border-left: 3px solid #D8B26E;
    padding: 6px 0 6px 20px;
  }
  .toll-stat .big {
    font-size: clamp(28px, 3.2vw, 38px);
    font-weight: 700;
    line-height: 1.12;
    color: #E06B58;
    margin-bottom: 8px;
  }
  .toll-stat p {
    font-family: var(--sans);
    font-size: 15px;
    line-height: 1.52;
    color: #E6DCC6;
    margin: 0;
  }
  .reverse-strip {
    background: rgba(255, 248, 232, 0.06);
    border: 1px solid rgba(216, 178, 110, 0.35);
    padding: 18px 22px;
  }
  .reverse-strip .rev-label {
    font-family: var(--sans);
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #D8B26E;
    display: block;
    margin-bottom: 5px;
  }
  .reverse-strip p {
    font-family: var(--sans);
    font-size: 15px;
    line-height: 1.5;
    color: #F5EFE2;
    margin: 0;
  }

  /* Sumptuous Before & After Dish Photo Diptychs */
  .photo-diptych {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 18px;
    margin: 20px 0 24px;
  }
  .dish-card {
    margin: 0;
    background: var(--paper-card);
    border: 1px solid var(--ink);
    padding: 7px;
    box-shadow: 0 6px 18px rgba(31, 25, 18, 0.1);
  }
  .dish-media {
    position: relative;
    aspect-ratio: 16 / 10;
    overflow: hidden;
    background: #231C15;
    border: 1px solid var(--rule);
  }
  .dish-media img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
  }
  .dish-badge {
    position: absolute;
    top: 10px;
    left: 10px;
    padding: 4px 10px;
    font-family: var(--sans);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.11em;
    text-transform: uppercase;
    color: #FAF4E6;
    background: var(--forest);
    border: 1px solid rgba(250, 244, 230, 0.45);
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.35);
  }
  .dish-badge.after {
    background: var(--vermilion);
  }
  .dish-card figcaption {
    padding: 9px 6px 4px;
    font-family: var(--sans);
    font-size: 13.5px;
    line-height: 1.42;
    color: var(--ink-soft);
  }
  .dish-card figcaption strong {
    color: var(--ink);
  }

  /* Grids, Cards & Ledgers */
  .two-col {
    display: grid;
    grid-template-columns: 1.15fr 1fr;
    gap: 24px;
    align-items: start;
    margin: 18px 0;
  }
  .three-col {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    margin: 18px 0;
  }
  .ledger-box {
    border: 1px solid var(--ink);
    background: var(--paper-card);
    padding: 18px 20px;
    box-shadow: inset 0 0 0 3px var(--paper-card), inset 0 0 0 4px var(--rule-light);
  }
  .ledger-box h4 {
    font-family: var(--sans);
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--forest);
    margin: 0 0 10px;
  }
  .ledger-box.accent-top { border-top: 4px solid var(--vermilion); }

  /* Before / After Kitchen Plate */
  .before-after {
    display: grid;
    grid-template-columns: 1fr 1fr;
    border: 1px solid var(--ink);
    background: var(--paper-card);
    margin: 18px 0;
  }
  .ba-half { padding: 16px 20px; }
  .ba-half:first-child { border-right: 1px solid var(--rule); background: #EFE6CF; }
  .ba-label {
    font-family: var(--sans);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 6px;
    display: block;
  }
  .ba-half ul { margin: 8px 0 0 18px; padding: 0; font-size: 16.5px; }
  .ba-half li { margin-bottom: 5px; }

  /* Zero-Baseline Horizontal Bars */
  .bar-chart { margin: 12px 0; font-family: var(--sans); }
  .bar-row {
    display: grid;
    grid-template-columns: 175px 1fr;
    gap: 12px;
    align-items: center;
    margin-bottom: 10px;
  }
  .bar-lbl strong { display: block; font-size: 13.5px; color: var(--ink); }
  .bar-lbl span { font-size: 12px; color: var(--ink-soft); }
  .bar-track {
    background: var(--paper-deep);
    height: 24px;
    border-left: 2px solid var(--ink);
    position: relative;
  }
  .bar-fill { height: 100%; background: var(--forest); }
  .bar-fill.hot { background: var(--vermilion); }
  .bar-fill.ochre { background: var(--saffron); }
  .bar-range {
    position: absolute;
    top: 3px;
    height: 18px;
    border: 1.5px dashed var(--saffron);
    background: repeating-linear-gradient(45deg, rgba(130,68,10,0.22), rgba(130,68,10,0.22) 3px, transparent 3px, transparent 6px);
  }
  .bar-val {
    position: absolute;
    top: 3px;
    font-size: 12.5px;
    font-weight: 700;
    white-space: nowrap;
  }

  /* Wax-Seal Myth-Check Badge (T10) */
  .myth-check {
    margin: 18px 0;
    border: 1.5px solid var(--seal);
    background: #F9EFE9;
    padding: 13px 16px;
    display: grid;
    grid-template-columns: auto 1fr;
    gap: 14px;
    align-items: start;
    font-family: var(--sans);
  }
  .wax-seal {
    background: var(--seal);
    color: #FFF7EB;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    padding: 6px 10px;
    border: 2px dashed #E8BFB8;
    white-space: nowrap;
  }
  .myth-check p { margin: 0; font-size: 14px; line-height: 1.46; color: var(--ink); }

  /* Marginalia Drill-Downs (T15) */
  details.marginalia {
    margin: 12px 0;
    border-left: 3px solid var(--forest);
    background: rgba(232, 222, 195, 0.45);
    padding: 9px 14px;
    font-family: var(--sans);
    font-size: 14px;
  }
  details.marginalia summary {
    cursor: pointer;
    font-weight: 700;
    color: var(--forest);
  }
  details.marginalia p { margin: 8px 0 0; line-height: 1.48; color: var(--ink-soft); }

  /* Timeline Ladder */
  .timeline {
    border-left: 2px solid var(--ink);
    margin: 14px 0 14px 8px;
    padding-left: 18px;
  }
  .tl-item { position: relative; margin-bottom: 13px; }
  .tl-item::before {
    content: "";
    position: absolute;
    left: -24px;
    top: 7px;
    width: 10px;
    height: 10px;
    background: var(--vermilion);
    border: 1.5px solid var(--paper-card);
  }
  .tl-date {
    font-family: var(--sans);
    font-size: 12.5px;
    font-weight: 700;
    color: var(--vermilion);
    letter-spacing: 0.04em;
  }
  .tl-item p { margin: 2px 0 0; font-size: 16.5px; }

  /* Callout Strip & Unit Note */
  .unit-note {
    font-family: var(--sans);
    font-size: 13px;
    line-height: 1.45;
    color: var(--ink-soft);
    border: 1px dashed var(--rule);
    background: var(--paper);
    padding: 10px 13px;
    margin-top: 10px;
  }
  .big-callout {
    font-size: 40px;
    font-weight: 700;
    line-height: 1;
    color: var(--forest);
    margin-bottom: 6px;
  }

  /* Data Table */
  table.folio-table {
    width: 100%;
    border-collapse: collapse;
    font-family: var(--sans);
    font-size: 13.5px;
    margin: 12px 0;
  }
  table.folio-table th, table.folio-table td {
    text-align: left;
    padding: 8px 10px;
    border-bottom: 1px solid var(--rule-light);
    vertical-align: top;
  }
  table.folio-table th {
    border-bottom: 2px solid var(--ink);
    font-size: 11.5px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--forest);
  }

  /* Sources Section */
  .sources-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 24px;
    font-family: var(--sans);
    font-size: 13.5px;
    line-height: 1.5;
  }
  .sources-grid ul { margin: 8px 0 0 18px; padding: 0; }
  .sources-grid li { margin-bottom: 5px; }

  .sr-only {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    border: 0;
  }

  @media (max-width: 860px) {
    .voyage-inner { padding: 8px 14px; }
    .band { padding: 34px 16px 42px; }
    .band.toll-band { padding: 52px 16px; min-height: auto; }
    .triptych, .toll-grid, .photo-diptych, .two-col, .three-col, .before-after, .sources-grid {
      grid-template-columns: 1fr;
    }
    .ba-half:first-child { border-right: 0; border-bottom: 1px solid var(--rule); }
    .bar-row { grid-template-columns: 1fr; gap: 4px; }
    .bar-val { font-size: 11.5px; white-space: normal; line-height: 1.15; right: 4px; }
    .bar-track { min-height: 26px; height: auto; padding-bottom: 2px; }
    .bar-fill { min-height: 24px; }
    table.folio-table { font-size: 11.5px; table-layout: auto; }
    table.folio-table th { font-size: 10px; letter-spacing: 0.03em; padding: 6px 5px; white-space: normal; }
    table.folio-table td { padding: 6px 5px; overflow-wrap: break-word; }
    .atlas-caption-bar { grid-template-columns: 1fr; }
    .myth-check { grid-template-columns: 1fr; gap: 8px; }
  }

  @media (prefers-reduced-motion: reduce) {
    .atlas-viewport svg, .atlas-viewport.flying svg {
      transform: none;
      transition: none;
    }
  }

  @media print {
    body { background: #FFF; font-size: 11pt; }
    .paper-grain, .voyage-rail { display: none; }
    .band, .band.toll-band { background: #FFF !important; color: #000 !important; min-height: auto; padding: 18pt 0; border-bottom: 1px solid #000; }
    .toll-band h2, .toll-lede, .toll-stat p, .reverse-strip p { color: #000 !important; }
    .toll-stat .big, .toll-kicker, .toll-plate-num, .reverse-strip .rev-label { color: #333 !important; }
    .atlas-controls, .action-btn { display: none; }
    .atlas-viewport svg, .atlas-viewport.flying svg { transform: none; }
    section.plate { break-inside: avoid-page; }
    .ledger-box, .myth-check, .before-after, .dish-card { break-inside: avoid; }
  }
</style>
</head>
<body>
<div class="paper-grain" aria-hidden="true"></div>

<nav class="voyage-rail" aria-label="Chapter progress">
  <div class="voyage-inner">
    <span class="voyage-brand">ProofEr · After 1492</span>
    <div class="voyage-links">
      <a href="#hero" class="active">Atlas</a>
      <a href="#toll">The Toll</a>
      <a href="#sweep">Sweep</a>
      <a href="#ireland">Ireland</a>
      <a href="#italy">Italy</a>
      <a href="#west-africa">West Africa</a>
      <a href="#india">India</a>
      <a href="#thailand">Thailand</a>
      <a href="#sources">Sources</a>
    </div>
  </div>
  <div class="voyage-progress-track"><div class="voyage-progress-bar" id="voyageProgress"></div></div>
</nav>

<div class="band paper" id="hero">
  <div class="band-inner">

    <header class="folio-topbar">
      <span class="kicker">ProofEr · Geographic Foodways Atlas</span>
      <span class="plate-num">Folio I · Old World Kitchens Before &amp; After 1492</span>
    </header>

    <h1>Your “pure” national cuisine has been <em>multicultural</em> the whole time.</h1>
    <p class="lede">
      Before 1492, Ireland lived on oats and fermented dairy; Italy layered pasta with butter, cheese, and cinnamon; West Africa seasoned stews with grains of paradise; India leaned on black pepper and sour tamarind; and Thailand burned with peppercorns, galangal, and prickly ash. Every “timeless” national icon below arrived by boat.
    </p>

    <!-- Botanical Specimen Triptych (PD Archival Plates) -->
    <div class="triptych" aria-label="Three flagship New World crops">
      <div class="specimen">
        <img src="assets/columbian-foodways/plate-potato.jpg" alt="16th–17th century Rijksmuseum botanical watercolor of Solanum tuberosum (potato plant)" loading="eager">
        <div>
          <span class="latin">Solanum tuberosum</span>
          <strong>Andean Potato</strong>
          <span>High Andes (~8000–5000 BCE) → Canary Islands 1567 → Seville 1573 → Ireland c. 1588–1606.</span>
        </div>
      </div>

      <div class="specimen">
        <img src="assets/columbian-foodways/plate-tomato.jpg" alt="19th-century Wellcome Collection chromolithograph of Solanum lycopersicum (tomatoes)" loading="eager">
        <div>
          <span class="latin">Solanum lycopersicum</span>
          <strong>Tomato</strong>
          <span>Wild Peru/Ecuador, dom. Mesoamerica → Mattioli 1544 (<em>pomi d'oro</em>) → Cavalcanti pasta sauce 1839.</span>
        </div>
      </div>

      <div class="specimen">
        <img src="assets/columbian-foodways/plate-chili.jpg" alt="1897 Köhler's Medizinal-Pflanzen botanical plate of Capsicum annuum (chili pepper)" loading="eager">
        <div>
          <span class="latin">Capsicum spp.</span>
          <strong>Chili Pepper</strong>
          <span>Meso/S. America (~6,000–8,000 BP) → Goa 1510* / 1580s → Ayutthaya 1516* / 1854.</span>
        </div>
      </div>
    </div>

    <!-- PLATE 1: ANIMATED FLY-OVER EXPEDITION ATLAS -->
    <div class="atlas-box" id="atlas">
      <div class="atlas-controls">
        <div class="route-btn-group" role="tablist" aria-label="Select crop maritime fly-over route">
          <button class="route-btn active" data-route="chili" role="tab" aria-selected="true">1 · Chili → Goa &amp; Thailand</button>
          <button class="route-btn" data-route="potato" role="tab" aria-selected="false">2 · Potato → Ireland</button>
          <button class="route-btn" data-route="tomato" role="tab" aria-selected="false">3 · Tomato → Italy</button>
          <button class="route-btn" data-route="africa" role="tab" aria-selected="false">4 · Maize &amp; Cassava → West Africa</button>
        </div>
        <div class="route-btn-group">
          <button class="action-btn" id="replayBtn" type="button">▶ Replay Fly-Over</button>
          <button class="action-btn ghost" id="resetViewBtn" type="button">Full Atlas</button>
        </div>
      </div>

      <div class="atlas-viewport">
        <svg id="flyoverSvg" viewBox="0 0 1200 600" role="img" aria-labelledby="atlasTitle atlasDesc">
          <title id="atlasTitle">Animated maritime fly-over atlas of Columbian Exchange crops</title>
          <desc id="atlasDesc">Interactive world map built from Natural Earth 1:10m country boundaries tracing the sea voyages of chilies, potatoes, tomatoes, maize, cassava, and sweet potatoes from the Americas to Ireland, Italy, West Africa, India, Thailand, and China.</desc>
          <defs>
            <marker id="compassArrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6">
              <path d="M5,0 L7,5 L5,10 L3,5 Z" fill="#82440A"/>
            </marker>
          </defs>
          <rect x="0" y="0" width="1200" height="600" fill="#D8E2DE"/>
          <g id="graticuleLayer" fill="none" stroke="#B6C5BF" stroke-width="0.65" stroke-dasharray="3 3"></g>
          <!-- Subtle compass rose in South Atlantic -->
          <g transform="translate(462,482)" opacity="0.55" stroke="#5A4D3B" fill="none">
            <circle cx="0" cy="0" r="24" stroke-width="0.9"/>
            <circle cx="0" cy="0" r="18" stroke-width="0.6" stroke-dasharray="2 2"/>
            <path d="M0,-28 L4,-4 L28,0 L4,4 L0,28 L-4,4 L-28,0 L-4,-4 Z" fill="#F4ECD8" stroke-width="0.9"/>
            <path d="M0,-28 L4,-4 L0,0 Z" fill="#942B1A" stroke="none"/>
            <text x="-3.5" y="-31" fill="#1F1912" stroke="none" font-family="sans-serif" font-size="9" font-weight="700">N</text>
          </g>
          <g id="countriesLayer"></g>
          <g id="secondaryRoutesLayer"></g>
          <g id="activeRouteLayer"></g>
          <g id="pinsLayer"></g>
        </svg>
      </div>

      <div class="atlas-caption-bar">
        <div>
          <strong id="routeKicker">Route 1 · The Carreira da Índia Chili Run</strong>
          <span id="routeSummary">Portuguese networks opened Goa (1510*) and Malacca (1511*) and signed treaties with Ayutthaya by 1516*; by the 19th century, New World <em>Capsicum</em> had become so central to Siamese cooking that it claimed the word <em>phrik</em> outright.</span>
          <span id="routeStops" style="display:block;margin-top:5px;font-size:12.5px;color:var(--ink-soft);"><strong>Stops:</strong> Mesoamerica (~6,000–8,000 BP) → Lisbon (c. 1493–1500s) → Elmina (1500s) → Cape of Good Hope → Goa (1510* / 1580s) → Malacca (1511*) → Ayutthaya (1516* / 1854) · <em>Pacific branch:</em> Acapulco → Manila (1565) → Fujian (1593)</span>
        </div>
        <div class="atlas-legend" aria-label="Map symbol key">
          <span><svg width="11" height="11" viewBox="0 0 11 11"><rect x="1" y="1" width="9" height="9" fill="#1F1912"/></svg>Origin</span>
          <span><svg width="12" height="12" viewBox="0 0 12 12"><polygon points="6,0 12,6 6,12 0,6" fill="#D49B1A" stroke="#1F1912" stroke-width="1"/></svg>Port Junction</span>
          <span><svg width="13" height="13" viewBox="0 0 13 13"><circle cx="6.5" cy="6.5" r="5.5" fill="none" stroke="#942B1A" stroke-width="1.5"/><circle cx="6.5" cy="6.5" r="3" fill="#942B1A"/></svg>Destination</span>
          <span><svg width="20" height="8" viewBox="0 0 20 8"><line x1="0" y1="4" x2="20" y2="4" stroke="#82440A" stroke-width="2" stroke-dasharray="4 3"/></svg>Pacific Galleon / Branch</span>
        </div>
      </div>
    </div><!-- /.atlas-box -->

  </div>
</div><!-- /.band#hero -->

<!-- BAND 2: FULL-VIEWPORT DARK-INK DRAMATIC TOLL INTERLUDE -->
<section class="band toll-band" id="toll" aria-label="Human cost of the Columbian Exchange and reverse Old-to-New crop flow">
  <div class="band-inner">
    <div class="toll-head">
      <span class="toll-kicker">Before We Talk About Dinner · The Price of the Crossing</span>
      <span class="toll-plate-num">Folio II · The Human Toll</span>
    </div>
    <h2>Those ships never carried seeds alone.</h2>
    <p class="toll-lede">
      Tracing how a chili pepper reached Bangkok or a potato reached County Cork is an astonishing culinary detective story—yet the same oceanic circuits triggered the largest demographic catastrophe in human history and forcibly tore millions of Africans across the Atlantic in chains.
    </p>

    <div class="toll-grid">
      <div class="toll-stat">
        <div class="big">~54–60.5M → 80%–95% loss</div>
        <p><strong>Indigenous Americas collapse (1492–1650):</strong> Scholarly consensus places the 1492 hemisphere population around 53.9M–60.5M (wider estimates span 8M–112M+), falling roughly 80%–95% over 150 years from virgin-soil epidemics compounded by conquest and forced labor (Denevan 1992; Koch et al. 2019).</p>
      </div>
      <div class="toll-stat">
        <div class="big">12.52M embarked · 1.82M died at sea</div>
        <p><strong>Transatlantic slave trade (1501–1867):</strong> SlaveVoyages documents 12,521,337 Africans embarked and 10,702,656 disembarked (~14.5% Middle Passage mortality), excluding deaths during inland capture, coastal marches, and post-arrival "seasoning" (Eltis &amp; Richardson 2010).</p>
      </div>
    </div>

    <div class="reverse-strip">
      <span class="rev-label">Meanwhile · The Reverse Flow (Old World → New World)</span>
      <p><strong>Five Old World staples remade American landscapes:</strong> Sugarcane (Hispaniola 1493, Brazil 1532), wheat (1493, Mexico 1520s), cattle &amp; pigs (1493, Mexico 1521), rice (<em>O. sativa</em> &amp; African <em>O. glaberrima</em>, Brazil 1530s–50s, Carolina 1690s), and coffee (Suriname 1718, Brazil 1727).</p>
    </div>
  </div>
</section>

<!-- BAND 3: CONTINENTAL SWEEP -->
<section class="band paper plate" id="sweep">
  <div class="band-inner">
    <div class="plate-head">
      <span class="kicker">Plate I · Europe, Africa &amp; Asia Overview</span>
      <span class="plate-num">The Planetary Pantry Swap</span>
    </div>
      <h2>Roughly two-thirds of the world’s calories now come from somewhere else.</h2>
      <p class="prose-col">
        When Khoury and colleagues (2016) tracked 151 crops across 177 countries between 1961 and 2011, they found that <strong>65.8% (±1.8%)</strong> of national food-supply calories came from "foreign crops" domesticated outside the region where they are eaten—not all from the Americas, of course, since Old World wheat and rice also traveled globally, yet American staples account for astonishing regional pillars across Europe, Africa, and Asia.
      </p>

      <div class="three-col">
        <div class="ledger-box">
          <h4>Europe · Urban Fuel &amp; Paprika</h4>
          <div class="big-callout">25%–26%</div>
          <p style="font-size:16px;">Nunn &amp; Qian (2011) estimate the potato drove <strong>25%–26%</strong> of Old World population growth (12%–25% across specs) and <strong>27%–34%</strong> of urbanization growth from 1700–1900—heavily weighted toward Europe, though scholars caution industrialization also ran alongside it.</p>
          <p style="font-size:15.5px; color:var(--ink-soft); margin:0;">Further east, Hungarian records note Turkish red pepper in <strong>1569</strong> (Margit Széchy's garden), <em>paprika</em> in print by <strong>1724</strong>, and peasant grinding by <strong>1775</strong>; sweet non-pungent Szeged paprika only emerged in the <strong>1920s</strong>.</p>
        </div>

        <div class="ledger-box">
          <h4>Africa · Maize &amp; Cassava Belts</h4>
          <div class="big-callout">30%–55%</div>
          <p style="font-size:16px;">Maize provides <strong>&ge;30% of calories</strong> across wide swaths of Sub-Saharan Africa (<strong>30%–50%</strong> in East and Southern Africa), while cassava supplies <strong>30%–55% of daily calories</strong> in high-use Central and West African nations such as the DRC, Congo, Angola, and Mozambique.</p>
          <p style="font-size:15.5px; color:var(--ink-soft); margin:0;">Crucially, maize and peanuts swept West Africa in the <strong>1500s</strong>, whereas toxic bitter cassava and tomatoes waited centuries before conquering inland kitchens.</p>
        </div>

        <div class="ledger-box">
          <h4>Asia · Tubers &amp; Sichuan Heat</h4>
          <div class="big-callout">&gt;75%</div>
          <p style="font-size:16px;">Asia grows <strong>~45%–46%</strong> of the world’s potatoes, China alone grows <strong>51%–55%</strong> of global sweet potatoes, and Asia produces <strong>&gt;75%</strong> of green chilies (with India supplying <strong>~35%–48%</strong> of dry chilies). In Qing China (1776–1910), maize expanded hillside farming to lift population <strong>14%–19%</strong> without raising real wages.</p>
          <p style="font-size:15.5px; color:var(--ink-soft); margin:0;">In China, chilies appeared in Gao Lian (<strong>1591</strong>) as potted ornamentals, became a salt substitute in Guizhou (<strong>1671/1722</strong>), and entered Sichuan records in <strong>1749</strong>—fusing with native <em>huajiao</em>.</p>
        </div>
      </div>

      <div class="ledger-box" style="margin-top:16px;">
        <h4>Sorted Regional &amp; Global Crop Shares · Zero-Baseline (0%–100%)</h4>
        <div class="bar-chart">
          <div class="bar-row">
            <div class="bar-lbl"><strong>Asia · Green Chilies</strong><span>Share of world output (FAOSTAT)</span></div>
            <div class="bar-track"><div class="bar-fill hot" style="width:76%;"></div><span class="bar-val" style="left:8px; color:#FFF;">&gt;75% of world</span></div>
          </div>
          <div class="bar-row">
            <div class="bar-lbl"><strong>World · Foreign Crops*</strong><span>All non-local calories (Khoury 2016)</span></div>
            <div class="bar-track"><div class="bar-fill" style="width:65.8%;"></div><span class="bar-val" style="left:8px; color:#FFF;">65.8% (±1.8%)</span></div>
          </div>
          <div class="bar-row">
            <div class="bar-lbl"><strong>China · Sweet Potatoes</strong><span>Share of world output (FAOSTAT)</span></div>
            <div class="bar-track"><div class="bar-fill ochre" style="width:51%;"></div><div class="bar-range" style="left:51%; width:4%;"></div><span class="bar-val" style="left:8px; color:#FFF;">51%–55%</span></div>
          </div>
          <div class="bar-row">
            <div class="bar-lbl"><strong>DRC &amp; Congo · Cassava</strong><span>Share of daily calories (FAO)</span></div>
            <div class="bar-track"><div class="bar-fill" style="width:50%;"></div><div class="bar-range" style="left:50%; width:5%;"></div><span class="bar-val" style="left:8px; color:#FFF;">50%–55%</span></div>
          </div>
          <div class="bar-row">
            <div class="bar-lbl"><strong>Asia · White Potatoes</strong><span>Share of world output (FAOSTAT)</span></div>
            <div class="bar-track"><div class="bar-fill" style="width:45.5%;"></div><span class="bar-val" style="left:8px; color:#FFF;">~45%–46%</span></div>
          </div>
          <div class="bar-row">
            <div class="bar-lbl"><strong>India · Dry Chilies</strong><span>Share of world output (FAOSTAT)</span></div>
            <div class="bar-track"><div class="bar-fill hot" style="width:35%;"></div><div class="bar-range" style="left:35%; width:13%;"></div><span class="bar-val" style="left:8px; color:#FFF;">~35%–48%</span></div>
          </div>
          <div class="bar-row">
            <div class="bar-lbl"><strong>E. &amp; S. Africa · Maize</strong><span>Share of daily calories (FAO)</span></div>
            <div class="bar-track"><div class="bar-fill ochre" style="width:30%;"></div><div class="bar-range" style="left:30%; width:20%;"></div><span class="bar-val" style="left:8px; color:#FFF;">30%–50%</span></div>
          </div>
        </div>
        <div class="unit-note"><strong>*Scope note:</strong> Hatched extensions show documented range spans where FAOSTAT revisions or country brackets vary. Khoury et al.’s 65.8% (±1.8%) covers <em>all</em> non-local crop origins combined, not Americas-only crops.</div>
      </div>

      <div class="myth-check">
        <span class="wax-seal">Myth Checked</span>
        <p><strong>"Europe embraced New World crops immediately after 1492." — Debunked.</strong> While maize, squash, and beans entered Mediterranean and Ottoman farms quickly in the early 1500s, potatoes (Canaries c. 1562–67) and tomatoes (Italy 1544) met <strong>150 to 250 years</strong> of botanical suspicion and peasant resistance before famines and culinary reinvention turned them into staples.</p>
      </div>
  </div>
</section>

<!-- BAND 4: IRELAND BEFORE THE POTATO -->
<section class="band alt plate" id="ireland">
  <div class="band-inner">
    <div class="plate-head">
      <span class="kicker">Plate II · Spotlight 1 · Ireland</span>
      <span class="plate-num">Before &amp; After ~1590</span>
    </div>
    <h2>What did the Irish eat before potatoes? Oats, barley, and rivers of <em>bánbhia</em>.</h2>
    <p class="prose-col">
      English colonial writers like Gerald of Wales (c. 1188) and Fynes Moryson (1617) loved painting Gaelic Ireland as a wandering cattle camp devoid of farming; 7th- and 8th-century Old Irish law tracts prove otherwise. Pre-potato Ireland ran on a twin engine of <strong>tillage (oats and barley)</strong> and <strong><em>bánbhia</em> ("white meats")</strong>—fresh milk, buttermilk, whey, salted butter, aged cheeses, and Moryson’s prized sour curds (<em>bainne clabair</em>, anglicized as "bonaclabbe"). Live cattle were walking dairy banks too valuable to slaughter routinely for beef, save for feasts or wartime crisis bleeding; everyday kitchens paired griddle oatcakes and stirabout porridge with pork, mutton, kale (<em>cál</em>), dulse seaweed, salmon, and hazelnuts—while still enduring a tense summer lean stretch called <strong>"Hungry July"</strong> before the August harvest.
    </p>

    <div class="photo-diptych" aria-label="Before and after 1492 food comparison: Ireland">
      <figure class="dish-card">
        <div class="dish-media">
          <img src="assets/columbian-foodways/ireland-oats-dairy.jpg" alt="Editorial illustration of pre-potato Irish oat stirabout porridge, barley flatbreads, cultured butter, curds, and buttermilk" loading="eager">
          <span class="dish-badge">Before 1492</span>
        </div>
        <figcaption><strong>Oats, Barley &amp; <em>Bánbhia</em> ("White Meats"):</strong> Unbolted oat stirabout, griddle flatbreads, cultured butter, sour curds, and salted buttermilk. <em>(Editorial illustration)</em></figcaption>
      </figure>
      <figure class="dish-card">
        <div class="dish-media">
          <img src="assets/columbian-foodways/ireland-potatoes.jpg" alt="Close-up color photograph of a freshly halved Maris Piper potato on wood" loading="eager">
          <span class="dish-badge after">After ~1590</span>
        </div>
        <figcaption><strong>Andean Tubers Overtake the Acre:</strong> One statute acre yielded ~3× the calories of oats, letting ~3M people subsist almost solely on Lumper potatoes + buttermilk by 1841. <em>(Ben Harris / CC0)</em></figcaption>
      </figure>
    </div>

      <div class="before-after">
        <div class="ba-half">
          <span class="ba-label" style="color:var(--forest);">Before ~1590 · Oats, Kale &amp; White Meats</span>
          <ul>
            <li><strong>Grains:</strong> Oat stirabout, unbolted griddle oatcakes, barley; wheat for elites.</li>
            <li><strong><em>Bánbhia</em> dairy:</strong> Milk, buttermilk, butter, whey, curds (<em>bainne clabair</em>).</li>
            <li><strong>Greens, sea &amp; meat:</strong> Cultivated <em>cál</em> (cabbage/kale), watercress, dulse seaweed, salmon, eels, pork, mutton; beef mainly at feasts.</li>
          </ul>
        </div>
        <div class="ba-half">
          <span class="ba-label" style="color:var(--vermilion);">By 1845 · The Lumper Monoculture</span>
          <ul>
            <li><strong>Daily laborer ration:</strong> <strong>12–14 lb</strong> (5.4–6.4 kg) potatoes + <strong>3.5–4 pints</strong> buttermilk/day = <strong>~4,700–5,000 kcal</strong> &amp; <strong>~130–135 g</strong> protein.</li>
            <li><strong>Land efficiency:</strong> <strong>~3×</strong> (2×–4×) raw calories/acre vs. oats or wheat; oatmeal required <strong>4×–6×</strong> more land in practice.</li>
            <li><strong>Dependency (~1841):</strong> ~<strong>3 million people (35%–40%)</strong> lived almost exclusively on potatoes (~2.1M statute acres planted).</li>
          </ul>
        </div>
      </div>

      <div class="two-col">
        <div class="ledger-box">
          <h4>Irish Population Trajectory (1700–1851) · Zero Baseline</h4>
          <svg viewBox="0 0 520 230" role="img" aria-label="Line chart of Ireland's population rising from roughly 2.25 million in 1700 to 8,175,124 in 1841 then dropping to 6,552,385 in 1851">
            <!-- Zero-baseline grid -->
            <line x1="56" y1="20" x2="56" y2="190" stroke="#1F1912" stroke-width="1.5"/>
            <line x1="56" y1="190" x2="495" y2="190" stroke="#1F1912" stroke-width="1.5"/>
            <g stroke="#CFC2A7" stroke-width="0.8" stroke-dasharray="3 3">
              <line x1="56" y1="152" x2="495" y2="152"/>
              <line x1="56" y1="114" x2="495" y2="114"/>
              <line x1="56" y1="76" x2="495" y2="76"/>
              <line x1="56" y1="38" x2="495" y2="38"/>
            </g>
            <g fill="#4A3E31" font-family="sans-serif" font-size="11" text-anchor="end">
              <text x="50" y="194">0</text>
              <text x="50" y="156">2M</text>
              <text x="50" y="118">4M</text>
              <text x="50" y="80">6M</text>
              <text x="50" y="42">8M</text>
            </g>
            <!-- Uncertainty band for 1700-1800 hearth-tax reconstructions -->
            <polygon points="75,152 195,143 315,105 315,95 195,129 75,143" fill="#D8CCA9" opacity="0.7"/>
            <!-- Midline & Official Census 1821-1851 -->
            <polyline points="75,147 195,136 315,100" fill="none" stroke="#1C4A33" stroke-width="2.5" stroke-dasharray="5 3"/>
            <polyline points="315,100 368,61 408,42 448,35 486,65" fill="none" stroke="#942B1A" stroke-width="3"/>
            <g fill="#1F1912" font-family="sans-serif" font-size="10.5" text-anchor="middle">
              <text x="75" y="206">~1700</text>
              <text x="195" y="206">~1750</text>
              <text x="315" y="206">~1800</text>
              <text x="368" y="206">1821</text>
              <text x="408" y="206">1831</text>
              <text x="448" y="206">1841</text>
              <text x="486" y="206">1851</text>
            </g>
            <circle cx="448" cy="35" r="4.5" fill="#942B1A"/>
            <text x="436" y="25" fill="#942B1A" font-family="sans-serif" font-size="11.5" font-weight="700" text-anchor="middle">8.18M Peak (1841)</text>
            <circle cx="486" cy="65" r="4.5" fill="#1F1912"/>
            <text x="466" y="84" fill="#1F1912" font-family="sans-serif" font-size="11" font-weight="700" text-anchor="middle">6.55M</text>
            <text x="80" y="132" fill="#1C4A33" font-family="sans-serif" font-size="10.5">Shaded = hearth-tax range</text>
          </svg>
          <p style="font-family:var(--sans); font-size:13px; color:var(--ink-soft); margin:4px 0 0;">
            After the 1740–41 "Great Frost" famine (<em>Bliain an Áir</em>, ~300k–480k deaths), the Lumper potato enabled rapid subdivision of tiny plots—and set up catastrophic vulnerability when <em>Phytophthora infestans</em> struck in 1845: <strong>~1,000,000</strong> consensus excess deaths (scholarly range <strong>775,000–1,500,000</strong>, plus &gt;300k averted births) and <strong>~1.0–1.5M</strong> core-Famine emigrants (~2.1M over 1845–55).
          </p>
        </div>

        <div>
          <div class="ledger-box" style="margin-bottom:14px;">
            <h4>Why Potatoes Conquered Smallholder Plots</h4>
            <div class="bar-chart">
              <div class="bar-row" style="grid-template-columns:125px 1fr;">
                <div class="bar-lbl"><strong>Irish Potato</strong><span>~6–6.5 t/statute acre</span></div>
                <div class="bar-track"><div class="bar-fill hot" style="width:90%;"></div><span class="bar-val" style="left:8px; color:#FFF;">~3× calories/acre (2×–4×)</span></div>
              </div>
              <div class="bar-row" style="grid-template-columns:125px 1fr;">
                <div class="bar-lbl"><strong>Oats / Wheat</strong><span>Baseline grain</span></div>
                <div class="bar-track"><div class="bar-fill" style="width:30%;"></div><span class="bar-val" style="left:33%; color:var(--ink);">1× baseline (4×–6× land needed)</span></div>
              </div>
            </div>
            <div class="unit-note"><strong>Unit note:</strong> 1 hectare = ~2.47 statute acres. Pre-Famine rural poor relied on the watery, high-yielding <em>Lumper</em> cultivar (first documented in Clare in 1808).</div>
          </div>

          <div class="myth-check" style="margin:0;">
            <span class="wax-seal">Myth Checked</span>
            <p><strong>"Sir Walter Raleigh (or 1588 Armada wrecks) planted Ireland’s first potatoes at Youghal." — Debunked.</strong> The Raleigh story traces to Sir Robert Southwell’s 1693 hearsay and John Gerard’s 1597 Virginia-potato mix-up; Raleigh never visited Andean potato zones, and contemporary 16th-century proof is absent (Salaman 1949; Bourke 1993).</p>
          </div>
        </div>
      </div>
  </div>
</section>

<!-- BAND 5: ITALY BEFORE THE TOMATO -->
<section class="band paper plate" id="italy">
  <div class="band-inner">
    <div class="plate-head">
      <span class="kicker">Plate III · Spotlight 2 · Italy</span>
      <span class="plate-num">295 Years Without Red Sauce</span>
    </div>
    <h2>Before tomatoes, Italian pasta was sweet, spiced, and white—and pizza was slathered in lard.</h2>
    <p class="prose-col">
      Open a Renaissance Italian cookbook and you will think you wandered into the wrong century: in the Angevin court’s <em>Liber de Coquina</em> (c. 1304–1314), boiled pasta squares were layered with grated cheese and Eastern spices and speared with a wooden skewer; a century and a half later, Maestro Martino (c. 1464–1465) and papal chef Bartolomeo Scappi (1570) dressed pasta in <strong>butter, aged cheese, sugar, and cinnamon</strong>, while meats and fish wore <em>agrodolce</em> (sweet-and-sour), unripe-grape <em>agresto</em>, green herb <em>salsa verde</em>, or pounded garlic-almond-walnut emulsions. Early Neapolitan street pizza—<strong><em>pizza mastunicola</em></strong>—was white, topped with pork lard (<em>strutto</em>), sheep’s cheese, black pepper, and basil.
    </p>

    <div class="photo-diptych" aria-label="Before and after 1492 food comparison: Italy">
      <figure class="dish-card">
        <div class="dish-media">
          <img src="assets/columbian-foodways/italy-white-pasta.jpg" alt="Close-up photograph of glossy white pasta dressed solely in melted cheese emulsion and cracked black pepper" loading="eager">
          <span class="dish-badge">Before 1492</span>
        </div>
        <figcaption><strong>White Emulsions, Cheese &amp; Spice:</strong> Before red sauce, Italian pasta wore aged cheese, butter, sugar, cinnamon, and Old World pepper like modern <em>cacio e pepe</em>. <em>(Der Zahir / CC BY-SA 4.0)</em></figcaption>
      </figure>
      <figure class="dish-card">
        <div class="dish-media">
          <img src="assets/columbian-foodways/italy-pomodoro.jpg" alt="Vibrant close-up photograph of spaghetti topped with rich crimson tomato sauce and grated cheese" loading="eager">
          <span class="dish-badge after">After 1839</span>
        </div>
        <figcaption><strong>Naples’ 295-Year Twist:</strong> Two centuries after Mattioli (1544), Cavalcanti’s 1839 Neapolitan cookbook finally paired reduced tomatoes with pasta—forever rewriting Italian cuisine. <em>(10Rosso / CC BY 2.0)</em></figcaption>
      </figure>
    </div>

      <div class="two-col">
        <div class="ledger-box">
          <h4>From Botanical Oddity to National Icon (1544–1900)</h4>
          <div class="timeline">
            <div class="tl-item">
              <div class="tl-date">1544 · VENICE (Pietro Andrea Mattioli)</div>
              <p>First printed European description of the tomato—filed under <em>Mandragora</em> as flattened golden fruits eaten fried in oil with salt and pepper (named <em>pomi d'oro</em> / <em>mala aurea</em> in his 1554 Latin edition).</p>
            </div>
            <div class="tl-item">
              <div class="tl-date">Oct 31, 1548 · PISA / FLORENCE (Medici Court)</div>
              <p>First archival use of <em>pomidoro</em>: Cosimo I de' Medici’s household opens a basket grown at Torre del Gallo <em>"con grande considerazione"</em>—as an exotic curiosity.</p>
            </div>
            <div class="tl-item">
              <div class="tl-date">1692 · NAPLES (Antonio Latini)</div>
              <p><em>Lo Scalco alla Moderna</em> prints Europe’s first tomato sauce—<em>"Salsa di pomadoro alla spagnuola"</em>—ember-roasted tomatoes with chili, onion, thyme, oil, and vinegar for boiled meats, NOT pasta.</p>
            </div>
            <div class="tl-item">
              <div class="tl-date">1773 · NAPLES (Vincenzo Corrado)</div>
              <p><em>Il Cuoco Galante</em> hails tomato as a <em>"salsa universale"</em> for meats, fish, and eggs (still before pasta red sauce becomes standard).</p>
            </div>
            <div class="tl-item">
              <div class="tl-date">1837 / 1839 · NAPLES (Ippolito Cavalcanti)</div>
              <p><em>Cucina teorico-pratica</em> (1839 dialect appendix) prints the landmark <em>"Vermicielli co le pommadore"</em>—tomatoes reduced with lard and pepper over pasta, <strong>295 years</strong> after Mattioli.</p>
            </div>
            <div class="tl-item">
              <div class="tl-date">1856 / 1875 / 1900 · CIRIO &amp; SAN MARZANO</div>
              <p>Francesco Cirio scales vegetable canning (Turin 1856/1875 → Naples HQ 1900), industrializing Campania’s plum tomatoes for global kitchens.</p>
            </div>
          </div>
        </div>

        <div>
          <div class="myth-check" style="margin-top:0;">
            <span class="wax-seal">Myth Checked</span>
            <p><strong>"Aristocrats feared tomatoes because tomato acid leached fatal lead from pewter plates." — Debunked.</strong> Archival surveys by David Gentilcore (2010) and Andrew F. Smith (1994) find <strong>zero contemporary accounts</strong> blaming pewter; lead toxicity is chronic, and elites ate far more common wine and vinegar off pewter. Real resistance came from kinship with poisonous nightshades (belladonna, mandrake) and Galenic medicine calling tomatoes "cold and watery."</p>
          </div>

          <div class="myth-check">
            <span class="wax-seal">Myth Checked</span>
            <p><strong>"Raffaele Esposito invented Pizza Margherita in 1889 for Queen Margherita." — Debunked.</strong> Historian Zachary Nowak (2014/15) showed the famous Pizzeria Brandi thank-you letter exhibits signature/surname anomalies, contemporary Naples papers never mentioned it, and flatbreads with tomato, mozzarella, and basil already existed in Naples by <strong>1853–1866</strong>.</p>
          </div>

          <details class="marginalia">
            <summary>Marginalia · Why did Naples break the 200-year stalemate?</summary>
            <p>Long summer warmth in Campania ripened red varieties sweet enough to pair with cheap dried durum pasta and lard among Naples’ growing urban poor—turning an aristocratic garden oddity into street fuel by the early 1800s (Gentilcore 2010; Capatti &amp; Montanari 2003).</p>
          </details>
        </div>
      </div>
  </div>
</section>

<!-- BAND 6: WEST AFRICA & THE ATLANTIC EXCHANGE -->
<section class="band alt plate" id="west-africa">
  <div class="band-inner">
    <div class="plate-head">
      <span class="kicker">Plate IV · Spotlight 3 · West Africa</span>
      <span class="plate-num">The Two-Way Atlantic Crossing</span>
    </div>
    <h2>Maize raced inland in the 1500s; toxic bitter cassava waited 300 years for the interior.</h2>
    <p class="prose-col">
      Before European caravels anchored off Elmina, West Africa was already an independent agricultural powerhouse: Niger-basin <strong>yams</strong>, 3,000-year-old <strong>African rice (<em>Oryza glaberrima</em>)</strong>, <strong>pearl millet</strong>, <strong>sorghum</strong>, 6-week <strong>fonio</strong>, cowpeas, Bambara groundnuts, oil palm, okra, egusi seeds, and two fiery native peppers—<strong>grains of paradise (<em>Aframomum melegueta</em>)</strong> and <strong>Benin pepper (<em>Piper guineense</em> / <em>uziza</em>)</strong>. Because Portuguese ships ran directly between Brazil and West/Central African ports—entangled directly with the provisioning of coastal forts and slave ships—American crops hit the Guinea coast faster than almost anywhere in Europe, though their local adoption split dramatically in speed.
    </p>

    <div class="photo-diptych" aria-label="Before and after 1492 food comparison: West Africa">
      <figure class="dish-card">
        <div class="dish-media">
          <img src="assets/columbian-foodways/wafrica-yam-grains.jpg" alt="Color photograph of white Nigerian pounded yam alongside green leafy egusi soup" loading="eager">
          <span class="dish-badge">Before 1492</span>
        </div>
        <figcaption><strong>Indigenous Yams, Melon Seeds &amp; Palm Greens:</strong> West African forest agriculture already anchored rich pounded yam (<em>iyan</em>) and <em>egusi</em> melon-seed stews seasoned with native peppers. <em>(Kambai Akau / CC BY-SA 4.0)</em></figcaption>
      </figure>
      <figure class="dish-card">
        <div class="dish-media">
          <img src="assets/columbian-foodways/wafrica-jollof-cassava.jpg" alt="Vibrant color photograph of West African Jollof rice served with crimson chili-tomato pepper sauce" loading="eager">
          <span class="dish-badge after">After ~1850s</span>
        </div>
        <figcaption><strong>Red-Gold Remixes Along the Coast:</strong> Iconic West African Jollof rice fuses centuries-old Senegal/Niger rice traditions with New World tomatoes and <em>Capsicum</em> stews. <em>(Noahalorwu / CC BY-SA 4.0)</em></figcaption>
      </figure>
    </div>

      <div class="two-col">
        <div class="ledger-box">
          <h4>West African Crop Yields &amp; Cassava Detoxification</h4>
          <div class="bar-chart">
            <div class="bar-row" style="grid-template-columns:130px 1fr;">
              <div class="bar-lbl"><strong>Cassava</strong><span>Realized WA (improved 20–40+)</span></div>
              <div class="bar-track"><div class="bar-fill hot" style="width:75%;"></div><span class="bar-val" style="left:8px; color:#FFF;">10–15 t/ha</span></div>
            </div>
            <div class="bar-row" style="grid-template-columns:130px 1fr;">
              <div class="bar-lbl"><strong>African Yam</strong><span>Pre-1500 forest staple</span></div>
              <div class="bar-track"><div class="bar-fill" style="width:60%;"></div><span class="bar-val" style="left:8px; color:#FFF;">8–12 t/ha</span></div>
            </div>
            <div class="bar-row" style="grid-template-columns:130px 1fr;">
              <div class="bar-lbl"><strong>Maize</strong><span>São Tomé 1534–45 / Elmina 1555</span></div>
              <div class="bar-track"><div class="bar-fill ochre" style="width:14%;"></div><span class="bar-val" style="left:17%; color:var(--ink);">1.2–2.5 t/ha (dry grain)</span></div>
            </div>
            <div class="bar-row" style="grid-template-columns:130px 1fr;">
              <div class="bar-lbl"><strong>Pearl Millet</strong><span>Domesticated ~2500 BCE</span></div>
              <div class="bar-track"><div class="bar-fill" style="width:8%;"></div><span class="bar-val" style="left:11%; color:var(--ink);">0.8–1.3 t/ha (dry grain)</span></div>
            </div>
          </div>
          <div class="unit-note">
            <strong>Why cassava took ~300 years to conquer the West African interior:</strong> Fresh tubers contain far more water than dry millet/maize, and bitter cassava packs toxic cyanogenic glycosides (<strong>100 to &gt;500–1,000 mg HCN eq/kg</strong>). Making safe <em>gari</em>—peeling, grating, 3–4 day fermentation, pressing, and roasting—cuts cyanogens <strong>90% to &gt;98%</strong> down below the <strong>&le;10 mg/kg</strong> WHO safe ceiling.
          </div>
        </div>

        <div class="ledger-box">
          <h4>Kitchen Remixes &amp; The Provisioning Debate</h4>
          <table class="folio-table">
            <thead><tr><th>Iconic Dish</th><th>Pre-Exchange Base</th><th>Post-Exchange Remix</th></tr></thead>
            <tbody>
              <tr><td><strong>Fufu</strong></td><td>Pounded yam / plantain</td><td>Cassava + plantain (Ghana) or fermented <em>akpu</em> (Nigeria)</td></tr>
              <tr><td><strong>Kenkey / Banku</strong></td><td>Sorghum / millet porridges</td><td>Fermented maize dough (<em>kankie</em> by 1602+)</td></tr>
              <tr><td><strong>Maafe</strong></td><td>Indigenous Bambara groundnut</td><td>South American peanut (1500s)</td></tr>
              <tr><td><strong>Jollof / Thieboudienne</strong></td><td>Broken rice / native greens</td><td><strong>19th-c.</strong> Saint-Louis tomato + chili synthesis</td></tr>
            </tbody>
          </table>
          <details class="marginalia">
            <summary>Marginalia · Slave-ship provisioning &amp; African crops carried west</summary>
            <p><strong>Scholarly debate:</strong> Carney &amp; Rosomoff (2009) emphasize coastal maize and Angolan manioc <em>farinha</em> feeding captives and forts (e.g., the <em>Hannibal</em> loading Gold Coast maize in 1693–94), whereas Dalrymple-Smith &amp; Frankema (2017) show many 18th-c. European slavers carried most provisions from Europe (~&le;5% local purchase share). Meanwhile, enslaved Africans carried <em>O. glaberrima</em> rice, yams, okra, cowpeas, sesame (<em>benne</em>), and ackee (Jamaica by 1778) into American provision grounds.</p>
          </details>
        </div>
      </div>

      <div class="myth-check">
        <span class="wax-seal">Myth Checked</span>
        <p><strong>"Cassava replaced yams across all of West Africa in the 1500s." — Debunked.</strong> Cassava spread early in Portuguese Kongo/Angola (late 1500s–1600s), yet proud yam-growing West African interiors resisted it until the <strong>19th and early 20th centuries</strong>—surging in Lower Niger Igboland after the <strong>1918–1919 influenza pandemic</strong> labor shock (Alpern 1992; Ohadike 1981).</p>
      </div>
  </div>
</section>

<!-- BAND 7: INDIA BEFORE CHILI, POTATO & TOMATO -->
<section class="band paper plate" id="india">
  <div class="band-inner">
    <div class="plate-head">
      <span class="kicker">Plate V · Spotlight 4 · India</span>
      <span class="plate-num">Goa 1510* → Modern Curries</span>
    </div>
    <h2>Medieval Indian cooks built heat from black and long pepper—and waited centuries for potatoes and tomatoes.</h2>
    <p class="prose-col">
      Before Vasco da Gama reached Calicut (1498) and Afonso de Albuquerque seized <strong>Goa (1510)</strong>, Indian royal and temple kitchens—from the Chalukya <em>Manasollasa</em> (c. 1130 CE) to the Sultanate <em>Ni'matnama</em> (c. 1500) and even Akbar’s late-16th-century <em>Ain-i-Akbari</em> (c. 1590)—knew zero chilies, tomatoes, potatoes, or cashews. Heat came from Malabar <strong>black pepper (<em>maricha</em>)</strong>, fragrant <strong>long pepper (<em>pippali</em>)</strong>, ginger, mustard, and asafoetida (<em>hing</em>); sourness came from <strong>tamarind, <em>kokum</em>, dried mango (<em>amchur</em>), sour yogurt, and pomegranate seeds (<em>anardana</em>)</strong>; gravies thickened with almonds, white poppy seeds (<em>posto</em>), coconut, and lentil flours; and starchy tubers meant <strong><em>suran</em> (elephant foot yam)</strong> and <strong><em>arbi</em> (taro)</strong>.
    </p>

    <div class="photo-diptych" aria-label="Before and after 1492 food comparison: India">
      <figure class="dish-card">
        <div class="dish-media">
          <img src="assets/columbian-foodways/india-pre-chili-spices.jpg" alt="Close-up photograph of whole dried Indian long pepper (pippali / Piper longum) spikes" loading="eager">
          <span class="dish-badge">Before 1492</span>
        </div>
        <figcaption><strong><em>Pippali</em> (Long Pepper) &amp; Native Souring:</strong> Whole dried <em>Piper longum</em> spikes and Malabar black pepper supplied royal Indian pungency alongside tamarind and ginger—long before chilies existed. <em>(Gaurav Dhwaj Khadka / CC BY-SA 4.0)</em></figcaption>
      </figure>
      <figure class="dish-card">
        <div class="dish-media">
          <img src="assets/columbian-foodways/india-vindaloo.jpg" alt="Color photograph of rich brick-red vindaloo curry served with steamed white basmati rice and naan" loading="eager">
          <span class="dish-badge after">After 1580s</span>
        </div>
        <figcaption><strong>Fiery Red Indo-Portuguese Alchemy:</strong> Chilies democratized heat in Goa after the 1580s, turning Portuguese sailors’ garlic-vinegar pork into crimson <em>vindaloo</em>. <em>(JIP / CC BY-SA 3.0)</em></figcaption>
      </figure>
    </div>

      <div class="two-col">
        <div class="ledger-box">
          <h4>India’s Staggered 350-Year Columbian Ladder</h4>
          <div class="timeline">
            <div class="tl-item">
              <div class="tl-date">c. 1530–1600 · CAPSICUM CHILIES</div>
              <p>Omitted by Garcia da Orta in Goa (1563), then documented by Linschoten (Goa 1583–89) and <em>Bhojana Kutuhala</em> (c. 1650). Chilies crushed costly <em>pippali</em> because anyone could grow capsaicin heat in a backyard patch.</p>
            </div>
            <div class="tl-item">
              <div class="tl-date">1560–1578 · BRAZILIAN CASHEW</div>
              <p>Planted by the Portuguese around Goa initially to bind coastal soil (clearly distinguished by Cristóvão da Costa in 1578 from native marking nut).</p>
            </div>
            <div class="tl-item">
              <div class="tl-date">1780s–1830s · WHITE POTATO (<em>ALOO</em>)</div>
              <p>Early 1617/1672 "potato" sightings likely meant sweet potatoes; true <em>Solanum tuberosum</em> scaled via British East India Company promotion in Bengal, Simla, and the Nilgiris.</p>
            </div>
            <div class="tl-item">
              <div class="tl-date">1790s–1820 → 1860s–20th c. · TOMATO</div>
              <p>Entered colonial gardens as <em>vilayati baigan</em> ("foreign eggplant"; Roxburgh 1814), stayed largely expatriate food through Watt (1889–93), and swept mainstream gravies only in the late 19th–20th centuries.</p>
            </div>
          </div>
        </div>

        <div class="ledger-box">
          <h4>Two Classics Rebuilt From Scratch</h4>
          <p style="margin-bottom:10px;">
            <strong>Goan Vindaloo:</strong> Born from Portuguese sailors’ preserved pork <em>carne de vinha d'alhos</em> (wine-vinegar and garlic), rebuilt in Goa with palm toddy vinegar and fiery chilies.
          </p>
          <p style="margin-bottom:12px;">
            <strong>North Indian Samosa:</strong> Arrived via Delhi Sultanate <em>sanbusak</em> pastries (Amir Khusrau c. 1300; Ibn Battuta 1334) stuffed with minced meat, pistachios, almonds, and spices—before 19th–20th-century street vendors swapped in cheap spiced potatoes and peas.
          </p>
          <div class="myth-check" style="margin:0;">
            <span class="wax-seal">Myth Checked</span>
            <p><strong>"Vindaloo gets its name from <em>aloo</em> (potatoes)—and Purandara Dasa proves chilies swept inland India before 1550."</strong> Authentic Goan <em>vindaloo</em> has <strong>zero potatoes</strong> (<em>vinha d'alhos</em> = wine + garlic; <em>aloo</em> was added by 20th-c. curry houses). Meanwhile, Purandara Dasa’s (1484–1564) Kannada chili song is flagged <strong>LOW CONFIDENCE</strong> by manuscript scholars as a likely 17th–18th-c. oral interpolation.</p>
          </div>
        </div>
      </div>
  </div>
</section>

<!-- BAND 8: THAILAND BEFORE THE CHILI PEPPER (CLIMAX) -->
<section class="band alt plate" id="thailand">
  <div class="band-inner">
    <div class="plate-head">
      <span class="kicker">Plate VI · Spotlight 5 (Climax) · Thailand</span>
      <span class="plate-num">Before &amp; After 1516* / 1854</span>
    </div>
    <h2>What did <em>Thai food</em> taste like before the chili pepper?</h2>
    <p class="prose-col">
      Here is the answer to the riddle: pre-chili Sukhothai (1238–1438) and early Ayutthaya kitchens were <em>never</em> bland. As King Ramkhamhaeng’s 1292 stele boasted (<em>"In the water there are fish, in the fields there is rice"</em>), Siamese cooks already mastered the tightrope of sour <strong>tamarind, lime, and <em>makrut</em></strong>, sweet <strong>palm sugar</strong>, rich <strong>coconut milk</strong>, and deep umami from <strong>fermented fish (<em>pla ra</em>), fish sauce (<em>nam pla</em>), and shrimp paste (<em>kapi</em>)</strong>—driving their heat with an arsenal of nine Old World aromatics: <strong>black pepper (<em>Piper nigrum</em>), long pepper (<em>dipli</em>), galangal (<em>kha</em>), ginger (<em>khing</em>), fingerroot (<em>krachai</em>), garlic, shallots, holy basil, and northern citrus-numbing <em>makwaen</em> prickly ash</strong>. You can still taste that world today in chili-free <em>kaeng liang</em>, a peppercorn-and-rhizome vegetable broth.
    </p>

    <div class="photo-diptych" aria-label="Before and after 1492 food comparison: Thailand">
      <figure class="dish-card">
        <div class="dish-media">
          <img src="assets/columbian-foodways/thailand-pre-chili-aromatics.jpg" alt="Fresh bundles of bright white galangal rhizomes, glossy kaffir lime leaves, and herbs at a Thai market" loading="eager">
          <span class="dish-badge">Before 1516*</span>
        </div>
        <figcaption><strong>Galangal, <em>Makrut</em> Lime &amp; Peppercorn Fire:</strong> Sukhothai and Ayutthaya kitchens built blazing aromatic broths from galangal, ginger, fingerroot, holy basil, <em>makrut</em>, and peppercorns. <em>(PattayaPatrol / CC BY-SA 4.0)</em></figcaption>
      </figure>
      <figure class="dish-card">
        <div class="dish-media">
          <img src="assets/columbian-foodways/thailand-som-tam.jpg" alt="Color photograph of Thai som tam green papaya salad with shredded papaya, red bird's-eye chilies, tomatoes, and roasted peanuts" loading="eager">
          <span class="dish-badge after">After ~1854–1950s</span>
        </div>
        <figcaption><strong>Four Continents in One Mortar (<em>Som Tam Thai</em>):</strong> Shredded Mesoamerican green papaya, red tomatoes, Bolivian peanuts, and fiery <em>Capsicum</em> chilies—pounded in Thai street stalls since the mid-20th century. <em>(lazy fri13th / CC BY 2.0)</em></figcaption>
      </figure>
    </div>

      <div class="two-col">
        <div class="ledger-box">
          <h4>Pure Capsaicin vs. Old World Heat Compounds (Zero Baseline)</h4>
          <p style="font-size:15px; color:var(--ink-soft); margin-bottom:10px;">
            Chilies didn’t invent Thai heat—they simply delivered roughly <strong>160× the chemical punch gram-for-gram</strong> of black pepper’s piperine, grew like weeds in any garden, and turned fiery flavor into an everyday peasant staple.
          </p>
          <div class="bar-chart">
            <div class="bar-row">
              <div class="bar-lbl"><strong>Capsaicin</strong><span>New World chili (<em>Capsicum</em>)</span></div>
              <div class="bar-track"><div class="bar-fill hot" style="width:100%;"></div><span class="bar-val" style="left:8px; color:#FFF;">16,000,000 SHU</span></div>
            </div>
            <div class="bar-row">
              <div class="bar-lbl"><strong>Piperine (range)</strong><span>Black &amp; long pepper</span></div>
              <div class="bar-track">
                <div class="bar-fill ochre" style="width:0.625%; min-width:3px;"></div>
                <div class="bar-range" style="left:0.625%; width:0.625%; min-width:4px;" title="100,000–200,000 SHU range"></div>
                <span class="bar-val" style="left:14px; color:var(--ink);">~100,000–200,000 SHU (~1% of capsaicin)</span>
              </div>
            </div>
            <div class="bar-row">
              <div class="bar-lbl"><strong>[6]-Shogaol</strong><span>Dried ginger (<em>khing</em>)</span></div>
              <div class="bar-track"><div class="bar-fill" style="width:0.94%; min-width:4px;"></div><span class="bar-val" style="left:12px; color:var(--ink);">150,000 SHU (0.94%)</span></div>
            </div>
            <div class="bar-row">
              <div class="bar-lbl"><strong>[6]-Gingerol</strong><span>Fresh ginger</span></div>
              <div class="bar-track"><div class="bar-fill" style="width:0.38%; min-width:3px; background:#4A3E31;"></div><span class="bar-val" style="left:10px; color:var(--ink);">60,570 SHU (0.38%)</span></div>
            </div>
          </div>
          <div class="unit-note">
            <strong>Plain-words unit note:</strong> Scoville Heat Units (SHU) measure dilution needed to mask burn. Whole peppercorns hold ~2%–9% piperine (<em>P. nigrum</em>) and ~0.3%–2% (<em>P. longum</em>). West African grains of paradise (<em>6-paradol</em>) have no peer-reviewed SHU assay (lab receptor potency TRPV1 EC<sub>50</sub> ≈ 0.7 µM vs. 0.2 µM for shogaol).
          </div>
        </div>

        <div>
          <div class="ledger-box accent-top" style="margin-bottom:14px;">
            <h4>The Linguistic Hijack: <em>Phrik</em> → <em>Phrik Thai</em></h4>
            <p style="font-size:16.5px; margin-bottom:8px;">
              Originally, the Thai word <strong><em>phrik</em></strong> (from Mon-Khmer <em>mrek</em> / Sanskrit <em>marica</em>) meant native black peppercorn. When Portuguese ships brought American chilies after 1511–1516*, Siamese cooks first tagged them <em>phrik thet</em> ("foreign pepper")—and then chilies became so dominant that they dropped the "foreign" label, stole the bare root <strong><em>phrik</em></strong> (<em>phrik khi nu</em>, 50k–100k+ SHU), and forced old-world black pepper to rename itself <strong><em>phrik thai</em></strong> ("Thai pepper").
            </p>
            <p style="font-size:15px; color:var(--ink-soft); margin:0;">
              <strong>Primary-text precision check:</strong> Simon de la Loubère (observed Siam 1687–88, pub. 1691) documented <em>kapi</em> shrimp paste and preserved river fish—not explicitly <em>nam phrik</em> with chilies; Bishop Pallegoix (<strong>1854</strong>) gives the first explicit Western record of pounded <em>nam-phrik</em> blazing with <em>piment rouge</em> (red chili).
            </p>
          </div>

          <div class="ledger-box">
            <h4>Case Study · 4 New World Crops in <em>Som Tam Thai</em></h4>
            <table class="folio-table">
              <thead><tr><th>Ingredient</th><th>Botanical Name</th><th>Origin</th></tr></thead>
              <tbody>
                <tr><td><strong>Green Papaya</strong></td><td><em>Carica papaya</em></td><td>Mesoamerica</td></tr>
                <tr><td><strong>Chili Pepper</strong></td><td><em>Capsicum spp.</em></td><td>Meso / South America</td></tr>
                <tr><td><strong>Tomato</strong></td><td><em>Solanum lycopersicum</em></td><td>Wild Peru/Ecuador, dom. Mesoamerica</td></tr>
                <tr><td><strong>Peanut</strong></td><td><em>Arachis hypogaea</em></td><td>Bolivia / NW Argentina</td></tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>

      <div class="myth-check">
        <span class="wax-seal">Myth Checked</span>
        <p><strong>"Thai food was mild before chilies—and <em>som tam</em> is centuries old." — Both debunked.</strong> Pre-1500s Siam used black pepper, long pepper, northern <em>makwaen</em>, and fiery rhizomes. Meanwhile, all four signature ingredients of <em>som tam Thai</em> are New World immigrants; only sour-fruit mortar pounding (<em>tam som</em>) is ancient, green papaya salad is absent from Rama II (c. 1800) and Bangkok cookbooks (1890, 1908), and it surged in Bangkok during the <strong>1950s–1960s</strong> after the <strong>1955–1957 Mittraphap Highway</strong> linked Isan to the capital.</p>
      </div>
  </div>
</section>

<!-- BAND 9: SOURCES & ABOUT THESE NUMBERS -->
<section class="band paper plate" id="sources">
  <div class="band-inner">
    <div class="plate-head">
      <span class="kicker">Plate VII · Sources &amp; Methodology</span>
      <span class="plate-num">About These Numbers</span>
    </div>
    <h2>Sources &amp; "About These Numbers"</h2>
      <div class="sources-grid">
        <div>
          <h3>How uncertainty &amp; caveats are handled</h3>
          <p>
            <strong>1 · Ranges over false precision:</strong> Pre-contact Americas population (~53.9M–60.5M consensus; 8M–112M+ full scholarly span), Great Famine excess deaths (~1,000,000 consensus; 775k–1.5M range), and pre-1821 Irish hearth-tax population reconstructions are shown as ranges because primary records cannot narrow them further.
          </p>
          <p>
            <strong>2 · Port-opening dates vs. cultivation dates:</strong> Dates marked with an asterisk (Goa 1510*, Malacca 1511*, Ayutthaya 1511–16*) denote when Portuguese maritime trade networks opened, NOT surviving 1510s garden records of <em>Capsicum</em>; explicit textual attestations in Goa (Linschoten 1583–89) and Siam (Pallegoix 1854) arrived decades or centuries later.
          </p>
          <p>
            <strong>3 · Scoville vs. TRPV1 limits:</strong> Non-chili Scoville ratings are comparative sensory equivalents; pure [6]-gingerol (60,570 SHU) and [6]-shogaol (150,000 SHU) come from CFTRI threshold assays (Narasimhan &amp; Govindarajan 1978), piperine spans ~100k–200k SHU, and West African <em>6-paradol</em> reports its measured TRPV1 EC<sub>50</sub> (0.7 µM) rather than an invented SHU bar.
          </p>
          <p>
            <strong>4 · Global foreign-crop share caveat:</strong> Khoury et al.’s (2016) <strong>65.8% (±1.8%)</strong> measures reliance on <em>all</em> foreign crop regions combined, not Americas-only crops.
          </p>
          <p>
            <strong>5 · Open licenses &amp; imagery:</strong> Typography uses <em>EB Garamond</em> and <em>Source Sans 3</em> (SIL Open Font License 1.1), embedded offline. World coastlines derive from Natural Earth 1:10m Admin-0 Countries (public domain). Botanical hero plates derive from the Rijksmuseum (<code>CC0</code>), Wellcome Collection (<code>CC BY 4.0</code>), and Köhler’s <em>Medizinal-Pflanzen</em> (1897, public domain). Dish &amp; spice photographs are <code>CC0</code> / <code>CC BY</code> / <code>CC BY-SA</code> works from Wikimedia Commons (Ben Harris, Der Zahir, 10Rosso, Kambai Akau, Noahalorwu, Gaurav Dhwaj Khadka, JIP, PattayaPatrol, lazy fri13th); the pre-potato Irish oats &amp; <em>bánbhia</em> panel is a bespoke editorial illustration rather than archival documentation. Full URLs and licensing details live in <code>proj/columbian-foodways/img/rights.md</code>.
          </p>
        </div>

        <div>
          <h3>Key Primary &amp; Scholarly Sources</h3>
          <ul>
            <li><strong>Global Routes &amp; Macro Impact:</strong> Crosby (1972); Mann (2011); Kiple &amp; Ornelas (2000); Nunn &amp; Qian, <em>QJE</em> (2011); Chen &amp; Kung, <em>J. Econ. Growth</em> (2016); Khoury et al., <em>Proc. R. Soc. B</em> (2016); FAOSTAT (2022–23); Denevan (1992); Koch et al., <em>QSR</em> (2019); SlaveVoyages / Eltis &amp; Richardson (2010); Dott, <em>The Chile Pepper in China</em> (2020); Halász (1963) &amp; Kisbán (1989).</li>
            <li><strong>Ireland:</strong> 7th–8th c. Irish law tracts via Fergus Kelly (1997); Moryson (1617); Gernon (1620); Lucas, <em>Gwerin</em> (1960); Petty (1672); Dutton (1808); Salaman (1949); Bourke (1993); Clarkson &amp; Crawford (2001); Daultrey, Dickson &amp; Ó Gráda (1981); Boyle &amp; Ó Gráda (1986); Mokyr (1985); Irish Censuses (1821–1851).</li>
            <li><strong>Italy:</strong> <em>Liber de Coquina</em> (c. 1304–14); Maestro Martino (c. 1465); Mattioli (1544, 1554); Medici Archive (Oct 31, 1548); Scappi (1570); Latini (1692); Corrado (1773); Cavalcanti (1837/1839); Rocco/De Bourcard (1853–66); Gentilcore, <em>Pomodoro!</em> (2010); Smith (1994); Capatti &amp; Montanari (2003); Nowak (2014/15); Mattozzi (2015).</li>
            <li><strong>West Africa:</strong> de Marees (1602); Alpern, <em>History in Africa</em> (1992, 2008); Jones (1959); Ohadike (1981); Carney (2001) &amp; Carney &amp; Rosomoff (2009); Dalrymple-Smith &amp; Frankema (2017); McCann (2005); Scarcelli et al., <em>Sci. Adv.</em> (2019); FAO (2013) &amp; WHO/FAO JECFA.</li>
            <li><strong>India:</strong> <em>Manasollasa</em> (c. 1130); <em>Ni'matnama</em> (c. 1500); <em>Ain-i-Akbari</em> (c. 1590); Orta (1563); da Costa (1578); Linschoten (1595–96); Terry (1625); Roxburgh (1814); Watt (1889–93); Achaya (1994, 1998); Collingham (2005).</li>
            <li><strong>Thailand &amp; Heat Chemistry:</strong> Ramkhamhaeng Inscription (1292); La Loubère (1691/93); Rama II (c. 1800); Pallegoix (1854); Mom Somchin (1890); Phatsakorawong (1908); Reid (1988); Thompson (2002); Van Esterik (2008); Punyaratabandhu (2014, 2017); Wongthes; Todd et al. (1977); Narasimhan &amp; Govindarajan (1978); Govindarajan (1979); Riera et al. (2009).</li>
          </ul>
        </div>
      </div>
  </div>
</section>

<script>
(function() {
  const MAP_DATA = __MAP_JSON__;
  const NS = "http://www.w3.org/2000/svg";

  function projectLonLat(lonDeg, latDeg) {
    const lon = Math.max(-179.9, Math.min(179.9, lonDeg)) * Math.PI / 180;
    const phi = Math.max(-89.9, Math.min(89.9, latDeg)) * Math.PI / 180;
    const phi2 = phi * phi, phi4 = phi2 * phi2;
    const lf = 0.8707 - 0.131979 * phi2 - 0.013791 * phi4 + 0.003971 * phi4 * phi2 - 0.001529 * phi4 * phi4;
    const yv = 1.007226 * phi + 0.015085 * phi * phi2 - 0.044475 * phi * phi4 + 0.028874 * phi * phi4 * phi2 - 0.005916 * phi * phi4 * phi4;
    const x = 600 + (lon * lf / 2.74) * 585;
    const y = 338 - (yv / 1.38) * 315;
    return [Number(x.toFixed(1)), Number(y.toFixed(1))];
  }

  const ROUTES = {
    chili: {
      kicker: "Route 1 · The Carreira da Índia Chili Run",
      summary: "Portuguese networks opened Goa (1510*) and Malacca (1511*) and signed treaties with Ayutthaya by 1516*; by the 19th century, New World Capsicum had become so central to Siamese cooking that it claimed the word phrik outright.",
      highlights: ["MEX", "PRT", "GHA", "IND", "THA", "PHL", "CHN"],
      frame: [14, 58, 1172, 540],
      stops: [
        { lon: -96.1, lat: 19.2, role: "origin", label: "Mesoamerica (~6,000–8,000 BP)", dx: -4, dy: -16 },
        { lon: -9.14, lat: 38.72, role: "port", label: "Lisbon · c. 1493–1500s", dx: -44, dy: -15 },
        { lon: -1.35, lat: 5.08, role: "port", label: "Elmina · 1500s", dx: -94, dy: 4 },
        { lon: 18.47, lat: -34.36, role: "port", label: "Cape of Good Hope", dx: -48, dy: 20 },
        { lon: 73.83, lat: 15.49, role: "port", label: "Goa · 1510* / 1580s", dx: -120, dy: 22 },
        { lon: 102.25, lat: 2.19, role: "port", label: "Malacca · 1511*", dx: -92, dy: 20 },
        { lon: 100.57, lat: 14.35, role: "dest", label: "Ayutthaya · 1516* / 1854", dx: -146, dy: -22 }
      ],
      branches: [
        [[-99.9, 16.85], [-175.0, 15.8]],
        [[175.0, 15.2], [120.98, 14.6], [119.3, 26.07]]
      ],
      branchPins: [
        [-99.9, 16.85],
        [120.98, 14.6],
        [119.3, 26.07]
      ],
      branchLabels: [
        { lon: -142.0, lat: 10.5, dx: -52, dy: 18, label: "← Acapulco 1565 (Pacific Galleon)" },
        { lon: 120.5, lat: 24.5, dx: 14, dy: -6, label: "Manila 1565 → Fujian 1593" }
      ],
      branchNote: "Pacific branch: Acapulco → Manila (1565) → Fujian (1593)",
      followBranches: true
    },
    potato: {
      kicker: "Route 2 · From the High Andes to Irish Cottiers",
      summary: "Domesticated near Lake Titicaca (~8000–5000 BCE), potatoes appear in a notarized Las Palmas-to-Antwerp export on Nov 28, 1567 and Seville hospital books in 1573 before reaching Ireland (c. 1588–1606)—not via Sir Walter Raleigh.",
      highlights: ["PER", "ESP", "IRL"],
      frame: [150, 35, 620, 440],
      stops: [
        { lon: -69.3, lat: -15.8, role: "origin", label: "High Andes (~8000–5000 BCE)", dx: -54, dy: 20 },
        { lon: -75.5, lat: 10.4, role: "port", label: "Caribbean fleet transit", dx: 10, dy: 4 },
        { lon: -15.4, lat: 28.1, role: "port", label: "Las Palmas · 1567", dx: -102, dy: -8 },
        { lon: -5.98, lat: 37.39, role: "port", label: "Seville · 1573", dx: 10, dy: 14 },
        { lon: -7.8, lat: 52.8, role: "dest", label: "Ireland · c. 1588–1606", dx: -52, dy: -18 }
      ],
      branches: [],
      branchLabels: []
    },
    tomato: {
      kicker: "Route 3 · The 295-Year Slow Burn to Red Sauce",
      summary: "Wild in coastal Peru/Ecuador and domesticated in Mesoamerica, tomatoes appeared in Mattioli's 1544 Venetian herbal and a 1548 Medici basket at Pisa—yet waited until Cavalcanti's 1839 Naples appendix for pasta-with-tomato sauce in print.",
      highlights: ["MEX", "ESP", "ITA"],
      frame: [130, 70, 640, 330],
      stops: [
        { lon: -96.1, lat: 19.2, role: "origin", label: "Mesoamerica (Veracruz)", dx: -38, dy: 20 },
        { lon: -5.98, lat: 37.39, role: "port", label: "Seville · (1608 ledger)", dx: -44, dy: 18 },
        { lon: 10.4, lat: 43.7, role: "port", label: "Pisa / Florence · 1544–48", dx: -16, dy: -16 },
        { lon: 14.27, lat: 40.85, role: "dest", label: "Naples · 1692 / 1839", dx: 12, dy: 12 }
      ],
      branches: [],
      branchLabels: []
    },
    africa: {
      kicker: "Route 4 · Direct Atlantic Crossing & Staggered Adoption",
      summary: "Maize reached São Tomé (c. 1534–45) and Elmina (1555) early alongside Portuguese slave-trade provisioning; toxic bitter cassava hit Kongo/Angola late 1500s yet took ~300 years to conquer West Africa's yam-growing interiors.",
      highlights: ["MEX", "BRA", "GHA", "NGA", "AGO", "COD"],
      frame: [130, 115, 700, 360],
      stops: [
        { lon: -38.5, lat: -12.97, role: "origin", label: "Coastal Brazil", dx: -44, dy: 20 },
        { lon: 6.7, lat: 0.3, role: "port", label: "São Tomé · c. 1534–45", dx: 10, dy: 14 },
        { lon: -1.35, lat: 5.08, role: "port", label: "Elmina · 1555 maize", dx: -80, dy: -14 },
        { lon: 13.23, lat: -8.84, role: "port", label: "Luanda / Kongo · late 1500s", dx: 10, dy: 14 },
        { lon: 7.1, lat: 5.5, role: "dest", label: "Lower Niger · 19th–20th c. cassava", dx: 12, dy: -10 }
      ],
      branches: [
        [[-96.1, 19.2], [6.7, 0.3]]
      ],
      branchPins: [
        [-96.1, 19.2]
      ],
      branchLabels: [
        { lon: -50, lat: 14, label: "Maize (Mesoamerica)" }
      ],
      branchNote: "Direct branch: Maize from Mesoamerica → São Tomé",
      followBranches: true
    }
  };

  const svg = document.getElementById("flyoverSvg");
  const gratLayer = document.getElementById("graticuleLayer");
  const countriesLayer = document.getElementById("countriesLayer");
  const secLayer = document.getElementById("secondaryRoutesLayer");
  const activeLayer = document.getElementById("activeRouteLayer");
  const pinsLayer = document.getElementById("pinsLayer");
  const kickerEl = document.getElementById("routeKicker");
  const summaryEl = document.getElementById("routeSummary");
  const stopsEl = document.getElementById("routeStops");

  const viewportEl = document.querySelector(".atlas-viewport");

  MAP_DATA.graticule.forEach(d => {
    const p = document.createElementNS(NS, "path");
    p.setAttribute("d", d);
    p.setAttribute("vector-effect", "non-scaling-stroke");
    gratLayer.appendChild(p);
  });

  const countryEls = {};
  MAP_DATA.countries.forEach(c => {
    const p = document.createElementNS(NS, "path");
    p.setAttribute("d", c.d);
    p.setAttribute("fill", "#E8DFC5");
    p.setAttribute("stroke", "#7E7059");
    p.setAttribute("stroke-width", "0.65");
    p.setAttribute("vector-effect", "non-scaling-stroke");
    p.setAttribute("data-a3", c.a3);
    countriesLayer.appendChild(p);
    countryEls[c.a3] = p;
  });

  let animId = null;
  let currentKey = "chili";
  const reducedMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function setViewBox(vb) {
    svg.setAttribute("viewBox", vb.map(v => v.toFixed(1)).join(" "));
  }

  function lerpVB(a, b, t) {
    return a.map((v, i) => v + (b[i] - v) * t);
  }

  function drawPin(stop) {
    const [x, y] = projectLonLat(stop.lon, stop.lat);
    const g = document.createElementNS(NS, "g");
    g.setAttribute("class", "route-pin");
    g.dataset.px = String(x);
    g.dataset.py = String(y);
    if (stop.role === "origin") {
      const r = document.createElementNS(NS, "rect");
      r.setAttribute("x", x - 5.5); r.setAttribute("y", y - 5.5);
      r.setAttribute("width", 11); r.setAttribute("height", 11);
      r.setAttribute("fill", "#1F1912"); r.setAttribute("stroke", "#FAF4E6"); r.setAttribute("stroke-width", "1.6");
      g.appendChild(r);
    } else if (stop.role === "port") {
      const poly = document.createElementNS(NS, "polygon");
      poly.setAttribute("points", `${x},${y - 6.5} ${x + 6.5},${y} ${x},${y + 6.5} ${x - 6.5},${y}`);
      poly.setAttribute("fill", "#D49B1A"); poly.setAttribute("stroke", "#1F1912"); poly.setAttribute("stroke-width", "1.4");
      g.appendChild(poly);
    } else {
      const c1 = document.createElementNS(NS, "circle");
      c1.setAttribute("cx", x); c1.setAttribute("cy", y); c1.setAttribute("r", 9.5);
      c1.setAttribute("fill", "none"); c1.setAttribute("stroke", "#942B1A"); c1.setAttribute("stroke-width", "1.8");
      const c2 = document.createElementNS(NS, "circle");
      c2.setAttribute("cx", x); c2.setAttribute("cy", y); c2.setAttribute("r", 5);
      c2.setAttribute("fill", "#942B1A"); c2.setAttribute("stroke", "#FAF4E6"); c2.setAttribute("stroke-width", "1.5");
      g.appendChild(c1); g.appendChild(c2);
    }

    const box = document.createElementNS(NS, "rect");
    const txt = document.createElementNS(NS, "text");
    txt.textContent = stop.label;
    const lx = x + stop.dx;
    const ly = y + stop.dy;
    const w = stop.label.length * 6.2 + 12;
    box.setAttribute("x", lx - 5);
    box.setAttribute("y", ly - 12);
    box.setAttribute("width", w);
    box.setAttribute("height", 17);
    box.setAttribute("fill", stop.role === "dest" ? "#942B1A" : (stop.role === "origin" ? "#1F1912" : "#FAF4E6"));
    box.setAttribute("stroke", "#1F1912");
    box.setAttribute("stroke-width", "0.85");
    box.setAttribute("opacity", "0.95");

    txt.setAttribute("x", lx + 1);
    txt.setAttribute("y", ly);
    txt.setAttribute("font-family", "Source Sans 3, sans-serif");
    txt.setAttribute("font-size", "10.5");
    txt.setAttribute("font-weight", "700");
    txt.setAttribute("fill", (stop.role === "dest" || stop.role === "origin") ? "#FAF4E6" : "#1F1912");

    g.appendChild(box);
    g.appendChild(txt);
    pinsLayer.appendChild(g);
    return g;
  }

  function scalePins(pinEls, curW) {
    const s = Math.max(0.46, Math.min(1, curW / 760));
    pinEls.forEach(g => {
      if (s >= 0.995) {
        g.removeAttribute("transform");
      } else {
        const x = Number(g.dataset.px || 0);
        const y = Number(g.dataset.py || 0);
        g.setAttribute("transform", `translate(${x},${y}) scale(${s.toFixed(3)}) translate(${-x},${-y})`);
      }
    });
  }

  // The growing route line is drawn as an exact prefix of the route's own curves, cut
  // at the flying dot. (A dash-offset reveal can't do this here: with non-scaling strokes
  // the dash pattern is measured in screen pixels, so it slid away from the dot whenever
  // the camera zoomed.) Each leg is a quadratic curve; a leg is cut at the dot by
  // splitting the curve, so the drawn line and the dot are the same point every frame.
  function arcSegments(pointsLonLat) {
    const pts = pointsLonLat.map(([lo, la]) => projectLonLat(lo, la));
    const segs = [];
    for (let i = 0; i < pts.length - 1; i++) {
      const [x1, y1] = pts[i], [x2, y2] = pts[i + 1];
      const dist = Math.hypot(x2 - x1, y2 - y1);
      const lift = Math.min(48, dist * 0.16);
      segs.push({
        x0: x1, y0: y1,
        cx: Number(((x1 + x2) / 2).toFixed(1)), cy: Number(((y1 + y2) / 2 - lift).toFixed(1)),
        x2: x2, y2: y2
      });
    }
    return segs;
  }

  function arcD(segs) {
    if (!segs.length) return "";
    return `M ${segs[0].x0},${segs[0].y0}` + segs.map(s => ` Q ${s.cx},${s.cy} ${s.x2},${s.y2}`).join("");
  }

  function qPoint(s, t) {
    const mt = 1 - t;
    return [mt * mt * s.x0 + 2 * mt * t * s.cx + t * t * s.x2, mt * mt * s.y0 + 2 * mt * t * s.cy + t * t * s.y2];
  }

  function measureArc(segs) {
    const N = 120;
    let total = 0;
    const legs = segs.map(s => {
      const cum = new Float64Array(N + 1);
      let [px, py] = [s.x0, s.y0];
      for (let i = 1; i <= N; i++) {
        const [x, y] = qPoint(s, i / N);
        cum[i] = cum[i - 1] + Math.hypot(x - px, y - py);
        px = x; py = y;
      }
      const leg = { s, cum, start: total, len: cum[N] };
      total += cum[N];
      return leg;
    });
    return { legs, len: total, N };
  }

  function arcPrefix(a, L) {
    const target = Math.max(0, Math.min(a.len, L));
    let j = 0;
    while (j < a.legs.length - 1 && target > a.legs[j].start + a.legs[j].len) j++;
    const leg = a.legs[j];
    const local = Math.max(0, Math.min(leg.len, target - leg.start));
    let i = 1;
    while (i < a.N && leg.cum[i] < local) i++;
    const span = leg.cum[i] - leg.cum[i - 1];
    const t = (i - 1 + (span > 0 ? (local - leg.cum[i - 1]) / span : 0)) / a.N;
    const s = leg.s;
    const [ex, ey] = qPoint(s, t);
    const qcx = s.x0 + (s.cx - s.x0) * t;
    const qcy = s.y0 + (s.cy - s.y0) * t;
    let d = `M ${a.legs[0].s.x0},${a.legs[0].s.y0}`;
    for (let k = 0; k < j; k++) {
      const p = a.legs[k].s;
      d += ` Q ${p.cx},${p.cy} ${p.x2},${p.y2}`;
    }
    d += ` Q ${qcx.toFixed(2)},${qcy.toFixed(2)} ${ex.toFixed(2)},${ey.toFixed(2)}`;
    return { d, x: ex, y: ey };
  }

  function easeInOut(t) {
    return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
  }

  function renderRoute(key, animate) {
    if (animId) cancelAnimationFrame(animId);
    animId = null;
    currentKey = key;
    const route = ROUTES[key];
    kickerEl.textContent = route.kicker;
    summaryEl.textContent = route.summary;
    if (stopsEl) {
      const chain = route.stops.map(s => s.label.replace(" · ", " (") + (s.label.includes("·") ? ")" : "")).join(" → ");
      stopsEl.innerHTML = "<strong>Stops:</strong> " + chain + (route.branchNote ? " · <em>" + route.branchNote + "</em>" : "");
    }

    document.querySelectorAll(".route-btn").forEach(b => {
      const on = b.getAttribute("data-route") === key;
      b.classList.toggle("active", on);
      b.setAttribute("aria-selected", on ? "true" : "false");
    });

    Object.entries(countryEls).forEach(([a3, el]) => {
      el.setAttribute("fill", route.highlights.includes(a3) ? "#D2BE93" : "#E8DFC5");
      el.setAttribute("stroke", route.highlights.includes(a3) ? "#4A3E31" : "#7E7059");
    });

    secLayer.innerHTML = "";
    activeLayer.innerHTML = "";
    pinsLayer.innerHTML = "";
    secLayer.style.opacity = "1";
    svg.style.opacity = "";

    const branchEls = [];
    route.branches.forEach(br => {
      const p = document.createElementNS(NS, "path");
      const segs = arcSegments(br);
      p.setAttribute("d", arcD(segs));
      p._segs = segs;
      p.setAttribute("fill", "none");
      p.setAttribute("stroke", "#82440A");
      p.setAttribute("stroke-width", "1.9");
      p.setAttribute("stroke-dasharray", "5 4");
      secLayer.appendChild(p);
      branchEls.push(p);
    });
    const branchPinEls = [];
    (route.branchPins || []).forEach(([lo, la]) => {
      const [px, py] = projectLonLat(lo, la);
      const dot = document.createElementNS(NS, "circle");
      dot.setAttribute("cx", px); dot.setAttribute("cy", py); dot.setAttribute("r", "3.6");
      dot.setAttribute("fill", "#FAF4E6"); dot.setAttribute("stroke", "#82440A"); dot.setAttribute("stroke-width", "1.4");
      dot.dataset.px = String(px);
      dot.dataset.py = String(py);
      secLayer.appendChild(dot);
      branchPinEls.push({ el: dot, x: px, y: py });
    });
    const branchLabelEls = [];
    route.branchLabels.forEach(bl => {
      const [bx, by] = projectLonLat(bl.lon, bl.lat);
      const dx = bl.dx !== undefined ? bl.dx : -34;
      const dy = bl.dy !== undefined ? bl.dy : -20;
      const lg = document.createElementNS(NS, "g");
      lg.dataset.px = String(bx);
      lg.dataset.py = String(by);
      const pill = document.createElementNS(NS, "rect");
      const tw = bl.label.length * 5.9 + 12;
      pill.setAttribute("x", bx + dx); pill.setAttribute("y", by + dy);
      pill.setAttribute("width", tw); pill.setAttribute("height", 15);
      pill.setAttribute("fill", "#FAF4E6"); pill.setAttribute("stroke", "#82440A"); pill.setAttribute("stroke-width", "0.75");
      lg.appendChild(pill);
      const t = document.createElementNS(NS, "text");
      t.setAttribute("x", bx + dx + 6); t.setAttribute("y", by + dy + 11);
      t.setAttribute("fill", "#82440A");
      t.setAttribute("font-family", "Source Sans 3, sans-serif");
      t.setAttribute("font-size", "10.5");
      t.setAttribute("font-weight", "700");
      t.textContent = bl.label;
      lg.appendChild(t);
      secLayer.appendChild(lg);
      branchLabelEls.push(lg);
    });

    const mainSegs = arcSegments(route.stops.map(s => [s.lon, s.lat]));
    const mainPathD = arcD(mainSegs);
    const baseLine = document.createElementNS(NS, "path");
    baseLine.setAttribute("d", mainPathD);
    baseLine.setAttribute("fill", "none");
    baseLine.setAttribute("stroke", "#942B1A");
    baseLine.setAttribute("stroke-width", "3.1");
    baseLine.setAttribute("stroke-linecap", "round");
    baseLine.setAttribute("vector-effect", "non-scaling-stroke");
    activeLayer.appendChild(baseLine);

    const dashOverlay = document.createElementNS(NS, "path");
    dashOverlay.setAttribute("d", mainPathD);
    dashOverlay.setAttribute("fill", "none");
    dashOverlay.setAttribute("stroke", "#FAF4E6");
    dashOverlay.setAttribute("stroke-width", "1.2");
    dashOverlay.setAttribute("stroke-dasharray", "6 7");
    dashOverlay.setAttribute("vector-effect", "non-scaling-stroke");
    activeLayer.appendChild(dashOverlay);

    const pinEls = route.stops.map(drawPin);

    if (!animate || reducedMotion) {
      if (viewportEl) viewportEl.classList.remove("flying");
      scalePins(pinEls, route.frame[2]);
      setViewBox(route.frame);
      return;
    }

    const mainArc = measureArc(mainSegs);
    const totalLen = mainArc.len;

    // Curve distance of each stop (each leg starts at a stop), so the camera's zoom
    // breathing and the pin drops happen exactly at the port junctions.
    const stopLens = mainArc.legs.map(l => l.start).concat([totalLen]);

    // The line that grows behind the dot; the full route line stays hidden until it lands.
    const growLine = baseLine.cloneNode(false);
    activeLayer.insertBefore(growLine, dashOverlay);
    baseLine.style.visibility = "hidden";
    dashOverlay.style.opacity = "0";

    // Side branches (e.g. the Manila galleons) are drawn after the main route lands,
    // with their own dot, so they read as part of the flight rather than appearing from nowhere.
    const branchSamples = branchEls.map(p => ({ el: p, d: p.getAttribute("d"), s: measureArc(p._segs) }));
    const branchTotal = branchSamples.reduce((a, b) => a + b.s.len, 0);
    branchSamples.forEach(b => { b.el.style.visibility = "hidden"; });
    branchPinEls.forEach(b => { b.el.style.opacity = "0"; });
    branchLabelEls.forEach(el => { el.style.opacity = "0"; });

    const tipDot = document.createElementNS(NS, "circle");
    tipDot.setAttribute("id", "flyTipDot");
    tipDot.setAttribute("r", "4.2");
    tipDot.setAttribute("fill", "#942B1A");
    tipDot.setAttribute("stroke", "#FAF4E6");
    tipDot.setAttribute("stroke-width", "1.8");
    tipDot.setAttribute("vector-effect", "non-scaling-stroke");
    pinsLayer.appendChild(tipDot);

    const branchDot = document.createElementNS(NS, "circle");
    branchDot.setAttribute("id", "flyBranchDot");
    branchDot.setAttribute("r", "3.4");
    branchDot.setAttribute("fill", "#82440A");
    branchDot.setAttribute("stroke", "#FAF4E6");
    branchDot.setAttribute("stroke-width", "1.4");
    branchDot.setAttribute("opacity", "0");
    pinsLayer.appendChild(branchDot);

    if (viewportEl) viewportEl.classList.add("flying");
    pinEls.forEach((g, idx) => { g.style.opacity = idx === 0 ? "1" : "0"; });

    const [ox, oy] = projectLonLat(route.stops[0].lon, route.stops[0].lat);
    const [dx, dy] = projectLonLat(route.stops[route.stops.length - 1].lon, route.stops[route.stops.length - 1].lat);
    tipDot.setAttribute("cx", ox);
    tipDot.setAttribute("cy", oy);
    growLine.setAttribute("d", arcPrefix(mainArc, 0).d);

    function clampCamera(cx, cy, cw) {
      const ch = cw / 2;
      const vx = Math.max(0, Math.min(1200 - cw, cx - cw / 2));
      const vy = Math.max(0, Math.min(600 - ch, cy - ch / 2));
      return [vx, vy, cw, ch];
    }

    const holdOrigin = 700;
    const flyMs = Math.max(6500, (route.stops.length - 1) * 1900);
    const holdDest = 900;
    const pullOutMs = 2000;
    const follow = !!route.followBranches && branchSamples.length > 0;
    const branchMs = branchSamples.length && !follow ? 3200 : 0;
    const tFly = holdOrigin;
    const tLand = tFly + flyMs;
    const tPull = tLand + holdDest;
    const tBranch = tPull + pullOutMs;
    // Followed branches: hold on the whole map, zoom in to the branch's start, fly the
    // camera along it with its own dot, then pull back so both routes show together.
    const holdFrameMs = 600;
    const zoomInMs = 1500;
    const bFlyMs = Math.max(5200, branchSamples.length * 2600);
    const bHoldMs = 800;
    const tZoomIn = tBranch + (follow ? holdFrameMs : 0);
    const tBFly = tZoomIn + (follow ? zoomInMs : 0);
    const tBHold = tBFly + (follow ? bFlyMs : 0);
    const tBPull = tBHold + (follow ? bHoldMs : 0);
    const tEnd = follow ? tBPull + pullOutMs : tBranch + branchMs;

    // Where each followed branch starts along the whole branch run; the camera cuts
    // (with a quick dip) where one branch ends and the next begins, e.g. at the map's
    // date-line edge on the Pacific crossing.
    const bStarts = [];
    let bAcc = 0;
    branchSamples.forEach(b => { bStarts.push(bAcc); bAcc += b.s.len; });
    const bLegs = [];
    branchSamples.forEach((b, i) => b.s.legs.forEach(l => bLegs.push({ start: bStarts[i] + l.start, len: l.len })));
    const branchScaled = branchPinEls.map(b => b.el).concat(branchLabelEls);

    function styleBranches(curW) {
      const f = Math.min(1, curW / 1172);
      branchSamples.forEach(b => {
        b.el.setAttribute("stroke-width", (1.9 * f).toFixed(3));
        b.el.setAttribute("stroke-dasharray", `${(5 * f).toFixed(3)} ${(4 * f).toFixed(3)}`);
      });
      scalePins(branchScaled, curW);
    }

    let bStartVB = null;
    let bEndVB = null;
    let bIdx = -1;
    const t0 = performance.now();

    let camX = ox;
    let camY = oy;
    let camW = 240;
    let endVB = clampCamera(dx, dy, 240);
    let landed = false;
    let pulledOut = false;

    const startVB = clampCamera(ox, oy, 240);
    setViewBox(startVB);
    scalePins(pinEls, 240);

    function land() {
      if (landed) return;
      landed = true;
      growLine.remove();
      baseLine.style.visibility = "";
      dashOverlay.style.opacity = "1";
      tipDot.setAttribute("opacity", "0");
      pinEls.forEach(g => { g.style.opacity = "1"; });
    }

    function drawBranches(along) {
      let left = along;
      let tip = null;
      let idx = -1;
      branchSamples.forEach((b, i) => {
        if (left <= 0) {
          b.el.style.visibility = "hidden";
          return;
        }
        const L = Math.min(b.s.len, left);
        const pr = arcPrefix(b.s, L);
        b.el.setAttribute("d", pr.d);
        b.el.style.visibility = "";
        tip = pr;
        idx = i;
        left -= b.s.len;
      });
      if (tip) {
        branchDot.setAttribute("cx", tip.x.toFixed(2));
        branchDot.setAttribute("cy", tip.y.toFixed(2));
        branchDot.setAttribute("opacity", "1");
        branchPinEls.forEach(bp => {
          if (Math.hypot(bp.x - tip.x, bp.y - tip.y) < 4) bp.el.style.opacity = "1";
        });
      }
      return { tip, idx };
    }

    function finish() {
      land();
      if (viewportEl) viewportEl.classList.remove("flying");
      svg.style.opacity = "";
      branchSamples.forEach(b => {
        b.el.setAttribute("d", b.d);
        b.el.style.visibility = "";
        b.el.setAttribute("stroke-width", "1.9");
        b.el.setAttribute("stroke-dasharray", "5 4");
      });
      branchPinEls.forEach(b => { b.el.style.opacity = "1"; b.el.removeAttribute("transform"); });
      branchLabelEls.forEach(el => { el.style.opacity = "1"; el.removeAttribute("transform"); });
      tipDot.remove();
      branchDot.remove();
      scalePins(pinEls, route.frame[2]);
      setViewBox(route.frame);
      animId = null;
    }

    function tick(now) {
      const elapsed = now - t0;

      if (elapsed < tFly) {
        setViewBox(startVB);
        scalePins(pinEls, 240);
      } else if (elapsed < tLand) {
        const flyRaw = Math.min(1, (elapsed - tFly) / flyMs);
        const u = flyRaw * 0.72 + easeInOut(flyRaw) * 0.28;
        const curLen = totalLen * u;
        const pr = arcPrefix(mainArc, curLen);
        growLine.setAttribute("d", pr.d);
        tipDot.setAttribute("cx", pr.x.toFixed(2));
        tipDot.setAttribute("cy", pr.y.toFixed(2));

        let legIdx = 0;
        for (let i = 0; i < stopLens.length - 1; i++) {
          if (curLen >= stopLens[i]) legIdx = i;
        }
        const legLen = Math.max(1, stopLens[legIdx + 1] - stopLens[legIdx]);
        const legFrac = Math.min(1, Math.max(0, (curLen - stopLens[legIdx]) / legLen));
        const targetW = 240 + Math.sin(Math.PI * legFrac) * Math.min(145, legLen * 0.42);

        camX += (pr.x - camX) * 0.16;
        camY += (pr.y - camY) * 0.16;
        camW += (targetW - camW) * 0.12;
        endVB = clampCamera(camX, camY, camW);
        setViewBox(endVB);
        scalePins(pinEls, camW);

        pinEls.forEach((g, idx) => {
          if (curLen >= stopLens[idx] - 5) g.style.opacity = "1";
        });
      } else if (elapsed < tPull) {
        land();
        camX += (dx - camX) * 0.18;
        camY += (dy - camY) * 0.18;
        camW += (240 - camW) * 0.15;
        endVB = clampCamera(camX, camY, camW);
        setViewBox(endVB);
        scalePins(pinEls, camW);
      } else if (elapsed < tBranch) {
        land();
        if (!pulledOut) {
          pulledOut = true;
          if (viewportEl) viewportEl.classList.remove("flying");
        }
        const pRaw = (elapsed - tPull) / pullOutMs;
        const pEase = pRaw < 0.5 ? 4 * pRaw * pRaw * pRaw : 1 - Math.pow(-2 * pRaw + 2, 3) / 2;
        const curVB = lerpVB(endVB, route.frame, pEase);
        setViewBox(curVB);
        scalePins(pinEls, curVB[2]);
      } else if (!follow && elapsed < tEnd) {
        setViewBox(route.frame);
        scalePins(pinEls, route.frame[2]);
        branchLabelEls.forEach(el => { el.style.opacity = "1"; });
        const bRaw = Math.min(1, (elapsed - tBranch) / branchMs);
        drawBranches(branchTotal * easeInOut(bRaw));
      } else if (follow && elapsed < tZoomIn) {
        land();
        setViewBox(route.frame);
        scalePins(pinEls, route.frame[2]);
      } else if (follow && elapsed < tBFly) {
        land();
        const s0 = branchSamples[0].s.legs[0].s;
        if (!bStartVB) {
          bStartVB = clampCamera(s0.x0, s0.y0, 240);
          if (viewportEl) viewportEl.classList.add("flying");
          branchLabelEls.forEach(el => { el.style.opacity = "1"; });
          branchDot.setAttribute("cx", s0.x0);
          branchDot.setAttribute("cy", s0.y0);
          branchDot.setAttribute("opacity", "1");
          branchPinEls.forEach(bp => {
            if (Math.hypot(bp.x - s0.x0, bp.y - s0.y0) < 4) bp.el.style.opacity = "1";
          });
        }
        const zRaw = (elapsed - tZoomIn) / zoomInMs;
        const curVB = lerpVB(route.frame, bStartVB, easeInOut(zRaw));
        setViewBox(curVB);
        scalePins(pinEls, curVB[2]);
        styleBranches(curVB[2]);
        camX = s0.x0;
        camY = s0.y0;
        camW = 240;
      } else if (follow && elapsed < tBHold) {
        const fRaw = Math.min(1, (elapsed - tBFly) / bFlyMs);
        const along = branchTotal * (fRaw * 0.72 + easeInOut(fRaw) * 0.28);
        const r = drawBranches(along);
        if (r.tip) {
          if (r.idx !== bIdx) {
            // New branch (e.g. re-entering at the map's other edge): cut the camera to it.
            if (bIdx !== -1) {
              camX = r.tip.x;
              camY = r.tip.y;
            }
            bIdx = r.idx;
          }
          let legI = 0;
          for (let i = 0; i < bLegs.length; i++) {
            if (along >= bLegs[i].start) legI = i;
          }
          const leg = bLegs[legI];
          const legFrac = Math.min(1, Math.max(0, (along - leg.start) / Math.max(1, leg.len)));
          const targetW = 240 + Math.sin(Math.PI * legFrac) * Math.min(145, leg.len * 0.42);
          camX += (r.tip.x - camX) * 0.16;
          camY += (r.tip.y - camY) * 0.16;
          camW += (targetW - camW) * 0.12;
        }
        let dip = 1;
        for (let i = 1; i < bStarts.length; i++) {
          dip = Math.min(dip, 0.2 + Math.abs(along - bStarts[i]) / 16);
        }
        svg.style.opacity = dip >= 1 ? "" : dip.toFixed(3);
        bEndVB = clampCamera(camX, camY, camW);
        setViewBox(bEndVB);
        scalePins(pinEls, camW);
        styleBranches(camW);
      } else if (follow && elapsed < tBPull) {
        const r = drawBranches(branchTotal);
        svg.style.opacity = "";
        if (r.tip) {
          camX += (r.tip.x - camX) * 0.18;
          camY += (r.tip.y - camY) * 0.18;
        }
        camW += (240 - camW) * 0.15;
        bEndVB = clampCamera(camX, camY, camW);
        setViewBox(bEndVB);
        scalePins(pinEls, camW);
        styleBranches(camW);
      } else if (follow && elapsed < tEnd) {
        if (viewportEl) viewportEl.classList.remove("flying");
        branchDot.setAttribute("opacity", "0");
        branchPinEls.forEach(b => { b.el.style.opacity = "1"; });
        const pRaw = (elapsed - tBPull) / pullOutMs;
        const pEase = pRaw < 0.5 ? 4 * pRaw * pRaw * pRaw : 1 - Math.pow(-2 * pRaw + 2, 3) / 2;
        const curVB = lerpVB(bEndVB || route.frame, route.frame, pEase);
        setViewBox(curVB);
        scalePins(pinEls, curVB[2]);
        styleBranches(curVB[2]);
      } else {
        finish();
        return;
      }

      animId = requestAnimationFrame(tick);
    }
    animId = requestAnimationFrame(tick);
  }

  document.querySelectorAll(".route-btn").forEach(btn => {
    btn.addEventListener("click", () => renderRoute(btn.getAttribute("data-route"), true));
  });
  document.getElementById("replayBtn").addEventListener("click", () => renderRoute(currentKey, true));
  document.getElementById("resetViewBtn").addEventListener("click", () => {
    renderRoute(currentKey, false);
    const allPins = Array.from(pinsLayer.querySelectorAll(".route-pin"));
    scalePins(allPins, 1200);
    setViewBox([0, 0, 1200, 600]);
  });

  // Initial static frame of Route 1 (Chili -> Goa & Thailand) framed clearly on load
  renderRoute("chili", false);
})();
</script>
<script>
(function() {
  const bar = document.getElementById("voyageProgress");
  const links = Array.from(document.querySelectorAll(".voyage-links a"));
  const sections = links.map(a => document.querySelector(a.getAttribute("href"))).filter(Boolean);

  function updateProgress() {
    const docH = document.documentElement.scrollHeight - window.innerHeight;
    const pct = docH > 0 ? Math.min(100, Math.max(0, (window.scrollY / docH) * 100)) : 0;
    if (bar) bar.style.width = pct.toFixed(1) + "%";
  }
  window.addEventListener("scroll", updateProgress, { passive: true });
  window.addEventListener("resize", updateProgress);
  updateProgress();

  if ("IntersectionObserver" in window && sections.length) {
    const obs = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          const id = "#" + e.target.id;
          links.forEach(a => a.classList.toggle("active", a.getAttribute("href") === id));
        }
      });
    }, { rootMargin: "-25% 0px -60% 0px" });
    sections.forEach(s => obs.observe(s));
  }
})();
</script>
</body>
</html>
"""

OUT_HTML.write_text(HTML_TEMPLATE.replace("__MAP_JSON__", MAP_JSON), encoding="utf-8")
print(f"Wrote {OUT_HTML} ({OUT_HTML.stat().st_size / 1024:.1f} KB)")
