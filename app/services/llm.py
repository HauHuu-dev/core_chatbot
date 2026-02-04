class LLMService:
    def __init__(self, chat_model):
        self.chat_model = chat_model

    def generate(self, prompt: str) -> str:
        res = self.chat_model.invoke(prompt)
        return res.content
