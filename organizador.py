import os
import shutil

DOWNLOADS_DIR = os.path.expanduser("~/Downloads")

EXTENSOES = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Executaveis": [".exe", ".msi", ".dmg"],
    "Compactados": [".zip", ".rar", ".7z"]
}

def organizar():
    for arquivo in os.listdir(DOWNLOADS_DIR):
        caminho_arquivo = os.path.join(DOWNLOADS_DIR, arquivo)
        
        if os.path.isdir(caminho_arquivo):
            continue
            
        # NOVO: Ignora arquivos temporários do sistema ou do Word
        if arquivo.startswith("~$") or arquivo.startswith("."):
            continue
            
        nome, extensao = os.path.splitext(arquivo)
        extensao = extensao.lower()
        
        for pasta, extensoes_suportadas in EXTENSOES.items():
            if extensao in extensoes_suportadas:
                pasta_destino = os.path.join(DOWNLOADS_DIR, pasta)
                os.makedirs(pasta_destino, exist_ok=True)
                shutil.move(caminho_arquivo, os.path.join(pasta_destino, arquivo))
                print(f"Movido: {arquivo} -> {pasta}")
                break

if __name__ == "__main__":
    organizar()
