import streamlit as st
from fpdf import FPDF
import os

st.set_page_config(page_title="ATS CV Generator", layout="centered")
st.title("📄 ATS CV Generator")

st.markdown("""
Fill in your CV details below.  
Your PDF will be clean, ATS-friendly, and ready to download.  
**Bold headings, structured layout, and no graphics — just pure power.**
""")

# --- Clean text function ---
def clean_text(text: str) -> str:
    if not text:
        return ""
    return (text.replace("–", "-")
                .replace("—", "-")
                .replace("“", '"')
                .replace("”", '"')
                .replace("’", "'")
                .replace("…", "..."))

# --- User Inputs ---
name = st.text_input("Full Name")
email = st.text_input("Email")
location = st.text_input("Location")

summary = st.text_area("Professional Summary")
competencies = st.text_area("Core Competencies")
experience = st.text_area("Professional Experience")
projects = st.text_area("AI & Projects / Other Projects")
education = st.text_area("Education")
certifications = st.text_area("Certifications & Training")
vision = st.text_area("Career Vision")

# --- PDF Generator ---
if st.button("Generate PDF"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    # Header
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(200, 10, txt=clean_text(name), ln=True, align='C')
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Email: {clean_text(email)} | Location: {clean_text(location)}", ln=True, align='C')
    pdf.ln(10)

    # Sections
    def add_section(title, content):
        if content.strip():
            pdf.set_font("Arial", 'B', 12)
            pdf.cell(200, 10, txt=clean_text(title), ln=True)
            pdf.set_font("Arial", size=12)
            pdf.multi_cell(0, 10, clean_text(content))
            pdf.ln(5)

    add_section("Professional Summary", summary)
    add_section("Core Competencies", competencies)
    add_section("Professional Experience", experience)
    add_section("AI & Projects / Other Projects", projects)
    add_section("Education", education)
    add_section("Certifications & Training", certifications)
    add_section("Career Vision", vision)

    # Save PDF
    pdf.output("Generated_CV.pdf")

    # Show download button
    with open("Generated_CV.pdf", "rb") as file:
        st.download_button(
            label="📥 Download Your CV",
            data=file,
            file_name="ATS_CV.pdf",
            mime="application/pdf"
        )
    st.success("✅ Your CV is ready! Click above to download.")

