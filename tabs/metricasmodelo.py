"""
tabs/metricasmodelo.py
----------------------
Pestaña 4: Métricas del Modelo
Muestra accuracy, precision, recall, F1, AUC-ROC,
curva ROC y matriz de confusión del modelo entrenado.
"""

import sys
import os

import dash_bootstrap_components as dbc
import plotly.graph_objects as go
import numpy as np
from dash import dcc, html

# ── Ruta raíz ────────────────────────────────────────────────────────────────
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from model.train_model import cargar_modelo  # noqa: E402

# ── Paleta pastel ─────────────────────────────────────────────────────────────
PASTEL = {
    "accuracy":  "#D4EDDA",   # Verde suave
    "precision": "#D1ECF1",   # Azul suave
    "recall":    "#FFF3CD",   # Amarillo suave
    "f1":        "#E2D9F3",   # Lavanda suave
    "roc":       "#FFE5B4",   # Naranja suave
    "bg":        "#fafaff",
    "grid":      "#eeeef8",
}

TEMPLATE = "plotly_white"

# ── Carga del modelo (una vez al importar) ────────────────────────────────────
_artefacto  = cargar_modelo()
_metricas   = _artefacto["metricas"]


# ── Componente: tarjeta de métrica escalar ────────────────────────────────────
def _tarjeta_metrica(titulo: str, valor: float, icono: str,
                     color_fondo: str, descripcion: str) -> dbc.Col:
    return dbc.Col(
        dbc.Card([
            dbc.CardBody([
                html.Div(icono, className="text-center",
                         style={"fontSize": "2rem", "marginBottom": "6px"}),
                html.H6(titulo, className="text-center text-muted fw-semibold mb-1",
                        style={"fontSize": "0.8rem", "textTransform": "uppercase",
                               "letterSpacing": "0.05em"}),
                html.H2(f"{valor:.1%}", className="text-center fw-bold mb-1",
                        style={"color": "#3a3a5c", "fontSize": "2rem"}),
                html.P(descripcion, className="text-center text-muted mb-0",
                       style={"fontSize": "0.75rem"}),
            ])
        ], style={
            "backgroundColor": color_fondo,
            "border": "none",
            "borderRadius": "16px",
            "boxShadow": "0 2px 12px rgba(0,0,0,0.07)",
        }),
        md=3, sm=6, className="mb-4",
    )


# ── Figura: Curva ROC ─────────────────────────────────────────────────────────
def _fig_roc() -> go.Figure:
    fpr = _metricas["roc_fpr"]
    tpr = _metricas["roc_tpr"]
    auc = _metricas["roc_auc"]

    fig = go.Figure()

    # Línea diagonal de referencia (modelo aleatorio)
    fig.add_trace(go.Scatter(
        x=[0, 1], y=[0, 1],
        mode="lines",
        line=dict(color="#cccccc", dash="dash", width=1.5),
        name="Modelo Aleatorio (AUC = 0.50)",
        hoverinfo="skip",
    ))

    # Curva ROC del modelo
    fig.add_trace(go.Scatter(
        x=fpr, y=tpr,
        mode="lines",
        fill="tozeroy",
        fillcolor="rgba(123, 123, 203, 0.15)",
        line=dict(color="#7b7bcb", width=2.5),
        name=f"Regresión Logística (AUC = {auc:.3f})",
        hovertemplate="FPR: %{x:.3f}<br>TPR: %{y:.3f}<extra></extra>",
    ))

    fig.update_layout(
        title=dict(text="Curva ROC", x=0.5, font=dict(size=15, color="#3a3a5c")),
        xaxis=dict(title="Tasa de Falsos Positivos (FPR)",
                   range=[0, 1], gridcolor=PASTEL["grid"]),
        yaxis=dict(title="Tasa de Verdaderos Positivos (TPR)",
                   range=[0, 1.02], gridcolor=PASTEL["grid"]),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor=PASTEL["bg"],
        legend=dict(orientation="h", y=-0.25, x=0.5, xanchor="center"),
        margin=dict(t=60, b=80, l=60, r=20),
        height=380,
        template=TEMPLATE,
    )
    return fig


# ── Figura: Matriz de confusión ───────────────────────────────────────────────
def _fig_confusion() -> go.Figure:
    cm     = np.array(_metricas["confusion_matrix"])
    etiq   = ["Activo (0)", "Abandona (1)"]
    total  = cm.sum()

    # Texto de anotación con valor absoluto y porcentaje
    z_text = [
        [f"{cm[i, j]}<br>({cm[i, j] / total:.1%})" for j in range(2)]
        for i in range(2)
    ]

    fig = go.Figure(go.Heatmap(
        z=cm,
        x=etiq, y=etiq,
        colorscale=[
            [0.0, "#f0f0fa"],
            [0.5, "#c3b1e1"],
            [1.0, "#7b7bcb"],
        ],
        showscale=False,
        text=z_text,
        texttemplate="%{text}",
        textfont=dict(size=14, color="#3a3a5c"),
        hovertemplate="Real: %{y}<br>Pred: %{x}<br>Cantidad: %{z}<extra></extra>",
    ))

    fig.update_layout(
        title=dict(text="Matriz de Confusión", x=0.5,
                   font=dict(size=15, color="#3a3a5c")),
        xaxis=dict(title="Predicción", side="bottom"),
        yaxis=dict(title="Valor Real", autorange="reversed"),
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=60, b=60, l=80, r=20),
        height=380,
    )

    # Anotaciones manuales para las etiquetas TN / FP / FN / TP
    labels_cm = [
        dict(x=0, y=0, text="TN", xanchor="center", yanchor="top",
             font=dict(size=10, color="#888"), showarrow=False,
             xref="x", yref="y"),
        dict(x=1, y=0, text="FP", xanchor="center", yanchor="top",
             font=dict(size=10, color="#888"), showarrow=False,
             xref="x", yref="y"),
        dict(x=0, y=1, text="FN", xanchor="center", yanchor="top",
             font=dict(size=10, color="#888"), showarrow=False,
             xref="x", yref="y"),
        dict(x=1, y=1, text="TP", xanchor="center", yanchor="top",
             font=dict(size=10, color="#888"), showarrow=False,
             xref="x", yref="y"),
    ]
    fig.update_layout(annotations=labels_cm)
    return fig


# ── Glosario de métricas ──────────────────────────────────────────────────────
def _glosario() -> dbc.Card:
    items = [
        ("Accuracy",  "Proporción de predicciones correctas sobre el total. "
                      "Puede ser engañosa si hay desbalance de clases."),
        ("Precision", "De todos los empleados predichos como 'Abandona', "
                      "¿qué fracción realmente abandonó?"),
        ("Recall",    "De todos los empleados que realmente abandonaron, "
                      "¿qué fracción identificó el modelo?"),
        ("F1-Score",  "Media armónica entre Precision y Recall. "
                      "Equilibra ambas métricas."),
        ("AUC-ROC",   "Área bajo la curva ROC. Mide la capacidad discriminativa "
                      "del modelo (1.0 = perfecto, 0.5 = aleatorio)."),
    ]

    filas = [
        html.Tr([
            html.Td(html.Strong(k, style={"color": "#5c5ca8"})),
            html.Td(html.Small(v, className="text-muted")),
        ])
        for k, v in items
    ]

    return dbc.Card([
        dbc.CardHeader(
            html.H5("📖 Glosario de Métricas", className="mb-0 fw-bold"),
            style={"backgroundColor": "#f0f0fa", "borderRadius": "12px 12px 0 0"}
        ),
        dbc.CardBody(
            dbc.Table([html.Tbody(filas)],
                      bordered=False, hover=True, size="sm",
                      responsive=True, className="mb-0")
        ),
    ], style={"borderRadius": "16px", "border": "none",
              "boxShadow": "0 2px 12px rgba(0,0,0,0.07)"})


def _card_figura(fig: go.Figure, ancho: int = 6) -> dbc.Col:
    return dbc.Col(
        dbc.Card(
            dbc.CardBody(
                dcc.Graph(figure=fig, config={"displayModeBar": False}),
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
    Retorna el layout completo de la pestaña Métricas del Modelo.
    Los gráficos y valores se leen directamente del artefacto model.pkl.
    """
    m = _metricas  # Alias corto

    return html.Div([

        # ── Encabezado ────────────────────────────────────────────────────────
        dbc.Row([
            dbc.Col([
                html.H2("Métricas del Modelo",
                        className="fw-bold mb-2",
                        style={"color": "#3a3a5c"}),
                html.P(
                    "Evaluación del pipeline de Regresión Logística sobre el "
                    "conjunto de prueba (25% del dataset original).",
                    className="text-muted",
                ),
            ])
        ], className="mb-4 p-4 rounded-4",
           style={"backgroundColor": "#f7f7fd",
                  "boxShadow": "0 2px 10px rgba(0,0,0,0.05)"}),

        # ── KPIs de métricas ──────────────────────────────────────────────────
        dbc.Row([
            _tarjeta_metrica("Accuracy",  m["accuracy"],
                             "✅", PASTEL["accuracy"],
                             "Predicciones correctas"),
            _tarjeta_metrica("Precision", m["precision"],
                             "🎯", PASTEL["precision"],
                             "Exactitud en positivos"),
            _tarjeta_metrica("Recall",    m["recall"],
                             "🔍", PASTEL["recall"],
                             "Cobertura de abandonos"),
            _tarjeta_metrica("F1-Score",  m["f1"],
                             "⚖️", PASTEL["f1"],
                             "Equilibrio P/R"),
        ]),

        # ── AUC badge ─────────────────────────────────────────────────────────
        dbc.Row([
            dbc.Col(
                html.Div([
                    html.Span("AUC-ROC: ", className="fw-semibold text-muted me-2"),
                    dbc.Badge(
                        f"{m['roc_auc']:.3f}",
                        color="primary",
                        pill=True,
                        style={"backgroundColor": "#7b7bcb",
                               "fontSize": "1.1rem", "padding": "0.5em 1em"}
                    ),
                    html.Span(
                        " — El modelo discrimina bien entre empleados que "
                        "abandonan y los que permanecen.",
                        className="text-muted ms-2",
                        style={"fontSize": "0.9rem"}
                    ),
                ], className="d-flex align-items-center p-3 rounded-4 mb-4",
                   style={"backgroundColor": PASTEL["roc"],
                          "boxShadow": "0 2px 8px rgba(0,0,0,0.06)"}),
            )
        ]),

        # ── ROC + Confusión ───────────────────────────────────────────────────
        dbc.Row([
            _card_figura(_fig_roc(),       ancho=7),
            _card_figura(_fig_confusion(), ancho=5),
        ]),

        # ── Glosario ──────────────────────────────────────────────────────────
        html.Div(_glosario(), className="mb-4"),

    ], className="p-3")
