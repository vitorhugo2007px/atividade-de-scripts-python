#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script I: Contador de palavras em arquivo
Lê um arquivo e conta quantas vezes uma palavra específica aparece,
ignorando maiúsculas e minúsculas.
"""

def contar_palavra_no_arquivo(nome_arquivo):
    """
    Lê um arquivo e conta as ocorrências de uma palavra específica.
    
    Args:
        nome_arquivo (str): Nome do arquivo a ser lido
    """
    try:
        # 1. Ler todo o conteúdo do arquivo
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            conteudo = arquivo.read()
        
        print(f"✓ Arquivo '{nome_arquivo}' lido com sucesso!")
        print(f"Conteúdo do arquivo:\n{'-'*50}")
        print(conteudo)
        print('-'*50)
        
        # 2. Pedir a palavra que o usuário quer contar
        palavra_busca = input("\nDigite a palavra que deseja contar: ").strip()
        
        if not palavra_busca:
            print("Erro: Você deve digitar uma palavra!")
            return
        
        # 3. Converter para minúsculas para ignorar maiúsculas/minúsculas
        conteudo_lower = conteudo.lower()
        palavra_lower = palavra_busca.lower()
        
        # 4. Contar ocorrências
        # Usamos split para contar palavras completas
        palavras = conteudo_lower.split()
        total = palavras.count(palavra_lower)
        
        # 5. Exibir resultado
        print(f"\n{'='*50}")
        print(f"Palavra buscada: '{palavra_busca}'")
        print(f"Total de ocorrências: {total}")
        print(f"{'='*50}")
        
    except FileNotFoundError:
        print(f"Erro: O arquivo '{nome_arquivo}' não foi encontrado!")
    except IOError as erro:
        print(f"Erro ao ler o arquivo: {erro}")
    except Exception as erro:
        print(f"Erro inesperado: {erro}")


if __name__ == "__main__":
    # Primeiro, criar um arquivo de exemplo para testar
    nome_arquivo = "meu_arquivo.txt"
    
    # Criar arquivo de exemplo se não existir
    try:
        with open(nome_arquivo, 'w', encoding='utf-8') as f:
            f.write("""Python é uma linguagem de programação poderosa.
Python é fácil de aprender e muito versátil.
Muitos programadores usam Python para desenvolvimento web.
A comunidade Python é muito ativa e amigável.
Python é usado em data science, inteligência artificial e muito mais.
Programação em Python é divertida e produtiva.""")
        print(f"✓ Arquivo de exemplo '{nome_arquivo}' criado com sucesso!\n")
    except Exception as e:
        print(f"Erro ao criar arquivo de exemplo: {e}\n")
    
    # Chamar a função
    contar_palavra_no_arquivo(nome_arquivo)
