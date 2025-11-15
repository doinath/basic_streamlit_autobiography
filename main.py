import streamlit as st
import os

st.set_page_config(
        page_title="Nathanael Autobiography",
        layout="centered"
    )

def initialize_css(file_name):
    try:
        with open(file_name) as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    except FileNotFoundError:
        st.warning(f"CSS file '{file_name}' not found.")

# Variables
title_text = 'AUTOBIOGRAPHY'
full_name = "Nathanael Jedd N. Del Castillo"
about_me = "A short summary about me is that I am taking Bachelor of Science in Computer Science at Cebu Institute of Technology - University. I am currently in pursuit of growth and learning."
contact_dets = "If you have any interest in discussing about Who I am as an indiviual or my experiences. Feel free to contact me here:"

# UI Layout

initialize_css("styles.css")

st.markdown(
    f"<span class='drop-shadow'>{title_text}<span/>",
    unsafe_allow_html=True
)

about_tab, contact_tab = st.tabs(['About me', "Contact"])

with about_tab:
    
    SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
    img_path = os.path.join(SCRIPT_DIR, "assets", "img", "profile.jpg")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(
        f"I am <span class='title'>**{full_name}**</span>",
        unsafe_allow_html=True
    )
        st.text_area(
        "**About Me Content**",
        height=170,
        value=f"{about_me}",
        key="about_me_content",
    )

    with col2:
        st.image(img_path, width=600)
        
    st.markdown("---")
    
    st.markdown(
    "<h2 style='text-align: center;'>Skills</h2>",
    unsafe_allow_html=True
    )
      
    skills = [
    {"name": "c++", "img": "cplusplus.png"},
    {"name": "c", "img": "c.png"},
    {"name": "java", "img": "java.png"},
    {"name": "python", "img": "python.jpg"},
    {"name": "jetbrains", "img": "jetbrains.jpg"},
    {"name": "google workspace", "img": "google.png"}
]
    
    skill_html = "<div style='display: flex; flex-wrap: wrap; gap: 5px; justify-content: center;'>"
    
    cols_per_row = 3

    for i in range(0, len(skills), cols_per_row):
        row_skills = skills[i:i+cols_per_row]
        cols = st.columns(len(row_skills))
        
        for col, skill in zip(cols, row_skills):
            skill_path = os.path.join(SCRIPT_DIR, "assets", "logos", skill["img"])
            
            if not os.path.exists(skill_path):
                st.error(f"Image not found: {skill_path}")
                continue
            
            with col:
                with st.container():
                    st.image(skill_path, width=50)
                    
                    st.markdown(f"""
                    <p style='
                        text-align:left;
                        margin-top: -10px; 
                        font-size: 16px;
                        line-height: 1.1;
                    '>
                        {skill['name']}
                    </p>
                """, unsafe_allow_html=True)        
    
with contact_tab:
    
    col1, col2 = st.columns([1.5, 1])
    
    with col1:
        st.text_area(
        "**Have any inquiries?**",
        height=170,
        value=f"{contact_dets}",
        key="Contact",
        
        )
        
    with col2:
        st.markdown(
            f"<span class='title'>**Contact and Resume**</span>",
            unsafe_allow_html=True
        )

        innercol1, innercol2 = st.columns(2)

        with innercol1:
            
            st.link_button(
                label="Facebook", 
                url="https://www.facebook.com/nathanaeljedd/", 
                type="secondary", 
                icon=":material/link:" 
            )
            
            st.link_button(
                label="Instagram", 
                url="https://www.instagram.com/nathanael_jedd/", 
                type="secondary", 
                icon=":material/link:" 
            )

        with innercol2:
            st.link_button(
                label="Email Me", 
                url="mailto:nathanaeljeddn.delcastillo@gmail.com", 
                type="secondary", 
                icon=":material/email:" 
            )
            
            st.link_button(
                label="Call Me", 
                url="tel:+639603555928", 
                type="primary", 
                icon=":material/phone:" 
            )
            
            st.link_button(
                label="Resume",
                url="https://drive.google.com/file/d/1xikeJEZPEKvPqfF-rcOqtiLblUAT7O4X/view?usp=drive_link",
                type="primary", 
                icon=":material/description:"
            )

    st.markdown("---")
    
