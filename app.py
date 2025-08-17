import streamlit as st
import os
from dotenv import load_dotenv
from streamlit_option_menu import option_menu

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Social Matching System",
    page_icon="🤝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    
    .feature-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    
    .stat-box {
        background: #e3f2fd;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
        border: 1px solid #bbdefb;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🤝 Social Matching System</h1>
        <p>Find your perfect connections using AI-powered semantic matching</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Navigation menu
    selected = option_menu(
        menu_title=None,
        options=["Home", "Add Profile", "Search People", "View Profiles"],
        icons=["house", "person-plus", "search", "people"],
        menu_icon="cast",
        default_index=0,
        orientation="horizontal",
        styles={
            "container": {"padding": "0!important", "background-color": "#fafafa"},
            "icon": {"color": "#667eea", "font-size": "18px"}, 
            "nav-link": {"font-size": "16px", "text-align": "center", "margin":"0px", "--hover-color": "#eee"},
            "nav-link-selected": {"background-color": "#667eea"},
        }
    )
    
    if selected == "Home":
        show_home_page()
    elif selected == "Add Profile":
        show_add_profile_page()
    elif selected == "Search People":
        show_search_page()
    elif selected == "View Profiles":
        show_view_profiles_page()

def show_home_page():
    """Display the home page"""
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h3>👤 Create Your Profile</h3>
            <p>Build a detailed profile with your interests, values, and personality traits.</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("➕ Add Profile", key="home_add", use_container_width=True):
            st.switch_page("pages/1_Add_Profile.py")
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3>🔍 Smart Search</h3>
            <p>Use natural language to find people who share your interests and values.</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🔍 Search People", key="home_search", use_container_width=True):
            st.switch_page("pages/2_Search_People.py")
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <h3>📊 Browse Profiles</h3>
            <p>Explore all profiles with analytics and filtering options.</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("📊 View All", key="home_view", use_container_width=True):
            st.switch_page("pages/3_View_Profiles.py")
    
    # Quick stats
    from core.vector_store import VectorStore
    
    try:
        vector_store = VectorStore()
        profiles = vector_store.get_all_profiles()
        
        st.markdown("### 📈 System Statistics")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown('<div class="stat-box">', unsafe_allow_html=True)
            st.metric("Total Profiles", len(profiles))
            st.markdown('</div>', unsafe_allow_html=True)
        
        if profiles:
            ages = [p.age for p in profiles]
            locations = [p.location for p in profiles]
            all_interests = [interest for p in profiles for interest in p.interests]
            
            with col2:
                st.markdown('<div class="stat-box">', unsafe_allow_html=True)
                st.metric("Avg Age", f"{sum(ages)/len(ages):.1f}")
                st.markdown('</div>', unsafe_allow_html=True)
            
            with col3:
                st.markdown('<div class="stat-box">', unsafe_allow_html=True)
                st.metric("Cities", len(set(locations)))
                st.markdown('</div>', unsafe_allow_html=True)
            
            with col4:
                st.markdown('<div class="stat-box">', unsafe_allow_html=True)
                st.metric("Interests", len(set(all_interests)))
                st.markdown('</div>', unsafe_allow_html=True)
    
    except Exception as e:
        st.info("No profiles found yet. Start by adding some profiles or loading sample data.")
    
    # Demo section
    st.markdown("---")
    st.markdown("### 🚀 Quick Demo")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📥 Load Sample Data", type="primary"):
            from utils.sample_data import load_sample_profiles
            with st.spinner("Loading sample profiles..."):
                success = load_sample_profiles()
                if success:
                    st.success("✅ Sample profiles loaded successfully!")
                    st.balloons()
                    st.rerun()
                else:
                    st.error("❌ Error loading sample data")
    
    with col2:
        st.markdown("**Sample profiles include:**")
        st.write("• AI Researchers • Environmental Scientists")
        st.write("• Software Engineers • UX Designers")
        st.write("• Physics Professors • And more!")

def show_add_profile_page():
    """Redirect to add profile page"""
    st.switch_page("pages/1_Add_Profile.py")

def show_search_page():
    """Redirect to search page"""
    st.switch_page("pages/2_Search_People.py")

def show_view_profiles_page():
    """Redirect to view profiles page"""
    st.switch_page("pages/3_View_Profiles.py")

if __name__ == "__main__":
    main()