import pytesseract

from PIL import Image

from langchain_core.documents import Document


class OCRLoader:

    def load_image(
        self,
        image_path
    ):

        image = Image.open(image_path)

        extracted_text = pytesseract.image_to_string(
            image
        )

        return [
            Document(
                page_content=extracted_text,
                metadata={
                    "source": image_path,
                    "type": "image"
                }
            )
        ]