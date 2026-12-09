import pandas as pd


def calculate_expiry_risk(df, warning_days=180, as_of_date=None):
    """
    Identify expired and soon-to-expire medicines.
    All calculations use simulated inventory data.
    """

    required_columns = [
        "facility",
        "medicine",
        "current_stock",
        "expiry_date"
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

    # Determine the date used for analysis
    if as_of_date is None:
        today = pd.Timestamp.today().normalize()
    else:
        today = pd.Timestamp(as_of_date).normalize()

    # Convert expiry dates
    result["expiry_date"] = pd.to_datetime(
        result["expiry_date"],
        errors="raise"
    )

    # Calculate remaining shelf life
    result["days_to_expiry"] = (
        result["expiry_date"] - today
    ).dt.days

    # Classify expiry risk
    result["expiry_status"] = result["days_to_expiry"].apply(
        lambda days: "Expired"
        if days < 0
        else "Expiring Soon"
        if days <= warning_days
        else "Within Shelf Life"
    )

    return result
