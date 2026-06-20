# pyrefly: ignore [missing-import]
import streamlit as st
# pyrefly: ignore [missing-import]
import plotly.express as px
import pandas as pd

from modules.data_loader import load_data
from modules.analytics import calculate_metrics
from modules.forecasting import forecast_sales
from modules.gemini_helper import ask_gemini
from modules.report_generator import generate_report

st.set_page_config(
    page_title="AI Data Analysis Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS (Glassmorphism & Animations) ---
st.markdown("""
<style>
    /* Metric Cards Glassmorphism */
    div[data-testid="metric-container"] {
        background: rgba(21, 27, 43, 0.7);
        border: 1px solid rgba(0, 229, 255, 0.2);
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.5);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 20px;
        transition: all 0.3s ease;
    }
    
    /* Hover Animation for Metrics */
    div[data-testid="metric-container"]:hover {
        transform: translateY(-5px);
        border: 1px solid rgba(0, 229, 255, 0.8);
        box-shadow: 0 8px 40px rgba(0, 229, 255, 0.2);
    }
    
    /* Custom Header Styling */
    .premium-header {
        background: linear-gradient(90deg, #0b0f19 0%, #151b2b 100%);
        padding: 30px;
        border-radius: 15px;
        margin-bottom: 30px;
        border-left: 5px solid #00E5FF;
        box-shadow: 0 4px 20px rgba(0,0,0,0.5);
    }
    
    /* Fixed Footer */
    .fixed-footer {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background-color: rgba(11, 15, 25, 0.95);
        backdrop-filter: blur(5px);
        text-align: center;
        color: #555;
        font-size: 11px;
        font-family: monospace;
        padding: 12px 0;
        z-index: 999;
        border-top: 1px solid rgba(0, 229, 255, 0.2);
        transition: color 0.3s ease;
    }
    .fixed-footer:hover {
        color: #00E5FF;
    }
</style>
""", unsafe_allow_html=True)

# --- CUSTOM HEADER ---
st.markdown("""
    <div class='premium-header'>
        <h1 style='margin:0; font-weight: 800; letter-spacing: 1px; color: #00E5FF;'>
            📊 AI Data Analysis Dashboard
        </h1>
        <p style='margin: 8px 0 4px 0; font-size: 22px; font-weight: 700; color: #e0e0e0;'>Welcome to the Future of Data Analysis</p>
        <p style='margin: 0; font-size: 15px; color: #8892b0;'>Upload, Visualize, Forecast, and Analyze with AI</p>
    </div>
""", unsafe_allow_html=True)

# File Uploader
uploaded_file = st.file_uploader(
    "Upload Secure Dataset (CSV/XLSX)",
    type=["csv", "xlsx"]
)

if uploaded_file:
    raw_df = load_data(uploaded_file)
    df = raw_df.copy()

    # --- ADVANCED INTERACTIVE SIDEBAR ---
    st.sidebar.markdown("<h2 style='color: #00E5FF;'>Control Panel</h2>", unsafe_allow_html=True)
    with st.sidebar.expander("🔬 Advanced Filters", expanded=True):
        st.write("Dynamically slice your dataset:")
        categorical_cols = [col for col in df.columns if df[col].dtype == 'object' or df[col].nunique() < 15]
        
        for col in categorical_cols:
            unique_vals = df[col].dropna().unique().tolist()
            selected_vals = st.multiselect(f"{col}", options=unique_vals, default=[])
            if len(selected_vals) > 0:
                df = df[df[col].isin(selected_vals)]
                
    st.sidebar.info(f"Currently displaying {df.shape[0]} / {raw_df.shape[0]} records.")

    # --- TOP ROW: GLOWING METRICS ---
    st.markdown("<h3 style='color: #e0e0e0;'>System Telemetry</h3>", unsafe_allow_html=True)
    metrics = calculate_metrics(df)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Active Records", f"{metrics['rows']:,}")
    m2.metric("Data Dimensions", f"{metrics['cols']:,}")
    m3.metric("Numeric Vectors", f"{metrics['numeric_cols']:,}")
    m4.metric("Null Artifacts", f"{metrics['missing_values']:,}")
    
    st.markdown("<br>", unsafe_allow_html=True)

    # --- MIDDLE ROW: INTERACTIVE CHART & DATA PREVIEW ---
    col_chart, col_data = st.columns([2, 1])

    with col_chart:
        st.markdown("<h3 style='color: #e0e0e0;'>Dynamic Visualization</h3>", unsafe_allow_html=True)
        cx, cy, ct = st.columns(3)
        with cx:
            x_axis = st.selectbox("X-Axis Vector", df.columns, key="x_axis")
        with cy:
            y_axis = st.selectbox("Y-Axis Vector", df.columns, key="y_axis")
        with ct:
            chart_type = st.selectbox("Render Mode", ["Scatter Plot", "Bar Chart", "Line Chart"])
            
        if chart_type == "Scatter Plot":
            fig = px.scatter(df, x=x_axis, y=y_axis, color_discrete_sequence=["#00E5FF"])
        elif chart_type == "Bar Chart":
            fig = px.bar(df, x=x_axis, y=y_axis, color_discrete_sequence=["#00E5FF"])
        else:
            fig = px.line(df, x=x_axis, y=y_axis, color_discrete_sequence=["#00E5FF"])
            
        # Apply Plotly Dark Theme
        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=20, r=20, t=30, b=20),
            height=450,
            font=dict(color="#8892b0")
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_data:
        st.markdown("<h3 style='color: #e0e0e0;'>Data Matrix</h3>", unsafe_allow_html=True)
        st.dataframe(df, use_container_width=True, height=450)

    st.markdown("<br>", unsafe_allow_html=True)

    # --- BOTTOM ROW: FORECAST & AI ASSISTANT ---
    col_forecast, col_ai = st.columns([1, 1])

    with col_forecast:
        st.markdown("<h3 style='color: #e0e0e0;'>Predictive Engine</h3>", unsafe_allow_html=True)
        date_cols = [col for col in df.columns if 'date' in col.lower() or 'time' in col.lower() or 'day' in col.lower()]
        numeric_cols = df.select_dtypes(include="number").columns.tolist()
        
        if len(date_cols) > 0 and len(numeric_cols) > 0:
            fd, ft = st.columns(2)
            with fd:
                forecast_date_col = st.selectbox("Temporal Vector", date_cols)
            with ft:
                forecast_target_col = st.selectbox("Target Vector", numeric_cols)
            
            f_df = pd.DataFrame({
                "Date": df[forecast_date_col],
                "Revenue": df[forecast_target_col]
            })
            
            with st.spinner("Processing temporal vectors..."):
                forecast = forecast_sales(f_df)

            if forecast.empty:
                st.warning("⚠️ Insufficient temporal data. Minimum 2 unique dates required.")
            else:
                forecast_fig = px.line(forecast, x="ds", y="yhat", title=f"Projection: {forecast_target_col}", color_discrete_sequence=["#FF007F"])
                forecast_fig.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    margin=dict(l=20, r=20, t=30, b=20), 
                    height=350,
                    font=dict(color="#8892b0")
                )
                st.plotly_chart(forecast_fig, use_container_width=True)
        else:
            st.info("💡 Predictive modeling requires valid temporal and numeric vectors.")

    with col_ai:
        st.markdown("<h3 style='color: #e0e0e0;'>AI Analyst Core</h3>", unsafe_allow_html=True)
        question = st.text_input("Query the AI Analyst:", placeholder="e.g., Identify anomalies in the dataset...")
        
        btn_col, rep_col = st.columns(2)
        with btn_col:
            if st.button("Initialize Analysis", type="primary", use_container_width=True):
                if question:
                    with st.spinner("Synthesizing response..."):
                        answer = ask_gemini(question, df)
                        st.success(answer)
                        st.toast("Analysis Complete!", icon="🚀")
                else:
                    st.warning("Please provide a query.")
        with rep_col:
            report = generate_report(metrics)
            st.download_button(
                "⬇️ Export Analysis Matrix",
                report,
                file_name="nexus_report.md",
                use_container_width=True
            )

else:       
    # --- INTERACTIVE LANDING PAGE (Empty State) ---
    st.markdown("<br>", unsafe_allow_html=True)
    

    # Feature Cards Showcase
    st.markdown("""
    <style>
        .feature-card {
            background: rgba(21, 27, 43, 0.4);
            border: 1px solid rgba(0, 229, 255, 0.1);
            border-radius: 15px;
            padding: 30px 20px;
            text-align: center;
            transition: all 0.3s ease;
            height: 100%;
        }
        .feature-card:hover {
            transform: translateY(-10px);
            border: 1px solid rgba(0, 229, 255, 0.5);
            box-shadow: 0 10px 30px rgba(0, 229, 255, 0.15);
            background: rgba(21, 27, 43, 0.8);
        }
        .feature-icon {
            font-size: 40px;
            margin-bottom: 15px;
        }
        .feature-title {
            color: #00E5FF;
            font-size: 20px;
            font-weight: bold;
            margin-bottom: 10px;
        }
        .feature-desc {
            color: #8892b0;
            font-size: 15px;
            line-height: 1.5;
        }
    </style>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    
    with c1:
        st.markdown("""
        <div class='feature-card'>
            <div class='feature-icon'>📈</div>
            <div class='feature-title'>Dynamic Visuals</div>
            <div class='feature-desc'>Instantly generate beautiful, interactive Plotly charts with zero code. Slice and dice your data on the fly.</div>
        </div>
        """, unsafe_allow_html=True)
        
    with c2:
        st.markdown("""
        <div class='feature-card'>
            <div class='feature-icon'>🔮</div>
            <div class='feature-title'>Predictive AI</div>
            <div class='feature-desc'>Leverage advanced Machine Learning models to automatically forecast future trends from your historical data.</div>
        </div>
        """, unsafe_allow_html=True)
        
    with c3:
        st.markdown("""
        <div class='feature-card'>
            <div class='feature-icon'>🤖</div>
            <div class='feature-title'>AI Analyst Core</div>
            <div class='feature-desc'>Chat with your dataset in plain English. Get exact mathematical answers synthesized by Google Gemini.</div>
        </div>
        """, unsafe_allow_html=True)

# --- CUSTOM FOOTER ---
st.markdown("""
    <div class='fixed-footer'>
        NEXUS INTELLIGENCE ENGINE v2.0 | SECURE PROCESSING FRAMEWORK<br>
        © 2026 Enterprise Systems. All rights reserved.
    </div>
""", unsafe_allow_html=True)