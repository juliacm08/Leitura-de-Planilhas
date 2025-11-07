import pandas as pd
from gerarpdf import gerar_pdf  

def gerar_html(codigo, dados_aluno):
    gif_media_baixa_1 = "imagens/homer.gif"
    gif_media_baixa_2 = "imagens/simpsons.gif"
    gif_media_alta_1 = "imagens/flanders.gif"
    gif_media_alta_2 = "imagens/dance.gif"

    media = dados_aluno.get('MÉDIA AT4', None)
    
    try:
        media_val = float(media)
    except (ValueError, TypeError):
        media_val = None

    if media_val is not None and media_val < 6:
        gif_url_1 = gif_media_baixa_1
        gif_url_2 = gif_media_baixa_2
    else:
        gif_url_1 = gif_media_alta_1
        gif_url_2 = gif_media_alta_2

    if media_val is None:
        media_display = "NÃO INFORMADO"
        media_class = "média-nao-informada"
    elif 0 <= media_val <= 5.9:
        media_display = round(media_val, 2)
        media_class = "média-vermelha"
    else:
        media_display = round(media_val, 2)
        media_class = "média-azul"

    html_content = f"""
    <!DOCTYPE html>
    <html lang="pt-br">
    <head>
        <meta charset="UTF-8">
        <title>Relatório de {dados_aluno['Aluno']}</title>
        <style>
            body {{font-family: Arial, sans-serif; background-color:#87CEFA; text-align:center; padding:20px;}}
            .main-content {{max-width:900px; margin:auto; background-color:#FFF; padding:20px; border-radius:15px; border:4px solid #FFD700;}}
            .média {{font-size:2em; padding:10px 20px; border-radius:10px; margin:20px;}}
            .média-vermelha {{background-color:red;color:white;}}
            .média-azul {{background-color:blue;color:white;}}
            .média-nao-informada {{background-color:gray;color:white;}}
            table {{width:80%; margin:auto; border-collapse:collapse;}}
            th, td {{padding:12px; border:2px solid #FFD700;}}
            th {{background-color:#FF69B4;color:white;}}
            .nota-baixa {{color:red;font-weight:bold;}}
            .nota-alta {{color:blue;font-weight:bold;}}
            .nota-nao-informada {{color:gray;font-style:italic;}}
            .gif-container {{display:flex; justify-content:center; gap:20px; margin:20px 0;}}
            .gif-container img {{width:200px;height:200px; border:3px solid #FFD700; border-radius:8px;}}
            .botao-pdf {{
                background-color: #FF1493; 
                padding: 15px 30px;
                border: none;
                color: white;
                font-size: 1.2em;
                cursor: pointer;
                border-radius: 20px;
                margin-top: 20px;
            }}
        </style>
        <script>
            function gerarPdf() {{
                alert('PDF gerado com sucesso!');
            }}
        </script>
    </head>
    <body>
        <div class="main-content">
            <h1>Relatório de Notas - {dados_aluno['Aluno']}</h1>
            <p>Turma: {dados_aluno['TURMA']}</p>
            <div class="gif-container">
                <img src="{gif_url_1}" alt="Gif 1">
                <img src="{gif_url_2}" alt="Gif 2">
            </div>
            <div class="média {media_class}">MÉDIA AT4: {media_display}</div>
            <table>
                <tr><th>Disciplina</th><th>Nota</th></tr>
    """

    for disciplina, nota in dados_aluno.items():
        if disciplina not in ['Aluno','TURMA','MÉDIA AT4','Código']:
            if nota is None or nota == "" or str(nota).lower() == "nan":
                class_name = "nota-nao-informada"
                nota_display = "NÃO INFORMADO"
            else:
                try:
                    nota_val = float(nota)
                    if 0 <= nota_val <= 5.9:
                        class_name = "nota-baixa"
                        nota_display = round(nota_val, 2)
                    elif 6 <= nota_val <= 10:
                        class_name = "nota-alta"
                        nota_display = round(nota_val, 2)
                    else:
                        class_name = ""
                        nota_display = nota
                except (ValueError, TypeError):
                    class_name = "nota-nao-informada"
                    nota_display = "NÃO INFORMADO"

            html_content += f"<tr><td>{disciplina}</td><td class='{class_name}'>{nota_display}</td></tr>"

    html_content += """
            </table>
            <button class="botao-pdf" onclick="gerarPdf()">Gerar PDF</button>
        </div>
    </body>
    </html>
    """

    with open(f"{codigo}.html", "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"HTML gerado para {dados_aluno['Aluno']}")

    gerar_pdf(codigo, dados_aluno)
