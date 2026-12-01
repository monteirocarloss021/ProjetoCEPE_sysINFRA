"""Tabela de aço CA-50/CA-60: massa linear nominal por bitola (NBR 7480)."""

# Bitola (mm) -> massa linear nominal (kg/m)
TABELA_ACO = {
    4.2: 0.109, 5.0: 0.154, 6.3: 0.245, 8.0: 0.395,
    10.0: 0.617, 12.5: 0.963, 16.0: 1.578, 20.0: 2.466, 25.0: 3.853
}

# Acréscimo aplicado a todos os comprimentos para cobrir transpasses e cortes (10%).
FATOR_PERDA = 1.10

BITOLAS_DISPONIVEIS = list(TABELA_ACO.keys())


def peso_linear(bitola_mm):
    """Massa linear (kg/m) da bitola informada, ou 0 se não tabelada."""
    return TABELA_ACO.get(bitola_mm, 0)
