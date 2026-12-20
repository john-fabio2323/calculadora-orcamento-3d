# main.py
import customtkinter as ctk
from calculadora import Orcamento3D
from api_cotacao import buscar_dolar
from exportador import salvar_no_excel

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.title("Calculadora de Orçamento 3D")
app.geometry("450x680")

frame_scroll = ctk.CTkScrollableFrame(app, width=410, height=640)
frame_scroll.pack(pady=10, padx=10, fill="both", expand=True)


dolar = buscar_dolar()
texto_dolar = f"Dólar hoje: R$ {dolar:.2f}" if dolar else "Dólar: offline"
ctk.CTkLabel(frame_scroll, text=texto_dolar, font=("Arial", 13)).pack(pady=(15, 5))

ctk.CTkLabel(frame_scroll,text ="Nome da peça:", font = ("Arial" , 12, "bold")).pack(pady=(8, 0))
entrada_peca = ctk.CTkEntry(frame_scroll, placeholder_text = "Nome da peça (ex: Chaveiro 3D)", width=380)
entrada_peca.pack(pady=8)

ctk.CTkLabel(frame_scroll,text ="Peso da peça (gramas):", font = ("Arial" , 12, "bold")).pack(pady=(8, 0))
entrada_peso = ctk.CTkEntry(frame_scroll, placeholder_text = "Peso em gramas (ex: 15)", width=380)
entrada_peso.pack(pady=8)

ctk.CTkLabel(frame_scroll,text ="Tempo:", font = ("Arial" , 12, "bold")).pack(pady=(8, 0))
entrada_tempo = ctk.CTkEntry(frame_scroll, placeholder_text = "Tempo em horas (ex: 1.5)", width=380)
entrada_tempo.pack(pady=8)

ctk.CTkLabel(frame_scroll,text ="Preço do filamento:", font = ("Arial" , 12, "bold")).pack(pady=(8, 0))
entrada_filamento = ctk.CTkEntry(frame_scroll, placeholder_text = "Preço do filamento em kg (ex: 1.0)", width=380)
entrada_filamento.pack(pady=8)

ctk.CTkLabel(frame_scroll,text ="Potênica da impressora (em watts):", font = ("Arial" , 12, "bold")).pack(pady=(8, 0))
entrada_potencia = ctk.CTkEntry(frame_scroll, placeholder_text = "Potência da impressora em watts (ex: 150)", width=380)
entrada_potencia.pack(pady=8)

ctk.CTkLabel(frame_scroll,text ="Tarifa em kWh:", font = ("Arial" , 12, "bold")).pack(pady=(8, 0))
entrada_energia = ctk.CTkEntry(frame_scroll, placeholder_text = "Tarifa em kWh (ex: 0.225)", width=380)
entrada_energia.pack(pady=8)

ctk.CTkLabel(frame_scroll, text="Mão de obra (%):", font=("Arial", 12, "bold")).pack(pady=(8, 0))
entrada_mao_obra = ctk.CTkEntry(frame_scroll, placeholder_text="Ex: 15", width=280)
entrada_mao_obra.pack(pady=(2, 8))

ctk.CTkLabel(frame_scroll, text="Margem de lucro (%):", font=("Arial", 12, "bold")).pack(pady=(8, 0))
entrada_lucro = ctk.CTkEntry(frame_scroll, placeholder_text="Ex: 150", width=280)
entrada_lucro.pack(pady=(2, 8))

def limpar_campos():
    todas_entradas = [
        entrada_peca,
        entrada_peso,
        entrada_tempo,
        entrada_filamento,
        entrada_potencia,
        entrada_energia,
        entrada_mao_obra,
        entrada_lucro
    ]
    for campo in todas_entradas:
        campo.delete(0, "end")
    
    label_resultado.configure(text="")


label_resultado = ctk.CTkLabel(frame_scroll, text="", font=("Arial", 14, "bold"))
label_resultado.pack(pady=15)

def calcular_e_salvar():
    if entrada_peca.get().strip() == "":
        label_resultado.configure(text="Digite o nome da peça!")
        return
    
    try:
        nome = entrada_peca.get() or "Peça sem nome"
        peso = float(entrada_peso.get())
        tempo = float(entrada_tempo.get())
        filamento = float(entrada_filamento.get())
        potencia = float(entrada_potencia.get())
        energia = float(entrada_energia.get())
        mao_obra = float(entrada_mao_obra.get())
        margem = float(entrada_lucro.get())

        orcamento = Orcamento3D(nome, peso, tempo, filamento, potencia, energia, )
        resumo = orcamento.calcular_resumo(margem, mao_obra)
        salvar_no_excel(resumo)

        label_resultado.configure(
            text=f"Custo: R$ {resumo['custo_total']:.2f} | Venda: R$ {resumo['preco_venda']:.2f}\nLucro: R$ {resumo['lucro']:.2f} (Salvo no Excel!)"
        )
        
        
    except ValueError:
        label_resultado.configure(text="Digite apenas números em peso e tempo!")

ctk.CTkButton(frame_scroll, text="Calcular e Salvar Orçamento", command=calcular_e_salvar, width=380).pack(pady=10)

ctk.CTkButton(
    frame_scroll,
    text = "Limpar Campos",
    command = limpar_campos,
    fg_color="#555555",
    hover_color="#333333",
    width=280
).pack(pady=(0, 15))



app.mainloop()

