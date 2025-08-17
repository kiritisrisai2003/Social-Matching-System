import streamlit as st
from core.vector_store import VectorStore
from utils.helpers import display_profile_card, calculate_profile_stats
import pandas as pd
import plotly.express as px



import streamlit as st
from core.vector_store import VectorStore

if "vector_store" not in st.session_state:
    st.session_state.vector_store = VectorStore()

vector_store = st.session_state.vector_store
st.set_page_config(page_title="View Profiles", page_icon="📊")
st.title("📊 All Profiles")

# Initialize vector store
@st.cache_resource
def init_vector_store():
    return VectorStore()

vector_store = init_vector_store()

# Get all profiles
profiles = vector_store.get_all_profiles()

if not profiles:
    st.warning("No profiles found. Add some profiles first!")
    if st.button("Load Sample Data"):
        from utils.sample_data import load_sample_profiles
        if load_sample_profiles():
            st.success("Sample profiles loaded!")
            st.rerun()
else:
    # Statistics
    stats = calculate_profile_stats(profiles)
    
    st.markdown("### 📈 Profile Statistics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Profiles", stats["total_profiles"])
    with col2:
        st.metric("Average Age", f"{stats['avg_age']:.1f}")
    with col3:
        st.metric("Age Range", stats["age_range"])
    with col4:
        st.metric("Locations", stats["unique_locations"])
    
    # Visualizations
    st.markdown("### 📊 Profile Analytics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Age distribution
        ages = [p.age for p in profiles]
        age_df = pd.DataFrame({"Age": ages})
        fig1 = px.histogram(age_df, x="Age", title="Age Distribution", nbins=10)
        st.plotly_chart(fig1, use_container_width=True)
    
    with col2:
        # Location distribution
        locations = [p.location for p in profiles]
        location_counts = pd.Series(locations).value_counts()
        fig2 = px.pie(values=location_counts.values, names=location_counts.index, 
                     title="Location Distribution")
        st.plotly_chart(fig2, use_container_width=True)
    
    # Interest analysis
    st.markdown("### 🎯 Interest Analysis")
    all_interests = []
    for profile in profiles:
        all_interests.extend(profile.interests)
    
    interest_counts = pd.Series(all_interests).value_counts().head(10)
    fig3 = px.bar(x=interest_counts.index, y=interest_counts.values,
                  title="Top 10 Most Common Interests",
                  labels={"x": "Interest", "y": "Count"})
    st.plotly_chart(fig3, use_container_width=True)
    
    # Filter and search profiles
    st.markdown("### 🔍 Filter Profiles")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        age_range = st.slider("Age Range", 
                             min_value=min([p.age for p in profiles]),
                             max_value=max([p.age for p in profiles]),
                             value=(min([p.age for p in profiles]), max([p.age for p in profiles])))
    
    with col2:
        locations = list(set([p.location for p in profiles]))
        selected_location = st.selectbox("Location", ["All"] + locations)
    
    with col3:
        all_interests = list(set([interest for p in profiles for interest in p.interests]))
        selected_interest = st.selectbox("Interest", ["All"] + all_interests[:20])
    
    # Apply filters
    filtered_profiles = profiles
    
    if selected_location != "All":
        filtered_profiles = [p for p in filtered_profiles if p.location == selected_location]
    
    if selected_interest != "All":
        filtered_profiles = [p for p in filtered_profiles if selected_interest in p.interests]
    
    # Filter by age
    filtered_profiles = [p for p in filtered_profiles if age_range[0] <= p.age <= age_range[1]]
    
    st.markdown(f"### 👥 Profiles ({len(filtered_profiles)} found)")
    
    # Display profiles
    for i, profile in enumerate(filtered_profiles):
        with st.expander(f"{profile.name} - {profile.age}, {profile.location}"):
            display_profile_card(profile)
            
            # Additional details
            st.markdown("**Values:**")
            st.write(", ".join(profile.values))
            
            st.markdown("**Personality Traits:**")
            st.write(", ".join(profile.personality_traits))
            
            if profile.deal_breakers:
                st.markdown("**Deal Breakers:**")
                st.write(", ".join(profile.deal_breakers))