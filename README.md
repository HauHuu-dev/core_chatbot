cài môi trường 
python 3.10

cái các pakage (hiện chưa setup file requir.txt)


chạy 
sever uvicorn app.main:app --reload 

mở terminal khác chạy:
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "Mở công ty cần điều kiện gì?"}'



kết quả example:
(base) hauhuu@hauhuus-MacBook-Pro core_chatbot % curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "Mở công ty cần điều kiện gì?"}'

{**"answer"**:"Để bắt đầu một công ty mới, bạn sẽ cần đáp ứng một số yêu cầu cơ bản sau:\n\n1. Đánh giá thị trường: Xác định nhu cầu và tiềm năng của thị trường mà bạn muốn vào.\n\n2. Tạo kế hoạch kinh doanh: Bao gồm mục tiêu ngắn hạn",
**"policy_query"**:"Điều kiện mở công ty",
**"theory_query"**:"NONE",
**"market_query"**:"NONE",
**"context"**:["ương Đoàn Thanh niên Cộng sản Hồ Chí Minh, Bộ Tài chính căn cứ khả năng cân đối của ngân sách trung ương và các nguồn vốn hợp pháp khác để bố trí kinh phí triển khai thực hiện Chương trình.","sách xã hội nhận ủy thác từ các địa phương, các tổ chức, cá nhân trong và ngoài nước để cho vay hỗ trợ tạo việc làm, duy trì, mở rộng việc làm và nguồn vốn hợp pháp khác. 18. Các bộ, cơ quan ngang bộ, cơ quan trực thuộc Chính phủ Theo chức năng, nhiệm vụ được giao, tạo điều kiện thuận lợi để hỗ trợ các hoạt động khởi nghiệp của thanh niên; phối hợp chặt chẽ với Trung ương Đoàn Thanh niên Cộng sản Hồ Chí Minh và các cơ quan, địa phương có liên quan trong triển khai thực hiện các nhiệm vụ của","tại địa phương, tạo điều kiện để các cấp bộ Đoàn thực hiện kế hoạch, lồng ghép với các đề án, chương trình, kế hoạch khác đang triển khai trên địa bàn. b) Bố trí kinh phí địa phương thực hiện các nhiệm vụ, giải pháp của Chương trình. c) Định kỳ hằng năm gửi báo cáo tình hình, kết quả thực hiện Chương trình về Trung ương Đoàn Thanh niên Cộng sản Hồ Chí Minh; tổ chức sơ kết, tổng kết và gửi báo cáo về Trung ương Đoàn Thanh niên Cộng sản Hồ Chí Minh theo kế hoạch để tổng hợp báo cáo Thủ tướng","khởi nghiệp. - 40% các tỉnh, thành đoàn có các thiết chế hỗ trợ thanh niên khởi nghiệp. - Hỗ trợ thành lập 200 hợp tác xã do thanh niên làm chủ. - Hằng năm hỗ trợ duy trì ít nhất 200 xã triển khai Chương trình mỗi xã một sản phẩm (OCOP) và có sản phẩm của thanh niên đạt chuẩn OCOP. b) Giai đoạn 2 (2026 - 2030): - 100% cán bộ Đoàn Thanh niên Cộng sản Hồ Chí Minh chuyên trách các cấp làm công tác hỗ trợ thanh niên khởi nghiệp được bồi dưỡng kiến thức nền tảng về khởi nghiệp, về công tác hỗ trợ","đoạn 2021 - 2030 mà Nghị quyết Đại hội đại biểu toàn quốc lần thứ XIII của Đảng Cộng sản Việt Nam đã đề ra. 2. Mục tiêu cụ thể a) Giai đoạn 1 (2022 - 2025): - 100% cán bộ Đoàn Thanh niên Cộng sản Hồ Chí Minh chuyên trách các cấp làm công tác hỗ trợ thanh niên khởi nghiệp được bồi dưỡng kiến thức nền tảng về khởi nghiệp, về công tác hỗ trợ thanh niên khởi nghiệp. - 100% tỉnh, thành đoàn hàng năm có hoạt động tuyên truyền, nâng cao nhận thức về khởi nghiệp, chuyển đổi số cho thanh niên."]}%   
