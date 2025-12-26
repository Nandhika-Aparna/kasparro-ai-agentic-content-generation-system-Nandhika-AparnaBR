import os
from openai import OpenAI
from typing import List
from models import Product, Question, QuestionList
from dotenv import load_dotenv

# Load variables from .env file if it exists in the project root
load_dotenv()

# Retrieve the API key from environment variables. 
api_key = os.environ.get("OPENAI_API_KEY")

# Initialize the OpenAI client. 
client = OpenAI(api_key=api_key)

class InquisitorAgent:
    """
    To handle the Quota Error without billing, we use a hybrid approach.
    If the API fails or is unavailable, we fall back to a Mock logic 
    to ensure the pipeline remains runnable.
    """
    def __init__(self, model="gpt-4o-mini", use_mock=True):
        self.model = model
        self.use_mock = use_mock

    def generate_questions(self, product: Product) -> List[Question]:
        if self.use_mock:
            return self._get_mock_questions(product)
            
        try:
            system_prompt = (
                "You are an expert E-commerce Inquisitor. Your task is to generate 15+ "
                "diverse customer questions about a product based ONLY on the provided data. "
                "Categories should include: Safety, Usage, Comparison, and Benefits."
            )
            
            user_content = f"Product Data: {product.model_dump_json()}"

            response = client.beta.chat.completions.parse(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_content},
                ],
                response_format=QuestionList,
            )
            return response.choices[0].message.parsed.questions
        except Exception as e:
            print(f"⚠️ API Error: {e}. Falling back to Mock Data...")
            return self._get_mock_questions(product)

    def _get_mock_questions(self, product: Product) -> List[Question]:
        """Generates 15+ questions locally to bypass API quota limits."""
        questions = [
            # Usage Category
            Question(category="Usage", question_text=f"How many drops of {product.name} should I use?"),
            Question(category="Usage", question_text="Can I apply this serum at night?"),
            Question(category="Usage", question_text="Do I need to apply sunscreen after this?"),
            Question(category="Usage", question_text="Is it safe for daily use?"),
            # Safety Category
            Question(category="Safety", question_text="I have oily skin, is this for me?"),
            Question(category="Safety", question_text="Is tingling normal after application?"),
            Question(category="Safety", question_text="Can I use this if I have sensitive skin?"),
            Question(category="Safety", question_text="Are there any side effects?"),
            # Benefits Category
            Question(category="Benefits", question_text=f"What are the main benefits of {product.name}?"),
            Question(category="Benefits", question_text="Will this help with dark spots?"),
            Question(category="Benefits", question_text="Does it contain Hyaluronic Acid?"),
            Question(category="Benefits", question_text="What is the concentration of Vitamin C?"),
            # Comparison & Purchase
            Question(category="Comparison", question_text=f"Is {product.name} better than other 10% serums?"),
            Question(category="Comparison", question_text="How does the price compare to premium brands?"),
            Question(category="Purchase", question_text=f"Is ₹{product.price_in_inr} a good price for this?"),
            Question(category="Purchase", question_text="Where can I find the full ingredient list?")
        ]
        return questions