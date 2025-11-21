import requests, fitz
from io import BytesIO
from langchain_core.tools import tool

@tool
def pdfreader(url: str) -> str:
    """
    Downloads a PDF from the given URL and extracts all text.
    Returns the extracted text, or a clear error message if it fails.
    """

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        pdf_bytes = BytesIO(response.content)
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")

        text = ""
        for page in doc:
            text += page.get_text("text")
        doc.close()

        if not text.strip():
            return "Error: The PDF was downloaded but no text could be extracted."
        
        return text
    
    except requests.exceptions.HTTPError as e:
        return f"Error: Failed to download file. HTTP Status Code: {e.response.status_code}"
    except requests.exceptions.RequestException as e:
        return f"Error: Failed to download file. Network error: {str(e)}"
    except RuntimeError as e:
        if "empty" in str(e).lower() or "cannot open" in str(e).lower():
            return "Error: The downloaded file is empty or a corrupted PDF."
        return f"Error: PDF processing failed: {str(e)}"
    except Exception as e:
        return f"Error: An unexpected error occurred: {str(e)}"

