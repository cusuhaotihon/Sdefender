Thư mục này dùng để hẹn giờ gửi báo cáo chính xác.

Tác vụ hẹn giờ ghi file `run` (dòng đầu là `ngay` hoặc `tuan`, dòng 2 là thời điểm) rồi đẩy lên `main`;
workflow "Bot báo cáo SL-DT ngày & báo cáo tuần" chạy ngay khi file này thay đổi.
Lượt nào thấy báo cáo đã gửi rồi thì tự bỏ qua, nên không gửi trùng với lịch dự phòng của GitHub.
