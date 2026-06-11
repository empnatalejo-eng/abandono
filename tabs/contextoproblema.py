"""
tabs/contextoproblema.py
------------------------
Pestaña 1: Contexto del Problema
Describe el impacto empresarial de la rotación laboral y los objetivos
del dashboard. Completamente estático, sin callbacks.
"""

import dash_bootstrap_components as dbc
from dash import html

# ── Paleta de colores (pastel) ────────────────────────────────────────────────
COLOR_ALERTA   = "#FFD6D6"   # Rojo pastel
COLOR_COSTO    = "#FFE5B4"   # Naranja pastel
COLOR_OBJETIVO = "#D4EDDA"   # Verde pastel
COLOR_META     = "#D1ECF1"   # Azul pastel


def _tarjeta_kpi(icono: str, titulo: str, valor: str, color_fondo: str) -> dbc.Col:
    """Crea una tarjeta KPI reutilizable con icono, título y valor."""
    return dbc.Col(
        dbc.Card([
            dbc.CardBody([
                html.Div(icono, className="fs-1 text-center mb-2"),
                html.H4(titulo, className="text-center fw-semibold text-secondary mb-1",
                        style={"fontSize": "0.9rem"}),
                html.H2(valor, className="text-center fw-bold",
                        style={"color": "#4a4a6a"}),
            ])
        ], style={
            "backgroundColor": color_fondo,
            "border": "none",
            "borderRadius": "16px",
            "boxShadow": "0 2px 12px rgba(0,0,0,0.07)",
        }),
        md=3, sm=6, className="mb-4",
    )


def _seccion_impacto() -> dbc.Card:
    """Sección con estadísticas globales de rotación laboral."""
    return dbc.Card([
        dbc.CardHeader(
            html.H5("📊 El Problema en Cifras", className="mb-0 fw-bold"),
            style={"backgroundColor": "#f0f0fa", "borderRadius": "12px 12px 0 0"}
        ),
        dbc.CardBody([
            dbc.Row([
                _tarjeta_kpi("💸", "Costo Promedio por Reemplazo",
                             "50%–200% del Salario Anual", COLOR_COSTO),
                _tarjeta_kpi("📉", "Tasa Global de Rotación",
                             "~18% anual", COLOR_ALERTA),
                _tarjeta_kpi("⏱️", "Tiempo Promedio de Reemplazo",
                             "3–6 Meses", COLOR_OBJETIVO),
                _tarjeta_kpi("🎯", "Reducción con Analytics",
                             "Hasta 35%", COLOR_META),
            ]),
        ]),
    ], style={"borderRadius": "16px", "border": "none",
              "boxShadow": "0 2px 12px rgba(0,0,0,0.07)"})


def _seccion_causas() -> dbc.Card:
    """Sección con las causas más comunes de rotación laboral."""
    causas = [
        ("💰", "Compensación inadecuada",
         "Salarios por debajo del mercado generan insatisfacción inmediata y búsqueda activa de nuevas oportunidades."),
        ("🚫", "Falta de crecimiento",
         "La ausencia de planes de carrera y promociones claras es una de las principales causas de renuncia voluntaria."),
        ("⚖️", "Desbalance vida-trabajo",
         "Jornadas extendidas y falta de flexibilidad deterioran el bienestar y compromiso del colaborador."),
        ("👔", "Clima organizacional",
         "Un liderazgo deficiente o un ambiente tóxico genera desconexión emocional con la organización."),
        ("📍", "Distancia al trabajo",
         "Largos desplazamientos diarios afectan la calidad de vida y elevan la probabilidad de renuncia."),
    ]

    items = []
    for icono, titulo, descripcion in causas:
        items.append(
            dbc.ListGroupItem([
                dbc.Row([
                    dbc.Col(html.Span(icono, className="fs-3"), width="auto",
                            className="d-flex align-items-center pe-0"),
                    dbc.Col([
                        html.Strong(titulo, className="d-block mb-1"),
                        html.Small(descripcion, className="text-muted"),
                    ])
                ], className="g-2")
            ], style={"border": "none", "borderBottom": "1px solid #eee",
                      "padding": "1rem 1.25rem"})
        )

    return dbc.Card([
        dbc.CardHeader(
            html.H5("🔍 Causas Principales de Rotación", className="mb-0 fw-bold"),
            style={"backgroundColor": "#f0f0fa", "borderRadius": "12px 12px 0 0"}
        ),
        dbc.CardBody(
            dbc.ListGroup(items, flush=True),
            className="p-0"
        ),
    ], style={"borderRadius": "16px", "border": "none",
              "boxShadow": "0 2px 12px rgba(0,0,0,0.07)"})


def _seccion_objetivos() -> dbc.Card:
    """Objetivos del dashboard analítico."""
    objetivos = [
        ("1", "Explorar", "Analizar patrones en los datos de empleados mediante visualizaciones interactivas."),
        ("2", "Modelar", "Aplicar Regresión Logística para identificar los factores de mayor riesgo."),
        ("3", "Evaluar", "Medir el rendimiento del modelo con métricas estándar de clasificación."),
        ("4", "Predecir", "Calcular en tiempo real la probabilidad de abandono de un empleado específico."),
    ]

    cols = []
    colores = ["#ffe8e8", "#fff3e0", "#e8f5e9", "#e3f2fd"]
    for (num, accion, desc), color in zip(objetivos, colores):
        cols.append(
            dbc.Col(
                dbc.Card([
                    dbc.CardBody([
                        html.Div(
                            html.Span(num, className="fw-bold fs-4",
                                      style={"color": "#4a4a6a"}),
                            className="rounded-circle d-flex align-items-center justify-content-center mb-3",
                            style={"width": "48px", "height": "48px",
                                   "backgroundColor": "#d0cff0", "margin": "0 auto"}
                        ),
                        html.H5(accion, className="text-center fw-bold mb-2",
                                style={"color": "#4a4a6a"}),
                        html.P(desc, className="text-muted text-center",
                               style={"fontSize": "0.85rem"}),
                    ])
                ], style={
                    "backgroundColor": color,
                    "border": "none",
                    "borderRadius": "14px",
                    "height": "100%",
                }),
                md=3, sm=6, className="mb-3"
            )
        )

    return dbc.Card([
        dbc.CardHeader(
            html.H5("🎯 Objetivos del Dashboard", className="mb-0 fw-bold"),
            style={"backgroundColor": "#f0f0fa", "borderRadius": "12px 12px 0 0"}
        ),
        dbc.CardBody(dbc.Row(cols)),
    ], style={"borderRadius": "16px", "border": "none",
              "boxShadow": "0 2px 12px rgba(0,0,0,0.07)"})


# ── Layout principal de la pestaña ────────────────────────────────────────────
def layout() -> html.Div:
    """
    Retorna el layout completo de la pestaña Contexto del Problema.
    Sin callbacks — completamente estático.
    """
    return html.Div([

        # ── Hero ─────────────────────────────────────────────────────────────
        dbc.Row([
            dbc.Col([
                html.H2("¿Por qué retener el talento importa?",
                        className="fw-bold mb-2",
                        style={"color": "#3a3a5c", "fontSize": "1.8rem"}),
                html.P(
                    "La rotación laboral no planeada genera costos ocultos enormes: "
                    "reclutamiento, capacitación, pérdida de conocimiento institucional "
                    "y baja en la productividad del equipo. El análisis predictivo "
                    "permite actuar de forma proactiva antes de perder al talento clave.",
                    className="text-muted lead",
                    style={"fontSize": "1rem", "lineHeight": "1.7"},
                ),
            ], md=9),
            dbc.Col([
                html.Div("🏢", className="text-center",
                         style={"fontSize": "6rem", "opacity": "0.6"}),
            ], md=3, className="d-flex align-items-center justify-content-center"),
        ], className="mb-4 p-4 rounded-4",
           style={"backgroundColor": "#f7f7fd",
                  "boxShadow": "0 2px 10px rgba(0,0,0,0.05)"}),

        # ── KPIs ─────────────────────────────────────────────────────────────
        html.Div(_seccion_impacto(), className="mb-4"),

        # ── Causas + Objetivos ────────────────────────────────────────────────
        dbc.Row([
            dbc.Col(_seccion_causas(), md=6, className="mb-4"),
            dbc.Col(_seccion_objetivos(), md=6, className="mb-4"),
        ]),

        # ── Nota al pie ───────────────────────────────────────────────────────
        html.P(
            "⚠️ Los datos utilizados en este dashboard son sintéticos y generados "
            "con fines educativos y de demostración técnica.",
            className="text-muted text-center fst-italic mt-2",
            style={"fontSize": "0.8rem"}
        ),

    ], className="p-3")
