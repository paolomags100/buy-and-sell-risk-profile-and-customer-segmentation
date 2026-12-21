# 📊 Promo Central - Data Science Project

## 📌 About This Project

An applied Data Science project using PromoCentral's actual business data to generate insights and support better business decisions.

PromoCentral is a buy-and-sell company specializing in corporate gifts and promotional products.

The project focuses on applying **Data Science techniques and domain knowledge** to uncover customer insights, assess payment behavior, and improve cash flow management to support better business decisions.

## 💼 1. Business Problem

PromoCentral has faced cash flow challenges from the post-pandemic period through 2026, largely due to large customer orders with payment terms of up to 120 days. The gap between paying suppliers and collecting from customers creates liquidity constraints and reliance on interest-bearing loans.

The company needs better visibility into customer value, payment behavior, and financial risk to manage receivables and working capital more effectively.

## 🎯 2. Primary Objectives

With better **customer profile-based action recommendations** and **credit limit recommendations**, PromoCentral can make more informed customer decisions, manage working capital, and prepare for periods of high demand.

Given these challenges, the project focuses on the following primary objectives:

### 🎯 Key Objectives of the Data Science Project:

### A. Customer Segmentation Framework & Profiling Model
- Build and provide insights into PC's customer base through 3 main dimensions: cash-flow risk, revenue contribution & purchasing behavior. And Apply **rule-based segmentation** to identify the ideal customers
- Develop a **cash flow risk scoring framework** using payment terms and payment behavior to assess customer overall risk to cash flow.
- Incorporate a weighted scoring model on which 'best' customer profile to prioritize for growth.

### B. Accounts Receivable Analysis & Credit Limit Recommendations
- Conduct an in depth analysis on 2026 AR and late payments and it's impact on PC's working capital and cash flow.
- Simulate tax adjustments on projected sales to assess their potential financial impact.

### C. Interactive Business Intelligence Dashboard
- Develop an interactive **Customer Segmentation Dashboard** to explore customer profiles, risk scores, and recommended actions.
- Develop an interactive **AR & Tax Projection Dashboard** to monitor receivables, payment behavior, and projected tax impact.

### Expected Deliverables
1. **Clean & transformed dataset** - Analysis-ready dataset with all modelled columns in CSV/Excel format
2. **Analysis Report** - Summary of key findings on customer profile and their AR
3. **Interactive Dashboard** - For monitoring segmentation & performance metrics 
4. **Project documentation & code** - Planning process & code outputs (jupyter notebooks, readme file)

## 🗂️ 3. Datasets

The data is sourced from PromoCentral's **Odoo account**, which contains the company's sales, orders, customer, and invoice records.

I used **Python and Odoo API** to pull and prepare the data, allowing me to retrieve updated records directly without having to repeatedly download files manually.

The following datasets were extracted:

**Data Coverage Period:** Jan 2026 - Present

| Dataset     | Description                                                                                                                                                    |
| ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Quotations  | Contains PromoCentral's sales orders and quotations, with one record per sales transaction, covering *August 4, 2025 to present*.                                |
| Order Lines | Contains PromoCentral's individual products, quantities, and pricing details, with one record per product per sales order, *covering August 4, 2025 to present*. |
| Customers   | Contains PromoCentral's customer profiles, payment terms with one record per customer.   |
| Invoices & AR   | Contains PromoCentral's invoice records, payment due dates, and outstanding balances, with one record per invoice, covering *January 1, 2025 to present*.        |


## ⚙️ 4. Methodology

With PC having recently adopted Odoo in late 2025, I saw an opportunity to make better use of the data already available in the business.

I started by bringing together previously separate datasets covering sales, customers, invoices, and accounts receivable. Using Python and data science techniques, I integrated the datasets, modelled new relevant features/data points, and explored the data to uncover patterns that could support better business decisions.

The project follows a structured Data Science workflow:

*Note: All steps are carried out using Python.*

1. **Data Preparation & Understanding** – Exploring the available data and connecting to the Odoo database through its API.
2. **Data Cleaning** – Fixing inconsistencies, duplicates, and missing values.
3. **Data Validation** – Checking if the numbers match actual business records and stakeholder figures.
4. **Feature Engineering** – Creating new metrics and variables from the available data.
5. **Exploratory Data Analysis (EDA)** – Looking for trends, patterns, and interesting findings.
6. **Customer Segmentation** – Grouping customers based on revenue, purchasing behavior, and payment risk.
7. **Further Analysis** – Exploring other areas as the project develops.

The goal isn't necessarily to solve PC's cash flow problem through data alone. It's to give the executive team a better view of the business, with useful metrics and practical tools to help them understand their customers, assess risks, and make more informed decisions.

## 🔍 5. Key Findings: Cashflow & AR Exposure Problem (EDA)

### 2026 Receivables Exposure: Where the Risk Lies

I looked at Accounts Receivable (AR). For a buy-and-sell business, the company pays suppliers first before collecting from customers, so managing AR is important for cash flow and operations running.

Here are some of the key insights I found in the 2026 and what they reveal about the company's AR situation:
- As of Dec 4, **27% of total AR issued in 2026 remains unpaid (₱34.2M), with 10% (₱12.9M) already overdue.** *(Figure A)*

- **PC's AR exposure extends up to 7 months, exceeding the expected 4 months assuming all customers pay on time.** Invoices issued as early as June remain unsettled as of December, with actual cash-flow exposure potentially extending further when accounting for AP lead time. *(Figure A)*

***AR exposure** - represents the period during in which how long the company's cash remains tied up in unpaid customer receivables.*

#### Figure A

![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/edebbff7f6ecad0c174cb18e26d6ee97bda9b9f3/charts/ar_2026.png)
  

- **Long-term AR exposure is largely driven by extended payment terms (120 days) and unspecified arrangements.** 120-day terms account for ₱16.1M (47%) of unpaid AR, while 73% of AR under unspecified terms is already overdue. *(Figures B & C)*

#### Figure B & C

![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/edebbff7f6ecad0c174cb18e26d6ee97bda9b9f3/charts/unpaid_ar_breakdown.png)

![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/edebbff7f6ecad0c174cb18e26d6ee97bda9b9f3/charts/unpaid_ar_by_terms.png)

- **Most overdue accounts fall within the 0–60-day aging bucket**. However, some customers have significantly longer delays - with a few accounts exceeding 180 days overdue (highest was 310 days overdue). *(Figure D)*

#### Figure D

![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/edebbff7f6ecad0c174cb18e26d6ee97bda9b9f3/charts/ar_overdue_distribution.png)

- **Importantly, these unpaid and overdue AR is highly concentrated among a few customers.** Of the 60 customers with unpaid balances, the top 15 account for 83% of total unpaid AR. PMG, Mead, and Konica alone make up approximately 40%. This suggests that prioritizing collection follow-ups with these key accounts could significantly help reduce exposure. *(Figures E & F)*

#### Figure E & F

![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/5de7392686be4c09f325a7e7e639d13f4c6259a8/charts/top_15_unpaid.png)

![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/5de7392686be4c09f325a7e7e639d13f4c6259a8/charts/top_15_unpaid_bar.png)
  


## 🧩 6. Building the Customer Segmentation Framework:

To help address casfhlow problems in the future, I built a **customer segmentation framework** to help PC better understand its customers and identify which ones to action on.

The idea is to measure each customer's **'idealness' and 'riskiness'**, looking beyond revenue alone. A customer generating the most sales isn't necessarily the most ideal when payment terms and collection behavior are factored in.

- **Ideal Customer: BDO Unibank *(rank 5 in sales)* -** Relatively short payment terms (30 days), pays on time, generates millions in revenue, and has been actively ordering throughout the year.
- **Strong Revenue but Not Ideal: PMG Integrated *(rank 1 in sales)* -** Generates extremely high revenue and orders frequently, but poses a cash-flow risk due to long payment terms (120 days), with half of its invoices overdue.

![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/dbeeeffb9b3d1e517ef73e25ee7c39c35ae37e25/charts/sample-ideal-customer.png)

### So how will I be building and approaching this framework?
--- 

I determined the framework should be based on actual available data combining **3 overarching key dimensions**:

![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/c89e28af7027e588ad557053cf3f44ade1df2a9c/charts/customer_segment_framework.png)

1. **🚩 Cash Flow Risk** - How much does the customer impact cashflow? Factoring in features like payment terms, overdue AR & payment ratio
   
2. **💰 Revenue Contribution** - How much revenue does the customer bring in? Factoring in lifetime revenue contribution in 2026
   
3. **🛒 Purchasing Behaviour** - And How frequent does the customer purchase and how valuable are the orders? Factoring in months active, total orders, average order value and average basket size

Note: Further features were also added to the data to provide other useful information such as ***Recency*** (How recent have they ordered?) but not part of the framework.

I used a **rule-based segmentation** approach to classify customers based on thresholds from key business metrics because:

1. It is a simple and interpretable way to classify customers based on actual business activity.
2. The sample size is relatively small (fewer than 200 customers), making rule-based segmentation more practical than applying complex clustering or machine learning models.

### Feature Engineering - What are the data points?
----
dasd



---
### 1. Cash-Flow Risk Segmentation

First, I evaluated the features that best capture cash flow exposure and identified two main drivers: **payment terms** and **% overdue AR**. 

I assigned a 50/50 weight to both, as they equally contribute to cash flow exposure.

**Results**

- A bulk of PC's customers (42) are classified as very healthy to cash flow (short payment terms, low overdue)
- Although only 13 customers are classified as High Risk, they account for ₱41.5M in total AR. **Proactive collection management is recommended to minimize cash flow exposure.**
- 80 combined are Unsepcified payment terms and No Invoice, which needs to be specified properly to come up with the score
  
![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/cf0ed65d2a82c6c9006b6c4ecae37cd86b00777e/charts/cashflow_risk_summary.png)

![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/a14288cfc92bf5e5264b46986bae0d1892a8e6dc/charts/cashflow_risk_totalAR.png)

**Random Sampling 10 Customers**

![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/ef5fc9f26634aee0a3c20931fa0b071d5b4f46da/charts/cashflow_random_10.png)

**Scoring Baselines**
- **Payment Terms:** 30 days, as this is the most common specified payment term among customers.
- **Overdue AR:** 0%, as the median customer has no overdue AR.

**Scoring Methodology**

- **Payment Terms (50%):** Scores range from 0 (COD) to 100 (120 days), with higher scores assigned to longer payment terms.
- **Overdue AR (50%):** Scores range from 0 (0–20% overdue) to 100 (81–100% overdue), with higher scores assigned to greater overdue exposure.
- **Final Cash Flow Risk Score:** Calculated by combining the weighted scores of both features (50% each).

**Classification Thresholds**

**How I fine-tuned the thresholds:** I experimented with different cutoffs and reviewed customer classifications to make sure the risk segments reflected their actual cash flow exposure. For example, I wanted Konica, which has 120-day payment terms but less than 1% overdue AR, to be classified as Low Risk rather than Healthy.

| Risk Segment | Cash Flow Risk Score | Definition |
|---|---:|---|
| Very Healthy | 0–20 | Short payment terms and low overdue AR |
| Healthy | 21–40 | Moderate payment terms and manageable overdue AR |
| Low Risk | 41–60 | Long payment terms or high overdue AR |
| High Risk | 61–100 | Long payment terms and high overdue AR |



### 2. Revenue Contribution Segmentation (Rule-Based)

Next, I created segments based on who generated the most ACTUAL revenue (untaxed sales) for the company in 2026, using the three existing groupings within the company: Whales, Dolphins, and Fish. This time, the segments are based on actual sales data.

I used the **Pareto Principle (80/20 rule)** as a reference, but applied business-defined revenue thresholds rather than a strict Pareto segmentation. The results showed a similar pattern: roughly **19% of PC's customers generate 86% of total untaxed sales**.

**Results**

**Takeaway: The business is heavily dependent on retaining and servicing Whales & Dolphin accounts**

**- 🐋 Whales (PHP 3M+ sales):** 5 customers who suprrisingly made up 55% of total untaxed sales

**- 🐬 Dolphins (PHP 500K - 3M):** 22 customers made up 31%

**- 🐟 Fish (> PHP 500K):** 113 customers made up the remaining 14%

Looking at the 2026 trend; it is obvious to see that the combined purchases of Whales & Dolphins easily make up atleast 70% of total sales in **most** months; especially during seasonalities of high orders.


![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/6e0516686ea4f60040233cd2fc6a256742456d40/charts/revenue_segment.png)


![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/a21784bb21afdd5c6141c7acc4991fc702211a36/charts/revenue_by_month_segment.png)


**Sample -- Top 10 Customers by Revenue**

![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/4ca60aa6c50b838c44beb18e93f9292d8f900710/charts/top_10_revenue.png)

### 3. Purchasing Behaviour Segmentation (Rule-Based)

Lastly, I grouped segments based on purchasing behaviour to capture repeat & first time purchasers, frequency and value per order:
- months active purchasing
- average order value
- average basket size
- first time buyer or repeat purchaser

**Results**

![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/0d8e756f50e34c5d463536776123b7ba6953569b/charts/loyalty_scatter.png)

**Opportunity to Grow These Types:**

There's Opportunity Found to Grow these customers

**1. Developing High Value** - make up 38% of total sales spread across only 22 customers

**2. Developing Mid Value** - make up 7% of total spread across 31 customers

**3. High Value First Timers** - make up 7% of total sales spread across 24 customers


![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/0dcbd9a6c92cfa84f9f64982a064f5e434c30812/charts/loyalty_segment.png)


**Segmentation Methodology**:

| Segment | Criteria |
|---|---|
| Small First-Time | 1 order; does not meet **high-value criteria** |
| High-Value First-Time | 1 order; meets **high-value criteria**|
| Developing Mid-Value | ≥ 2 orders; does not meet **high-value criteria** |
| Developing High-Value | ≥ 2 orders; meets **high-value criteria** |
| Established Bulk |  meets **established criteria** |

**Thresholds:**
- **High-Value:** AOV ≥ ₱150K OR average basket size ≥ 1,000 units.
- **Established:** > 10 orders and > 5 months active.
- **Developing:** ≥ 2 orders but does not meet established criteria.



## 🚀 7. Plan of Action

## 🔑  What I found (Key Insights) - AR & Revenue
----

**There is a cash flow dilemma, largely concentrated among a few customers**
- 25% of total AR remains unpaid (P34.2M) with 9.5% being overdue (13M). That has created up to 7 months of AR Exposure -- creating conflict in cashflow wherein 7 months of unpaid AR remains tied to buyers

![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/5072b05075621e907927e8abea13ad0297007967/charts/2026_AR_table.png)

![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/1c854264610b79ad6c155b61827a57ad267e8cf0/charts/ar_2026.png)

- AR Exposure is concentrated on a few very high value customers (Whales + Dolphins)
  - Among 34 customers with overdue AR's - the top 15 accounts by overdue AR already account for 90% of Overdues (11.7M)
    ![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/5072b05075621e907927e8abea13ad0297007967/charts/overdue_ar_top15.png)

  - Among the top 15 accounts, most invoices (39) have aged within 1-60 days with a median age of 20 days. Immediate collection is required
    ![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/fd1c25fa19d1b999a4fdf58be7728c4372463de9/charts/overdue_ar_aging_top_15.png)

**There is a big opportunity to grow existing customers and convert first-time buyers into repeat buyers for 2027.**
- Out of 152 purchasing customers, 84 (55%) represent opportunities for growth based on their purchasing behavior.
- 60 fall under `Developing segments` (repeat purchasers but frequent enough to be established), accounting for **45 % of total untaxed sales**.
- While 24 are considered `High-Value First-Time Buyers` (average order value > 150K), accounting for **7 % of total untaxed sales**.

![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/fd1c25fa19d1b999a4fdf58be7728c4372463de9/charts/loyalty_scatter.png)

**There is an opportunity to grow on healthier revenue customer profiles & a need to manage riskier ones**
- Most PC customers (53) fall under `Very Healthy` and `Healthy` segments (short payment terms and/or low to no overdue balances), presenting an opportunity to strengthen these existing relationships.

- However, just 20 `Low` and `High Risk` customers account for **55.6% of total AR (₱74.4M)**, making their closer monitoring and management a greater immediate priority heading into 2027.
  
![image_alt](https://raw.githubusercontent.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/fd1c25fa19d1b999a4fdf58be7728c4372463de9/charts/cashflow_risk_summary.png)


## 💡 What I Recommend (Priorities)
---
**Strategy:** Protect Cash Flow -> Tap Growth Potential -> Refocus Attention to Payment Quality

**1. Immediate Action – Resolve Cash Flow ASAP**
- Have **Finance prioritize collections** from the top 15 customers, which account for 90% of total overdue AR.
- Have **Finance and AEs coordinate on early collection efforts** to prevent invoices from progressing into older aging buckets.


**2. Operational Improvement - Focus on your Growth Potential & Ideal Customers**
- Have **AEs review customer profiles** before acting on upcoming quotations.
- Reprioritize AE efforts beyond revenue alone by balancing:
  - **Growth:** Develop customers with high order frequency and/or average order values, and convert High-Value First-Time Buyers into repeat customers.
  - **Customer health:** Strengthen relationships with Very Healthy and Healthy customers while monitoring riskier accounts.
  - **Revenue retention:** Retain Established Bulk customers and strengthen their relationships.
- Have **AEs monitor customer recency** to identify declining purchasing activity and re-engagement opportunities.


**3. Strategic Improvement – Improve Customer Portfolio Management**
- **Work with Finance to establish customer-specific credit limits**, particularly for larger and riskier accounts (Whales and Dolphins).
- **Work with Finance to review extended payment terms**, especially 120-day arrangements, to reduce prolonged AR exposure and protect working capital.pop

## 🛠️ What I built (Analytical Tools)
----
- Cleaned & Transformed Dataset with indicators
- Interactive Dashboard to monitor your initiatives

## 🤖 7. Interactive Dashboard – Integrating Customer Profiles with a Prioritization Scoring Model

Here I will model out a score combining these 3 segments; each with different weights based on importance

