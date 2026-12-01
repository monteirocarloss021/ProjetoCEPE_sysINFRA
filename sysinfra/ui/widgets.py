"""Componentes visuais reutilizáveis: card, campo de texto, combobox, botão e indicadores."""

import tkinter as tk
from tkinter import ttk

from .tema import (
    COR_BORDER,
    COR_BORDER_FORTE,
    COR_BTN_PRIMARY,
    COR_BTN_PRIMARY_HOVER,
    COR_BTN_SECONDARY,
    COR_BTN_SECONDARY_HOVER,
    COR_BTN_SUCCESS,
    COR_BTN_SUCCESS_HOVER,
    COR_CARD,
    COR_DESTAQUE_KPI,
    COR_HEADER,
    COR_HEADER_TEXTO,
    COR_PRIMARIA,
    COR_PRIMARIA_SUAVE,
    COR_TEXT_DARK,
    COR_TEXT_LIGHT,
    COR_TEXTO,
    COR_TEXTO_SUTIL,
    fonte,
    px,
)


class ModernCard(tk.Frame):
    """Painel branco com borda sutil e cabeçalho opcional (número da etapa, título e subtítulo).

    Os widgets filhos devem ir em ``self.content_frame``.
    """

    def __init__(self, parent, title=None, subtitle=None, step=None, padding=20, **kwargs):
        super().__init__(
            parent,
            bg=COR_CARD,
            bd=0,
            highlightthickness=1,
            highlightbackground=COR_BORDER,
            highlightcolor=COR_BORDER,
            **kwargs
        )

        if title:
            head = tk.Frame(self, bg=COR_CARD)
            head.pack(fill="x", padx=px(20), pady=(px(16), px(14)))

            if step is not None:
                tk.Label(
                    head,
                    text=str(step),
                    font=fonte(10, "bold"),
                    fg=COR_PRIMARIA,
                    bg=COR_PRIMARIA_SUAVE,
                    width=3,
                    pady=px(3),
                ).pack(side="left", padx=(0, px(12)))

            textos = tk.Frame(head, bg=COR_CARD)
            textos.pack(side="left", fill="x", expand=True)

            tk.Label(
                textos,
                text=title,
                font=fonte(12, "bold"),
                fg=COR_TEXT_DARK,
                bg=COR_CARD,
                anchor="w",
            ).pack(fill="x")

            if subtitle:
                tk.Label(
                    textos,
                    text=subtitle,
                    font=fonte(9),
                    fg=COR_TEXT_LIGHT,
                    bg=COR_CARD,
                    anchor="w",
                ).pack(fill="x")

            self.head_frame = head
            tk.Frame(self, bg=COR_BORDER, height=1).pack(fill="x")

        self.content_frame = tk.Frame(self, bg=COR_CARD)
        self.content_frame.pack(fill="both", expand=True, padx=px(padding), pady=(px(14) if padding else 0, px(padding)))


class _CampoBase(tk.Frame):
    def __init__(self, parent, label_text):
        super().__init__(parent, bg=COR_CARD)
        tk.Label(
            self,
            text=label_text,
            font=fonte(9, "bold"),
            bg=COR_CARD,
            fg=COR_TEXT_LIGHT,
            anchor="w",
        ).pack(fill="x", pady=(0, px(5)))


class StyledEntry(_CampoBase):
    """Rótulo + campo de texto com contorno que acende ao receber o foco."""

    def __init__(self, parent, label_text, width=150, **kwargs):
        super().__init__(parent, label_text)

        self.entry = tk.Entry(
            self,
            font=fonte(10),
            bg=COR_CARD,
            fg=COR_TEXT_DARK,
            insertbackground=COR_TEXT_DARK,
            relief="flat",
            bd=px(7),
            highlightthickness=1,
            highlightbackground=COR_BORDER_FORTE,
            highlightcolor=COR_PRIMARIA,
            selectbackground=COR_PRIMARIA_SUAVE,
            selectforeground=COR_TEXT_DARK,
        )
        self.entry.pack(fill="x")

    def get(self):
        return self.entry.get()

    def delete(self, first, last):
        self.entry.delete(first, last)

    def insert(self, index, string):
        self.entry.insert(index, string)


class StyledCombobox(_CampoBase):
    """Rótulo + combobox ttk no estilo do tema."""

    def __init__(self, parent, label_text, values, width=18, **kwargs):
        super().__init__(parent, label_text)

        self.combo = ttk.Combobox(
            self,
            values=values,
            width=width,
            font=fonte(10),
            state="readonly"
        )
        self.combo.pack(fill="x")

    def get(self):
        return self.combo.get()

    def set(self, value):
        self.combo.set(value)

    def current(self, index):
        self.combo.current(index)

    def bind(self, event, handler):
        self.combo.bind(event, handler)


class ModernButton(tk.Label):
    """Botão plano com estado de hover; funciona igual no Windows, macOS e Linux.

    ``btn_type``: "primary" (azul), "success" (verde-petróleo) ou "secondary" (contornado).
    """

    _CORES = {
        # fundo, fundo hover, texto, borda
        "primary": (COR_BTN_PRIMARY, COR_BTN_PRIMARY_HOVER, "white", COR_BTN_PRIMARY),
        "success": (COR_BTN_SUCCESS, COR_BTN_SUCCESS_HOVER, "white", COR_BTN_SUCCESS),
        "secondary": (COR_BTN_SECONDARY, COR_BTN_SECONDARY_HOVER, COR_TEXT_DARK, COR_BORDER_FORTE),
    }

    def __init__(self, master, text, command, btn_type="primary", icon="", **kwargs):
        bg, hover, fg, borda = self._CORES.get(btn_type, self._CORES["primary"])
        display_text = f"{icon}  {text}" if icon else text

        super().__init__(
            master,
            text=display_text,
            bg=bg,
            fg=fg,
            font=fonte(10, "bold"),
            cursor="hand2",
            padx=px(22),
            pady=px(10),
            highlightthickness=1,
            highlightbackground=borda,
            highlightcolor=COR_PRIMARIA,
            takefocus=1,
            **kwargs
        )

        self.command = command
        self.bg_color = bg
        self.hover_color = hover

        self.bind("<Enter>", lambda e: self.config(bg=self.hover_color))
        self.bind("<Leave>", lambda e: self.config(bg=self.bg_color))
        self.bind("<ButtonRelease-1>", self._clicar)
        self.bind("<Return>", self._clicar)
        self.bind("<space>", self._clicar)

    def _clicar(self, event=None):
        if self.command:
            self.command()

    def invoke(self):
        self._clicar()


class KpiTile(tk.Frame):
    """Indicador numérico em destaque (rótulo, valor e legenda)."""

    def __init__(self, parent, rotulo, valor, legenda="", escuro=False, **kwargs):
        bg = COR_HEADER if escuro else COR_CARD
        super().__init__(
            parent,
            bg=bg,
            highlightthickness=0 if escuro else 1,
            highlightbackground=COR_BORDER,
            **kwargs
        )

        tk.Label(
            self,
            text=rotulo.upper(),
            font=fonte(8, "bold"),
            fg=COR_HEADER_TEXTO if escuro else COR_TEXT_LIGHT,
            bg=bg,
            anchor="w",
        ).pack(fill="x", padx=px(18), pady=(px(14), px(2)))

        self.lbl_valor = tk.Label(
            self,
            text=valor,
            font=fonte(22 if escuro else 18, "bold"),
            fg=COR_DESTAQUE_KPI if escuro else COR_TEXT_DARK,
            bg=bg,
            anchor="w",
        )
        self.lbl_valor.pack(fill="x", padx=px(18))

        tk.Label(
            self,
            text=legenda,
            font=fonte(8),
            fg=COR_HEADER_TEXTO if escuro else COR_TEXTO_SUTIL,
            bg=bg,
            anchor="w",
        ).pack(fill="x", padx=px(18), pady=(0, px(14)))


class TabelaPlanilha(tk.Frame):
    """Tabela no estilo de planilha técnica: filetes horizontais (topo, sob o
    cabeçalho e no fim), sem bordas verticais, números alinhados à direita e
    linha de total opcional em destaque.

    ``colunas``: lista de ``(titulo, alinhamento, peso)``, com alinhamento
    "w", "center" ou "e". ``on_selecionar(valores)`` é chamado ao clicar numa
    linha (as linhas ficam selecionáveis só se ele for informado).
    """

    _ANCORA_TEXTO = {"w": "left", "center": "center", "e": "right"}

    def __init__(self, parent, colunas, on_selecionar=None, texto_vazio="", **kwargs):
        super().__init__(parent, bg=COR_CARD, **kwargs)
        self._colunas = colunas
        self._on_selecionar = on_selecionar
        self._texto_vazio = texto_vazio
        self._linhas = []          # [(valores, [labels])]
        self._selecionada = None
        self._widgets_corpo = []   # tudo abaixo do cabeçalho (recriado a cada atualização)
        self._total = None

        for i, (_, _, peso) in enumerate(colunas):
            self.columnconfigure(i, weight=peso)

        self._filete(0, espessura=px(2))
        for i, (titulo, ancora, _) in enumerate(colunas):
            tk.Label(
                self,
                text=titulo,
                font=fonte(10, "bold"),
                fg=COR_TEXT_DARK,
                bg=COR_CARD,
                anchor=ancora,
                padx=px(12),
                pady=px(9),
            ).grid(row=1, column=i, sticky="ew")
        self._filete(2, espessura=1)
        self._redesenhar()

    # -- construção ---------------------------------------------------------

    def _filete(self, linha, espessura, cor=COR_TEXT_DARK, guardar=False):
        f = tk.Frame(self, bg=cor, height=espessura)
        f.grid(row=linha, column=0, columnspan=len(self._colunas), sticky="ew")
        if guardar:
            self._widgets_corpo.append(f)
        return f

    def _celula(self, linha, coluna, texto, negrito=False, cor=COR_TEXTO):
        _, ancora, _ = self._colunas[coluna]
        lbl = tk.Label(
            self,
            text=texto,
            font=fonte(10, "bold") if negrito else fonte(10),
            fg=cor,
            bg=COR_CARD,
            anchor=ancora,
            padx=px(12),
            pady=px(8),
        )
        lbl.grid(row=linha, column=coluna, sticky="ew")
        self._widgets_corpo.append(lbl)
        return lbl

    def _redesenhar(self):
        for w in self._widgets_corpo:
            w.destroy()
        self._widgets_corpo = []
        linha = 3

        if not self._linhas:
            vazio = tk.Label(
                self,
                text=self._texto_vazio,
                font=fonte(10),
                fg=COR_TEXTO_SUTIL,
                bg=COR_CARD,
                pady=px(18),
            )
            vazio.grid(row=linha, column=0, columnspan=len(self._colunas), sticky="ew")
            self._widgets_corpo.append(vazio)
            linha += 1

        novas = []
        for indice, (valores, _) in enumerate(self._linhas):
            labels = [self._celula(linha, c, v) for c, v in enumerate(valores)]
            if self._on_selecionar:
                for lbl in labels:
                    lbl.configure(cursor="hand2")
                    lbl.bind("<Enter>", lambda e, i=indice: self._pintar(i, hover=True))
                    lbl.bind("<Leave>", lambda e, i=indice: self._pintar(i))
                    lbl.bind("<Button-1>", lambda e, i=indice: self.selecionar(i))
            novas.append((valores, labels))
            linha += 1
        self._linhas = novas

        if self._total is not None:
            self._filete(linha, espessura=1, cor=COR_BORDER_FORTE, guardar=True)
            linha += 1
            for c, v in enumerate(self._total):
                self._celula(linha, c, v, negrito=True, cor=COR_TEXT_DARK)
            linha += 1

        self._filete(linha, espessura=px(2), guardar=True)

        if self._selecionada is not None and self._selecionada < len(self._linhas):
            self._pintar(self._selecionada)
        else:
            self._selecionada = None

    def _pintar(self, indice, hover=False):
        if indice >= len(self._linhas):
            return
        if indice == self._selecionada:
            cor = COR_PRIMARIA_SUAVE
        elif hover:
            cor = COR_BTN_SECONDARY_HOVER
        else:
            cor = COR_CARD
        for lbl in self._linhas[indice][1]:
            lbl.configure(bg=cor)

    # -- API ------------------------------------------------------------------

    def adicionar(self, valores):
        self._linhas.append((tuple(str(v) for v in valores), []))
        self._redesenhar()

    def definir_total(self, valores):
        """Mostra (ou remove, com ``None``) a linha de total."""
        self._total = None if valores is None else tuple(str(v) for v in valores)
        self._redesenhar()

    def limpar(self):
        self._linhas = []
        self._selecionada = None
        self._total = None
        self._redesenhar()

    def linhas(self):
        return [valores for valores, _ in self._linhas]

    def total(self):
        return self._total

    def selecionar(self, indice):
        anterior, self._selecionada = self._selecionada, indice
        if anterior is not None:
            self._pintar(anterior)
        self._pintar(indice)
        if self._on_selecionar:
            self._on_selecionar(self._linhas[indice][0])
