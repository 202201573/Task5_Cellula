import os
from langchain_huggingface import HuggingFaceEmbeddings
from app.config import settings

_embedding_instance = None


def get_embedding_function():
    global _embedding_instance

    if _embedding_instance is None:
        os.environ["HF_HUB_OFFLINE"] = "1"

        _embedding_instance = HuggingFaceEmbeddings(
            model_name=settings.embed_model,
            model_kwargs={
                "local_files_only": True
            }
        )

    return _embedding_instance