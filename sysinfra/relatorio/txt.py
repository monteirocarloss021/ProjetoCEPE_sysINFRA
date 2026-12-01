"""Exportação do relatório técnico (memorial de cálculo) em formato .TXT."""

import datetime
import os

from ..calculo import (
    calcular_quantitativos,
    comprimento_barra_longitudinal,
    detalhar_n2_anelar,
    detalhar_n2_helicoidal,
    resumo_por_bitola,
)
from ..dados.aco import FATOR_PERDA, TABELA_ACO
from ..dados.recomendacoes import TABELA_HELICE_COMPLETA

# =============================================================================
# UTILITÁRIOS DE FORMATAÇÃO
# =============================================================================

LARGURA_TOTAL_CAIXA = 100
LARGURA_INTERNA_CAIXA = 98

def linha_caixa(conteudo: str = "") -> str:
    texto = (conteudo or "")[:LARGURA_INTERNA_CAIXA]
    espacos = LARGURA_INTERNA_CAIXA - len(texto)
    return f"│{texto}{' ' * espacos}│\n"

def linha_caixa_centrada(conteudo: str = "") -> str:
    texto = (conteudo or "")[:LARGURA_INTERNA_CAIXA]
    return f"│{texto.center(LARGURA_INTERNA_CAIXA)}│\n"

def linha_vazia_caixa() -> str:
    return linha_caixa("")


def nome_sugerido_relatorio(agora=None):
    """Nome de arquivo padrão, com data e hora: Relatorio_Tecnico_SysInfra_AAAAMMDD_HHMMSS.txt."""
    agora = agora or datetime.datetime.now()
    return f"Relatorio_Tecnico_SysInfra_{agora.strftime('%Y%m%d_%H%M%S')}.txt"


def gerar_relatorio_txt(estacas, nome_arquivo):
    """Grava o relatório técnico completo das ``estacas`` em ``nome_arquivo``.

    Retorna ``(total_estacas, total_peso_kg)`` para exibição ao usuário.
    """
    with open(nome_arquivo, "w", encoding="utf-8") as f:
        f.write("═" * LARGURA_TOTAL_CAIXA + "\n")
        f.write("╔" + "═" * LARGURA_INTERNA_CAIXA + "╗\n")
        f.write("║" + " " * LARGURA_INTERNA_CAIXA + "║\n")
        f.write("║" + "RELATÓRIO TÉCNICO DE FUNDAÇÕES PROFUNDAS".center(LARGURA_INTERNA_CAIXA) + "║\n")
        f.write("║" + "Sistema SysInfra - Dimensionamento e Quantificação".center(LARGURA_INTERNA_CAIXA) + "║\n")
        f.write("║" + " " * LARGURA_INTERNA_CAIXA + "║\n")
        f.write("╚" + "═" * LARGURA_INTERNA_CAIXA + "╝\n")
        f.write("═" * LARGURA_TOTAL_CAIXA + "\n\n")

        f.write("┌" + "─" * LARGURA_INTERNA_CAIXA + "┐\n")
        f.write(linha_caixa(" DADOS DO PROJETO"))
        f.write("├" + "─" * LARGURA_INTERNA_CAIXA + "┤\n")
        f.write(linha_caixa(" Instituição: Instituto Tecnológico de Aeronáutica (ITA)"))
        f.write(linha_caixa(" Departamento: DT-INF - Departamento de Infraestrutura"))
        f.write(linha_caixa(" Responsável: Carlos Monteiro"))
        f.write(linha_caixa(f" Data/Hora: {datetime.datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}"))
        f.write(linha_caixa(f" Arquivo: {os.path.basename(nome_arquivo)}"))
        f.write("└" + "─" * LARGURA_INTERNA_CAIXA + "┘\n\n")

        total_estacas = len(estacas)
        total_quantidade = sum(e.qtd for e in estacas)
        total_peso = sum(sum(calcular_quantitativos(e).values()) for e in estacas)

        f.write("┌" + "─" * LARGURA_INTERNA_CAIXA + "┐\n")
        f.write(linha_caixa(" RESUMO EXECUTIVO"))
        f.write("├" + "─" * LARGURA_INTERNA_CAIXA + "┤\n")
        f.write(linha_caixa(f" Total de Tipos de Estacas: {total_estacas}"))
        f.write(linha_caixa(f" Quantidade Total de Estacas: {total_quantidade}"))
        f.write(linha_caixa(f" Peso Total de Aço: {total_peso:.2f} kg"))
        f.write("└" + "─" * LARGURA_INTERNA_CAIXA + "┘\n\n")

        f.write("┌" + "─" * LARGURA_INTERNA_CAIXA + "┐\n")
        f.write(linha_caixa(" QUANTITATIVO DE AÇO POR BITOLA"))
        col1_w, col2_w, col3_w = 30, 30, 36
        f.write("├" + "─" * col1_w + "┬" + "─" * col2_w + "┬" + "─" * col3_w + "┤\n")
        cab1 = "Bitola (mm)"
        cab2 = "Peso Total (kg)"
        cab3 = "Peso Linear (kg/m)"
        linha_cab = (
            f"│{cab1.center(col1_w)}"
            f"│{cab2.center(col2_w)}"
            f"│{cab3.center(col3_w)}│\n"
        )
        f.write(linha_cab)
        f.write("├" + "─" * col1_w + "┼" + "─" * col2_w + "┼" + "─" * col3_w + "┤\n")

        resumo_geral = resumo_por_bitola(estacas)

        for bit in sorted(resumo_geral.keys()):
            peso_linear = TABELA_ACO.get(bit, 0)
            col1 = f"Ø {bit:5.1f}".ljust(col1_w)
            col2 = f"{resumo_geral[bit]:.2f} kg".rjust(col2_w)
            col3 = f"{peso_linear:.3f} kg/m".rjust(col3_w)
            f.write(f"│{col1}│{col2}│{col3}│\n")

        f.write("└" + "─" * col1_w + "┴" + "─" * col2_w + "┴" + "─" * col3_w + "┘\n\n")

        f.write("=" * LARGURA_TOTAL_CAIXA + "\n")
        f.write("DETALHAMENTO TÉCNICO COMPLETO POR ESTACA\n")
        f.write("=" * LARGURA_TOTAL_CAIXA + "\n\n")

        for idx, e in enumerate(estacas, 1):
            f.write("┌" + "─" * LARGURA_INTERNA_CAIXA + "┐\n")
            f.write(linha_caixa(f" ESTACA {idx}: {e.nome}"))
            f.write("├" + "─" * LARGURA_INTERNA_CAIXA + "┤\n")

            f.write(linha_caixa(" DADOS GEOMÉTRICOS:"))
            f.write(linha_vazia_caixa())
            f.write(linha_caixa(f"   • Tipo de Fundação: {e.tipo}"))
            f.write(linha_caixa(f"   • Quantidade: {e.qtd} unidade(s)"))
            f.write(linha_caixa(f"   • Diâmetro do Fuste: {e.d_fuste_cm:.1f} cm ({e.d_fuste:.3f} m)"))
            f.write(linha_caixa(f"   • Comprimento do Fuste: {e.l_fuste:.2f} m"))
            f.write(linha_caixa(f"   • Comprimento Armado: {e.l_arm:.2f} m"))
            f.write(linha_caixa(f"   • Arranque: {e.arranque:.2f} m"))
            f.write(linha_caixa(f"   • Cobrimento: {e.cobrimento_cm:.1f} cm ({e.cobrimento:.3f} m)"))
            f.write(linha_caixa(f"   • Diâmetro da Armadura: {e.d_arm:.3f} m"))
            f.write(linha_vazia_caixa())

            f.write(linha_caixa(" ARMADURA LONGITUDINAL (N1):"))
            f.write(linha_vazia_caixa())
            if e.longitudinal:
                for long in e.longitudinal:
                    f.write(linha_caixa(f"   • Quantidade de Barras: {long['n']}"))
                    f.write(linha_caixa(f"   • Diâmetro: Ø {long['phi']:.1f} mm"))
                    comprimento_unit = comprimento_barra_longitudinal(e)
                    comprimento_total = long['n'] * comprimento_unit * e.qtd
                    f.write(linha_caixa(f"   • Comprimento por Barra: {e.l_arm:.2f} m (armado) + {e.arranque:.2f} m (arranque) = {comprimento_unit:.2f} m"))
                    f.write(linha_caixa(f"   • Comprimento Total: {comprimento_total:.2f} m"))
                    peso_linear = TABELA_ACO.get(long['phi'], 0)
                    peso_total_long = comprimento_total * peso_linear * FATOR_PERDA
                    f.write(linha_caixa(f"   • Peso Linear: {peso_linear:.3f} kg/m"))
                    f.write(linha_caixa(f"   • Peso Total (c/ 10% perda): {peso_total_long:.2f} kg"))
            else:
                f.write(linha_caixa("   • Não especificada"))
            f.write(linha_vazia_caixa())

            f.write(linha_caixa(" ARMADURA TRANSVERSAL (N2):"))
            f.write(linha_vazia_caixa())
            if e.transversal:
                f.write(linha_caixa(f"   • Tipo: {e.transversal['tipo']}"))
                f.write(linha_caixa(f"   • Diâmetro: Ø {e.transversal['phi']:.1f} mm"))
                f.write(linha_caixa(f"   • Espaçamento: {e.transversal['s_cm']:.1f} cm ({e.transversal['s']:.3f} m)"))

                if e.transversal['tipo'] == 'Anelar':
                    n2 = detalhar_n2_anelar(e)
                    perimetro = n2['perimetro']
                    n_estribos = n2['n_estribos']
                    compr_total_unit = n2['compr_unit']
                    f.write(linha_caixa(f"   • Perímetro (c/ gancho): {perimetro:.3f} m"))
                    f.write(linha_caixa(f"   • Número de Estribos: {n_estribos}"))
                else:
                    n2 = detalhar_n2_helicoidal(e)
                    perimetro_medio = n2['perimetro_medio']
                    l_passo = n2['l_passo']
                    num_passos = n2['num_passos']
                    compr_total_unit = n2['compr_unit']
                    f.write(linha_caixa(f"   • Perímetro Médio: {perimetro_medio:.3f} m"))
                    f.write(linha_caixa(f"   • Comprimento por Passo: {l_passo:.3f} m"))
                    f.write(linha_caixa(f"   • Número de Passos: {num_passos:.1f}"))

                compr_total = compr_total_unit * e.qtd
                f.write(linha_caixa(f"   • Comprimento Unitário: {compr_total_unit:.2f} m"))
                f.write(linha_caixa(f"   • Comprimento Total: {compr_total:.2f} m"))
                peso_linear_tr = TABELA_ACO.get(e.transversal['phi'], 0)
                peso_total_tr = compr_total * peso_linear_tr * FATOR_PERDA
                f.write(linha_caixa(f"   • Peso Linear: {peso_linear_tr:.3f} kg/m"))
                f.write(linha_caixa(f"   • Peso Total (c/ 10% perda): {peso_total_tr:.2f} kg"))
            else:
                f.write(linha_caixa("   • Não especificada"))
            f.write(linha_vazia_caixa())

            res_estaca = calcular_quantitativos(e)
            peso_total_estaca = sum(res_estaca.values())

            f.write(linha_caixa(" RESUMO DE AÇO:"))
            f.write(linha_vazia_caixa())
            for bit, peso in sorted(res_estaca.items()):
                f.write(linha_caixa(f"   • Ø {bit:.1f} mm: {peso:.2f} kg"))
            f.write(linha_caixa("   " + "─" * 94))
            f.write(linha_caixa(f"   TOTAL POR ESTACA: {peso_total_estaca:.2f} kg"))
            f.write(linha_caixa(f"   TOTAL GERAL ({e.qtd} unidades): {peso_total_estaca:.2f} kg"))
            f.write(linha_vazia_caixa())

            if e.tipo == "Hélice Contínua":
                d = int(e.d_fuste_cm)
                rec = TABELA_HELICE_COMPLETA.get(d)
                if rec:
                    f.write(linha_caixa(" RECOMENDAÇÕES TÉCNICAS (NBR 6122:2019 / NBR 6118:2014):"))
                    f.write(linha_vazia_caixa())
                    f.write(linha_caixa(f"   • N1 Recomendado: {rec['n1']} barras de Ø {rec['phi1']:.1f} mm"))
                    f.write(linha_caixa(f"   • N2 Recomendado: Espiral Ø {rec['n2_phi']:.1f} mm"))
                    f.write(linha_caixa(f"   • N2 Comprimento: {rec['compr_n2']}"))
                    f.write(linha_caixa(f"   • N2 Transpasse: {rec['transpasse_n2']}"))
                    f.write(linha_caixa(f"   • N3 Recomendado: Anel Ø {rec['n3_phi']:.1f} mm"))
                    f.write(linha_caixa(f"   • N3 Comprimento: {rec['compr_n3']}"))
                    f.write(linha_caixa(f"   • N3 Transpasse: {rec['transpasse_n3']}"))
                    f.write(linha_vazia_caixa())

            f.write("└" + "─" * LARGURA_INTERNA_CAIXA + "┘\n\n")

        f.write("=" * LARGURA_TOTAL_CAIXA + "\n")
        f.write("OBSERVAÇÕES TÉCNICAS E NORMATIVAS\n")
        f.write("=" * LARGURA_TOTAL_CAIXA + "\n\n")

        observacoes = [
            "1. NORMAS APLICÁVEIS:",
            "   • ABNT NBR 6122:2019 - Projeto e execução de fundações",
            "   • ABNT NBR 6118:2014 - Projeto de estruturas de concreto armado",
            "   • ABNT NBR 7480:2007 - Aço destinado a armaduras para estruturas de concreto",
            "",
            "2. CONSIDERAÇÕES DE PROJETO:",
            "   • Todos os comprimentos de armadura incluem 10% de perda para transpasses e cortes",
            "   • Cobrimento mínimo deve atender NBR 6118 conforme classe de agressividade",
            "   • Para estacas hélice contínua, verificar necessidade de anel enrijecedor (N3)",
            "   • Transpasses devem respeitar comprimento mínimo de ancoragem",
            "",
            "3. CONTROLE DE QUALIDADE:",
            "   • Verificar certificado de qualidade do aço (CA-50 ou CA-60)",
            "   • Conferir bitolas e comprimentos antes da concretagem",
            "   • Garantir espaçadores para manutenção do cobrimento",
            "   • Realizar ensaios de integridade conforme NBR 6122",
            "",
            "4. EXECUÇÃO:",
            "   • Montagem das armaduras conforme projeto estrutural",
            "   • Verificar alinhamento e verticalidade",
            "   • Atenção especial à fixação dos anéis enrijecedores",
            "   • Cuidados no manuseio para evitar deformações",
            "",
            "5. OBSERVAÇÕES IMPORTANTES:",
            "   • Este relatório foi gerado automaticamente pelo sistema SysInfra",
            "   • Todos os cálculos devem ser verificados por engenheiro responsável",
            "   • Dimensionamento deve considerar características específicas do solo",
            "   • Consultar memorial de cálculo estrutural para maiores detalhes",
        ]

        for obs in observacoes:
            f.write(obs + "\n")

        f.write("\n" + "═" * LARGURA_TOTAL_CAIXA + "\n")
        f.write("╔" + "═" * LARGURA_INTERNA_CAIXA + "╗\n")
        f.write("║" + " " * LARGURA_INTERNA_CAIXA + "║\n")
        f.write("║" + "INSTITUTO TECNOLÓGICO DE AERONÁUTICA".center(LARGURA_INTERNA_CAIXA) + "║\n")
        f.write("║" + "Departamento de Infraestrutura (DT-INF)".center(LARGURA_INTERNA_CAIXA) + "║\n")
        f.write("║" + "SysInfra - Sistema de Dimensionamento de Fundações Profundas".center(LARGURA_INTERNA_CAIXA) + "║\n")
        f.write("║" + "Desenvolvido por: Carlos Monteiro | ITA-CEPE 2026".center(LARGURA_INTERNA_CAIXA) + "║\n")
        f.write("║" + " " * LARGURA_INTERNA_CAIXA + "║\n")
        f.write("╚" + "═" * LARGURA_INTERNA_CAIXA + "╝\n")
        f.write("═" * LARGURA_TOTAL_CAIXA + "\n")
        f.write("\n")
        f.write(f"Relatório gerado em: {datetime.datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}\n")
        f.write(f"Caminho completo: {os.path.abspath(nome_arquivo)}\n")
        f.write("\n")
        f.write("FIM DO RELATÓRIO\n")

    return total_estacas, total_peso
