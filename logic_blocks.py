"""
Requirement 4: Reusable 'content logic blocks'.
These are pure functions that apply rules to transform data into copy.
"""

def generate_benefits_block(benefits):
    """Formats a list of benefits into a clean bulleted string."""
    if not benefits:
        return "No specific benefits listed."
    return "\n".join([f" • {benefit}" for benefit in benefits])

def extract_usage_block(usage, side_effects):
    """Combines usage instructions and side effects into a protocol block."""
    protocol = f"PROTOCOL: {usage}"
    if side_effects:
        protocol += f"\n\nSAFETY NOTE: {side_effects}"
    return protocol

def compare_ingredients_block(product_a, product_b):
    """Analyzes shared and unique ingredients between two products."""
    if not product_b:
        return {"shared_actives": [], "primary_advantage": "N/A"}
        
    set_a = set(product_a.key_ingredients)
    set_b = set(product_b.key_ingredients)
    
    common = list(set_a.intersection(set_b))
    unique_a = list(set_a - set_b)
    
    advantage = f"{product_a.name} offers unique actives: {', '.join(unique_a)}" if unique_a else "Formulas are nearly identical."
    
    return {
        "shared_actives": common,
        "primary_advantage": advantage
    }