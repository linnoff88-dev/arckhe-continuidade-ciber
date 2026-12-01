[![arckhe-continuidade-ciber — ARCKHÉ AI](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-continuidade-ciber/guia/index.html)

# Kit Continuidade (ARCKHÉ AI)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Quando o sistema cai ou um ataque chega, o estrago depende do que estava pronto antes. O Kit Continuidade é um conjunto gratuito de folhas para imprimir e de um verificador simples, feito para pequenas empresas, prefeituras e profissionais autônomos. Ele ajuda a definir o que não pode parar, quem decide, como proteger os dados e o que fazer nas primeiras 24 horas. Para começar basta papel, caneta e meia hora com a equipe. É material educativo e não substitui consultoria técnica ou jurídica.

## Guia de uso

Guia completo: **https://linnoff88-dev.github.io/arckhe-continuidade-ciber/guia/**

## Uso rápido

```bash
git clone https://github.com/linnoff88-dev/arckhe-continuidade-ciber.git
cd continuidade-ciber
cp verificador/plano-modelo.json meu-plano.json     # preencha com os dados do seu plano
python3 verificador/verifica.py verificador/plano-exemplo.json --hoje 2026-11-13   # veja a nota e o que falta (exemplo fictício)
```

## Conteúdo

- `guia/`: a página do guia em PT, EN e ES.
- `kit/`: 10 folhas para imprimir (HTML e Markdown), em `kit/en/` e `kit/es/` nos outros idiomas.
- `verificador/`: `verifica.py` (Python 3, só leitura, sem rede), `plano-modelo.json` e `plano-exemplo.json`.
- `tools/`: gerador das páginas.

## Aviso

Material educativo, gratuito e aberto (ARCKHÉ AI). Não garante segurança nem substitui consultoria técnica ou jurídica. Incidente com dado pessoal tem regras da LGPD e da ANPD: confirme prazos e regras atuais no site da ANPD ou com um profissional.
