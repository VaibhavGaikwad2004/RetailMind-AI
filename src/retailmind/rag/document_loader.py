
from pathlib import Path
from pypdf import PdfReader
from docx import Document


PROJECT_ROOT = Path(__file__).resolve().parents[3]

SUPPORTED_EXTENSIONS = {".txt", ".md", ".pdf", ".docx"}


class DocumentLoader:

    def __init__(self, chunk_size=1000, chunk_overlap=200):
        if chunk_size <= 0:
            raise ValueError("chunk_size must be positive.")

        if chunk_overlap < 0 or chunk_overlap >= chunk_size:
            raise ValueError(
                "chunk_overlap must be non-negative and smaller than chunk_size."
            )

        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def load_document(self, file_path):

        file_path = Path(file_path)

        if not file_path.is_file():
            raise FileNotFoundError(f"File not found: {file_path}")

        extension = file_path.suffix.lower()

        if extension not in SUPPORTED_EXTENSIONS:
            raise ValueError(f"Unsupported file format: {extension}")

        if extension in {".txt", ".md"}:
            text = file_path.read_text(encoding="utf-8")

        elif extension == ".pdf":
            reader = PdfReader(str(file_path))
            text = "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

        elif extension == ".docx":
            document = Document(str(file_path))
            text = "\n".join(
                paragraph.text
                for paragraph in document.paragraphs
            )

        if not text.strip():
            raise ValueError("No extractable text found in document.")

        return text

    def chunk_text(self, text):

        if not text or not text.strip():
            return []

        text = " ".join(text.split())

        chunks = []
        start = 0
        text_length = len(text)

        while start < text_length:

            end = min(start + self.chunk_size, text_length)

            # Prefer splitting at a word boundary.
            if end < text_length:
                boundary = text.rfind(" ", start, end)

                if boundary > start:
                    end = boundary

            chunk = text[start:end].strip()

            if chunk:
                chunks.append(chunk)

            if end >= text_length:
                break

            start = end - self.chunk_overlap

        return chunks

    def load_and_chunk(self, file_path):

        text = self.load_document(file_path)
        chunks = self.chunk_text(text)

        return [
            {
                "chunk_id": index,
                "text": chunk,
                "source": Path(file_path).name
            }
            for index, chunk in enumerate(chunks)
        ]
