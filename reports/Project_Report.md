# RetailSense360 Project Report

## 1. Report Information

- Project: RetailSense360
- Report Type: Client/Management Analytics Report
- Prepared For: Business Stakeholders, Client Manager, Analytics Lead
- Prepared By: Data Analytics Team
- Report Date: 2026-03-24
- Data Sources:
  - `data/processed/cleaned_data.csv`
  - `data/processed/rfm_output.csv`
  - `reports/sqlquries.sql`
  - `Dashboard/Retail Sense 360 Dashboard.pbix`

## 2. Executive Summary

RetailSense360 analyzes retail purchase behavior to support revenue growth, customer segmentation, and targeted retention strategy. The current dataset contains **3,863 transactions/customers** with total revenue of **$230,629** and average order value of **$59.70**.

Key signals from this analysis:

- Revenue is concentrated in **Clothing** and **Accessories** categories.
- **Non-subscribers** currently contribute the majority of revenue.
- **Discount/promo usage is high (42.45%)**, indicating pricing sensitivity.
- RFM + clustering identifies four customer behavior groups for differentiated targeting.

Business implication: the highest impact opportunity is to convert high-value non-subscribers and optimize category-level merchandising with segment-specific offers.

## 3. Business Objectives and Management Questions

### Objectives

- Improve customer retention and repeat purchase value.
- Increase revenue contribution from high-potential segments.
- Optimize campaign ROI (discounts, promos, subscriptions).
- Support decision-making with dashboard-ready KPIs.

### Typical Questions a Client Manager Asks

- Which product categories and items drive most revenue?
- Who are our most valuable customers and which segment should we prioritize?
- Are discounts and promos improving revenue quality or eroding margin?
- Which channels (shipping, payment, season) influence spend behavior?
- What actions should be taken in the next 30/60/90 days?

## 4. Data and Methodology

### Data Scope

- Records analyzed: **3,863**
- Distinct customers: **3,863**
- Currency field used: `purchase_amount_(usd)`

### Analytical Methods

- Data preprocessing and feature engineering (`src/data_preprocessing.py`)
- RFM aggregation + KMeans segmentation (`src/rfm_analysis.py`)
- Market basket rules via Apriori (`src/market_basket.py`)
- LTV model training with Random Forest (`src/ltv_model.py`)
- SQL-based business querying (`reports/sqlquries.sql`)
- Dashboard storytelling in Power BI (`Dashboard/*.pbix`)

## 5. KPI Snapshot (Current State)

| KPI | Value |
|---|---:|
| Total Revenue | $230,629 |
| Total Records | 3,863 |
| Distinct Customers | 3,863 |
| Average Order Value | $59.70 |
| Median Order Value | $60.00 |
| Avg Previous Purchases | 25.34 |
| Discount Usage Rate | 42.45% |
| Promo Code Usage Rate | 42.45% |

## 6. Key Findings

### 6.1 Revenue Concentration

- Top category by revenue: **Clothing ($102,968)**
- Second: **Accessories ($73,480)**
- Third: **Footwear ($35,778)**

Insight: category prioritization should focus on Clothing + Accessories for near-term revenue lift.

### 6.2 Top Products (Revenue)

1. Blouse: $10,296
2. Shirt: $10,235
3. Dress: $10,200
4. Jewelry: $9,962
5. Pants: $9,925

Insight: top items should receive optimized inventory planning, pricing tests, and cross-sell bundles.

### 6.3 Segment and Subscription Behavior

- Non-subscribers: 2,830 customers, $169,252 revenue, avg spend $59.81
- Subscribers: 1,033 customers, $61,377 revenue, avg spend $59.42

Insight: subscribers are currently fewer and not outspending non-subscribers; subscription value proposition likely needs redesign.

### 6.4 RFM Cluster Distribution

- Cluster 0: 1,752 customers
- Cluster 1: 1,546 customers
- Cluster 2: 243 customers
- Cluster 3: 322 customers

Insight: smaller clusters (2 and 3) likely represent high-opportunity niche behaviors and should receive tailored campaigns.

### 6.5 Seasonal and Operational Signals

- Highest seasonal revenue: **Fall ($59,620)**, then Winter ($58,035)
- Highest average spend by shipping type: **2-Day Shipping ($60.59)**

Insight: fall/winter merchandising and fast-shipping upsell bundles can support conversion.

## 7. Strategic Recommendations (Industry Standard)

### Priority 1: Segment-Led CRM Strategy

- Map each RFM cluster to a campaign objective:
  - High-value retention
  - Growth conversion
  - Reactivation
  - Price-sensitive promotion
- Define personalized cadence and message per segment.

### Priority 2: Subscription Conversion Program

- Target high-spend non-subscribers with:
  - First-cycle subscription incentives
  - Category-specific exclusive offers
  - Shipping/returns benefits

### Priority 3: Margin-Aware Promotions

- Maintain discounting for responsive segments only.
- Shift from blanket discounts to targeted, item/category-level offers.
- Add profit guardrails to campaign approvals.

### Priority 4: Merchandising and Assortment Focus

- Protect availability of top 5 items and top 2 categories.
- Use market-basket outputs to create bundle recommendations in channels.

## 8. 30/60/90 Day Action Plan

### 30 Days

- Finalize KPI definitions and dashboard ownership.
- Publish segment taxonomy and campaign rules.
- Validate LTV model features and baseline performance.

### 60 Days

- Launch A/B test for subscription conversion.
- Roll out category-specific promotion strategy.
- Track lift by cluster and campaign channel.

### 90 Days

- Compare pre/post conversion, retention, and repeat purchase.
- Recalibrate model thresholds and campaign budgets.
- Present executive review with ROI and next-quarter roadmap.

## 9. Governance, Risks, and Controls

- Data quality checks before each refresh (nulls, duplicates, schema drift)
- Versioned model artifacts under `models/`
- SQL query review and metric definition lock for dashboard consistency
- Access control for database credentials via `.env` and secure secret management

## 10. Next Reporting Pack for Client Manager

For monthly governance, include:

- KPI trend dashboard (revenue, AOV, repeat rate, subscription conversion)
- Segment movement report (cluster migration month-over-month)
- Campaign performance (lift, cost, ROI, margin impact)
- Category and product performance variance analysis
- Executive decisions requested for next cycle

## 11. Appendix

- SQL analysis file: `reports/sqlquries.sql`
- Dashboard file: `Dashboard/Retail Sense 360 Dashboard.pbix`
- Core scripts: `src/`
- Notebook analysis flow: `notebooks/`
