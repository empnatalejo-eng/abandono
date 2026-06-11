"""
generate_data.py
----------------
Genera un dataset sintético de rotación laboral (employee attrition).
Simula condiciones realistas: empleados insatisfechos con bajos salarios
y muchas horas tienen mayor probabilidad de abandonar la empresa.
"""

import numpy as np
import pandas as pd

# ── Semilla para reproducibilidad ────────────────────────────────────────────
SEED = 42
np.random.seed(SEED)

# ── Parámetros generales ──────────────────────────────────────────────────────
N = 1_200  # Número de registros

DEPARTAMENTOS = ["Ventas", "Tecnología", "RR.HH.", "Finanzas", "Operaciones", "Marketing"]


def generar_datos() -> pd.DataFrame:
    """
    Genera y retorna un DataFrame con variables de empleados y la
    columna objetivo `abandono` (1 = dejó la empresa, 0 = se quedó).
    """

    # ── Variables independientes ──────────────────────────────────────────────
    edad            = np.random.randint(22, 60, size=N)
    salario         = np.random.randint(1_800_000, 12_000_000, size=N)   # COP mensuales
    anios_empresa   = np.random.randint(0, 20, size=N)
    departamento    = np.random.choice(DEPARTAMENTOS, size=N)
    satisfaccion    = np.random.randint(1, 6, size=N)                    # Escala 1–5
    horas_trabajadas = np.random.randint(35, 65, size=N)                 # Horas/semana
    promociones     = np.random.randint(0, 5, size=N)                    # Últimos 5 años
    distancia_hogar = np.random.randint(1, 60, size=N)                   # km al trabajo

    # ── Variable objetivo: abandono ───────────────────────────────────────────
    # La probabilidad de abandono aumenta cuando:
    #   · La satisfacción es baja
    #   · El salario es bajo
    #   · Las horas trabajadas son muchas
    #   · Pocas o ninguna promoción
    logit = (
        -2.0
        - 0.03 * (salario / 1_000_000)        # Mayor salario → menos abandono
        - 0.40 * satisfaccion                  # Mayor satisfacción → menos abandono
        + 0.04 * horas_trabajadas              # Más horas → más abandono
        - 0.20 * promociones                   # Más promociones → menos abandono
        + 0.01 * distancia_hogar               # Mayor distancia → más abandono
        - 0.02 * anios_empresa                 # Más antigüedad → más estabilidad
    )
    prob_abandono = 1 / (1 + np.exp(-logit))
    abandono = (np.random.rand(N) < prob_abandono).astype(int)

    # ── Construcción del DataFrame ────────────────────────────────────────────
    df = pd.DataFrame({
        "edad":             edad,
        "salario":          salario,
        "anios_empresa":    anios_empresa,
        "departamento":     departamento,
        "satisfaccion":     satisfaccion,
        "horas_trabajadas": horas_trabajadas,
        "promociones":      promociones,
        "distancia_hogar":  distancia_hogar,
        "abandono":         abandono,
    })

    return df


def cargar_datos() -> pd.DataFrame:
    """
    Punto de entrada principal para otros módulos.
    Retorna el DataFrame de empleados listo para usar.
    """
    return generar_datos()


# ── Ejecución directa ─────────────────────────────────────────────────────────
if __name__ == "__main__":
    df = generar_datos()
    print(f"Dataset generado: {df.shape[0]} filas × {df.shape[1]} columnas")
    print(f"Tasa de abandono: {df['abandono'].mean():.1%}")
    print(df.head())
