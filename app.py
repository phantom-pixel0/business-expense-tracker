
import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import date
from uuid import uuid4

# ---------------------------------------
# 1. PAGE CONFIGURATION & DESIGN
# ---------------------------------------

st.set_page_config(
    page_title="Business Expense Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Project file paths
BASE_DIR = Path(__file__).parent

SAMPLE_FILE = BASE_DIR / "expense_tracker_data.csv"
USER_FILE = BASE_DIR / "user_transactions.csv"

# ---------------------------------------
# 2. GLOBAL DESIGN STYLING
# NAVY + TEAL + MINT THEME
# ---------------------------------------

st.markdown("""
<style>

/* =====================================
   COLOR PALETTE
===================================== */
:root {
    --primary: #203B35;
    --secondary: #52796F;
    --accent: #A3B18A;
    --background: #F4F1E8;
    --surface: #FFFFFF;
    --text: #29352F;
    --muted: #718078;
    --border: #E1E5DC;
}

/* MAIN APPLICATION */
.stApp {
    background-color: var(--background);
    color: var(--text);
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* HEADINGS & TEXT */
h1, h2, h3 {
    color: var(--primary) !important;
    font-weight: 650;
    letter-spacing: -0.4px;
}

p, label {
    color: var(--text);
}

/* HERO HEADER */
.hero-header {
    background: linear-gradient(
        120deg,
        var(--primary) 0%,
        var(--secondary) 100%
    );
    padding: 34px 38px;
    border-radius: 16px;
    margin-bottom: 30px;
    box-shadow: 0 6px 20px rgba(32, 59, 53, 0.12);
}

.hero-header .hero-label {
    color: var(--accent);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 12px;
}

.hero-header h1.hero-title {
    color: #FFFFFF !important;
    font-size: 38px !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
    margin: 0 !important;
    padding: 0 !important;
}

.hero-header p.hero-subtitle {
    color: rgba(255, 255, 255, 0.78) !important;
    font-size: 15px;
    line-height: 1.6;
    margin: 12px 0 0 0;
}


/* =====================================
   SIDEBAR
===================================== */
[data-testid="stSidebar"] {
    background-color: var(--white);
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: var(--navy) !important;
}

/* =====================================
   METRIC CARDS
===================================== */
[data-testid="stMetric"] {
    background-color: var(--white);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px;
    box-shadow: 0 2px 8px rgba(23, 43, 77, 0.04);
}

[data-testid="stMetricLabel"] {
    color: var(--muted) !important;
    font-size: 14px;
}

[data-testid="stMetricValue"] {
    color: var(--navy) !important;
    font-weight: 700;
}

/* =====================================
   TABS
===================================== */
.stTabs [data-baseweb="tab-list"] {
    gap: 16px;
    border-bottom: 1px solid #E2E8F0;
}

.stTabs [data-baseweb="tab"] {
    color: var(--muted);
    font-weight: 600;
    padding: 12px 16px;
}

.stTabs [aria-selected="true"] {
    color: var(--teal) !important;
}

/* =====================================
   BUTTONS
===================================== */
.stButton > button,
.stFormSubmitButton > button {
    background-color: var(--teal);
    color: var(--white);
    border: none;
    border-radius: 8px;
    font-weight: 600;
    padding: 0.6rem 1.2rem;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #126653;
    color: var(--white);
    border: none;
}

/* =====================================
   INPUT FIELDS
===================================== */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stTextArea textarea {
    border-radius: 8px;
    border: 1px solid #DCE3EA;
    background-color: var(--white);
}

/* SELECT BOXES */
.stSelectbox [data-baseweb="select"] {
    border-radius: 8px;
}

/* =====================================
   FORMS
===================================== */
[data-testid="stForm"] {
    background-color: var(--white);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 22px;
}

/* =====================================
   DATA TABLES
===================================== */
[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 10px;
}

/* =====================================
   EXPANDERS & ALERTS
===================================== */
[data-testid="stExpander"] {
    background-color: var(--white);
    border: 1px solid var(--border);
    border-radius: 10px;
}

[data-testid="stAlert"] {
    border-radius: 10px;
}

/* =====================================
   DIVIDERS & TOP HEADER
===================================== */
hr {
    border-color: #E2E8F0;
}

header[data-testid="stHeader"] {
    background-color: transparent;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------------
# 3. MAIN HERO HEADER
# ---------------------------------------
st.markdown("""
<div class="hero-header">
<div class="hero-label">Financial Management Dashboard</div>
<h1 class="hero-title">💰 Business Expense Tracker</h1>
<p class="hero-subtitle">Track transactions, monitor expenses and understand your financial activity — all in one place.</p>
</div>
""", unsafe_allow_html=True)


# ---------------------------------------
# 2. LOAD SAMPLE DATA
# ---------------------------------------

@st.cache_data
def load_sample_data():

    df = pd.read_csv(SAMPLE_FILE)

    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"]
    )

    df["transaction_amount"] = pd.to_numeric(
        df["transaction_amount"],
        errors="coerce"
    )

    df["transaction_category"] = (
        df["transaction_direction"].map({
            "Debit": "Expense",
            "Credit": "Income"
        })
    )

    df["source"] = "Sample Dataset"

    df["description"] = "Imported sample transaction"

    return df


# ---------------------------------------
# 3. LOAD USER TRANSACTIONS
# ---------------------------------------

def load_user_data():

    if USER_FILE.exists():

        user_df = pd.read_csv(USER_FILE)

        user_df["transaction_date"] = pd.to_datetime(
            user_df["transaction_date"],
            format="mixed",
            errors="coerce"
        )

        user_df["transaction_amount"] = pd.to_numeric(
            user_df["transaction_amount"],
            errors="coerce"
        )

        return user_df

    return pd.DataFrame(columns=[
        "transaction_id",
        "transaction_date",
        "transaction_amount",
        "transaction_category",
        "merchant_category",
        "transaction_type",
        "transaction_direction",
        "transaction_status",
        "source",
        "description"
    ])



# ---------------------------------------
# 4. SAVE USER TRANSACTIONS
# ---------------------------------------

def save_transaction(transaction):

    user_df = load_user_data()

    new_transaction = pd.DataFrame([transaction])

    user_df = pd.concat(
        [user_df, new_transaction],
        ignore_index=True
    )

    user_df.to_csv(USER_FILE, index=False)


# ---------------------------------------
# 5. LOAD AND COMBINE DATA
# ---------------------------------------

if not SAMPLE_FILE.exists():

    st.error(
        "Dataset not found. Please place "
        "expense_tracker_data.csv inside the project folder."
    )

    st.stop()

try:

    sample_df = load_sample_data()
    user_df = load_user_data()

except Exception as error:

    st.error(f"Unable to load transaction data: {error}")
    st.stop()


all_data = pd.concat(
    [sample_df, user_df],
    ignore_index=True
)

all_data["transaction_date"] = pd.to_datetime(
    all_data["transaction_date"]
)

all_data["transaction_amount"] = pd.to_numeric(
    all_data["transaction_amount"],
    errors="coerce"
)

all_data["month"] = all_data[
    "transaction_date"
].dt.month_name()

all_data["year"] = all_data[
    "transaction_date"
].dt.year


# ---------------------------------------
# 6. APP HEADER
# ---------------------------------------

st.info(
    "This demonstration uses synthetic sample banking records. "
    "Debit is treated as Expense and Credit as Income as a "
    "simplified assumption. Amounts are displayed in the "
    "dataset's original units, without currency conversion."
)

if "message" in st.session_state:

    st.success(st.session_state.pop("message"))


# ---------------------------------------
# 7. NAVIGATION
# ---------------------------------------

overview_tab, add_tab, history_tab, analysis_tab = st.tabs([
    "📊 Overview",
    "➕ Add Transaction",
    "📋 Transaction History",
    "📈 Monthly Analysis"
])


# ---------------------------------------
# 8. OVERVIEW
# ---------------------------------------

with overview_tab:

    st.subheader("Financial Overview")

    total_income = all_data.loc[
        all_data["transaction_category"] == "Income",
        "transaction_amount"
    ].sum()

    total_expenses = all_data.loc[
        all_data["transaction_category"] == "Expense",
        "transaction_amount"
    ].sum()

    net_balance = total_income - total_expenses

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Income",
        f"{total_income:,.2f}"
    )

    col2.metric(
        "Total Expenses",
        f"{total_expenses:,.2f}"
    )

    col3.metric(
        "Net Balance",
        f"{net_balance:,.2f}"
    )

    st.divider()

    st.subheader("Transaction Summary")

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Transactions",
        f"{len(all_data):,}"
    )

    col2.metric(
        "User-Added Transactions",
        f"{len(user_df):,}"
    )

    st.divider()

    st.subheader("Expense Categories")

    expenses = all_data[
        all_data["transaction_category"] == "Expense"
    ]

    category_summary = (
        expenses.groupby("merchant_category")[
            "transaction_amount"
        ]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )

    category_summary.columns = ["Category", "Amount"]

    if not category_summary.empty:

        st.bar_chart(
            category_summary,
            x="Category",
            y="Amount"
        )

    else:

        st.info("No expense records available.")


# ---------------------------------------
# 9. ADD TRANSACTION
# ---------------------------------------

with add_tab:

    st.subheader("Add a New Transaction")

    st.write(
        "Enter your own income or expense below."
    )

    transaction_category = st.radio(
        "Transaction Type",
        ["Expense", "Income"],
        horizontal=True,
        key="entry_category"
    )

    if transaction_category == "Expense":

        categories = [
            "Food & Dining",
            "Travel",
            "Utilities",
            "Office Supplies",
            "Marketing",
            "Retail",
            "Healthcare",
            "Entertainment",
            "Other Expense"
        ]

    else:

        categories = [
            "Sales",
            "Services",
            "Salary",
            "Investment",
            "Other Income"
        ]

    with st.form("transaction_form"):

        transaction_date = st.date_input(
            "Transaction Date",
            value=date.today()
        )

        amount = st.number_input(
            "Amount",
            min_value=0.01,
            value=100.0,
            step=100.0
        )

        category = st.selectbox(
            "Category",
            categories
        )

        payment_method = st.selectbox(
            "Payment Method",
            [
                "Cash",
                "Bank Transfer",
                "Card",
                "Online Payment",
                "Other"
            ]
        )

        description = st.text_input(
            "Description",
            placeholder="Enter transaction details"
        )

        submitted = st.form_submit_button(
            "Save Transaction",
            use_container_width=True
        )

        if submitted:

            new_transaction = {

                "transaction_id": "USER-" + uuid4().hex[:10],

                "transaction_date": transaction_date,

                "transaction_amount": amount,

                "transaction_category": transaction_category,

                "merchant_category": category,

                "transaction_type": payment_method,

                "transaction_direction": (
                    "Debit"
                    if transaction_category == "Expense"
                    else "Credit"
                ),

                "transaction_status": "Recorded",

                "source": "User Entry",

                "description": description

            }

            try:

                save_transaction(new_transaction)

                st.session_state["message"] = (
                    "Transaction saved successfully!"
                )

                st.rerun()

            except Exception as error:

                st.error(
                    f"Unable to save transaction: {error}"
                )

# ---------------------------------------
# 10. TRANSACTION HISTORY
# ---------------------------------------

with history_tab:

    st.subheader("Transaction History")

    col1, col2 = st.columns(2)

    selected_type = col1.selectbox(
        "Filter by Type",
        ["All", "Income", "Expense"]
    )

    selected_source = col2.selectbox(
        "Transaction Source",
        ["All", "Sample Dataset", "User Entry"]
    )

    filtered_data = all_data.copy()

    if selected_type != "All":
        filtered_data = filtered_data[
            filtered_data["transaction_category"] == selected_type
        ]

    if selected_source != "All":
        filtered_data = filtered_data[
            filtered_data["source"] == selected_source
        ]

    display_columns = [
        "transaction_date",
        "transaction_amount",
        "transaction_category",
        "merchant_category",
        "transaction_type",
        "source",
        "description"
    ]

    st.write(f"Showing {len(filtered_data):,} transactions")

    st.dataframe(
        filtered_data[display_columns].sort_values(
            "transaction_date",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    # DELETE USER-ENTERED TRANSACTIONS
    st.divider()

    st.subheader("Delete a Transaction")

    user_records = filtered_data[
        filtered_data["source"] == "User Entry"
    ].copy()

    if not user_records.empty:

        user_records["transaction_date"] = pd.to_datetime(
            user_records["transaction_date"]
        )

        user_records = user_records.sort_values(
            "transaction_date",
            ascending=False
        )

        user_records["delete_label"] = (
            user_records["transaction_date"].dt.strftime("%Y-%m-%d")
            + " | "
            + user_records["transaction_category"].astype(str)
            + " | "
            + user_records["transaction_amount"].astype(str)
            + " | "
            + user_records["description"].fillna("").astype(str)
        )

        selected_record = st.selectbox(
            "Select a transaction to delete",
            user_records["transaction_id"].tolist(),
            format_func=lambda x: user_records.loc[
                user_records["transaction_id"] == x,
                "delete_label"
            ].iloc[0]
        )

        confirm_delete = st.checkbox(
            "I confirm that I want to delete this transaction."
        )

        if st.button(
            "🗑️ Delete Selected Transaction",
            disabled=not confirm_delete
        ):

            saved_records = load_user_data()

            saved_records = saved_records[
                saved_records["transaction_id"] != selected_record
            ]

            saved_records.to_csv(USER_FILE, index=False)

            st.success("Transaction deleted successfully!")

            st.rerun()

    else:

        st.info(
            "No user-entered transactions available to delete "
            "under the current filters."
        )


# ---------------------------------------
# 11. MONTHLY ANALYSIS
# ---------------------------------------

with analysis_tab:

    st.subheader("Monthly Financial Analysis")

    available_years = sorted(
        all_data["year"].dropna().unique().astype(int),
        reverse=True
    )

    if available_years:

        selected_year = st.selectbox(
            "Select Year",
            available_years
        )

        yearly_data = all_data[
            all_data["year"] == selected_year
        ].copy()

        monthly_summary = (
            yearly_data.groupby(
                [
                    yearly_data["transaction_date"].dt.month,
                    "transaction_category"
                ]
            )["transaction_amount"]
            .sum()
            .unstack(fill_value=0)
        )

        monthly_summary.index = [
            date(selected_year, month, 1).strftime("%b")
            for month in monthly_summary.index
        ]

        st.write(
            f"Income and expenses during {selected_year}"
        )

        st.bar_chart(monthly_summary)

        st.divider()

        st.subheader("Category-wise Expense Summary")

        yearly_expenses = yearly_data[
            yearly_data["transaction_category"] == "Expense"
        ]

        yearly_category = (
            yearly_expenses.groupby("merchant_category")[
                "transaction_amount"
            ]
            .sum()
            .sort_values(ascending=False)
            .reset_index()
        )

        yearly_category.columns = ["Category", "Amount"]

        if not yearly_category.empty:

            st.bar_chart(
                yearly_category,
                x="Category",
                y="Amount"
            )

        else:

            st.info("No expenses found for this year.")

    else:

        st.info("No transaction dates available.")


# ---------------------------------------
# 12. FOOTER
# ---------------------------------------

st.divider()

st.caption(
    "Business Expense Tracker | Academic Portfolio Project"
)
