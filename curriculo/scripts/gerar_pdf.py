import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def achar_navegador(explicito=None):
    if explicito:
        caminho = Path(explicito).expanduser()
        if caminho.exists():
            return str(caminho)
        raise RuntimeError(f"Navegador nao encontrado: {caminho}")

    candidatos = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ]
    for candidato in candidatos:
        if Path(candidato).exists():
            return candidato
    for nome in ("google-chrome", "chromium", "chromium-browser", "chrome", "microsoft-edge"):
        encontrado = shutil.which(nome)
        if encontrado:
            return encontrado
    raise RuntimeError("Chrome ou Edge nao encontrado")


def gerar_pdf(navegador, html, pdf):
    comando = [
        navegador,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--print-to-pdf=" + str(pdf),
        str(html),
    ]
    resultado = subprocess.run(comando, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if resultado.returncode != 0 or not pdf.exists():
        erro = resultado.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(erro or "Falha ao gerar PDF")


def load_pdfium(pylib):
    if pylib:
        sys.path.insert(0, pylib)
    try:
        import pypdfium2
        return pypdfium2
    except ImportError:
        return None


def render(pdfium, pdf, scale):
    document = pdfium.PdfDocument(str(pdf))
    folder = pdf.parent / f"png-{pdf.stem}"
    folder.mkdir(exist_ok=True)
    for old in folder.glob("page*.png"):
        old.unlink()
    textos = []
    for index in range(len(document)):
        page = document[index]
        page.render(scale=scale).to_pil().save(folder / f"page{index + 1}.png")
        textos.append(page.get_textpage().get_text_range())
    print(f"PNG {folder}")
    return textos


def main():
    parser = argparse.ArgumentParser(description="Curriculo HTML para PDF")
    parser.add_argument("htmls", nargs="+", type=Path)
    parser.add_argument("--paginas", type=int)
    parser.add_argument("--pylib")
    parser.add_argument("--escala", type=float, default=1.6)
    parser.add_argument("--navegador")
    args = parser.parse_args()

    try:
        navegador = achar_navegador(args.navegador)
    except RuntimeError as error:
        sys.exit(f"ERRO {error}")

    pdfium = load_pdfium(args.pylib)
    if args.paginas and not pdfium:
        sys.exit("ERRO pypdfium2 e pillow sao necessarios para verificar o limite de paginas")

    falhas = []
    for html in args.htmls:
        html = html.resolve()
        pdf = html.with_suffix(".pdf")
        try:
            gerar_pdf(navegador, html, pdf)
        except RuntimeError as error:
            falhas.append(f"{html}: {error}")
            print(f"ERRO {html}: {error}")
            continue
        if not pdfium:
            print(f"PDF {pdf} (pypdfium2 nao instalado; paginas nao renderizadas)")
            continue
        textos = render(pdfium, pdf, args.escala)
        print(f"PDF {pdf} paginas={len(textos)}")
        if args.paginas and len(textos) > args.paginas:
            extra = " ".join(texto.strip() for texto in textos[args.paginas:])
            print(f"SOBRA depois da pagina {args.paginas}: {extra[:400]}")
            falhas.append(
                f"{pdf}: {len(textos)} paginas; limite definido: {args.paginas}"
            )

    if falhas:
        sys.exit("ERRO verificacao dos PDFs falhou:\n" + "\n".join(falhas))


if __name__ == "__main__":
    main()
