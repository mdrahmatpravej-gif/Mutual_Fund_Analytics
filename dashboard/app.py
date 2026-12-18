
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="FundScope | Mutual Fund Analytics",
    page_icon="📈",
    layout="wide"
)


# =====================================================
# 1. COMPLETE WEBSITE DESIGN - CSS
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');


/* GLOBAL DESIGN */

html {
    scroll-behavior: smooth;
}

html, body, [class*="css"] {
    font-family: 'Manrope', sans-serif !important;
}

.stApp {
    background: #ffffff;
    color: #26364a;
}

[data-testid="stMainBlockContainer"] {
    padding: 0 4% 3rem 4%;
    max-width: 1500px;
}

#MainMenu, footer {
    visibility: hidden;
}


/* =====================================================
   2. FULL WIDTH TOP NAVIGATION
===================================================== */

.navbar {
    display: flex;
    align-items: center;
    justify-content: space-between;

    width: 100vw;
    box-sizing: border-box;
    margin-left: calc(50% - 50vw);

    margin-top: 12px;
    margin-bottom: 10px;

    padding: 22px 4%;

    background: #ffffff;

    border-top: 3px solid #173b65;
    border-bottom: 1px solid #dce5ee;

    border-radius: 0;

    box-shadow: 0 5px 16px rgba(23, 59, 101, 0.06);
}


/* FUND SCOPE LOGO */

.brand {
    display: inline-block;

    font-family: 'Manrope', sans-serif !important;
    font-size: 28px;
    font-weight: 800;

    letter-spacing: -1.2px;

    color: #173b65;

    padding: 9px 17px;

    border: 2px solid #cbd9e8;
    border-left: 6px solid #bd4148;

    border-radius: 9px;

    background: #ffffff;

    box-shadow: 0 5px 14px rgba(23, 59, 101, 0.10);
}

.brand span {
    color: #bd4148;
    font-weight: 800;
}


/* NAVIGATION BUTTONS */

.nav-links {
    display: flex;
    align-items: center;
    gap: 10px;
}

.nav-links a {
    display: inline-block;

    text-decoration: none !important;

    color: #173b65 !important;

    font-family: 'Manrope', sans-serif !important;
    font-size: 13px;
    font-weight: 800 !important;

    letter-spacing: 0.5px;

    padding: 12px 17px;

    border: 1px solid #cbd9e8;
    border-radius: 6px;

    background: #ffffff;

    transition: all 0.25s ease;
}


/* BLUE BUTTON ON HOVER / FOCUS */

.nav-links a:hover,
.nav-links a:focus,
.nav-links a:focus-visible,
.nav-links a:active {

    background: #173b65 !important;
    color: #ffffff !important;

    border-color: #173b65;

    outline: none;

    box-shadow: 0 4px 12px rgba(23, 59, 101, 0.20);

    transform: translateY(-2px);
}


/* =====================================================
   3. HERO BANNER
===================================================== */

.hero {

    margin-top: 18px;

    min-height: 390px;

    border-radius: 9px;

    padding: 65px 55px;

    display: flex;
    align-items: center;

    background:

      linear-gradient(
        90deg,
        rgba(10, 36, 65, .94),
        rgba(18, 65, 103, .70),
        rgba(15, 42, 68, .25)
      ),

      url("https://images.unsplash.com/photo-1521737711867-e3b97375f902?auto=format&fit=crop&w=1800&q=85");

    background-size: cover;
    background-position: center;

    box-shadow: 0 8px 22px rgba(10, 36, 65, 0.12);
}

.hero-content {
    max-width: 650px;
}

.hero-tag {

    display: inline-block;

    color: #f2c4c4;

    font-size: 12px;
    font-weight: 800;

    letter-spacing: 2px;

    text-transform: uppercase;

    padding: 9px 13px;

    border: 1px solid rgba(255,255,255,0.35);

    border-radius: 4px;

    background: rgba(255,255,255,0.08);
}

.hero h1.hero-title {

    font-family: 'Manrope', sans-serif !important;

    color: #ffffff !important;

    font-size: 44px !important;

    font-weight: 800 !important;

    line-height: 1.25 !important;

    letter-spacing: -1.5px !important;

    text-shadow: 0 3px 15px rgba(0,0,0,0.35);

    margin: 20px 0 !important;

    max-width: 650px;
}

.hero h1.hero-title::after {

    content: "";

    display: block;

    width: 75px;
    height: 4px;

    background: #bd4148;

    border-radius: 5px;

    margin-top: 20px;
}

.hero p {

    color: #e5edf5 !important;

    font-family: 'Manrope', sans-serif !important;

    font-size: 15px;

    line-height: 1.8;

    font-weight: 500;
}

.hero-button {

    display: inline-block;

    background: #bd4148;

    color: white !important;

    text-decoration: none !important;

    padding: 14px 25px;

    margin-top: 14px;

    border-radius: 5px;

    font-size: 13px;

    font-weight: 800;

    letter-spacing: 0.5px;

    border: 1px solid rgba(255,255,255,0.25);

    transition: 0.3s ease;
}

.hero-button:hover {

    background: #173b65;

    border-color: #ffffff;

    transform: translateY(-2px);
}


/* =====================================================
   4. SECTION HEADINGS
===================================================== */

.section-heading {

    text-align: center;

    padding: 38px 0 18px;
}

.section-heading h2 {

    color: #183c63;

    font-family: 'Manrope', sans-serif !important;

    font-size: 26px;

    font-weight: 800;
}

.section-heading p {

    color: #778597;

    font-size: 13px;

    font-weight: 500;
}


/* =====================================================
   5. PROCESS CIRCLES
===================================================== */

.process {

    display: flex;

    justify-content: center;

    align-items: center;

    flex-wrap: wrap;

    gap: 20px;

    padding: 20px 0 35px;
}

.process-item {

    text-align: center;

    width: 125px;
}

.circle {

    width: 76px;
    height: 76px;

    margin: auto;

    border-radius: 50%;

    border: 2px solid #c7d7e8;

    display: flex;

    align-items: center;

    justify-content: center;

    color: #1c4d78;

    font-size: 22px;

    font-weight: 800;

    background: #f5f9fd;

    box-shadow: 0 4px 12px rgba(23, 59, 101, 0.07);
}

.process-item p {

    color: #43566c;

    font-size: 11px;

    font-weight: 800;

    margin-top: 12px;
}


/* =====================================================
   6. KPI CARDS
===================================================== */

[data-testid="stMetric"] {

    background: #f8fafc;

    border: 1px solid #dce5ee;

    border-bottom: 3px solid #cbd9e8;

    border-radius: 8px;

    padding: 20px;

    box-shadow: 0 3px 10px rgba(20, 50, 80, .04);
}

[data-testid="stMetricLabel"] {

    color: #66778a !important;

    font-weight: 700 !important;
}

[data-testid="stMetricValue"] {

    color: #173b65 !important;

    font-weight: 800 !important;
}


/* GENERAL HEADINGS */

h1, h2, h3 {

    color: #173b65 !important;

    font-family: 'Manrope', sans-serif !important;

    font-weight: 800 !important;
}


/* DATA TABLE */

[data-testid="stDataFrame"] {

    border: 1px solid #dce5ee;

    border-radius: 8px;
}


/* SIDEBAR */

[data-testid="stSidebar"] {

    background: #f1f5f9;
}


/* DIVIDER */

hr {

    border-color: #e2e8f0;
}


/* =====================================================
   7. SEPARATE FUND COMPARISON SECTION
===================================================== */

.comparison-section {

    background: #f5f8fc;

    border: 1px solid #d8e3ef;

    border-left: 5px solid #173b65;

    border-radius: 10px;

    padding: 25px;

    margin: 25px 0 18px;

    box-shadow: 0 5px 18px rgba(23, 59, 101, 0.06);
}

.comparison-section h2 {

    margin-top: 0;

    color: #173b65;

    font-size: 25px;

    font-weight: 800;
}

.comparison-section p {

    color: #718096;

    font-size: 13px;

    margin-bottom: 0;
}


/* =====================================================
   8. FLOATING SCROLL TO TOP BUTTON
===================================================== */

.scroll-top {

    position: fixed;

    right: 22px;

    bottom: 28px;

    z-index: 9999;

    width: 48px;
    height: 48px;

    display: flex;

    align-items: center;

    justify-content: center;

    background: #173b65;

    color: #ffffff !important;

    text-decoration: none !important;

    border: 2px solid #bd4148;

    border-radius: 50%;

    font-size: 23px;

    font-weight: 800;

    box-shadow: 0 5px 16px rgba(0,0,0,0.18);

    transition: 0.3s ease;
}

.scroll-top:hover {

    background: #bd4148;

    transform: translateY(-4px);
}


/* =====================================================
   9. PROFESSIONAL FOOTER
===================================================== */

.footer {

    margin-top: 35px;

    padding: 38px 20px 25px;

    text-align: center;

    background: #f2f6fa;

    border: 1px solid #dce5ee;

    border-top: 4px solid #1d4e78;

    border-radius: 8px;
}

.footer-logo {

    font-family: 'Manrope', sans-serif;

    font-size: 27px;

    font-weight: 800;

    color: #173b65;

    letter-spacing: -1px;
}

.footer-logo span {

    color: #bd4148;
}

.footer-tagline {

    color: #43566c;

    font-size: 13px;

    font-weight: 700;

    margin-top: 9px;
}

.footer-tech {

    color: #778597;

    font-size: 12px;

    margin-top: 12px;
}

.footer-bottom {

    color: #8996a5;

    font-size: 11px;

    margin-top: 23px;

    padding-top: 17px;

    border-top: 1px solid #dce5ee;
}


/* =====================================================
   10. RESPONSIVE DESIGN
===================================================== */

@media (max-width: 768px) {

    .navbar {

        flex-direction: column;

        gap: 17px;

        padding: 20px 12px;
    }

    .nav-links {

        flex-wrap: wrap;

        justify-content: center;

        gap: 6px;
    }

    .nav-links a {

        font-size: 10px;

        padding: 8px;
    }

    .brand {

        font-size: 25px;
    }

    .hero {

        padding: 35px 25px;

        min-height: 350px;
    }

    .hero h1.hero-title {

        font-size: 32px !important;
    }

    .scroll-top {

        right: 12px;

        bottom: 15px;
    }

}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 11. LOAD PROJECT DATA
# =====================================================

performance = pd.read_csv(
    "reports/fund_performance.csv"
)

risk = pd.read_csv(
    "reports/fund_risk_analysis.csv"
)

nav = pd.read_csv(
    "data/raw/all_funds_nav.csv"
)

monthly = pd.read_csv(
    "reports/monthly_return_analysis.csv"
)


# MERGE PERFORMANCE AND RISK

comparison = pd.merge(
    performance,
    risk,
    on="Fund Name"
)


# DATE CONVERSION

nav["date"] = pd.to_datetime(
    nav["date"]
)

monthly["Month"] = monthly["Month"].astype(str)


# =====================================================
# 12. TOP PAGE ANCHOR
# =====================================================

st.html("""
<div id="top"></div>
""")


# =====================================================
# 13. FULL WIDTH NAVIGATION
# =====================================================

st.html("""
<div class="navbar">

    <div class="brand">
        Fund<span>Scope</span>
    </div>

    <div class="nav-links">

        <a href="#top">HOME</a>

        <a href="#analytics">ANALYTICS</a>

        <a href="#performance">PERFORMANCE</a>

        <a href="#about">ABOUT</a>

    </div>

</div>
""")


# =====================================================
# 14. HERO SECTION
# =====================================================

st.html("""
<div class="hero">

    <div class="hero-content">

        <div class="hero-tag">
            INTELLIGENT FINANCIAL ANALYTICS
        </div>

        <h1 class="hero-title">
            Turn Financial Data Into Smarter Insights
        </h1>

        <p>
            Analyse mutual fund performance with confidence.
            Track historical NAV trends, compare investment returns,
            evaluate volatility and uncover meaningful insights
            through powerful data analytics.
        </p>

        <a class="hero-button" href="#analytics">
            EXPLORE ANALYTICS →
        </a>

    </div>

</div>
""")


# =====================================================
# 15. OUR ANALYTICS APPROACH
# =====================================================

st.html("""
<div class="section-heading">

    <h2>Our Analytics Approach</h2>

    <p>
        From raw financial data to meaningful investment insights
    </p>

</div>


<div class="process">

    <div class="process-item">

        <div class="circle">01</div>

        <p>DATA COLLECTION</p>

    </div>


    <div class="process-item">

        <div class="circle">02</div>

        <p>DATA CLEANING</p>

    </div>


    <div class="process-item">

        <div class="circle">03</div>

        <p>PERFORMANCE</p>

    </div>


    <div class="process-item">

        <div class="circle">04</div>

        <p>RISK ANALYSIS</p>

    </div>


    <div class="process-item">

        <div class="circle">05</div>

        <p>COMPARISON</p>

    </div>

</div>
""")


# =====================================================
# 16. ANALYTICS DASHBOARD
# =====================================================

st.html("""
<div id="analytics"></div>
""")

st.html("""
<div class="section-heading">

    <h2>Mutual Fund Analytics Dashboard</h2>

    <p>
        Historical data analysis and performance monitoring
    </p>

</div>
""")


# =====================================================
# 17. KPI CARDS
# =====================================================

a, b, c, d = st.columns(4)


a.metric(
    "Funds Analysed",
    len(comparison)
)


b.metric(
    "NAV Records",
    f"{len(nav):,}"
)


c.metric(
    "Highest Historical Return",
    f"{comparison['Total Return (%)'].max():.2f}%"
)


d.metric(
    "Lowest Daily Volatility",
    f"{comparison['Daily Volatility (%)'].min():.4f}%"
)


# =====================================================
# 18. SEPARATE FUND COMPARISON SECTION
# =====================================================

st.markdown("---")

st.html("""
<div class="comparison-section">

    <h2>Fund Performance Comparison</h2>

    <p>
        Compare historical returns and daily volatility
        across different mutual funds.
    </p>

</div>
""")

st.dataframe(
    comparison.sort_values(
        "Total Return (%)",
        ascending=False
    ),
    use_container_width=True,
    hide_index=True
)


# =====================================================
# 19. HISTORICAL PERFORMANCE GRAPH
# =====================================================

st.html("""
<div id="performance"></div>
""")

st.markdown("---")

st.header(
    "Historical Performance"
)

st.caption(
    "Explore historical NAV returns across the selected mutual funds."
)


perf_chart = px.bar(

    comparison.sort_values(
        "Total Return (%)",
        ascending=False
    ),

    x="Fund Name",

    y="Total Return (%)",

    text="Total Return (%)",

    color="Total Return (%)",

    color_continuous_scale=[
        "#b7d3ed",
        "#174d7a"
    ],

    title="Total Historical NAV Return"
)


perf_chart.update_traces(

    texttemplate="%{text:.1f}%",

    textposition="outside"
)


perf_chart.update_layout(

    template="plotly_white",

    height=430,

    showlegend=False,

    coloraxis_showscale=False,

    xaxis_title="Mutual Fund",

    yaxis_title="Total Return (%)",

    margin=dict(
        b=110,
        t=65
    ),

    font=dict(
        family="Manrope",
        color="#34465c"
    )
)


st.plotly_chart(
    perf_chart,
    use_container_width=True
)


# =====================================================
# 20. RISK AND VOLATILITY GRAPH
# =====================================================

st.header(
    "Risk & Volatility Analysis"
)

st.caption(
    "Understand historical daily NAV volatility across funds."
)


risk_chart = px.bar(

    comparison.sort_values(
        "Daily Volatility (%)",
        ascending=False
    ),

    x="Fund Name",

    y="Daily Volatility (%)",

    color="Daily Volatility (%)",

    color_continuous_scale=[
        "#b8e4dc",
        "#087d70"
    ],

    title="Daily NAV Volatility"
)


risk_chart.update_layout(

    template="plotly_white",

    height=400,

    showlegend=False,

    coloraxis_showscale=False,

    margin=dict(
        b=110,
        t=60
    ),

    font=dict(
        family="Manrope",
        color="#34465c"
    )
)


st.plotly_chart(
    risk_chart,
    use_container_width=True
)


# =====================================================
# 21. INDIVIDUAL MUTUAL FUND ANALYSIS
# =====================================================

st.markdown("---")

st.header(
    "Explore Individual Mutual Funds"
)

st.caption(
    "Select a fund to explore its NAV history and monthly returns."
)


selected_fund = st.selectbox(

    "Choose a Mutual Fund",

    sorted(
        nav["fund_name"].unique()
    )
)


fund_data = nav[
    nav["fund_name"] == selected_fund
].copy()


fund_data = fund_data.sort_values(
    "date"
)


fund_row = comparison[
    comparison["Fund Name"] == selected_fund
].iloc[0]


# INDIVIDUAL FUND METRICS

x, y, z = st.columns(3)


x.metric(
    "First NAV",
    f"{fund_row['First NAV']:.4f}"
)


y.metric(
    "Latest NAV",
    f"{fund_row['Latest NAV']:.4f}"
)


z.metric(
    "Historical Return",
    f"{fund_row['Total Return (%)']:.2f}%"
)


# =====================================================
# 22. HISTORICAL NAV TREND
# =====================================================

st.subheader(
    "Historical NAV Trend"
)


nav_chart = px.line(

    fund_data,

    x="date",

    y="nav",

    title=f"{selected_fund} - NAV History",

    labels={
        "date": "Date",
        "nav": "NAV"
    }
)


nav_chart.update_traces(

    line=dict(
        color="#245d8c",
        width=2.5
    )
)


nav_chart.update_layout(

    template="plotly_white",

    height=420,

    hovermode="x unified",

    font=dict(
        family="Manrope",
        color="#34465c"
    )
)


st.plotly_chart(
    nav_chart,
    use_container_width=True
)


# =====================================================
# 23. MONTHLY RETURN TREND
# =====================================================

st.subheader(
    "Monthly Return Trend"
)


fund_monthly = monthly[
    monthly["fund_name"] == selected_fund
].dropna(
    subset=["Monthly Return (%)"]
)


monthly_chart = px.line(

    fund_monthly,

    x="Month",

    y="Monthly Return (%)",

    title=f"{selected_fund} - Monthly Returns",

    labels={
        "Month": "Month",
        "Monthly Return (%)": "Return (%)"
    }
)


monthly_chart.add_hline(

    y=0,

    line_dash="dash",

    line_color="#8996a5"
)


monthly_chart.update_traces(

    line=dict(
        color="#bd4148",
        width=2
    )
)


monthly_chart.update_layout(

    template="plotly_white",

    height=400,

    hovermode="x unified",

    font=dict(
        family="Manrope",
        color="#34465c"
    )
)


st.plotly_chart(
    monthly_chart,
    use_container_width=True
)


# =====================================================
# 24. PROFESSIONAL FOOTER
# =====================================================

st.html("""
<div id="about"></div>

<div class="footer">

    <div class="footer-logo">

        Fund<span>Scope</span>

    </div>


    <div class="footer-tagline">

        Turning Financial Data Into Meaningful Insights

    </div>


    <div style="
        margin: 22px auto;
        padding: 15px;
        max-width: 400px;
        background: white;
        border: 1px solid #dce5ee;
        border-radius: 8px;
    ">

        <div style="
            color: #778597;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 1px;
        ">

            DEVELOPED BY

        </div>


        <div style="
            color: #173b65;
            font-size: 19px;
            font-weight: 800;
            margin-top: 7px;
        ">

            Md Rahmat Pravej

        </div>


        <div style="
            color: #778597;
            font-size: 12px;
            margin-top: 5px;
        ">

            B.Tech | Computer Science & Engineering

        </div>

    </div>


    <div class="footer-tech">

        Python | Pandas | Plotly | SQL | Streamlit

    </div>


    <div class="footer-bottom">

        Educational Data Analysis Project.

        Historical performance does not guarantee future returns.

        <br><br>

        © 2026 FundScope. All Rights Reserved.

    </div>

</div>
""")


# =====================================================
# 25. FLOATING SCROLL TO TOP BUTTON
# =====================================================

st.html("""
<a
    class="scroll-top"
    href="#top"
    title="Back to Top"
>
    ↑
</a>
""")
