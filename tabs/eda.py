"""
tabs/eda.py
-----------
Pestaña 3: Análisis Exploratorio de Datos (EDA)
Incluye: dona de abandono, barplot por departamento,
histogramas de variables numéricas y heatmap de correlación.
"""

import sys
import os

import dash_bootstrap_components as dbc
import plotly.express as px
import plotly.figure_factory as ff
import plotly.graph_objects as go
import numpy as np
from dash import dcc, html

# ── Ruta raíz para importar módulos locales ───────────────────────────────────
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from data.generate_data import cargar_datos  # noqa: E402

# ── Paleta de colores pastel ──────────────────────────────────────────────────
PASTEL = {
    "activo":    "#a8d8ea",   # Azul pastel
    "abandono":  "#ffb3b3",   # Rojo pastel
    "bar":       "#c3b1e1",   # Lavanda
    "accent":    "#7b7bcb",   # Púrpura suave
    "bg":        "#fafaff",   # Fondo casi blanco
    "grid":      "#eeeef8",   # Grid del gráfico
}

TEMPLATE = "plotly_white"

# ── Carga de datos (una vez al importar) ──────────────────────────────────────
_df = cargar_datos()
_df["abandono_label"] = _df["abandono"].map({0: "Activo", 1: "Abandona"})


# ── Gráfico 1: Dona de abandono ───────────────────────────────────────────────
def _fig_dona() -> go.Figure:
    conteo   = _df["abandono_label"].value_counts().reset_index()
    conteo.columns = ["estado", "cantidad"]

    fig = go.Figure(go.Pie(
        labels     = conteo["estado"],
        values     = conteo["cantidad"],
        hole       = 0.62,
        marker     = dict(colors=[PASTEL["activo"], PASTEL["abandono"]],
                          line=dict(color="#ffffff", width=3)),
        textinfo   = "percent+label",
        hovertemplate = "%{label}<br>%{value} empleados (%{percent})<extra></extra>",
    ))
    fig.update_layout(
        title=dict(text="Distribución de Abandono", x=0.5,
                   font=dict(size=15, color="#3a3a5c")),
        showlegend=True,
        legend=dict(orientation="h", y=-0.05, x=0.5, xanchor="center"),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=50, b=30, l=20, r=20),
        height=320,
        annotations=[dict(
            text=f"<b>{_df['abandono'].mean():.0%}</b><br>abandona",
            x=0.5, y=0.5, font=dict(size=16, color="#3a3a5c"),
            showarrow=False,
        )],
    )
    return fig


# ── Gráfico 2: Abandono por departamento ─────────────────────────────────────
def _fig_departamento() -> go.Figure:
    grupo = (
        _df.groupby(["departamento", "abandono_label"])
           .size()
           .reset_index(name="cantidad")
    )
    fig = px.bar(
        grupo,
        x="departamento", y="cantidad", color="abandono_label",
        barmode="group",
        color_discrete_map={"Activo": PASTEL["activo"], "Abandona": PASTEL["abandono"]},
        labels={"departamento": "Departamento", "cantidad": "Empleados",
                "abandono_label": "Estado"},
        template=TEMPLATE,
    )
    fig.update_layout(
        title=dict(text="Abandono por Departamento", x=0.5,
                   font=dict(size=15, color="#3a3a5c")),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor=PASTEL["bg"],
        legend=dict(orientation="h", y=-0.2, x=0.5, xanchor="center"),
        margin=dict(t=50, b=60, l=40, r=20),
        height=320,
        xaxis=dict(gridcolor=PASTEL["grid"]),
        yaxis=dict(gridcolor=PASTEL["grid"]),
    )
    fig.update_traces(marker_line_width=0)
    return fig


# ── Gráfico 3: Histogramas de variables numéricas ─────────────────────────────
def _fig_histograma(variable: str, titulo: str, color_activo: str,
                    color_abandona: str) -> go.Figure:
    fig = go.Figure()
    for label, color in [("Activo", color_activo), ("Abandona", color_abandona)]:
        datos = _df[_df["abandono_label"] == label][variable]
        fig.add_trace(go.Histogram(
            x=datos, name=label,
            opacity=0.75,
            marker_color=color,
            autobinx=True,
        ))
    fig.update_layout(
        barmode="overlay",
        title=dict(text=titulo, x=0.5, font=dict(size=13, color="#3a3a5c")),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor=PASTEL["bg"],
        xaxis=dict(gridcolor=PASTEL["grid"]),
        yaxis=dict(gridcolor=PASTEL["grid"], title="Frecuencia"),
        showlegend=True,
        legend=dict(orientation="h", y=-0.25, x=0.5, xanchor="center"),
        margin=dict(t=50, b=60, l=40, r=20),
        height=280,
    )
    return fig


# ── Gráfico 4: Heatmap de correlación ────────────────────────────────────────
def _fig_correlacion() -> go.Figure:
    cols = ["edad", "salario", "anios_empresa", "satisfaccion",
            "horas_trabajadas", "promociones", "distancia_hogar", "abandono"]
    corr   = _df[cols].corr().round(2)
    labels = ["Edad", "Salario", "Años Empresa", "Satisfacción",
              "Horas/Sem", "Promociones", "Dist. Hogar", "Abandono"]

    # Texto de anotación para cada celda
    z_text = [[str(v) for v in row] for row in corr.values.tolist()]

    fig = ff.create_annotated_heatmap(
        z=corr.values,
        x=labels, y=labels,
        annotation_text=z_text,
        colorscale="RdBu",
        reversescale=True,
        zmid=0,
        showscale=True,
    )
    fig.update_layout(
        title=dict(text="Matriz de Correlación", x=0.5,
                   font=dict(size=15, color="#3a3a5c")),
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=60, b=80, l=100, r=20),
        height=420,
        xaxis=dict(tickangle=-35),
    )
    return fig


# ── Gráfico 5: Boxplot satisfacción vs abandono ───────────────────────────────
def _fig_satisfaccion_box() -> go.Figure:
    fig = px.box(
        _df, x="abandono_label", y="satisfaccion",
        color="abandono_label",
        color_discrete_map={"Activo": PASTEL["activo"], "Abandona": PASTEL["abandono"]},
        labels={"abandono_label": "Estado", "satisfaccion": "Satisfacción (1–5)"},
        template=TEMPLATE,
    )
    fig.update_layout(
        title=dict(text="Satisfacción vs Abandono", x=0.5,
                   font=dict(size=13, color="#3a3a5c")),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor=PASTEL["bg"],
        showlegend=False,
        margin=dict(t=50, b=40, l=40, r=20),
        height=280,
        xaxis=dict(gridcolor=PASTEL["grid"]),
        yaxis=dict(gridcolor=PASTEL["grid"]),
    )
    return fig


def _card_grafico(figura: go.Figure, ancho: int = 6) -> dbc.Col:
    """Envuelve una figura en una card con estilo uniforme."""
    return dbc.Col(
        dbc.Card(
            dbc.CardBody(
                dcc.Graph(figure=figura, config={"displayModeBar": False}),
                className="p-2"
            ),
            style={"borderRadius": "16px", "border": "none",
                   "boxShadow": "0 2px 12px rgba(0,0,0,0.07)"}
        ),
        md=ancho, className="mb-4"
    )


# ── Layout principal de la pestaña ────────────────────────────────────────────
def layout() -> html.Div:
    """
    Retorna el layout completo de la pestaña EDA.
    Los gráficos se construyen en tiempo de carga con datos precalculados.
    """
    # Estadísticas rápidas del dataset
    n_total    = len(_df)
    n_abandona = _df["abandono"].sum()
    n_activo   = n_total - n_abandona
    tasa       = _df["abandono"].mean()

    return html.Div([

        # ── Encabezado ────────────────────────────────────────────────────────
        dbc.Row([
            dbc.Col([
                html.H2("Análisis Exploratorio de Datos",
                        className="fw-bold mb-2",
                        style={"color": "#3a3a5c"}),
                html.P(
                    f"Dataset de {n_total:,} empleados | "
                    f"{n_activo:,} activos · {n_abandona:,} abandonaron "
                    f"(tasa: {tasa:.1%})",
                    className="text-muted",
                ),
            ])
        ], className="mb-4 p-4 rounded-4",
           style={"backgroundColor": "#f7f7fd",
                  "boxShadow": "0 2px 10px rgba(0,0,0,0.05)"}),

        # ── Fila 1: Dona + Barplot departamentos ──────────────────────────────
        dbc.Row([
            _card_grafico(_fig_dona(), ancho=4),
            _card_grafico(_fig_departamento(), ancho=8),
        ]),

        # ── Fila 2: Histogramas ───────────────────────────────────────────────
        dbc.Row([
            _card_grafico(_fig_histograma(
                "salario", "Distribución de Salario",
                PASTEL["activo"], PASTEL["abandono"]), ancho=4),
            _card_grafico(_fig_histograma(
                "horas_trabajadas", "Horas Trabajadas / Semana",
                "#b8e0d2", "#ffd6a5"), ancho=4),
            _card_grafico(_fig_histograma(
                "edad", "Distribución de Edad",
                "#d4b8e0", "#b8d4e0"), ancho=4),
        ]),

        # ── Fila 3: Boxplot satisfacción + Correlación ────────────────────────
        dbc.Row([
            _card_grafico(_fig_satisfaccion_box(), ancho=4),
            _card_grafico(_fig_correlacion(), ancho=8),
        ]),

    ], className="p-3")
