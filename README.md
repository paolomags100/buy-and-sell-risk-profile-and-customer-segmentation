# 📊 Promo Central - Data Science Project

## 📌 About This Project

This project is using an applied Data Science workflow and techniques to an actual business

I'll be working with PromoCentral's business data to explore its sales, customers, transactions, and financial records. The goal is to understand how the business operates, uncover useful insights, and identify opportunities where data can help improve decision-making.

Ultimately, I want to turn the data into something practical that can help PromoCentral better understand its customers, manage credit and cash flow for negotiation planning.

## 🎯 1. Primary Objectives

PromoCentral is a buy-and-sell company specializing in corporate gifts and promotional products. 

The company has been facing cash flow challenges, often receiving large purchase orders from high-profile clients with payment terms of up to 120 days. This creates a gap between paying suppliers and collecting from customers, leaving the company with limited liquid capital and forcing it to rely on loans that incur additional interest costs.

This also highlights the need for better visibility into customer potential & payment behavior, helping PromoCentral identify which companies are valuable, reliable and which pose greater financial risk. 

With better **customer profiling** and **forecasting** the company can work to navigate through their customers better to manage its working capital, and prepare for periods of high demand, especially during the periods of high orders.

Given these challenges, below are the primary objectives of this Data Science Project

### 🎯 Key Objectives of the Data Science Project:

### A. Build a Customer Segmentation Framework & Scoring Model (Profiling)
- Build and provide insights into PC's customer base through 3 dimensions: cash-flow risk, revenue contribution & purchasing behavior.
- Apply **rule-based segmentation** to identify the ideal customers
- Provide a scoring model on which 'best' customer profile to prioritize for growth.

### B. Integrate Cash-Flow Risk & Credit Scoring
- Analyze how customer payment terms and late payments, especially among high-revenue customers, impact PC's working capital and cash flow.
- Develop a **credit scoring framework** using payment terms, transaction history, collections and receivables, and payment behavior to assess customer overall risk.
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

## 🔍 4. Preliminary Findings (EDA):

### 2026 Receivables Exposure: Where the Risk Lies

I started by looking at Accounts Receivable (AR). For a buy-and-sell business, the company pays suppliers first before collecting from customers, so managing AR is important to keep cash flowing and operations running.

Here are some of the key insights I found in the 2026 data and what they reveal about the company's AR situation:
- As of Dec 4, **27% of total AR issued in 2026 remains unpaid (₱34.2M), with 10% (₱12.9M) already overdue.** *(Figure A)*

- **PC highlights prolonged periods of AR exposure of up to 7 months**. The trend shows that invoices issued at least six months ago remain unsettled (June–December). This also implies that overall cashflow exposure potentially extends further -- when accounting for AP lead time from purchase order date. *(Figure A)*

*AR exposure - represents the period during in which how long the company's cash remains tied up in unpaid customer receivables. if the assumption is all customers pay on time the max expected exposure is 4 months*

#### Figure A

![image_alt](https://github.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/blob/edebbff7f6ecad0c174cb18e26d6ee97bda9b9f3/charts/ar_2026.png)
  

- **The long-term exposure is predominantly driven by extended payment terms (120 days), as well as 'unspecified' payment arrangements.** 120-day terms account for 16.1M (47%) of total unpaid AR, while 73% of unpaid AR under 'unspecified' payment terms is already overdue. *(Figure B & C)*

#### Figure B & C

![image_alt](https://github.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/blob/edebbff7f6ecad0c174cb18e26d6ee97bda9b9f3/charts/unpaid_ar_breakdown.png)

![image_alt](https://github.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/blob/edebbff7f6ecad0c174cb18e26d6ee97bda9b9f3/charts/unpaid_ar_by_terms.png)

- **While most overdue accounts fall within the 0–60-day aging bucket, some customers have significantly longer delays.** A few accounts exceed 180 days overdue, with one reaching 310 days. *(Figure D)*

#### Figure D

![image_alt](https://github.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/blob/edebbff7f6ecad0c174cb18e26d6ee97bda9b9f3/charts/ar_overdue_distribution.png)

- **Furthermore, these unpaid and overdue AR is highly concentrated among a few customers.** Of the 60 customers with unpaid balances, the top 15 account for 83% of total unpaid AR. PMG, Mead, and Konica alone make up approximately 40%. This suggests that prioritizing collection follow-ups with these key accounts could significantly help reduce outstanding receivables exposure. *(Figures E & F)*

#### Figure E & F

![image_alt](https://github.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/blob/5de7392686be4c09f325a7e7e639d13f4c6259a8/charts/top_15_unpaid.png)

![image_alt](https://github.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/blob/5de7392686be4c09f325a7e7e639d13f4c6259a8/charts/top_15_unpaid_bar.png)
  


## 🧩 5. Building the Customer Segmentation Framework:

One of the main goals of this project is to build a complete customer segmentation framework based on the data that will help PC identify their ideal customers to target & prioritize.

An example 'type' of what an 'ideal' and 'seemingly ideal' customer are below:
 
- **Ideal Customer: BDO Unibank *(rank 5 in sales)* -** Relatively short payment terms (30 days), pays on time, generates millions in revenue, and has been actively ordering throughout the year.
- **Strong Revenue but Not Ideal: PMG Integrated *(rank 1 in sales)* -** Generates extremely high revenue and orders frequently, but poses a cash-flow risk due to long payment terms (120 days), with half of its invoices overdue.

![image_alt](https://github.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/blob/dbeeeffb9b3d1e517ef73e25ee7c39c35ae37e25/charts/sample-ideal-customer.png)

### So how will I be building and approaching this framework?
--- 

To build the segmentation framework -- I determined should be based on ACTUAL data combining 3 overarching key dimensions to determine the 'idealness' of each customer. 

![image_alt](https://github.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/blob/a110499b37eb84e265f0e5b55cbc178d4d83d0c9/charts/customer_segment_framework.png)

1. **Cash Flow Risk** - How much does the customer impact cashflow? Factoring in features like payment terms, overdue AR & payment ratio
   
2. **Revenue Contribution** - How much revenue does the customer bring in? Factoring in lifetime revenue contribution in 2026
   
3. **Purchasing Behaviour** - And How frequent does the customer purchase and how valuable are the orders? Factoring in months active, total orders, average order value and average basket size

Additionally, further datapoints will be calculated and added to provide other useful information such as ***Recency*** 

- Recency To determine how recent they have ordered from PC. Data points like 'days since last purchase' and 'last 90 day orders' will provide further additional useful context

The full datapoints I've calculated and added list will be shown somewhere on this document

Lasty, I used **rule-based segmentation** approach to classify customers based on thresholds from key business metrics. This is a simple yet practical way to classify customers based on actual business activity.

### 1. Cash-Flow Risk Segmentation

#### ***WORK IN PROGRESS***
Who pays on time? Evaluates payment terms, outstanding receivables, and payment behavior to understand the cash-flow implications of each customer.

### 2. Revenue Contribution Segmentation (Rule-Based)

Next I created segments based on who has generated the most ACTUAL revenue(untaxed sales) for the company in 2026; and divided them into 3 simple groupings: Whales, Dolphins and Fish (with the help of Joey and Kim)

Using the pareto principle (20% of effort accounts for 80% of the results); 20% of the customers here should account for 80% of revenue. Below you can see the breakdown

**🐋 Whales (PHP 3M+ sales):** 5 customers who suprrisingly made up 55% of total untaxed sales

**🐬 Dolphins (PHP 500K - 3M):** 22 customers who made up 31%

**🐟 Fish (> PHP 500K):** 113 customers who make up the remaining 14%


![image_alt](https://github.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/blob/6e0516686ea4f60040233cd2fc6a256742456d40/charts/revenue_segment.png)

Looking at the trend; it is obvious to see that the combined purchases of Whales & Dolphins easily make up atleast 70% of total sales in **most** months; especially during seasonalities of high orders. 

**Meaning the business heavily dependent on retaining and servicing Whales & Dolphin accounts**

![image_alt](https://github.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/blob/a21784bb21afdd5c6141c7acc4991fc702211a36/charts/revenue_by_month_segment.png)



#### Sample Revenue Segments -- Top 10 Customers

Below is showing how the segment is added on the data side by side the top 10 customers by sales. 

![image_alt](https://github.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/blob/4ca60aa6c50b838c44beb18e93f9292d8f900710/charts/top_10_revenue.png)

### 3. Purchasing Behaviour Segmentation (Rule-Based)

Lastly, I grouped segments based on purchasing behaviour to capture frequency, value per order and repeat purchasing
- months active purchasing
- average order value
- average basket size
- first time buyer or repeat purchaser

#### Here's how I set the behaviour criteria:

| Segment | Criteria |
|---|---|
| Small First-Time | 1 order; does not meet **high-value criteria** |
| High-Value First-Time | 1 order; meets **high-value criteria**|
| Developing Mid-Value | ≥ 2 orders; does not meet **high-value criteria** |
| Developing High-Value | ≥ 2 orders; meets **high-value criteria** |
| Established Bulk |  meets both **established** and **high-value criteria** |

**Thresholds:**
- **High-Value:** AOV ≥ ₱150K OR average basket size ≥ 1,000 units.
- **Established:** > 10 orders and > 5 months active.
- **Developing:** ≥ 2 orders but does not meet established criteria.

#### Segmentation Results

![image_alt](https://github.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/blob/0dcbd9a6c92cfa84f9f64982a064f5e434c30812/charts/loyalty_segment_profile.png)

#### Opportunity to Grow These Types:

There's Opportunity Found to Grow these customers

**1. Developing High Value** - make up 38% of total sales spread across only 22 customers

**2. Developing Mid Value** - make up 7% of total spread across 31 customers

**3. High Value First Timers** - make up 7% of total sales spread across 24 customers


![image_alt](https://github.com/paolomags100/buy-and-sell-risk-profile-and-customer-segmentation/blob/0dcbd9a6c92cfa84f9f64982a064f5e434c30812/charts/loyalty_segment.png)


## 🤖 5. Combining Everything into a Prioritization Scoring Model

Here I will model out a score combining these 3 segments; each with different weights based on importance

