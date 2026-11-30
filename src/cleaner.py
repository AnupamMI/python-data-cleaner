"""Core cleaning functions for the Smart CSV Data Cleaner."""
import pandas as pd


def load_csv(path: str) -> pd.DataFrame:
    """Read a CSV file into a DataFrame."""
    return pd.read_csv(path)


def validate_columns(df: pd.DataFrame, required: list[str]) -> None:
    """Raise an error if any required column is missing."""
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")


def coerce_numeric(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """Force the given columns to numbers; unparseable values become NaN."""
    df = df.copy()
    for col in columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def remove_duplicates(df: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """Drop exact duplicate rows. Returns (clean_df, number_removed)."""
    before = len(df)
    df = df.drop_duplicates().copy()
    return df, before - len(df)


def fill_missing(df, numeric_strategy="median", text_fill="Unknown"):
    """Fill numeric gaps with median/mean and text gaps with a placeholder."""
    df = df.copy()

    for col in df.select_dtypes(include="number").columns:
        if df[col].isna().any():
            filler = df[col].median() if numeric_strategy == "median" else df[col].mean()
            df[col] = df[col].fillna(filler)

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].fillna(text_fill)

    return df


def summarize(df: pd.DataFrame) -> dict:
    """Return a small data-quality report."""
    return {
        "rows": int(len(df)),
        "columns": int(len(df.columns)),
        "missing_values": int(df.isna().sum().sum()),
        "duplicates": int(df.duplicated().sum()),
        "numeric_summary": df.describe().round(2).to_dict(),
    }


def save_csv(df: pd.DataFrame, path: str) -> None:
    """Write the cleaned data to a new CSV."""
    df.to_csv(path, index=False)
