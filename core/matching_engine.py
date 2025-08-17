import numpy as np
from typing import List, Dict, Any
from models.user_profile import UserProfile
from core.embedding_engine import EmbeddingEngine
from core.vector_store import VectorStore
import re

class MatchingEngine:
    def __init__(self):
        self.embedding_engine = EmbeddingEngine()
        self.vector_store = VectorStore()
    
    def enhanced_search(self, query: str, filters: Dict = None, top_k: int = 5) -> List[Dict]:
        """Enhanced search with query processing and filtering"""
        
        # Parse query for specific criteria
        parsed_query = self._parse_query(query)
        
        # Create embedding for the query
        query_embedding = self.embedding_engine.create_embedding(query)
        
        # Get initial results
        results = self.vector_store.search_similar(query_embedding, top_k=top_k*2)
        
        # Apply additional filters
        filtered_results = self._apply_filters(results, parsed_query, filters)
        
        # Add insights and compatibility scores
        enhanced_results = []
        for result in filtered_results[:top_k]:
            enhanced_result = result.copy()
            enhanced_result['insights'] = self._generate_insights(result['profile'], parsed_query)
            enhanced_result['compatibility_breakdown'] = self._calculate_compatibility(result['profile'], parsed_query)
            enhanced_results.append(enhanced_result)
        
        return enhanced_results
    
    def _parse_query(self, query: str) -> Dict[str, Any]:
        """Parse natural language query to extract criteria"""
        
        # Extract interests
        interest_patterns = [
            r"interested in ([^,\.]+)",
            r"who love ([^,\.]+)",
            r"passionate about ([^,\.]+)",
            r"into ([^,\.]+)"
        ]
        
        interests = []
        for pattern in interest_patterns:
            matches = re.findall(pattern, query, re.IGNORECASE)
            interests.extend([match.strip() for match in matches])
        
        # Extract negative criteria
        negative_patterns = [
            r"don't want ([^,\.]+)",
            r"not ([^,\.]+)",
            r"without ([^,\.]+)",
            r"avoid ([^,\.]+)"
        ]
        
        negatives = []
        for pattern in negative_patterns:
            matches = re.findall(pattern, query, re.IGNORECASE)
            negatives.extend([match.strip() for match in matches])
        
        # Extract personality traits
        personality_keywords = [
            "creative", "analytical", "outgoing", "introverted", "extroverted",
            "adventurous", "calm", "energetic", "thoughtful", "spontaneous"
        ]
        
        found_traits = []
        query_lower = query.lower()
        for trait in personality_keywords:
            if trait in query_lower:
                found_traits.append(trait)
        
        return {
            "interests": interests,
            "negatives": negatives,
            "personality_traits": found_traits,
            "original_query": query
        }
    
    def _apply_filters(self, results: List[Dict], parsed_query: Dict, additional_filters: Dict = None) -> List[Dict]:
        """Apply filters based on parsed query and additional criteria"""
        
        filtered_results = []
        
        for result in results:
            profile = result['profile']
            
            # Check negative filters
            should_exclude = False
            for negative in parsed_query.get('negatives', []):
                if self._matches_criteria(profile, negative):
                    should_exclude = True
                    break
            
            if should_exclude:
                continue
            
            # Apply additional filters if provided
            if additional_filters:
                if 'age_min' in additional_filters and profile.age < additional_filters['age_min']:
                    continue
                if 'age_max' in additional_filters and profile.age > additional_filters['age_max']:
                    continue
                if 'location' in additional_filters and additional_filters['location'].lower() not in profile.location.lower():
                    continue
            
            filtered_results.append(result)
        
        return filtered_results
    
    def _matches_criteria(self, profile: UserProfile, criteria: str) -> bool:
        """Check if profile matches given criteria"""
        criteria_lower = criteria.lower()
        
        # Check in interests
        for interest in profile.interests:
            if criteria_lower in interest.lower():
                return True
        
        # Check in personality traits
        for trait in profile.personality_traits:
            if criteria_lower in trait.lower():
                return True
        
        # Check in deal breakers
        for deal_breaker in profile.deal_breakers:
            if criteria_lower in deal_breaker.lower():
                return True
        
        # Check in bio
        if criteria_lower in profile.bio.lower():
            return True
        
        return False
    
    def _calculate_compatibility(self, profile: UserProfile, parsed_query: Dict) -> Dict[str, Any]:
        """Calculate detailed compatibility breakdown"""
        
        compatibility = {
            "interest_match": 0,
            "personality_match": 0,
            "overall_score": 0,
            "matching_interests": [],
            "matching_traits": []
        }
        
        # Interest compatibility
        query_interests = parsed_query.get('interests', [])
        if query_interests:
            matching_interests = []
            for q_interest in query_interests:
                for p_interest in profile.interests:
                    if q_interest.lower() in p_interest.lower() or p_interest.lower() in q_interest.lower():
                        matching_interests.append(p_interest)
            
            compatibility["matching_interests"] = matching_interests
            compatibility["interest_match"] = len(matching_interests) / len(query_interests) if query_interests else 0
        
        # Personality compatibility
        query_traits = parsed_query.get('personality_traits', [])
        if query_traits:
            matching_traits = []
            for q_trait in query_traits:
                for p_trait in profile.personality_traits:
                    if q_trait.lower() in p_trait.lower() or p_trait.lower() in q_trait.lower():
                        matching_traits.append(p_trait)
            
            compatibility["matching_traits"] = matching_traits
            compatibility["personality_match"] = len(matching_traits) / len(query_traits) if query_traits else 0
        
        # Overall score (weighted average)
        compatibility["overall_score"] = (compatibility["interest_match"] * 0.6 + compatibility["personality_match"] * 0.4)
        
        return compatibility
    
    def _generate_insights(self, profile: UserProfile, parsed_query: Dict) -> List[str]:
        """Generate insights about why this person might be a good match"""
        
        insights = []
        
        # Interest-based insights
        matching_interests = []
        for q_interest in parsed_query.get('interests', []):
            for p_interest in profile.interests:
                if q_interest.lower() in p_interest.lower():
                    matching_interests.append(p_interest)
        
        if matching_interests:
            insights.append(f"Shares your interest in: {', '.join(matching_interests)}")
        
        # Personality insights
        matching_traits = []
        for q_trait in parsed_query.get('personality_traits', []):
            for p_trait in profile.personality_traits:
                if q_trait.lower() in p_trait.lower():
                    matching_traits.append(p_trait)
        
        if matching_traits:
            insights.append(f"Similar personality: {', '.join(matching_traits)}")
        
        # Professional insight
        insights.append(f"Works as {profile.profession}")
        
        # Value-based insight
        if profile.values:
            insights.append(f"Values: {', '.join(profile.values[:2])}")
        
        return insights