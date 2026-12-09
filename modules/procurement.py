import pandas as pd


def calculate_procurement_needs(df, safety_buffer_days=7):
    """
    Calculate preliminary medicine procurement quantities.
    Uses simulated inventory and consumption data.
    """

    required_columns = [
        "facility",
        "medicine",
        "current_stock",
        "daily_consumption",
        "incoming_stock",
        "lead_time_days"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    result = df.copy()

    numeric_columns = [
        "current_stock",
        "daily_consumption",
        "incoming_stock",
        "lead_time_days"
    ]

    for column in numeric_columns:
        result[column] = pd.to_numeric(
            result[column],
            errors="raise"
        )

    if (result["current_stock"] < 0).any():
        raise ValueError("Current stock cannot be negative.")

    if (result["incoming_stock"] < 0).any():
        raise ValueError("Incoming stock cannot be negative.")

    if (result["daily_consumption"] <= 0).any():
        raise ValueError("Daily consumption must be positive.")

    if (result["lead_time_days"] < 0).any():
        raise ValueError("Lead time cannot be negative.")

    if safety_buffer_days < 0:
        raise ValueError("Safety buffer cannot be negative.")

    # Calculate target inventory
    result["target_stock"] = (
        result["daily_consumption"] *
        (result["lead_time_days"] + safety_buffer_days)
    ).round(1)

    # Calculate preliminary purchase quantity
    result["suggested_purchase"] = (
        result["target_stock"]
        - result["current_stock"]
        - result["incoming_stock"]
    ).clip(lower=0).round(1)

    result["procurement_status"] = result[
        "suggested_purchase"
    ].apply(
        lambda quantity: "Purchase Recommended"
        if quantity > 0
        else "Sufficient Inventory"
    )

    return result
