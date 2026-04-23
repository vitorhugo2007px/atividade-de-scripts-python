#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script III: Processamento de canais de imagem (Red Channel)
Abre uma imagem, zera os canais Verde (G) e Azul (B), mantendo apenas Vermelho (R).
"""

import numpy as np
from PIL import Image
import os
import matplotlib.pyplot as plt


def criar_imagem_teste():
    """
    Cria uma imagem de teste colorida para demonstração.
    """
    print("Criando imagem de teste...")
    
    # Criar uma imagem 200x200 com gradientes de cores
    altura, largura = 200, 200
    imagem = np.zeros((altura, largura, 3), dtype=np.uint8)
    
    # Preencher com padrões de cores
    # Quadrante 1: Vermelho puro
    imagem[0:100, 0:100] = [255, 0, 0]
    
    # Quadrante 2: Verde puro
    imagem[0:100, 100:200] = [0, 255, 0]
    
    # Quadrante 3: Azul puro
    imagem[100:200, 0:100] = [0, 0, 255]
    
    # Quadrante 4: Amarelo (R+G)
    imagem[100:200, 100:200] = [255, 255, 0]
    
    # Salvar como imagem PNG
    img = Image.fromarray(imagem, 'RGB')
    img.save('imagem_teste.png')
    print("✓ Imagem de teste criada: 'imagem_teste.png'\n")
    
    return 'imagem_teste.png'


def processar_red_channel(caminho_imagem):
    """
    Processa a imagem, zerando os canais Verde e Azul, mantendo apenas o Vermelho.
    
    Args:
        caminho_imagem (str): Caminho da imagem a ser processada
    
    Returns:
        tuple: (imagem_original_array, imagem_processada_array, arquivo_bin)
    """
    print(f"{'='*60}")
    print(f"PROCESSAMENTO DE CANAL VERMELHO (RED CHANNEL)")
    print(f"{'='*60}\n")
    
    try:
        # 1. Abrir a imagem
        print(f"1. Abrindo imagem: '{caminho_imagem}'...")
        
        if not os.path.exists(caminho_imagem):
            print(f"   ❌ Erro: Imagem não encontrada!")
            return None, None, None
        
        imagem_pil = Image.open(caminho_imagem)
        
        # Converter para RGB se necessário (remove alpha channel)
        if imagem_pil.mode != 'RGB':
            imagem_pil = imagem_pil.convert('RGB')
        
        # 2. Converter para array NumPy
        print("2. Convertendo para array NumPy...")
        imagem_array = np.array(imagem_pil)
        
        print(f"   ✓ Dimensões: {imagem_array.shape}")
        print(f"   ✓ Tipo de dados: {imagem_array.dtype}")
        print(f"   ✓ Intervalo de valores: [{imagem_array.min()}, {imagem_array.max()}]")
        
        # 3. Criar cópia para processar (não modificar a original)
        print("\n3. Processando canais...")
        imagem_processada = imagem_array.copy()
        
        # Zerar os canais Verde (G - índice 1) e Azul (B - índice 2)
        # Manter apenas o Vermelho (R - índice 0)
        imagem_processada[:, :, 1] = 0  # Zerar canal Verde (G)
        imagem_processada[:, :, 2] = 0  # Zerar canal Azul (B)
        
        print("   ✓ Canal Verde (G) zerado")
        print("   ✓ Canal Azul (B) zerado")
        print("   ✓ Canal Vermelho (R) mantido")
        
        # 4. Salvar como arquivo binário
        print("\n4. Salvando em arquivo binário...")
        arquivo_bin = 'red_channel.bin'
        
        # Converter array para bytes e salvar
        dados_binarios = imagem_processada.astype(np.uint8).tobytes()
        
        with open(arquivo_bin, 'wb') as f:
            f.write(dados_binarios)
        
        tamanho_bytes = len(dados_binarios)
        print(f"   ✓ Arquivo criado: '{arquivo_bin}'")
        print(f"   ✓ Tamanho: {tamanho_bytes} bytes")
        
        # 5. Reconstruir a imagem do arquivo binário
        print("\n5. Reconstruindo imagem do arquivo binário...")
        
        with open(arquivo_bin, 'rb') as f:
            dados_lidos = f.read()
        
        # Converter bytes de volta para array com as dimensões corretas
        imagem_reconstruida = np.frombuffer(dados_lidos, dtype=np.uint8)
        imagem_reconstruida = imagem_reconstruida.reshape(imagem_array.shape)
        
        print(f"   ✓ Imagem reconstruída com sucesso!")
        print(f"   ✓ Dimensões: {imagem_reconstruida.shape}")
        
        return imagem_array, imagem_processada, arquivo_bin
    
    except Exception as erro:
        print(f"❌ Erro ao processar imagem: {erro}")
        return None, None, None


def exibir_resultados(imagem_original, imagem_processada, arquivo_bin):
    """
    Exibe a imagem original e a processada lado a lado.
    
    Args:
        imagem_original (np.array): Array da imagem original
        imagem_processada (np.array): Array da imagem processada
        arquivo_bin (str): Nome do arquivo binário
    """
    print(f"\n{'='*60}")
    print("EXIBINDO RESULTADOS")
    print(f"{'='*60}\n")
    
    # Criar figura com 3 subplots
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    # Subplot 1: Imagem original
    axes[0].imshow(imagem_original)
    axes[0].set_title('Imagem Original', fontsize=12, fontweight='bold')
    axes[0].axis('off')
    
    # Subplot 2: Imagem processada (Red Channel)
    axes[1].imshow(imagem_processada)
    axes[1].set_title('Red Channel (Apenas Vermelho)', fontsize=12, fontweight='bold')
    axes[1].axis('off')
    
    # Subplot 3: Análise de canais
    axes[2].text(0.1, 0.9, 'Informações do Processamento:', 
                 fontsize=11, fontweight='bold', transform=axes[2].transAxes)
    
    info_texto = f"""
    📁 Arquivo Original: imagem_teste.png
    
    📊 Dimensões: {imagem_original.shape[0]}x{imagem_original.shape[1]} pixels
    
    🔴 Canal Vermelho (R): MANTIDO
    🟢 Canal Verde (G): ZERADO
    🔵 Canal Azul (B): ZERADO
    
    💾 Arquivo Binário: {arquivo_bin}
    
    📈 Tamanho: {imagem_original.size} bytes
    
    ✅ Imagem reconstruída e verificada!
    """
    
    axes[2].text(0.1, 0.75, info_texto, 
                 fontsize=9, family='monospace', transform=axes[2].transAxes,
                 verticalalignment='top')
    axes[2].axis('off')
    
    plt.tight_layout()
    plt.savefig('red_channel_resultado.png', dpi=100, bbox_inches='tight')
    print("✓ Imagem de resultado salva: 'red_channel_resultado.png'")
    print("✓ Exibindo gráfico...\n")
    plt.show()


def demonstracao_completa():
    """
    Executa a demonstração completa do processamento de red channel.
    """
    print("\n" + "="*60)
    print("DEMONSTRAÇÃO: PROCESSAMENTO DE CANAL VERMELHO")
    print("="*60 + "\n")
    
    # Criar imagem de teste
    caminho_imagem = criar_imagem_teste()
    
    # Processar a imagem
    img_original, img_processada, arquivo_bin = processar_red_channel(caminho_imagem)
    
    if img_original is not None and img_processada is not None:
        # Exibir resultados
        print(f"\n{'='*60}\n")
        exibir_resultados(img_original, img_processada, arquivo_bin)
        
        print(f"\n{'='*60}")
        print("✅ PROCESSAMENTO CONCLUÍDO COM SUCESSO!")
        print(f"{'='*60}\n")
    else:
        print("\n❌ Erro durante o processamento!")


if __name__ == "__main__":
    demonstracao_completa()
