from models.user_profile import UserProfile
from core.embedding_engine import EmbeddingEngine
from core.vector_store import VectorStore
import uuid

def create_sample_profiles() -> list:
    """Create sample profiles for testing"""
    
    profiles = [
        UserProfile(
            user_id=str(uuid.uuid4()),
            name="Alice Chen",
            age=28,
            location="New York City",
            interests=["AI research", "rock climbing", "philosophy", "cooking"],
            values=["intellectual curiosity", "authenticity", "growth"],
            personality_traits=["analytical", "creative", "introverted"],
            profession="AI Researcher",
            bio="Passionate about advancing AI for social good. Love deep conversations about technology and weekend climbing adventures.",
            deal_breakers=["smoking", "dishonesty"]
        ),
        UserProfile(
            user_id=str(uuid.uuid4()),
            name="Marcus Thompson",
            age=32,
            location="San Francisco",
            interests=["tennis", "physics", "traveling", "wine tasting"],
            values=["growth mindset", "health", "adventure"],
            personality_traits=["outgoing", "competitive", "curious"],
            profession="Physics Professor",
            bio="Physics prof who loves explaining complex concepts. Always up for a tennis match or exploring new places.",
            deal_breakers=["smoking", "negativity"]
        ),
        UserProfile(
            user_id=str(uuid.uuid4()),
            name="Elena Rodriguez",
            age=26,
            location="Austin",
            interests=["environmental conservation", "hiking", "photography", "yoga"],
            values=["sustainability", "mindfulness", "community"],
            personality_traits=["passionate", "calm", "empathetic"],
            profession="Environmental Scientist",
            bio="Dedicated to protecting our planet. Love exploring nature and capturing its beauty through photography.",
            deal_breakers=["climate denial", "wastefulness"]
        ),
        UserProfile(
            user_id=str(uuid.uuid4()),
            name="David Kim",
            age=30,
            location="Seattle",
            interests=["software development", "board games", "craft beer", "music production"],
            values=["creativity", "collaboration", "continuous learning"],
            personality_traits=["logical", "friendly", "innovative"],
            profession="Software Engineer",
            bio="Full-stack developer who loves building things. Spend weekends making music and playing board games with friends.",
            deal_breakers=["dishonesty", "close-mindedness"]
        ),
        UserProfile(
            user_id=str(uuid.uuid4()),
            name="Sarah Johnson",
            age=29,
            location="Denver",
            interests=["mountain biking", "sustainable fashion", "meditation", "creative writing"],
            values=["authenticity", "balance", "environmental responsibility"],
            personality_traits=["adventurous", "introspective", "creative"],
            profession="UX Designer",
            bio="Designer passionate about creating meaningful experiences. Love outdoor adventures and quiet moments of reflection.",
            deal_breakers=["materialism", "environmental destruction"]
        )
    ]
    
    return profiles

def load_sample_profiles() -> bool:
    """Load sample profiles into the vector store"""
    try:
        profiles = create_sample_profiles()
        embedding_engine = EmbeddingEngine()
        vector_store = VectorStore()
        
        for profile in profiles:
            # Create embedding
            embedding = embedding_engine.create_embedding(profile.to_text())
            # Add to vector store
            vector_store.add_profile(profile, embedding)
        
        return True
    except Exception as e:
        print(f"Error loading sample profiles: {e}")
        return False