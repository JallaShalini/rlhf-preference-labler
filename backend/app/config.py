from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "RLHF Preference Labeler"
    DATABASE_URL: str
    LLM_PROVIDER: str = "ollama"
    OPENAI_API_KEY: str | None = None
    OLLAMA_BASE_URL: str = "http://host.docker.internal:11434"
    OLLAMA_MODEL: str = "llama3"
    
    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
