from app.ai.chunking.recursive_chunker import RecursiveChunker
from app.ai.embedding.embedding_service import EmbeddingService
from app.ai.parsing.pdf_service import PDFService
from app.ai.vectorstore.faiss_vector_store import FAISSVectorStore
from app.models.document import Document


class IndexingService:

    def __init__(
        self,
        chunker: RecursiveChunker,
        embedding_service: EmbeddingService,
        vector_store: FAISSVectorStore,
    ):
        self.chunker = chunker
        self.embedding_service = embedding_service
        self.vector_store = vector_store

    def index_document(
        self,
        document: Document,
    ):

        text = PDFService.extract_text(
            document.storage_path,
        )

        chunks = self.chunker.chunk(
            text=text,
            metadata={
                "document_id": document.id,
                "user_id": document.user_id,
                "filename": document.filename,
            },
        )

        embedded_chunks = self.embedding_service.embed(
            chunks,
        )

        self.vector_store.add_many(
            embedded_chunks,
        )

        self.vector_store.save()

        return embedded_chunks