# exportador.py
import os
from openpyxl import Workbook, load_workbook

ARQUIVO_EXCEL = "orcamentos_3d.xlsx"

def salvar_no_excel(resumo):
    if os.path.exists(ARQUIVO_EXCEL):
        wb = load_workbook(ARQUIVO_EXCEL)
        ws = wb.active
    else:
        wb = Workbook()
        ws = wb.active
        ws.append(["Peça", "Material (R$)", "Energia (R$)", "Custo Total (R$)", "Preço Venda (R$)", "Lucro (R$)"])

    ws.append([
        resumo["peca"],
        resumo["custo_material"],
        resumo["custo_energia"],
        resumo["custo_total"],
        resumo["preco_venda"],
        resumo["lucro"]
    ])
    wb.save(ARQUIVO_EXCEL)
