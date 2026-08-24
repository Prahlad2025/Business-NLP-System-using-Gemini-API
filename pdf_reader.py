import pdfplumber
import PyPDF2

class PDFReader:

    @staticmethod
    def read_pdf(filepath):
        """
        Extract text from a PDF using pdfplumber (accurate for complex layouts).
        Falls back to PyPDF2 if needed.
        """
        try:
            # Preferred extraction method
            text = ""
            with pdfplumber.open(filepath) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() or ""
            
            if text.strip():
                return text
        
        except Exception as e:
            print(f"pdfplumber failed, trying PyPDF2... ({e})")

        # Fallback method
        try:
            pdf_reader = PyPDF2.PdfReader(filepath)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() or ""
            return text

        except Exception as e:
            print(f"❌ ERROR extracting PDF content: {e}")
            return ""
