"""
app.py
------
Punto de entrada principal del Dashboard de Rotación Laboral.
Orquesta las 5 pestañas importando sus layouts desde /tabs.

Ejecutar con:
    python app.py
"""

import sys
import os

import dash
import dash_bootstrap_components as dbc
from dash import Input, Output, dcc, html

# ── Rutas ────────────────────────────────────────────────────────────────────
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

# ── Importación de pestañas ───────────────────────────────────────────────────
# Cada módulo expone una función layout() que retorna html.Div
from tabs import contextoproblema   # noqa: E402
from tabs import metodologia        # noqa: E402
from tabs import eda                # noqa: E402
from tabs import metricasmodelo     # noqa: E402
from tabs import prediccionmodelo   # noqa: E402

# ── Inicialización de la aplicación ──────────────────────────────────────────
app = dash.Dash(
    __name__,
    external_stylesheets=[
        dbc.themes.BOOTSTRAP,
        # Iconos Bootstrap (opcionales)
        "https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css",
    ],
    title="Employee Attrition · Dashboard",
    suppress_callback_exceptions=True,  # Necesario para callbacks en pestañas
    meta_tags=[{"name": "viewport",
                "content": "width=device-width, initial-scale=1"}],
)

server = app.server  # Expone el servidor Flask (útil para despliegue)


# ── Definición de pestañas ────────────────────────────────────────────────────
PESTANAS = [
    {"id": "tab-contexto",    "label": "🏢  Contexto",      "icono": "building"},
    {"id": "tab-metodologia", "label": "📐  Metodología",   "icono": "diagram-3"},
    {"id": "tab-eda",         "label": "📊  EDA",           "icono": "bar-chart"},
    {"id": "tab-metricas",    "label": "🎯  Métricas",      "icono": "graph-up"},
    {"id": "tab-prediccion",  "label": "🔮  Predicción",    "icono": "magic"},
]


# ── Componente: Navbar ────────────────────────────────────────────────────────
def _navbar() -> dbc.Navbar:
    return dbc.Navbar(
        dbc.Container([
            dbc.Row([
                dbc.Col([
                    html.Span("👥", style={"fontSize": "1.5rem",
                                          "marginRight": "10px"}),
                    html.Span("Employee Attrition Analytics",
                              className="navbar-brand-text"),
                    html.Span("· Regresión Logística",
                              className="navbar-subtitle d-none d-md-inline"),
                ], className="d-flex align-items-center"),
            ], align="center"),
        ], fluid=True),
        className="navbar-custom",
        dark=True,
        sticky="top",
    )


# ── Componente: Barra de pestañas ─────────────────────────────────────────────
def _tab_bar() -> html.Div:
    nav_items = [
        dbc.NavItem(
            dbc.NavLink(
                p["label"],
                id=p["id"],
                href="#",
                className="nav-link",
                active=False,
                n_clicks=0,
            )
        )
        for p in PESTANAS
    ]

    return html.Div(
        dbc.Nav(nav_items, className="custom-tabs", id="nav-tabs"),
        className="tab-bar-wrapper",
    )


# ── Layout global ─────────────────────────────────────────────────────────────
app.layout = html.Div([
    _navbar(),
    _tab_bar(),

    # Almacena cuál pestaña está activa
    dcc.Store(id="tab-activa", data="tab-contexto"),

    # Contenido dinámico según pestaña seleccionada
    html.Div(id="contenido-tab", className="content-wrapper"),
])


# ── Callbacks ─────────────────────────────────────────────────────────────────
@app.callback(
    Output("tab-activa", "data"),
    [Input(p["id"], "n_clicks") for p in PESTANAS],
    prevent_initial_call=True,
)
def actualizar_tab_activa(*args):
    """
    Detecta cuál botón de navegación fue presionado y actualiza
    el Store con el id de la pestaña activa.
    """
    ctx = dash.callback_context
    if not ctx.triggered:
        return dash.no_update
    # El id del trigger viene como "tab-xxx.n_clicks"
    tab_id = ctx.triggered[0]["prop_id"].split(".")[0]
    return tab_id


@app.callback(
    [Output(p["id"], "active") for p in PESTANAS],
    Input("tab-activa", "data"),
)
def marcar_tab_activa(tab_activa: str):
    """Marca visualmente la pestaña activa en la barra de navegación."""
    return [p["id"] == tab_activa for p in PESTANAS]


@app.callback(
    Output("contenido-tab", "children"),
    Input("tab-activa", "data"),
)
def renderizar_contenido(tab_activa: str):
    """
    Retorna el layout correspondiente a la pestaña activa.
    Cada layout se importa desde su módulo en /tabs.
    """
    mapa_layouts = {
        "tab-contexto":    contextoproblema.layout,
        "tab-metodologia": metodologia.layout,
        "tab-eda":         eda.layout,
        "tab-metricas":    metricasmodelo.layout,
        "tab-prediccion":  prediccionmodelo.layout,
    }

    fn_layout = mapa_layouts.get(tab_activa, contextoproblema.layout)
    return fn_layout()


# ── Punto de entrada ──────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("─" * 55)
    print("  🚀  Employee Attrition Dashboard")
    print("  📍  http://127.0.0.1:8050")
    print("─" * 55)
    app.run(debug=True, host="0.0.0.0", port=8050)
