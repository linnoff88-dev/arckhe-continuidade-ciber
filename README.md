# Kit Continuidade (INEMA)

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="48" />
  <p><strong>Arckhé AI</strong></p>
</div>


**ðŸ‡§ðŸ‡· [PortuguÃªs](README.md) Â· ðŸ‡ºðŸ‡¸ [English](README.en.md) Â· ðŸ‡ªðŸ‡¸ [EspaÃ±ol](README.es.md)**

## O que Ã©

Quando o sistema cai ou um ataque chega, o estrago depende do que estava pronto antes. O Kit Continuidade Ã© um conjunto gratuito de folhas para imprimir e de um verificador simples, feito para pequenas empresas, prefeituras e profissionais autÃ´nomos. Ele ajuda a definir o que nÃ£o pode parar, quem decide, como proteger os dados e o que fazer nas primeiras 24 horas. Para comeÃ§ar basta papel, caneta e meia hora com a equipe. Ã‰ material educativo e nÃ£o substitui consultoria tÃ©cnica ou jurÃ­dica.

## Guia de uso

Guia completo: **https://inematds.github.io/continuidade-ciber/guia/**

## Uso rÃ¡pido

```bash
git clone https://github.com/inematds/continuidade-ciber.git
cd continuidade-ciber
cp verificador/plano-modelo.json meu-plano.json     # preencha com os dados do seu plano
python3 verificador/verifica.py verificador/plano-exemplo.json --hoje 2026-11-13   # veja a nota e o que falta (exemplo fictÃ­cio)
```

## ConteÃºdo

- `guia/`: a pÃ¡gina do guia em PT, EN e ES.
- `kit/`: 10 folhas para imprimir (HTML e Markdown), em `kit/en/` e `kit/es/` nos outros idiomas.
- `verificador/`: `verifica.py` (Python 3, sÃ³ leitura, sem rede), `plano-modelo.json` e `plano-exemplo.json`.
- `tools/`: gerador das pÃ¡ginas.

## Aviso

Material educativo, gratuito e aberto (INEMA.CLUB). NÃ£o garante seguranÃ§a nem substitui consultoria tÃ©cnica ou jurÃ­dica. Incidente com dado pessoal tem regras da LGPD e da ANPD: confirme prazos e regras atuais no site da ANPD ou com um profissional.

---

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="32" />
  <p><strong>Arckhé AI</strong></p>
</div>