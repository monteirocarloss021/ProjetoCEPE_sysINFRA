"""Tabelas de recomendação de armadura por tipo de estaca.

Fontes: ABNT NBR 6122 e Velloso & Lopes - Engenharia de Fundações (2018).
"""

# Dados da tabela de recomendação COMPLETA para Hélice Contínua
TABELA_HELICE_COMPLETA = {
    25: {
        'n1': 4, 'phi1': 16.0,
        'n2_phi': 6.3, 'compr_n2': '0,75 m', 'transpasse_n2': '0,50 m',
        'n3_phi': 12.5, 'compr_n3': '0,88 m', 'transpasse_n3': '0,50 m',
        'aco_50': {'n1_min': '2 x 1,50 m', 'n1_max': '2 x 3,00 m'},
        'aco_60_80': {'n1': '2 x 2,00 m'},
        'aco_90_140': {'n1': '2 x 3,00 m'}
    },
    30: {
        'n1': 4, 'phi1': 16.0,
        'n2_phi': 6.3, 'compr_n2': '0,98 m', 'transpasse_n2': '0,50 m',
        'n3_phi': 12.5, 'compr_n3': '1,13 m', 'transpasse_n3': '0,50 m',
        'aco_50': {'n1_min': '2 x 1,50 m', 'n1_max': '2 x 3,00 m'},
        'aco_60_80': {'n1': '2 x 2,00 m'},
        'aco_90_140': {'n1': '2 x 3,00 m'}
    },
    35: {
        'n1': 4, 'phi1': 16.0,
        'n2_phi': 6.3, 'compr_n2': '1,13 m', 'transpasse_n2': '0,50 m',
        'n3_phi': 12.5, 'compr_n3': '1,13 m', 'transpasse_n3': '0,50 m',
        'aco_50': {'n1_min': '2 x 1,50 m', 'n1_max': '2 x 3,00 m'},
        'aco_60_80': {'n1': '2 x 2,00 m'},
        'aco_90_140': {'n1': '2 x 3,00 m'}
    },
    40: {
        'n1': 4, 'phi1': 16.0,
        'n2_phi': 6.3, 'compr_n2': '1,29 m', 'transpasse_n2': '0,50 m',
        'n3_phi': 12.5, 'compr_n3': '1,19 m', 'transpasse_n3': '0,50 m',
        'aco_50': {'n1_min': '2 x 1,50 m', 'n1_max': '2 x 3,00 m'},
        'aco_60_80': {'n1': '2 x 2,00 m'},
        'aco_90_140': {'n1': '2 x 3,00 m'}
    },
    50: {
        'n1': 6, 'phi1': 16.0,
        'n2_phi': 6.3, 'compr_n2': '1,60 m', 'transpasse_n2': '0,50 m',
        'n3_phi': 12.5, 'compr_n3': '1,50 m', 'transpasse_n3': '0,50 m',
        'aco_50': {'n1': 'a cada 3 metros'},
        'aco_60_80': {'n1': '2 x 2,00 m'},
        'aco_90_140': {'n1': '2 x 3,00 m'}
    },
    60: {
        'n1': 8, 'phi1': 16.0,
        'n2_phi': 6.3, 'compr_n2': '1,92 m', 'transpasse_n2': '0,50 m',
        'n3_phi': 12.5, 'compr_n3': '1,82 m', 'transpasse_n3': '0,50 m',
        'aco_60_80': {'n1': 'a cada 2 metros'},
        'aco_90_140': {'n1': '2 x 3,00 m'}
    },
    70: {
        'n1': 10, 'phi1': 16.0,
        'n2_phi': 6.3, 'compr_n2': '2,23 m', 'transpasse_n2': '0,50 m',
        'n3_phi': 12.5, 'compr_n3': '2,13 m', 'transpasse_n3': '0,50 m',
        'aco_60_80': {'n1': 'a cada 2 metros'},
        'aco_90_140': {'n1': '2 x 3,00 m'}
    },
    80: {
        'n1': 8, 'phi1': 20.0,
        'n2_phi': 8.0, 'compr_n2': '2,55 m', 'transpasse_n2': '0,50 m',
        'n3_phi': 12.5, 'compr_n3': '2,42 m', 'transpasse_n3': '0,50 m',
        'aco_60_80': {'n1': 'a cada 2 metros'},
        'aco_90_140': {'n1': '2 x 3,00 m'}
    },
    90: {
        'n1': 11, 'phi1': 20.0,
        'n2_phi': 8.0, 'compr_n2': '2,86 m', 'transpasse_n2': '0,50 m',
        'n3_phi': 12.5, 'compr_n3': '2,74 m', 'transpasse_n3': '0,50 m',
        'aco_90_140': {'n1': 'a cada 2 metros'}
    },
    100: {
        'n1': 13, 'phi1': 20.0,
        'n2_phi': 8.0, 'compr_n2': '3,18 m', 'transpasse_n2': '0,50 m',
        'n3_phi': 12.5, 'compr_n3': '3,05 m', 'transpasse_n3': '0,50 m',
        'aco_90_140': {'n1': 'a cada 2 metros'}
    },
    110: {
        'n1': 16, 'phi1': 20.0,
        'n2_phi': 8.0, 'compr_n2': '3,49 m', 'transpasse_n2': '0,50 m',
        'n3_phi': 12.5, 'compr_n3': '3,36 m', 'transpasse_n3': '0,50 m',
        'aco_90_140': {'n1': 'a cada 2 metros'}
    },
    120: {
        'n1': 18, 'phi1': 20.0,
        'n2_phi': 8.0, 'compr_n2': '3,80 m', 'transpasse_n2': '0,50 m',
        'n3_phi': 12.5, 'compr_n3': '3,68 m', 'transpasse_n3': '0,50 m',
        'aco_90_140': {'n1': 'a cada 2 metros'}
    },
    130: {
        'n1': 22, 'phi1': 20.0,
        'n2_phi': 8.0, 'compr_n2': '4,12 m', 'transpasse_n2': '0,50 m',
        'n3_phi': 12.5, 'compr_n3': '3,99 m', 'transpasse_n3': '0,50 m',
        'aco_90_140': {'n1': 'a cada 2 metros'}
    },
    140: {
        'n1': 25, 'phi1': 20.0,
        'n2_phi': 8.0, 'compr_n2': '4,43 m', 'transpasse_n2': '0,50 m',
        'n3_phi': 12.5, 'compr_n3': '4,31 m', 'transpasse_n3': '0,50 m',
        'aco_90_140': {'n1': 'a cada 2 metros'}
    },
}

# Dados da tabela de recomendação para Estaca-Raiz
TABELA_RAIZ_COMPLETA = {
    10: {
        'opcoes_n1': [
            {'n': 1, 'phi': 16.0},
            {'n': 4, 'phi': 8.0}
        ],
        'n2_phi': 5.0,
        'espacamento_n2': 20,
        'diametro_estribo': 6.7
    },
    12: {
        'opcoes_n1': [
            {'n': 1, 'phi': 25.0},
            {'n': 4, 'phi': 12.5}
        ],
        'n2_phi': 5.0,
        'espacamento_n2': 20,
        'diametro_estribo': 6.7
    },
    15: {
        'opcoes_n1': [
            {'n': 3, 'phi': 16.0},
            {'n': 5, 'phi': 12.5}
        ],
        'n2_phi': 5.0,
        'espacamento_n2': 20,
        'diametro_estribo': 8.3
    },
    16: {
        'opcoes_n1': [
            {'n': 4, 'phi': 16.0}
        ],
        'n2_phi': 5.0,
        'espacamento_n2': 20,
        'diametro_estribo': 8.3
    },
    20: {
        'opcoes_n1': [
            {'n': 5, 'phi': 16.0}
        ],
        'n2_phi': 6.3,
        'espacamento_n2': 20,
        'diametro_estribo': 9.9
    },
    25: {
        'opcoes_n1': [
            {'n': 6, 'phi': 16.0},
            {'n': 4, 'phi': 20.0}
        ],
        'n2_phi': 6.3,
        'espacamento_n2': 20,
        'diametro_estribo': 14.0
    },
    31: {
        'opcoes_n1': [
            {'n': 7, 'phi': 16.0},
            {'n': 5, 'phi': 20.0}
        ],
        'n2_phi': 6.3,
        'espacamento_n2': 20,
        'diametro_estribo': 19.0
    },
    41: {
        'opcoes_n1': [
            {'n': 6, 'phi': 20.0},
            {'n': 5, 'phi': 22.0}
        ],
        'n2_phi': 6.3,
        'espacamento_n2': 20,
        'diametro_estribo': 25.0
    },
    50: {
        'opcoes_n1': [
            {'n': 7, 'phi': 20.0},
            {'n': 6, 'phi': 22.0}
        ],
        'n2_phi': 6.3,
        'espacamento_n2': 20,
        'diametro_estribo': 34.0
    }
}

# Dados da tabela de recomendação para Estacas Escavadas
TABELA_ESCAVADA_COMPLETA = {
    25: {
        'n1': 4, 'phi1': 10.0,
        'n2_phi': 5.0, 'espacamento_n2': 20,
        'n3_phi': None, 'n3_espac_m': None
    },
    30: {
        'n1': 4, 'phi1': 12.5,
        'n2_phi': 6.3, 'espacamento_n2': 20,
        'n3_phi': None, 'n3_espac_m': None
    },
    40: {
        'n1': 6, 'phi1': 12.5,
        'n2_phi': 6.3, 'espacamento_n2': 20,
        'n3_phi': 10.0, 'n3_espac_m': 2.0
    },
    50: {
        'n1': 6, 'phi1': 16.0,
        'n2_phi': 6.3, 'espacamento_n2': 20,
        'n3_phi': 12.5, 'n3_espac_m': 2.0
    },
    60: {
        'n1': 8, 'phi1': 16.0,
        'n2_phi': 8.0, 'espacamento_n2': 20,
        'n3_phi': 12.5, 'n3_espac_m': 2.0
    },
}

# Dados da tabela N4 - Reforço (Hélice Contínua)
TABELA_N4_HELICE = {
    25:  {'espacamento_m': 3, 'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
    30:  {'espacamento_m': 3, 'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
    40:  {'espacamento_m': 3, 'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
    50:  {'espacamento_m': 3, 'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
    60:  {'espacamento_m': 2, 'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
    70:  {'espacamento_m': 2, 'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
    80:  {'espacamento_m': 2, 'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
    90:  {'espacamento_m': 2, 'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
    100: {'espacamento_m': 2, 'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
    110: {'espacamento_m': 2, 'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
    120: {'espacamento_m': 2, 'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
    130: {'espacamento_m': 2, 'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
    140: {'espacamento_m': 2, 'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
}

# Dados da tabela N5 - Detalhe "x" da Cabeça (Hélice Contínua)
TABELA_N5_HELICE = {
    25:  {'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
    30:  {'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
    40:  {'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
    50:  {'quantidade': 2, 'comprimento_m': 1.5, 'phi': 12.5},
    60:  {'quantidade': 2, 'comprimento_m': 2.0, 'phi': 12.5},
    70:  {'quantidade': 2, 'comprimento_m': 2.0, 'phi': 12.5},
    80:  {'quantidade': 2, 'comprimento_m': 2.0, 'phi': 12.5},
    90:  {'quantidade': 2, 'comprimento_m': 3.0, 'phi': 12.5},
    100: {'quantidade': 2, 'comprimento_m': 3.0, 'phi': 12.5},
    110: {'quantidade': 2, 'comprimento_m': 3.0, 'phi': 12.5},
    120: {'quantidade': 2, 'comprimento_m': 3.0, 'phi': 12.5},
    130: {'quantidade': 2, 'comprimento_m': 3.0, 'phi': 12.5},
    140: {'quantidade': 2, 'comprimento_m': 3.0, 'phi': 12.5},
}

# Diâmetros (cm) oferecidos no formulário para cada tipo de estaca
DIAMETROS_HELICE = [25, 30, 35, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140]
DIAMETROS_RAIZ = [10, 12, 15, 16, 20, 25, 31, 41, 50]
DIAMETROS_ESCAVADA = [25, 30, 40, 50, 60]
