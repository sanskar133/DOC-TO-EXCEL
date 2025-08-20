import google.generativeai as genai
from llm.base import LlmBase
import os
from dotenv import load_dotenv

load_dotenv()

class LlmGemini(LlmBase):
    """
    Wrapper for Google's Gemini model using the google-generativeai Python SDK.
    """

    def __init__(self):

        api_key = os.environ.get('GEMINI_API_KEY')

        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.5-flash')  

    def infer(self, prompt_str, sys_prompt=None, get_json=True):


        response = self.model.generate_content(prompt_str)

        llm_response = response.text.strip() if response.text else ""

        if get_json:
            llm_response = self.convert_to_json(llm_response)
        
        return llm_response
