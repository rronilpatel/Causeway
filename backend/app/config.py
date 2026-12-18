from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Causeway application settings loaded from environment variables."""

    # Database
    DATABASE_URL: str = "postgresql://causeway:causeway_dev@localhost:5432/causeway"

    # ChromaDB
    CHROMADB_HOST: str = "localhost"
    CHROMADB_PORT_INTERNAL: int = 8000
    CHROMADB_COLLECTION: str = "causeway_docs"

    # Ollama
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "gemma4:e2b"
    OLLAMA_EMBEDDING_MODEL: str = "nomic-embed-text"
    OLLAMA_TIMEOUT: float = 600.0

    # App
    APP_NAME: str = "Causeway"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = False

    # HTTP Basic Auth
    API_BASIC_AUTH_ENABLED: bool = True
    API_BASIC_AUTH_USERNAME: str = "causeway"
    API_BASIC_AUTH_PASSWORD: str = "causeway_secret"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8", "extra": "ignore"}

    @property
    def chromadb_url(self) -> str:
        return f"http://{self.CHROMADB_HOST}:{self.CHROMADB_PORT_INTERNAL}"


_settings: Settings | None = None


def get_settings() -> Settings:
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings
