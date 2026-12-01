# Kit de Continuidad (ARCKH�)

**�Y?��Y?� [Português](README.md) · �Y?��Y?� [English](README.en.md) · �Y?��Y?� [Español](README.es.md)**

## Qué es

Cuando un sistema cae o llega un ataque, el daño depende de lo que estaba listo antes. El Kit de Continuidad es un conjunto gratuito de fichas para imprimir y un verificador simple, hecho para pequeñas empresas, municipios y profesionales independientes. Ayuda a definir qué no puede parar, quién decide, cómo proteger los datos y qué hacer en las primeras 24 horas. Para empezar bastan papel, lápiz y media hora con el equipo. Es material educativo y no reemplaza la asesoría técnica ni jurídica.

## Guía de uso

Guía completa: **https://linnoff88-dev.github.io/arckhe-continuidade-ciber/

## Uso rápido

```bash
git clone https://github.com/linnoff88-dev/arckhe-continuidade-ciber.git
cd continuidade-ciber
cp verificador/plano-modelo.json meu-plano.json     # complete con los datos de su plan
python3 verificador/verifica.py verificador/plano-exemplo.json --hoje 2026-11-13   # vea la nota y lo que falta (ejemplo ficticio)
```

## Contenido

- `guia/`: la página de la guía en PT, EN y ES.
- `kit/`: 10 fichas para imprimir (HTML y Markdown); los otros idiomas están en `kit/en/` y `kit/es/`.
- `verificador/`: `verifica.py` (Python 3, solo lectura, sin red), `plano-modelo.json` y `plano-exemplo.json`. Use `--idioma es` para mensajes en español.
- `tools/`: generador de las páginas.

## Aviso

Material educativo, gratuito y abierto (ARCKH� AI). No garantiza seguridad ni reemplaza la asesoría técnica o jurídica. Los incidentes con datos personales se rigen por la LGPD brasileña y la ANPD: confirme plazos y reglas vigentes en el sitio de la ANPD o con un profesional.
