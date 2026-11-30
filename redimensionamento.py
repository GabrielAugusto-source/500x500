import os
from PIL import Image

PASTA_ENTRADA = 'imagens_originais'
PASTA_SAIDA = 'imagens_saida'

os.makedirs(PASTA_ENTRADA, exist_ok=True)
os.makedirs(PASTA_SAIDA, exist_ok=True)

EXTENSOES_PERMITIDAS = ('.png', '.jpg', '.jpeg', '.webp', '.bmp')

print("Iniciando o processamento de imagens...")

arquivos = os.listdir(PASTA_ENTRADA)
imagens_processadas = 0

for arquivo in arquivos:
    if arquivo.lower().endswith(EXTENSOES_PERMITIDAS):
        caminho_entrada = os.path.join(PASTA_ENTRADA, arquivo)
        
        nome_sem_extensao = os.path.splitext(arquivo)[0]
        caminho_saida = os.path.join(PASTA_SAIDA, f"{nome_sem_extensao}.png")
        
        try:
            img = Image.open(caminho_entrada).convert('RGBA')
            img.thumbnail((420, 420), Image.Resampling.LANCZOS)
            
            canvas = Image.new('RGBA', (500, 500), (255, 255, 255, 255))
            
            largura, altura = img.size
            x = (500 - largura) // 2
            y = (500 - altura) // 2
            
            canvas.paste(img, (x, y), img)
            canvas.convert('RGB').save(caminho_saida)
            
            print(f"✓ Sucesso: {arquivo} -> {caminho_saida}")
            imagens_processadas += 1
            
        except Exception as e:
            print(f"✕ Erro ao processar {arquivo}: {e}")

if imagens_processadas == 0:
    print(f"\nNenhuma imagem encontrada. Coloque suas imagens na pasta '{PASTA_ENTRADA}' e execute o script novamente.")
else:
    print(f"\nFim do processo! {imagens_processadas} imagem(ns) quadrada(s) gerada(s) com sucesso em '{PASTA_SAIDA}'!")
