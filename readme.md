## **Trường**: Đại học Sài Gòn – Khoa Công nghệ Thông tin
# 📊 Phân tích thị trường bất động sản tại TP. Hồ Chí Minh năm 2024-2025

## **Giảng viên hướng dẫn**: *ThS. Đỗ Như Tài*
## 👨‍👩‍👧‍👦 Nhóm thực hiện

| Thành viên             | MSSV       | Vai trò                                         |
| ---------------------- | ---------- | ----------------------------------------------- |
| Hồ Thị Thanh Thảo      | 3122410389 | Thu thập & tiền xử lý dữ liệu, tổng hợp báo cáo |
| Nguyễn Thị Hồng Thắm   | 3122410392 | Trực quan hóa dữ liệu (Power BI)                |
| Phan Văn Thảo          | 3122410391 | Mô hình ML & phân cụm                           |
| Nguyễn Hoàng Thiên Bảo | 3122410019 | Phân tích EDA                                   |
## 📌 Giới thiệu

Đây là đồ án môn **Phân tích Dữ liệu**, tập trung nghiên cứu thị trường **bất động sản nhà ở tại Thành phố Hồ Chí Minh** trong giai đoạn **2024 – 2025** dựa trên dữ liệu thực tế được thu thập từ sàn giao dịch trực tuyến **batdongsan.vn**.

Mục tiêu của đề tài là áp dụng các kỹ thuật **Data Science & Machine Learning** để:

* Phân tích đặc điểm thị trường bất động sản theo không gian và thời gian
* Khám phá các yếu tố ảnh hưởng đến giá nhà
* Phân khúc thị trường bằng thuật toán **K-Means**
* Xây dựng và đánh giá các **mô hình dự đoán giá nhà**

---

## 🎯 Mục tiêu nghiên cứu

* Thu thập và xử lý ~10.000 tin đăng bán nhà tại TP.HCM
* Phân tích phân bố giá, diện tích, số phòng, pháp lý theo quận/huyện
* Phân tích xu hướng giá và nguồn cung giai đoạn 2024–2025
* Phân cụm bất động sản thành các phân khúc thị trường
* So sánh hiệu quả các mô hình dự đoán giá:

  * Linear Regression
  * Decision Tree
  * Random Forest

---

## ❓ Câu hỏi nghiên cứu chính

* Giá bất động sản phân bố như thế nào tại TP.HCM?
* Khu vực nào có giá và giá/m² cao nhất, thấp nhất?
* Diện tích, số phòng, pháp lý ảnh hưởng đến giá ra sao?
* Thị trường biến động như thế nào theo thời gian?
* Có thể chia thị trường thành bao nhiêu phân khúc?
* Mô hình nào dự đoán giá hiệu quả nhất?

---

## 🗂️ Nguồn dữ liệu

* **Nguồn**: [https://batdongsan.vn](https://batdongsan.vn)
* **Phạm vi không gian**: 24 quận/huyện TP.HCM
* **Phạm vi thời gian**: 2024 – 2025
* **Quy mô dữ liệu**: ~9.960 tin đăng

### Thuộc tính chính

| Thuộc tính   | Mô tả              |
| ------------ | ------------------ |
| price        | Giá bán (VNĐ)      |
| area         | Diện tích (m²)     |
| bedrooms     | Số phòng ngủ       |
| bathrooms    | Số phòng tắm       |
| district     | Quận/Huyện         |
| legal_status | Tình trạng pháp lý |
| date         | Ngày đăng          |
| title        | Tiêu đề            |
| description  | Mô tả              |
| link         | Link bài đăng      |

---

## ⚙️ Công nghệ & Công cụ sử dụng

* **Ngôn ngữ**: Python
* **Thu thập dữ liệu**: `requests`, `BeautifulSoup`
* **Xử lý dữ liệu**: `pandas`, `numpy`
* **Trực quan hóa**: `matplotlib`, `seaborn`
* **Machine Learning**: `scikit-learn`
* **Dashboard**: Power BI, Streamlit

---

## 🔍 Phương pháp thực hiện

### 1️⃣ Web Scraping

* Thu thập dữ liệu tự động từ batdongsan.vn
* Luân phiên User-Agent, delay ngẫu nhiên, lưu theo batch

### 2️⃣ Tiền xử lý dữ liệu

* Xử lý missing values
* Chuẩn hóa giá, diện tích, ngày tháng
* Loại bỏ outliers và dữ liệu không hợp lệ
* Log-transform biến giá

### 3️⃣ Phân tích khám phá dữ liệu (EDA)

* Phân bố giá, diện tích
* So sánh giá theo quận/huyện
* Phân tích tương quan đa biến
* Phân tích xu hướng theo thời gian

### 4️⃣ Phân cụm dữ liệu

* Thuật toán **K-Means**
* Xác định số cụm tối ưu bằng Elbow Method
* Phân tích đặc điểm từng cụm

### 5️⃣ Mô hình dự đoán giá

* Linear Regression
* Decision Tree
* Random Forest
* Đánh giá bằng MAE, RMSE, R²
* Phân tích Feature Importance

---

## 📈 Kết quả nổi bật

* Thị trường có **phân bố giá lệch phải mạnh**
* Giá/m² phân hóa rõ rệt giữa:

  * Lõi trung tâm
  * Vành đai phát triển
  * Khu vực vùng ven
* **Random Forest** cho kết quả dự đoán tốt nhất
* Vị trí (quận/huyện) và diện tích là yếu tố ảnh hưởng mạnh nhất đến giá
* Có thể phân chia thị trường thành các **phân khúc rõ rệt**

## 🚀 Hướng phát triển

* Mở rộng dữ liệu sang các năm tiếp theo
* Bổ sung dữ liệu quy hoạch & hạ tầng
* Xây dựng web app dự đoán giá nhà trực tuyến
* Áp dụng các mô hình nâng cao (XGBoost, LightGBM)


