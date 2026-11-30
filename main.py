from src.cleaner import (
    load_csv, validate_columns, coerce_numeric,
    remove_duplicates, fill_missing, summarize, save_csv,
)

REQUIRED_COLUMNS = ["id", "name", "email", "age", "city"]
NUMERIC_COLUMNS = ["age"]


def run(input_path="data/sample.csv", output_path="data/cleaned.csv"):
    df = load_csv(input_path)
    print(f"Loaded {len(df)} rows")

    validate_columns(df, REQUIRED_COLUMNS)
    df = coerce_numeric(df, NUMERIC_COLUMNS)

    df, removed = remove_duplicates(df)
    print(f"Removed {removed} duplicate row(s)")

    df = fill_missing(df, numeric_strategy="median", text_fill="Unknown")
    save_csv(df, output_path)
    print(f"Saved cleaned data -> {output_path}")

    report = summarize(df)
    print(f"Rows: {report['rows']}  Missing: {report['missing_values']}  "
          f"Duplicates: {report['duplicates']}")
    return df


if __name__ == "__main__":
    run()
