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
# As mesmas cores de web/estilo.css (variáveis --primaria, --crise etc.).
PALETA = [
    ("Verde-azulado", "#2a6f6b", "Marca, botões e links"),
    ("Verde-claro", "#e3f0ee", "Fundos de destaque e selos"),
    ("Vermelho de crise", "#b42318", "Só para o atendimento de crise"),
    ("Rosa de crise", "#fdecea", "Fundo do cartão de crise"),
    ("Areia", "#f7f6f2", "Fundo das telas"),
    ("Branco", "#ffffff", "Cartões e superfícies"),
    ("Tinta", "#1d1d1b", "Texto principal"),
    ("Cinza", "#52514e", "Texto secundário"),
]
PRINCIPAL, TINTA = "#2a6f6b", "#1d1d1b"


def simbolo(fundo, coracao, ponto):
    """Coração com ponto de localização dentro de um quadrado arredondado,
    o mesmo desenho do ícone do app (web/icone.svg). viewBox 0 0 64 64."""
    return (f'<rect width="64" height="64" rx="14" fill="{fundo}"/>'
            f'<path d="M32 50s-16-9.5-16-21a9 9 0 0 1 16-5.6A9 9 0 0 1 48 29c0 11.5-16 21-16 21z" fill="{coracao}"/>'
            f'<circle cx="32" cy="30" r="5" fill="{ponto}"/>')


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
    simb = f'<g transform="translate(8 8) scale(1.5)">{simbolo(pino, detalhe, pino)}</g>'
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
        borda = ' stroke="#dedcd5"' if cor in ("#f7f6f2", "#e3f0ee", "#ffffff", "#fdecea") else ""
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
        ("InterDisplay-ExtraBold.otf", 52, "Inter Display ExtraBold · logo, slides e materiais", "Saúde mental perto de você"),
        ("Inter-SemiBold.otf", 30, "Inter SemiBold · subtítulos e botões", "Encontrar atendimento agora"),
        ("Inter-Regular.otf", 22, "Inter Regular · texto (no app: fonte do sistema)", "O CAPS atende sem encaminhamento, de graça, pelo SUS."),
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
        "simbolo.svg": svg(64, 64, simbolo(PRINCIPAL, "#ffffff", PRINCIPAL)),
        "simbolo-branco.svg": svg(64, 64, simbolo("#ffffff", PRINCIPAL, "#ffffff")),
        "simbolo-uma-cor.svg": svg(64, 64, simbolo(TINTA, "#ffffff", TINTA)),
        "logo-horizontal.svg": logo_horizontal(titulo, TINTA, PRINCIPAL, PRINCIPAL, "#ffffff", PRINCIPAL, "#ffffff"),
        "logo-horizontal-fundo-escuro.svg": logo_horizontal(titulo, "#ffffff", "#bfe3dc", "#ffffff", PRINCIPAL,
                                                            "#ffffff", PRINCIPAL, fundo=PRINCIPAL),
        "paleta.svg": paleta_svg(fontes["Inter-SemiBold.otf"], fontes["Inter-Regular.otf"]),
        "tipografia.svg": tipografia_svg(fontes),
    }
    for nome, conteudo in arquivos.items():
        (PASTA / nome).write_text(conteudo, encoding="utf-8")
        print("gerado", nome)


if __name__ == "__main__":
    principal()
