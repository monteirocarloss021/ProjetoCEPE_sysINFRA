"""Cálculo dos quantitativos de aço (kg por bitola) de uma estaca.

Todos os pesos incluem o fator de perda de 10% (``FATOR_PERDA``).
"""

import math

from ..dados.aco import FATOR_PERDA, TABELA_ACO


def comprimento_barra_longitudinal(estaca):
    """Comprimento de uma barra N1: trecho armado + arranque (m)."""
    return estaca.l_arm + estaca.arranque


def detalhar_n2_anelar(estaca):
    """Estribos anelares (N2): perímetro com gancho, nº de estribos e comprimento unitário (m)."""
    phi_tr = estaca.transversal['phi']
    s = estaca.transversal['s']
    perimetro = math.pi * (estaca.d_arm + phi_tr / 1000.0) + 0.10
    n_estribos = math.ceil(estaca.l_arm / s) + 1
    return {
        'perimetro': perimetro,
        'n_estribos': n_estribos,
        'compr_unit': n_estribos * perimetro,
    }


def detalhar_n2_helicoidal(estaca):
    """Espiral (N2): perímetro médio, comprimento por passo, nº de passos e comprimento unitário (m)."""
    s = estaca.transversal['s']
    perimetro_medio = math.pi * (estaca.d_arm)
    l_passo = math.sqrt(perimetro_medio**2 + s**2)
    num_passos = estaca.l_arm / s
    return {
        'perimetro_medio': perimetro_medio,
        'l_passo': l_passo,
        'num_passos': num_passos,
        'compr_unit': num_passos * l_passo,
    }


def comprimento_transversal_unitario(estaca):
    """Comprimento de N2 em UMA estaca (m); 0 se o tipo não for reconhecido."""
    tipo = estaca.transversal['tipo']
    if tipo == 'Anelar':
        return detalhar_n2_anelar(estaca)['compr_unit']
    if tipo == 'Helicoidal':
        return detalhar_n2_helicoidal(estaca)['compr_unit']
    return 0


def calcular_quantitativos(estaca):
    """Retorna ``{bitola_mm: peso_kg}`` para todas as unidades da estaca."""
    resumo_aco = {}

    def adicionar_peso(diametro, comprimento_total_m):
        peso_linear = TABELA_ACO.get(diametro, 0)
        peso = comprimento_total_m * peso_linear * FATOR_PERDA
        resumo_aco[diametro] = resumo_aco.get(diametro, 0) + peso

    # N1 - Longitudinal
    for long in estaca.longitudinal:
        l_n1_unitario = comprimento_barra_longitudinal(estaca)
        l_total = long['n'] * l_n1_unitario
        adicionar_peso(long['phi'], l_total * estaca.qtd)

    # N2 - Transversal (anelar ou helicoidal)
    if estaca.transversal:
        l_total_transv_unitario = comprimento_transversal_unitario(estaca)
        adicionar_peso(estaca.transversal['phi'], l_total_transv_unitario * estaca.qtd)

    # N3 - Anéis enrijecedores
    if getattr(estaca, "enrijecedor", None):
        phi_n3 = estaca.enrijecedor['phi']
        s_m = estaca.enrijecedor['s_m']
        perimetro = math.pi * (estaca.d_arm + phi_n3 / 1000.0) + 0.10
        n_aneis = math.ceil(estaca.l_arm / s_m)
        l_total_n3_unitario = perimetro * n_aneis
        adicionar_peso(phi_n3, l_total_n3_unitario * estaca.qtd)

    # N4 - Reforço
    if getattr(estaca, "n4", None):
        phi_n4 = estaca.n4['phi']
        n_reforcos = math.ceil(estaca.l_arm / estaca.n4['espacamento_m'])
        total_barras_n4 = estaca.n4['quantidade'] * n_reforcos
        l_total_n4_unitario = total_barras_n4 * estaca.n4['comprimento_m']
        adicionar_peso(phi_n4, l_total_n4_unitario * estaca.qtd)

    # N5 - Detalhe "x" da cabeça
    if getattr(estaca, "n5", None):
        phi_n5 = estaca.n5['phi']
        l_total_n5_unitario = estaca.n5['quantidade'] * estaca.n5['comprimento_m']
        adicionar_peso(phi_n5, l_total_n5_unitario * estaca.qtd)

    return resumo_aco


def resumo_por_bitola(estacas):
    """Soma os quantitativos de várias estacas: ``{bitola_mm: peso_kg}``."""
    resumo_geral = {}
    for e in estacas:
        for bit, p in calcular_quantitativos(e).items():
            resumo_geral[bit] = resumo_geral.get(bit, 0) + p
    return resumo_geral
