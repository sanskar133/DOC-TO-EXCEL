import json
from abc import ABC


class LlmBase(ABC):
    """
    Abstract base class for LLM wrappers.

    Provides a default `infer` method (meant to be overridden) and a helper to parse LLM JSON output.
    """

    def __init__(self):
        """
        Initialize the base LLM class.
        """
        super().__init__()

    def infer(self, input):
        """
        Dummy inference method to be overridden by subclasses.

        Args:
            input (str): Input prompt or data for the LLM.

        Returns:
            str: Placeholder response.
        """
        return f"LLM response for {input}"

    def convert_to_json(self, text):
        """
        Converts a raw LLM response string to a JSON object, removing optional markdown-style code blocks.

        Args:
            text (str): The raw string response from the LLM.

        Returns:
            dict: Parsed JSON object.

        Raises:
            json.JSONDecodeError: If the string is not valid JSON.
        """
        #get first {
        left_brace_index = text.find('{')
        right_brace_index = text.rfind('}')
        cleaned = text[left_brace_index:right_brace_index + 1].strip()
        # cleaned = text.strip().removeprefix("```json").removesuffix("```").strip()
        if not cleaned:
            raise ValueError("LLM response is empty. Cannot convert to JSON.")
        try:
            return json.loads(cleaned)
        except json.JSONDecodeError as e:
            raise ValueError(f"Failed to parse LLM response as JSON: {e}\nRaw response: {cleaned}")
        