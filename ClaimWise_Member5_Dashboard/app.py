import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(
    page_title="ClaimWise AI",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ ClaimWise AI")
st.subheader("Motor Insurance Claim Anomaly Detection Dashboard")

# Load dataset
uploaded_file = st.sidebar.file_uploader(
    "Upload Claims Dataset",
    type=["csv"]
)

if uploaded_file:
    df = pd.read_csv(uploaded_file)
else:
    try:
        df = pd.read_csv("claims.csv")
    except FileNotFoundError:
        st.info("Please upload your claims CSV file.")
        st.stop()

# Validate columns
required_columns = [
    "claim_id",
    "customer_id",
    "vehicle_number",
    "vehicle_make",
    "invoice_number",
    "garage_id",
    "accident_date",
    "invoice_date",
    "claim_amount_inr",
    "document_hash",
    "invoice_description",
    "anomaly_label",
    "anomaly_type"
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    st.error(f"Missing columns: {missing}")
    st.stop()

# Data preprocessing
df["claim_amount_inr"] = pd.to_numeric(
    df["claim_amount_inr"], errors="coerce"
).fillna(0)

df["anomaly_label"] = pd.to_numeric(
    df["anomaly_label"], errors="coerce"
).fillna(0).astype(int)

df["anomaly_type"] = df["anomaly_type"].fillna("unknown")

# Sidebar filters
st.sidebar.header("Filters")

vehicle_makes = st.sidebar.multiselect(
    "Vehicle Make",
    df["vehicle_make"].dropna().unique(),
    default=df["vehicle_make"].dropna().unique()
)

anomaly_types = st.sidebar.multiselect(
    "Anomaly Type",
    df["anomaly_type"].dropna().unique(),
    default=df["anomaly_type"].dropna().unique()
)

filtered_df = df[
    (df["vehicle_make"].isin(vehicle_makes)) &
    (df["anomaly_type"].isin(anomaly_types))
]

# KPI calculations
total_claims = len(filtered_df)

anomaly_claims = (
    filtered_df["anomaly_label"] == 1
).sum()

normal_claims = (
    filtered_df["anomaly_label"] == 0
).sum()

total_amount = filtered_df["claim_amount_inr"].sum()

anomaly_percentage = (
    anomaly_claims / total_claims * 100
    if total_claims > 0 else 0
)

# Dashboard metrics
c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Claims", total_claims)

c2.metric("Anomaly Claims", anomaly_claims)

c3.metric("Normal Claims", normal_claims)

c4.metric("Anomaly Rate", f"{anomaly_percentage:.2f}%")

st.metric(
    "Total Claim Amount",
    f"₹{total_amount:,.2f}"
)

st.divider()

# Charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("Normal vs Anomaly Claims")

    label_df = pd.DataFrame({
        "Category": ["Normal", "Anomaly"],
        "Count": [normal_claims, anomaly_claims]
    })

    fig1 = px.pie(
        label_df,
        names="Category",
        values="Count",
        hole=0.4
    )

    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("Anomaly Type Distribution")

    anomaly_df = filtered_df[
        filtered_df["anomaly_label"] == 1
    ]

    if not anomaly_df.empty:
        type_counts = (
            anomaly_df["anomaly_type"]
            .value_counts()
            .reset_index()
        )

        type_counts.columns = ["Anomaly Type", "Count"]

        fig2 = px.bar(
            type_counts,
            x="Anomaly Type",
            y="Count",
            text="Count"
        )

        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("No anomaly claims found.")

# Vehicle analysis
st.subheader("Claims by Vehicle Make")

make_counts = (
    filtered_df["vehicle_make"]
    .value_counts()
    .reset_index()
)

make_counts.columns = ["Vehicle Make", "Claims"]

fig3 = px.bar(
    make_counts,
    x="Vehicle Make",
    y="Claims",
    text="Claims"
)

st.plotly_chart(fig3, use_container_width=True)

# Garage analysis
st.subheader("Garage-wise Claim Analysis")

garage_counts = (
    filtered_df.groupby("garage_id")
    .agg(
        Total_Claims=("claim_id", "count"),
        Total_Amount=("claim_amount_inr", "sum")
    )
    .reset_index()
)

st.dataframe(
    garage_counts,
    use_container_width=True,
    hide_index=True
)

# Complete claims table
st.subheader("All Insurance Claims")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# Claim investigation
st.divider()

st.subheader("Claim Investigation")

claim_ids = filtered_df["claim_id"].dropna().astype(str).tolist()

if claim_ids:

    selected_claim = st.selectbox(
        "Select Claim ID",
        claim_ids
    )

    claim = filtered_df[
        filtered_df["claim_id"].astype(str) == selected_claim
    ].iloc[0]

    st.write("### Claim Details")

    a, b, c = st.columns(3)

    a.metric("Claim ID", claim["claim_id"])

    b.metric(
        "Claim Amount",
        f"₹{claim['claim_amount_inr']:,.2f}"
    )

    c.metric(
        "Classification",
        "ANOMALY" if claim["anomaly_label"] == 1 else "NORMAL"
    )

    details = {
        "Customer ID": claim["customer_id"],
        "Vehicle Number": claim["vehicle_number"],
        "Vehicle Make": claim["vehicle_make"],
        "Invoice Number": claim["invoice_number"],
        "Garage ID": claim["garage_id"],
        "Accident Date": claim["accident_date"],
        "Invoice Date": claim["invoice_date"],
        "Document Hash": claim["document_hash"],
        "Invoice Description": claim["invoice_description"],
        "Anomaly Type": claim["anomaly_type"]
    }

    st.json(details)

    if claim["anomaly_label"] == 1:
        st.warning(
            "Anomaly detected. Manual investigation is required."
        )
    else:
        st.success(
            "No anomaly indicated in the supplied dataset."
        )

    # Reviewer action
    st.write("### Reviewer Decision")

    with st.form("review_form"):

        decision = st.selectbox(
            "Select Action",
            [
                "Under Review",
                "Request Additional Documents",
                "Escalate for Investigation",
                "Recommend Approval",
                "Recommend Rejection"
            ]
        )

        remarks = st.text_area(
            "Reviewer Remarks"
        )

        submit = st.form_submit_button(
            "Submit Review"
        )

        if submit:
            st.success("Reviewer action recorded in this session.")

            st.write("Claim ID:", selected_claim)
            st.write("Decision:", decision)
            st.write("Remarks:", remarks)

else:
    st.info("No claims available for investigation.")

# Download filtered dataset
st.divider()

st.subheader("Download Reports")

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Claims Report",
    data=csv,
    file_name="claimwise_report.csv",
    mime="text/csv"
)

st.caption(
    "ClaimWise AI provides decision support. "
    "Anomaly detection is not proof of fraud. "
    "Final decisions require authorized human review."
)