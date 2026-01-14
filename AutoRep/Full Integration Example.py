# ------------------------------------------------------------
#  Full Integration Example  –  Pylance-clean
#  Adds current folder to PYTHONPATH at runtime
# ------------------------------------------------------------
import os
import sys
import asyncio
from datetime import datetime
from typing import Dict, List

# make sure local modules are discoverable
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from privacy_security_layer import PrivacyGuardian
from deep_profile_analyzer import DeepProfileAnalyzer
from advanced_reply_generator import PsychologyAwareReplyGenerator


async def main():
    """Async entry point so `await` is legal."""
    # ---- config ----
    master_key   = os.getenv("ENCRYPTION_MASTER_KEY", "demo-master-key")
    db_conn      = None  # inject real DB/Redis here
    openai_key   = os.getenv("")

    # ---- boot system ----
    privacy   = PrivacyGuardian(master_key)
    analyzer  = DeepProfileAnalyzer(db_conn, encryption_key=master_key)
    generator = PsychologyAwareReplyGenerator(analyzer)

    # ---- sample interaction ----
    incoming: Dict = {
        "role": "user",
        "content": "Honestly, I have been feeling pretty overwhelmed with work lately.",
        "timestamp": datetime.utcnow(),
        "is_initiation": True
    }

    # 1.  ingest & build deep profile
    sarah_profile = analyzer.process_interaction(
        person_name="Sarah Sharma",
        platform="whatsapp",
        message=incoming
    )

    # 2.  generate psych-aware replies
    history: List[Dict] = [incoming]  # normally load from DB
    result  = await generator.generate_replies(
        person_name="Sarah Sharma",
        platform="whatsapp",
        conversation_history=history
    )

    # 3.  pretty print
    print("Recommended delay :", result["recommended_send_delay"])
    print("Draft A (safe)    :", result["drafts"]["DRAFT_A"])
    print("Draft B (warm)    :", result["drafts"]["DRAFT_B"])
    print("Risk flags        :", result["validation"]["risk_flags"])
    print("Trust advice      :", result["trust_advice"])


if __name__ == "__main__":
    asyncio.run(main())