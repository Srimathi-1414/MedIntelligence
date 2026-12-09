import pandas as pd


def recommend_redistribution(df, safety_buffer_days=7, as_of_date=None):
    """
    Identify potential medicine redistribution opportunities
    using simulated inventory data.
    """

    required_columns = [
        "facility",
        "medicine",
        "current_stock",
        "daily_consumption",
        "incoming_stock",
        "lead_time_days",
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

    data = df.copy()

    if as_of_date is None:
        today = pd.Timestamp.today().normalize()
    else:
        today = pd.Timestamp(as_of_date).normalize()

    data["expiry_date"] = pd.to_datetime(
        data["expiry_date"],
        errors="raise"
    )

    recommendations = []

    for medicine, group in data.groupby("medicine"):

        donors = []
        recipients = []

        for _, row in group.iterrows():

            stock = float(row["current_stock"])
            consumption = float(row["daily_consumption"])
            incoming = float(row["incoming_stock"])
            lead_time = float(row["lead_time_days"])

            if stock < 0 or incoming < 0:
                raise ValueError("Stock values cannot be negative.")

            if consumption <= 0:
                raise ValueError("Daily consumption must be positive.")

            # Preserve donor's expected demand and safety buffer
            reserve = consumption * (
                lead_time + safety_buffer_days
            )

            surplus = max(0, stock - reserve)

            # Estimate recipient's requirement
            target = consumption * (
                lead_time + safety_buffer_days
            )

            shortage = max(0, target - stock - incoming)

            # Exclude expired or nearly expired donor stock
            expiry_remaining = (
                row["expiry_date"] - today
            ).days

            if surplus > 0 and expiry_remaining > 7:
                donors.append({
                    "facility": row["facility"],
                    "surplus": surplus
                })

            if shortage > 0:
                recipients.append({
                    "facility": row["facility"],
                    "shortage": shortage
                })

        for recipient in recipients:
            for donor in donors:

                if donor["surplus"] <= 0:
                    continue

                if recipient["shortage"] <= 0:
                    continue

                if donor["facility"] == recipient["facility"]:
                    continue

                quantity = min(
                    donor["surplus"],
                    recipient["shortage"]
                )

                recommendations.append({
                    "medicine": medicine,
                    "donor_facility": donor["facility"],
                    "recipient_facility": recipient["facility"],
                    "suggested_quantity": round(quantity, 1),
                    "status": "Potential Transfer"
                })

                donor["surplus"] -= quantity
                recipient["shortage"] -= quantity

    return pd.DataFrame(recommendations)
