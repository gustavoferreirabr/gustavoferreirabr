"""Gera os SVGs estáticos do perfil do Gustavo (banner, títulos, cards de sobre e projetos).

Uso: python profile/gen_assets_gustavo.py   (gera tudo dentro de profile/)
"""
import textwrap
from pathlib import Path

from theme import (BG, BORDER, CYAN, GREEN, MONO, MUTED, ORANGE, PANEL, PANEL2, PINK, SANS,
                   TEXT, VIOLET, VIOLET2, chips, corners, esc, svg, text)

OUT = Path(__file__).parent
NAME = "gustavo@github"
USER_TAG = "gustavo.ts"


def save(name, content):
    (OUT / name).write_text(content, encoding="utf-8")


# ----------------------------------------------------------------- banner
def header():
    W, H = 1200, 360
    phrases = [
        "construindo dashboards em Power BI",
        "modelando dados com SQL e Python",
        "automatizando processos com Apps Script",
        "criando pipelines de ETL com arquitetura medalhão",
    ]
    slot, total = 3.5, 3.5 * len(phrases)
    typer = []
    for i, p in enumerate(phrases):
        a = i * slot / total
        b = (i * slot + 1.3) / total
        c = (i * slot + slot - 0.35) / total
        d = (i * slot + slot) / total
        wfull = len(p) * 11.3 + 4
        kt = sorted({0.0, a, b, c, d, 1.0})
        vals = []
        for k in kt:
            if k < a or k >= d:
                vals.append(0)
            elif k < b:
                vals.append(0 if k == a else wfull)
            elif k <= c:
                vals.append(wfull)
            else:
                vals.append(0)
        typer.append(
            f'<clipPath id="ty{i}"><rect x="96" y="226" height="34" width="0">'
            f'<animate attributeName="width" dur="{total}s" repeatCount="indefinite" calcMode="linear" '
            f'keyTimes="{";".join(f"{k:.4f}" for k in kt)}" values="{";".join(str(round(v, 1)) for v in vals)}"/>'
            f"</rect></clipPath>"
        )
    typer_txt = "".join(
        f'<g clip-path="url(#ty{i})">' + text(96, 250, p, 19, TEXT, MONO) + "</g>"
        for i, p in enumerate(phrases)
    )

    code = [
        ("  cargo", ": ", '"Analista de Dados e BI"', ","),
        ("  foco", ": ", '["SQL", "Python", "Power BI"]', ","),
        ("  dados", ": ", '"ETL · modelagem · dashboards"', ","),
        ("  automacao", ": ", '"Apps Script · Python · IA"', ","),
        ("  estudo", ": ", '"Análise e Desenvolvimento de Sistemas"', ","),
        ("  local", ": ", '"São Paulo, SP"', ","),
    ]
    lines = []
    lines.append(
        f'<text x="742" y="128" font-family="{MONO}" font-size="13.5" opacity="0" xml:space="preserve">'
        f'<tspan fill="{PINK}">const</tspan><tspan fill="{TEXT}"> gustavo</tspan>'
        f'<tspan fill="{MUTED}"> = {{</tspan>'
        f'<animate attributeName="opacity" from="0" to="1" dur=".35s" begin="0.6s" fill="freeze"/></text>'
    )
    for i, (k, sep, v, end) in enumerate(code):
        y = 153 + i * 25
        delay = 0.8 + i * 0.22
        spans = (f'<tspan fill="{CYAN}">{esc(k)}</tspan><tspan fill="{MUTED}">{esc(sep)}</tspan>'
                 f'<tspan fill="{GREEN}">{esc(v)}</tspan><tspan fill="{MUTED}">{esc(end)}</tspan>')
        lines.append(
            f'<text x="742" y="{y}" font-family="{MONO}" font-size="13.5" opacity="0" xml:space="preserve">{spans}'
            f'<animate attributeName="opacity" from="0" to="1" dur=".35s" begin="{delay:.2f}s" fill="freeze"/></text>'
            f'<text x="722" y="{y}" font-family="{MONO}" font-size="12" fill="#3b4058" text-anchor="end">{i+1}</text>'
        )
    lines.append(
        f'<text x="742" y="{153 + len(code)*25}" font-family="{MONO}" font-size="13.5" fill="{MUTED}" opacity="0">}}'
        f'<animate attributeName="opacity" from="0" to="1" dur=".35s" begin="2.2s" fill="freeze"/></text>'
    )

    body = f"""
<defs>
  <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1.1" fill="{VIOLET}" fill-opacity=".10"/>
  </pattern>
  <radialGradient id="g1" cx=".16" cy=".2" r=".55"><stop offset="0" stop-color="{VIOLET2}" stop-opacity=".30"/><stop offset="1" stop-color="{VIOLET2}" stop-opacity="0"/></radialGradient>
  <radialGradient id="g2" cx=".85" cy=".9" r=".5"><stop offset="0" stop-color="{CYAN}" stop-opacity=".16"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
  <linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="{VIOLET}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
  <clipPath id="rv"><rect x="0" y="0" width="0" height="{H}"><animate attributeName="width" from="0" to="700" dur="1.3s" begin=".15s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .7 .2 1"/></rect></clipPath>
  <style>@keyframes bl{{50%{{opacity:0}}}} .cur{{animation:bl 1s steps(1) infinite}}</style>
  {''.join(typer)}
</defs>
<rect width="{W}" height="{H}" rx="14" fill="{BG}"/>
<rect width="{W}" height="{H}" rx="14" fill="url(#dots)"/>
<rect width="{W}" height="{H}" rx="14" fill="url(#g1)"/>
<rect width="{W}" height="{H}" rx="14" fill="url(#g2)"/>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="{BORDER}"/>

<circle cx="66" cy="52" r="4.5" fill="{GREEN}"><animate attributeName="opacity" values="1;.25;1" dur="1.8s" repeatCount="indefinite"/></circle>
{text(80, 57, "~/gustavoferreirabr  ·  disponível  ·  Brasil", 12.5, MUTED, MONO, 400, "start", 'letter-spacing="1.5"')}

<g clip-path="url(#rv)">
{text(58, 150, "Gustavo Ferreira", 86, "url(#name)", SANS, 800, "start", 'letter-spacing="-2"')}
</g>
<rect x="62" y="170" width="0" height="4" rx="2" fill="{VIOLET}"><animate attributeName="width" from="0" to="120" dur=".9s" begin=".9s" fill="freeze"/></rect>
<rect x="188" y="170" width="0" height="4" rx="2" fill="{CYAN}"><animate attributeName="width" from="0" to="36" dur=".6s" begin="1.3s" fill="freeze"/></rect>
{text(62, 206, "ANALISTA DE DADOS  ·  BI  ·  ETL", 14, VIOLET, MONO, 600, "start", 'letter-spacing="2.5"')}

{text(64, 250, "›", 22, GREEN, MONO, 700)}
{typer_txt}
<g transform="translate(64 290)">
  {text(0, 0, "POWER BI · SQL · PYTHON · AUTOMAÇÃO · IA", 12, MUTED, MONO, 400, "start", 'letter-spacing="2.5"')}
</g>

<g>
  <rect x="690" y="70" width="456" height="224" rx="12" fill="{PANEL}" stroke="{BORDER}"/>
  <path d="M690 82 a12 12 0 0 1 12 -12 h432 a12 12 0 0 1 12 12 v18 h-456z" fill="{PANEL2}"/>
  <circle cx="710" cy="86" r="5.5" fill="#ff5f57"/><circle cx="728" cy="86" r="5.5" fill="#febc2e"/><circle cx="746" cy="86" r="5.5" fill="#28c840"/>
  {text(918, 90, USER_TAG, 12, MUTED, MONO, 400, "middle")}
  {''.join(lines)}
  <rect x="756" y="{153 + len(code)*25 + 0}" width="9" height="16" fill="{VIOLET}" class="cur" opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".1s" begin="2.4s" fill="freeze"/></rect>
</g>
"""
    save("header.svg", svg(W, H, body, "Gustavo Ferreira: Analista de Dados e BI, com SQL, Python, Power BI e automação"))


# ----------------------------------------------------------------- títulos de seção
def title(slug, num, cmd):
    W, H = 880, 50
    body = f"""
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="{PANEL}" stroke="{BORDER}"/>
<rect x="0" y="12" width="4" height="26" rx="2" fill="{VIOLET}"/>
{text(22, 31, num, 13, VIOLET, MONO, 700)}
<text x="52" y="31" font-family="{MONO}" font-size="15"><tspan fill="{GREEN}">{NAME}</tspan><tspan fill="{MUTED}">:</tspan><tspan fill="{CYAN}">~</tspan><tspan fill="{MUTED}">$ </tspan><tspan fill="{TEXT}" font-weight="700">{esc(cmd)}</tspan></text>
<rect x="{52 + (len(NAME) + 4 + len(cmd)) * 9.05 + 4}" y="18" width="9" height="17" fill="{VIOLET}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></rect>
{text(858, 30, slug.upper(), 11, MUTED, MONO, 400, "end", 'letter-spacing="2"')}
"""
    save(f"title-{slug}.svg", svg(W, H, body, f"{num} / {cmd}"))


# ----------------------------------------------------------------- sobre
def about():
    W, H = 880, 300
    rows = [
        ("AGORA", "Analista de Dados e BI: dashboards, automações e soluções com IA"),
        ("ESTUDO", "Análise e Desenvolvimento de Sistemas"),
        ("CONSTRUINDO", "Dashboards, pipelines de ETL e automações com Python e SQL"),
        ("APRENDENDO", "Databricks, Spark e agentes de IA"),
        ("IDIOMAS", "Português nativo · Espanhol básico a intermediário"),
    ]
    out = [
        f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>',
        corners(W, H, color=BORDER),
        text(40, 50, "Analista de dados com experiência em operações. Gosto de transformar controles manuais em", 15, TEXT, SANS),
        text(40, 74, "indicadores, dashboards e automações que geram decisões mensuráveis.", 15, TEXT, SANS),
    ]
    y = 118
    for label, val in rows:
        out.append(chips(40, y - 17, [label], VIOLET, size=11))
        out.append(text(190, y, val, 15, TEXT, SANS))
        y += 36
    save("about-card.svg", svg(W, H, "\n".join(out), "Sobre Gustavo Ferreira"))


# ----------------------------------------------------------------- projetos
def project(slug, kicker, name, desc, stack, color, status=None):
    W, H = 430, 230
    lines = textwrap.wrap(desc, 46)[:3]
    desc_svg = "".join(text(24, 104 + i * 20, ln, 13.5, MUTED, SANS) for i, ln in enumerate(lines))
    status_svg = ""
    if status:
        sw = len(status) * 7.2 + 24
        status_svg = (
            f'<rect x="{W-24-sw}" y="20" width="{sw}" height="22" rx="11" fill="{color}" fill-opacity=".12" '
            f'stroke="{color}" stroke-opacity=".5"/>'
            f'<circle cx="{W-24-sw+12}" cy="31" r="3.5" fill="{color}"><animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/></circle>'
            + text(W - 24 - sw / 2 + 6, 35, status, 10.5, color, MONO, 700, "middle", 'letter-spacing="1"')
        )
    body = f"""
<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="12"/></clipPath>
<linearGradient id="t" x1="0" x2="1"><stop offset="0" stop-color="{color}" stop-opacity="0"/><stop offset=".5" stop-color="{color}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient>
<radialGradient id="gl" cx="1" cy="0" r=".9"><stop offset="0" stop-color="{color}" stop-opacity=".16"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>
<rect width="{W}" height="{H}" rx="12" fill="url(#gl)"/>
<g clip-path="url(#c)"><rect x="-160" y="0" width="160" height="3" fill="url(#t)"><animate attributeName="x" values="-160;{W};{W}" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect></g>
{text(24, 36, kicker, 11, color, MONO, 700, "start", 'letter-spacing="2.5"')}
{status_svg}
{text(24, 70, name, 25, TEXT, SANS, 800)}
{desc_svg}
{chips(24, 190, stack, color, size=11)}
"""
    save(f"project-{slug}.svg", svg(W, H, body, f"{name}: {desc}"))


# ----------------------------------------------------------------- rodapé
def footer():
    W, H = 1200, 90
    body = f"""
<rect width="{W}" height="{H}" rx="14" fill="{BG}"/>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="{BORDER}"/>
{text(W/2, 48, "obrigado pela visita", 18, VIOLET, MONO, 700, "middle", 'letter-spacing="2"')}
{text(W/2, 72, "conecte-se comigo no LinkedIn  ·  dados que viram decisão", 13, MUTED, MONO, 400, "middle")}
"""
    save("footer.svg", svg(W, H, body, "Obrigado pela visita"))


if __name__ == "__main__":
    header()
    title("about", "01", "whoami")
    title("projects", "02", "ls projetos/")
    title("building", "03", "git log --em-construcao")
    title("stack", "04", "cat stack.json")
    title("stats", "05", "gh stats --me")
    title("contact", "06", "echo contato")
    about()
    project("flight", "POWER BI · DAX · STAR SCHEMA", "Global Flight Data BI",
            "Dashboard de vendas aéreas com faturamento, ticket médio, rotas, companhias e classes.",
            ["Power BI", "DAX", "Power Query"], CYAN)
    project("engenharia", "PYTHON · PANDAS · JUPYTER", "Engenharia de Dados",
            "Projeto de engenharia de dados com tratamento e análise de bases em Python.",
            ["Python", "Pandas", "Jupyter"], GREEN)
    project("etl", "ETL · MEDALLION · PYTEST", "Pipeline ETL End-to-End",
            "Camadas Bronze, Silver e Gold, modelagem dimensional e validações de qualidade com Pytest.",
            ["Pandas", "Pytest", "Medallion"], VIOLET)
    project("databricks", "DATABRICKS · SPARK · SQL", "Pipeline Databricks",
            "Pipeline com ingestão via API, transformações em SQL e orquestração. Tema varejo.",
            ["Databricks", "Spark", "SQL"], ORANGE, status="EM CONSTRUÇÃO")
    footer()
    print("SVGs gerados em", OUT)
