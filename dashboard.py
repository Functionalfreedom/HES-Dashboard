# HES AI Dashboard Prototype
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from reportlab.pdfgen import canvas
from io import BytesIO
from pyngrok import ngrok

def load_model(model_name):
    class MockModel:
        def predict(self, data):
            return {
                "cost": data["cost"].values,
                "output": data["demand"].values * (1 + 0.2 * (data["weather"] / 1000))
            }
    return MockModel()

st.set_page_config(page_title="HES Microgrid AI Dashboard", layout="wide")
st.title("HES Microgrid AI Dashboard")

# Ngrok for public access (optional; uncomment if running in Colab or for demos)
# ngrok.set_auth_token("YOUR_NGROK_AUTH_TOKEN")
# public_url = ngrok.connect(8501)
# st.write(f"Public dashboard URL: {public_url}")

st.sidebar.header("Haisla Trial Input")
scale = st.sidebar.number_input("Project Scale ($M)", min_value=5, max_value=20, value=10)
run = st.sidebar.button("Run Haisla Simulation")

haisla_data = pd.DataFrame({
    "solar_capacity": [1.0],
    "battery_storage": [500],
    "cost": [500000],
    "demand": [500]
})

if run:
    try:
        weather = np.random.normal(1000, 200, len(haisla_data))
        haisla_data["weather"] = weather
        model = load_model("microgrid_opt")
        pred = model.predict(haisla_data)
        savings = pred["cost"] * 0.3
        output = pred["output"]
        jobs = haisla_data["cost"].sum() // 200000
        equity = scale * 0.1

        st.header("Haisla Trial Results")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"**Savings**: ${savings[0]:,.0f}")
            st.markdown(f"**Output**: {output[0]:,.0f} MWh/year")
        with col2:
            st.markdown(f"**Jobs**: {jobs}")
            st.markdown(f"**Equity**: ${equity:.1f}M")

        fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 4))
        ax1.bar(["Original", "Optimized"], [haisla_data["cost"].sum(), haisla_data["cost"].sum() * 0.7], color=["#0078D7", "#28A745"])
        ax1.set_title("Cost Savings")
        ax1.set_ylabel("$")
        ax2.plot(np.arange(30), output[0] * np.ones(30), color="#28A745")
        ax2.set_title("Output (30 days)")
        ax2.set_ylabel("MWh")
        ax3.pie([jobs, equity], labels=["Jobs", "Equity ($M)"], colors=["#0078D7", "#28A745"])
        ax3.set_title("Indigenous Benefits")
        st.pyplot(fig)

        if st.button("Download Report"):
            buffer = BytesIO()
            pdf = canvas.Canvas(buffer)
            pdf.drawString(100, 800, f"Savings: ${savings[0]:,.0f}")
            pdf.drawString(100, 780, f"Output: {output[0]:,.0f} MWh/year")
            pdf.drawString(100, 760, f"Jobs: {jobs}, Equity: ${equity:.1f}M")
            pdf.save()
            buffer.seek(0)
            st.download_button("Download PDF", buffer, "HES_Haisla_Report.pdf", "application/pdf")
            st.write("Report generated!")

    except Exception as e:
        st.error(f"Error: {str(e)}")
else:
    st.info("Click 'Run Haisla Simulation' to see results.")

st.markdown("<p style='text-align: center; font-style: italic;'>HES: Transforming Clean Energy</p>", unsafe_allow_html=True)