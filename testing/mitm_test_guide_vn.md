# Hướng dẫn kiểm thử MITM SSL Stripping

Tài liệu này hướng dẫn chi tiết cách mô phỏng một cuộc tấn công Man-in-the-Middle (MITM) SSL stripping đối với server cục bộ (local server) của chúng ta. Đồng thời, qua đó xác minh rằng các biện pháp bảo mật của server (như HSTS - HTTP Strict Transport Security) đã ngăn chặn cuộc tấn công này một cách hiệu quả.

## Yêu cầu chuẩn bị (Prerequisites)
- Cài đặt `mitmproxy` (ví dụ: chạy lệnh `brew install mitmproxy` trên macOS hoặc `apt-get install mitmproxy` trên Linux).
- Đảm bảo rằng hệ thống Docker Compose của bạn đang chạy (chạy lệnh `docker-compose up -d`).

## Bước 1: Khởi chạy `mitmproxy`

Để thực hiện kiểm thử một cách đơn giản mà không cần định tuyến IP phức tạp, chúng ta sẽ sử dụng `mitmproxy` ở chế độ Reverse Proxy (proxy ngược) trỏ đến web server cục bộ của chúng ta:

```bash
# Lắng nghe trên cổng 8080 và chuyển tiếp (proxy) lưu lượng truy cập tới ứng dụng ở cổng 80
mitmproxy --mode reverse:http://localhost:80 -p 8080
```

*Lưu ý:* Khi muốn mô phỏng dưới góc độ của kẻ tấn công bằng proxy thông thường, bạn cũng có thể chạy `mitmproxy` ở cổng 8080 và dùng kịch bản (script) để thực hiện SSL stripping (ví dụ thay đổi các liên kết `https://` thành `http://` trong các phản hồi). 

## Bước 2: Cấu hình trình duyệt sử dụng Proxy

1. Khởi động `mitmproxy` trên cổng `8080` (như lệnh ở Bước 1).
2. Cấu hình trình duyệt web của bạn (ví dụ: Chrome, Firefox) để sử dụng proxy HTTP/HTTPS là `127.0.0.1` với cổng `8080`.
3. Mở trình duyệt và truy cập vào địa chỉ: `http://localhost`.

## Bước 3: Diễn biến cuộc tấn công và Cơ chế phòng thủ của Server

Thông thường, trong một cuộc tấn công SSL stripping thành công, kẻ tấn công sẽ chặn quá trình chuyển hướng sang HTTPS và giữ nạn nhân lại trên kết nối HTTP không an toàn.

**Tuy nhiên, với hệ thống của chúng ta, điều gì sẽ xảy ra?**
1. Người dùng điều hướng tới `http://localhost`.
2. Proxy (`mitmproxy`) chuyển tiếp yêu cầu này tới máy chủ Nginx của chúng ta.
3. Nginx phản hồi với mã trạng thái `301 Moved Permanently`, yêu cầu chuyển hướng tới `https://localhost`.
4. Proxy gửi phản hồi chuyển hướng này lại cho trình duyệt của người dùng.
5. Trình duyệt của người dùng cố gắng kết nối tới `https://localhost`.
6. Nginx phục vụ kết nối HTTPS này và gửi kèm một header bảo mật quan trọng: `Strict-Transport-Security` (HSTS).
7. Trình duyệt thiết lập kết nối an toàn và **ghi nhớ (cache)** chính sách HSTS này cho tên miền `localhost`.

## Bước 4: Xác minh việc thực thi HSTS (Khả năng chống chịu)

Một khi trình duyệt đã nhận được header HSTS, nó sẽ **từ chối** kết nối qua giao thức HTTP không an toàn đối với tên miền đó trong tương lai. Để kiểm chứng điều này:

1. Trong trình duyệt Chrome, hãy truy cập vào địa chỉ nội bộ: `chrome://net-internals/#hsts`.
2. Kéo xuống phần **"Query HSTS/PKP domain"**, nhập `localhost` vào ô trống và nhấn nút **Query**. Bạn sẽ thấy trạng thái cho thấy trình duyệt đã ghi nhớ chính sách HSTS cho `localhost`.
3. Thử quay lại và truy cập `http://localhost` một lần nữa.
4. Nếu một kẻ tấn công MITM cố gắng chặn yêu cầu mới này, họ sẽ **thất bại hoàn toàn**. Nguyên nhân là do trình duyệt đã tự động nâng cấp yêu cầu nội bộ từ `http://localhost` lên `https://localhost` trước cả khi gói tin rời khỏi máy tính. Kẻ tấn công thậm chí không bao giờ nhìn thấy yêu cầu HTTP!
5. Nếu kẻ tấn công cố gắng đưa ra một chứng chỉ SSL giả mạo cho `https://localhost`, trình duyệt sẽ hiển thị một cảnh báo bảo mật nghiêm trọng không thể bỏ qua (đảm bảo rằng kết nối bắt buộc phải được mã hóa và xác thực chính xác do HSTS quy định).

## Kết luận

Server của chúng ta đã chống lại thành công cuộc tấn công SSL stripping bằng cách kết hợp 2 lớp phòng thủ:
1. Ép buộc chuyển hướng tất cả các luồng truy cập HTTP sang HTTPS.
2. Cung cấp header `Strict-Transport-Security` (HSTS) để đảm bảo trình duyệt sẽ chỉ sử dụng HTTPS cho mọi kết nối trong tương lai, vô hiệu hóa hoàn toàn mọi nỗ lực SSL stripping tiếp theo của kẻ tấn công.
