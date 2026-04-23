# -*- coding: utf-8 -*-
"""
Safe Scraper for batdongsan.vn
Cào dữ liệu ~10.000 bài đăng theo batches
- Giảm thiểu rủi ro bị chặn IP bằng cách:
    + Sử dụng nhiều User-Agent khác nhau      
    + Thêm thời gian nghỉ ngẫu nhiên giữa các yêu cầu
    + Lưu dữ liệu theo từng batch nhỏ để dễ quản lý
- Lưu dữ liệu vào file CSV theo từng batch 50 trang
- Xử lý lỗi mạng và retry khi cần thiết 
- Yêu cầu thư viện: requests, beautifulsoup4
- Ngày cào : 18/11/2025
"""

import requests
from bs4 import BeautifulSoup
import time
import random
import csv

# ---------------------
# 1️⃣ Cấu hình cơ bản
# ---------------------
USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Version/15.0 Safari/605.1.15',
    'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:89.0) Gecko/20100101 Firefox/89.0',
]

HEADERS = {
    'User-Agent': random.choice(USER_AGENTS)
}

BASE_URL = "https://batdongsan.vn/ban-nha-ho-chi-minh"
NUM_PAGES = 417
OUTPUT_DIR = "bds_batches"

# ---------------------
# 2️⃣ Hàm lấy link tin đăng
# ---------------------
def get_listing_links(page_num, retries=3):
    url = f"{BASE_URL}/p{page_num}"
    for attempt in range(retries):
        try:
            res = requests.get(url, headers=HEADERS, timeout=(5, 30))
            res.raise_for_status()
            soup = BeautifulSoup(res.text, "html.parser")
            links = soup.select("a.card-cm")
            urls = [a["href"] for a in links if a.has_attr("href")]
            return urls
        except Exception as e:
            print(f"🚨 Lỗi trang {page_num}, thử lại {attempt+1}: {e}")
            time.sleep(5)
    return []

# ---------------------
# 3️⃣ Hàm cào thông tin chi tiết
# ---------------------
def scrape_listing_detail(url, retries=3):
    data = {"link": url}
    for attempt in range(retries):
        try:
            res = requests.get(url, headers=HEADERS, timeout=(5, 30))
            res.raise_for_status()
            soup = BeautifulSoup(res.text, "html.parser")

            # Tiêu đề
            title = soup.select_one(".content")
            data["title"] = title.text.strip() if title else None

            # Giá và diện tích
            labels = soup.select(".row-cols-sm-2 .line-label")
            values = soup.select(".row-cols-sm-2 .line-text")
            for label, value in zip(labels, values):
                key = label.text.strip().replace(":", "")
                val = value.text.strip()
                data[key] = val

            # Vị trí
            breadcrumb = soup.select(".re__breadcrumb a.re__link-se")
            if len(breadcrumb) >= 2:
                data["city"] = breadcrumb[-2].text.strip()
                data["district"] = breadcrumb[-1].text.strip()

            # Ngày đăng
            date_elem = soup.select_one(".col-md-12 .flex-grow-1 .col .value")
            data["date"] = date_elem.text.strip() if date_elem else None

            # Mô tả
            desc_elem = soup.find(id="more1")
            data["description"] = desc_elem.get_text(strip=True) if desc_elem else None

            return data

        except Exception as e:
            print(f"🔁 Lỗi cào {url}, thử lại {attempt+1}: {e}")
            time.sleep(5)

    return data  # trả về data nếu đến lần cuối vẫn lỗi

# ---------------------
# 4️⃣ Lưu file CSV theo batch
# ---------------------
def save_to_csv(data, batch_idx):
    if not data:
        return
    
    # Gộp các key để tránh lỗi fieldnames
    all_keys = set()
    for d in data:
        all_keys.update(d.keys())
    fieldnames = list(all_keys)
    
    with open(f"{OUTPUT_DIR}/batch_{batch_idx}.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in data:
            writer.writerow(row)
    
    print(f"💾 Đã lưu batch {batch_idx}: {len(data)} bài đăng.")

# ---------------------
# 5️⃣ Chạy chính
# ---------------------
if __name__ == "__main__":
    import os
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    all_data = []
    batch_idx = 1

    for page in range(1, NUM_PAGES + 1):
        print(f"\n➡️ Đang lấy link trang {page} ...")
        HEADERS["User-Agent"] = random.choice(USER_AGENTS)  # đổi UA theo mỗi batch nhỏ
        links = get_listing_links(page)
        print(f"   🔗 {len(links)} link được tìm thấy.")

        if not links:
            print("   ⛔ Không tìm thấy link. Nghỉ 30s rồi tiếp tục.")
            time.sleep(30)
            continue

        for link in links:
            info = scrape_listing_detail(link)
            all_data.append(info)
            print(f"   📦 {info.get('title', 'Không tiêu đề')}")
            time.sleep(random.uniform(2, 4))

        # Lưu theo từng batch 50 trang
        if page % 50 == 0 or page == NUM_PAGES:
            save_to_csv(all_data, batch_idx)
            all_data = []  # reset
            batch_idx += 1
            print("⏳ Nghỉ 15 giây trước batch tiếp theo...")
            time.sleep(15)

    print("\n🎉 Hoàn thành cào dữ liệu!")
