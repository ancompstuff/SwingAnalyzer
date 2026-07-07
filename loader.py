"""
loader.py

Purpose
-------
Read a WINFUT CSV exported from Nelogica Scalper Pro and return
a clean pandas DataFrame ready for analysis.

This module does NOT perform any swing analysis.
It only loads and cleans the data.
"""

import pandas as pd


def load_data(filename):
    """
    Load a WINFUT CSV file.

    Parameters
    ----------
    filename : str
        Path to the CSV file.

    Returns
    -------
    pandas.DataFrame
        Clean dataframe sorted by date/time.
    """

    # Read the CSV.
    # sep=None tells pandas to automatically detect whether
    # the file uses commas or semicolons.
    # df = pd.read_csv(filename, sep=None, engine="python")

    df = pd.read_csv(
        filename,
        sep=None,
        engine="python",
        encoding="cp1252"
    )


    # Rename common Portuguese column names to English.
    column_map = {
        "Data": "Date",
        "Hora": "Time",
        "Abertura": "Open",
        "Máximo": "High",
        "Maximo": "High",
        "Mínimo": "Low",
        "Minimo": "Low",
        "Fechamento": "Close",
        "Volume": "Volume",
        "Quantidade": "Quantity"
    }

    df.rename(columns=column_map, inplace=True)

    # Convert price columns into numbers.
    price_columns = ["Open", "High", "Low", "Close"]

    for column in price_columns:
        df[column] = (
            df[column]
            .astype(str)
            .str.replace(".", "", regex=False)     # Remove thousands separator
            .str.replace(",", ".", regex=False)    # Decimal comma -> decimal point
        )

        df[column] = pd.to_numeric(df[column])

    # Build a proper datetime column.
    df["DateTime"] = pd.to_datetime(
        df["Date"].astype(str) + " " + df["Time"].astype(str),
        dayfirst=True
    )

    # Sort oldest first.
    df.sort_values("DateTime", inplace=True)


    # Reset row numbers.
    df.reset_index(drop=True, inplace=True)

    return df