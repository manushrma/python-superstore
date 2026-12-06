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
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        .stApp { background-color: #f8f9fa; }
        [data-testid="stSidebar"] {
            background-color: #ffffff;
            border-right: 1px solid #e0e0e0;
        }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 2. LOGIN & SESSION PERSISTENCE
# ==========================================
INACTIVITY_TIMEOUT = 600  # 10 minutes in seconds

# Check if session exists in URL (Query Params)
if "logged_in" not in st.session_state:
    if st.query_params.get("auth") == "true":
        st.session_state.logged_in = True
    else:
        st.session_state.logged_in = False

# Initialize last activity time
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
                    st.query_params["auth"] = "true" # Set URL param for persistence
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
# 3. INACTIVITY CHECKER (Background Timer)
# ==========================================
@st.fragment(run_every="30s")
def check_inactivity():
    # Agar 10 minute (600 sec) se zyada time ho gaya hai bina activity ke
    if time.time() - st.session_state.last_activity > INACTIVITY_TIMEOUT:
        st.warning("Session expired due to inactivity. Please login again.")
        perform_logout()

# Update last activity time on every rerun (user interaction)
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
# 5. SIDEBAR (Filters + Currency)
# ==========================================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2830/2830305.png", width=80)
    st.title("Superstore App")
    
    if st.button("Logout", use_container_width=True):
        perform_logout()
        
    st.divider()
    
    st.subheader("💱 Currency Settings")
    currency_option = st.selectbox("Select Currency", ["USD ($)", "INR (₹)", "EUR (€)"])
    
    exchange_rates = {
        "USD ($)": {"rate": 1.0, "symbol": "$"},
        "INR (₹)": {"rate": 83.50, "symbol": "₹"},
        "EUR (€)": {"rate": 0.92, "symbol": "€"} 
    }
    
    conversion_rate = exchange_rates[currency_option]["rate"]
    currency_symbol = exchange_rates[currency_option]["symbol"]
    
    df["Converted_Sales"] = df["Sales"] * conversion_rate
    
    st.divider()

    st.header("Filter Options")
    region_filter = st.multiselect(
        "Select Region:",
        options=df["Region"].dropna().unique(),
        default=df["Region"].dropna().unique()
    )

    category_filter = st.multiselect(
        "Select Category:",
        options=df["Category"].dropna().unique(),
        default=df["Category"].dropna().unique()
    )

    st.subheader("Date Range")
    min_date = df["Order Date"].min()
    max_date = df["Order Date"].max()
    date_range = st.slider(
        "Select Date Range:",
        min_value=min_date.to_pydatetime(),
        max_value=max_date.to_pydatetime(),
        value=(min_date.to_pydatetime(), max_date.to_pydatetime()),
        format="DD/MM/YYYY"
    )
    
    st.subheader("Sales Amount")
    min_sales = float(df["Converted_Sales"].min())
    max_sales = float(df["Converted_Sales"].max())
    step_size = 50.0 * conversion_rate
    
    sales_threshold = st.slider(
        f"Minimum Sales Amount ({currency_symbol}):", 
        min_value=min_sales,
        max_value=max_sales,
        value=min_sales, 
        step=step_size
    )

    st.divider()
    st.caption("👩‍💻 Developed by **Meena Sharma**")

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
st.title("🛒 Superstore Sales Analysis")
st.markdown("##### *A Data Analytics Project Developed by Meena Sharma*")
st.markdown("Analyze your retail data with interactive filters and charts.")

# --- KPI Metrics ---
st.subheader("📊 Key Performance Indicators")
col1, col2, col3, col4 = st.columns(4)

total_sales = filtered_df["Converted_Sales"].sum()
total_orders = filtered_df["Order ID"].nunique() if "Order ID" in filtered_df.columns else len(filtered_df)
avg_order_value = total_sales / total_orders if total_orders > 0 else 0
unique_states = filtered_df["State"].nunique()

col1.metric("Total Sales", f"{currency_symbol}{total_sales:,.2f}")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Avg Order Value", f"{currency_symbol}{avg_order_value:,.2f}")
col4.metric("Unique States", f"{unique_states}")

st.divider()

# ==========================================
# 8. ALL SECTIONS SHOWN DIRECTLY
# ==========================================

# --- SECTION A: Basic Visualizations ---
st.subheader("📈 Sales Visualizations")
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    category_sales = filtered_df.groupby("Category")["Converted_Sales"].sum().reset_index()
    fig1, ax1 = plt.subplots(figsize=(8, 4))
    sns.barplot(data=category_sales, x="Category", y="Converted_Sales", ax=ax1, palette="Blues_d")
    ax1.set_title("Total Sales by Category")
    ax1.set_ylabel(f"Total Sales ({currency_symbol})")
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(fig1)
    plt.close(fig1)

with chart_col2:
    region_sales = filtered_df.groupby("Region")["Converted_Sales"].sum()
    fig2, ax2 = plt.subplots(figsize=(8, 4))
    if not region_sales.empty:
        ax2.pie(region_sales.values, labels=region_sales.index, autopct="%1.1f%%", startangle=90, colors=sns.color_palette("pastel"))
    else:
        ax2.text(0.5, 0.5, "No data available", ha="center", va="center")
    ax2.set_title("Sales Distribution by Region")
    st.pyplot(fig2)
    plt.close(fig2)

st.divider()

# --- SECTION B: Trend Analysis ---
st.subheader("📅 Monthly Sales Trend")
if "Order Date" in filtered_df.columns:
    monthly_df = filtered_df.dropna(subset=["Order Date"]).copy()
    monthly_df["Month_Year"] = monthly_df["Order Date"].dt.to_period("M").astype(str)
    monthly_sales = monthly_df.groupby("Month_Year")["Converted_Sales"].sum().reset_index()

    fig3, ax3 = plt.subplots(figsize=(14, 4))
    ax3.fill_between(monthly_sales["Month_Year"], monthly_sales["Converted_Sales"], color="skyblue", alpha=0.4)
    ax3.plot(monthly_sales["Month_Year"], monthly_sales["Converted_Sales"], color="blue", marker="o", linestyle="-")
    ax3.set_title("Monthly Sales Trend")
    ax3.set_ylabel(f"Total Sales ({currency_symbol})")
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(fig3)
    plt.close(fig3)
else:
    st.warning("Order Date column is not available.")

st.divider()

# --- SECTION C: Raw Data ---
st.subheader("📋 Filtered Raw Data")
display_df = filtered_df.copy()
display_df = display_df.rename(columns={"Converted_Sales": f"Sales ({currency_symbol})"})
display_df = display_df.drop(columns=["Sales"])
st.dataframe(display_df, use_container_width=True)