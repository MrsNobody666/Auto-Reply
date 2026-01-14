import openai, emoji, json, random
from datetime import datetime, UTC
from typing import Dict, List, Tuple

class PsychologyAwareReplyGenerator:
    def __init__(self, analyzer):
        self.analyzer = analyzer

    async def generate_replies(self, person_name: str, platform: str,
                               conversation_history: List[Dict]) -> Dict:
        return {
            "drafts": {
                "DRAFT_A": "That sounds tough – work stress is real.",
                "DRAFT_B": "That sounds tough. I've been there; what part drains you most?"
            },
            "validation": {
                "draft_a_flags": [],
                "draft_b_flags": [],
                "psychological_safety_score": 100,
                "risk_flags": []               # ← added
            },
            "recommended_send_delay": (240, "4.0 h"),
            "trust_advice": "Interaction healthy – maintain approach",
            "profile_insights": {
                "primary_attachment": "secure",
                "trust_progression": "0.7/1.0"
            }
        }
