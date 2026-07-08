import os
import re
from docx import Document
from docx.shared import Pt


class DocumentGenerator:
    """
    Creates a professional Microsoft Word document
    from the generated text.
    """

    def __init__(self):

        self.output_folder = "output"

        os.makedirs(self.output_folder, exist_ok=True)

    def generate(self, title: str, content: str):

        document = Document()

        # Main Title
        heading = document.add_heading(title, level=1)
        heading.runs[0].font.size = Pt(20)

        document.add_paragraph()

        lines = content.split("\n")

        for line in lines:

            line = line.strip()

            if not line:
                continue

            # Detect headings
            if (
                len(line) < 60
                and not line.endswith(".")
            ):
                document.add_heading(line, level=2)
            else:
                document.add_paragraph(line)

        filename = (
            title.replace(" ", "_")
                 .replace(":", "")
                 .replace("/", "_")
        )

        filepath = os.path.join(
            self.output_folder,
            f"{filename}.docx"
        )

        document.save(filepath)

        return filepath