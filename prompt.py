
upload_prompt_template = """
You are an expert data extractor. Your job is to analyze the following raw text and produce a clean, flat JSON with simple key-value pairs suitable for Excel population.

Requirements:
- Return ONLY flat key-value pairs (no nested objects or lists)
- Use descriptive keys like "seller_name", "item_1_description", "total_amount"
- For multiple items, number them: "item_1_name", "item_2_name", etc.
- Preserve all numerical values, dates, names exactly as they appear
- Use underscore_separated_keys for consistency
- Ensure the JSON is syntactically valid

RAW TEXT:
{raw_text}

Return ONLY the flat JSON. No explanations.
"""

chat_prompt_template = """
Use the context below to answer the question.

Context:
{context_text}

Chat History:
{history_text}

Question:
{user_question}

Answer in detail and cite sections if available.

"""
