import streamlit as st
from PyPDF2 import PdfReader
from brain import find_best_role
import plotly.graph_objects as go
from fpdf import FPDF

# Page Configuration
st.set_page_config(page_title="AI Career Path Finder", page_icon="🔮", layout="wide")

# --- PLACE THIS AT THE TOP (Line 15-20 approx) ---
def create_pdf_report(role, score, missing_dict):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt="AI Career Path Finder Report", ln=True, align='C')
    pdf.set_font("Arial", 'I', 10)
    pdf.cell(200, 10, txt="Developed by Nagalakshmi N U", ln=True, align='C') 
    pdf.ln(10)
    
    # Body of the PDF
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Identified Path: {role}", ln=True)
    pdf.cell(200, 10, txt=f"Compatibility Score: {score}%", ln=True)
    pdf.ln(5)
    pdf.cell(200, 10, txt="Missing Skills to Acquire:", ln=True)
    for skill in missing_dict.keys():
        pdf.cell(200, 10, txt=f"- {skill}", ln=True)
    return pdf.output(dest='S').encode('latin-1')

# Load CSS
try:
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except FileNotFoundError:
    pass

@st.cache_resource
def get_ai_analysis(resume_text):
    return find_best_role(resume_text)

st.title("🔮 AI Career Path Finder")
st.write("---")

uploaded_file = st.file_uploader("Upload Profile (PDF)", type="pdf")

if uploaded_file:
    # 1. SIDEBAR LOGS (The technical "Live Look")
    with st.sidebar:
        st.divider()
        st.subheader("🖥️ Neural Engine Logs")
        log_placeholder = st.empty()
        log_placeholder.code("STATUS: Initializing...")
        
    with st.spinner("Processing Professional Architecture..."):
        # Step 1: Extraction
        log_placeholder.code("LOG: Extracting PDF Text Layers...")
        reader = PdfReader(uploaded_file)
        text = "".join([p.extract_text() for p in reader.pages])
        
        # Step 2: Vectorization & AI Call
        log_placeholder.code("LOG: Generating Vector Embeddings...")
        log_placeholder.code("LOG: Executing Cosine Similarity...")
        best_role, score, missing_dict = get_ai_analysis(text)
        
        # Step 4: Finalizing
        log_placeholder.code("STATUS: Match Identified.")
    
    # 2. DISPLAY RESULTS (Gauge and Title)
    res_col1, res_col2 = st.columns([1, 1])
    
    with res_col1:
        fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = score,
            title = {'text': "Alignment Confidence", 'font': {'color': "white"}},
            gauge = {'axis': {'range': [0, 100]}, 'bar': {'color': "#238636"}}
        ))
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', font={'color': "white"})
        st.plotly_chart(fig, use_container_width=True)

    with res_col2:
        st.header(f"🎯 Recommended: {best_role}")
        
        # Add the PDF Download Button here
        pdf_bytes = create_pdf_report(best_role, score, missing_dict)
        st.download_button(label="📥 Download Professional Report", data=pdf_bytes, file_name="Career_Analysis.pdf", mime="application/pdf")
        
        if st.button("🔄 Execute New Analysis"):
            st.cache_resource.clear()
            st.rerun()

    # 3. STRATEGIC ROADMAP (The Skill Links)
    st.divider()
    if missing_dict:
        st.subheader("🚀 Strategic Optimization Roadmap")
        st.write("Click the links below to access the intelligence curriculum for your missing skills:")
        
        roadmap_cols = st.columns(3)
        for i, (skill, link) in enumerate(missing_dict.items()):
            with roadmap_cols[i % 3]:
                st.info(f"**{skill}**")
                st.markdown(f"🔗 [Watch Tutorial]({link})")
    else:
        # If no skills are missing, show the success message
        st.balloons()
        st.success("🎯 **Perfect Alignment!** Your profile currently meets all technical requirements for this role.")