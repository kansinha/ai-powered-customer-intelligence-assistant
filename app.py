import streamlit as st
import plotly.express as px

from analytics import (
    get_overall_metrics,
    get_segment_performance,
    get_purchasing_behavior,
    get_reactivation_opportunities,
    get_top_products,
    get_monthly_trends
)

from ai_assistant import ask_assistant

# Page configuration
st.set_page_config(
    page_title="Customer Intelligence Assistant",
    page_icon="📊",
    layout="wide"
)

# Application title
st.title("AI-Powered Customer Intelligence Assistant")

st.caption(
    "Powered by Claude AI | DuckDB | RFM | K-means Clustering"
)

st.markdown(
    """
    Explore customer behavior, identify business
    opportunities, and generate data-driven marketing
    recommendations using artificial intelligence.
    """
)

st.info("Historical retail data ending in December 2011.")

# Overall business performance
st.subheader("Overall Business Performance")

metrics = get_overall_metrics().iloc[0]

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Total Revenue",
    f"£{metrics['total_revenue']:,.2f}"
)

col2.metric(
    "Total Customers",
    f"{metrics['total_customers']:,.0f}"
)

col3.metric(
    "Total Orders",
    f"{metrics['total_orders']:,.0f}"
)

col4.metric(
    "Average Order Value",
    f"£{metrics['average_order_value']:,.2f}"
)

col5.metric(
    "Revenue per Customer",
    f"£{metrics['revenue_per_customer']:,.2f}"
)

st.divider()

# Customer segment performance
st.subheader("Customer Segment Performance")

segments = get_segment_performance()
segment_colors = {
    "Delight": "#2563EB",
    "Retain": "#14B8A6",
    "Pamper": "#8B5CF6",
    "Nurture": "#F59E0B",
    "Re-Engage": "#EF4444",
    "Upsell": "#06B6D4"
}

col1, col2 = st.columns(2)

# Chart 1: Revenue by customer segment
with col1:

    fig_revenue = px.bar(
        segments,
        x="Segment",
        y="total_revenue",
        color="Segment",
        color_discrete_map=segment_colors,  
        title="Revenue by Customer Segment",
        labels={
            "total_revenue": "Total Revenue (£)",
            "Segment": "Customer Segment"
        },
        text_auto=".3s"
    )

    fig_revenue.update_layout(
        showlegend=False,
        height=450,
        margin=dict(l=10, r=10, t=80, b=10),

        title=dict(
            x=0.5,
            y=0.95,
            xanchor="center",
            yanchor="top",
            font=dict(size=16)
        )
    )

    st.plotly_chart(
        fig_revenue,
        use_container_width=True
    )

# Chart 2: Customer distribution
with col2:

    fig_customers = px.pie(
        segments,
        names="Segment",
        values="customer_count",
        color= "Segment",
        color_discrete_map=segment_colors,
        title="Customer Distribution by Segment",
        hole=0.4
    )

    fig_customers.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    fig_customers.update_layout(
        height=450,
        margin=dict(l=10, r=10, t=80, b=10),

        title=dict(
            x=0.5,
            y=0.95,
            xanchor="center",
            yanchor="top",
            font=dict(size=16)
        ),

        legend=dict(
            orientation="v",
            x=0.80,
            y=0.5,
            xanchor="left",
            yanchor="middle",
            font=dict(size=13)
        )
    )
    st.plotly_chart(
        fig_customers,
        use_container_width=True
    )

st.divider()

# Customer purchasing behavior
st.subheader("Customer Purchasing Behavior")

behavior = get_purchasing_behavior()

col1, col2 = st.columns(2)

# Chart 1: Average order value
with col1:

    fig_aov = px.bar(
        behavior.sort_values(
            "average_order_value", ascending=False
        ),
        x="Segment",
        y="average_order_value",
        color="Segment",
        color_discrete_map=segment_colors,
        title="Average Order Value by Segment",
        labels={
            "average_order_value": "Average Order Value (£)",
            "Segment": "Customer Segment"
        },
        text_auto=".2f"
    )

    fig_aov.update_layout(
        showlegend=False,
        height=450,
        margin=dict(l=10, r=10, t=80, b=10),
        title=dict(
            x=0.5,
            y=0.95,
            xanchor="center",
            yanchor="top",
            font=dict(size=16)
        )
    )

    st.plotly_chart(
        fig_aov,
        use_container_width=True
    )

# Chart 2: Orders per customer
with col2:

    fig_frequency = px.bar(
        behavior.sort_values(
            "orders_per_customer", ascending=False
        ),
        x="Segment",
        y="orders_per_customer",
        color="Segment",
        color_discrete_map=segment_colors,
        title="Orders per Customer by Segment",
        labels={
            "orders_per_customer": "Orders per Customer",
            "Segment": "Customer Segment"
        },
        text_auto=".2f"
    )

    fig_frequency.update_layout(
        showlegend=False,
        height=450,
        margin=dict(l=10, r=10, t=80, b=10),
        title=dict(
            x=0.5,
            y=0.95,
            xanchor="center",
            yanchor="top",
            font=dict(size=16)
        )
    )

    st.plotly_chart(
        fig_frequency,
        use_container_width=True
    )

st.divider()

# Customer Health and Reactivation
st.subheader("Customer Health & Reactivation Opportunities")

health = get_reactivation_opportunities()

status_colors = {
    "Active": "#16A34A",
    "At Risk": "#F59E0B",
    "Inactive": "#EF4444"
}

# Customer health KPI cards
kpi1, kpi2, kpi3 = st.columns(3)

for col, status in zip(
    [kpi1, kpi2, kpi3],
    ["Active", "At Risk", "Inactive"]
):
    row = health[health["status"] == status].iloc[0]

    col.metric(
        label=f"{status} Customers",
        value=f"{row['customer_count']:,.0f}"
    )

    col.caption(
        f"{row['customer_share_pct']:.2f}% of customers"
    )

col1, col2 = st.columns(2)

# Chart 1: Customer health distribution
with col1:

    fig_health = px.pie(
        health,
        names="status",
        values="customer_count",
        color="status",
        color_discrete_map=status_colors,
        title="Customer Health Distribution",
        hole=0.4
    )

    fig_health.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    fig_health.update_layout(
        height=450,
        margin=dict(l=10, r=10, t=80, b=10),
        title=dict(
            x=0.5,
            y=0.95,
            xanchor="center",
            yanchor="top",
            font=dict(size=16)
        ),
        legend=dict(
            orientation="v",
            x=0.80,
            y=0.5,
            xanchor="left",
            yanchor="middle",
            font=dict(size=12)
        )
    )

    st.plotly_chart(
        fig_health,
        use_container_width=True
    )

# Chart 2: Historical revenue by status
with col2:

    fig_health_revenue = px.bar(
        health,
        x="status",
        y="historical_revenue",
        color="status",
        color_discrete_map=status_colors,
        title="Historical Revenue by Customer Status",
        labels={
            "status": "Customer Status",
            "historical_revenue": "Historical Revenue (£)"
        },
        text_auto=".3s"
    )

    fig_health_revenue.update_layout(
        showlegend=False,
        height=450,
        margin=dict(l=10, r=10, t=80, b=10),
        title=dict(
            x=0.5,
            y=0.95,
            xanchor="center",
            yanchor="top",
            font=dict(size=16)
        )
    )

    st.plotly_chart(
        fig_health_revenue,
        use_container_width=True
    )

st.divider()

# Monthly Business Performance Trends
st.subheader("Monthly Business Performance Trends")

monthly = get_monthly_trends()

col1, col2 = st.columns(2)

# Chart 1: Monthly Revenue Trend
with col1:

    fig_monthly_revenue = px.line(
        monthly,
        x="month",
        y="monthly_revenue",
        markers=True,
        title="Monthly Revenue Trend",
        labels={
            "month": "Month",
            "monthly_revenue": "Revenue (£)"
        }
    )

    fig_monthly_revenue.update_traces(
        line=dict(color="#2563EB", width=3),
        marker=dict(size=6)
    )

    fig_monthly_revenue.update_layout(
        height=450,
        margin=dict(l=10, r=10, t=80, b=10),
        title=dict(
            x=0.5,
            y=0.95,
            xanchor="center",
            yanchor="top",
            font=dict(size=16)
        ),
        hovermode="x unified"
    )

    st.plotly_chart(
        fig_monthly_revenue,
        use_container_width=True
    )

# Chart 2: Monthly Purchasing Customers
with col2:

    fig_monthly_customers = px.line(
        monthly,
        x="month",
        y="active_customers",
        markers=True,
        title="Monthly Purchasing Customers",
        labels={
            "month": "Month",
            "active_customers": "Purchasing Customers"
        }
    )

    fig_monthly_customers.update_traces(
        line=dict(color="#14B8A6", width=3),
        marker=dict(size=6)
    )

    fig_monthly_customers.update_layout(
        height=450,
        margin=dict(l=10, r=10, t=80, b=10),
        title=dict(
            x=0.5,
            y=0.95,
            xanchor="center",
            yanchor="top",
            font=dict(size=16)
        ),
        hovermode="x unified"
    )

    st.plotly_chart(
        fig_monthly_customers,
        use_container_width=True
    )

st.caption(
    "Historical retail data ending in December 2011. "
    "Partial months should be interpreted with caution."
)

st.divider()

# AI Customer Intelligence Assistant
st.subheader("AI Customer Intelligence Assistant")

st.markdown(
    "Ask business questions about your customers, "
    "explore purchasing behavior, and receive "
    "data-driven marketing recommendations."
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept business questions
question = st.chat_input(
    "Ask a business question about your customers..."
)

if question:

    # Save the user's question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # Display the user's question
    with st.chat_message("user"):
        st.markdown(question)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner(
            "Analyzing customer data and generating insights..."
        ):

            try:
                answer = ask_assistant(
                    question,
                    conversation_history=st.session_state.messages[:-1]
                )

            except Exception:
                answer = (
                    "Unable to complete the analysis. "
                    "Please check the terminal and try again."
                )

            st.markdown(answer)

    # Save the AI response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
