from pathlib import Path

categorias = {
    ".png": "Imagens",
    ".jpg": "Imagens",
    ".jpeg": "Imagens",
    ".gif": "Imagens",
    ".webp": "Imagens",
    ".avif": "Imagens",

    ".pdf": "PDFs",

    ".mp3": "Musica",
    ".wav": "Musica",

    ".mp4": "Videos",
    ".avi": "Videos",
    ".mov": "Videos",

    ".xlsx": "Excel",
    ".xls": "Excel",
}


def main():

    pasta = input("Introduz o caminho da pasta: ")

    caminho = Path(pasta)

    if not caminho.exists() or not caminho.is_dir():
        print("O caminho introduzido não é uma pasta válida.")
        return

    print("\nA analisar...\n")

    for item in caminho.iterdir():

        if item.is_file():

            extensao = item.suffix.lower()
            categoria = categorias.get(extensao)
            
            if categoria:

                pasta_destino = caminho / categoria

                pasta_destino.mkdir(exist_ok=True)

                item.rename(pasta_destino / item.name)

                print(f"✔ {item.name} → {categoria}")

if __name__ == "__main__":
    main()