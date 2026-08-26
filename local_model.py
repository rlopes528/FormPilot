import os
from agno.models.ollama import Ollama


def get_local_model():
    return Ollama(
        id=os.getenv('OLLAMA_MODEL', 'qwen2.5:14b'),
        host=os.getenv('OLLAMA_HOST', 'http://localhost:11434'),
    )
