#!/usr/bin/env python3
"""Gera guia/{,en,es}/index.html e as paginas imprimiveis kit/{,en,es}/*.html.

  python3 tools/gerar.py --dump-pt          -> tools/guia-pt.json (para traduzir)
  python3 tools/gerar.py                    -> constroi tudo (precisa de tools/guia-en.json e guia-es.json)
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from conteudo_pt import PT  # noqa: E402

SLUG = "continuidade-ciber"
REPO = "https://github.com/inematds/continuidade-ciber"
BASE = "https://linnoff88-dev.github.io/arckhe-continuidade-ciber"
LANGS = {
    "pt": dict(html="pt-BR", prefix="", kit="../kit/", mdkit=REPO + "/blob/main/kit/", rel="../", tgl="Alternar tema"),
    "en": dict(html="en", prefix="en/", kit="../../kit/en/", mdkit=REPO + "/blob/main/kit/en/", rel="../../", tgl="Toggle theme"),
    "es": dict(html="es", prefix="es/", kit="../../kit/es/", mdkit=REPO + "/blob/main/kit/es/", rel="../../", tgl="Cambiar tema"),
}
BRAND = {"pt": "Kit Continuidade", "en": "Continuity Kit", "es": "Kit de Continuidad"}
LABELS = {
    "pt": dict(print="Imprimir esta folha", back="Voltar ao guia", sheet="Folha", footer="Kit Continuidade, ARCKHÉ AI.CLUB. Material educativo: não garante segurança nem substitui consultoria técnica ou jurídica.", index="Kit Continuidade: folhas para imprimir", sel="Idioma"),
    "en": dict(print="Print this sheet", back="Back to the guide", sheet="Sheet", footer="Continuity Kit, ARCKHÉ AI.CLUB. Educational material: it does not guarantee security or replace technical or legal advice.", index="Continuity Kit: printable sheets", sel="Language"),
    "es": dict(print="Imprimir esta ficha", back="Volver a la guia", sheet="Ficha", footer="Kit de Continuidad, ARCKHÉ AI.CLUB. Material educativo: no garantiza seguridad ni reemplaza asesoria tecnica o juridica.", index="Kit de Continuidad: fichas para imprimir", sel="Idioma"),
}

CSS = r"""
  :root{--bg:#0c0c10;--bg2:#14141b;--card:#16161e;--line:#272730;--txt:#e9e9ee;--mut:#9a9aa6;--amb:#FACC15;--amb2:#f0c070;--sky:#38bdf8;--pro:#cbd5e1;--ok:#7CE0C6;color-scheme:dark}
  body.light{--bg:#f6f7f9;--bg2:#eceef2;--card:#ffffff;--line:#e1e3ea;--txt:#1a1a22;--mut:#5b5b68;--amb:#a16207;--amb2:#a16207;--sky:#0369a1;--pro:#b45309;--ok:#0E6B55;color-scheme:light}
  body.light .hero .glow{opacity:.5}
  body.light pre{background:#0e0e14;color:#d6d6e0}
  *{box-sizing:border-box}
  html{scroll-behavior:smooth}
  body{margin:0;background:var(--bg);color:var(--txt);font:16px/1.65 Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
  h1,h2,h3{font-family:Sora,sans-serif;line-height:1.15;margin:0}
  a{color:var(--amb);text-decoration:none}
  code,pre{font-family:"JetBrains Mono",monospace}
  .wrap{max-width:1160px;margin:0 auto;padding:0 22px}
  .mut{color:var(--mut)} .amb{color:var(--amb)}
  .chip{display:inline-block;font-size:.75rem;letter-spacing:.14em;text-transform:uppercase;color:var(--amb);font-weight:600;font-family:Sora}
  nav{position:sticky;top:0;z-index:30;backdrop-filter:blur(12px);background:rgba(12,12,16,.78);border-bottom:1px solid var(--line)}
  body.light nav{background:rgba(246,247,249,.85)}
  nav .wrap{display:flex;align-items:center;gap:22px;height:60px}
  nav .brand{display:flex;align-items:center;gap:8px;font-family:Sora;font-weight:800;letter-spacing:-.02em;color:var(--amb)}
  nav .brand .emoji{font-size:1.25rem}
  nav .sep{color:var(--mut);opacity:.45}
  nav .arckhé{color:var(--sky);font-weight:600;font-size:.88rem;font-family:Sora}
  nav .pro{color:var(--pro);font-weight:600;font-size:.88rem;font-family:Sora}
  nav .clubpro{display:inline-flex;align-items:center;gap:6px}
  nav .links{margin-left:auto;display:flex;align-items:center;gap:20px;font-size:.92rem}
  nav .links a.sec{color:var(--mut)} nav .links a.sec:hover{color:var(--txt)}
  .lang{display:inline-flex;gap:2px;font-family:Sora;font-size:.8rem}
  .lang a{color:var(--mut);padding:.2em .45em;border-radius:6px} .lang a.on{color:var(--amb);background:rgba(250,204,21,.12)}
  .tgl{background:var(--bg2);border:1px solid var(--line);color:var(--txt);width:38px;height:38px;border-radius:10px;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;font-size:1.05rem}
  .tgl:hover{border-color:var(--amb)}
  .btn{display:inline-block;background:#FACC15;color:#1a1206;font-weight:600;padding:.6em 1.05em;border-radius:10px;font-family:Sora}
  .btn.ghost{background:transparent;color:var(--txt);border:1px solid var(--line)}
  @media(max-width:860px){nav .links a.sec{display:none}}
  @media(max-width:520px){nav .wrap{gap:8px;padding:8px 14px;height:auto;flex-wrap:wrap} nav .links{gap:8px;margin-left:0;width:100%;justify-content:space-between} nav .btn{padding:.45em .7em;font-size:.82rem} .tgl{width:34px;height:34px}}
  .hero{position:relative;overflow:hidden;border-bottom:1px solid var(--line)}
  .hero .glow{position:absolute;inset:-40% -20% auto auto;width:70%;height:600px;background:radial-gradient(closest-side,rgba(250,204,21,.18),transparent 70%);pointer-events:none}
  .hero .wrap{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center;padding:74px 22px}
  .hero h1{font-size:clamp(2rem,4.6vw,3.2rem);font-weight:800;letter-spacing:-.025em}
  .hero p.lead{font-size:1.15rem;color:var(--mut);margin:1.1em 0 1.6em;max-width:44ch}
  .hero .cta{display:flex;gap:12px;flex-wrap:wrap}
  .hero aside{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:24px;box-shadow:0 30px 80px -30px #000;position:relative}
  body.light .hero aside{box-shadow:none}
  .hero aside h2{font-size:1.05rem;margin-bottom:.7em}
  .hero aside ul{margin:0;padding-left:1.1em;color:var(--mut)} .hero aside li{margin:.55em 0} .hero aside strong{color:var(--txt)}
  .resumo{padding:38px 0 34px;border-bottom:1px solid var(--line)}
  .resumo p{font-size:1.12rem;line-height:1.7;max-width:74ch;margin:.55em 0 0}
  @media(max-width:780px){.hero .wrap{grid-template-columns:1fr;padding:48px 22px}}
  section{padding:62px 0;border-bottom:1px solid var(--line)}
  section h2{font-size:clamp(1.5rem,3.4vw,2.1rem);font-weight:800;letter-spacing:-.02em}
  section .sub{color:var(--mut);margin:.6em 0 2em;max-width:62ch}
  section p.t{max-width:72ch}
  .grid{display:grid;gap:16px}
  .g3{grid-template-columns:repeat(3,1fr)} .g2{grid-template-columns:repeat(2,1fr)}
  @media(max-width:820px){.g3{grid-template-columns:1fr 1fr}}
  @media(max-width:600px){.g2,.g3{grid-template-columns:1fr}}
  .card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px}
  .card h3{font-size:1.05rem;margin-bottom:.4em}
  .card p{color:var(--mut);font-size:.95rem;margin:0}
  .card ul{margin:.6em 0 0;padding-left:1.15em;color:var(--mut);font-size:.95rem} .card li{margin:.35em 0}
  .card .when{display:inline-block;font-family:Sora;font-size:.75rem;letter-spacing:.12em;text-transform:uppercase;color:var(--amb);margin-bottom:.4em;font-weight:600}
  .callout{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--amb);border-radius:14px;padding:22px 24px}
  .callout p{margin:.5em 0;max-width:74ch}
  .small{font-size:.9rem;color:var(--mut)}
  .flow{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:10px}
  .flow span{background:var(--bg2);border:1px solid var(--line);border-radius:999px;padding:.45em .9em;font-size:.88rem;font-family:Sora;font-weight:600}
  .flow .arr{color:var(--amb);border:none;background:none;padding:0 .1em}
  pre{background:#0a0a0e;border:1px solid var(--line);border-radius:12px;padding:16px 18px;overflow:auto;font-size:.86rem;line-height:1.6;color:#d6d6e0;margin:.6em 0}
  .step{display:grid;grid-template-columns:46px minmax(0,1fr);gap:16px;margin-bottom:26px}
  .step>div,.card{min-width:0}
  p code,li code,td code{overflow-wrap:anywhere}
  .step .b{width:46px;height:46px;border-radius:12px;background:#FACC15;color:#1a1206;font-family:Sora;font-weight:800;font-size:1.25rem;display:flex;align-items:center;justify-content:center}
  .step h3{font-size:1.12rem;margin-bottom:.3em}
  .step p{color:var(--mut);margin:.2em 0 .7em}
  .techhead{background:var(--bg2);border-top:3px solid var(--amb);border-bottom:1px solid var(--line);padding:46px 0}
  .techhead h2{font-size:clamp(1.4rem,3vw,1.9rem);font-weight:800;margin:.3em 0}
  .techzone{background:var(--bg2)}
  .techzone section{border-bottom:1px solid var(--line)}
  .techzone .card{background:var(--card)}
  .kitlist{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
  @media(max-width:700px){.kitlist{grid-template-columns:1fr}}
  .kitlist li{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 16px;display:flex;gap:12px;align-items:center;justify-content:space-between}
  .kitlist .n{font-family:Sora;font-weight:800;color:var(--amb);min-width:1.6em}
  .kitlist .l{flex:1;font-weight:600} .kitlist .md{font-size:.8rem;color:var(--mut)}
  footer{padding:46px 0;text-align:center;color:var(--mut);font-size:.9rem}
  .pill{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:.3em .8em;font-size:.8rem;color:var(--mut);margin:0 4px}
"""


def page(lang, T):
    L = LANGS[lang]
    P = L["prefix"]
    selector = {
        "pt": '<a class="on" href="./">PT</a><a href="en/">EN</a><a href="es/">ES</a>',
        "en": '<a href="../">PT</a><a class="on" href="./">EN</a><a href="../es/">ES</a>',
        "es": '<a href="../">PT</a><a href="../en/">EN</a><a class="on" href="./">ES</a>',
    }[lang]

    def sub(s):
        return s.replace("{K}", L["kit"]).replace("{REPO}", REPO)

    files = sorted(p.name[:-3] for p in (ROOT / "kit").glob("*.md"))
    items = ""
    for i, (f, t) in enumerate(zip(files, T["kit_items"]), 1):
        items += '<li><span class="n">%02d</span><span class="l"><a href="%s%s.html">%s</a></span><a class="md" href="%s%s.md">%s</a></li>\n' % (
            i, L["kit"], f, html.escape(t), L["mdkit"], f, T["kit_md"])
    flow = '<span class="arr">→</span>'.join("<span>%s</span>" % html.escape(x) for x in T["fluxo"])
    # saida real do verificador no idioma
    cmd = "python3 verificador/verifica.py verificador/plano-exemplo.json --hoje 2026-11-13" + ("" if lang == "pt" else " --idioma " + lang)
    out = subprocess.run([sys.executable, str(ROOT / "verificador/verifica.py"), str(ROOT / "verificador/plano-exemplo.json"), "--hoje", "2026-11-13", "--idioma", lang],
                         capture_output=True, text=True, check=True).stdout.replace(str(ROOT) + "/", "")
    out_lines = out.splitlines()
    shown = "\n".join(out_lines[:2] + out_lines[3:]) if False else "\n".join(out_lines[1:6] + ["  ..."] + out_lines[-12:-2])
    t = lambda k: sub(T[k])  # noqa: E731

    doc = f"""<!DOCTYPE html>
<html lang="{L['html']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{T['title']}</title>
<meta name="description" content="{html.escape(T['meta'], quote=True)}">
<link rel="alternate" hreflang="pt-BR" href="{BASE}/guia/">
<link rel="alternate" hreflang="en" href="{BASE}/guia/en/">
<link rel="alternate" hreflang="es" href="{BASE}/guia/es/">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>

<nav><div class="wrap">
  <a class="brand" href="#top"><span class="emoji">🛡️</span> {BRAND[lang]}</a>
  <span class="sep">|</span>
  <span class="clubpro">
    <a class="arckhé" href="https://linnoff88-dev.github.io/arckhe-continuidade-ciber" target="_blank" rel="noopener">ARCKHÉ AI.CLUB</a>
    <span class="sep">-</span>
    <a class="pro" href="https://linnoff88-dev.github.io/arckhe-continuidade-ciber" target="_blank" rel="noopener">PRO</a>
  </span>
  <div class="links">
    <a class="sec" href="#caso">{T['nav_caso']}</a>
    <a class="sec" href="#tres">{T['nav_tres']}</a>
    <a class="sec" href="#horas">{T['nav_horas']}</a>
    <a class="sec" href="#lgpd">{T['nav_lgpd']}</a>
    <a class="sec" href="#tecnico">{T['nav_tec']}</a>
    <span class="lang">{selector}</span>
    <button class="tgl" id="themeToggle" aria-label="{L['tgl']}" title="{L['tgl']}">🌙</button>
    <a class="btn" href="{REPO}" target="_blank" rel="noopener">GitHub</a>
  </div>
</div></nav>

<header class="hero" id="top">
  <div class="glow"></div>
  <div class="wrap">
    <div>
      <span class="chip">{T['chip']}</span>
      <h1>{T['h1']}</h1>
      <p class="lead">{T['lead']}</p>
      <div class="cta">
        <a class="btn" href="#caso">{T['cta1']}</a>
        <a class="btn ghost" href="#kit">{T['cta2']}</a>
      </div>
    </div>
    <aside><h2>{T['hero_card_t']}</h2><ul>{T['hero_card']}</ul></aside>
  </div>
</header>

<section id="resumo" class="resumo"><div class="wrap">
  <span class="chip">{T['resumo_chip']}</span>
  <p>{T['resumo']}</p>
</div></section>

<!-- VIDEO: explicavideo do Kit Continuidade (explicavideos v2 + avatar do Nei). A fase 2 do video coloca aqui o embed 16:9 do YouTube (secao #video, chip Video, titulo "Entenda em N minutos"), nos 3 idiomas. -->

<section id="caso"><div class="wrap">
  <span class="chip">{T['caso_chip']}</span>
  <h2>{T['caso_h2']}</h2>
  <div class="callout" style="margin-top:1.6em">
    <p>{T['caso_p1']}</p>
    <p>{T['caso_p2']}</p>
    <p class="small">{T['caso_nota']}</p>
  </div>
</div></section>

<section id="tres"><div class="wrap">
  <span class="chip">{T['tres_chip']}</span>
  <h2>{T['tres_h2']}</h2>
  <p class="sub">{T['tres_sub']}</p>
  <div class="grid g3">
    <div class="card"><span class="when">1</span><h3>{T['p1_t']}</h3><p>{T['p1_d']}</p><ul>{T['p1_l']}</ul></div>
    <div class="card"><span class="when">2</span><h3>{T['p2_t']}</h3><p>{T['p2_d']}</p><ul>{T['p2_l']}</ul></div>
    <div class="card"><span class="when">3</span><h3>{T['p3_t']}</h3><p>{T['p3_d']}</p><ul>{T['p3_l']}</ul></div>
  </div>
  <p style="margin-top:26px"><a class="btn" href="#kit">{T['tres_btn']}</a></p>
</div></section>

<section id="horas"><div class="wrap">
  <span class="chip">{T['horas_chip']}</span>
  <h2>{T['horas_h2']}</h2>
  <p class="sub">{T['horas_sub']}</p>
  <div class="grid g3">
    <div class="card"><span class="when">0 - 1 h</span><h3>{T['h0_t']}</h3><ul>{T['h0_l']}</ul></div>
    <div class="card"><span class="when">1 - 4 h</span><h3>{T['h1_t']}</h3><ul>{T['h1_l']}</ul></div>
    <div class="card"><span class="when">4 - 24 h</span><h3>{T['h4_t']}</h3><ul>{T['h4_l']}</ul></div>
  </div>
</div></section>

<section id="lgpd"><div class="wrap">
  <span class="chip">{T['lgpd_chip']}</span>
  <h2>{T['lgpd_h2']}</h2>
  <div class="callout" style="margin-top:1.6em">
    <p>{T['lgpd_p1']}</p>
    <p>{T['lgpd_p2']}</p>
    <p>{T['lgpd_p3']}</p>
  </div>
</div></section>

<div id="tecnico" class="techhead"><div class="wrap">
  <span class="chip">{T['tec_chip']}</span>
  <h2>{T['tec_h2']}</h2>
  <p class="mut" style="margin:0">{T['tec_p']}</p>
</div></div>

<div class="techzone">

<section id="kit"><div class="wrap">
  <span class="chip">{T['kit_chip']}</span>
  <h2>{T['kit_h2']}</h2>
  <p class="sub">{T['kit_sub']}</p>
  <ul class="kitlist">
{items}  </ul>
  <p style="margin-top:22px"><a class="btn" href="{REPO}/archive/refs/heads/main.zip">{T['kit_zip']}</a></p>
</div></section>

<section id="fluxo"><div class="wrap">
  <span class="chip">{T['fluxo_chip']}</span>
  <h2>{T['fluxo_h2']}</h2>
  <p class="sub">{T['fluxo_sub']}</p>
  <div class="flow">{flow}</div>
</div></section>

<section id="pre"><div class="wrap">
  <span class="chip">{T['pre_chip']}</span>
  <h2>{T['pre_h2']}</h2>
  <div class="grid g3" style="margin-top:1.6em">
    <div class="card"><h3>{T['pre1_t']}</h3><p>{T['pre1_p']}</p></div>
    <div class="card"><h3>{T['pre2_t']}</h3><p>{T['pre2_p']}</p></div>
    <div class="card"><h3>{T['pre3_t']}</h3><p>{T['pre3_p']}</p></div>
  </div>
</div></section>

<section id="guia"><div class="wrap">
  <span class="chip">{T['guia_chip']}</span>
  <h2>{T['guia_h2']}</h2>
  <p class="sub">{T['guia_sub']}</p>

  <div class="step"><div class="b">1</div><div><h3>{T['s1_t']}</h3><p>{T['s1_p']}</p><pre>{html.escape(T['s1_c'])}</pre></div></div>
  <div class="step"><div class="b">2</div><div><h3>{T['s2_t']}</h3><p>{T['s2_p']}</p><pre>{html.escape(T['s2_c'])}</pre></div></div>
  <div class="step"><div class="b">3</div><div><h3>{T['s3_t']}</h3><p>{T['s3_p']}</p><pre>{html.escape(T['s3_c'])}</pre></div></div>
  <div class="step"><div class="b">4</div><div><h3>{T['s4_t']}</h3><p>{T['s4_p']}</p><pre>{html.escape(cmd)}</pre><pre>{html.escape(shown)}</pre><p class="small">{T['s4_note']}</p></div></div>
  <div class="step"><div class="b">5</div><div><h3>{T['s5_t']}</h3><p>{T['s5_p']}</p></div></div>

  <div class="card"><h3>{T['nota_t']}</h3><p>{T['nota_p']}</p></div>
</div></section>

<section id="limites"><div class="wrap">
  <span class="chip">{T['lim_chip']}</span>
  <h2>{T['lim_h2']}</h2>
  <div class="grid g3" style="margin-top:1.6em">
    <div class="card"><h3>{T['lim1_t']}</h3><p>{T['lim1_p']}</p></div>
    <div class="card"><h3>{T['lim2_t']}</h3><p>{T['lim2_p']}</p></div>
    <div class="card"><h3>{T['lim3_t']}</h3><p>{T['lim3_p']}</p></div>
  </div>
</div></section>

</div>

<footer>
  <div class="wrap">
    <div class="pill">HTML</div><div class="pill">Markdown</div><div class="pill">Python 3</div>
    <p style="margin-top:18px">{BRAND[lang]} · {T['foot_nota']} ·
      <a href="{REPO}">{T['foot_repo']}</a> ·
      <a href="https://linnoff88-dev.github.io/arckhe-continuidade-ciber">Arckhé AI.CLUB</a></p>
  </div>
</footer>

<script>
  (function(){{
    var KEY='{SLUG}-theme';
    var b=document.body, t=document.getElementById('themeToggle');
    if(localStorage.getItem(KEY)==='light'){{ b.classList.add('light'); t.textContent='☀️'; }}
    t.addEventListener('click',function(){{
      var light=b.classList.toggle('light');
      t.textContent=light?'☀️':'🌙';
      localStorage.setItem(KEY, light?'light':'dark');
    }});
  }})();
</script>
</body>
</html>
"""
    return sub(doc)


# ---------- kit: markdown simples -> html imprimivel ----------
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s


def md2html(md):
    out, lines, i = [], md.splitlines(), 0
    title = ""
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("# "):
            title = ln[2:].strip()
            out.append("<h1>%s</h1>" % inline(title))
        elif ln.startswith("## "):
            out.append("<h2>%s</h2>" % inline(ln[3:]))
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], [r for r in rows[2:]]
            t = "<table><thead><tr>%s</tr></thead><tbody>" % "".join("<th>%s</th>" % inline(c) for c in head)
            for r in body:
                t += "<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r)
            out.append(t + "</tbody></table>")
            continue
        elif ln.startswith("> "):
            q = []
            while i < len(lines) and (lines[i].startswith(">")):
                q.append(lines[i][1:].strip())
                i += 1
            paras, cur = [], []
            for x in q:
                if x:
                    cur.append(x)
                elif cur:
                    paras.append(" ".join(cur)); cur = []
            if cur:
                paras.append(" ".join(cur))
            out.append("<blockquote>%s</blockquote>" % "".join("<p>%s</p>" % inline(p) for p in paras))
            continue
        elif re.match(r"- \[[ x]\] ", ln):
            items = []
            while i < len(lines) and re.match(r"- \[[ x]\] ", lines[i]):
                items.append(lines[i][6:])
                i += 1
            out.append('<ul class="chk">%s</ul>' % "".join('<li><span class="box"></span><span>%s</span></li>' % inline(x) for x in items))
            continue
        elif ln.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(lines[i][2:]); i += 1
            out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(x) for x in items))
            continue
        elif re.match(r"\d+\. ", ln):
            items = []
            while i < len(lines) and re.match(r"\s*\d+\. ", lines[i]):
                items.append(re.sub(r"^\s*\d+\. ", "", lines[i])); i += 1
            out.append("<ol>%s</ol>" % "".join("<li>%s</li>" % inline(x) for x in items))
            continue
        elif ln.startswith("  ") and re.match(r"\s+\d+\. ", ln):
            i += 1
            continue
        else:
            out.append("<p>%s</p>" % inline(ln))
        i += 1
    return title, "\n".join(out)


KITCSS = r"""
 :root{color-scheme:light}
 *{box-sizing:border-box}
 body{margin:0;background:#f4f4f1;color:#16161a;font:16px/1.55 Inter,system-ui,sans-serif}
 .sheet{max-width:820px;margin:24px auto;background:#fff;padding:36px 44px;border:1px solid #ddd}
 h1{font-family:Sora,sans-serif;font-size:1.9rem;margin:.2em 0 .5em;letter-spacing:-.02em}
 h2{font-family:Sora,sans-serif;font-size:1.2rem;margin:1.5em 0 .5em;padding-bottom:.2em;border-bottom:2px solid #FACC15}
 p{margin:.6em 0} code{font-family:"JetBrains Mono",monospace;background:#f1f1ee;padding:0 .25em;border-radius:4px}
 table{border-collapse:collapse;width:100%;margin:.8em 0;font-size:.92rem}
 th,td{border:1px solid #888;padding:7px 8px;text-align:left;vertical-align:top;min-height:2.2em}
 th{background:#f6e9a5;font-family:Sora,sans-serif;font-size:.85rem}
 td{height:2.4em}
 blockquote{margin:1em 0;padding:.4em 1.1em;border-left:4px solid #FACC15;background:#faf7e6}
 ul,ol{padding-left:1.3em} li{margin:.3em 0}
 ul.chk{list-style:none;padding-left:0} ul.chk li{display:flex;gap:10px;align-items:flex-start}
 .box{flex:0 0 16px;width:16px;height:16px;border:2px solid #16161a;border-radius:3px;margin-top:.28em}
 .bar{max-width:820px;margin:16px auto 0;display:flex;gap:12px;justify-content:space-between;font-size:.9rem;padding:0 4px}
 .bar a{color:#854d0e;text-decoration:underline;text-decoration-color:#FACC15;text-decoration-thickness:3px}
 .bar button{background:#FACC15;border:0;border-radius:10px;padding:.5em 1em;font-weight:600;cursor:pointer;font-family:Sora,sans-serif;color:#1a1206}
 .foot{max-width:820px;margin:0 auto 30px;font-size:.8rem;color:#555;padding:0 4px}
 @media print{body{background:#fff} .sheet{margin:0;border:0;padding:0;max-width:none} .bar,.foot{display:none} h1,h2,table,blockquote{break-inside:avoid} body{font-size:12pt}}
 @media(max-width:600px){.sheet{padding:22px 18px;margin:12px 6px}}
"""


def kit_pages():
    for lang in LANGS:
        src = ROOT / "kit" / ("" if lang == "pt" else lang)
        lab = LABELS[lang]
        guide = "../guia/" if lang == "pt" else "../../guia/%s/" % lang
        guide = "../guia/" if lang == "pt" else "../../guia/%s/" % lang
        index = []
        for md in sorted(src.glob("[0-9][0-9]-*.md")):
            title, body = md2html(md.read_text(encoding="utf-8"))
            h = f"""<!DOCTYPE html>
<html lang="{LANGS[lang]['html']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | {BRAND[lang]}</title>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@600;800&family=Inter:wght@400;600&family=JetBrains+Mono:wght@400&display=swap" rel="stylesheet">
<style>{KITCSS}</style></head><body>
<div class="bar"><a href="{guide}">{lab['back']}</a><button onclick="window.print()">{lab['print']}</button></div>
<main class="sheet">
{body}
</main>
<div class="foot">{lab['footer']}</div>
</body></html>
"""
            (src / (md.stem + ".html")).write_text(h, encoding="utf-8")
            index.append((md.stem, title))
        lis = "".join('<li><a href="%s.html">%s</a></li>' % (s, html.escape(t)) for s, t in index)
        (src / "index.html").write_text(f"""<!DOCTYPE html>
<html lang="{LANGS[lang]['html']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{lab['index']}</title>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@600;800&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>{KITCSS}</style></head><body>
<div class="bar"><a href="{guide}">{lab['back']}</a></div>
<main class="sheet"><h1>{lab['index']}</h1><ol>{lis}</ol></main>
<div class="foot">{lab['footer']}</div></body></html>
""", encoding="utf-8")


def main():
    if "--dump-pt" in sys.argv:
        (ROOT / "tools/guia-pt.json").write_text(json.dumps(PT, ensure_ascii=False, indent=1), encoding="utf-8")
        return
    for lang in LANGS:
        T = PT if lang == "pt" else json.loads((ROOT / ("tools/guia-%s.json" % lang)).read_text(encoding="utf-8"))
        miss = set(PT) - set(T)
        if miss:
            sys.exit("faltam chaves em %s: %s" % (lang, sorted(miss)))
        d = ROOT / "guia" / ("" if lang == "pt" else lang)
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(lang, T), encoding="utf-8")
    kit_pages()
    print("ok")


if __name__ == "__main__":
    main()
