import openpyxl
from PIL import Image, ImageDraw, ImageFont

workbook_alunos = openpyxl.load_workbook('planilha_alunos.xlsx')
sheet_alunos = workbook_alunos['Sheet1']

for indice, linha in enumerate(sheet_alunos.iter_rows(min_row=2, max_row=2)):

    nome_curso = linha[0].value
    nome_participante = linha[1].value
    tipo_participacao = linha[2].value
    carga_horaria = linha[5].value

    data_inicio = linha[3].value
    data_final = linha[4].value
    data_emissao = linha[6].value

    fonte_nome = ImageFont.truetype('./tahomabd.ttf', 90)
    fonte_geral = ImageFont.truetype('./tahoma.ttf', 80)
    fonte_pequena = ImageFont.truetype('./tahoma.ttf', 60)

    imagem = Image.open('./certificado_padrao.jpg')
    desenhar = ImageDraw.Draw(imagem)

    desenhar.text((1050, 825), nome_participante,
                  fill='black', font=fonte_nome)
    desenhar.text((1080, 950), nome_curso, fill='black', font=fonte_geral)
    desenhar.text((1440, 1070), tipo_participacao,
                  fill='black', font=fonte_geral)
    desenhar.text((1500, 1190), str(carga_horaria),
                  fill='black', font=fonte_geral)
    desenhar.text((730, 1780), data_inicio, fill='black', font=fonte_pequena)
    desenhar.text((730, 1930), data_final, fill='black', font=fonte_pequena)
    desenhar.text((2200, 1930), data_emissao, fill='black', font=fonte_pequena)

    imagem.save(f'./certificados/{nome_participante} certificado.png')
