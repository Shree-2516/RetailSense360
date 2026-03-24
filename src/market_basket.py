import pandas as pd

_RULE_COLUMNS = [
    "antecedents",
    "consequents",
    "support",
    "confidence",
    "lift",
]


def _empty_rules():
    return pd.DataFrame(columns=_RULE_COLUMNS)


def market_basket(df, min_support=0.01, min_threshold=1.0):
    """
    Build association rules from customer-item purchase data.

    Expected input columns:
    - customer_id
    - item_purchased
    """
    try:
        from mlxtend.frequent_patterns import apriori, association_rules
    except ModuleNotFoundError as exc:
        raise ModuleNotFoundError(
            "Missing dependency 'mlxtend'. Install it with: pip install mlxtend"
        ) from exc

    required_cols = {"customer_id", "item_purchased"}
    missing_cols = [col for col in required_cols if col not in df.columns]
    if missing_cols:
        raise KeyError(
            f"Missing required column(s): {missing_cols}. "
            f"Available columns: {list(df.columns)}"
        )

    clean_df = df.dropna(subset=["customer_id", "item_purchased"])
    if clean_df.empty:
        return _empty_rules()

    basket = pd.crosstab(clean_df["customer_id"], clean_df["item_purchased"]).gt(0)
    if basket.shape[1] < 2:
        return _empty_rules()

    support_candidates = []
    for value in [min_support, 0.01, 0.005, 0.001]:
        if value not in support_candidates:
            support_candidates.append(value)

    frequent_items = pd.DataFrame()
    for support in support_candidates:
        frequent_items = apriori(
            basket, min_support=support, use_colnames=True, max_len=3
        )
        if not frequent_items.empty:
            break

    if frequent_items.empty:
        return _empty_rules()

    rules = association_rules(
        frequent_items, metric="lift", min_threshold=min_threshold
    )
    if rules.empty:
        return _empty_rules()

    # Keep output stable for notebook visualization and CSV export.
    rules = rules[_RULE_COLUMNS].sort_values(by="lift", ascending=False)
    return rules.reset_index(drop=True)
