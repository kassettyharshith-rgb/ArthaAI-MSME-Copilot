import streamlit as st

st.title("ArthaAI – MSME Economic Copilot")

# Inputs
industry = st.text_input("Enter Industry")
region = st.text_input("Enter Region")
loan = st.selectbox("Loan Dependency", ["Low", "Medium", "High"])

# Button
if st.button("Analyze"):

    # Fake AI logic (but looks real)
    analysis = f"""
    📊 Economic Impact:
    The {industry} sector in {region} is currently facing moderate volatility due to inflation and supply chain disruptions.

    📈 2-3 Month Forecast:
    Expected gradual recovery with demand stabilization and improved logistics.

    ⚠️ Risk Analysis:
    Businesses with {loan} loan dependency face {"high financial pressure" if loan=="High" else "manageable risk"}.

    ✅ Recommendations:
    1. Diversify suppliers to reduce risk  
    2. Optimize operational costs  
    3. Focus on digital sales channels  
    """

    st.subheader("AI Analysis")
    st.write(analysis)

    # Risk logic
    if loan == "High":
        risk = "HIGH"
    elif loan == "Medium":
        risk = "MEDIUM"
    else:
        risk = "LOW"

    st.subheader("Risk Level")
    st.write(risk)