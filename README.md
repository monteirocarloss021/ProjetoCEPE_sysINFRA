# SysInfra - Sistema de Dimensionamento e Quantificação de Fundações Profundas

![Status](https://img.shields.io/badge/Status-Em_Desenvolvimento-yellow) ![Language](https://img.shields.io/badge/Language-Python-blue) ![Context](https://img.shields.io/badge/Context-Engenharia_Civil_ITA-green)

**SysInfra** é uma ferramenta computacional desenvolvida para automatizar a quantificação de armaduras (aço) em estacas de fundação. O projeto foi concebido no contexto de um estágio em Engenharia Civil no **ITA (Instituto Tecnológico de Aeronáutica)**, visando aumentar a produtividade, a rastreabilidade e a padronização no levantamento de quantitativos de obras de infraestrutura.

## 📋 Sobre o Projeto

O objetivo principal do software é converter parâmetros de projeto e detalhamento técnico em quantitativos consolidados de massa de aço (kg). A ferramenta atende à necessidade de calcular rapidamente o consumo de aço para diferentes cenários de fundações (como estacas hélice contínua e escavadas), gerando relatórios para orçamentação e planejamento conforme as normas brasileiras.

## 🚀 Funcionalidades Principais

### 1. Parametrização de Geometria e Armadura
O sistema permite a entrada intuitiva de dados através de uma interface gráfica amigável:
* **Geometria da Estaca:** Definição de diâmetro, comprimento do fuste e cobrimento.
* **Definição de Trecho Armado:** Flexibilidade para definir se a estaca é armada integralmente ou apenas nos metros iniciais (comum em estacas Hélice Contínua).

### 2. Detalhamento em Níveis (N1 a N5)
O software estrutura o cálculo da armadura em cinco níveis:
* **N1 - Armadura Longitudinal:** Quantidade e bitola das barras principais.
* **N2 - Armadura Transversal:** Suporte para estribos anelares (por espaçamento) ou armadura helicoidal (por passo).
* **N3 - Armadura de Enrijecimento:** Inclusão de anéis enrijecedores padronizados para gaiolas de armadura.
* **N4 e N5 - Armaduras Complementares:** Barras adicionais (quantidade, comprimento e bitola), preenchidas pelas tabelas para estacas hélice contínua.

### 3. Base de Conhecimento Normativa
Integração com tabelas de recomendação baseadas na **ABNT NBR 6122**, oferecendo:
* Tabelas de dimensionamento padrão para Estacas Hélice Contínua, Estaca-Raiz e Escavadas.
* Preenchimento automático da armadura ao escolher o tipo e o diâmetro da estaca.
* Sugestões de bitolas e espaçamentos mínimos conforme o diâmetro da estaca.

### 4. Relatórios e Exportação
* **Painel de Resultados:** Indicadores de total de aço, tabelas de estacas e de resumo por bitola (com participação percentual).
* **Detalhamento Técnico:** Desenho da seção A-A, vista lateral e detalhes construtivos da estaca selecionada.
* **Exportação:** Geração de relatórios técnicos em formato `.TXT` contendo o memorial de cálculo e o resumo de materiais.
* **Resumo de Materiais:** Consolidação por diâmetro (bitola) para facilitar a compra de insumos.

## 📸 Capturas de Tela

| Interface Principal | Resultados |
|:-------------------:|:----------:|
| *Preenchimento de parâmetros e armadura* | *Indicadores, estacas e resumo por bitola* |
| ![Formulário](docs/capturas/formulario.png) | ![Resultados](docs/capturas/resultados.png) |

| Detalhamento Técnico | Tabelas Normativas |
|:--------------------:|:------------------:|
| *Seção A-A e vista lateral da estaca* | *Consulta de padrões de norma* |
| ![Detalhamento](docs/capturas/detalhamento.png) | ![Tabelas](docs/capturas/tabelas.png) |


## ▶️ Como Executar

Requisitos: **Python 3.9+** com Tkinter (já incluso no Python para Windows e macOS; no Linux, `sudo apt install python3-tk`). A única dependência externa é o **Pillow**, usado para redimensionar os logos com nitidez (sem ele o programa funciona, mas os logos perdem qualidade).

```bash
git clone https://github.com/monteirocarloss021/ProjetoCEPE_sysINFRA.git
cd ProjetoCEPE_sysINFRA
pip install -r requirements.txt
python main.py          # ou: python -m sysinfra
```

Para atualizar uma cópia já existente: `git pull` e, se o `requirements.txt` mudou, `pip install -r requirements.txt` de novo.

No Windows com escala de tela acima de 100% (125%, 150%...), o programa se declara compatível com DPI alto, então textos e imagens aparecem nítidos em vez de ampliados e borrados.

Opcionalmente, é possível instalar como pacote e abrir pelo comando `sysinfra`:

```bash
pip install .
sysinfra
```

## 🗂️ Estrutura do Projeto

O código é organizado em camadas, separando a lógica de engenharia da interface gráfica:

```
ProjetoCEPE_sysINFRA/
├── main.py                      # Ponto de entrada da aplicação
├── sysinfra/                    # Pacote principal
│   ├── __main__.py              # Permite "python -m sysinfra"
│   ├── dados/
│   │   ├── aco.py               # Massa linear por bitola (NBR 7480) e fator de perda
│   │   └── recomendacoes.py     # Tabelas Hélice Contínua, Raiz, Escavada, N4 e N5
│   ├── modelos/
│   │   └── estaca.py            # Classe Estaca (geometria + armaduras N1 a N5)
│   ├── calculo/
│   │   └── quantitativos.py     # Cálculo do peso de aço por bitola
│   ├── relatorio/
│   │   └── txt.py               # Exportação do memorial de cálculo (.TXT)
│   └── ui/                      # Interface gráfica (Tkinter)
│       ├── app.py               # Janela principal e ações dos botões
│       ├── tema.py              # Identidade visual: paleta, fontes e estilos ttk
│       ├── widgets.py           # Componentes visuais reutilizáveis
│       ├── formulario.py        # Formulário de entrada + recomendações automáticas
│       ├── painel_resultados.py # Aba "Relatório e Quantitativos"
│       ├── visualizador.py      # Aba "Detalhamento Técnico" (desenhos)
│       └── aba_recomendacoes.py # Aba "Tabelas de Recomendação"
├── tests/                       # Testes automatizados (unittest)
├── assets/                      # Logos usados pelo programa (ITA e CEPE)
├── docs/capturas/               # Capturas de tela usadas neste README
└── prototipos/                  # Versões anteriores (histórico)
```

As camadas `dados`, `modelos`, `calculo` e `relatorio` não dependem do Tkinter, por isso podem ser testadas e reaproveitadas (por exemplo, em scripts ou em uma futura versão web).

## ✅ Testes

```bash
python -m unittest discover -s tests -t .
```

Os valores esperados dos testes foram obtidos com o protótipo original, garantindo que a modularização não alterou os resultados de cálculo.

## 📚 Normas de Referência

O desenvolvimento do algoritmo de cálculo e as tabelas de recomendação baseiam-se nas seguintes normas técnicas:

* **ABNT NBR 6122:** Projeto e execução de fundações.
* **ABNT NBR 6118:** Projeto de estruturas de concreto - Procedimento.
* **ABNT NBR 7480:** Aço destinado a armaduras para estruturas de concreto armado.

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python
* **Interface Gráfica:** Tkinter + ttk com tema visual próprio (`sysinfra/ui/tema.py`)
* **Imagens:** Pillow, para o redimensionamento nítido dos logos
* **Cálculo:** Algoritmos de conversão de geometria linear para massa (kg) baseados em densidade linear nominal.

---
*Este projeto foi desenvolvido como parte das atividades de estágio curricular do curso de Engenharia Civil do ITA - Ano 2026.*
