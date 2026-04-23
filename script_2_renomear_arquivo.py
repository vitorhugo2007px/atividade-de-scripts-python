#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script II: Renomeação de arquivo com tratamento de erros
Tenta renomear um arquivo verificando se existe e se o destino já está ocupado.
"""

import os
import shutil


def renomear_arquivo(arquivo_original, arquivo_novo):
    """
    Renomeia um arquivo com verificações de segurança.
    
    Args:
        arquivo_original (str): Nome do arquivo atual
        arquivo_novo (str): Nome do novo arquivo
    """
    print(f"\n{'='*60}")
    print(f"RENOMEAÇÃO DE ARQUIVO")
    print(f"{'='*60}")
    
    try:
        # 1. Verificar se o arquivo original existe
        if not os.path.exists(arquivo_original):
            print(f"❌ Erro: O arquivo '{arquivo_original}' não existe!")
            print(f"   Arquivos disponíveis no diretório atual:")
            listar_arquivos()
            return False
        
        print(f"✓ Arquivo original encontrado: '{arquivo_original}'")
        
        # 2. Verificar se o arquivo de destino já existe
        if os.path.exists(arquivo_novo):
            print(f"\n⚠️  Aviso: O arquivo '{arquivo_novo}' já existe!")
            resposta = input("Deseja sobrescrever? (s/n): ").strip().lower()
            
            if resposta != 's':
                print("❌ Operação cancelada. Arquivo não foi renomeado.")
                return False
            else:
                print(f"Removendo arquivo existente '{arquivo_novo}'...")
                os.remove(arquivo_novo)
        
        # 3. Usar try/except para capturar erros na renomeação
        try:
            os.rename(arquivo_original, arquivo_novo)
            print(f"\n✅ Sucesso! Arquivo renomeado com sucesso!")
            print(f"   '{arquivo_original}' → '{arquivo_novo}'")
            return True
            
        except PermissionError:
            print(f"❌ Erro de permissão: Você não tem permissão para renomear o arquivo.")
            print(f"   O arquivo pode estar aberto por outro programa.")
            return False
            
        except OSError as erro:
            print(f"❌ Erro do sistema: Não foi possível renomear o arquivo.")
            print(f"   Detalhes: {erro}")
            return False
    
    except Exception as erro:
        print(f"❌ Erro inesperado: {erro}")
        return False
    
    finally:
        print(f"{'='*60}\n")


def listar_arquivos():
    """Lista os arquivos no diretório atual."""
    try:
        arquivos = os.listdir('.')
        txt_files = [f for f in arquivos if f.endswith('.txt')]
        if txt_files:
            for arq in txt_files:
                tamanho = os.path.getsize(arq)
                print(f"   - {arq} ({tamanho} bytes)")
        else:
            print("   Nenhum arquivo .txt encontrado.")
    except Exception as e:
        print(f"   Erro ao listar arquivos: {e}")


def demonstrar_renomeacao():
    """
    Demonstra a função de renomeação com um arquivo de teste.
    """
    arquivo_original = "meu_arquivo.txt"
    arquivo_backup = "backup_dados.txt"
    
    # Criar arquivo de teste se não existir
    if not os.path.exists(arquivo_original):
        print(f"Criando arquivo de teste: '{arquivo_original}'...")
        with open(arquivo_original, 'w', encoding='utf-8') as f:
            f.write("Este é um arquivo de dados importante.\n")
            f.write("Contém informações que precisam ser preservadas.\n")
            f.write("Por isso, vamos fazer um backup renomeando-o.\n")
        print(f"✓ Arquivo criado com sucesso!\n")
    
    # Chamar função de renomeação
    sucesso = renomear_arquivo(arquivo_original, arquivo_backup)
    
    # Verificar resultado
    if sucesso:
        print("Verificando resultado final...")
        print(f"  Arquivo original existe? {os.path.exists(arquivo_original)}")
        print(f"  Arquivo backup existe? {os.path.exists(arquivo_backup)}")
        
        # Limpar: renomear de volta para não deixar arquivos espalhados
        print(f"\nLimpando... renomeando de volta para '{arquivo_original}'")
        os.rename(arquivo_backup, arquivo_original)
        print("✓ Limpeza concluída!\n")


if __name__ == "__main__":
    demonstrar_renomeacao()
