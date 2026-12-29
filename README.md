# customer_Segmentation
This repository showcases a selection of machine learning projects undertaken to understand and master various ML concepts. Each project reflects commitment to applying theoretical knowledge to practical scenarios, demonstrating proficiency in machine learning techniques and tools.

## 🎥 Demo Video: Predicting Customer Segments

https://github.com/user-attachments/assets/1c981700-b05f-4fb4-bb42-66a7678ba7a8


# 🛍️ Customer Segmentation Project: Behavioral & Demographic Analysis

## 1. Introduction
Customer segmentation is the strategic practice of dividing a company's customer base into distinct sub-groups based on shared demographic, geographic, psychographic, and behavioral attributes. In an era where personalized customer experiences drive long-term retention and revenue growth, treating all customers uniformly results in inefficient marketing spend, poor customer engagement, and high churn rates.

By leveraging **Unsupervised Machine Learning**, specifically **K-Means Clustering**, businesses can identify natural groupings within customer transaction data without pre-existing labels. This project builds an end-to-end customer intelligence solution that discovers high-value segments, models customer behaviors, and delivers targeted business strategies.



## 2. Problem Statement
A modern retail enterprise collects extensive behavioral and demographic data across online and in-store touchpoints. However, the marketing team faces several challenges:
- High marketing customer acquisition costs (CAC) due to generic, untargeted advertising campaigns.
- Inability to systematically identify high-value VIP customers for exclusive retention programs.
- Uncaptured growth opportunities among young, digitally active high spenders.
- Under-engagement of affluent customers who have high purchasing power but low shopping frequency.

**Core Challenge:** How can we segment customers quantitatively based on both their financial profiles (income, spending score) and behavioral engagement (frequency, basket size, digital presence) to maximize return on marketing investments (ROMI) and customer lifetime value (LTV)?


## 3. Objectives
The primary objectives of this project are:
1. **Data Ingestion & Hygiene:** Validate, clean, and explore customer demographic and transactional attributes.
2. **Exploratory Data Analysis (EDA):** Uncover underlying distributions, correlations, and behavioral patterns.
3. **Feature Scaling & Justification:** Demonstrate why standardizing multi-scale features is essential for distance-based clustering.
4. **Optimal Cluster Selection:** Rigorously determine the number of clusters $K$ using both the **Elbow Method (WCSS)** and **Silhouette Score Analysis**.
5. **K-Means Clustering & Dimensionality Reduction:** Train the K-Means algorithm and visualize multi-dimensional clusters in 2D using **Principal Component Analysis (PCA)**.
6. **Cluster Profiling & Persona Mapping:** Translate cluster centroids into actionable marketing personas with customized business recommendations.



## 4. Dataset Description
The dataset contains 1,000 customer records comprising demographic and behavioral metrics:

| Field Name | Type | Description |
| :--- | :--- | :--- |
| **CustomerID** | String | Unique identifier assigned to each customer (e.g., `CUST-0001`) |
| **Age** | Integer | Customer age in years (18 - 70) |
| **Gender** | Categorical | Customer gender (`Male`, `Female`) |
| **AnnualIncome** | Float / Int | Annual earnings in USD ($18,000 - $145,000) |
| **SpendingScore** | Integer | Proprietary engagement score assigned by retail system (1 - 100) |
| **PurchaseFrequency** | Integer | Total transaction count per calendar year (3 - 50) |
| **AveragePurchaseValue**| Float | Mean monetary value per transaction in USD ($20 - $480) |
| **TotalPurchases** | Integer | Total historical purchases made over customer lifespan |
| **WebsiteVisits** | Integer | Monthly digital storefront visits (3 - 58) |
| **MembershipYears** | Integer | Longevity of account loyalty membership (1 - 10 years) |



## Business Insights & Tailored Marketing Strategies

### 🎯 Segment-Specific Action Plans:

#### 1. High-Value Loyalists (Champions)
- **Characteristics:** Highest income, highest spending, highest purchase frequency, high loyalty longevity.
- **Strategic Goal:** Maximize retention and lifetime value (LTV). Prevent brand switching.
- **Recommended Actions:**
  - Dedicated VIP loyalty tiers with white-glove customer support.
  - Early access to new product collections and exclusive invite-only events.
  - Curated high-ticket product recommendations and personalized anniversary perks.

#### 2. Young Trendsetters (High Spenders)
- **Characteristics:** Young digital natives, moderate income, high spending propensity, frequent website visits.
- **Strategic Goal:** Accelerate order velocity and capture mobile wallet share.
- **Recommended Actions:**
  - Social-first campaigns across TikTok, Instagram, and influencer networks.
  - Integration of flexible payment solutions like Buy-Now-Pay-Later (Klarna, Afterpay).
  - Gamified flash sales, limited-edition drops, and referral rewards.

#### 3. Conservative Affluent (Savers)
- **Characteristics:** High income, low transaction frequency, high average spend per purchase.
- **Strategic Goal:** Stimulate purchase frequency without eroding premium brand perception.
- **Recommended Actions:**
  - Quality assurance and durability messaging rather than discount-heavy promotions.
  - Exclusive seasonal showcases and multi-item luxury bundles.
  - Personalized email outreach highlighting product provenance and warranties.

#### 4. Budget / Value Seekers
- **Characteristics:** Lower income, low spending score, small basket sizes, price-sensitive.
- **Strategic Goal:** Improve acquisition efficiency and basket size through accessible pricing.
- **Recommended Actions:**
  - Clearance promotions, discount coupons, and value packs.
  - Free shipping thresholds to encourage higher item counts per cart.
  - Loyalty points with low redemption barriers.

#### 5. Moderate Mainstream (Core Middle Tier)
- **Characteristics:** Median income, balanced spending, recurring purchases.
- **Strategic Goal:** Upsell and cross-sell into higher tier products.
- **Recommended Actions:**
  - Product recommendations based on previous purchase history.
  - Subscription or refill incentives.
  - Point multiplier weekends to test spending elasticity.



## Conclusion & Future Roadmap

### Summary of Accomplishments:
- Successfully engineered an end-to-end unsupervised customer segmentation pipeline.
- Established the mathematical necessity of `StandardScaler` for Euclidean distance clustering.
- Confirmed the optimal cluster count of $K=5$ using both WCSS Elbow analysis and Silhouette scores.
- Visualized multi-dimensional clustering in 2D using Principal Component Analysis (PCA).
- Formulated distinct behavioral personas and strategic marketing playbooks for each segment.

### Future Improvements:
1. **Density-Based & Hierarchical Algorithms:** Experiment with DBSCAN to detect noise and non-spherical clusters, or Agglomerative Hierarchical Clustering to build dendrograms.
2. **RFM Modeling:** Integrate Recency, Frequency, Monetary (RFM) metrics for finer-grained marketing trigger automation.
3. **Customer Lifetime Value (CLV) Prediction:** Build supervised regression models to forecast future customer monetary worth.
4. **Real-Time Automated Segmentation:** Deploy an API endpoint that scores customer transactions in real time and syncs cluster tags directly to marketing automation platforms (e.g., Klaviyo, Braze).

