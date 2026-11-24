#!/usr/bin/env python3
"""Verificador do Kit Continuidade (ARCKHÉ).

Le um plano.json preenchido e da uma nota de 0 a 10, dizendo o que falta.
So leitura: nao grava nada, nao usa rede, so a biblioteca padrao do Python 3.

Uso:
    python3 verifica.py plano.json
    python3 verifica.py plano.json --idioma en      (pt, en ou es)
    python3 verifica.py plano.json --hoje 2026-11-13 (data de referencia, para testes)
    python3 verifica.py plano.json --json            (saida em JSON)
    python3 verifica.py plano.json --minimo 7        (codigo de saida 1 se a nota ficar abaixo)

E uma ajuda educativa: nota alta nao garante seguranca e nao substitui consultoria tecnica ou juridica.
"""
import argparse
import json
import sys
from datetime import date, datetime

JANELA_DIAS = 180  # revisoes e testes mais velhos que isso nao contam

# nome da checagem em 3 idiomas
NOMES = {
    "servicos": ("Os 5 servicos que nao podem parar", "The 5 services that cannot stop", "Los 5 servicios que no pueden parar"),
    "papeis": ("Quem decide e quem faz (papeis)", "Who decides and who acts (roles)", "Quien decide y quien actua (roles)"),
    "contatos": ("Contatos fora do sistema, em papel", "Contacts outside the system, on paper", "Contactos fuera del sistema, en papel"),
    "plano24h": ("Plano das primeiras 24 horas", "First 24 hours plan", "Plan de las primeras 24 horas"),
    "backup321": ("Backup 3-2-1", "3-2-1 backup", "Copia de seguridad 3-2-1"),
    "restauracao": ("Teste de restauracao recente", "Recent restore test", "Prueba de restauracion reciente"),
    "senhas": ("Senhas fortes e segundo fator", "Strong passwords and second factor", "Contrasenas fuertes y segundo factor"),
    "atualizacoes": ("Atualizacoes em dia", "Updates up to date", "Actualizaciones al dia"),
    "acessos": ("Acesso minimo revisado", "Least-privilege access reviewed", "Acceso minimo revisado"),
    "fornecedores": ("Fornecedores criticos listados", "Critical suppliers listed", "Proveedores criticos listados"),
    "modo_manual": ("Modo manual (fichas em papel)", "Manual mode (paper forms)", "Modo manual (fichas en papel)"),
    "aviso": ("Aviso a clientes e cidadaos pronto", "Customer and citizen notice ready", "Aviso a clientes y ciudadanos listo"),
    "registro": ("Registro do incidente pronto", "Incident log ready", "Registro del incidente listo"),
    "simulado": ("Simulado no ultimo trimestre", "Drill in the last quarter", "Simulacro en el ultimo trimestre"),
    "lgpd": ("Dados pessoais e LGPD", "Personal data and LGPD", "Datos personales y LGPD"),
}

# mensagens de "falta" em 3 idiomas (formatadas com .format)
MSG = {
    "vazio": ("campo ausente ou vazio: {c}", "missing or empty field: {c}", "campo ausente o vacio: {c}"),
    "pouco": ("so {n} de {m} itens completos em {c}", "only {n} of {m} complete items in {c}", "solo {n} de {m} elementos completos en {c}"),
    "falso": ("{c} precisa estar marcado como true", "{c} must be set to true", "{c} debe estar en true"),
    "velho": ("{c} sem data valida dos ultimos {d} dias", "{c} has no valid date within the last {d} days", "{c} sin fecha valida en los ultimos {d} dias"),
    "menos": ("{c} deve ser pelo menos {m} (esta {n})", "{c} must be at least {m} (is {n})", "{c} debe ser al menos {m} (es {n})"),
    "igual": ("{c} deve ser pessoas diferentes", "{c} must be different people", "{c} deben ser personas distintas"),
}
IDX = {"pt": 0, "en": 1, "es": 2}
UI = {
    "pt": ("Nota do plano", "Falta", "Tudo certo", "Arquivo", "Esta nota e uma ajuda educativa: nao garante seguranca nem substitui consultoria tecnica ou juridica."),
    "en": ("Plan score", "Missing", "All good", "File", "This score is an educational aid: it does not guarantee security or replace technical or legal advice."),
    "es": ("Nota del plan", "Falta", "Todo bien", "Archivo", "Esta nota es una ayuda educativa: no garantiza seguridad ni reemplaza asesoria tecnica o juridica."),
}


def texto(v):
    return isinstance(v, str) and v.strip() != "" and not v.strip().startswith("<")


def e_true(v):
    return v is True


def data_recente(v, hoje, janela=JANELA_DIAS):
    if not texto(v):
        return False
    try:
        d = datetime.strptime(v.strip(), "%Y-%m-%d").date()
    except ValueError:
        return False
    return 0 <= (hoje - d).days <= janela


def get(d, *chaves):
    for c in chaves:
        if not isinstance(d, dict):
            return None
        d = d.get(c)
    return d


class Res:
    def __init__(self, chave):
        self.chave = chave
        self.pontos = 0.0
        self.falta = []  # tuplas (tipo, kwargs)

    def add(self, tipo, **kw):
        self.falta.append((tipo, kw))


def checa_lista(res, itens, campos, minimo, nome):
    """Conta itens completos (todos os campos com texto). Pontos = completos/minimo, no maximo 1."""
    ok = 0
    if isinstance(itens, list):
        for it in itens:
            if isinstance(it, dict) and all(texto(it.get(c)) for c in campos):
                ok += 1
    res.pontos = min(ok / minimo, 1.0)
    if ok < minimo:
        res.add("pouco", n=ok, m=minimo, c=nome)


def checa_bools(res, base, caminhos):
    """Cada booleano true vale partes iguais."""
    ok = 0
    for caminho in caminhos:
        if e_true(get(base, *caminho)):
            ok += 1
        else:
            res.add("falso", c=".".join(caminho))
    res.pontos = ok / len(caminhos)


def avalia(p, hoje):
    r = {}

    # 1. servicos criticos: 5 itens com nome, responsavel, se_cair_fazemos
    r["servicos"] = Res("servicos")
    checa_lista(r["servicos"], p.get("servicos_criticos"), ("nome", "responsavel", "se_cair_fazemos"), 5, "servicos_criticos")

    # 2. papeis
    x = r["papeis"] = Res("papeis")
    papeis = p.get("papeis") or {}
    campos = ("decisor_incidente", "substituto", "comunicacao", "tecnico")
    ok = 0
    for c in campos:
        if texto(papeis.get(c)):
            ok += 1
        else:
            x.add("vazio", c="papeis." + c)
    pts = ok / len(campos)
    if texto(papeis.get("decisor_incidente")) and papeis.get("decisor_incidente", "").strip().lower() == str(papeis.get("substituto", "")).strip().lower():
        x.add("igual", c="decisor_incidente / substituto")
        pts = max(pts - 0.25, 0)
    x.pontos = pts

    # 3. contatos fora do sistema
    x = r["contatos"] = Res("contatos")
    cont = p.get("contatos_fora_do_sistema") or {}
    checa_lista(x, cont.get("contatos"), ("nome", "funcao", "telefone"), 5, "contatos_fora_do_sistema.contatos")
    base = x.pontos
    if not e_true(cont.get("copia_impressa")):
        x.add("falso", c="contatos_fora_do_sistema.copia_impressa")
        base *= 0.5
    x.pontos = base

    # 4. plano 24h
    x = r["plano24h"] = Res("plano24h")
    plano = p.get("plano_24h") or {}
    fases = ("hora_0_a_1", "hora_1_a_4", "hora_4_a_24")
    soma = 0.0
    for f in fases:
        acoes = [a for a in (plano.get(f) or []) if texto(a)] if isinstance(plano.get(f), list) else []
        soma += min(len(acoes) / 3, 1.0)
        if len(acoes) < 3:
            x.add("pouco", n=len(acoes), m=3, c="plano_24h." + f)
    x.pontos = soma / len(fases)

    # 5. backup 3-2-1
    x = r["backup321"] = Res("backup321")
    b = p.get("backup") or {}
    pts = 0.0
    n = b.get("copias") if isinstance(b.get("copias"), int) else 0
    pts += min(n / 3, 1.0) * 0.3
    if n < 3:
        x.add("menos", c="backup.copias", m=3, n=n)
    n2 = b.get("midias_diferentes") if isinstance(b.get("midias_diferentes"), int) else 0
    pts += min(n2 / 2, 1.0) * 0.2
    if n2 < 2:
        x.add("menos", c="backup.midias_diferentes", m=2, n=n2)
    for c, peso in (("copia_fora_do_local", 0.25), ("backup_offline_ou_imutavel", 0.25)):
        if e_true(b.get(c)):
            pts += peso
        else:
            x.add("falso", c="backup." + c)
    x.pontos = pts

    # 6. restauracao
    x = r["restauracao"] = Res("restauracao")
    if data_recente(b.get("ultimo_teste_restauracao"), hoje):
        x.pontos = 1.0
    else:
        x.add("velho", c="backup.ultimo_teste_restauracao", d=JANELA_DIAS)

    # 7. senhas e segundo fator
    x = r["senhas"] = Res("senhas")
    checa_bools(x, p, [("senhas", "gerenciador"), ("senhas", "segundo_fator_email_e_admin"), ("senhas", "senhas_compartilhadas_eliminadas")])

    # 8. atualizacoes
    x = r["atualizacoes"] = Res("atualizacoes")
    a = p.get("atualizacoes") or {}
    pts = 0.0
    if e_true(a.get("automaticas")):
        pts += 0.4
    else:
        x.add("falso", c="atualizacoes.automaticas")
    if texto(a.get("responsavel")):
        pts += 0.3
    else:
        x.add("vazio", c="atualizacoes.responsavel")
    if data_recente(a.get("ultima_revisao"), hoje):
        pts += 0.3
    else:
        x.add("velho", c="atualizacoes.ultima_revisao", d=JANELA_DIAS)
    x.pontos = pts

    # 9. acessos
    x = r["acessos"] = Res("acessos")
    ac = p.get("acessos") or {}
    pts = 0.0
    if data_recente(ac.get("ultima_revisao"), hoje):
        pts += 0.4
    else:
        x.add("velho", c="acessos.ultima_revisao", d=JANELA_DIAS)
    for c in ("ex_funcionarios_removidos", "admin_separado"):
        if e_true(ac.get(c)):
            pts += 0.3
        else:
            x.add("falso", c="acessos." + c)
    x.pontos = pts

    # 10. fornecedores
    x = r["fornecedores"] = Res("fornecedores")
    checa_lista(x, p.get("fornecedores_criticos"), ("nome", "servico", "contato"), 3, "fornecedores_criticos")

    # 11. modo manual
    x = r["modo_manual"] = Res("modo_manual")
    mm = p.get("modo_manual") or {}
    pts = 0.0
    if e_true(mm.get("fichas_impressas")):
        pts += 0.5
    else:
        x.add("falso", c="modo_manual.fichas_impressas")
    for c in ("local_fichas", "pessoa_treinada"):
        if texto(mm.get(c)):
            pts += 0.25
        else:
            x.add("vazio", c="modo_manual." + c)
    x.pontos = pts

    # 12. aviso
    x = r["aviso"] = Res("aviso")
    av = p.get("aviso") or {}
    pts = 0.0
    if e_true(av.get("modelo_mensagem_pronto")):
        pts += 0.6
    else:
        x.add("falso", c="aviso.modelo_mensagem_pronto")
    if texto(av.get("canal_alternativo")):
        pts += 0.4
    else:
        x.add("vazio", c="aviso.canal_alternativo")
    x.pontos = pts

    # 13. registro
    x = r["registro"] = Res("registro")
    if e_true(get(p, "registro_incidente", "modelo_pronto")):
        x.pontos = 1.0
    else:
        x.add("falso", c="registro_incidente.modelo_pronto")

    # 14. simulado
    x = r["simulado"] = Res("simulado")
    if data_recente(get(p, "simulado", "ultimo"), hoje, 100):  # trimestre + folga
        x.pontos = 1.0
    else:
        x.add("velho", c="simulado.ultimo", d=100)

    # 15. lgpd (se nao ha dado pessoal, conta como ok)
    x = r["lgpd"] = Res("lgpd")
    lg = p.get("lgpd") or {}
    if lg.get("tem_dados_pessoais") is False:
        x.pontos = 1.0
    else:
        pts = 0.0
        for c in ("encarregado_definido", "sabe_comunicar_anpd"):
            if e_true(lg.get(c)):
                pts += 0.5
            else:
                x.add("falso", c="lgpd." + c)
        x.pontos = pts
    return r


def main(argv=None):
    ap = argparse.ArgumentParser(description="Verificador do Kit Continuidade (so leitura, sem rede).")
    ap.add_argument("plano", help="caminho do plano.json preenchido")
    ap.add_argument("--idioma", choices=("pt", "en", "es"), default="pt")
    ap.add_argument("--hoje", help="data de referencia AAAA-MM-DD (padrao: hoje)")
    ap.add_argument("--json", action="store_true", help="saida em JSON")
    ap.add_argument("--minimo", type=float, default=None, help="se a nota ficar abaixo, sai com codigo 1")
    a = ap.parse_args(argv)
    i = IDX[a.idioma]
    ui = UI[a.idioma]
    try:
        with open(a.plano, "r", encoding="utf-8") as f:
            plano = json.load(f)
        if not isinstance(plano, dict):
            raise ValueError("a raiz do JSON precisa ser um objeto")
        hoje = datetime.strptime(a.hoje, "%Y-%m-%d").date() if a.hoje else date.today()
    except (OSError, ValueError) as e:
        print("erro: %s" % e, file=sys.stderr)
        return 2

    res = avalia(plano, hoje)
    total = sum(x.pontos for x in res.values())
    nota = round(10 * total / len(res), 1)

    if a.json:
        out = {"nota": nota, "checagens": []}
        for k, x in res.items():
            out["checagens"].append({
                "id": k, "nome": NOMES[k][i], "pontos": round(x.pontos, 2),
                "falta": [MSG[t][i].format(**kw) for t, kw in x.falta],
            })
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print("%s: %s" % (ui[3], a.plano))
        print("%s: %.1f / 10\n" % (ui[0], nota))
        for k, x in res.items():
            marca = "[ok]" if x.pontos >= 0.999 else ("[..]" if x.pontos > 0 else "[  ]")
            print("%s %s (%d%%)" % (marca, NOMES[k][i], round(x.pontos * 100)))
            for t, kw in x.falta:
                print("       - %s: %s" % (ui[1], MSG[t][i].format(**kw)))
        print("\n" + ui[4])
    if a.minimo is not None and nota < a.minimo:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
