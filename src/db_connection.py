import os
from pathlib import Path
from urllib.parse import quote_plus

import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")


def get_engine():
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT")
    db = os.getenv("DB_NAME")

    missing = [
        key for key, value in {
            "DB_USER": user,
            "DB_PASSWORD": password,
            "DB_HOST": host,
            "DB_PORT": port,
            "DB_NAME": db,
        }.items() if not value
    ]
    if missing:
        raise ValueError(f"Missing required environment variables: {missing}")

    encoded_password = quote_plus(password)
    engine = create_engine(
        f"postgresql+psycopg2://{user}:{encoded_password}@{host}:{port}/{db}"
    )
    return engine


def upload_cleaned_data_to_postgres(
    csv_path=None,
    table_name="cleaned_data",
    schema="public",
    if_exists="replace",
):
    default_path = PROJECT_ROOT / "data" / "processed" / "cleaned_data.csv"
    path = Path(csv_path) if csv_path else default_path
    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {path.resolve()}")

    df = pd.read_csv(path)
    engine = get_engine()

    with engine.begin() as connection:
        df.to_sql(
            table_name,
            con=connection,
            schema=schema,
            if_exists=if_exists,
            index=False,
            method="multi",
        )

        row_count = connection.execute(
            text(f'SELECT COUNT(*) FROM "{schema}"."{table_name}"')
        ).scalar_one()

    print(
        f"Uploaded {len(df)} rows and {len(df.columns)} columns "
        f"to table '{schema}.{table_name}' from '{path.as_posix()}'. "
        f"Current row count: {row_count}."
    )


if __name__ == "__main__":
    upload_cleaned_data_to_postgres()
