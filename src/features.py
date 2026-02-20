# src/features.py
import numpy as np
import pandas as pd

def filter_team_matches(df: pd.DataFrame, team: str = "Corinthians") -> pd.DataFrame:
    data = df[(df["home_team"] == team) | (df["away_team"] == team)].copy()
    data = data.sort_values("date").reset_index(drop=True)
    return data

def compute_result(row: pd.Series, team: str = "Corinthians") -> str:
    if row["home_team"] == team:
        return "V" if row["home_goals"] > row["away_goals"] else "E" if row["home_goals"] == row["away_goals"] else "D"
    else:
        return "V" if row["away_goals"] > row["home_goals"] else "E" if row["away_goals"] == row["home_goals"] else "D"

def add_basic_columns(df: pd.DataFrame, team: str = "Corinthians") -> pd.DataFrame:
    data = df.copy()
    data["resultado"] = data.apply(lambda r: compute_result(r, team), axis=1)
    data["home"] = (data["home_team"] == team).astype(int)
    return data

def generate_rolling_features(df: pd.DataFrame, window: int, team: str = "Corinthians") -> pd.DataFrame:
    data = df.copy()

    data["gols_pro"] = np.where(data["home_team"] == team, data["home_goals"], data["away_goals"])
    data["gols_contra"] = np.where(data["home_team"] == team, data["away_goals"], data["home_goals"])

    score_map = {"V": 3, "E": 1, "D": 0}
    data["pontos"] = data["resultado"].map(score_map)

    # shift(1) para evitar vazamento de dados
    data[f"media_gols_pro_{window}"] = data["gols_pro"].shift(1).rolling(window).mean()
    data[f"media_gols_contra_{window}"] = data["gols_contra"].shift(1).rolling(window).mean()
    data[f"media_pontos_{window}"] = data["pontos"].shift(1).rolling(window).mean()

    return data