import streamlit as st
import pandas as pd

from main import (
    create_portfolio,
    add_stock,
    calculate_investment,
    generate_txt_report,
    generate_csv_report,
    clear_portfolio
)

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Stock Portfolio Tracker",
    page_icon="📈",
    layout="wide"
)

# --------------------------------
# SESSION STATE
# --------------------------------

if "portfolio" not in st.session_state:
    st.session_state.portfolio = create_portfolio()

# --------------------------------
# APPLICATION TITLE
# --------------------------------

st.title("📈 Stock Portfolio Tracker")

st.write(
    "Calculate your total stock investment "
    "by entering company details, stock prices and quantities."
)

st.info(
    "Note: Stock prices are manually entered sample values. "
    "This application does not display live market prices."
)

st.divider()

# --------------------------------
# STOCK INPUT FORM
# --------------------------------

st.header("Add Stock Details")

with st.form("stock_form"):

    company_name = st.text_input(
        "Company Full Name",
        placeholder="Example: Tata Consultancy Services"
    )

    symbol = st.text_input(
        "Stock Symbol (Optional)",
        placeholder="Example: TCS"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        price = st.number_input(
            "Stock Price",
            min_value=0.01,
            value=100.0,
            step=1.0
        )

    with col2:
        quantity = st.number_input(
            "Quantity",
            min_value=1,
            value=1,
            step=1
        )

    with col3:
        currency = st.selectbox(
            "Currency",
            ["INR", "USD"]
        )

    submitted = st.form_submit_button(
        "➕ Add Stock",
        use_container_width=True
    )

    if submitted:

        try:
            stock = add_stock(
                st.session_state.portfolio,
                company_name,
                price,
                quantity,
                symbol,
                currency
            )

            st.success(
                f"{stock['Company']} added successfully!"
            )

        except ValueError as error:
            st.error(str(error))

st.divider()

# --------------------------------
# PORTFOLIO DISPLAY
# --------------------------------

st.header("Your Stock Portfolio")

portfolio = st.session_state.portfolio

if portfolio:

    results, totals = calculate_investment(portfolio)

    df = pd.DataFrame(results)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # --------------------------------
    # TOTAL INVESTMENT
    # --------------------------------

    st.subheader("Total Investment")

    columns = st.columns(len(totals))

    for index, (currency, total) in enumerate(totals.items()):

        with columns[index]:
            st.metric(
                label=f"Total Investment ({currency})",
                value=f"{currency} {total:,.2f}"
            )

    st.divider()

    # --------------------------------
    # DOWNLOAD REPORTS
    # --------------------------------

    st.subheader("Download Portfolio Report")

    txt_report = generate_txt_report(portfolio)

    csv_report = generate_csv_report(portfolio)

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="📄 Download TXT Report",
            data=txt_report,
            file_name="stock_portfolio.txt",
            mime="text/plain",
            use_container_width=True
        )

    with col2:
        st.download_button(
            label="📊 Download CSV Report",
            data=csv_report,
            file_name="stock_portfolio.csv",
            mime="text/csv",
            use_container_width=True
        )

    st.divider()

    # --------------------------------
    # CLEAR PORTFOLIO
    # --------------------------------

    if st.button("🗑️ Clear Portfolio"):

        clear_portfolio(st.session_state.portfolio)

        st.rerun()

else:

    st.info(
        "Your portfolio is empty. "
        "Add your first stock using the form above."
    )

# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "Stock Portfolio Tracker | CodeAlpha Python Internship | Task 2"
)