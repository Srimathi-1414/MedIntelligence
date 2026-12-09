import pandas as pd


def calculate_stockout_risk(df):
    """
    Calculate stock coverage and preliminary
    replenishment risk for each medicine.
    """

    required_columns = [
        "facility",
        "medicine",
        "current_stock",
        "daily_consumption",
        "lead_time_days"
    ]

    # Validate required columns
    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    result = df.copy()

    # Convert numeric columns
    numeric_columns = [
        "current_stock",
        "daily_consumption",
        "lead_time_days"
    ]

    for column in numeric_columns:
        result[column] = pd.to_numeric(
            result[column],
            errors="raise"
        )

    # Validate inventory values
    if (result["current_stock"] < 0).any():
        raise ValueError("Current stock cannot be negative.")

    if (result["daily_consumption"] <= 0).any():
        raise ValueError("Daily consumption must be greater than zero.")

    if (result["lead_time_days"] < 0).any():
        raise ValueError("Lead time cannot be negative.")

    # Calculate days of stock
    result["days_of_stock"] = (
        result["current_stock"] /
        result["daily_consumption"]
    ).round(1)

    # Identify replenishment risk
    result["inventory_status"] = result.apply(
        lambda row: "Replenishment Attention"
        if row["days_of_stock"] <= row["lead_time_days"]
        else "Sufficient for Lead Time",
        axis=1
    )

    return result
