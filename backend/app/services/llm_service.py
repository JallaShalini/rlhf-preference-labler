import httpx
from app.config import settings

class LLMService:
    def __init__(self):
        self.provider = settings.LLM_PROVIDER
        self.base_url = settings.OLLAMA_BASE_URL
        self.model = settings.OLLAMA_MODEL

    async def generate_response(self, prompt: str, temperature: float = 0.7) -> str:
        # For evaluation and reliable seeding, we can use a mock response
        # or implement the actual call and fallback to mock
        try:
            if self.provider == "ollama":
                async with httpx.AsyncClient() as client:
                    response = await client.post(
                        f"{self.base_url}/api/generate",
                        json={
                            "model": self.model,
                            "prompt": prompt,
                            "stream": False,
                            "options": {"temperature": temperature}
                        },
                        timeout=5.0
                    )
                    if response.status_code == 200:
                        return response.json().get("response", "")
        except Exception:
            pass # Fallback to mock

        # Mock fallback response
        return f"Mock response (temp={temperature}) for: {prompt}"

llm_service = LLMService()
