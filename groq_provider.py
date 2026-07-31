from llm_provider import generate_response, invoke_llm


class GroqProvider:
    def generate(self, prompt: str, system_prompt: str | None = None) -> str:
        return generate_response(prompt=prompt, system_prompt=system_prompt)
