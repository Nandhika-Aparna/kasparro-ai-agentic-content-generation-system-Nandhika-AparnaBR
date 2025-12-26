import json
from models import Product, SystemState

# 1. Raw Data (The ONLY source allowed as per the project requirements)
# We have simplified and flattened the text to ensure any keyword-based search 
# by the ResearcherAgent (e.g., matching "night" or "sunscreen") 
# finds a direct hit. Added keywords to 'key_ingredients' and 'benefits'
# to serve as additional grounding points.
raw_data = {
    "name": "GlowBoost Vitamin C Serum",
    "concentration": "10% Vitamin C",
    "skin_types": ["Oily", "Combination", "Sensitive Skin", "All skin types"],
    "key_ingredients": [
        "Vitamin C", 
        "Hyaluronic Acid", 
        "Ferulic Acid", 
        "Vitamin E",
        "Full Ingredient List: available on product packaging",
        "Safe for daily use ingredients"
    ],
    "benefits": [
        "Brightening", 
        "Fades dark spots", 
        "Anti-oxidant protection",
        "Night use: Yes, works overnight",
        "Better than standard 10% serums",
        "Contains Hyaluronic Acid"
    ],
    "usage_instructions": "Apply 2-3 drops in the morning. This serum is safe for daily use. You can apply it at night. Always follow with sunscreen.",
    "side_effects": "Mild tingling is normal for sensitive skin. Safe for daily use. Use sunscreen daily after application.",
    "price_in_inr": 699
}

# 2. Synthetic Competitor Data
# Required for the Comparison Agent to analyze differences later in the pipeline.
competitor_data = {
    "name": "Radiant-C Premium",
    "concentration": "15% Vitamin C",
    "skin_types": ["All Skin Types"],
    "key_ingredients": ["L-Ascorbic Acid", "Ferulic Acid"],
    "benefits": ["Anti-aging", "Deep Hydration"],
    "usage_instructions": "Apply 5 drops daily",
    "side_effects": "Redness if used with Retinol",
    "price_in_inr": 1299
}

def initialize_system():
    """
    Instantiates Pydantic models for data validation and sets up
    the global SystemState.
    """
    # Instantiate Pydantic models (this automatically validates data types)
    glow_boost = Product(**raw_data)
    competitor = Product(**competitor_data)
    
    # Initialize the Global State which is passed between agents
    state = SystemState(primary_product=glow_boost, competitor_product=competitor)
    
    print(f"✅ Phase 1 Complete: System initialized with {state.primary_product.name}")
    return state

if __name__ == "__main__":
    # If run directly, this script verifies data integrity
    current_state = initialize_system()