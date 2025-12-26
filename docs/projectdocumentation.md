Project Documentation: Kasparro AI Agentic System

Problem Statement

The challenge involves transforming a single, limited product dataset into a variety of structured, machine-readable e-commerce content pieces (FAQ, Product Details, and Competitor Comparison). Traditional monoliths struggle with content consistency; therefore, an agentic system is required to automate reasoning and formatting while strictly adhering to the "Source of Truth" to prevent hallucinations.

Solution Overview

We implemented a Step-Pipeline Architecture where data flows sequentially through specialized agents. The system utilizes Pydantic for strict data contract enforcement and a "Logic Block" layer to handle deterministic formatting. This ensures that the agents focus on high-level reasoning (generating questions and finding intent) while the logic blocks handle structured output.

Scopes & Assumptions

Scope: Primarily designed for the "GlowBoost Vitamin C Serum" dataset.

Assumptions:

The Researcher Agent assumes that if a keyword isn't found in the text blob, the information is truly missing from the source.

Mock data fallbacks are utilized to ensure system reliability during OpenAI API rate-limiting or quota issues.

Competitor data (Radiant-C) is used solely for the comparison logic block.

System Design (Mandatory)

1. Agent Boundaries & Responsibilities

The system is divided into two primary agents with distinct input/output contracts to ensure modularity:

Inquisitor Agent (The "Thinker"):

Responsibility: Analyzes the Product model to generate 15+ diverse user queries.

Input: Product Pydantic Model.

Output: QuestionList (Categorized strings).

Logic: Uses zero-shot prompting to explore safety, usage, and price-related concerns.

Researcher Agent (The "Grounded Answerer"):

Responsibility: Acts as a search engine over the internal data model.

Input: QuestionList + Product Model.

Output: FAQPage (JSON-ready list of grounded answers).

Logic: Uses a refined keyword-matching and intent-detection engine to map queries to specific product fields (Price, Side Effects, Usage).

2. Reusable Logic Blocks

To avoid LLM non-determinism in UI-sensitive areas, we use pure Python functions in logic_blocks.py:

generate_benefits_block: Formats raw arrays into bulleted lists for the Product Page.

extract_usage_block: Merges application steps with safety warnings to create a "Protocol" block.

compare_ingredients_block: Performs set operations on ingredients to find "Shared Actives" and "Unique Advantages" between products.

3. Orchestration Flow (Step-Pipeline)

State Initialization: main.py validates the raw JSON input into a SystemState.

Inquiry Phase: InquisitorAgent generates a list of potential customer questions.

Research Phase: ResearcherAgent iterates through the questions, grounding each answer in the Product model.

Composition Phase: The Orchestrator (run_pipeline.py) passes the grounded data through Logic Blocks to fill the Product and Comparison templates.

Export: The system flushes the state into three machine-readable files: faq.json, product_page.json, and comparison_page.json.

Technical Implementation Notes

Zero-Hallucination Guardrail: The Researcher Agent is programmed to return "Information not available" if the keyword density in the source text is zero, preventing the LLM from making up ingredients or prices.

Extensibility: Adding a new page (e.g., a "Social Media Ad Copy" page) only requires a new template definition and a corresponding logic block, leaving the core agents untouched.