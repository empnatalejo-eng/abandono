# 👥 Employee Attrition Analytics Dashboard

Dashboard analítico de rotación laboral construido con **Dash + Dash Bootstrap Components**,
con arquitectura modular, modelo de Regresión Logística y predicción interactiva en tiempo real.

---

## 🗂️ Estructura del Proyecto

```
employee_attrition/
├── app.py                    ← Punto de entrada principal
├── data/
│   ├── __init__.py
│   └── generate_data.py      ← Generación de datos sintéticos (1.200 registros)
├── model/
│   ├── __init__.py
│   ├── train_model.py        ← Entrenamiento del pipeline ML
│   └── model.pkl             ← Modelo serializado (se genera al entrenar)
├── tabs/
│   ├── __init__.py
│   ├── contextoproblema.py   ← Pestaña 1: Impacto empresarial
│   ├── metodologia.py        ← Pestaña 2: Datos y arquitectura
│   ├── eda.py                ← Pestaña 3: Análisis exploratorio
│   ├── metricasmodelo.py     ← Pestaña 4: Métricas del modelo
│   └── prediccionmodelo.py   ← Pestaña 5: Predicción interactiva
├── assets/
│   └── style.css             ← Estilos globales (carga automática)
├── requirements.txt
└── README.md
```

---

## ⚙️ Configuración del Entorno

### Requisitos previos
- Python **3.10** o **3.11** (recomendado)
- pip actualizado

### 1. Crear entorno virtual

```bash
# Crear el entorno (recomendado: Python 3.11)
python3.11 -m venv venv

# Activar en macOS / Linux
source venv/bin/activate

# Activar en Windows
venv\Scripts\activate
```

### 2. Instalar dependencias

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 🚀 Ejecución del Proyecto

### Paso 1 — Entrenar el modelo

Este paso genera `model/model.pkl`. Solo se necesita ejecutar **una vez**.

```bash
python model/train_model.py
```

Salida esperada:
```
── Cargando datos ───────────────────────────────
   Registros: 1,200  |  Tasa de abandono: 28.3%
── Entrenando pipeline ──────────────────────────
── Métricas en Test ─────────────────────────────
   accuracy    : 0.7133
   precision   : 0.6012
   recall      : 0.7445
   f1          : 0.6652
   roc_auc     : 0.7901
── Modelo guardado en: model/model.pkl
```

### Paso 2 — Iniciar el dashboard

```bash
python app.py
```

Abre en el navegador: **http://127.0.0.1:8050**

---

## 📊 Pestañas del Dashboard

| # | Pestaña | Contenido |
|---|---------|-----------|
| 1 | 🏢 Contexto | Impacto empresarial, estadísticas globales y causas de rotación |
| 2 | 📐 Metodología | Variables, flujo de trabajo y arquitectura del proyecto |
| 3 | 📊 EDA | Dona, barplot, histogramas, boxplot y matriz de correlación |
| 4 | 🎯 Métricas | Accuracy, Precision, Recall, F1, AUC-ROC, curva ROC, matriz de confusión |
| 5 | 🔮 Predicción | Formulario interactivo con gauge de riesgo y recomendaciones |

---

## 🤖 Modelo de Machine Learning

- **Algoritmo:** Regresión Logística (`sklearn.linear_model.LogisticRegression`)
- **Preprocesamiento:** `StandardScaler` + `OneHotEncoder` en `ColumnTransformer`
- **Balance de clases:** `class_weight='balanced'`
- **Split:** 75% entrenamiento / 25% prueba (estratificado)
- **Persistencia:** `joblib` → `model.pkl`

---

## 🔧 Dependencias Principales

```
dash==2.17.1
dash-bootstrap-components==1.6.0
plotly==5.22.0
pandas==2.2.2
scikit-learn==1.5.0
numpy==1.26.4
joblib==1.4.2
```

---

## 📝 Notas

- Los datos son **sintéticos** y generados con fines educativos.
- El modelo NO debe usarse para decisiones reales de talento humano sin validación adicional.
- Para producción, considera usar `gunicorn`: `gunicorn app:server`
