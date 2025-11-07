from reportlab.pdfgen import canvas

def gerar_pdf(codigo, dados_aluno):
    pdf = canvas.Canvas(f"{codigo}.pdf")
    pdf.setTitle(f"Relatório de {dados_aluno['Aluno']}")
    
    pdf.setFont("Helvetica-Bold", 14)
    pdf.setFillColor('blue')
    pdf.drawString(10, 800, f"RELATÓRIO DE NOTAS - {dados_aluno['Aluno'].upper()}")
    
    pdf.setFont("Helvetica", 12)
    pdf.setFillColor('black')
    pdf.drawString(10, 780, f"Turma: {dados_aluno['TURMA']}")
    
    media = dados_aluno.get('MÉDIA AT4', None)
    try:
        media_val = float(media)
    except (ValueError, TypeError):
        media_val = None
    
    if media_val is None:
        media_display = "NÃO INFORMADO"
        media_color = 'gray'
    elif 0 <= media_val <= 5.9:
        media_display = round(media_val, 2)
        media_color = 'red'
    else:
        media_display = round(media_val, 2)
        media_color = 'blue'
    
    pdf.setFillColor(media_color)
    pdf.drawString(10, 760, f"MÉDIA AT4: {media_display}")
    
    y_position = 720
    pdf.setFillColor('black')
    pdf.drawString(10, y_position, "DISCIPLINA")
    pdf.drawString(200, y_position, "NOTA")
    y_position -= 10
    pdf.line(10, y_position, 300, y_position)
    y_position -= 20
    
    for disciplina, nota in dados_aluno.items():
        if disciplina not in ['Aluno', 'TURMA', 'MÉDIA AT4', 'Código']:
            if nota is None or nota == "" or str(nota).lower() == "nan":
                nota_str = "NÃO INFORMADO"
                color = 'gray'
            else:
                try:
                    nota_val = float(nota)
                    if 0 <= nota_val <= 5.9:
                        nota_str = round(nota_val, 2)
                        color = 'red'
                    elif 6 <= nota_val <= 10:
                        nota_str = round(nota_val, 2)
                        color = 'blue'
                    else:
                        nota_str = str(nota)
                        color = 'black'
                except (ValueError, TypeError):
                    nota_str = "NÃO INFORMADO"
                    color = 'gray'
            
            pdf.setFillColor('black')
            pdf.drawString(10, y_position, disciplina)
            pdf.setFillColor(color)
            pdf.drawString(200, y_position, str(nota_str))
            y_position -= 20
    
    pdf.save()
    print(f"PDF gerado para {dados_aluno['Aluno']}")
