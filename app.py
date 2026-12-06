import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import time

# ==========================================
# 1. PAGE SETUP & CUSTOM CSS
# ==========================================
st.set_page_config(
    page_title="Meena's Superstore Dashboard",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

/* ===== GLOBAL ===== */
.stApp {
    background: #f4f7fb !important; /* Light Blue/Gray Background */
    color: #1e293b;
    font-family: 'Inter', sans-serif !important;
}

#MainMenu, footer, header {
    visibility: hidden;
}

/* ===== MAIN CONTENT ===== */
.block-container {
    padding: 2rem 2.5rem 2rem 2.5rem;
    max-width: 1600px;
}


/* ===== PREMIUM SIDEBAR ===== */

[data-testid="stSidebar"] {
    background: #ffffff !important;
    border-right: 1px solid #e8eaf3;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}

[data-testid="stSidebar"] * {
    color: #334155;
}

/* Sidebar headings */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #172554 !important;
    font-weight: 750 !important;
}

/* Sidebar normal text */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #475569;
}

/* Brand heading */
.sidebar-brand {
    font-size: 23px;
    font-weight: 800;
    color: #312e81;
    letter-spacing: -0.7px;
}

.sidebar-subtitle {
    font-size: 12px;
    color: #94a3b8;
    margin-top: 3px;
}

/* Sidebar buttons */
[data-testid="stSidebar"] .stButton button {
    background: #f1f0ff;
    color: #4f46e5 !important;
    border: 1px solid #e0e7ff;
    border-radius: 10px;
    font-weight: 700;
    height: 42px;
}

[data-testid="stSidebar"] .stButton button:hover {
    background: #4f46e5;
    color: white !important;
    border-color: #4f46e5;
}

/* Input fields */
[data-testid="stSidebar"] input {
    border-radius: 9px !important;
}

/* Dropdown */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: #f8faff;
    border: 1px solid #e2e8f0;
    border-radius: 9px;
}

/* Multiselect selected tags */
[data-testid="stSidebar"] [data-baseweb="tag"] {
    background-color: #e0f2fe !important; /* Light Blue Background */
    border: 1px solid #bae6fd !important;
    border-radius: 6px !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] span,
[data-testid="stSidebar"] [data-baseweb="tag"] div {
    color: #0369a1 !important; /* Dark Blue Text */
    font-weight: 600 !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] svg {
    fill: #0369a1 !important; /* Dark Blue Cross Icon */
}

/* Slider */
[data-testid="stSidebar"] [data-baseweb="slider"] {
    padding-top: 10px;
}

/* Sidebar dividers */
[data-testid="stSidebar"] hr {
    border-color: #edf0f6;
    margin: 20px 0;
}

/* Section labels */
.sidebar-section {
    color: #64748b;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.2px;
    margin: 10px 0 12px 0;
}


/* ===== HEADINGS ===== */
h1 {
    color: #172554 !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

h2, h3 {
    color: #1e293b !important;
    font-weight: 700 !important;
}

/* ===== METRIC CARDS ===== */
[data-testid="stMetric"] {
    background: white;
    padding: 22px 20px;
    border-radius: 14px;
    border: 1px solid #e5eaf2;
    box-shadow: 0 4px 15px rgba(15, 23, 42, 0.04);
    transition: all 0.2s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 22px rgba(15, 23, 42, 0.09);
}

[data-testid="stMetricLabel"] {
    color: #64748b !important;
    font-size: 14px !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #172554 !important;
    font-size: 27px !important;
    font-weight: 800 !important;
}

/* ===== CHART CONTAINERS ===== */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: white;
    border-radius: 14px;
    border: 1px solid #e5eaf2;
    box-shadow: 0 4px 15px rgba(15, 23, 42, 0.03);
}

/* ===== BUTTONS ===== */
.stButton > button {
    border-radius: 9px;
    border: none;
    background: #4f46e5;
    color: white;
    font-weight: 600;
    padding: 9px 18px;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #3730a3;
    color: white;
    border: none;
}

/* ===== INPUTS ===== */
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 9px;
}

/* ===== DATAFRAME ===== */
[data-testid="stDataFrame"] {
    border: 1px solid #e5eaf2;
    border-radius: 12px;
    overflow: hidden;
}

/* ===== DIVIDERS ===== */
hr {
    border-color: #e2e8f0;
}

/* ===== CAPTIONS ===== */
.stCaption {
    color: #64748b;
}

/* ===== RESPONSIVE ===== */
@media (max-width: 768px) {
    .block-container {
        padding: 1rem;
    }

    [data-testid="stMetricValue"] {
        font-size: 21px !important;
    }
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 2. LOGIN & SESSION PERSISTENCE
# ==========================================
INACTIVITY_TIMEOUT = 600  # 10 minutes in seconds

if "logged_in" not in st.session_state:
    if st.query_params.get("auth") == "true":
        st.session_state.logged_in = True
    else:
        st.session_state.logged_in = False

if "last_activity" not in st.session_state:
    st.session_state.last_activity = time.time()

def perform_logout():
    st.session_state.logged_in = False
    if "auth" in st.query_params:
        del st.query_params["auth"]
    st.rerun()

def login_page():
    st.markdown("<h1 style='text-align: center; margin-top: 50px;'>🔐 Admin Login</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: gray;'>Please log in to access the Superstore Dashboard</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submit = st.form_submit_button("Login", use_container_width=True)
            
            if submit:
                if username == "admin" and password == "admin123":
                    st.session_state.logged_in = True
                    st.session_state.last_activity = time.time()
                    st.query_params["auth"] = "true"
                    st.success("Login Successful!")
                    st.rerun()
                else:
                    st.error("Invalid Username or Password")
        
        st.markdown("<br><hr>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center; font-size: 14px; color: gray;'>Developed with ❤️ by <b>Meena Sharma</b></p>", unsafe_allow_html=True)

if not st.session_state.logged_in:
    login_page()
    st.stop()

# ==========================================
# 3. INACTIVITY CHECKER
# ==========================================
@st.fragment(run_every="30s")
def check_inactivity():
    if time.time() - st.session_state.last_activity > INACTIVITY_TIMEOUT:
        st.warning("Session expired due to inactivity. Please login again.")
        perform_logout()

st.session_state.last_activity = time.time()
check_inactivity()

# ==========================================
# 4. DATA LOADING
# ==========================================
@st.cache_data
def load_data():
    df = pd.read_csv("Superstore.csv", encoding="latin-1")
    if "Order Date" in df.columns:
        df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True, errors="coerce")
    return df

try:
    df = load_data()
except FileNotFoundError:
    st.error("Dataset not found! Please place the 'Superstore.csv' file in the project folder.")
    st.stop()

# ==========================================
# PREMIUM SIDEBAR
# ==========================================

with st.sidebar:

    # BRAND HEADER (FIXED INDENTATION)
    st.markdown("""
<div style="padding: 8px 0 18px 0; display:flex; align-items:center; gap:12px;">
    <div style="background:#eeedff; width:48px; height:48px; border-radius:13px; display:flex; align-items:center; justify-content:center; font-size:26px;">🛒</div>
    <div>
        <div class="sidebar-brand">Superstore</div>
        <div class="sidebar-subtitle">SALES ANALYTICS PLATFORM</div>
    </div>
</div>
""", unsafe_allow_html=True)

    # LOGOUT
    if st.button("↪  Logout", use_container_width=True):
        perform_logout()

    st.divider()

    # CURRENCY SETTINGS
    st.markdown('<div class="sidebar-section">💱 CURRENCY SETTINGS</div>', unsafe_allow_html=True)

    currency_option = st.selectbox(
        "Display Currency",
        ["USD ($)", "INR (₹)", "EUR (€)"],
        label_visibility="visible"
    )

    exchange_rates = {
        "USD ($)": {"rate": 1.0, "symbol": "$"},
        "INR (₹)": {"rate": 83.50, "symbol": "₹"},
        "EUR (€)": {"rate": 0.92, "symbol": "€"}
    }

    conversion_rate = exchange_rates[currency_option]["rate"]
    currency_symbol = exchange_rates[currency_option]["symbol"]

    df["Converted_Sales"] = df["Sales"] * conversion_rate

    st.divider()

    # FILTER OPTIONS
    st.markdown('<div class="sidebar-section">⚙️ DATA FILTERS</div>', unsafe_allow_html=True)

    region_filter = st.multiselect(
        "🌍 Region",
        options=sorted(df["Region"].dropna().unique()),
        default=sorted(df["Region"].dropna().unique())
    )

    category_filter = st.multiselect(
        "📦 Product Category",
        options=sorted(df["Category"].dropna().unique()),
        default=sorted(df["Category"].dropna().unique())
    )

    st.divider()

    # DATE FILTER
    st.markdown('<div class="sidebar-section">📅 DATE RANGE</div>', unsafe_allow_html=True)

    min_date = df["Order Date"].min()
    max_date = df["Order Date"].max()

    date_range = st.slider(
        "Select Period",
        min_value=min_date.to_pydatetime(),
        max_value=max_date.to_pydatetime(),
        value=(min_date.to_pydatetime(), max_date.to_pydatetime()),
        format="DD/MM/YYYY"
    )

    st.divider()

    # SALES FILTER
    st.markdown('<div class="sidebar-section">💰 SALES THRESHOLD</div>', unsafe_allow_html=True)

    min_sales = float(df["Converted_Sales"].min())
    max_sales = float(df["Converted_Sales"].max())

    step_size = 50.0 * conversion_rate

    sales_threshold = st.slider(
        f"Minimum Sales ({currency_symbol})",
        min_value=min_sales,
        max_value=max_sales,
        value=min_sales,
        step=step_size
    )

    st.divider()

    # FOOTER (FIXED INDENTATION)
    st.markdown("""
<div style="text-align:center; padding:10px 0;">
    <div style="font-size:12px; color:#94a3b8;">DEVELOPED WITH ❤️ BY</div>
    <div style="color:#4338ca; font-size:14px; font-weight:800; margin-top:5px;">Meena Sharma</div>
    <div style="font-size:11px; color:#94a3b8; margin-top:4px;">Python Data Analytics Project</div>
</div>
""", unsafe_allow_html=True)

# ==========================================
# 6. DATA FILTERING
# ==========================================
filtered_df = df[
    (df["Region"].isin(region_filter)) & 
    (df["Category"].isin(category_filter)) &
    (df["Order Date"] >= date_range[0]) &
    (df["Order Date"] <= date_range[1]) &
    (df["Converted_Sales"] >= sales_threshold)
].copy()

# ==========================================
# 7. MAIN DASHBOARD
# ==========================================

header_col1, header_col2 = st.columns([3, 1])

with header_col1:
    st.markdown("""
<div style="margin-bottom: 25px;">
    <p style="color:#6366f1; font-weight:700; font-size:13px; letter-spacing:2px;">ANALYTICS OVERVIEW</p>
    <h1 style="margin:0; font-size:36px;">🛒 Superstore Dashboard</h1>
    <p style="color:#64748b; font-size:15px;">Monitor sales performance, customer orders and business growth.</p>
</div>
""", unsafe_allow_html=True)

with header_col2:
    st.markdown("""
<div style="background:#ecfdf5; color:#059669; padding:10px 15px; border-radius:10px; text-align:center; margin-top:30px; font-weight:600;">● Dashboard Active</div>
""", unsafe_allow_html=True)

st.divider()

# ==========================================
# KPI METRICS
# ==========================================
st.markdown("### 📊 Business Performance")

total_sales = filtered_df["Converted_Sales"].sum()
total_orders = filtered_df["Order ID"].nunique() if "Order ID" in filtered_df.columns else len(filtered_df)
avg_order_value = total_sales / total_orders if total_orders > 0 else 0
unique_states = filtered_df["State"].nunique()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(label="💰 Total Revenue", value=f"{currency_symbol}{total_sales:,.2f}")

with col2:
    st.metric(label="📦 Total Orders", value=f"{total_orders:,}")

with col3:
    st.metric(label="🛍️ Average Order Value", value=f"{currency_symbol}{avg_order_value:,.2f}")

with col4:
    st.metric(label="📍 States Covered", value=f"{unique_states:,}")

st.divider()

# ==========================================
# SALES VISUALIZATIONS
# ==========================================
st.markdown("### 📈 Sales Performance Analysis")

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    with st.container(border=True):
        st.markdown("#### Category-wise Sales")
        category_sales = filtered_df.groupby("Category")["Converted_Sales"].sum().reset_index()
        fig1, ax1 = plt.subplots(figsize=(8, 4))
        sns.barplot(data=category_sales, x="Category", y="Converted_Sales", ax=ax1, hue="Category", palette="Blues_d", legend=False)
        ax1.set_xlabel("")
        ax1.set_ylabel(f"Sales ({currency_symbol})")
        ax1.set_title("Sales by Product Category", fontsize=13)
        ax1.spines["top"].set_visible(False)
        ax1.spines["right"].set_visible(False)
        plt.tight_layout()
        st.pyplot(fig1, use_container_width=True)
        plt.close(fig1)

with chart_col2:
    with st.container(border=True):
        st.markdown("#### Region-wise Sales")
        region_sales = filtered_df.groupby("Region")["Converted_Sales"].sum()
        fig2, ax2 = plt.subplots(figsize=(8, 4))
        if not region_sales.empty:
            ax2.pie(region_sales.values, labels=region_sales.index, autopct="%1.1f%%", startangle=90, wedgeprops={"width": 0.45}, pctdistance=0.78)
        else:
            ax2.text(0.5, 0.5, "No data available", ha="center", va="center")
        ax2.set_title("Sales Distribution by Region", fontsize=13)
        plt.tight_layout()
        st.pyplot(fig2, use_container_width=True)
        plt.close(fig2)

st.divider()

# ==========================================
# MONTHLY SALES TREND
# ==========================================
st.markdown("### 📅 Monthly Revenue Trend")

with st.container(border=True):
    monthly_df = filtered_df.dropna(subset=["Order Date"]).copy()
    monthly_df["Month_Year"] = monthly_df["Order Date"].dt.to_period("M").astype(str)
    monthly_sales = monthly_df.groupby("Month_Year")["Converted_Sales"].sum().reset_index()

    fig3, ax3 = plt.subplots(figsize=(14, 4))
    if not monthly_sales.empty:
        ax3.plot(monthly_sales["Month_Year"], monthly_sales["Converted_Sales"], color="#4f46e5", marker="o", linewidth=2.5, markersize=6)
        ax3.fill_between(range(len(monthly_sales)), monthly_sales["Converted_Sales"], alpha=0.12, color="#6366f1")
        ax3.set_xticks(range(len(monthly_sales)))
        ax3.set_xticklabels(monthly_sales["Month_Year"], rotation=45, ha="right")
    else:
        ax3.text(0.5, 0.5, "No data available", ha="center", va="center")

    ax3.set_ylabel(f"Revenue ({currency_symbol})")
    ax3.set_xlabel("Month")
    ax3.spines["top"].set_visible(False)
    ax3.spines["right"].set_visible(False)
    ax3.grid(axis="y", alpha=0.2)
    plt.tight_layout()
    st.pyplot(fig3, use_container_width=True)
    plt.close(fig3)

st.divider()

# ==========================================
# FILTERED DATA TABLE
# ==========================================
st.markdown("### 📋 Transaction Details")
st.caption(f"Showing {len(filtered_df):,} records based on selected filters.")

display_df = filtered_df.copy()
display_df = display_df.rename(columns={"Converted_Sales": f"Sales ({currency_symbol})"})
display_df = display_df.drop(columns=["Sales"])

with st.container(border=True):
    st.dataframe(display_df, use_container_width=True, height=450, hide_index=True)