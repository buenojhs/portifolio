import pandas as pd
import re

def processar_arquivo_para_excel(nome_arquivo):
    # Extrai números e nomes de um arquivo de texto
    numeros = []
    nomes = []

    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as file:
            for linha in file:
                # Usa regex para encontrar o número e o nome na linha
                match = re.search(r'^(\d+):\s*(.*)$', linha.strip())
                if match:
                    numero = int(match.group(1))
                    nome = match.group(2).strip()
                    
                    numeros.append(numero)
                    nomes.append(nome)

    except FileNotFoundError:
        print(f"Erro: O arquivo '{nome_arquivo}' não foi encontrado.")
        print("Certifique-se de que o arquivo está na mesma pasta que o script.")
        return

    # Verifica se as listas têm o mesmo tamanho
    if len(numeros) > 0 and len(numeros) == len(nomes):
        # Cria um DataFrame do pandas com os dados
        df = pd.DataFrame({
            'Número': numeros,
            'Nome Completo': nomes
        })

        # Salva o DataFrame em um arquivo Excel (.xlsx)
        try:
            df.to_excel('transcricao_final.xlsx', index=False)
            print("-------------------------------------")
            print("A planilha foi criada com sucesso!")
            print("Nome do arquivo: transcricao_final.xlsx")
            print("-------------------------------------")
            print("\nPrévia do DataFrame:")
            print(df.head())
        except Exception as e:
            print(f"\nOcorreu um erro ao salvar o arquivo: {e}")
            print("Certifique-se de que a biblioteca 'openpyxl' está instalada.")
    else:
        print("-------------------------------------")
        print("Erro: O formato dos dados no arquivo não é válido ou as listas não têm o mesmo tamanho.")
        print("Certifique-se de que cada linha está no formato 'número: nome completo'.")
        print("-------------------------------------")

# Chama a função para processar o arquivo
processar_arquivo_para_excel('transcricao.txt')