# calculadora.py
class Orcamento3D:
    def __init__(self, nome_peca, peso_gramas, tempo_horas, preco_kg_filamento , potencia_watts , tarifa_kwh,):
        self.nome_peca = nome_peca
        self.peso_gramas = peso_gramas
        self.tempo_horas = tempo_horas
        self.preco_kg_filamento = preco_kg_filamento
        self.potencia_watts = potencia_watts
        self.tarifa_kwh = tarifa_kwh

    def calcular_custo_material(self):
        return (self.peso_gramas / 1000) * self.preco_kg_filamento

    def calcular_custo_energia(self):
        consumo_kwh = (self.potencia_watts / 1000) * self.tempo_horas
        return consumo_kwh * self.tarifa_kwh

    def calcular_resumo(self, porcentagem_lucro, porcentagem_taxa_mao_obra):
        material = self.calcular_custo_material()
        energia = self.calcular_custo_energia()

        custo_base = material + energia
        mao_de_obra = custo_base * (porcentagem_taxa_mao_obra / 100)
        custo_total = custo_base + mao_de_obra
        
        preco_venda = custo_total * (1 + (porcentagem_lucro / 100))
        lucro = preco_venda - custo_total

        return {
            "peca": self.nome_peca,
            "custo_material": round(material, 2),
            "custo_energia": round(energia, 2),
            "mao_de_obra": round(mao_de_obra ,2),
            "custo_total": round(custo_total, 2),
            "preco_venda": round(preco_venda, 2),
            "lucro": round(lucro, 2)
        }
