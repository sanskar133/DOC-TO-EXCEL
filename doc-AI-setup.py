from google.cloud import documentai_v1 as documentai
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload


creds = service_account.Credentials.from_service_account_file(
    "theta-webbing-466806-k0-75f7bfa6cc85.json"
)


client = documentai.DocumentProcessorServiceClient(credentials=creds)


project_id = "theta-webbing-466806-k0"
location = "us"  # or "eu"
processor_id = "1ff052ca32bc2d5"
name = f"projects/{project_id}/locations/{location}/processors/{processor_id}"

with open("sample_invoice.pdf", "rb") as f:
    content = f.read()

raw_document = documentai.RawDocument(content=content, mime_type="application/pdf")

request = documentai.ProcessRequest(name= name, raw_document=raw_document)
result = client.process_document(request=request)

# This is your OCR + parsed entities
doc = result.document
print(doc.text)  # Full text
print(doc.entities)  # Extracted fields