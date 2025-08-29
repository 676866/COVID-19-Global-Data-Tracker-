
from typing import List, Optional
import pandas as pd
import matplotlib.pyplot as plt

def line_over_time(df: pd.DataFrame, countries: List[str], y: str, title: Optional[str] = None):
    subset = df[df["location"].isin(countries)].copy()
    subset = subset.sort_values(["location", "date"])
    plt.figure(figsize=(10,5))
    for loc, g in subset.groupby("location"):
        plt.plot(g["date"], g[y], label=loc)
    plt.title(title or f"{y} over time")
    plt.xlabel("Date")
    plt.ylabel(y.replace("_", " ").title())
    plt.legend()
    plt.tight_layout()
    plt.show()

def bar_top_countries(df_latest: pd.DataFrame, y: str, top_n: int = 10, title: Optional[str] = None):

    df_top = df_latest.sort_values(y, ascending=False).head(top_n)
    plt.figure(figsize=(10,5))
    plt.bar(df_top["location"], df_top[y])
    plt.title(title or f"Top {top_n} countries by {y}")
    plt.xticks(rotation=45, ha="right")
    plt.ylabel(y.replace("_", " ").title())
    plt.tight_layout()
    plt.show()
