# src/utils.py
import pandas as pd

def load_and_clean_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)

    df.columns = df.columns.str.lower().str.strip().str.replace(" ", "_")
    df = df.loc[:, ~df.columns.str.contains(r"^unnamed")].copy()

    df = df.rename(columns={
        "casa": "home_team",
        "fora": "away_team",
        "gol_casa": "home_goals",
        "gol_fora": "away_goals",
        "rodada": "round",
        "data": "date"
    })

    # seu dataset está tipo "2024/08/25 20:00"
    df["date"] = pd.to_datetime(df["date"], format="%Y/%m/%d %H:%M", errors="coerce")
    return df