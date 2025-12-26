import json
import os
from main import initialize_system
from agent_inquisitor import InquisitorAgent
from agent_researcher import ResearcherAgent
import logic_blocks

def run_full_pipeline():
    print("🌊 STARTING KASPARRO AGENTIC PIPELINE")
    
    # 1. Initialize System Data (Internal Model - Requirement 1)
    state = initialize_system()
    primary = state.primary_product
    competitor = state.competitor_product
    
    # 2. FAQ PAGE GENERATION (Requirement 2 & 5)
    print("🤖 Agent 1: Generating 15+ Questions...")
    inquisitor = InquisitorAgent(use_mock=True)
    questions = inquisitor.generate_questions(primary)
    
    print("🤖 Agent 2: Researching & Grounding Answers...")
    researcher = ResearcherAgent()
    faq_data = researcher.research_answers(primary, questions)
    
    # 3. PRODUCT PAGE GENERATION (Requirement 3 & 4)
    # Using 'Content Logic Blocks' to transform data into template fields
    print("📝 Generating Product Page using Logic Blocks...")
    product_page = {
        "title": primary.name,
        "hero_copy": f"A powerful {primary.concentration} formula specifically designed for {', '.join(primary.skin_types)}.",
        "benefits_list": logic_blocks.generate_benefits_block(primary.benefits),
        "usage_protocol": logic_blocks.extract_usage_block(primary.usage_instructions, primary.side_effects),
        "price_tag": f"₹{primary.price_in_inr}"
    }

    # 4. COMPARISON PAGE GENERATION (Requirement 3 & 5)
    print("⚖️ Generating Comparison Page (Primary vs Competitor)...")
    comp_analysis = logic_blocks.compare_ingredients_block(primary, competitor)
    comparison_page = {
        "comparison_title": f"{primary.name} vs {competitor.name}",
        "analysis": {
            "value_leader": primary.name if primary.price_in_inr < competitor.price_in_inr else competitor.name,
            "ingredient_clash": comp_analysis,
            "recommendation": f"At ₹{primary.price_in_inr}, {primary.name} is the value choice for users seeking {primary.benefits[0]}."
        }
    }

    # 5. EXPORT TO MACHINE-READABLE JSON (Requirement 6)
    output_data = {
        "faq.json": faq_data.model_dump(),
        "product_page.json": product_page,
        "comparison_page.json": comparison_page
    }

    # Ensure output folder exists if needed, or save in root
    for filename, content in output_data.items():
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(content, f, indent=2, ensure_ascii=False)
        print(f"✅ Exported: {filename}")

    print("\n🚀 ALL AGENTIC TASKS COMPLETE.")

if __name__ == "__main__":
    run_full_pipeline()