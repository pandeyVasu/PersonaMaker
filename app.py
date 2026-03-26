import streamlit as st
import requests

st.set_page_config(page_title="Persona Maker", layout="wide")

# -------------------------
# HEADER
# -------------------------
st.title("🧠 Persona Maker")
st.markdown("Create AI Personas like News Reporter, Analyst, Creator, etc.")

# -------------------------
# SIDEBAR (CONFIG)
# -------------------------
st.sidebar.header("⚙️ Persona Settings")

persona_type = st.sidebar.selectbox(
    "Select Persona Type",
    ["News Reporter", "Content Creator", "Tech Analyst", "Custom"]
)

tone = st.sidebar.selectbox(
    "Tone",
    ["Formal", "Neutral", "Creative", "Analytical"]
)

style = st.sidebar.selectbox(
    "Style",
    ["Concise", "Detailed", "Storytelling"]
)

# -------------------------
# INPUT
# -------------------------
st.subheader("📝 Input")

user_input = st.text_area(
    "Enter your topic / idea",
    placeholder="e.g. AI in healthcare, breaking news, crypto scam..."
)

# -------------------------
# GENERATE BUTTON
# -------------------------
if st.button("🚀 Generate Persona Response"):

    if user_input.strip() == "":
        st.warning("Please enter some input")
    else:
        with st.spinner("Generating..."):

            # 👉 Replace this with your backend API
            response = f"""
Persona: {persona_type}
Tone: {tone}
Style: {style}

Input: {user_input}

Generated Output:
This is a placeholder response. Connect your backend here.
"""

            st.success("Done!")

            # -------------------------
            # OUTPUT
            # -------------------------
            st.subheader("📤 Output")
            st.code(response, language="markdown")

            # Copy button
            st.download_button(
                label="📥 Download Output",
                data=response,
                file_name="persona_output.txt",
                mime="text/plain"
            )

# -------------------------
# FOOTER
# -------------------------
st.markdown("---")
st.caption("Built with ❤️ using Streamlit")