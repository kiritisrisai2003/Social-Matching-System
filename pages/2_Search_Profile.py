import streamlit as st
from core.matching_engine import MatchingEngine
from utils.helpers import display_profile_card, format_insights, create_compatibility_chart



import streamlit as st
from core.vector_store import VectorStore

if "vector_store" not in st.session_state:
    st.session_state.vector_store = VectorStore()

vector_store = st.session_state.vector_store

st.set_page_config(page_title="Search Profiles", page_icon="🔍")
st.title("🔍 Search Profiles")

matching_engine = MatchingEngine()

query = st.text_input("Enter your search query", 
                      placeholder="e.g., interested in AI research and hiking, creative and introverted...")

filters = {}
col1, col2, col3 = st.columns(3)

with col1:
    min_age = st.number_input("Min Age", min_value=18, max_value=100, value=18)
    filters["age_min"] = min_age
with col2:
    max_age = st.number_input("Max Age", min_value=18, max_value=100, value=60)
    filters["age_max"] = max_age
with col3:
    location = st.text_input("Location Filter (optional)")
    if location.strip():
        filters["location"] = location

top_k = st.slider("Number of results", 1, 10, 5)

if st.button("Search") and query:
    results = matching_engine.enhanced_search(query, filters=filters, top_k=top_k)

    if not results:
        st.warning("No matching profiles found. Try a broader query.")
    else:
        # Show chart
        fig = create_compatibility_chart(results)
        if fig:
            st.plotly_chart(fig, use_container_width=True)

        # Show profiles
        for result in results:
            profile = result['profile']
            score = result.get('compatibility_breakdown', {}).get("overall_score", 0)
            insights = result.get('insights', [])

            with st.expander(f"{profile.name} - {score*100:.1f}% match"):
                display_profile_card(profile, similarity_score=score)
                st.markdown(format_insights(insights))
