import duckdb
from pathlib import Path

# Define database location
PROJECT_ROOT = Path(__file__).resolve().parent

DATABASE_PATH = (
    PROJECT_ROOT / "Data" / "Processed"
    / "customer_analytics.duckdb"
)

# Database connection
def get_connection():
    return duckdb.connect(
        str(DATABASE_PATH),
        read_only=True
    )

# Business Question 1: Overall business performance
def get_overall_metrics():

    with get_connection() as conn:
        return conn.execute("""
            SELECT
                ROUND(SUM(Revenue), 2) AS total_revenue,

                COUNT(DISTINCT "Customer ID")
                    AS total_customers,

                COUNT(DISTINCT Invoice)
                    AS total_orders,

                ROUND(
                    SUM(Revenue) /
                    NULLIF(COUNT(DISTINCT Invoice), 0), 2
                ) AS average_order_value,

                ROUND(
                    SUM(Revenue) /
                    NULLIF(COUNT(DISTINCT "Customer ID"), 0), 2
                ) AS revenue_per_customer

            FROM transactions
        """).df()

def get_segment_performance():

    with get_connection() as conn:
        return conn.execute("""
            SELECT
                Segment,
                COUNT(*) AS customer_count,

                ROUND(COUNT(*) * 100.0 /
                    SUM(COUNT(*)) OVER(), 2)
                    AS customer_share_pct,

                ROUND(SUM(Monetary), 2)
                    AS total_revenue,

                ROUND(SUM(Monetary) * 100.0 /
                    SUM(SUM(Monetary)) OVER(), 2)
                    AS revenue_share_pct,

                ROUND(AVG(Recency), 2) AS avg_recency,
                ROUND(AVG(Frequency), 2) AS avg_frequency,
                ROUND(AVG(Monetary), 2) AS revenue_per_customer

            FROM customer_segments
            GROUP BY Segment
            ORDER BY total_revenue DESC
        """).df()

def get_purchasing_behavior():

    with get_connection() as conn:
        return conn.execute("""
            WITH purchasing_metrics AS (
                SELECT
                    s.Segment,

                    COUNT(DISTINCT t."Customer ID")
                        AS customer_count,

                    COUNT(DISTINCT t.Invoice)
                        AS total_orders,

                    ROUND(SUM(t.Revenue), 2)
                        AS total_revenue,

                    ROUND(SUM(t.Revenue) /
                        NULLIF(COUNT(DISTINCT t.Invoice), 0), 2)
                        AS average_order_value,

                    ROUND(SUM(t.Quantity) * 1.0 /
                        NULLIF(COUNT(DISTINCT t.Invoice), 0), 2)
                        AS units_per_order,

                    ROUND(COUNT(DISTINCT t.Invoice) * 1.0 /
                        NULLIF(COUNT(DISTINCT t."Customer ID"), 0), 2)
                        AS orders_per_customer

                FROM transactions t
                INNER JOIN customer_segments s
                    ON t."Customer ID" = s."Customer ID"

                GROUP BY s.Segment
            )

            SELECT
                *,

                RANK() OVER (
                    ORDER BY average_order_value DESC
                    NULLS LAST
                ) AS aov_rank,

                RANK() OVER (
                    ORDER BY orders_per_customer DESC
                    NULLS LAST
                ) AS purchase_frequency_rank,

                RANK() OVER (
                    ORDER BY units_per_order DESC
                    NULLS LAST
                ) AS units_per_order_rank

            FROM purchasing_metrics
            ORDER BY aov_rank, Segment
        """).df()
    
def get_reactivation_opportunities():

    with get_connection() as conn:
        return conn.execute("""
            WITH customer_status AS (
                SELECT
                    "Customer ID",
                    Segment,
                    Recency,
                    Monetary,

                    CASE
                        WHEN Recency < 90 THEN 'Active'
                        WHEN Recency < 180 THEN 'At Risk'
                        ELSE 'Inactive'
                    END AS status

                FROM customer_segments
            )

            SELECT
                status,
                COUNT(*) AS customer_count,

                ROUND(COUNT(*) * 100.0 /
                    SUM(COUNT(*)) OVER(), 2)
                    AS customer_share_pct,

                ROUND(SUM(Monetary), 2)
                    AS historical_revenue,

                ROUND(AVG(Monetary), 2)
                    AS revenue_per_customer,

                ROUND(AVG(Recency), 2)
                    AS avg_recency

            FROM customer_status
            GROUP BY status
            ORDER BY avg_recency
        """).df()
def get_segment_health_breakdown():

    with get_connection() as conn:
        return conn.execute("""
            SELECT
                Segment,

                COUNT(*) FILTER (
                    WHERE Recency < 90
                ) AS active_customers,

                COUNT(*) FILTER (
                    WHERE Recency >= 90
                    AND Recency < 180
                ) AS at_risk_customers,

                COUNT(*) FILTER (
                    WHERE Recency >= 180
                ) AS inactive_customers,

                COUNT(*) AS total_customers,

                ROUND(
                    COUNT(*) FILTER (
                        WHERE Recency < 90
                    ) * 100.0 / COUNT(*), 2
                ) AS active_pct,

                ROUND(
                    COUNT(*) FILTER (
                        WHERE Recency >= 90
                        AND Recency < 180
                    ) * 100.0 / COUNT(*), 2
                ) AS at_risk_pct,

                ROUND(
                    COUNT(*) FILTER (
                        WHERE Recency >= 180
                    ) * 100.0 / COUNT(*), 2
                ) AS inactive_pct

            FROM customer_segments
            GROUP BY Segment
            ORDER BY total_customers DESC
        """).df()

def get_top_products():

    with get_connection() as conn:
        return conn.execute("""
            WITH segment_size AS (
                SELECT
                    Segment,
                    COUNT(*) AS total_customers
                FROM customer_segments
                GROUP BY Segment
            ),

            product_performance AS (
                SELECT
                    s.Segment,
                    t.StockCode,
                    MAX(t.Description) AS product_name,
                    SUM(t.Quantity) AS units_sold,
                    ROUND(SUM(t.Revenue), 2) AS product_revenue,
                    COUNT(DISTINCT t."Customer ID") AS unique_buyers

                FROM transactions t
                INNER JOIN customer_segments s
                    ON t."Customer ID" = s."Customer ID"

                GROUP BY s.Segment, t.StockCode
            ),

            ranked_products AS (
                SELECT
                    p.*,

                    ROUND(p.unique_buyers * 100.0 /
                        ss.total_customers, 2)
                        AS customer_penetration_pct,

                    ROW_NUMBER() OVER (
                        PARTITION BY p.Segment
                        ORDER BY p.product_revenue DESC,
                                 p.StockCode
                    ) AS product_rank

                FROM product_performance p
                INNER JOIN segment_size ss
                    ON p.Segment = ss.Segment
            )

            SELECT *
            FROM ranked_products
            WHERE product_rank <= 5
            ORDER BY Segment, product_rank
        """).df()

def get_monthly_trends():

    with get_connection() as conn:
        return conn.execute("""
            WITH monthly_metrics AS (
                SELECT
                    DATE_TRUNC('month', InvoiceDate) AS month,
                    ROUND(SUM(Revenue), 2) AS monthly_revenue,

                    COUNT(DISTINCT "Customer ID")
                        AS active_customers,

                    COUNT(DISTINCT Invoice) AS total_orders,

                    ROUND(SUM(Revenue) /
                        NULLIF(COUNT(DISTINCT Invoice), 0), 2)
                        AS average_order_value,

                    ROUND(COUNT(DISTINCT Invoice) * 1.0 /
                        NULLIF(COUNT(DISTINCT "Customer ID"), 0), 2)
                        AS purchase_frequency

                FROM transactions
                GROUP BY DATE_TRUNC('month', InvoiceDate)
            ),

            monthly_comparison AS (
                SELECT *,
                    LAG(monthly_revenue) OVER (
                        ORDER BY month
                    ) AS previous_month_revenue

                FROM monthly_metrics
            )

            SELECT *,
                ROUND(
                    (monthly_revenue - previous_month_revenue)
                    * 100.0 /
                    NULLIF(previous_month_revenue, 0), 2
                ) AS mom_revenue_growth_pct

            FROM monthly_comparison
            ORDER BY month
        """).df()

if __name__ == "__main__":

    functions = {
        "Overall Metrics": get_overall_metrics,
        "Segment Performance": get_segment_performance,
        "Purchasing Behavior": get_purchasing_behavior,
        "Reactivation Opportunities": get_reactivation_opportunities,
        "Top Products": get_top_products,
        "Monthly Trends": get_monthly_trends
    }

    for name, function in functions.items():

        try:
            result = function()
            print(f"PASS: {name} | Rows: {len(result)}")

        except Exception as e:
            print(f"FAIL: {name} | Error: {e}")