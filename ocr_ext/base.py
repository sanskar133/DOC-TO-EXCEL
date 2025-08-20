import os
from pathlib import Path
import json
from abc import ABC
from llm.base import LlmBase


class Extract_Text (ABC):

    def __init__(self):

        super.__init__()

        

    def extract_raw_text(self, input):
        '''
        perform ocr and return raw text
        '''

        text_from_ocr = ""
        
    def raw_to_structured(self, raw_text):

        response= self.llm.infer(raw_text)

        return response

