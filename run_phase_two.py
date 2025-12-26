import os
import sys

# Forces output to appear in terminal immediately
print("Checking environment...", flush=True)

try:
    from models import Product
    from agent_inquisitor import InquisitorAgent
    print("Dependencies loaded successfully.", flush=True)
except ImportError as e:
    print(f"Import Error: {e}")
    sys.exit(1)

# 1. Product Data (The Source of Truth)
glow_boost_data = {
    "name": "GlowBoost Vitamin C Serum",
    "concentration": "10% Vitamin C",
    "skin_types": ["Oily", "Combination"],
    "key_ingredients": ["Vitamin C", "Hyaluronic Acid"],
    "benefits": ["Brightening", "Fades dark spots"],
    "usage_instructions": "Apply 2-3 drops in the morning before sunscreen",
    "side_effects": "Mild tingling for sensitive skin",
    "price_in_inr": 699
}

def main():
    print("-" * 30, flush=True)
    print("🚀 SYSTEM START: Phase Two (Agentic Question Generation)", flush=True)
    print("-" * 30, flush=True)
    
    try:
        # Create the Product instance (Pydantic validates this automatically)
        product = Product(**glow_boost_data)
        print(f"📦 Data Validated: {product.name}", flush=True)
        
        # Initialize the Agent
        # Note: use_mock=True is set by default in agent_inquisitor.py 
        # to bypass OpenAI quota limits.
        inquisitor = InquisitorAgent(use_mock=True)
        
        mode_text = "MOCK MODE" if inquisitor.use_mock else f"LIVE API ({inquisitor.model})"
        print(f"🤖 Agent is active... [Mode: {mode_text}]", flush=True)
        
        # Generate Questions
        questions = inquisitor.generate_questions(product)
        
        if not questions:
            print("⚠️ Agent returned zero questions.", flush=True)
            return

        print(f"\n✅ SUCCESS! Generated {len(questions)} categorized questions:\n", flush=True)
        
        # Display the results in a formatted list
        current_cat = ""
        for i, q in enumerate(questions, 1):
            if q.category != current_cat:
                current_cat = q.category
                print(f"\n--- {current_cat.upper()} ---", flush=True)
            print(f"{i:02d}. {q.question_text}", flush=True)
            
        print("\n" + "-" * 30, flush=True)
        print("Phase Two completed. Ready for Phase Three (Researcher Agent).", flush=True)

    except Exception as e:
        print(f"\n❌ ERROR DETECTED:", flush=True)
        print(f"Type: {type(e).__name__}", flush=True)
        print(f"Message: {str(e)}", flush=True)

if __name__ == "__main__":
    print("Entering main function...", flush=True)
    main()