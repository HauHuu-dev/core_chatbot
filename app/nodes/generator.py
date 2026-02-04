def generator_node(state, llm):
    if not state.final_context:
        return {"final_answer": "Không tìm thấy dữ liệu"}

    context = "\n".join(
        f"[{d.metadata.get('source_type')}] {d.page_content}"
        for d in state.final_context
    )

    prompt = f"""
DỮ LIỆU:
{context}

CÂU HỎI:
{state.question}
"""
    return {"final_answer": llm.generate(prompt)}
