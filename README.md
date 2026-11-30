
# AI-Powered Customer Intelligence Assistant

An end-to-end customer analytics and AI-powered marketing decision support system that transforms historical retail transaction data into actionable customer insights using Python, SQL, Machine Learning, DuckDB, Streamlit, and Claude AI.

---

## 1. Project Overview

Retail businesses collect large volumes of transactional data but often struggle to translate that data into actionable customer and marketing strategies.

This project addresses that challenge by combining traditional customer analytics, machine learning, interactive business intelligence, statistical experimentation, and Generative AI into a unified customer intelligence platform.

The application enables business users to explore customer behavior, identify high-value customers, evaluate reactivation opportunities, and generate data-informed marketing recommendations through natural language queries.

---

## 2. Business Objectives

- Identify high-value customer segments and their revenue contribution.
- Understand customer purchasing behavior across different segments.
- Identify inactive and at-risk customers.
- Evaluate customer reactivation opportunities.
- Identify popular products within customer segments.
- Support targeted marketing and customer engagement strategies.
- Evaluate the statistical feasibility of marketing experiments.
- Enable business users to access customer insights through a conversational AI interface.

---

## 3. Key Business Metrics

| Metric | Value |
|---|---:|
| Cleaned Transaction Records | 788,204 |
| Total Customers | 5,852 |
| Total Orders | 36,594 |
| Historical Revenue | £17.12 Million |
| Average Order Value | £467.97 |
| Historical Revenue per Customer | £2,926.34 |
| Customer Segments | 6 |
| Active Customers | 2,871 |
| At-Risk Customers | 592 |
| Inactive Customers | 2,389 |

All metrics represent historical customer behavior within the available observation period.

---

## 4. Key Business Insights

### Revenue Concentration

The Delight segment represents approximately 6.2% of the customer base but contributes nearly 50% of total historical revenue.

This concentration highlights the importance of protecting high-value customer relationships through targeted engagement and retention initiatives.

### Average Order Value Opportunity

The Pamper segment has the highest average order value of £934.20.

The Upsell segment, despite having the second-highest historical purchase frequency, has the lowest average order value of £171.08.

This presents an opportunity to test relevant product recommendations, cross-selling, and product bundling strategies.

### Customer Reactivation

Approximately 40.8% of customers are classified as inactive based on purchase recency.

The Re-Engage segment contains 1,789 customers, all classified as inactive at the historical observation date.

These customers represent a potential audience for controlled reactivation campaigns.

### Customer Development

The Nurture segment contains 2,354 customers, making it the largest customer segment.

Its relatively low historical purchase frequency and revenue per customer suggest an opportunity to test initiatives that encourage repeat purchases.

These recommendations represent business hypotheses rather than measured campaign outcomes.

---

## 5. System Architecture

```mermaid
flowchart TD
    A[Online Retail II Dataset] --> B[Data Quality Assessment]
    B --> C[Data Cleaning and EDA]
    C --> D[RFM Feature Engineering]
    D --> E[K-Means Clustering]
    E --> F[Six Customer Segments]
    C --> G[DuckDB Database]
    F --> G
    G --> H[SQL Analytics Layer]
    H --> I[Streamlit Dashboard]
    H --> J[Analytical Tools]
    J --> K[Claude AI Assistant]
    L[Statistical Experimentation Tools] --> K
    K --> I
    K --> M[AI Evaluation Framework]
    M --> N[Evaluation Reports]
```

The architecture separates data preparation, business metric calculation, visualization, statistical analysis, and AI-generated interpretation.

This allows the AI assistant to retrieve calculated business metrics instead of relying exclusively on language model reasoning.

---

## 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data analysis and application development |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical operations |
| Scikit-learn | K-means clustering and feature preprocessing |
| SQL | Business metric calculation |
| DuckDB | Analytical database |
| Streamlit | Interactive web application |
| Plotly | Interactive data visualization |
| Matplotlib and Seaborn | Exploratory analysis and evaluation reporting |
| Claude API | Conversational AI and analytical tool calling |
| Statsmodels | Statistical power and sample size analysis |
| Jupyter Notebook | Exploratory analysis and documentation |
| Git and GitHub | Version control and project publication |

---

## 7. Dataset

The project uses the Online Retail II dataset from the UCI Machine Learning Repository.

The dataset contains historical transactions from a UK-based online retailer between December 2009 and December 2011.

- Original dataset: 1,067,371 transaction records
- Cleaned dataset: 788,204 transaction records
- Segmented customers: 5,852


Dataset source:

https://archive.ics.uci.edu/dataset/502/online+retail+ii

Additional attribution and data modification details are available in [DATA_SOURCE.md](DATA_SOURCE.md).

---

## 8. Data Cleaning and Exploratory Data Analysis

The data preparation process included:

- Combining transaction data from two worksheets.
- Identifying overlapping transactions across worksheets.
- Removing overlapping transaction records.
- Performing column-level data quality assessments.
- Investigating invoice types and special stock codes.
- Analyzing customer and transaction attributes.
- Engineering revenue and purchase month features.
- Calculating customer-level purchasing metrics.
- Investigating skewness and outliers.
- Evaluating feature transformations and scaling approaches.

The analysis is documented in:

[01_data_understanding.ipynb](Notebooks/01_data_understanding.ipynb)

---

## 9. Customer Segmentation Using RFM and K-Means

### RFM Feature Engineering

Customers were evaluated using three behavioral dimensions:

| Feature | Definition |
|---|---|
| Recency | Days since the customer's most recent purchase |
| Frequency | Number of distinct historical orders |
| Monetary | Total historical customer revenue |

### Machine Learning Methodology

The segmentation workflow included:

1. RFM feature engineering.
2. Exploratory analysis of RFM distributions.
3. Outlier detection using the IQR method.
4. Analysis of high-frequency and high-monetary customers.
5. Evaluation of log transformation and feature scaling.
6. Elbow method analysis.
7. Silhouette score evaluation.
8. K-means clustering.
9. Customer cluster profiling.
10. Separate analysis of 686 excluded customers.
11. Final business-oriented customer segment classification.

The excluded high-value customers were analyzed separately rather than being permanently removed from the customer intelligence platform.

### Final Customer Segments

| Segment | Customers | Revenue Share | Business Strategy |
|---|---:|---:|---|
| Delight | 361 | 49.87% | Protect high-value relationships |
| Retain | 1,023 | 17.51% | Maintain customer engagement |
| Pamper | 262 | 15.07% | Personalized premium experiences |
| Nurture | 2,354 | 10.87% | Encourage repeat purchases |
| Re-Engage | 1,789 | 5.28% | Test reactivation strategies |
| Upsell | 63 | 1.40% | Test cross-selling and basket growth |

The final six segments combine K-means clustering with additional business-oriented profiling of excluded customers.

---

## 10. DuckDB Analytical Database

The processed data is stored in a local DuckDB database containing two analytical tables.

### transactions

Contains 788,204 cleaned transaction records.

| Column | Data Type |
|---|---|
| Invoice | BIGINT |
| StockCode | VARCHAR |
| Description | VARCHAR |
| Quantity | BIGINT |
| InvoiceDate | TIMESTAMP |
| Price | DOUBLE |
| Customer ID | DOUBLE |
| Country | VARCHAR |
| Revenue | DOUBLE |
| PurchaseMonth | VARCHAR |

### customer_segments

Contains 5,852 customer-level records.

| Column | Data Type |
|---|---|
| Customer ID | DOUBLE |
| Recency | BIGINT |
| Frequency | BIGINT |
| Monetary | DOUBLE |
| Segment | VARCHAR |

Both tables can be joined using Customer ID to support customer-level and segment-level business analysis.

The database is accessed in read-only mode by the analytical application.

---

## 11. Customer Intelligence Dashboard


### Dashboard Preview

#### Overall Business Performance

![Business Overview](Dashboard/screenshots/01_business_overview.png)

#### Customer Segment Performance

![Customer Segmentation](Dashboard/screenshots/02_customer_segmentation.png)

#### Customer Purchasing Behavior

![Purchasing Behavior](Dashboard/screenshots/03_purchasing_behavior.png)

#### Customer Health and Reactivation Opportunities

![Customer Health](Dashboard/screenshots/04_customer_health.png)


The interactive Streamlit dashboard provides multiple analytical views.

### Overall Business Performance

- Total revenue
- Total customers
- Total orders
- Average order value
- Historical revenue per customer

### Customer Segment Performance

- Customer distribution by segment
- Revenue contribution by segment
- Segment-level customer value
- Revenue concentration

### Purchasing Behavior

- Average order value by segment
- Historical orders per customer
- Segment-level purchasing patterns

### Customer Health and Reactivation

Customers are classified using purchase recency:

| Customer Status | Recency |
|---|---|
| Active | Less than 90 days |
| At Risk | 90 to 179 days |
| Inactive | 180 days or more |

| Customer Status | Customers | Percentage |
|---|---:|---:|
| Active | 2,871 | 49.06% |
| At Risk | 592 | 10.12% |
| Inactive | 2,389 | 40.82% |

These classifications are rule-based indicators of historical customer activity and do not represent validated churn predictions.

---

## 12. AI-Powered Customer Intelligence Assistant


### AI Assistant Demonstration

#### Natural Language Customer Insights

The assistant retrieves historical business metrics
and presents them in an accessible format.

![AI Customer Insights](Dashboard/screenshots/screenshots/05_ai_customer_insights.png)

#### AI-Assisted Marketing Strategy

The assistant generates proposed marketing strategies
based on customer purchasing behavior.

![AI Marketing Strategy](Dashboard/screenshots/screenshots/06_ai_marketing_strategy.png)

#### Statistical Experiment Planning

The assistant calculates required sample sizes and
evaluates experiment feasibility under specified assumptions.

![AI Experiment Planning](Dashboard/screenshots/07_ai_experiment_planning.png)

> These screenshots demonstrate selected application
> responses rather than overall AI accuracy.
> Marketing recommendations require human review
> and experimental validation.


The application integrates Claude AI with a structured analytical tool-calling framework.

Instead of requiring business users to write SQL queries or manually explore dashboards, the assistant enables them to ask business questions in natural language.

### Example Business Questions

- Which customer segment generates the highest revenue?
- How many customers belong to the Delight segment?
- Which customer segment has the highest average order value?
- How can we increase the average order value of Upsell customers?
- Which customer segments should we prioritize with a limited marketing budget?
- How can we reactivate inactive customers?
- What sample size is required for a customer marketing experiment?

### Analytical Tools

The assistant has access to nine analytical tools.

| Tool | Purpose |
|---|---|
| get_overall_metrics | Retrieve overall business KPIs |
| get_segment_performance | Analyze customer segment performance |
| get_purchasing_behavior | Analyze segment purchasing metrics |
| get_reactivation_opportunities | Evaluate customer health |
| get_top_products | Identify top products by segment revenue |
| get_monthly_trends | Analyze monthly business trends |
| get_segment_health_breakdown | Analyze customer health within segments |
| compare_segment_metrics | Calculate segment-level metric differences |
| plan_segment_experiment | Evaluate A/B testing sample size and feasibility |

### AI Workflow

```mermaid
flowchart TD
    A[Business User Question] --> B[Claude AI]
    B --> C[Select Analytical Tool]
    C --> D[Execute SQL or Statistical Function]
    D --> E[Return Structured Results]
    E --> B
    B --> F[Business Insights and Recommendations]
    F --> G[Streamlit Chat Interface]
```

The assistant supports conversational follow-up questions, data retrieval, metric comparisons, business recommendations, and experiment planning.

---

## 13. Statistical Experimentation and A/B Testing

The project includes a statistical experimentation module using Statsmodels.

The module evaluates:

- Assumed baseline conversion or response rate.
- Target conversion or response rate.
- Absolute and relative lift.
- Statistical significance level.
- Statistical power.
- Required sample size per group.
- Total required sample size.
- Audience feasibility.
- Additional customers required.

### Example Experiment

Business objective: Improve repeat purchases among Nurture customers.

| Experiment Parameter | Value |
|---|---:|
| Historical Segment Population | 2,354 |
| Assumed Baseline Rate | 10% |
| Target Rate | 13% |
| Absolute Lift | 3 percentage points |
| Relative Lift | 30% |
| Significance Level | 5% |
| Statistical Power | 80% |
| Required Customers per Group | 1,769 |
| Total Required Customers | 3,538 |
| Additional Customers Required | 1,184 |
| Feasibility | Insufficient audience |

The experiment assumes a two-sided comparison of proportions and equal treatment and control allocation.

The baseline and target rates are illustrative planning assumptions, not observed campaign results.

The historical segment population is an upper bound rather than a verified eligible campaign audience.

---

## 14. AI Evaluation Framework

A structured evaluation framework was developed to assess the quality and reliability of AI-generated responses.

### Evaluation Categories

| Category | Purpose |
|---|---|
| Factual Accuracy | Verify retrieval of known business metrics |
| Hallucination Evaluation | Assess handling of unavailable information |
| Conversational Evaluation | Evaluate follow-up questions and context retention |
| Marketing Recommendations | Assess business recommendation quality |
| New-Question Validation | Evaluate responses to additional business scenarios |

### Marketing Recommendation Evaluation Rubric

Each recommendation was manually evaluated across five criteria.

| Criterion | Description |
|---|---|
| Data Grounding | Uses actual customer and business metrics |
| Business Relevance | Addresses the business objective |
| Actionability | Provides practical recommendations |
| Measurement | Identifies appropriate KPIs and experiments |
| Analytical Accuracy | Avoids incorrect calculations and unsupported claims |

Each criterion was scored from 1 to 5, with a maximum total score of 25.

The project-defined acceptance criteria required:

- A total score of at least 20 out of 25.
- Data grounding score of at least 4.
- Analytical accuracy score of at least 4.

### Iterative AI Development

| Version | Enhancement | Average Recommendation Quality | Passed Scenarios |
|---|---|---:|---:|
| V1 | Baseline implementation | 73.6% | 0/5 |
| V2 | Prompt refinement and analytical safeguards | 76.8% | 1/5 |
| V3 | Deterministic analytical and statistical tools | 81.6% | 0/5 |

The average recommendation quality score improved by 8 percentage points from V1 to V3, representing approximately 10.87% relative improvement.

![Recommendation Quality](evaluation_reports/recommendation_quality.png)

### Evaluation Criteria Comparison

| Criterion | V1 | V2 | V3 |
|---|---:|---:|---:|
| Data Grounding | 3.4 | 3.6 | 4.2 |
| Business Relevance | 4.8 | 4.8 | 5.0 |
| Actionability | 4.4 | 4.4 | 4.8 |
| Measurement | 3.4 | 3.4 | 3.6 |
| Analytical Accuracy | 2.4 | 3.0 | 2.8 |

![Evaluation Criteria Comparison](evaluation_reports/evaluation_criteria_comparison.png)

### Final Regression Evaluation

| Evaluation Category | Passed | Total |
|---|---:|---:|
| Factual Metric Retrieval | 6 | 6 |
| Hallucination Evaluation | 5 | 5 |
| Conversational Scenarios | 2 | 3 |
| Total | 13 | 14 |

The conversational evaluation passed seven of eight individual conversation turns.

### Evaluation Findings

- Deterministic tools improved access to calculated business metrics.
- Segment health breakdowns helped address overlapping customer classifications.
- Statistical tools provided reproducible sample size calculations.
- Marketing recommendations became more relevant and actionable.
- Analytical reasoning and conversational metric grounding remained inconsistent.
- V3 achieved the highest average recommendation quality but did not satisfy the strict marketing recommendation acceptance criteria.

The evaluation uses a small, manually scored set of repeated scenarios. These results should not be interpreted as a general AI accuracy benchmark or evidence of production readiness.

---

## 15. Responsible AI and Project Limitations

The application is designed as a decision support prototype rather than an autonomous marketing decision-making system.

Important limitations include:

- The dataset contains historical transactions from 2009 to 2011.
- Historical revenue per customer is not predictive customer lifetime value.
- Revenue is not equivalent to profit.
- Customer inactivity does not establish permanent churn.
- Product penetration does not establish product co-purchase relationships.
- Campaign performance, acquisition costs, marketing spend, and product margins are unavailable.
- Marketing recommendations represent hypotheses requiring experimental validation.
- Statistical feasibility depends on the assumptions and eligible audience.
- AI-generated responses may contain incorrect interpretations, calculations, or unsupported recommendations.
- Human review is required before using recommendations for business decisions.

---

## 16. Project Structure

```text
ai-powered-customer-intelligence-assistant/
|
|-- Data/
|   |-- Processed/
|       |-- customer_analytics.duckdb
|       |-- customer_segments.csv
|
|-- Notebooks/
|   |-- 01_data_understanding.ipynb
|   |-- 03_database_setup.ipynb
|   |-- 04_business_metrics.ipynb
|
|-- evaluation_reports/
|   |-- evaluation_summary_comparison.csv
|   |-- evaluation_test_comparison.csv
|   |-- evaluation_criteria_comparison.csv
|   |-- recommendation_quality.png
|   |-- evaluation_criteria_comparison.png
|
|-- app.py
|-- analytics.py
|-- ai_assistant.py
|-- analytical_tools.py
|-- experiment_tools.py
|-- evaluation.py
|-- marketing_evaluation.py
|-- compare_evaluations.py
|-- marketing_evaluation_baseline_v1.csv
|-- marketing_evaluation_results_v2.csv
|-- marketing_evaluation_results_v3.csv
|-- requirements.txt
|-- .env.example
|-- .gitignore
|-- DATA_SOURCE.md
|-- README.md
```

---

## 17. Installation and Setup

### Prerequisites

- Python
- Git
- Anthropic API key

The application was developed and tested locally using Python 3.14.8.

### Step 1: Clone the Repository

Clone this repository using its GitHub clone URL and navigate to the project directory.

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Activate the environment on macOS or Linux:

```bash
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure API Credentials

Create a local `.env` file using `.env.example` as a template.

```env
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

Replace the placeholder with your own Anthropic API key.

Never commit API credentials to GitHub.

Using the AI assistant requires API access and may incur usage charges.

### Step 5: Launch the Application

```bash
python -m streamlit run app.py
```

Open the local Streamlit application:

http://localhost:8501

The application uses the included processed DuckDB database.

The original raw dataset and large intermediate transaction CSV are excluded from the repository. Re-running the original data preparation notebooks may require downloading the raw dataset and adjusting local file paths.

A clean-environment installation has not yet been independently verified.

---

## 18. Running the Evaluation Framework

Run the factual, hallucination, and conversational evaluation:

```bash
python evaluation.py
```

Run the marketing recommendation evaluation:

```bash
python marketing_evaluation.py
```

The marketing evaluation requires manual scoring and generates new evaluation results. Back up existing results before rerunning it.

Generate evaluation comparison reports:

```bash
python compare_evaluations.py
```

AI evaluation runs require API access and may incur usage charges. Generated responses and scores may vary between runs.

---

## 19. Future Enhancements

### Release 2: Customer Retention and Lifecycle Analytics

- Repeat purchase rate analysis.
- Monthly customer retention rate.
- Customer acquisition cohort analysis.
- Cohort retention heatmaps.
- Customer retention curves.
- Time to second purchase.
- Segment-level retention analysis.
- Retention dashboard integration.
- AI-powered retention insights.

### Additional Future Opportunities

- Predictive customer lifetime value modeling.
- Customer churn propensity modeling.
- Campaign performance analytics.
- Personalized recommendation systems.
- Expanded AI evaluation datasets.
- Stronger validation of AI-generated recommendations.

---

## 20. Project Outcome

This project demonstrates the integration of customer analytics, machine learning, SQL, business intelligence, statistical experimentation, and Generative AI into a unified analytical application.

The project illustrates how historical transactional data can be transformed into customer intelligence and how AI can support business users in exploring analytical findings and developing testable marketing strategies.

It also demonstrates the importance of evaluating AI-generated insights, identifying analytical limitations, and incorporating deterministic tools to improve data grounding.

---

## Author

Kanak Sinha

MS in Business Analytics
The University of Texas at Dallas

Areas of Interest:

- Customer Insights and Analytics
- Marketing Analytics
- Business Intelligence
- Customer Segmentation
- Statistical Experimentation
- Generative AI for Business Analytics

---

## Acknowledgments

Online Retail II [Dataset].
UCI Machine Learning Repository.

https://doi.org/10.24432/C5CG6D

This project was developed for educational and portfolio demonstration purposes.
