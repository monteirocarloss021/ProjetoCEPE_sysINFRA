"""Formulário de entrada: parâmetros geométricos e detalhamento da armadura (N1 a N5).

Também aplica automaticamente as tabelas de recomendação ao escolher o tipo
e o diâmetro da estaca.
"""

import tkinter as tk

from ..dados.aco import BITOLAS_DISPONIVEIS
from ..dados.recomendacoes import (
    DIAMETROS_ESCAVADA,
    DIAMETROS_HELICE,
    DIAMETROS_RAIZ,
    TABELA_ESCAVADA_COMPLETA,
    TABELA_HELICE_COMPLETA,
    TABELA_N4_HELICE,
    TABELA_N5_HELICE,
    TABELA_RAIZ_COMPLETA,
)
from ..modelos import Estaca
from .tema import COR_CARD, COR_FUNDO, px
from .widgets import ModernCard, StyledCombobox, StyledEntry


class ValidacaoError(Exception):
    """Dado de entrada inconsistente; a mensagem é exibida ao usuário como aviso."""


class FormularioEstaca(tk.Frame):
    """Cards "Parâmetros Geométricos" e "Detalhamento da Armadura"."""

    def __init__(self, parent):
        super().__init__(parent, bg=COR_FUNDO)
        self._criar_card_geometria()
        self._criar_card_armadura()

        # Dois cards lado a lado; o de armadura, com mais campos, ganha mais largura
        self.columnconfigure(0, weight=4, uniform="cards")
        self.columnconfigure(1, weight=5, uniform="cards")
        self.rowconfigure(0, weight=1)

        self.combo_tipo.bind("<<ComboboxSelected>>", self.aplicar_recomendacao)
        self.entry_diam.combo.bind("<KeyRelease>", self.aplicar_recomendacao)
        self.entry_diam.combo.bind("<<ComboboxSelected>>", self.aplicar_recomendacao)

    # ------------------------------------------------------------------
    # Construção dos cards
    # ------------------------------------------------------------------

    def _criar_card_geometria(self):
        card_geo = ModernCard(
            self,
            title="Parâmetros geométricos",
            subtitle="Identificação, tipo e dimensões da estaca",
            step=1,
        )
        card_geo.grid(row=0, column=0, sticky="nsew", padx=(0, px(8)))

        grid_geo = tk.Frame(card_geo.content_frame, bg=COR_CARD)
        grid_geo.pack(fill="both", expand=True)

        self.entry_nome = StyledEntry(grid_geo, "Identificação (Ex: P1)")
        self.entry_nome.grid(row=0, column=0, sticky="ew", padx=px(6), pady=px(6))

        self.entry_qtd = StyledEntry(grid_geo, "Quantidade")
        self.entry_qtd.grid(row=0, column=1, sticky="ew", padx=px(6), pady=px(6))

        self.combo_tipo = StyledCombobox(grid_geo, "Tipo de Estaca", ["Hélice Contínua", "Raiz", "Escavada"], width=18)
        self.combo_tipo.grid(row=0, column=2, sticky="ew", padx=px(6), pady=px(6))
        self.combo_tipo.current(0)


        self.entry_diam = StyledCombobox(grid_geo, "Diâmetro (cm)", values=[str(d) for d in DIAMETROS_HELICE], width=15)
        self.entry_diam.grid(row=1, column=0, sticky="ew", padx=px(6), pady=px(6))
        self.entry_diam.combo['state'] = 'normal'

        self.entry_lfuste = StyledEntry(grid_geo, "Comp. Fuste (m)")
        self.entry_lfuste.grid(row=1, column=1, sticky="ew", padx=px(6), pady=px(6))

        self.entry_larm = StyledEntry(grid_geo, "Comp. Armado (m)")
        self.entry_larm.grid(row=1, column=2, sticky="ew", padx=px(6), pady=px(6))

        self.entry_cob = StyledEntry(grid_geo, "Cobrimento (cm)")
        self.entry_cob.grid(row=1, column=3, sticky="ew", padx=px(6), pady=px(6))
        self.entry_cob.entry.insert(0, "3")

        self.entry_arranque = StyledEntry(grid_geo, "Arranque (m)")
        self.entry_arranque.grid(row=2, column=0, sticky="ew", padx=px(6), pady=px(6))
        self.entry_arranque.entry.insert(0, "0")

        for i in range(4):
            grid_geo.columnconfigure(i, weight=1, uniform="geo")

    def _criar_card_armadura(self):
        card_arm = ModernCard(
            self,
            title="Detalhamento da armadura",
            subtitle="Níveis N1 a N5, sugeridos pelas tabelas de recomendação",
            step=2,
        )
        card_arm.grid(row=0, column=1, sticky="nsew", padx=(px(8), 0))

        grid_arm = tk.Frame(card_arm.content_frame, bg=COR_CARD)
        grid_arm.pack(fill="both", expand=True)

        self.entry_n_barras = StyledEntry(grid_arm, "N1 - Barras Longitudinais (qtd)")
        self.entry_n_barras.grid(row=0, column=0, sticky="ew", padx=px(6), pady=px(6))

        self.combo_bitola_long = StyledCombobox(grid_arm, "N1 - Bitola (mm)", BITOLAS_DISPONIVEIS, width=15)
        self.combo_bitola_long.grid(row=0, column=1, sticky="ew", padx=px(6), pady=px(6))

        self.combo_tipo_trans = StyledCombobox(grid_arm, "N2 - Tipo Transversal", ["Helicoidal", "Anelar"], width=18)
        self.combo_tipo_trans.grid(row=1, column=0, sticky="ew", padx=px(6), pady=px(6))

        self.combo_bitola_trans = StyledCombobox(grid_arm, "N2 - Bitola (mm)", BITOLAS_DISPONIVEIS, width=15)
        self.combo_bitola_trans.grid(row=1, column=1, sticky="ew", padx=px(6), pady=px(6))

        self.entry_passo = StyledEntry(grid_arm, "N2 - Espaçamento (cm)")
        self.entry_passo.grid(row=1, column=2, sticky="ew", padx=px(6), pady=px(6))

        self.combo_bitola_n3 = StyledCombobox(
            grid_arm,
            "N3 - Enrijecedor (bitola mm)",
            BITOLAS_DISPONIVEIS,
            width=15
        )
        self.combo_bitola_n3.grid(row=2, column=0, sticky="ew", padx=px(6), pady=px(6))

        self.entry_espac_n3 = StyledEntry(grid_arm, "N3 - Espaçamento (m)")
        self.entry_espac_n3.grid(row=2, column=1, sticky="ew", padx=px(6), pady=px(6))

        self.entry_n4_espac = StyledEntry(grid_arm, "N4 - Espaçamento (m)")
        self.entry_n4_espac.grid(row=3, column=0, sticky="ew", padx=px(6), pady=px(6))

        self.entry_n4_qtd = StyledEntry(grid_arm, "N4 - Quantidade")
        self.entry_n4_qtd.grid(row=3, column=1, sticky="ew", padx=px(6), pady=px(6))

        self.entry_n4_compr = StyledEntry(grid_arm, "N4 - Comprimento (m)")
        self.entry_n4_compr.grid(row=3, column=2, sticky="ew", padx=px(6), pady=px(6))

        self.combo_bitola_n4 = StyledCombobox(grid_arm, "N4 - Bitola (mm)", BITOLAS_DISPONIVEIS, width=15)
        self.combo_bitola_n4.grid(row=3, column=3, sticky="ew", padx=px(6), pady=px(6))

        self.entry_n5_qtd = StyledEntry(grid_arm, 'N5 - Qtd ("x" Cabeça)')
        self.entry_n5_qtd.grid(row=4, column=0, sticky="ew", padx=px(6), pady=px(6))

        self.entry_n5_compr = StyledEntry(grid_arm, "N5 - Comprimento (m)")
        self.entry_n5_compr.grid(row=4, column=1, sticky="ew", padx=px(6), pady=px(6))

        self.combo_bitola_n5 = StyledCombobox(grid_arm, "N5 - Bitola (mm)", BITOLAS_DISPONIVEIS, width=15)
        self.combo_bitola_n5.grid(row=4, column=2, sticky="ew", padx=px(6), pady=px(6))

        for i in range(4):
            grid_arm.columnconfigure(i, weight=1, uniform="arm")

    # ------------------------------------------------------------------
    # Recomendações automáticas
    # ------------------------------------------------------------------

    def aplicar_recomendacao(self, *args):
        """Preenche N1 a N5 conforme a tabela do tipo e diâmetro escolhidos."""
        tipo = self.combo_tipo.get()

        if tipo == "Hélice Contínua":
            self.entry_diam.combo['values'] = [str(d) for d in DIAMETROS_HELICE]
            self.entry_diam.combo['state'] = 'normal'

            try:
                diam_str = self.entry_diam.get().strip()
                if not diam_str:
                    return

                diam = int(float(diam_str))
                rec = TABELA_HELICE_COMPLETA.get(diam)

                if rec:
                    self.entry_n_barras.delete(0, 'end')
                    self.entry_n_barras.insert(0, str(rec['n1']))

                    self.combo_bitola_long.set(str(rec['phi1']))
                    self.combo_tipo_trans.set("Helicoidal")
                    self.combo_bitola_trans.set(str(rec['n2_phi']))

                    if not self.entry_passo.get().strip():
                        self.entry_passo.delete(0, 'end')
                        self.entry_passo.insert(0, "20")

                rec_n4 = TABELA_N4_HELICE.get(diam)
                if rec_n4:
                    self.entry_n4_espac.delete(0, 'end')
                    self.entry_n4_espac.insert(0, str(rec_n4['espacamento_m']))
                    self.entry_n4_qtd.delete(0, 'end')
                    self.entry_n4_qtd.insert(0, str(rec_n4['quantidade']))
                    self.entry_n4_compr.delete(0, 'end')
                    self.entry_n4_compr.insert(0, str(rec_n4['comprimento_m']))
                    self.combo_bitola_n4.set(str(rec_n4['phi']))

                rec_n5 = TABELA_N5_HELICE.get(diam)
                if rec_n5:
                    self.entry_n5_qtd.delete(0, 'end')
                    self.entry_n5_qtd.insert(0, str(rec_n5['quantidade']))
                    self.entry_n5_compr.delete(0, 'end')
                    self.entry_n5_compr.insert(0, str(rec_n5['comprimento_m']))
                    self.combo_bitola_n5.set(str(rec_n5['phi']))

            except ValueError:
                pass

        elif tipo == "Raiz":
            self.entry_diam.combo['values'] = [str(d) for d in DIAMETROS_RAIZ]
            self.entry_diam.combo['state'] = 'normal'

            try:
                diam_str = self.entry_diam.get().strip()
                if not diam_str:
                    return

                diam = int(float(diam_str))
                rec = TABELA_RAIZ_COMPLETA.get(diam)

                if rec:
                    primeira_opcao = rec['opcoes_n1'][0]

                    self.entry_n_barras.delete(0, 'end')
                    self.entry_n_barras.insert(0, str(primeira_opcao['n']))

                    self.combo_bitola_long.set(str(primeira_opcao['phi']))
                    self.combo_tipo_trans.set("Anelar")
                    self.combo_bitola_trans.set(str(rec['n2_phi']))

                    self.entry_passo.delete(0, 'end')
                    self.entry_passo.insert(0, str(rec['espacamento_n2']))

                for w in [self.entry_n4_espac, self.entry_n4_qtd, self.entry_n4_compr,
                          self.entry_n5_qtd, self.entry_n5_compr]:
                    w.delete(0, 'end')
                self.combo_bitola_n4.set("")
                self.combo_bitola_n5.set("")

            except ValueError:
                pass

        elif tipo == "Escavada":
            self.entry_diam.combo['values'] = [str(d) for d in DIAMETROS_ESCAVADA]
            self.entry_diam.combo['state'] = 'normal'

            try:
                diam_str = self.entry_diam.get().strip()
                if not diam_str:
                    return

                diam = int(float(diam_str))
                rec = TABELA_ESCAVADA_COMPLETA.get(diam)

                if rec:
                    self.entry_n_barras.delete(0, 'end')
                    self.entry_n_barras.insert(0, str(rec['n1']))
                    self.combo_bitola_long.set(str(rec['phi1']))

                    self.combo_tipo_trans.set("Helicoidal")
                    self.combo_bitola_trans.set(str(rec['n2_phi']))
                    self.entry_passo.delete(0, 'end')
                    self.entry_passo.insert(0, str(rec['espacamento_n2']))

                    if rec['n3_phi'] is not None:
                        self.combo_bitola_n3.set(str(rec['n3_phi']))
                        self.entry_espac_n3.delete(0, 'end')
                        self.entry_espac_n3.insert(0, str(rec['n3_espac_m']))
                    else:
                        self.combo_bitola_n3.set("")
                        self.entry_espac_n3.delete(0, 'end')

                for w in [self.entry_n4_espac, self.entry_n4_qtd, self.entry_n4_compr,
                          self.entry_n5_qtd, self.entry_n5_compr]:
                    w.delete(0, 'end')
                self.combo_bitola_n4.set("")
                self.combo_bitola_n5.set("")

            except ValueError:
                pass

        else:
            self.entry_diam.combo['state'] = 'normal'
            self.entry_diam.combo['values'] = []

    # ------------------------------------------------------------------
    # Leitura dos dados
    # ------------------------------------------------------------------

    def criar_estaca(self):
        """Valida os campos e monta a :class:`Estaca`.

        Lança :class:`ValidacaoError` para inconsistências de projeto e
        ``ValueError`` quando um campo numérico é inválido.
        """
        if not self.entry_nome.get().strip():
            raise ValidacaoError("Por favor, informe a identificação da estaca!")

        if float(self.entry_larm.get()) > float(self.entry_lfuste.get()):
            raise ValidacaoError("Comprimento armado não pode ser maior que o fuste!")

        e = Estaca(
            self.entry_nome.get(),
            self.combo_tipo.get(),
            self.entry_qtd.get() or "1",
            self.entry_diam.get(),
            self.entry_lfuste.get(),
            self.entry_larm.get(),
            self.entry_cob.get(),
            self.entry_arranque.get() or "0"
        )
        e.add_longitudinal(self.entry_n_barras.get(), self.combo_bitola_long.get())
        e.set_transversal(self.combo_tipo_trans.get(), self.combo_bitola_trans.get(), self.entry_passo.get())
        e.set_enrijecedor(self.combo_bitola_n3.get(), self.entry_espac_n3.get())
        e.set_n4(self.entry_n4_espac.get(), self.entry_n4_qtd.get(),
                 self.entry_n4_compr.get(), self.combo_bitola_n4.get())
        e.set_n5(self.entry_n5_qtd.get(), self.entry_n5_compr.get(), self.combo_bitola_n5.get())
        return e

    def limpar_identificacao(self):
        self.entry_nome.delete(0, 'end')
