from pydantic import BaseModel, Field
from typing import List, Optional

class Product(BaseModel):
    """The core data contract for all agents in the system."""
    name: str = Field(..., description="The brand name of the product")
    concentration: str = Field(..., description="Active ingredient percentage")
    skin_types: List[str] = Field(..., description="Targeted skin types")
    key_ingredients: List[str] = Field(..., description="List of active components")
    benefits: List[str] = Field(..., description="Key results or advantages")
    usage_instructions: str = Field(..., description="Application steps")
    side_effects: Optional[str] = Field(None, description="Known sensitivities")
    price_in_inr: int = Field(..., description="Price in Indian Rupees")

class Question(BaseModel):
    """A single generated question for the FAQ system."""
    category: str = Field(..., description="e.g., Safety, Usage, Comparison, Results")
    question_text: str = Field(..., description="The actual user query")

class QuestionList(BaseModel):
    """Wrapper for the LLM to return multiple questions at once."""
    questions: List[Question]

class SystemState(BaseModel):
    """The global 'Environment' state shared between agents."""
    primary_product: Product
    competitor_product: Optional[Product] = None
    generated_questions: List[Question] = []