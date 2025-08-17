import streamlit as st
import plotly.express as px
import pandas as pd
from typing import List, Dict, Any

def display_profile_card(profile, similarity_score=None):
    """Display a profile in a nice card format"""
    with st.container():
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown(f"### {profile.name}")
            st.write(f"**Age:** {profile.age} | **Location:** {profile.location}")
            st.write(f"**Profession:** {profile.profession}")
            st.write(f"**Bio:** {profile.bio}")
            
        with col2:
            if similarity_score:
                st.metric("Compatibility", f"{similarity_score:.1%}")
            
            st.write("**Interests:**")
            for interest in profile.interests[:3]:
                st.write(f"• {interest}")
            
            if len(profile.interests) > 3:
                st.write(f"+ {len(profile.interests) - 3} more")

def create_compatibility_chart(results: List[Dict]):
    """Create a compatibility visualization"""
    if not results:
        return None
    
    df = pd.DataFrame([
        {
            "Name": result['profile'].name,
            "Compatibility": result['similarity_score'],
            "Age": result['profile'].age,
            "Location": result['profile'].location
        }
        for result in results
    ])
    
    fig = px.scatter(
        df, 
        x="Age", 
        y="Compatibility",
        size="Compatibility",
        color="Location",
        hover_name="Name",
        title="Compatibility vs Age",
        size_max=15
    )
    
    return fig

def format_insights(insights: List[str]) -> str:
    """Format insights for display"""
    if not insights:
        return "No specific insights available."
    
    formatted = "**Why this might be a great match:**\n"
    for i, insight in enumerate(insights, 1):
        formatted += f"{i}. {insight}\n"
    
    return formatted

def calculate_profile_stats(profiles: List) -> Dict:
    """Calculate statistics about profiles"""
    if not profiles:
        return {}
    
    ages = [p.age for p in profiles]
    locations = [p.location for p in profiles]
    interests = []
    for p in profiles:
        interests.extend(p.interests)
    
    return {
        "total_profiles": len(profiles),
        "avg_age": sum(ages) / len(ages),
        "age_range": f"{min(ages)}-{max(ages)}",
        "unique_locations": len(set(locations)),
        "most_common_location": max(set(locations), key=locations.count),
        "total_interests": len(interests),
        "unique_interests": len(set(interests))
    }