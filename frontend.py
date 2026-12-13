import streamlit as st
from backend2 import Bank

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="MyBank | Banking System",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM LIGHT CSS ----------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background: #F5F3FF;
    color: #26324B;
}

/* Main content */
.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Headings */
h1 {
    color: #312E81 !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #37336F !important;
    font-weight: 700 !important;
}

/* Normal text */
p, label, .stMarkdown {
    color: #374151;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E5E0F5;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] p {
    color: #312E81 !important;
}

/* Sidebar navigation */
section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: #F3F0FF;
    padding: 12px;
    border-radius: 10px;
    margin-bottom: 7px;
    border: 1px solid #E7E0FF;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: #E9E2FF;
}

/* Input fields */
div[data-baseweb="input"] input,
div[data-baseweb="textarea"] textarea {
    background: #FFFFFF !important;
    color: #26324B !important;
    border: 1px solid #D5D0E8 !important;
    border-radius: 9px !important;
}

/* Number inputs */
div[data-testid="stNumberInput"] input {
    background: #FFFFFF !important;
    color: #26324B !important;
}

/* Input focus */
div[data-baseweb="input"]:focus-within {
    border-color: #8B5CF6 !important;
}

/* Forms */
div[data-testid="stForm"] {
    background: #FFFFFF;
    border: 1px solid #E4DDF5;
    border-radius: 16px;
    padding: 25px;
    box-shadow: 0 4px 15px rgba(91, 70, 150, 0.07);
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #7C3AED, #6366F1);
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: 700;
    transition: 0.3s;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #5B21B6;
    color: white !important;
    transform: translateY(-2px);
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E5DDF8;
    border-radius: 16px;
    padding: 22px;
    box-shadow: 0 4px 15px rgba(91, 70, 150, 0.06);
}

div[data-testid="stMetricLabel"] {
    color: #6B638B !important;
}

div[data-testid="stMetricValue"] {
    color: #4338CA !important;
    font-weight: 800;
}

/* Alerts */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Divider */
hr {
    border-color: #E2DCF0;
}

/* Footer */
footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

</style>
""", unsafe_allow_html=True)


# ---------------- BACKEND CONNECTION ----------------

bank = Bank()


# ---------------- HELPER FUNCTIONS ----------------

def page_heading(title, description):

    st.markdown(f"""
    <div style="
        background: linear-gradient(120deg,#EDE9FE,#DBEAFE);
        padding: 24px;
        border-radius: 16px;
        margin-bottom: 25px;
        border: 1px solid #DDD6FE;
    ">
        <h1 style="margin:0; color:#312E81 !important;">
            {title}
        </h1>
        <p style="margin-top:8px; color:#514B70;">
            {description}
        </p>
    </div>
    """, unsafe_allow_html=True)


def authenticate_form():

    acc = st.text_input("Account Number")
    pin = st.text_input("4 Digit PIN", type="password")

    return acc, pin


# ---------------- SIDEBAR ----------------

st.sidebar.markdown("""
<div style="text-align:center; padding:15px 0;">
    <div style="font-size:45px;">🏦</div>
    <h2 style="color:#4338CA !important;">MyBank</h2>
    <p style="color:#817A9B;">Banking Management System</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

menu = st.sidebar.radio(
    "MAIN MENU",
    [
        "Dashboard",
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Account Details",
        "Update Details",
        "Delete Account"
    ]
)

st.sidebar.divider()

st.sidebar.caption("✨ Simple • Smart • Easy Banking")


# ---------------- DASHBOARD ----------------

if menu == "Dashboard":

    page_heading(
        "Welcome to MyBank 🏦",
        "Your money, your control. Manage your banking activities easily."
    )

    total_accounts = len(bank.data)

    total_balance = sum(
        user["balance"] for user in bank.data
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "👥 Total Accounts",
            total_accounts
        )

    with col2:
        st.metric(
            "💰 Total Bank Balance",
            f"₹{total_balance:,.2f}"
        )

    st.write("")

    st.subheader("Explore Our Banking Services")

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.markdown("### 👤")
            st.markdown("**Create Account**")
            st.caption("Open your new bank account.")

    with col2:
        with st.container(border=True):
            st.markdown("### 💵")
            st.markdown("**Deposit Money**")
            st.caption("Add money to your account.")

    with col3:
        with st.container(border=True):
            st.markdown("### 💳")
            st.markdown("**Withdraw Money**")
            st.caption("Withdraw money easily.")

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.markdown("### 📋")
            st.markdown("**Account Details**")
            st.caption("View your account information.")

    with col2:
        with st.container(border=True):
            st.markdown("### ✏️")
            st.markdown("**Update Details**")
            st.caption("Update your personal information.")

    with col3:
        with st.container(border=True):
            st.markdown("### 🗑️")
            st.markdown("**Delete Account**")
            st.caption("Close your bank account.")

    st.divider()

    st.subheader("Why Choose MyBank?")

    st.write("✔ Easy account management")
    st.write("✔ Simple deposit and withdrawal")
    st.write("✔ Quick account information")
    st.write("✔ User-friendly banking interface")


# ---------------- CREATE ACCOUNT ----------------

elif menu == "Create Account":

    page_heading(
        "Create New Account 👤",
        "Fill in your details to open a new bank account."
    )

    with st.form("create_form"):

        name = st.text_input("Full Name")

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=120,
            value=18
        )

        email = st.text_input("Email Address")

        pin = st.text_input(
            "Create 4 Digit PIN",
            type="password",
            max_chars=4
        )

        submit = st.form_submit_button(
            "Create My Account"
        )

        if submit:

            try:

                account = bank.Createaccount(
                    name, age, email, pin
                )

                st.success("Account created successfully!")

                st.markdown("### 🎉 Your Account Details")

                st.info(
                    f"**Account Number:** {account['accountNo.']}"
                )

                st.write("**Name:**", account["name"])
                st.write("**Age:**", account["age"])
                st.write("**Email:**", account["email"])
                st.write("**Opening Balance:** ₹0")

                st.warning(
                    "Please save your account number safely."
                )

            except ValueError as e:
                st.error(str(e))


# ---------------- DEPOSIT MONEY ----------------

elif menu == "Deposit Money":

    page_heading(
        "Deposit Money 💰",
        "Add money to your bank account."
    )

    with st.form("deposit_form"):

        acc, pin = authenticate_form()

        amount = st.number_input(
            "Enter Deposit Amount (₹)",
            min_value=1,
            max_value=10000,
            value=100,
            step=100
        )

        submit = st.form_submit_button(
            "Deposit Money"
        )

        if submit:

            user = bank.authenticate(acc, pin)

            if user:

                try:

                    balance = bank.depositmoney(
                        user, amount
                    )

                    st.success(
                        f"₹{amount:,.2f} deposited successfully!"
                    )

                    st.metric(
                        "Available Balance",
                        f"₹{balance:,.2f}"
                    )

                except ValueError as e:
                    st.error(str(e))

            else:
                st.error("Invalid account number or PIN.")


# ---------------- WITHDRAW MONEY ----------------

elif menu == "Withdraw Money":

    page_heading(
        "Withdraw Money 💳",
        "Withdraw money from your bank account."
    )

    with st.form("withdraw_form"):

        acc, pin = authenticate_form()

        amount = st.number_input(
            "Enter Withdrawal Amount (₹)",
            min_value=1,
            value=100,
            step=100
        )

        submit = st.form_submit_button(
            "Withdraw Money"
        )

        if submit:

            user = bank.authenticate(acc, pin)

            if user:

                try:

                    balance = bank.withdrawmoney(
                        user, amount
                    )

                    st.success(
                        f"₹{amount:,.2f} withdrawn successfully!"
                    )

                    st.metric(
                        "Remaining Balance",
                        f"₹{balance:,.2f}"
                    )

                except ValueError as e:
                    st.error(str(e))

            else:
                st.error("Invalid account number or PIN.")


# ---------------- ACCOUNT DETAILS ----------------

elif menu == "Account Details":

    page_heading(
        "Account Details 📋",
        "View your personal and banking information."
    )

    with st.form("details_form"):

        acc, pin = authenticate_form()

        submit = st.form_submit_button(
            "View My Details"
        )

        if submit:

            user = bank.authenticate(acc, pin)

            if user:

                details = bank.showdetails(user)

                st.success("Account verified successfully!")

                st.subheader("Your Account Information")

                col1, col2 = st.columns(2)

                with col1:
                    st.write("**Name:**", details["name"])
                    st.write("**Age:**", details["age"])
                    st.write("**Email:**", details["email"])

                with col2:
                    st.write(
                        "**Account Number:**",
                        details["accountNo."]
                    )

                    st.metric(
                        "Available Balance",
                        f"₹{details['balance']:,.2f}"
                    )

            else:
                st.error("Invalid account number or PIN.")


# ---------------- UPDATE DETAILS ----------------

elif menu == "Update Details":

    page_heading(
        "Update Details ✏️",
        "Change your name, email or account PIN."
    )

    with st.form("update_form"):

        acc, pin = authenticate_form()

        st.divider()

        st.subheader("New Information")

        new_name = st.text_input("New Name")

        new_email = st.text_input("New Email")

        new_pin = st.text_input(
            "New 4 Digit PIN (Optional)",
            type="password",
            max_chars=4
        )

        st.caption(
            "Leave any field empty to keep its existing value."
        )

        submit = st.form_submit_button(
            "Update My Details"
        )

        if submit:

            user = bank.authenticate(acc, pin)

            if user:

                try:

                    bank.updatedetails(
                        user,
                        new_name or user["name"],
                        new_email or user["email"],
                        new_pin
                    )

                    st.success(
                        "Your details have been updated successfully!"
                    )

                except ValueError as e:
                    st.error(str(e))

            else:
                st.error("Invalid account number or PIN.")


# ---------------- DELETE ACCOUNT ----------------

elif menu == "Delete Account":

    page_heading(
        "Delete Account 🗑️",
        "Close your bank account."
    )

    st.warning(
        "Please note: Deleting an account is permanent."
    )

    with st.form("delete_form"):

        acc, pin = authenticate_form()

        confirm = st.checkbox(
            "I confirm that I want to delete my account."
        )

        submit = st.form_submit_button(
            "Delete My Account"
        )

        if submit:

            user = bank.authenticate(acc, pin)

            if not user:

                st.error("Invalid account number or PIN.")

            elif not confirm:

                st.warning(
                    "Please confirm before deleting your account."
                )

            else:

                bank.Delete(user)

                st.success(
                    "Your account has been deleted successfully!"
                )


# ---------------- FOOTER ----------------

st.divider()

st.markdown("""
<div style="
    text-align:center;
    padding:15px;
    color:#817A9B;
">
    🏦 MyBank | Banking Management System
    <br>
    Built with Python and Streamlit
</div>
""", unsafe_allow_html=True)
