"""
Model Training, Hyperparameter Tuning, K-Means Clustering & Persistence (.pkl via joblib).
Aligned with ITA202 (Bài 3, Bài 5, Bài 6, Bài 7, Bài 8).
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Tuple

import joblib
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GridSearchCV, TimeSeriesSplit
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeRegressor

from src.preprocessing import FULL_FEATURES, FUNDAMENTAL_FEATURES, TARGET_COL

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_PATH = PROJECT_ROOT / "data" / "processed" / "hose_banks_clean.csv"
MODELS_DIR = PROJECT_ROOT / "models"
RANDOM_STATE = 42


def eval_regression(y_true: np.ndarray, y_pred: np.ndarray) -> Dict[str, float]:
    """Compute MAE, MSE, RMSE, R2, and MAPE (%)."""
    mae = float(mean_absolute_error(y_true, y_pred))
    mse = float(mean_squared_error(y_true, y_pred))
    rmse = float(np.sqrt(mse))
    r2 = float(r2_score(y_true, y_pred))
    mape = float(np.mean(np.abs((y_true - y_pred) / np.clip(np.abs(y_true), 1e-6, None))) * 100.0)
    return {"MAE": round(mae, 2), "MSE": round(mse, 2), "RMSE": round(rmse, 2), "R2": round(r2, 4), "MAPE_pct": round(mape, 2)}


def build_pipeline(estimator: Any, scale: bool = True) -> Pipeline:
    """Wrap estimator in an sklearn Pipeline to strictly prevent Data Leakage (Bài 2 & Bài 6)."""
    steps: List[Tuple[str, Any]] = [("imputer", SimpleImputer(strategy="median"))]
    if scale:
        steps.append(("scaler", StandardScaler()))
    steps.append(("model", estimator))
    return Pipeline(steps)


def train_and_compare_suite(
    df: pd.DataFrame,
    feature_cols: List[str],
    suite_name: str,
) -> Tuple[pd.DataFrame, Dict[str, Pipeline], Dict[str, Any]]:
    """
    Train Linear Regression (Baseline), Ridge (L2), KNN, Decision Tree, and Random Forest
    on chronological Train set, tune with TimeSeriesSplit GridSearchCV, and evaluate on Train & Test.
    """
    train_df = df[df["split"] == "train"].copy()
    test_df = df[df["split"] == "test"].copy()

    X_train, y_train = train_df[feature_cols], train_df[TARGET_COL].values
    X_test, y_test = test_df[feature_cols], test_df[TARGET_COL].values

    tscv = TimeSeriesSplit(n_splits=5)

    candidates: Dict[str, Tuple[Pipeline, Dict[str, Any]]] = {
        "Linear Regression": (
            build_pipeline(LinearRegression(), scale=True),
            {},
        ),
        "Ridge Regression (L2)": (
            build_pipeline(Ridge(random_state=RANDOM_STATE), scale=True),
            {"model__alpha": [0.1, 1.0, 10.0, 100.0, 500.0]},
        ),
        "KNN Regressor": (
            build_pipeline(KNeighborsRegressor(), scale=True),
            {
                "model__n_neighbors": [5, 11, 21, 35],
                "model__weights": ["uniform", "distance"],
                "model__metric": ["euclidean", "manhattan"],
            },
        ),
        "Decision Tree": (
            build_pipeline(DecisionTreeRegressor(random_state=RANDOM_STATE), scale=False),
            {
                "model__max_depth": [4, 6, 8, 12],
                "model__min_samples_leaf": [10, 30, 50],
            },
        ),
        "Random Forest": (
            build_pipeline(
                RandomForestRegressor(random_state=RANDOM_STATE, n_jobs=-1), scale=False
            ),
            {
                "model__n_estimators": [100, 200],
                "model__max_depth": [6, 10, 14],
                "model__min_samples_leaf": [10, 25],
            },
        ),
    }

    rows: List[Dict[str, Any]] = []
    fitted_models: Dict[str, Pipeline] = {}
    best_params_map: Dict[str, Any] = {}

    print(f"\n=== Training & Tuning Suite: {suite_name} ({len(feature_cols)} features) ===")
    for name, (pipe, param_grid) in candidates.items():
        if param_grid:
            gs = GridSearchCV(
                pipe,
                param_grid=param_grid,
                cv=tscv,
                scoring="neg_root_mean_squared_error",
                n_jobs=-1,
            )
            gs.fit(X_train, y_train)
            best_est = gs.best_estimator_
            best_params_map[name] = gs.best_params_
        else:
            pipe.fit(X_train, y_train)
            best_est = pipe
            best_params_map[name] = {}

        fitted_models[name] = best_est

        m_train = eval_regression(y_train, best_est.predict(X_train))
        m_test = eval_regression(y_test, best_est.predict(X_test))

        rows.append(
            {
                "Model": name,
                "Train_RMSE": m_train["RMSE"],
                "Train_R2": m_train["R2"],
                "Test_MAE": m_test["MAE"],
                "Test_RMSE": m_test["RMSE"],
                "Test_R2": m_test["R2"],
                "Test_MAPE_pct": m_test["MAPE_pct"],
                "Overfit_Gap_R2": round(m_train["R2"] - m_test["R2"], 4),
            }
        )
        print(
            f"  {name:22s} | Train R2={m_train['R2']:.4f} | "
            f"Test R2={m_test['R2']:.4f}, RMSE={m_test['RMSE']:,.0f}, MAE={m_test['MAE']:,.0f}"
        )

    results_df = pd.DataFrame(rows).sort_values("Test_RMSE").reset_index(drop=True)
    return results_df, fitted_models, best_params_map


def run_kmeans_bank_clustering(df: pd.DataFrame, n_clusters: int = 3) -> Tuple[pd.DataFrame, Dict[int, float], Pipeline]:
    """
    Cluster the 18 HOSE banks by risk-return and fundamental profile (Bài 5 extension).
    Computes Elbow curve (inertia for K=2..7) and fits K-Means (k-means++, random_state=42).
    """
    summary = (
        df.groupby(["symbol", "short_name", "tier"])
        .agg(
            annual_return_pct=("daily_return_pct", lambda s: float(s.mean() * 252)),
            annual_volatility_pct=("daily_return_pct", lambda s: float(s.std() * np.sqrt(252))),
            avg_roe_pct=("roe_pct", "mean"),
            latest_close=("close", "last"),
            latest_bvps=("bvps", "last"),
        )
        .reset_index()
    )
    summary["latest_pb"] = summary["latest_close"] / summary["latest_bvps"].replace(0, np.nan)

    cluster_feats = ["annual_return_pct", "annual_volatility_pct", "avg_roe_pct", "latest_pb"]
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(summary[cluster_feats].fillna(summary[cluster_feats].median()))

    elbow_inertias: Dict[int, float] = {}
    for k in range(2, 8):
        km = KMeans(n_clusters=k, init="k-means++", n_init=10, random_state=RANDOM_STATE)
        km.fit(X_scaled)
        elbow_inertias[k] = round(float(km.inertia_), 2)

    km_pipe = Pipeline(
        [
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            ("kmeans", KMeans(n_clusters=n_clusters, init="k-means++", n_init=10, random_state=RANDOM_STATE)),
        ]
    )
    summary["cluster_id"] = km_pipe.fit_predict(summary[cluster_feats])

    # Name clusters intuitively by average volatility & return
    cluster_stats = summary.groupby("cluster_id")[["annual_return_pct", "annual_volatility_pct", "avg_roe_pct"]].mean()
    order = cluster_stats.sort_values("annual_volatility_pct").index.tolist()
    label_names = {
        order[0]: "Phòng thủ & Ổn định",
        order[1]: "Tăng trưởng Cân bằng",
        order[2]: "Biến động cao & Tấn công",
    }
    summary["cluster_label"] = summary["cluster_id"].map(label_names)
    return summary, elbow_inertias, km_pipe


def train_all_and_save() -> Dict[str, Any]:
    """Train both model suites + K-Means, save .pkl artifacts and evaluation metadata."""
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(PROCESSED_PATH)

    # 1. Fundamental Valuation Suite (for Fair Value estimation & Web App)
    val_df, val_models, val_params = train_and_compare_suite(
        df, FUNDAMENTAL_FEATURES, "Fundamental Fair Value"
    )
    best_val_name = val_df.iloc[0]["Model"]

    # 2. Full Feature Suite (Fundamental + Technical for Assignment Lab 2-8)
    full_df, full_models, full_params = train_and_compare_suite(
        df, FULL_FEATURES, "Full Forecast (Fundamental + Technical)"
    )
    best_full_name = full_df.iloc[0]["Model"]

    # 3. K-Means Bank Clustering
    cluster_df, elbow_inertias, km_pipe = run_kmeans_bank_clustering(df, n_clusters=3)

    # Save models as .pkl using joblib (exact ITA202 Bài 7 & 8 standard)
    joblib.dump(val_models[best_val_name], MODELS_DIR / "valuation_model.pkl")
    joblib.dump(val_models["Random Forest"], MODELS_DIR / "valuation_rf_model.pkl")
    joblib.dump(full_models["Linear Regression"], MODELS_DIR / "baseline_linear.pkl")
    joblib.dump(full_models[best_full_name], MODELS_DIR / "forecast_model.pkl")
    joblib.dump(full_models["Random Forest"], MODELS_DIR / "forecast_rf_model.pkl")
    joblib.dump(km_pipe, MODELS_DIR / "kmeans_banks.pkl")

    # Save comparison tables & metadata
    val_df.to_csv(MODELS_DIR / "valuation_comparison.csv", index=False)
    full_df.to_csv(MODELS_DIR / "forecast_comparison.csv", index=False)
    cluster_df.to_csv(MODELS_DIR / "bank_clusters.csv", index=False)

    meta = {
        "best_valuation_model": best_val_name,
        "best_forecast_model": best_full_name,
        "fundamental_features": FUNDAMENTAL_FEATURES,
        "full_features": FULL_FEATURES,
        "valuation_best_params": val_params,
        "forecast_best_params": full_params,
        "kmeans_elbow_inertias": elbow_inertias,
    }
    with open(MODELS_DIR / "model_metadata.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2, ensure_ascii=False)

    print(f"\nSaved best valuation model ({best_val_name}) -> models/valuation_model.pkl")
    print(f"Saved best forecast model ({best_full_name})   -> models/forecast_model.pkl")
    print("Saved K-Means clusters -> models/bank_clusters.csv")
    return meta


if __name__ == "__main__":
    train_all_and_save()
