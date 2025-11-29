import pdfplumber

def extract_text_from_pdf(pdf_file):
    """
    Takes in the uploaded PDF file and extracts all readable text.
    """

    # I like to wrap the PDF reading logic in a try block just in case the
    # user uploads something weird (like a scanned photo PDF with no text).
    try:
        # Open the PDF using pdfplumber. This library does a great job at
        # keeping layout and formatting somewhat intact.
        with pdfplumber.open(pdf_file) as pdf:
            full_text = ""

            # Loop through each page of the PDF (résumés usually have 1–2 pages,
            # but we support multi-page just in case).
            for page in pdf.pages:
                # Extract the text from the current page
                page_text = page.extract_text()

                # Sometimes extract_text() returns None (example: scanned PDFs),
                # so we need to avoid problems by only adding real text.
                if page_text:
                    full_text += page_text + "\n"

        # Clean up the extracted text a bit:
        # - remove extra spaces
        # - strip weird characters
        # - ensure it's not an empty string
        cleaned_text = full_text.strip()

        # If the résumé had no readable text at all, send back a helpful error.
        if cleaned_text == "":
            return "No readable text found in this PDF. It may be scanned or image-only."

        # Finally, return the clean text so the other services can analyze it.
        return cleaned_text

    except Exception as e:
        # If ANYTHING goes wrong during PDF extraction, return the error so our
        # main API can show a useful message instead of crashing.
        return f"PDF extraction error: {str(e)}"
