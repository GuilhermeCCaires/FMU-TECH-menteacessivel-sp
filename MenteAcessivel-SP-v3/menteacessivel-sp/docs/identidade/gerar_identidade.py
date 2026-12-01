"""Gera os arquivos da identidade visual do MenteAcessível SP.

Uso (opcional; os arquivos gerados já estão no repositório):
    pip install fonttools
    python docs/identidade/gerar_identidade.py

O texto do logo é convertido em desenho vetorial (contornos da fonte Inter),
para aparecer igual em qualquer lugar, mesmo sem a fonte instalada.
"""
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

PASTA = Path(__file__).resolve().parent
RAIZ = PASTA.parent.parent
FONTES = [Path("/usr/share/fonts/opentype/inter"), Path.home() / ".fonts", Path("C:/Windows/Fonts")]

# ------------------------------------------------------------------- paleta
PALETA = [
    ("Verde-azulado", "#2a6f6b", "Marca, botões e links"),
    ("Verde-azulado escuro", "#1d4f4c", "Fundos escuros"),
    ("Verde-claro", "#e3f0ee", "Fundos de destaque e selos"),
    ("Amarelo-sol", "#f2b84b", "Destaque: esperança, recomeço"),
    ("Vermelho de crise", "#b42318", "Só para o atendimento de crise"),
    ("Areia", "#f7f6f2", "Fundo das telas"),
    ("Tinta", "#1d1d1b", "Texto principal"),
    ("Cinza", "#52514e", "Texto secundário"),
]
PRINCIPAL, ESCURO, DESTAQUE, TINTA = "#2a6f6b", "#1d4f4c", "#f2b84b", "#1d1d1b"


def simbolo(pino, detalhe, folha2):
    """Pino de mapa com broto de duas folhas (viewBox 0 0 64 64)."""
    return (f'<path d="M32 60 C32 60 12 39 12 25 A20 20 0 0 1 52 25 C52 39 32 60 32 60 Z" fill="{pino}"/>'
            f'<path d="M32 38 V27" stroke="{detalhe}" stroke-width="3.2" stroke-linecap="round" fill="none"/>'
            f'<path d="M32 30 C24.5 30 20.5 25 21 18 C28 18 32 22.5 32 30 Z" fill="{detalhe}"/>'
            f'<path d="M32 27 C38 27 43 23 43 15.5 C36 15.5 32 19.5 32 27 Z" fill="{folha2}"/>')


# -------------------------------------------------------- texto em contornos
def achar_fonte(nome):
    for pasta in FONTES:
        if (pasta / nome).exists():
            return TTFont(str(pasta / nome))
    sys.exit(f"Fonte {nome} não encontrada. Instale a Inter (https://rsms.me/inter/).")


def texto_em_caminho(fonte, texto, x, y_base, tamanho):
    """Devolve (path_d, largura) do texto, com a linha de base em y_base."""
    escala = tamanho / fonte["head"].unitsPerEm
    cmap = fonte.getBestCmap()
    glifos = fonte.getGlyphSet()
    medidas = fonte["hmtx"]
    caminho = SVGPathPen(glifos)
    cursor = 0.0
    for letra in texto:
        nome = cmap.get(ord(letra))
        if nome is None:
            continue
        transformada = TransformPen(caminho, (escala, 0, 0, -escala, x + cursor * escala, y_base))
        glifos[nome].draw(transformada)
        cursor += medidas[nome][0]
    return caminho.getCommands(), cursor * escala


def svg(largura, altura, conteudo, fundo=None, rotulo="MenteAcessível SP"):
    retangulo = f'<rect width="{largura}" height="{altura}" fill="{fundo}"/>' if fundo else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largura} {altura}" '
            f'width="{largura}" height="{altura}" role="img" aria-label="{rotulo}">'
            f'<title>{rotulo}</title>{retangulo}{conteudo}</svg>\n')


def logo_horizontal(fonte, cor_mente, cor_acessivel, cor_sp_fundo, cor_sp_texto, pino, detalhe, fundo=None):
    tam, base = 64, 82
    simb = f'<g transform="translate(8 8) scale(1.5)">{simbolo(pino, detalhe, DESTAQUE)}</g>'
    d1, l1 = texto_em_caminho(fonte, "Mente", 120, base, tam)
    d2, l2 = texto_em_caminho(fonte, "Acessível", 120 + l1, base, tam)
    x_sp = 120 + l1 + l2 + 14
    d3, l3 = texto_em_caminho(fonte, "SP", x_sp + 12, base - 2, 30)
    pilula = (f'<rect x="{x_sp:.1f}" y="{base - 32}" width="{l3 + 24:.1f}" height="40" rx="10" fill="{cor_sp_fundo}"/>'
              f'<path d="{d3}" fill="{cor_sp_texto}"/>')
    largura = round(x_sp + l3 + 24 + 16)
    return svg(largura, 112, simb + f'<path d="{d1}" fill="{cor_mente}"/><path d="{d2}" fill="{cor_acessivel}"/>'
               + pilula, fundo)


def paleta_svg(fonte_negrito, fonte_texto):
    col, lin, w, h = 4, 2, 260, 190
    partes = []
    for i, (nome, cor, uso) in enumerate(PALETA):
        x, y = 24 + (i % col) * (w + 16), 24 + (i // col) * (h + 16)
        borda = ' stroke="#dedcd5"' if cor in ("#f7f6f2", "#e3f0ee") else ""
        d_nome, _ = texto_em_caminho(fonte_negrito, nome, x + 16, y + 132, 18)
        d_hex, _ = texto_em_caminho(fonte_texto, cor.upper(), x + 16, y + 156, 15)
        palavras, linha, d_uso = uso.split(), "", []
        partes.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#ffffff" stroke="#dedcd5"/>'
                      f'<rect x="{x + 10}" y="{y + 10}" width="{w - 20}" height="96" rx="8" fill="{cor}"{borda}/>'
                      f'<path d="{d_nome}" fill="{TINTA}"/><path d="{d_hex}" fill="#52514e"/>')
        uso_d, _ = texto_em_caminho(fonte_texto, uso if len(uso) <= 32 else uso[:31] + "…", x + 16, y + 178, 12.5)
        partes.append(f'<path d="{uso_d}" fill="#52514e"/>')
    largura = 24 + col * (w + 16) + 8
    altura = 24 + lin * (h + 16) + 8
    return svg(largura, altura, "".join(partes), "#f7f6f2", "Paleta de cores do MenteAcessível SP")


def tipografia_svg(fontes):
    exemplos = [
        ("InterDisplay-ExtraBold.otf", 52, "Inter Display ExtraBold · logo e títulos", "Saúde mental perto de você"),
        ("Inter-SemiBold.otf", 30, "Inter SemiBold · subtítulos e botões", "Encontrar atendimento agora"),
        ("Inter-Regular.otf", 22, "Inter Regular · texto", "O CAPS atende sem encaminhamento, de graça, pelo SUS."),
    ]
    partes, y = [], 30
    for arquivo, tam, rotulo, frase in exemplos:
        d_rot, _ = texto_em_caminho(fontes["Inter-SemiBold.otf"], rotulo, 32, y + 18, 15)
        d_fr, _ = texto_em_caminho(fontes[arquivo], frase, 32, y + 28 + tam, tam)
        partes.append(f'<path d="{d_rot}" fill="{PRINCIPAL}"/><path d="{d_fr}" fill="{TINTA}"/>')
        y += 50 + tam + 24
    d_abc, _ = texto_em_caminho(fontes["Inter-Regular.otf"], "Aa Bb Cc Çç Ãã Éé Íí Óó Úú 0123456789", 32, y + 24, 20)
    partes.append(f'<path d="{d_abc}" fill="#52514e"/>')
    return svg(960, y + 52, "".join(partes), "#ffffff", "Tipografia do MenteAcessível SP")


def principal():
    fontes = {n: achar_fonte(n) for n in ("InterDisplay-ExtraBold.otf", "Inter-SemiBold.otf", "Inter-Regular.otf")}
    titulo = fontes["InterDisplay-ExtraBold.otf"]
    arquivos = {
        "simbolo.svg": svg(64, 64, simbolo(PRINCIPAL, "#ffffff", DESTAQUE)),
        "simbolo-branco.svg": svg(64, 64, simbolo("#ffffff", PRINCIPAL, DESTAQUE)),
        "simbolo-uma-cor.svg": svg(64, 64, simbolo(TINTA, "#ffffff", "#ffffff")),
        "logo-horizontal.svg": logo_horizontal(titulo, TINTA, PRINCIPAL, PRINCIPAL, "#ffffff", PRINCIPAL, "#ffffff"),
        "logo-horizontal-fundo-escuro.svg": logo_horizontal(titulo, "#ffffff", "#9fd3c7", "#ffffff", ESCURO,
                                                            "#ffffff", ESCURO, fundo=ESCURO),
        "paleta.svg": paleta_svg(fontes["Inter-SemiBold.otf"], fontes["Inter-Regular.otf"]),
        "tipografia.svg": tipografia_svg(fontes),
        # Ícone do app (fundo cheio, símbolo dentro da zona segura de 80%)
        "icone-app.svg": svg(64, 64, f'<rect width="64" height="64" fill="{PRINCIPAL}"/>'
                             f'<g transform="translate(32 32) scale(0.74) translate(-32 -31)">'
                             f'{simbolo("#ffffff", PRINCIPAL, DESTAQUE)}</g>'),
    }
    for nome, conteudo in arquivos.items():
        (PASTA / nome).write_text(conteudo, encoding="utf-8")
        print("gerado", nome)


if __name__ == "__main__":
    principal()
