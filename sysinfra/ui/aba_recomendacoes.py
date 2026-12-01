"""Aba "Tabelas de recomendação": Hélice Contínua, Estaca-Raiz e Escavadas."""

import tkinter as tk
from tkinter import ttk

from ..dados.recomendacoes import (
    TABELA_ESCAVADA_COMPLETA,
    TABELA_HELICE_COMPLETA,
    TABELA_RAIZ_COMPLETA,
)
from .tema import COR_BORDER, COR_HEADER, COR_HEADER_LIGHT, COR_TEXT_DARK

# Cores alternadas das linhas das tabelas
CORES_LINHAS = ["white", "#F8F9FA"]


def construir_aba_recomendacoes(notebook, on_mousewheel_principal):
    """Cria a aba no ``notebook`` e devolve o frame da aba.

    ``on_mousewheel_principal`` é o handler de rolagem da janela principal,
    restaurado quando o mouse sai da área rolável desta aba.
    """
    tab_rec = tk.Frame(notebook, bg="white")
    notebook.add(tab_rec, text="★  TABELAS DE RECOMENDAÇÃO")

    header_rec = tk.Frame(tab_rec, bg=COR_HEADER, height=70)
    header_rec.pack(fill="x")
    header_rec.pack_propagate(False)

    tk.Label(
        header_rec,
        text="Tabelas de Dimensionamento Padrão - Estacas Profundas",
        font=("Segoe UI", 16, "bold"),
        fg="white",
        bg=COR_HEADER
    ).pack(expand=True)

    frame_rec_scroll = tk.Frame(tab_rec, bg="white")
    frame_rec_scroll.pack(fill="both", expand=True, padx=20, pady=10)

    canvas_rec = tk.Canvas(frame_rec_scroll, bg="white", highlightthickness=0)
    scrollbar_rec = ttk.Scrollbar(frame_rec_scroll, orient="vertical", command=canvas_rec.yview)
    scrollable_rec = tk.Frame(canvas_rec, bg="white")

    scrollable_rec.bind(
        "<Configure>",
        lambda e: canvas_rec.configure(scrollregion=canvas_rec.bbox("all"))
    )

    canvas_rec.create_window((0, 0), window=scrollable_rec, anchor="nw")
    canvas_rec.configure(yscrollcommand=scrollbar_rec.set)

    canvas_rec.pack(side="left", fill="both", expand=True)
    scrollbar_rec.pack(side="right", fill="y")

    # Scroll da aba de recomendação respeita o canvas interno (não o canvas principal)
    def _on_tab_rec_mousewheel(event):
        canvas_rec.yview_scroll(int(-1 * (event.delta / 120)), "units")

    canvas_rec.bind("<Enter>", lambda e: canvas_rec.bind_all("<MouseWheel>", _on_tab_rec_mousewheel))
    canvas_rec.bind("<Leave>", lambda e: canvas_rec.bind_all("<MouseWheel>", on_mousewheel_principal))

    frame_rec_content = scrollable_rec

    _secao_helice(frame_rec_content)
    _separador(frame_rec_content)
    _secao_raiz(frame_rec_content)
    _separador(frame_rec_content)
    _secao_escavada(frame_rec_content)
    _referencias_normativas(frame_rec_content)

    return tab_rec


def _separador(parent):
    separator = tk.Frame(parent, bg=COR_BORDER, height=3)
    separator.pack(fill="x", padx=10, pady=40)


def _secao_helice(parent):
    """9.1 Estaca Hélice Contínua."""
    helice_container = tk.Frame(parent, bg="white")
    helice_container.pack(fill="both", expand=True, padx=10, pady=20)

    tk.Label(
        helice_container,
        text="9.1 ESTACA HÉLICE CONTÍNUA",
        font=("Segoe UI", 18, "bold"),
        fg=COR_HEADER,
        bg="white"
    ).pack(anchor="w", pady=(0, 20))

    tabela_helice_frame = tk.Frame(helice_container, bg="white", bd=2, relief="solid")
    tabela_helice_frame.pack(fill="both", expand=True)

    for i in range(9):
        tabela_helice_frame.columnconfigure(i, weight=1, uniform="col")

    header_labels = [
        ("Ø ESTACA\n(cm)", 1, COR_HEADER_LIGHT),
        ("N1 - LONGITUDINAL", 2, COR_HEADER_LIGHT),
        ("N2 - ESTRIBOS", 3, COR_HEADER_LIGHT),
        ("N3 - ANEL ENRIJECEDOR", 3, COR_HEADER_LIGHT)
    ]

    col_idx = 0
    for text, colspan, color in header_labels:
        lbl = tk.Label(
            tabela_helice_frame,
            text=text,
            font=("Segoe UI", 11, "bold"),
            fg="white",
            bg=color,
            relief="solid",
            bd=1,
            pady=12,
            justify="center"
        )
        lbl.grid(row=0, column=col_idx, columnspan=colspan, sticky="nsew")
        col_idx += colspan

    subheaders = [
        "",
        "QUANT.",
        "Ø BITOLA\n(mm)",
        "Ø BITOLA\n(mm)",
        "COMPR.\n(m)",
        "Transpasse\n(m)",
        "Ø BITOLA\n(mm)",
        "COMPR.\n(m)",
        "Transpasse\n(m)"
    ]

    for i, text in enumerate(subheaders):
        lbl = tk.Label(
            tabela_helice_frame,
            text=text,
            font=("Segoe UI", 10, "bold"),
            fg="white",
            bg="#5588CC",
            relief="solid",
            bd=1,
            pady=10,
            justify="center"
        )
        lbl.grid(row=1, column=i, sticky="nsew")

    row_num = 2

    for diam in sorted(TABELA_HELICE_COMPLETA.keys()):
        rec = TABELA_HELICE_COMPLETA[diam]
        bg = CORES_LINHAS[row_num % 2]

        dados = [
            f"{diam}",
            str(rec['n1']),
            f"{rec['phi1']:.0f}",
            f"{rec['n2_phi']:.1f}",
            rec.get('compr_n2', '-'),
            rec.get('transpasse_n2', '-'),
            f"{rec['n3_phi']:.1f}",
            rec.get('compr_n3', '-'),
            rec.get('transpasse_n3', '-')
        ]

        for col_idx, valor in enumerate(dados):
            lbl = tk.Label(
                tabela_helice_frame,
                text=valor,
                font=("Consolas", 10 if col_idx == 0 else 9),
                fg=COR_TEXT_DARK,
                bg=bg,
                relief="solid",
                bd=1,
                pady=8,
                anchor="center"
            )
            lbl.grid(row=row_num, column=col_idx, sticky="nsew")

        row_num += 1

    for i in range(row_num):
        tabela_helice_frame.rowconfigure(i, weight=1)

    obs_helice_frame = tk.Frame(helice_container, bg="#FFF9E6", bd=2, relief="solid")
    obs_helice_frame.pack(fill="x", pady=(15, 0))

    tk.Label(
        obs_helice_frame,
        text="⚠ OBSERVAÇÕES IMPORTANTES",
        font=("Segoe UI", 11, "bold"),
        fg="#B8860B",
        bg="#FFF9E6",
        anchor="w"
    ).pack(fill="x", padx=15, pady=(10, 5))

    obs_text = (
        "OBS.01: Quando a diferença entre a cota do terreno e a cota de arrasamento for maior que o arranque \n"
        "de projeto, prever complemento de todas as barras longitudinais até alcançar a cota do terreno (N1).\n"
        "\n"
        "OBS.02: É viável a colocação de armaduras de comprimentos superiores a 6 metros, desde que sejam \n"
        "estudados dois itens: o detalhe das armaduras e as características de trabalhabilidade do concreto."
    )

    tk.Label(
        obs_helice_frame,
        text=obs_text.strip(),
        font=("Segoe UI", 9),
        fg="#664400",
        bg="#FFF9E6",
        justify="left",
        anchor="w"
    ).pack(fill="x", padx=15, pady=(0, 10))


def _secao_raiz(parent):
    """9.2 Estaca-Raiz."""
    raiz_container = tk.Frame(parent, bg="white")
    raiz_container.pack(fill="both", expand=True, padx=10, pady=20)

    tk.Label(
        raiz_container,
        text="9.2 ESTACA-RAIZ",
        font=("Segoe UI", 18, "bold"),
        fg=COR_HEADER,
        bg="white"
    ).pack(anchor="w", pady=(0, 20))

    tabela_raiz_frame = tk.Frame(raiz_container, bg="white", bd=2, relief="solid")
    tabela_raiz_frame.pack(fill="both", expand=True)

    for i in range(5):
        tabela_raiz_frame.columnconfigure(i, weight=[2, 4, 1, 2, 1][i], uniform="col")

    header_raiz_labels = [
        "Diâmetro da\nestaca (cm)",
        "Armação de aço CA50A (mm)",
        "Aço\n(mm)",
        "Espaçamento\n(cm)",
        "Diâmetro\n(cm)"
    ]

    for i, text in enumerate(header_raiz_labels):
        lbl = tk.Label(
            tabela_raiz_frame,
            text=text,
            font=("Segoe UI", 11, "bold"),
            fg="white",
            bg=COR_HEADER_LIGHT,
            relief="solid",
            bd=1,
            pady=12,
            justify="center"
        )
        lbl.grid(row=0, column=i, sticky="nsew")

    subheader_raiz = ["", "", "Estribo", "", ""]
    for i, text in enumerate(subheader_raiz):
        lbl = tk.Label(
            tabela_raiz_frame,
            text=text,
            font=("Segoe UI", 10, "bold"),
            fg="white",
            bg="#5588CC",
            relief="solid",
            bd=1,
            pady=8
        )
        lbl.grid(row=1, column=i, sticky="nsew")

    row_num = 2

    for diam in sorted(TABELA_RAIZ_COMPLETA.keys()):
        rec = TABELA_RAIZ_COMPLETA[diam]
        bg = CORES_LINHAS[row_num % 2]
        opcoes = rec['opcoes_n1']

        primeira_opcao = opcoes[0]

        diam_label = tk.Label(
            tabela_raiz_frame,
            text=f"{diam}",
            font=("Consolas", 10, "bold"),
            fg=COR_TEXT_DARK,
            bg=bg,
            relief="solid",
            bd=1,
            pady=8
        )
        diam_label.grid(row=row_num, column=0, rowspan=len(opcoes), sticky="nsew")

        tk.Label(
            tabela_raiz_frame,
            text=f"{primeira_opcao['n']} ϕ {primeira_opcao['phi']:.0f}",
            font=("Consolas", 9),
            fg=COR_TEXT_DARK,
            bg=bg,
            relief="solid",
            bd=1,
            pady=8
        ).grid(row=row_num, column=1, sticky="nsew")

        for col, val in enumerate([
            f"{rec['n2_phi']:.1f}",
            f"{rec['espacamento_n2']}",
            f"{rec['diametro_estribo']:.1f}"
        ], start=2):
            tk.Label(
                tabela_raiz_frame,
                text=val,
                font=("Consolas", 9),
                fg=COR_TEXT_DARK,
                bg=bg,
                relief="solid",
                bd=1,
                pady=8,
                anchor="center"
            ).grid(row=row_num, column=col, rowspan=len(opcoes), sticky="nsew")

        row_num += 1

        for opcao in opcoes[1:]:
            tk.Label(
                tabela_raiz_frame,
                text=f"{opcao['n']} ϕ {opcao['phi']:.0f}",
                font=("Consolas", 9),
                fg=COR_TEXT_DARK,
                bg=bg,
                relief="solid",
                bd=1,
                pady=8
            ).grid(row=row_num, column=1, sticky="nsew")

            row_num += 1

    for i in range(row_num):
        tabela_raiz_frame.rowconfigure(i, weight=1)

    obs_raiz_frame = tk.Frame(raiz_container, bg="#E8F5E9", bd=2, relief="solid")
    obs_raiz_frame.pack(fill="x", pady=(15, 0))

    tk.Label(
        obs_raiz_frame,
        text="📌 REFERÊNCIA",
        font=("Segoe UI", 11, "bold"),
        fg="#2E7D32",
        bg="#E8F5E9",
        anchor="w"
    ).pack(fill="x", padx=15, pady=(10, 5))

    tk.Label(
        obs_raiz_frame,
        text="Tabela extraída de: Velloso e Lopes - Engenharia de Fundações; edição 2018, atualizada conforme\n"
             "3462 da ABNT, de Urbano Alonso, publicado na revista Solos & Rochas, vol.16-D páginas 41 a 44-D, abril de 1993.",
        font=("Segoe UI", 9),
        fg="#1B5E20",
        bg="#E8F5E9",
        justify="left",
        anchor="w"
    ).pack(fill="x", padx=15, pady=(0, 10))


def _secao_escavada(parent):
    """9.3 Estacas Escavadas."""
    escavada_container = tk.Frame(parent, bg="white")
    escavada_container.pack(fill="both", expand=True, padx=10, pady=20)

    tk.Label(
        escavada_container,
        text="9.3 ESTACAS ESCAVADAS",
        font=("Segoe UI", 18, "bold"),
        fg=COR_HEADER,
        bg="white"
    ).pack(anchor="w", pady=(0, 20))

    tabela_escavada_frame = tk.Frame(escavada_container, bg="white", bd=2, relief="solid")
    tabela_escavada_frame.pack(fill="both", expand=True)

    for i in range(4):
        tabela_escavada_frame.columnconfigure(i, weight=1, uniform="col")

    header_escavada = [
        "Diâmetro (cm)",
        "Longitudinal Mínima (N1)",
        "Estribo Espiral (N2)",
        "Enrijecedor (N3)"
    ]

    for i, text in enumerate(header_escavada):
        tk.Label(
            tabela_escavada_frame,
            text=text,
            font=("Segoe UI", 11, "bold"),
            fg="white",
            bg=COR_HEADER_LIGHT,
            relief="solid",
            bd=1,
            pady=12,
            justify="center"
        ).grid(row=0, column=i, sticky="nsew")

    row_num = 1

    for diam in sorted(TABELA_ESCAVADA_COMPLETA.keys()):
        rec = TABELA_ESCAVADA_COMPLETA[diam]
        bg = CORES_LINHAS[row_num % 2]

        texto_n1 = f"{rec['n1']} ϕ {rec['phi1']:.1f}"
        texto_n2 = f"ϕ {rec['n2_phi']:.1f} c/ {rec['espacamento_n2']}"
        if rec['n3_phi'] is None:
            texto_n3 = "-"
        else:
            texto_n3 = f"ϕ {rec['n3_phi']:.1f} a cada {rec['n3_espac_m']:.0f} m"

        valores = [f"{diam}", texto_n1, texto_n2, texto_n3]

        for col, valor in enumerate(valores):
            tk.Label(
                tabela_escavada_frame,
                text=valor,
                font=("Consolas", 10 if col == 0 else 9),
                fg=COR_TEXT_DARK,
                bg=bg,
                relief="solid",
                bd=1,
                pady=8,
                anchor="center"
            ).grid(row=row_num, column=col, sticky="nsew")

        row_num += 1

    for i in range(row_num):
        tabela_escavada_frame.rowconfigure(i, weight=1)


def _referencias_normativas(parent):
    notas_frame = tk.Frame(parent, bg="#F0F4F8", bd=2, relief="solid")
    notas_frame.pack(fill="x", padx=10, pady=(0, 30))

    tk.Label(
        notas_frame,
        text="📚 REFERÊNCIAS NORMATIVAS",
        font=("Segoe UI", 13, "bold"),
        fg=COR_HEADER,
        bg="#F0F4F8"
    ).pack(anchor="w", padx=20, pady=(15, 10))

    refs = [
        "• ABNT NBR 6122:2019 - Projeto e execução de fundações",
        "• ABNT NBR 6118:2014 - Projeto de estruturas de concreto armado",
        "• ABNT NBR 7480:2007 - Aço destinado a armaduras para estruturas de concreto",
        "• Velloso e Lopes - Engenharia de Fundações (2018)"
    ]

    for ref in refs:
        tk.Label(
            notas_frame,
            text=ref,
            font=("Segoe UI", 10),
            fg=COR_TEXT_DARK,
            bg="#F0F4F8",
            anchor="w"
        ).pack(anchor="w", padx=40, pady=3)

    tk.Label(
        notas_frame,
        text="",
        bg="#F0F4F8"
    ).pack(pady=10)
