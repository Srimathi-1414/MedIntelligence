def generate_decision_insights(
    stockout_df,
    expiry_df,
    redistribution_df,
    procurement_df
):
    """
    Generate rule-based decision insights.
    Adjust procurement recommendations for proposed transfers.
    """

    insights = []

    # 1. Stockout insights
    risky = stockout_df[
        stockout_df["inventory_status"] == "Replenishment Attention"
    ]

    for _, row in risky.iterrows():
        insights.append(
            f"STOCKOUT RISK: {row['facility']} may face a shortage "
            f"of {row['medicine']}. Estimated stock coverage: "
            f"{row['days_of_stock']} days."
        )

    # 2. Expiry insights
    expiring = expiry_df[
        expiry_df["expiry_status"].isin(
            ["Expired", "Expiring Soon"]
        )
    ]

    for _, row in expiring.iterrows():
        insights.append(
            f"EXPIRY ALERT: {row['medicine']} at {row['facility']} "
            f"has status: {row['expiry_status']}."
        )

    # 3. Redistribution insights
    for _, row in redistribution_df.iterrows():
        insights.append(
            f"REDISTRIBUTION: Review a potential transfer of "
            f"{row['suggested_quantity']} units of {row['medicine']} "
            f"from {row['donor_facility']} to "
            f"{row['recipient_facility']}."
        )

    # 4. Adjust procurement based on proposed transfers
    for _, row in procurement_df.iterrows():

        required_purchase = float(row["suggested_purchase"])

        if required_purchase <= 0:
            continue

        transfer_quantity = 0

        if not redistribution_df.empty:
            matching_transfers = redistribution_df[
                (redistribution_df["medicine"] == row["medicine"]) &
                (redistribution_df["recipient_facility"] == row["facility"])
            ]

            transfer_quantity = matching_transfers[
                "suggested_quantity"
            ].sum()

        remaining_purchase = max(
            0,
            required_purchase - transfer_quantity
        )

        if transfer_quantity > 0:
            insights.append(
                f"PROCUREMENT REVIEW: {row['facility']} needs "
                f"{required_purchase:g} units of {row['medicine']} "
                f"before considering transfers. Proposed transfer: "
                f"{transfer_quantity:g} units. Remaining purchase "
                f"if transfer is approved: {remaining_purchase:g} units."
            )
        else:
            insights.append(
                f"PROCUREMENT: Review a purchase of "
                f"{required_purchase:g} units of {row['medicine']} "
                f"for {row['facility']}."
            )

    if not insights:
        insights.append(
            "No immediate inventory concerns detected."
        )

    insights.append(
        "IMPORTANT: Proposed transfers are not approved transfers. "
        "Verify availability, expiry, transportation and authorisation "
        "before adjusting actual procurement."
    )

    return insights
