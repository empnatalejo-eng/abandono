"""
tabs/metodologia.py
-------------------
Pestaña 2: Metodología
Explica las variables del dataset, la arquitectura del modelo y el
flujo de trabajo del proyecto. Sin callbacks — completamente estático.
"""

import dash_bootstrap_components as dbc
from dash import html


# ── Definición de variables del dataset ──────────────────────────────────────
VARIABLES = [
    ("edad",             "Numérica", "22 – 60 años",
     "Edad actual del empleado en años."),
    ("salario",          "Numérica", "1.8M – 12M COP",
     "Salario mensual bruto en pesos colombianos."),
    ("anios_empresa",    "Numérica", "0 – 20 años",
     "Antigüedad total del empleado en la organización."),
    ("departamento",     "Categórica", "6 categorías",
     "Área funcional: Ventas, Tecnología, RR.HH., Finanzas, Operaciones, Marketing."),
    ("satisfaccion",     "Numérica", "1 – 5",
     "Nivel de satisfacción laboral reportado (1=muy insatisfecho, 5=muy satisfecho)."),
    ("horas_trabajadas", "Numérica", "35 – 65 h/sem",
     "Promedio semanal de horas trabajadas."),
    ("promociones",      "Numérica", "0 – 4",
     "Número de promociones recibidas en los últimos 5 años."),
    ("distancia_hogar",  "Numérica", "1 – 59 km",
     "Distancia en kilómetros entre el hogar y la oficina."),
    ("abandono",         "Binaria",  "0 / 1",
     "Variable objetivo: 1 = empleado dejó la empresa, 0 = permanece activo."),
]


def _tabla_variables() -> dbc.Card:
    """Tabla con las variables del dataset, su tipo, rango y descripción."""
    filas = []
    for nombre, tipo, rango, desc in VARIABLES:
        badge_color = (
            "info"    if tipo == "Numérica"   else
            "warning" if tipo == "Categórica" else
            "danger"
        )
        filas.append(
            html.Tr([
                html.Td(html.Code(nombre, style={"color": "#5c5ca8"})),
                html.Td(dbc.Badge(tipo, color=badge_color, pill=True,
                                  className="fw-normal")),
                html.Td(html.Small(rango, className="text-muted")),
                html.Td(html.Small(desc)),
            ])
        )

    tabla = dbc.Table([
        html.Thead(html.Tr([
            html.Th("Variable"), html.Th("Tipo"),
            html.Th("Rango"), html.Th("Descripción"),
        ]), className="table-light"),
        html.Tbody(filas),
    ], bordered=False, hover=True, responsive=True, size="sm",
       className="mb-0")

    return dbc.Card([
        dbc.CardHeader(
            html.H5("📋 Variables del Dataset", className="mb-0 fw-bold"),
            style={"backgroundColor": "#f0f0fa", "borderRadius": "12px 12px 0 0"}
        ),
        dbc.CardBody(tabla),
    ], style={"borderRadius": "16px", "border": "none",
              "boxShadow": "0 2px 12px rgba(0,0,0,0.07)"})


def _flujo_trabajo() -> dbc.Card:
    """Diagrama textual del flujo de trabajo del proyecto."""
    pasos = [
        ("📦", "Generación de Datos",
         "generate_data.py",
         "Se generan 1.200 registros sintéticos con distribuciones realistas "
         "usando NumPy. La probabilidad de abandono depende de satisfacción, "
         "salario, horas y promociones."),
        ("⚙️", "Preprocesamiento",
         "Pipeline scikit-learn",
         "StandardScaler normaliza las variables numéricas. "
         "OneHotEncoder codifica la variable categórica 'departamento'. "
         "Todo dentro de un ColumnTransformer."),
        ("🤖", "Entrenamiento del Modelo",
         "train_model.py",
         "Regresión Logística con class_weight='balanced' para manejar "
         "el desbalance de clases. División 75% train / 25% test con "
         "estratificación."),
        ("💾", "Persistencia",
         "model.pkl (joblib)",
         "El pipeline completo (preprocesador + modelo) se serializa en "
         "model.pkl junto con las métricas y metadatos del dataset."),
        ("📊", "Dashboard Analítico",
         "app.py + tabs/",
         "Dash + DBC presentan EDA, métricas del modelo y predicción "
         "interactiva. Cada pestaña es un módulo independiente."),
    ]

    items = []
    for i, (icono, titulo, subtitulo, desc) in enumerate(pasos):
        items.append(
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Div([
                            html.Span(icono, style={"fontSize": "2rem"}),
                            dbc.Badge(str(i + 1), color="primary", pill=True,
                                      className="ms-2 align-middle",
                                      style={"backgroundColor": "#7b7bcb"}),
                        ], className="mb-2"),
                        html.H6(titulo, className="fw-bold mb-1",
                                style={"color": "#3a3a5c"}),
                        html.Code(subtitulo,
                                  style={"fontSize": "0.75rem",
                                         "color": "#7b7bcb",
                                         "backgroundColor": "#f0f0fa",
                                         "padding": "2px 6px",
                                         "borderRadius": "4px",
                                         "display": "inline-block",
                                         "marginBottom": "8px"}),
                        html.P(desc, className="text-muted mb-0",
                               style={"fontSize": "0.82rem", "lineHeight": "1.5"}),
                    ])
                ], style={
                    "height": "100%",
                    "borderRadius": "14px",
                    "border": "none",
                    "backgroundColor": "#fafaff",
                    "boxShadow": "0 2px 8px rgba(0,0,0,0.06)",
                }),
            ], md=4, className="mb-4")
        )

    return dbc.Card([
        dbc.CardHeader(
            html.H5("🔄 Flujo de Trabajo del Proyecto", className="mb-0 fw-bold"),
            style={"backgroundColor": "#f0f0fa", "borderRadius": "12px 12px 0 0"}
        ),
        dbc.CardBody(dbc.Row(items)),
    ], style={"borderRadius": "16px", "border": "none",
              "boxShadow": "0 2px 12px rgba(0,0,0,0.07)"})


def _specs_modelo() -> dbc.Card:
    """Especificaciones técnicas del modelo."""
    specs = [
        ("Algoritmo",       "Regresión Logística"),
        ("Librería",        "scikit-learn 1.5"),
        ("Preprocesado",    "StandardScaler + OneHotEncoder"),
        ("Split",           "75% entrenamiento / 25% prueba"),
        ("Estratificación", "Sí (por clase objetivo)"),
        ("Balance clases",  "class_weight = 'balanced'"),
        ("Max iteraciones", "1.000"),
        ("Semilla aleatoria", "42"),
    ]

    filas = [
        html.Tr([
            html.Td(html.Strong(k, style={"color": "#5c5ca8"})),
            html.Td(v),
        ])
        for k, v in specs
    ]

    return dbc.Card([
        dbc.CardHeader(
            html.H5("🤖 Especificaciones del Modelo", className="mb-0 fw-bold"),
            style={"backgroundColor": "#f0f0fa", "borderRadius": "12px 12px 0 0"}
        ),
        dbc.CardBody(
            dbc.Table([
                html.Tbody(filas)
            ], bordered=False, hover=True, size="sm", responsive=True,
               className="mb-0")
        ),
    ], style={"borderRadius": "16px", "border": "none",
              "boxShadow": "0 2px 12px rgba(0,0,0,0.07)"})


def _arquitectura_proyecto() -> dbc.Card:
    """Visualización de la arquitectura modular del proyecto."""
    estructura = """
employee_attrition/
├── app.py                    ← Punto de entrada principal
├── data/
│   └── generate_data.py      ← Generación de datos sintéticos
├── model/
│   ├── train_model.py        ← Entrenamiento del modelo
│   └── model.pkl             ← Pipeline serializado
├── tabs/
│   ├── contextoproblema.py   ← Pestaña 1
│   ├── metodologia.py        ← Pestaña 2
│   ├── eda.py                ← Pestaña 3
│   ├── metricasmodelo.py     ← Pestaña 4
│   └── prediccionmodelo.py   ← Pestaña 5
├── assets/
│   └── style.css             ← Estilos globales
└── requirements.txt
    """.strip()

    return dbc.Card([
        dbc.CardHeader(
            html.H5("🗂️ Arquitectura Modular del Proyecto", className="mb-0 fw-bold"),
            style={"backgroundColor": "#f0f0fa", "borderRadius": "12px 12px 0 0"}
        ),
        dbc.CardBody(
            html.Pre(estructura, style={
                "backgroundColor": "#1e1e3f",
                "color": "#c8c8f8",
                "borderRadius": "10px",
                "padding": "1.5rem",
                "fontSize": "0.82rem",
                "lineHeight": "1.7",
                "margin": "0",
                "overflowX": "auto",
            })
        ),
    ], style={"borderRadius": "16px", "border": "none",
              "boxShadow": "0 2px 12px rgba(0,0,0,0.07)"})


# ── Layout principal de la pestaña ────────────────────────────────────────────
def layout() -> html.Div:
    """
    Retorna el layout completo de la pestaña Metodología.
    Sin callbacks — completamente estático.
    """
    return html.Div([

        # ── Encabezado ────────────────────────────────────────────────────────
        dbc.Row([
            dbc.Col([
                html.H2("Metodología y Arquitectura",
                        className="fw-bold mb-2",
                        style={"color": "#3a3a5c"}),
                html.P(
                    "Descripción del dataset sintético generado, las variables "
                    "utilizadas, el pipeline de machine learning y la organización "
                    "modular del proyecto.",
                    className="text-muted lead", style={"fontSize": "1rem"},
                ),
            ])
        ], className="mb-4 p-4 rounded-4",
           style={"backgroundColor": "#f7f7fd",
                  "boxShadow": "0 2px 10px rgba(0,0,0,0.05)"}),

        # ── Flujo de trabajo ──────────────────────────────────────────────────
        html.Div(_flujo_trabajo(), className="mb-4"),

        # ── Variables + Specs ─────────────────────────────────────────────────
        dbc.Row([
            dbc.Col(_tabla_variables(), md=7, className="mb-4"),
            dbc.Col([
                html.Div(_specs_modelo(), className="mb-4"),
            ], md=5),
        ]),

        # ── Arquitectura ──────────────────────────────────────────────────────
        html.Div(_arquitectura_proyecto(), className="mb-4"),

    ], className="p-3")
