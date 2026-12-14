# 📊 Promo Central - Data Science Project

## 📌 About This Project

This project is using an applied Data Science workflow and techniques to an actual business

I'll be working with PromoCentral's business data to explore its sales, customers, transactions, and financial records. The goal is to understand how the business operates, uncover useful insights, and identify opportunities where data can help improve decision-making.

Ultimately, I want to turn the data into something practical that can help PromoCentral better understand its customers, manage credit and cash flow for negotiation planning.

## 🎯 1. Primary Objectives

PromoCentral is a buy-and-sell company specializing in corporate gifts and promotional products. 

The company has been facing cash flow challenges, often receiving large purchase orders from high-profile clients with payment terms of up to 120 days. This creates a gap between paying suppliers and collecting from customers, leaving the company with limited liquid capital and forcing it to rely on loans that incur additional interest costs.

This also highlights the need for better visibility into customer potential & payment behavior, helping PromoCentral identify which companies are valuable, reliable and which pose greater financial risk. 

With better **customer profiling** and **cashflow forecasting** the company can work to navigate through their customers better to manage its working capital, and prepare for periods of high demand, especially during the periods of high orders.

Given these challenges, below are the primary objectives of this Data Science Project

### 🎯 Key Objectives of the Data Science Project:

### A. Improve Customer Profile via 360 Segmentation
- Provide insights into PC's customer base through sales contribution, purchasing behavior, and payment patterns.
- Apply **rule-based segmentation** to identify high-value, loyal, and at-risk customers.
- Provide recommendations on which customers to prioritize, develop, or monitor.

### B. Integrate Cash-Flow Risk & Credit Scoring
- Analyze how customer payment terms and late payments, especially among high-revenue customers, impact PC's working capital and cash flow.
- Develop a **credit scoring framework** using payment terms, transaction history, receivables, and payment behavior to assess customer risk.
- Simulate tax adjustments on projected sales to assess their potential financial impact.

### Expected Deliverables
1. **Clean & transformed dataset** - Analysis-ready dataset with all modelled columns in CSV/Excel format
2. **Live Analysis Report** - Summary of key findings on customer behaviour and their AR
3. **Interactive Dashboard** - For monitoring segmentation & performance metrics 
4. **Project documentation & code** - Planning process & code outputs (jupyter notebooks, readme file)

## 🗂️ 2. Datasets

The data is sourced from PromoCentral's **Odoo account**, which contains the company's sales, orders, customer, and financial records.

I used **Python and Odoo API** to pull and prepare the data, allowing me to retrieve updated records directly without having to repeatedly download files manually.

The following datasets were extracted:

**Data Coverage Period:** Jan 2026 - Present

| Dataset     | Description                                                                                                                                                    |
| ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Quotations  | Contains PromoCentral's sales orders and quotations, with one record per sales transaction, covering *August 4, 2025 to present*.                                |
| Order Lines | Contains PromoCentral's individual products, quantities, and pricing details, with one record per product per sales order, *covering August 4, 2025 to present*. |
| Customers   | Contains PromoCentral's customer profiles, payment terms with one record per customer.   |
| Invoices & AR   | Contains PromoCentral's invoice records, payment due dates, and outstanding balances, with one record per invoice, covering *January 1, 2025 to present*.        |


## ⚙️ 3. Methodology

With PC having recently adopted Odoo in late 2025, I saw an opportunity to make better use of the data already available in the business.

I started by bringing together previously separate datasets covering sales, customers, invoices, and accounts receivable. Using Python and data science techniques, I integrated the datasets, developed relevant features, and explored the data to uncover patterns that could support better business decisions.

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

## 🔍 4. Preliminary Findings (EDA):

### Accounts Receivable Analysis

I started by looking at Accounts Receivable (AR). For a buy-and-sell business, managing receivables is crucial since the company pays suppliers first before collecting from customers. This makes working capital an important part of keeping operations running.

Looking at the 2026 data, here are some of the key insights I found:
- As of Dec 4 26.6% of total AR remains unpaid (P34.2M). More notably P12.9M are already overdue. **(Figure A)**
  
- An obivous trend shows that invoices issued at least six months ago remains unsettled (June - Dec), the AR exposure is enough to show Promo Central can work on prolonged periods of **working capital exposure** throughout 2026 for up to 6 months; can reach longer if to account for days of AP (purchase order date)

#### Figure A

![image_alt](https://github.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/blob/c515036ea73e18c697ebd7234f4bd87ab67defb8/charts/ar_2026.png)
  
- On average among Overdue AR is 37 days (median); a few customers reached between 50 - 310 (max) days unpaid.

#### Figure B

![image_alt](https://github.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/blob/c515036ea73e18c697ebd7234f4bd87ab67defb8/charts/ar_overdue_distribution.png)
  
- Furthermore, these Unpaid & Overdue receivables is **concentrated on a few customers**; out of 60 unpaying (30 fully unpaid & 30 partially paid) customers - the top 15 customers with most unpaid AR make up already 83% of total unpaid AR; implying follows up these AR's would be beneficial to keep exposure low
  
- Long Payment terms pre-dominantly drive the exposure. With most unsettled receivables are from the 120 days payment terms (46%) followed by 30 days (20%)




## 🧩 5. Customer Segmentation Framework:

I looked to group PC's customers across three dimensions: **revenue contribution, purchasing behavior, and cash-flow risk.** Each dimension tells a different part of the puzzle, and grouping them together gives us a much better picture of who our customers really are.

The idea is simple: **not all revenue is created equal.** A customer may generate millions in sales, but how often do they buy? How big are their purchases per order? And more importantly, how well do they pay?

I used **rule-based segmentation** to group customers based on thresholds from key business metrics. This approach provides a simple yet practical way to classify customers compared to other data science techniques.

*(For example, customers who purchased in 5 or more months AND had 10 or more total orders YTD can be classified as an **established/loyal buyer**)*


### 1. Cash-Flow Risk Segment
Who pays on time? Evaluates payment terms, outstanding receivables, and payment behavior to understand the cash-flow implications of each customer.

### 2. Revenue Contribution Segment (Rule-Based)
Who brings in the money? I experimented with different amounts -- ultimately I chose this

### 3. Customer Loyalty Segment (Rule-Based)
Who keeps coming back? Looks at purchasing frequency and recency to understand customer engagement.

## 🔍 5. Customer Profiles: Insights

## 🤖 6. Data Science Experiment: K-Means Clustering on Loyalty Segment

## 