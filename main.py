import requests
import pandas as pd
from pathlib import Path


URL = "https://api.frankfurter.dev/v1/latest"


def get_rates():
    response = requests.get(URL, timeout=10)

    data = response.json()

    result = []

    for currency in data["rates"]:
        result.append({
            "currency": currency,
            "rate": data["rates"][currency],
            "date": data["date"]
        })

    return pd.DataFrame(result)


def save_csv(df):
    Path("output").mkdir(exist_ok=True)

    df.to_csv(
        "output/currency.csv",
        index=False
    )


def main():
    try:
        print("Getting exchange rates...")

        df = get_rates()

        save_csv(df)

        print("Saved: output/currency.csv")
    except Exception as error:
        print(f"Error: {error}")


if __name__ == '__main__':
    main()
























