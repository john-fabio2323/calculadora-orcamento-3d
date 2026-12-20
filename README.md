# Calculadora de Orçamento para Impressão 3D

Aplicação desktop desenvolvida em Python para automatizar o cálculo de custos, precificação e lucro de peças impressas em 3D, com consulta de cotação do dólar em tempo real e exportação automática de orçamentos para Excel.

## Funcionalidades

- **Cálculo Completo e Flexível:**
  - Calcula o custo exato de material (baseado no peso em gramas e no preço do kg do filamento) e o consumo de energia elétrica (potência em Watts, tempo de impressão e tarifa de kWh).
  - Permite configurar livremente a porcentagem de **mão de obra / custos operacionais** e a **margem de lucro** desejada.
- **Cotação do Dólar em Tempo Real:** Integração com API REST pública para exibir o valor atualizado do dólar direto na interface.
- **Exportação Automática para Excel (`.xlsx`):** Registra o histórico de todos os orçamentos calculados em uma planilha organizada usando `openpyxl`.
- **Interface Gráfica Moderna:** Desenvolvida com `CustomTkinter` em modo escuro, rótulos claros para cada entrada e botão rápido para limpar os campos.

## Estrutura do Projeto

```text
calculadora-orcamento-3d/
├── .gitignore         # Arquivos e pastas ignorados pelo Git
├── api_cotacao.py     # Consumo de API externa para buscar a cotação do dólar
├── calculadora.py     # Classe Orcamento3D (regras de negócio e cálculos em POO)
├── exportador.py      # Automação de criação e escrita na planilha Excel
├── main.py            # Interface gráfica, eventos e fluxo principal da aplicação
├── README.md          # Documentação do repositório
└── requirements.txt   # Dependências do projeto
```

## Tecnologias Utilizadas

- **Python 3**
- **CustomTkinter** (Interface gráfica desktop)
- **Requests** (Consumo de API REST)
- **OpenPyXL** (Manipulação de planilhas Excel)

## Como Executar o Projeto

1. **Clone o repositório:**
   ```bash
   git clone https://github.com
   cd calculadora-orcamento-3d
   ```

2. **Crie e ative um ambiente virtual:**
   ```bash
   python -m venv .venv
   # No Windows (PowerShell):
   .\.venv\Scripts\Activate.ps1
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Execute a aplicação:**
   ```bash
   python main.py
   ```
