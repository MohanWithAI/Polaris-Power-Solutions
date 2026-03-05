import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------
# Page Config
# ---------------------------

st.set_page_config(
    page_title="Solar Savings Calculator",
    page_icon="☀",
    layout="wide"
)

# ---------------------------
# Header
# ---------------------------

st.markdown(
"""
<h1 style='text-align:center;'>☀ Solar Savings Calculator</h1>
<p style='text-align:center;'>Find out how much you can save with solar energy</p>
""",
unsafe_allow_html=True
)

st.info("Service available only in Chennai, Chengalpattu, Tiruvallur & Kanchipuram")

st.divider()

# ---------------------------
# User Inputs
# ---------------------------

col1, col2 = st.columns(2)

with col1:
    city = st.selectbox(
        "Select Your Location",
        ["Chennai","Chengalpattu","Tiruvallur","Kanchipuram"]
    )

with col2:
    bill = st.number_input(
        "Bi-Monthly EB Bill (₹)",
        min_value=500,
        step=100,
        value=2000
    )

calculate = st.button("Calculate Now")

# ---------------------------
# Solar Calculation
# ---------------------------

def solar_calc(bill):

    monthly_bill = bill / 2

    monthly_units = monthly_bill / 7

    solar_kw = round(monthly_units / 130)

    if solar_kw < 1:
        solar_kw = 1

    system_cost = solar_kw * 60000

    if solar_kw == 1:
        subsidy = 30000
    elif solar_kw == 2:
        subsidy = 60000
    else:
        subsidy = 78000

    net_cost = system_cost - subsidy

    roof_area = solar_kw * 100

    yearly_savings = monthly_bill * 12

    payback = net_cost / yearly_savings

    return solar_kw, system_cost, subsidy, net_cost, roof_area, yearly_savings, payback

# ---------------------------
# Lead Form
# ---------------------------

if calculate:

    st.session_state["lead_form"] = True

if "lead_form" in st.session_state:

    st.divider()

    st.subheader("Enter your details to view results")

    name = st.text_input("Full Name")

    phone = st.text_input("Phone Number")

    if st.button("Show Results"):

        solar_kw, system_cost, subsidy, net_cost, roof_area, yearly_savings, payback = solar_calc(bill)

        st.success("Your Solar Estimate")

        # ---------------------------
        # Metrics
        # ---------------------------

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Solar System", f"{solar_kw} kW")

        col2.metric("System Cost", f"₹{system_cost:,.0f}")

        col3.metric("Government Subsidy", f"₹{subsidy:,.0f}")

        col4.metric("Roof Area", f"{roof_area} sq ft")

        st.metric("Your Investment", f"₹{net_cost:,.0f}")

        st.metric("Payback Period", f"{payback:.1f} Years")

        st.divider()

        # ---------------------------
        # Graph 1 — Savings Over 25 Years
        # ---------------------------

        st.subheader("Solar Savings Over 25 Years")

        years = list(range(1,26))

        savings = [yearly_savings*y for y in years]

        df = pd.DataFrame({
            "Year": years,
            "Savings": savings
        })

        fig = px.line(
            df,
            x="Year",
            y="Savings",
            markers=True
        )

        st.plotly_chart(fig, use_container_width=True)

        # ---------------------------
        # Graph 2 — Electricity vs Solar
        # ---------------------------

        st.subheader("Electricity Cost vs Solar Investment")

        pie_df = pd.DataFrame({
            "Category": ["Electricity Cost (25 yrs)", "Solar Investment"],
            "Amount": [yearly_savings*25, net_cost]
        })

        pie = px.pie(
            pie_df,
            names="Category",
            values="Amount"
        )

        st.plotly_chart(pie, use_container_width=True)

        st.divider()

        st.success("Our solar expert will contact you for a free site visit.")