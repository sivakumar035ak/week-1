"""
Expense Data Cleaning & Exploratory Analysis

This beginner-friendly script cleans expenses.csv and creates:
- clean.csv: the cleaned data
- category_totals.csv: total spending by category
- expense_chart.png: a bar chart of category totals
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# Input and output file names
INPUT_FILE = "expenses.csv"
CLEAN_FILE = "clean.csv"
TOTALS_FILE = "category_totals.csv"
CHART_FILE = "expense_chart.png"


def clean_expense_data(data):
    """Remove duplicate rows and fill missing values in a simple, clear way."""
    # Keep only the first copy of repeated records
    cleaned = data.drop_duplicates().copy()

    # Make sure the amount column is numeric.
    cleaned["amount"] = pd.to_numeric(cleaned["amount"], errors="coerce")

    # Fill missing categories with Unknown and missing dates/descriptions with text.
    cleaned["category"] = cleaned["category"].fillna("Unknown")
    cleaned["category"] = cleaned["category"].replace("", "Unknown")
    cleaned["description"] = cleaned["description"].fillna("No description")
    cleaned["description"] = cleaned["description"].replace("", "No description")
    cleaned["date"] = cleaned["date"].fillna("Unknown")
    cleaned["date"] = cleaned["date"].replace("", "Unknown")

    # Replace missing amounts with the median amount using NumPy.
    valid_amounts = cleaned["amount"].dropna()
    if len(valid_amounts) > 0:
        median_amount = np.median(valid_amounts.to_numpy())
        cleaned["amount"] = cleaned["amount"].fillna(median_amount)

    return cleaned


def main():
    # Read the fictional expense data
    expenses = pd.read_csv(INPUT_FILE)

    print("Starting row count:", len(expenses))

    # Clean the data
    clean_data = clean_expense_data(expenses)

    print("Rows after removing duplicates:", len(clean_data))
    print("Missing values remaining:")
    print(clean_data.isna().sum())

    # Calculate category totals
    category_totals = (
        clean_data.groupby("category", as_index=False)["amount"]
        .sum()
        .sort_values("amount", ascending=False)
    )

    # Save cleaned data and category totals
    clean_data.to_csv(CLEAN_FILE, index=False)
    category_totals.to_csv(TOTALS_FILE, index=False)

    # Create a labelled bar chart
    plt.figure(figsize=(10, 6))
    bars = plt.bar(category_totals["category"], category_totals["amount"])

    plt.title("Expense Totals by Category")
    plt.xlabel("Category")
    plt.ylabel("Total Expense")
    plt.xticks(rotation=45, ha="right")

    # Add a value label above each bar
    for bar, total in zip(bars, category_totals["amount"]):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"${total:.2f}",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    plt.tight_layout()
    plt.savefig(CHART_FILE, dpi=150)
    plt.close()

    print("\nCategory totals:")
    print(category_totals.to_string(index=False))
    print("\nFiles created:")
    print("-", CLEAN_FILE)
    print("-", TOTALS_FILE)
    print("-", CHART_FILE)


if __name__ == "__main__":
    main()
