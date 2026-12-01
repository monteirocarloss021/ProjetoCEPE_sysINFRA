"""Identidade visual da interface: paleta, tipografia e estilos ttk.

Tudo o que define a aparência do SysInfra fica aqui, para que os demais
módulos da interface só precisem usar as constantes e as funções
``fonte()`` / ``fonte_mono()``.
"""

import sys
import tkinter as tk
import tkinter.font as tkfont
from tkinter import ttk

# ----------------------------------------------------------------------
# Paleta
# ----------------------------------------------------------------------

# Superfícies
COR_FUNDO = "#F3F5F9"          # fundo da aplicação
COR_CARD = "#FFFFFF"           # cards e painéis
COR_SUPERFICIE_2 = "#F8FAFC"   # áreas internas (cabeçalho de tabela, canvas)
COR_BORDER = "#E2E8F0"         # bordas suaves
COR_BORDER_FORTE = "#CBD5E1"   # bordas de campos
COR_CARD_SHADOW = "#E8ECF2"

# Marca / navegação
COR_HEADER = "#0B1F3A"         # azul-marinho institucional
COR_HEADER_2 = "#132D52"       # variação para detalhes no cabeçalho
COR_HEADER_TEXTO = "#C7D3E3"
COR_HEADER_TEXTO_2 = "#8DA2BF"
COR_HEADER_LIGHT = "#1E40AF"   # títulos de tabelas normativas

# Ação
COR_PRIMARIA = "#2563EB"
COR_PRIMARIA_HOVER = "#1D4ED8"
COR_PRIMARIA_SUAVE = "#E8EFFE"
COR_SUCESSO = "#0F766E"
COR_SUCESSO_HOVER = "#115E59"
COR_SUCESSO_SUAVE = "#E6F4F2"

COR_BTN_PRIMARY = COR_PRIMARIA
COR_BTN_PRIMARY_HOVER = COR_PRIMARIA_HOVER
COR_BTN_SUCCESS = COR_SUCESSO
COR_BTN_SUCCESS_HOVER = COR_SUCESSO_HOVER
COR_BTN_SECONDARY = COR_CARD
COR_BTN_SECONDARY_HOVER = "#F1F5F9"

# Texto
COR_TEXT_DARK = "#0F172A"      # títulos e valores
COR_TEXTO = "#334155"          # texto corrente
COR_TEXT_LIGHT = "#64748B"     # rótulos e legendas
COR_TEXTO_SUTIL = "#94A3B8"

# Destaques
COR_ACCENT = "#D97706"         # cotas e chamadas no desenho técnico
COR_DESTAQUE_KPI = "#FBBF24"
COR_AVISO_FUNDO = "#FFFBEB"
COR_AVISO_BORDA = "#FDE68A"
COR_AVISO_TEXTO = "#92400E"
COR_INFO_FUNDO = "#ECFDF5"
COR_INFO_BORDA = "#A7F3D0"
COR_INFO_TEXTO = "#065F46"

# Desenho técnico
COR_ACO = "#1E293B"
COR_ACO_SOMBRA = "#475569"
COR_ESTRIBO = "#DC2626"
COR_CONCRETO = "#EEF2F6"
COR_CONCRETO_SOMBRA = "#D5DCE5"
COR_CONCRETO_PONTA = "#E2E8F0"

# ----------------------------------------------------------------------
# Nitidez em telas com escala (DPI)
# ----------------------------------------------------------------------

# Fator entre o DPI real da tela e o padrão de 96 DPI (1.0 = 100%, 1.5 = 150%...).
_fator_escala = 1.0


def ativar_dpi_windows():
    """Declara o programa como "DPI aware" no Windows.

    Sem isso, com a escala do Windows em 125% ou 150%, o sistema desenha a
    janela em 100% e a amplia como bitmap, deixando textos e imagens borrados.
    Deve ser chamada ANTES de criar o ``tk.Tk()``. Em outros sistemas não faz nada.
    """
    if sys.platform != "win32":
        return
    try:
        import ctypes
    except ImportError:
        return
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)  # Windows 8.1+: DPI do monitor principal
        return
    except (AttributeError, OSError):
        pass
    try:
        ctypes.windll.user32.SetProcessDPIAware()  # Windows Vista/7
    except (AttributeError, OSError):
        pass


def px(valor):
    """Converte uma medida em pixels de projeto (tela a 100%) para a escala da tela atual."""
    return int(round(valor * _fator_escala))


def fator_escala():
    return _fator_escala


# ----------------------------------------------------------------------
# Tipografia
# ----------------------------------------------------------------------

# Preferência de famílias: a primeira instalada é usada.
_FAMILIAS_TEXTO = ("Segoe UI", "Inter", "Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans")
_FAMILIAS_MONO = ("Cascadia Mono", "Consolas", "JetBrains Mono", "DejaVu Sans Mono", "Courier New")

_familia_texto = "Segoe UI"
_familia_mono = "Consolas"


def fonte(tamanho, *estilo):
    """Fonte da interface: ``fonte(10, "bold")`` → ("Segoe UI", 10, "bold")."""
    return (_familia_texto, tamanho, *estilo)


def fonte_mono(tamanho, *estilo):
    """Fonte monoespaçada para valores numéricos e cotas."""
    return (_familia_mono, tamanho, *estilo)


def _escolher(preferidas, instaladas, padrao):
    for nome in preferidas:
        if nome in instaladas:
            return nome
    return padrao


def aplicar_tema(root):
    """Escolhe as fontes disponíveis e registra os estilos ttk. Chamar uma vez, logo após criar o ``Tk``."""
    global _familia_texto, _familia_mono, _fator_escala

    # Escala: as fontes (em pontos) já acompanham o DPI; medidas em pixels usam px().
    try:
        dpi = float(root.winfo_fpixels("1i"))
    except tk.TclError:
        dpi = 96.0
    _fator_escala = max(1.0, dpi / 96.0)
    if sys.platform == "win32":
        try:
            root.tk.call("tk", "scaling", dpi / 72.0)
        except tk.TclError:
            pass

    instaladas = set(tkfont.families(root))
    _familia_texto = _escolher(_FAMILIAS_TEXTO, instaladas, "TkDefaultFont")
    _familia_mono = _escolher(_FAMILIAS_MONO, instaladas, "TkFixedFont")

    for nome in ("TkDefaultFont", "TkTextFont", "TkMenuFont", "TkHeadingFont"):
        try:
            tkfont.nametofont(nome).configure(family=_familia_texto, size=10)
        except tk.TclError:
            pass

    root.option_add("*TCombobox*Listbox.font", fonte(10))
    root.option_add("*TCombobox*Listbox.background", COR_CARD)
    root.option_add("*TCombobox*Listbox.foreground", COR_TEXT_DARK)
    root.option_add("*TCombobox*Listbox.selectBackground", COR_PRIMARIA_SUAVE)
    root.option_add("*TCombobox*Listbox.selectForeground", COR_TEXT_DARK)
    root.option_add("*TCombobox*Listbox.borderWidth", 0)
    root.option_add("*TCombobox*Listbox.relief", "flat")

    style = ttk.Style(root)
    style.theme_use("clam")

    style.configure(".", font=fonte(10), background=COR_CARD, foreground=COR_TEXTO)

    # Combobox
    style.configure(
        "TCombobox",
        padding=(px(8), px(6)),
        fieldbackground=COR_CARD,
        background=COR_CARD,
        foreground=COR_TEXT_DARK,
        bordercolor=COR_BORDER_FORTE,
        lightcolor=COR_CARD,
        darkcolor=COR_CARD,
        arrowcolor=COR_TEXT_LIGHT,
        arrowsize=px(14),
        selectbackground=COR_CARD,
        selectforeground=COR_TEXT_DARK,
    )
    style.map(
        "TCombobox",
        fieldbackground=[("readonly", COR_CARD), ("disabled", COR_SUPERFICIE_2)],
        background=[("active", COR_CARD), ("pressed", COR_CARD)],
        bordercolor=[("focus", COR_PRIMARIA), ("hover", COR_TEXTO_SUTIL)],
        lightcolor=[("focus", COR_PRIMARIA)],
        darkcolor=[("focus", COR_PRIMARIA)],
        arrowcolor=[("hover", COR_PRIMARIA), ("focus", COR_PRIMARIA)],
        selectbackground=[("readonly", COR_CARD)],
        selectforeground=[("readonly", COR_TEXT_DARK)],
    )

    # Abas
    style.configure(
        "TNotebook",
        background=COR_FUNDO,
        borderwidth=0,
        bordercolor=COR_BORDER,
        lightcolor=COR_FUNDO,
        darkcolor=COR_FUNDO,
        tabmargins=(0, 0, 0, 0),
    )
    style.configure(
        "TNotebook.Tab",
        background=COR_FUNDO,
        foreground=COR_TEXT_LIGHT,
        bordercolor=COR_FUNDO,
        lightcolor=COR_FUNDO,
        darkcolor=COR_FUNDO,
        padding=(px(22), px(12)),
        font=fonte(10, "bold"),
        focuscolor=COR_FUNDO,
    )
    style.map(
        "TNotebook.Tab",
        background=[("selected", COR_CARD), ("active", "#E9EEF5")],
        foreground=[("selected", COR_PRIMARIA), ("active", COR_TEXT_DARK)],
        bordercolor=[("selected", COR_BORDER)],
        lightcolor=[("selected", COR_PRIMARIA)],
        expand=[("selected", (0, 0, 0, 0))],
        padding=[("selected", (px(22), px(12)))],
    )

    # Tabelas
    style.configure(
        "Treeview",
        background=COR_CARD,
        fieldbackground=COR_CARD,
        foreground=COR_TEXTO,
        bordercolor=COR_BORDER,
        lightcolor=COR_BORDER,
        darkcolor=COR_BORDER,
        borderwidth=0,
        rowheight=px(34),
        font=fonte(10),
    )
    style.map(
        "Treeview",
        background=[("selected", COR_PRIMARIA_SUAVE)],
        foreground=[("selected", COR_TEXT_DARK)],
    )
    style.configure(
        "Treeview.Heading",
        background=COR_SUPERFICIE_2,
        foreground=COR_TEXT_LIGHT,
        bordercolor=COR_BORDER,
        lightcolor=COR_SUPERFICIE_2,
        darkcolor=COR_BORDER,
        relief="flat",
        padding=(px(10), px(9)),
        font=fonte(9, "bold"),
    )
    style.map("Treeview.Heading", background=[("active", "#EEF2F7")])
    style.layout("Treeview", [("Treeview.treearea", {"sticky": "nswe"})])

    # Barras de rolagem discretas
    for orient in ("Vertical", "Horizontal"):
        style.configure(
            f"{orient}.TScrollbar",
            background="#D3DAE4",
            troughcolor=COR_FUNDO,
            bordercolor=COR_FUNDO,
            lightcolor="#D3DAE4",
            darkcolor="#D3DAE4",
            arrowcolor=COR_TEXT_LIGHT,
            gripcount=0,
            arrowsize=px(12),
        )
        style.map(f"{orient}.TScrollbar", background=[("active", "#B8C2D0")])

    return style
