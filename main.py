import pandas as pd
from prettytable import PrettyTable
from paginas import gerar_html

while True:
    nome_arquivo = input("Insira o nome da pasta Excel (ex: 'Pasta1'): ")
    nome_planilha = input("Insira o nome da planilha: ")

    if not nome_arquivo.endswith(".xlsx"):
        nome_arquivo += ".xlsx"

    caminho_arquivo = f"D:/pooi_4bimestre/{nome_arquivo}"

    try:
        pasta = pd.read_excel(caminho_arquivo, sheet_name=nome_planilha)
        print(f"Planilha '{nome_planilha}' carregada com sucesso!\n")
        break
    except Exception as e:
        print(f"Erro ao ler o arquivo ou a planilha: {e}")
        print("Tente novamente.\n")

for i in range(len(pasta)):
    linha = pasta.iloc[i]
    
    print(f"Aluno na linha {i + 2}: {linha['Aluno']}")
    
    colunas = pasta.columns.tolist()
    tabela = PrettyTable()
    tabela.field_names = colunas

    linha_formatada = []
    for col in colunas:
        valor = linha[col]
        try:
            valor = round(float(valor), 2)
        except (ValueError, TypeError):
            pass
        linha_formatada.append(valor)

    tabela.add_row(linha_formatada)
    print(tabela)
    
    gerar_html(linha['Código'], linha)
    
    print("\n" + "-"*80 + "\n")
