#The following code is the main Streamlit app that serves as the frontend for the AI logo generator. It includes multiple pages for user input, generates logos using the `generate_logo` function from `utils/api_client.py`, and allows users to download the generated logos and provide feedback.

import streamlit as st 
from utils.api_client import generate_logo
import base64 #This library is used to encode binary data (like images) into a text format that can be easily embedded in HTML or CSS. In this code, it's specifically used to convert the background images into base64 strings, allowing us to set them as background images in the Streamlit app without needing to reference external files. This helps in creating a more seamless and visually appealing user interface.
import json # This library is used for handling JSON data. In this code, it's primarily used to store user feedback in a structured format. When users submit their ratings and feedback for the generated logos, this data is saved as JSON in a local file, allowing for easy retrieval and analysis later on.
import os # This library is used for interacting with the operating system. In this code, it's used to create directories and manage file paths when saving user feedback. For example, it ensures that the "data" directory exists before attempting to save the feedback JSON file, preventing errors related to missing directories.
from datetime import datetime
from io import BytesIO # The purpose of this library is to handle binary data in memory as if it were a file. In this code, it's used to create an in-memory byte stream for the generated images, allowing us to easily convert them into a format that can be sent over the network or downloaded by the user without needing to save the images to disk first.

st.set_page_config(
    page_title="AI Logo Generator",
    page_icon="🎨",
    layout="wide"
)

# ---------------- SESSION ----------------
if "page" not in st.session_state: # Initialize page state
    st.session_state.page = 1
if "generated_images" not in st.session_state: # Initialize generated images state
    st.session_state.generated_images = None
if "selected_logo" not in st.session_state: # Initialize selected logo state
    st.session_state.selected_logo = None

# ---------------- HELPER ----------------
def get_base64(file_path): # Convert image file to base64 string for embedding in CSS
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

# ---------------- LOAD IMAGES ----------------
hero_bg = get_base64("assets/hero_bg.png")
bg_page2 = get_base64("assets/bg_page2.png")
bg_page3 = get_base64("assets/bg_page3.png")
bg_page4 = get_base64("assets/bg_page4.png")
bg_page5 = get_base64("assets/bg_page5.png")

page_backgrounds = {
    1: hero_bg,
    2: bg_page2,
    3: bg_page3,
    4: bg_page4,
    5: bg_page5,
}

current_page = st.session_state.page
active_bg = page_backgrounds.get(current_page, hero_bg)

# ---------------- GLOBAL STYLING ----------------
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
/* Make all labels bold and darker */
.header-card {{
    background: #fdeff2;
    border-radius: 12px;
    padding: 15px 25px;
    margin-top: 10px;
    margin-bottom: 15px;
    text-align: center;
    font-weight: 600;
    color: #1f2937;
    border: 2px solid #7c3aed;
    box-shadow: 0 6px 20px rgba(0,0,0,0.06);
}}           
            
label {{
    font-weight: 700 !important;
    color: #111827 !important;
}}

/* Make paragraph text darker */
p {{
    font-weight: 600 !important;
    color: #111827 !important;
}}

/* Make titles darker */
h1, h2, h3 {{
    font-weight: 800 !important;
    color: #111827 !important;
}}
html, body, [class*="css"] {{
    font-family: 'Inter', sans-serif;
}}

[data-testid="stAppViewContainer"] {{
    background-image: linear-gradient(
        rgba(255,255,255,0.10),
        rgba(255,255,255,0.10)
    ),
    url("data:image/png;base64,{active_bg}");
    background-size: cover;
    background-attachment: fixed;
    background-position: center;
}}

.topnav {{
    background-color: white;
    padding: 10px 30px;
    border-radius: 12px;
    margin-top: 15px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.06);
    display: flex;
    justify-content: space-between;
    align-items: center;
}}

.topnav .logo {{
    font-weight: 800;
    font-size: 20px;
    color: #4f46e5;
}}

.topnav a {{
    color: #1f2937;
    padding: 8px 14px;
    text-decoration: none;
    font-size: 16px;
    font-weight: 600;
}}

.stButton > button {{
    background: white;
    color: #1f2937;
    border: 2px solid #7c3aed;
    border-radius: 14px;
    font-weight: 600;
    padding: 0.7rem 1.6rem;
}}

.stButton > button:hover {{
    background: #7c3aed;
    color: white;
    transform: translateY(-2px);
    box-shadow: 0 10px 25px rgba(0,0,0,0.15);
}}
""", unsafe_allow_html=True)

# ---------------- NAV BAR ----------------
st.markdown("""
<div class="topnav">
    <div class="logo">AI Logo Generator</div>
    <div>
        <a href="#">Services</a>
        <a href="#">Products</a>
        <a href="#">About</a>
        <a href="#">Contact</a>
        <a href="#">Careers</a>
        <a href="#">Newsroom</a>
        <a href="#">🔍</a>
    </div>
</div>
""", unsafe_allow_html=True)

# ---------------- STEP HEADER ----------------
steps = ["Home", "Business Type", "Company Info", "Preferences", "Generate"]
path = " > ".join(steps[:current_page])

st.markdown(f"### Step {current_page} / 5")
st.markdown(f"**{path}**")
st.progress(current_page / 5)

# ---------------- HEADER CARD ----------------
st.markdown("""
<div class="header-card">
🚀 You Imagine, We Create.<br>
<span style="
    font-size:18px;
    letter-spacing:3px;
    font-weight:800;
    background: linear-gradient(90deg,#7c3aed,#2563eb);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
">POKAK TECHNOLOGIES</span><br>
<span style="
    display:block;
    margin-top:10px;
    font-size:15px;
    font-weight:600;
    color:#7c3aed;
">
ADARSH K K - AI_INTERN_LOGO_CREATION_WEBSITE
</span>
</div>
""", unsafe_allow_html=True)

# ---------------- PAGE NAVIGATION ----------------
def next_page():
    if st.session_state.page < 5:
        st.session_state.page += 1

def prev_page():
    if st.session_state.page > 1:
        st.session_state.page -= 1

# ---------------- PAGE 1 ----------------
if current_page == 1:
    st.title("Create Your Brand Identity")
    st.write("Professional AI-powered logos built in minutes.")
    st.button("Start Building Logos", on_click=next_page)

    st.divider()
    st.subheader("Frequently Asked Questions")

    with st.expander("How does the AI generate logos?"):
        st.write("Structured inputs → local diffusion model → image generation.")

    with st.expander("Can I download high-quality files?"):
        st.write("Yes. Instant PNG download supported.")

    with st.expander("Will my data be stored?"):
        st.write("Feedback is stored locally for improvement.")

# ---------------- PAGE 2 ----------------
elif current_page == 2:
    st.title("Select Business Type")
    st.session_state.business_type = st.radio(
        "Choose category:",
        ["Services", "Physical Goods", "Tech / Software", "Creator"]
    )
    col1, col2 = st.columns(2)
    col1.button("Back", on_click=prev_page)
    col2.button("Next", on_click=next_page)

# ---------------- PAGE 3 ----------------
elif current_page == 3:
    st.title("Company Details")
    st.session_state.industry = st.text_input("Industry Or any related keyword")
    st.session_state.company_name = st.text_input("Company Name")
    st.session_state.tagline = st.text_input("Tagline")
    col1, col2 = st.columns(2)
    col1.button("Back", on_click=prev_page)
    col2.button("Next", on_click=next_page)

# ---------------- PAGE 4 ----------------
elif current_page == 4:
    st.title("Brand Preferences")
    st.session_state.style = st.selectbox(
        "Brand Style", ["Modern", "Minimal", "Futuristic", "Friendly", "Professional"]
    )
    st.session_state.colors = st.text_input("Preferred Colors")
    st.session_state.font = st.selectbox(
        "Font Type", ["Sans-serif", "Serif", "Bold", "Handwritten"]
    )
    st.session_state.icon = st.text_input("Icon Preference")
    col1, col2 = st.columns(2)
    col1.button("Back", on_click=prev_page)
    col2.button("Next", on_click=next_page)

# ---------------- PAGE 5 ----------------
elif current_page == 5:
    st.title("Generate Logo")
    status_placeholder = st.empty()
    if st.button("Generate Logo"):
        data = {
            "business_type": st.session_state.get("business_type"),
            "industry": st.session_state.get("industry"),
            "company_name": st.session_state.get("company_name"),
            "tagline": st.session_state.get("tagline"),
            "style": st.session_state.get("style"),
            "colors": st.session_state.get("colors"),
            "font": st.session_state.get("font"),
            "icon": st.session_state.get("icon"),
        }

        status_placeholder.info("🟡 Loading / Preparing model...")

        with st.spinner("Generating image..."):
            status_placeholder.info("🔵 Generating logo...")
            image = generate_logo(data)

        status_placeholder.success("🟢 Logo generated successfully!")

        if image:
            st.session_state.generated_images = [image]
        else:
            st.error("Image generation failed.")

    if st.session_state.generated_images:

        for i, img in enumerate(st.session_state.generated_images):

            st.image(img, width=350)

            # ---------- Download ----------
            buffer = BytesIO()
            img.save(buffer, format="PNG")
            buffer.seek(0)

            st.download_button(
                label="Download Logo",
                data=buffer,
                file_name="generated_logo.png",
                mime="image/png"
            )

            st.markdown("### ⭐ Rate This Logo")

            rating = st.slider(
                "Rating",
                1,
                5,
                3,
                key=f"rating_{i}"
            )

            feedback_text = st.text_area(
                "Write your feedback (optional)",
                key=f"feedback_{i}"
            )

            if st.button("Submit Feedback", key=f"submit_{i}"):

                feedback_data = {
                    "timestamp": str(datetime.now()),
                    "business_type": st.session_state.get("business_type"),
                    "industry": st.session_state.get("industry"),
                    "company_name": st.session_state.get("company_name"),
                    "style": st.session_state.get("style"),
                    "rating": rating,
                    "feedback": feedback_text
                }

                os.makedirs("data", exist_ok=True)
                file_path = "data/feedback.json"

                if os.path.exists(file_path):
                    with open(file_path, "r") as f:
                        existing = json.load(f)
                else:
                    existing = []

                existing.append(feedback_data)

                with open(file_path, "w") as f:
                    json.dump(existing, f, indent=4)

                st.success("✅ Thank you for your feedback!")

    st.button("Back", on_click=prev_page)
