from app.utils.parsers import parse_queries

def query_generator_node(state, llm):
    prompt = f"""
    Bạn là hệ thống phân loại truy vấn cho công cụ tìm kiếm.

    Nhiệm vụ:
    Phân tách câu hỏi người dùng thành các truy vấn tìm kiếm NGẮN GỌN cho từng kho dữ liệu.

    [KHO DỮ LIỆU]
    - POLICY: luật, pháp lý, thuế, chính sách (từ khóa: luật, nghị định, quy định, thuế).
    - MARKET: dữ liệu thị trường, doanh thu, chi phí, xu hướng, thống kê.
    - THEORY: khái niệm, mô hình, lý thuyết quản lý, kinh doanh.

    [QUY TẮC]
    - Chỉ viết truy vấn tìm kiếm (keyword / short question).
    - KHÔNG giải thích.
    - Nếu không liên quan, BẮT BUỘC trả về đúng chuỗi: NONE (viết hoa).
    - KHÔNG dùng None, null, hoặc giải thích.
    - TUÂN THỦ ĐÚNG format.

    [FORMAT OUTPUT]
    POLICY: <query hoặc NONE>
    MARKET: <query hoặc NONE>
    THEORY: <query hoặc NONE>

    [CÂU HỎI GỐC]
    {state.question}
    """
    raw = llm.generate(prompt)
    p, m, t = parse_queries(raw)

    return {
        "policy_query": p,
        "market_query": m,
        "theory_query": t,
    }
