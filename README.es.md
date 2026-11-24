# Kit de Continuidad (ARCKHÉ)

**ðŸ‡§ðŸ‡· [PortuguÃªs](README.md) Â· ðŸ‡ºðŸ‡¸ [English](README.en.md) Â· ðŸ‡ªðŸ‡¸ [EspaÃ±ol](README.es.md)**

## QuÃ© es

Cuando un sistema cae o llega un ataque, el daÃ±o depende de lo que estaba listo antes. El Kit de Continuidad es un conjunto gratuito de fichas para imprimir y un verificador simple, hecho para pequeÃ±as empresas, municipios y profesionales independientes. Ayuda a definir quÃ© no puede parar, quiÃ©n decide, cÃ³mo proteger los datos y quÃ© hacer en las primeras 24 horas. Para empezar bastan papel, lÃ¡piz y media hora con el equipo. Es material educativo y no reemplaza la asesorÃ­a tÃ©cnica ni jurÃ­dica.

## GuÃ­a de uso

GuÃ­a completa: **https://linnoff88-dev.github.io/

## Uso rÃ¡pido

```bash
git clone https://github.com/linnoff88-dev/continuidade-ciber.git
cd continuidade-ciber
cp verificador/plano-modelo.json meu-plano.json     # complete con los datos de su plan
python3 verificador/verifica.py verificador/plano-exemplo.json --hoje 2026-11-13   # vea la nota y lo que falta (ejemplo ficticio)
```

## Contenido

- `guia/`: la pÃ¡gina de la guÃ­a en PT, EN y ES.
- `kit/`: 10 fichas para imprimir (HTML y Markdown); los otros idiomas estÃ¡n en `kit/en/` y `kit/es/`.
- `verificador/`: `verifica.py` (Python 3, solo lectura, sin red), `plano-modelo.json` y `plano-exemplo.json`. Use `--idioma es` para mensajes en espaÃ±ol.
- `tools/`: generador de las pÃ¡ginas.

## Aviso

Material educativo, gratuito y abierto (ARCKHÉ AI). No garantiza seguridad ni reemplaza la asesorÃ­a tÃ©cnica o jurÃ­dica. Los incidentes con datos personales se rigen por la LGPD brasileÃ±a y la ANPD: confirme plazos y reglas vigentes en el sitio de la ANPD o con un profesional.
