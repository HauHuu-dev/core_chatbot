# utils/prompts.py
def load_prompt(name: str) -> str:
    with open(f"prompts/{name}.txt", encoding="utf-8") as f:
        return f.read()
