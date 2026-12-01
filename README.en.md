# Continuity Kit (ARCKHÉ)

**ðŸ‡§ðŸ‡· [Português](README.md) Â· ðŸ‡ºðŸ‡¸ [English](README.en.md) Â· ðŸ‡ªðŸ‡¸ [Espaê±ol](README.es.md)**

## What it is

When a system goes down or an attack hits, the damage depends on what was ready beforehand. The Continuity Kit is a free set of printable sheets and a simple checker, made for small businesses, city halls and independent professionals. It helps you define what cannot stop, who decides, how to protect your data and what to do in the first 24 hours. All you need to start is paper, a pen and half an hour with your team. It is educational material and does not replace technical or legal advice.

## User guide

Full guide: **https://linnoff88-dev.github.io/arckhe-continuidade-ciber/

## Quick start

```bash
git clone https://github.com/linnoff88-dev/arckhe-continuidade-ciber.git
cd continuidade-ciber
cp verificador/plano-modelo.json meu-plano.json     # fill in with your plan data
python3 verificador/verifica.py verificador/plano-exemplo.json --hoje 2026-11-13   # see the score and what is missing (fictional example)
```

## Contents

- `guia/`: the guide page in PT, EN and ES.
- `kit/`: 10 printable sheets (HTML and Markdown); the other languages are in `kit/en/` and `kit/es/`.
- `verificador/`: `verifica.py` (Python 3, read-only, no network), `plano-modelo.json` and `plano-exemplo.json`. Use `--idioma en` for English messages.
- `tools/`: page generator.

## Notice

Free, open educational material (ARCKHÉ AI). It does not guarantee security or replace technical or legal advice. Incidents involving personal data fall under Brazilian LGPD and ANPD rules: check current deadlines and rules on the ANPD website or with a professional.
