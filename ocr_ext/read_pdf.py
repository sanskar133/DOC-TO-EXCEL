import fitz
from ocr_ext.base import Extract_Text
from pathlib import Path
from llm.gemini import LlmGemini
from prompt import upload_prompt_template

class Extract_Text_From_PDF(Extract_Text):

    def __init__(self, file_input):

        if hasattr(file_input, 'read'): # <-- streamlit uploaded fiel
            self.file_content = file_input.getvalue()
            self.from_bytes = True
        else:  # <-- file path
            self.file_path = file_input
            self.from_bytes = False
    
        self.llm = LlmGemini()
        self.prompt_template = upload_prompt_template

    def extract_raw_text(self):

        if self.from_bytes:

            doc = fitz.open("pdf", self.file_content)
        else:
            doc = fitz.open(self.file_path)

        full_text = "".join(page.get_text() for page in doc)
        return full_text
    

    def raw_to_structured(self, raw_text):

        prompt = upload_prompt_template.format(raw_text = raw_text)

        structured_response = self.llm.infer(prompt_str= prompt)

        return structured_response
    
    def __call__(self):
        """Run the full pipeline: PDF → raw text → structured output."""
        raw_text = self.extract_raw_text()
        return self.raw_to_structured(raw_text)








        
    