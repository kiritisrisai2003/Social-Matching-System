import streamlit as st
import uuid
from models.user_profile import UserProfile
from core.embedding_engine import EmbeddingEngine
from core.vector_store import VectorStore




if "vector_store" not in st.session_state:
    st.session_state.vector_store = VectorStore()

vector_store = st.session_state.vector_store

st.set_page_config(page_title="Add Profile", page_icon="➕")
st.title("➕ Add a New Profile")

# Initialize engines
embedding_engine = EmbeddingEngine()
vector_store = VectorStore()

with st.form("add_profile_form"):
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=18, max_value=100, step=1)
    location = st.text_input("Location")
    profession = st.text_input("Profession")
    bio = st.text_area("Short Bio")

    interests = st.text_area("Interests (comma separated)").split(",")
    values = st.text_area("Values (comma separated)").split(",")
    traits = st.text_area("Personality Traits (comma separated)").split(",")
    deal_breakers = st.text_area("Deal Breakers (comma separated)").split(",")

    submitted = st.form_submit_button("Add Profile")

if submitted:
    profile = UserProfile(
        user_id=str(uuid.uuid4()),
        name=name.strip(),
        age=int(age),
        location=location.strip(),
        interests=[i.strip() for i in interests if i.strip()],
        values=[v.strip() for v in values if v.strip()],
        personality_traits=[t.strip() for t in traits if t.strip()],
        profession=profession.strip(),
        bio=bio.strip(),
        deal_breakers=[d.strip() for d in deal_breakers if d.strip()]
    )

    # Create embedding and add to vector store
    embedding = embedding_engine.create_embedding(profile.to_text())
    vector_store.add_profile(profile, embedding)

    st.success(f"✅ Profile for {name} added successfully!")
