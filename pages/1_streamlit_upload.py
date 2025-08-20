import streamlit as st
from google.cloud import documentai_v1 as documentai
from google.oauth2 import service_account
import os
import uuid
import tempfile
from datetime import datetime
from typing import List, Dict, Any
import json
from llm.gemini import LlmGemini
from ocr_ext.read_pdf import Extract_Text_From_PDF
from utils.excel_utils import flatten_invoice
from openpyxl import Workbook
import io
import pandas as pd

st.title("Upload Documents")

if "docs_to_upload" not in st.session_state:
    st.session_state.docs_to_upload = []

if "processed_excel" not in st.session_state:
    st.session_state.processed_excel = None


if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = set()

# File uploaders
uploaded_invoice = st.file_uploader("Upload Invoice", type=["pdf"], key='abc')
if uploaded_invoice is not None and uploaded_invoice.name not in st.session_state.uploaded_files:
    st.session_state.docs_to_upload.append(uploaded_invoice)
    st.session_state.uploaded_files.add(uploaded_invoice.name)

uploaded_po = st.file_uploader("Upload Purchase Order", type=["pdf"], key='def')
if uploaded_po is not None and uploaded_po.name not in st.session_state.uploaded_files:
    st.session_state.docs_to_upload.append(uploaded_po)
    st.session_state.uploaded_files.add(uploaded_po.name)

uploaded_agreement = st.file_uploader("Upload Agreement", type=["pdf"], key='ghi')
if uploaded_agreement is not None and uploaded_agreement.name not in st.session_state.uploaded_files:
    st.session_state.docs_to_upload.append(uploaded_agreement)
    st.session_state.uploaded_files.add(uploaded_agreement.name)


if st.session_state.docs_to_upload:
    st.write(f"**Uploaded files ({len(st.session_state.docs_to_upload)}):**")
    for doc in st.session_state.docs_to_upload:
        st.write(f"- {doc.name}")

if len(st.session_state.docs_to_upload) >= 2:
    if st.button("Process Documents"):
        wb = Workbook()
        ws = wb.active
        
        
        for doc in st.session_state.docs_to_upload:
            ocr = Extract_Text_From_PDF(doc)
            data = ocr()
            
            df = pd.DataFrame([data])
         
            ws.append(list(data.keys()))               

            #ws.append(list(data.values()))

            for row in df.itertuples(index=False, name=None):
                ws.append(row)

        excel_buffer = io.BytesIO()
        wb.save(excel_buffer)
        excel_buffer.seek(0)
        
        st.session_state.processed_excel = excel_buffer.getvalue()
        
        st.success(f"Successfully processed {len(st.session_state['docs_to_upload'])} documents!")

        st.session_state.docs_to_upload.clear()
        #st.session_state.uploaded_files.clear()
else:
    st.warning("Enough Documents Not Uploaded!")


if st.session_state.processed_excel is not None:
    st.write("### Download Processed Data")
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"extracted_data_{timestamp}.xlsx"
    
    st.download_button(
        label="Download Excel File",
        data=st.session_state.processed_excel,
        file_name=filename,
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        help="Click to download the processed document data as Excel file"
    )


if st.session_state.docs_to_upload:
    if st.button("Clear All Files"):
        st.session_state.docs_to_upload.clear()
        st.session_state.uploaded_files.clear()
        st.session_state.processed_excel = None
        st.rerun()




