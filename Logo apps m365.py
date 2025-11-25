import requests
from io import BytesIO
from PIL import Image
import matplotlib.pyplot as plt

def desenhar_logo_office_por_link():
    # URL de um logo do Microsoft Office (moderno, 2019)
    # Fonte: Wikimedia Commons (imagem PNG transparente)
    URL_LOGO_OFFICE = "https://blog.memorycomp.com.br/wp-content/uploads/2020/05/image_thumb5.png"
    
    print(f"Buscando a imagem do logo em: {URL_LOGO_OFFICE}")

    try:
        # 1. Buscar a Imagem pelo Link (requests)
        response = requests.get(URL_LOGO_OFFICE)
        
        # Levanta uma exceção para códigos de status HTTP ruins (4xx ou 5xx)
        response.raise_for_status()

        # 2. Abrir a Imagem a partir dos bytes (Pillow)
        # BytesIO trata o conteúdo binário baixado como um arquivo
        dados_imagem = BytesIO(response.content)
        imagem_office = Image.open(dados_imagem)
        
        print("Imagem baixada e aberta com sucesso pelo Pillow.")

        # 3. Exibir a Imagem (Matplotlib)
        plt.figure(figsize=(8, 8))
        # O Matplotlib exibe a imagem carregada pelo Pillow
        plt.imshow(imagem_office) 
        plt.title("Logo dos apps do Microsoft 365")
        plt.axis('off') # Remove os eixos
        plt.show()

    except requests.exceptions.RequestException as e:
        print(f"\nErro ao buscar a imagem pela URL: {e}")
        print("Verifique sua conexão com a internet ou se o link ainda é válido.")
    except Exception as e:
        print(f"\nOcorreu um erro ao processar a imagem: {e}")

# Executar a função
desenhar_logo_office_por_link()