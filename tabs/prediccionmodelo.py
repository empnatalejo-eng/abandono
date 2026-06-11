"""
tabs/prediccionmodelo.py
------------------------
Pestaña 5: Predicción Interactiva
Formulario que recibe parámetros del empleado y retorna en tiempo real
la probabilidad de abandono usando el modelo.pkl cargado.
"""

import sys
import os

import dash_bootstrap_components as dbc
import plotly.graph_objects as go
import pandas as pd
from dash import Input, Output, State, callback, dcc, html, no_update

# ── Ruta raíz ────────────────────────────────────────────────────────────────
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from model.train_model import cargar_modelo  # noqa: E402

# ── Carga del modelo ──────────────────────────────────────────────────────────
_artefacto    = cargar_modelo()
_pipeline     = _artefacto["pipeline"]
_departamentos = sorted(_artefacto["departamentos"])
_features     = _artefacto["features_all"]

# ── Umbrales de riesgo ────────────────────────────────────────────────────────
UMBRAL_ALTO  = 0.65
UMBRAL_MEDIO = 0.35


# ── Gauge de probabilidad ─────────────────────────────────────────────────────
def _fig_gauge(prob: float) -> go.Figure:
    """
    Crea un gauge chart circular que muestra la probabilidad
    de abandono con colores semafórico.
    """
    if prob >= UMBRAL_ALTO:
        color = "#ff8080"     # Rojo pastel
        nivel = "⚠️ ALTO"
    elif prob >= UMBRAL_MEDIO:
        color = "#ffd580"     # Amarillo pastel
        nivel = "🔶 MEDIO"
    else:
        color = "#80c780"     # Verde pastel
        nivel = "✅ BAJO"

    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=round(prob * 100, 1),
        number=dict(suffix="%", font=dict(size=36, color="#3a3a5c")),
        title=dict(text=f"Riesgo de Abandono: {nivel}",
                   font=dict(size=14, color="#3a3a5c")),
        gauge=dict(
            axis=dict(range=[0, 100], tickwidth=1,
                      tickcolor="#cccccc", ticksuffix="%"),
            bar=dict(color=color, thickness=0.25),
            bgcolor="white",
            borderwidth=0,
            steps=[
                dict(range=[0, 35],  color="#e8f5e9"),
                dict(range=[35, 65], color="#fffde7"),
                dict(range=[65, 100], color="#ffebee"),
            ],
            threshold=dict(
                line=dict(color=color, width=4),
                thickness=0.75,
                value=round(prob * 100, 1),
            ),
        ),
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=60, b=20, l=30, r=30),
        height=300,
    )
    return fig


# ── Helpers de formulario ─────────────────────────────────────────────────────
def _label_input(label: str, componente) -> dbc.Row:
    """Fila de formulario con label a la izquierda e input a la derecha."""
    return dbc.Row([
        dbc.Label(label, width=5, className="fw-semibold text-secondary",
                  style={"fontSize": "0.88rem"}),
        dbc.Col(componente, width=7),
    ], className="mb-3 align-items-center")


# ── Layout principal de la pestaña ────────────────────────────────────────────
def layout() -> html.Div:
    """
    Retorna el layout completo de la pestaña Predicción Interactiva.
    Contiene el formulario y el panel de resultados.
    El callback está registrado al final de este módulo.
    """
    # Opciones de departamento para el Dropdown
    opciones_dep = [{"label": d, "value": d} for d in _departamentos]

    formulario = dbc.Card([
        dbc.CardHeader(
            html.H5("📝 Datos del Empleado", className="mb-0 fw-bold"),
            style={"backgroundColor": "#f0f0fa", "borderRadius": "12px 12px 0 0"}
        ),
        dbc.CardBody([

            # ── Fila 1: Edad + Años en empresa ───────────────────────────────
            dbc.Row([
                dbc.Col([
                    _label_input("Edad (años)", dbc.Input(
                        id="pred-edad", type="number",
                        min=18, max=70, step=1, value=35,
                        style={"borderRadius": "8px"}
                    ))
                ], md=6),
                dbc.Col([
                    _label_input("Años en la empresa", dbc.Input(
                        id="pred-anios", type="number",
                        min=0, max=40, step=1, value=3,
                        style={"borderRadius": "8px"}
                    ))
                ], md=6),
            ]),

            # ── Fila 2: Salario + Horas trabajadas ───────────────────────────
            dbc.Row([
                dbc.Col([
                    _label_input("Salario mensual (COP)", dbc.Input(
                        id="pred-salario", type="number",
                        min=800_000, max=25_000_000, step=100_000,
                        value=3_500_000,
                        style={"borderRadius": "8px"}
                    ))
                ], md=6),
                dbc.Col([
                    _label_input("Horas/semana", dbc.Input(
                        id="pred-horas", type="number",
                        min=20, max=80, step=1, value=45,
                        style={"borderRadius": "8px"}
                    ))
                ], md=6),
            ]),

            # ── Fila 3: Satisfacción + Promociones ───────────────────────────
            dbc.Row([
                dbc.Col([
                    _label_input("Satisfacción (1–5)",
                        dcc.Slider(
                            id="pred-satisfaccion", min=1, max=5,
                            step=1, value=3,
                            marks={i: str(i) for i in range(1, 6)},
                            tooltip={"placement": "top", "always_visible": False},
                        )
                    )
                ], md=6),
                dbc.Col([
                    _label_input("Promociones (últimos 5 años)",
                        dcc.Slider(
                            id="pred-promociones", min=0, max=6,
                            step=1, value=1,
                            marks={i: str(i) for i in range(0, 7)},
                            tooltip={"placement": "top", "always_visible": False},
                        )
                    )
                ], md=6),
            ]),

            # ── Fila 4: Distancia hogar + Departamento ────────────────────────
            dbc.Row([
                dbc.Col([
                    _label_input("Distancia al trabajo (km)", dbc.Input(
                        id="pred-distancia", type="number",
                        min=1, max=100, step=1, value=10,
                        style={"borderRadius": "8px"}
                    ))
                ], md=6),
                dbc.Col([
                    _label_input("Departamento",
                        dcc.Dropdown(
                            id="pred-departamento",
                            options=opciones_dep,
                            value=_departamentos[0],
                            clearable=False,
                            style={"borderRadius": "8px"},
                        )
                    )
                ], md=6),
            ]),

            # ── Botón de predicción ───────────────────────────────────────────
            dbc.Row([
                dbc.Col(
                    dbc.Button("🔮  Calcular Probabilidad de Abandono",
                               id="btn-predecir",
                               color="primary",
                               size="lg",
                               className="w-100",
                               style={"backgroundColor": "#7b7bcb",
                                      "border": "none",
                                      "borderRadius": "10px",
                                      "fontWeight": "600",
                                      "letterSpacing": "0.03em"}),
                    className="d-flex justify-content-center mt-2"
                )
            ]),
        ]),
    ], style={"borderRadius": "16px", "border": "none",
              "boxShadow": "0 2px 12px rgba(0,0,0,0.07)"})

    panel_resultado = dbc.Card([
        dbc.CardHeader(
            html.H5("📊 Resultado de la Predicción", className="mb-0 fw-bold"),
            style={"backgroundColor": "#f0f0fa", "borderRadius": "12px 12px 0 0"}
        ),
        dbc.CardBody([
            # Gauge placeholder
            html.Div(id="pred-gauge",
                     children=html.P(
                         "Completa el formulario y presiona el botón para obtener "
                         "la predicción del modelo.",
                         className="text-muted text-center mt-4 fst-italic"
                     )),
            # Panel de recomendaciones
            html.Div(id="pred-recomendaciones"),
        ]),
    ], style={"borderRadius": "16px", "border": "none",
              "boxShadow": "0 2px 12px rgba(0,0,0,0.07)",
              "height": "100%"})

    return html.Div([

        # ── Encabezado ────────────────────────────────────────────────────────
        dbc.Row([
            dbc.Col([
                html.H2("Predicción Interactiva",
                        className="fw-bold mb-2",
                        style={"color": "#3a3a5c"}),
                html.P(
                    "Ingresa las características de un empleado para obtener "
                    "en tiempo real su probabilidad estimada de abandonar la empresa.",
                    className="text-muted",
                ),
            ])
        ], className="mb-4 p-4 rounded-4",
           style={"backgroundColor": "#f7f7fd",
                  "boxShadow": "0 2px 10px rgba(0,0,0,0.05)"}),

        # ── Formulario + Resultado ────────────────────────────────────────────
        dbc.Row([
            dbc.Col(formulario,       md=6, className="mb-4"),
            dbc.Col(panel_resultado,  md=6, className="mb-4"),
        ]),

        # ── Nota técnica ──────────────────────────────────────────────────────
        html.P(
            "ℹ️ La predicción es generada por un modelo de Regresión Logística "
            "entrenado sobre datos sintéticos. No debe usarse como criterio único "
            "en decisiones de gestión del talento humano.",
            className="text-muted text-center fst-italic",
            style={"fontSize": "0.8rem"}
        ),

    ], className="p-3")


# ─────────────────────────────────────────────────────────────────────────────
# Callback de predicción
# ─────────────────────────────────────────────────────────────────────────────
@callback(
    Output("pred-gauge",           "children"),
    Output("pred-recomendaciones", "children"),
    Input("btn-predecir",          "n_clicks"),
    State("pred-edad",             "value"),
    State("pred-salario",          "value"),
    State("pred-anios",            "value"),
    State("pred-departamento",     "value"),
    State("pred-satisfaccion",     "value"),
    State("pred-horas",            "value"),
    State("pred-promociones",      "value"),
    State("pred-distancia",        "value"),
    prevent_initial_call=True,
)
def predecir(n_clicks, edad, salario, anios, departamento,
             satisfaccion, horas, promociones, distancia):
    """
    Toma los valores del formulario, construye el DataFrame de entrada,
    llama al pipeline y retorna el gauge actualizado y las recomendaciones.
    """
    if n_clicks is None:
        return no_update, no_update

    # ── Validación básica ─────────────────────────────────────────────────────
    valores = [edad, salario, anios, departamento,
               satisfaccion, horas, promociones, distancia]
    if any(v is None for v in valores):
        alerta = dbc.Alert(
            "⚠️ Por favor completa todos los campos antes de predecir.",
            color="warning", className="mt-3"
        )
        return alerta, html.Div()

    # ── Construcción del DataFrame de entrada ─────────────────────────────────
    entrada = pd.DataFrame([{
        "edad":             int(edad),
        "salario":          float(salario),
        "anios_empresa":    int(anios),
        "departamento":     departamento,
        "satisfaccion":     int(satisfaccion),
        "horas_trabajadas": int(horas),
        "promociones":      int(promociones),
        "distancia_hogar":  int(distancia),
    }])

    # ── Predicción ────────────────────────────────────────────────────────────
    prob      = float(_pipeline.predict_proba(entrada)[0, 1])
    clase     = int(_pipeline.predict(entrada)[0])

    # ── Gauge ─────────────────────────────────────────────────────────────────
    gauge = dcc.Graph(
        figure=_fig_gauge(prob),
        config={"displayModeBar": False},
    )

    # ── Recomendaciones según nivel de riesgo ─────────────────────────────────
    if prob >= UMBRAL_ALTO:
        color_alerta = "danger"
        icono        = "🚨"
        titulo       = "Riesgo Alto — Acción Inmediata Recomendada"
        acciones     = [
            "Realizar entrevista de retención con el empleado.",
            "Revisar la compensación frente al mercado laboral actual.",
            "Evaluar oportunidades de promoción o cambio de rol.",
            "Verificar carga de trabajo y balance vida-trabajo.",
            "Considerar un plan de desarrollo personalizado.",
        ]
    elif prob >= UMBRAL_MEDIO:
        color_alerta = "warning"
        icono        = "⚠️"
        titulo       = "Riesgo Moderado — Monitoreo Recomendado"
        acciones     = [
            "Programar reunión de seguimiento con el empleado.",
            "Verificar nivel de satisfacción y compromiso.",
            "Ofrecer oportunidades de capacitación y aprendizaje.",
            "Revisar condiciones del trabajo remoto / presencial.",
        ]
    else:
        color_alerta = "success"
        icono        = "✅"
        titulo       = "Riesgo Bajo — Empleado Estable"
        acciones     = [
            "Mantener el plan de desarrollo actual.",
            "Reconocer logros y contribuciones periódicamente.",
            "Continuar con los beneficios y condiciones actuales.",
        ]

    panel_acciones = dbc.Alert([
        html.H6(f"{icono} {titulo}",
                className="fw-bold mb-3",
                style={"color": "#3a3a5c"}),
        html.Ul([html.Li(a, style={"fontSize": "0.87rem"}) for a in acciones],
                className="mb-0 ps-3"),
    ], color=color_alerta, className="mt-3")

    # ── Detalle de probabilidades ─────────────────────────────────────────────
    detalle = html.Div([
        dbc.Row([
            dbc.Col(
                html.Div([
                    html.Small("Prob. Permanece", className="text-muted d-block"),
                    html.Strong(f"{(1 - prob):.1%}",
                                style={"color": "#5ba85b", "fontSize": "1.1rem"}),
                ], className="text-center p-2 rounded",
                   style={"backgroundColor": "#e8f5e9"}),
                width=6
            ),
            dbc.Col(
                html.Div([
                    html.Small("Prob. Abandona", className="text-muted d-block"),
                    html.Strong(f"{prob:.1%}",
                                style={"color": "#c0392b", "fontSize": "1.1rem"}),
                ], className="text-center p-2 rounded",
                   style={"backgroundColor": "#ffebee"}),
                width=6
            ),
        ], className="mt-3 mb-0"),
    ])

    return gauge, html.Div([detalle, panel_acciones])
