import streamlit as st
import pandas as pd
from datetime import datetime

# Page configuration - optimized for mobile/iPhone
st.set_page_config(
    page_title="Tonnage Calculator",
    page_icon="⚓",
    layout="centered",  # Better for mobile
    initial_sidebar_state="collapsed"  # Cleaner on small screens
)

# Custom CSS for better mobile experience
st.markdown("""
    <style>
    .main {
        padding-top: 1rem;
    }
    .stButton button {
        width: 100%;
        height: 3em;
    }
    .metric-container {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("⚓ Tonnage Calculator")
st.markdown("**Mobile-friendly tool for quick tonnage calculations**")

# Tabs for different calculation modes
tab1, tab2, tab3 = st.tabs(["Ship Tonnage", "Cargo/Truck", "Custom Converter"])

with tab1:
    st.subheader("Ship Gross / Net Tonnage")
    st.markdown("Common maritime formulas (simplified)")
    
    col1, col2 = st.columns(2)
    with col1:
        length = st.number_input("Length (m)", min_value=1.0, value=100.0, step=1.0)
        breadth = st.number_input("Breadth (m)", min_value=1.0, value=20.0, step=1.0)
    with col2:
        depth = st.number_input("Depth (m)", min_value=1.0, value=10.0, step=1.0)
        block_coeff = st.slider("Block Coefficient", 0.5, 0.9, 0.75)
    
    if st.button("Calculate Ship Tonnage", type="primary"):
        # Simplified Gross Tonnage approximation (GT ≈ K * L * B * D)
        gt = round(0.2 * length * breadth * depth * block_coeff, 1)
        nt = round(gt * 0.6, 1)  # Rough net tonnage
        
        st.success(f"**Gross Tonnage (GT):** {gt:,} tonnes")
        st.info(f"**Net Tonnage (NT):** {nt:,} tonnes")
        
        st.markdown("---")
        st.caption("Note: This is an approximation. Official calculations use more complex formulas and measurements.")

with tab2:
    st.subheader("Cargo / Truck Tonnage")
    
    cargo_type = st.selectbox(
        "Cargo Type",
        ["General Cargo", "Bulk (Grain)", "Bulk (Ore)", "Container (TEU)", "Liquid (Oil)"]
    )
    
    volume = st.number_input("Volume (m³)", min_value=0.1, value=100.0)
    density = st.number_input("Density (tonnes/m³)", min_value=0.1, value=1.0, step=0.1)
    
    if st.button("Calculate Cargo Weight", type="primary"):
        weight = round(volume * density, 2)
        st.metric("Total Cargo Weight", f"{weight:,} tonnes")
        
        # Simple recommendations
        if weight > 25:
            st.warning("⚠️ Heavy load — Check vehicle/truck limits")
        elif weight > 5:
            st.info("Medium load")
        else:
            st.success("Light load")

with tab3:
    st.subheader("Unit Converter")
    
    col_a, col_b = st.columns(2)
    with col_a:
        from_unit = st.selectbox("From", ["tonnes", "kg", "lbs", "short tons (US)", "long tons (UK)"], key="from")
        value = st.number_input("Value", value=1000.0)
    with col_b:
        to_unit = st.selectbox("To", ["tonnes", "kg", "lbs", "short tons (US)", "long tons (UK)"], key="to")
    
    conversion_factors = {
        "tonnes": 1,
        "kg": 0.001,
        "lbs": 0.000453592,
        "short tons (US)": 0.907185,
        "long tons (UK)": 1.01605
    }
    
    if st.button("Convert", type="primary"):
        if from_unit != to_unit:
            in_tonnes = value * conversion_factors[from_unit]
            result = in_tonnes * conversion_factors[to_unit]
            st.success(f"**{value} {from_unit} = {round(result, 4)} {to_unit}**")
        else:
            st.info("Same units — result is the same")

# History / Log (simple in-memory for demo)
if "history" not in st.session_state:
    st.session_state.history = []

if st.button("Save Calculation to Log"):
    # Placeholder - in real app you'd use a DB or file
    st.session_state.history.append({
        "time": datetime.now().strftime("%H:%M"),
        "type": "Calculation saved"
    })
    st.success("Saved!")

if st.session_state.history:
    st.subheader("Recent Calculations")
    for entry in reversed(st.session_state.history[-5:]):
        st.text(f"{entry['time']} - {entry['type']}")

st.caption("Tonnage App v1.0 • Optimized for iPhone & mobile")
