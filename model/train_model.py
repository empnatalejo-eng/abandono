"""
train_model.py
--------------
Entrena un modelo de Regresión Logística para predecir abandono laboral.
Guarda el pipeline completo (preprocesamiento + modelo) en model.pkl.

Ejecutar una sola vez antes de iniciar la aplicación:
    python model/train_model.py
"""

import os
import sys
import joblib
import numpy as np
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, roc_auc_score, confusion_matrix, roc_curve
)

# ── Ruta raíz del proyecto ────────────────────────────────────────────────────
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from data.generate_data import cargar_datos  # noqa: E402

# ── Constantes ────────────────────────────────────────────────────────────────
MODEL_PATH      = os.path.join(os.path.dirname(__file__), "model.pkl")
TARGET          = "abandono"
TEST_SIZE       = 0.25
RANDOM_STATE    = 42

FEATURES_NUM = ["edad", "salario", "anios_empresa",
                "satisfaccion", "horas_trabajadas",
                "promociones", "distancia_hogar"]
FEATURES_CAT = ["departamento"]
FEATURES_ALL = FEATURES_NUM + FEATURES_CAT


# ─────────────────────────────────────────────────────────────────────────────
def construir_pipeline() -> Pipeline:
    """
    Devuelve un Pipeline de scikit-learn con:
      · StandardScaler para variables numéricas
      · OneHotEncoder para variables categóricas
      · LogisticRegression como clasificador
    """
    preprocesador = ColumnTransformer(transformers=[
        ("num", StandardScaler(), FEATURES_NUM),
        ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), FEATURES_CAT),
    ])

    pipeline = Pipeline(steps=[
        ("preprocesador", preprocesador),
        ("modelo", LogisticRegression(
            max_iter=1_000,
            class_weight="balanced",   # Maneja el desbalance de clases
            random_state=RANDOM_STATE,
        )),
    ])
    return pipeline


def calcular_metricas(y_true, y_pred, y_prob) -> dict:
    """
    Calcula y retorna un diccionario con las métricas de evaluación.
    """
    fpr, tpr, thresholds = roc_curve(y_true, y_prob)
    cm = confusion_matrix(y_true, y_pred)

    return {
        "accuracy":         round(accuracy_score(y_true, y_pred), 4),
        "precision":        round(precision_score(y_true, y_pred), 4),
        "recall":           round(recall_score(y_true, y_pred), 4),
        "f1":               round(f1_score(y_true, y_pred), 4),
        "roc_auc":          round(roc_auc_score(y_true, y_prob), 4),
        "confusion_matrix": cm.tolist(),
        "roc_fpr":          fpr.tolist(),
        "roc_tpr":          tpr.tolist(),
    }


def entrenar() -> dict:
    """
    Función principal de entrenamiento.
    Carga datos, entrena el pipeline y guarda el modelo en disco.
    Retorna un diccionario con el pipeline y las métricas.
    """
    print("── Cargando datos ───────────────────────────────")
    df = cargar_datos()
    X  = df[FEATURES_ALL]
    y  = df[TARGET]

    print(f"   Registros: {len(df):,}  |  Tasa de abandono: {y.mean():.1%}")

    # ── Split entrenamiento / prueba ──────────────────────────────────────────
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=TEST_SIZE,
        stratify=y,
        random_state=RANDOM_STATE,
    )

    # ── Construcción y entrenamiento ──────────────────────────────────────────
    print("── Entrenando pipeline ──────────────────────────")
    pipeline = construir_pipeline()
    pipeline.fit(X_train, y_train)

    # ── Evaluación ────────────────────────────────────────────────────────────
    y_pred = pipeline.predict(X_test)
    y_prob = pipeline.predict_proba(X_test)[:, 1]
    metricas = calcular_metricas(y_test, y_pred, y_prob)

    print("── Métricas en Test ─────────────────────────────")
    for k, v in metricas.items():
        if k not in ("confusion_matrix", "roc_fpr", "roc_tpr"):
            print(f"   {k:12s}: {v:.4f}")

    # ── Persistencia ──────────────────────────────────────────────────────────
    artefacto = {
        "pipeline":         pipeline,
        "metricas":         metricas,
        "features_num":     FEATURES_NUM,
        "features_cat":     FEATURES_CAT,
        "features_all":     FEATURES_ALL,
        "departamentos":    df["departamento"].unique().tolist(),
    }

    joblib.dump(artefacto, MODEL_PATH)
    print(f"── Modelo guardado en: {MODEL_PATH}")

    return artefacto


def cargar_modelo() -> dict:
    """
    Carga y retorna el artefacto del modelo desde model.pkl.
    Lanza FileNotFoundError si el modelo no ha sido entrenado.
    """
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            "model.pkl no encontrado. "
            "Ejecuta primero:  python model/train_model.py"
        )
    return joblib.load(MODEL_PATH)


# ── Ejecución directa ─────────────────────────────────────────────────────────
if __name__ == "__main__":
    entrenar()
