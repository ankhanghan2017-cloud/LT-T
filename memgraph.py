import os
import pandas as pd

os.makedirs("data", exist_ok=True)

# 1. Danh sách 22 sân bay dân dụng tại Việt Nam (Mã IATA, Tên, Tỉnh/TP, Miền, Loại, Tọa độ)
airports_data = [
    # Miền Bắc (6 sân bay)
    ("HAN", "Sân bay Quốc tế Nội Bài", "Hà Nội", "Bắc", "International", 21.2212, 105.8072),
    ("HPH", "Sân bay Quốc tế Cát Bi", "Hải Phòng", "Bắc", "International", 20.8194, 106.7248),
    ("VDO", "Sân bay Quốc tế Vân Đồn", "Quảng Ninh", "Bắc", "International", 21.1178, 107.4142),
    ("DIN", "Sân bay Điện Biên Phủ", "Điện Biên", "Bắc", "Domestic", 21.3975, 103.0078),
    ("THD", "Sân bay Thọ Xuân", "Thanh Hóa", "Bắc", "Domestic", 19.9017, 105.4678),
    ("VII", "Sân bay Quốc tế Vinh", "Nghệ An", "Bắc", "International", 18.7376, 105.6708),

    # Miền Trung & Tây Nguyên (8 sân bay)
    ("VDH", "Sân bay Đồng Hới", "Quảng Bình", "Trung", "Domestic", 17.5150, 106.5906),
    ("HUI", "Sân bay Quốc tế Phú Bài", "Huế", "Trung", "International", 16.4015, 107.7026),
    ("DAD", "Sân bay Quốc tế Đà Nẵng", "Đà Nẵng", "Trung", "International", 16.0439, 108.1994),
    ("VCL", "Sân bay Chu Lai", "Quảng Nam", "Trung", "Domestic", 15.4061, 108.7056),
    ("UIH", "Sân bay Phù Cát", "Bình Định", "Trung", "Domestic", 13.9550, 109.0422),
    ("TBB", "Sân bay Tuy Hòa", "Phú Yên", "Trung", "Domestic", 13.0496, 109.3337),
    ("CXR", "Sân bay Quốc tế Cam Ranh", "Khánh Hòa", "Trung", "International", 11.9982, 109.2194),
    ("PXU", "Sân bay Pleiku", "Gia Lai", "Tây Nguyên", "Domestic", 14.0045, 108.0172),
    ("BMV", "Sân bay Buôn Ma Thuột", "Đắk Lắk", "Tây Nguyên", "Domestic", 12.6683, 108.1203),
    ("DLI", "Sân bay Quốc tế Liên Khương", "Lâm Đồng", "Tây Nguyên", "International", 11.7500, 108.3667),

    # Miền Nam (6 sân bay)
    ("SGN", "Sân bay Quốc tế Tân Sơn Nhất", "TP. Hồ Chí Minh", "Nam", "International", 10.8188, 106.6519),
    ("VCA", "Sân bay Quốc tế Cần Thơ", "Cần Thơ", "Nam", "International", 10.0851, 105.7119),
    ("PQC", "Sân bay Quốc tế Phú Quốc", "Kiên Giang", "Nam", "International", 10.1698, 103.9931),
    ("VKG", "Sân bay Rạch Giá", "Kiên Giang", "Nam", "Domestic", 9.9597, 105.1339),
    ("CAH", "Sân bay Cà Mau", "Cà Mau", "Nam", "Domestic", 9.1758, 105.1794),
    ("VCS", "Sân bay Côn Đảo", "Bà Rịa - Vũng Tàu", "Nam", "Domestic", 8.7318, 106.6289),
]

df_airports = pd.DataFrame(
    airports_data,
    columns=["code", "name", "city", "region", "type", "lat", "lng"]
)
df_airports.to_csv("data/airports.csv", index=False, encoding="utf-8-sig")

# 2. Danh sách các tuyến bay thương mại một chiều (sẽ tự động nhân đôi thành khứ hồi có biến động giá nhẹ)
# Định dạng: (Điểm đi, Điểm đến, Khoảng cách km, Thời gian phút, Giá vé cơ bản VNĐ, Tần suất chuyến/tuần)
base_routes = [
    # Trục vàng & các đường bay từ Hà Nội (HAN)
    ("HAN", "SGN", 1160, 130, 1850000, 210),
    ("HAN", "DAD", 630, 80, 1150000, 140),
    ("HAN", "CXR", 1050, 115, 1650000, 70),
    ("HAN", "PQC", 1240, 135, 1950000, 63),
    ("HAN", "DLI", 1080, 115, 1600000, 49),
    ("HAN", "HUI", 540, 75, 1050000, 42),
    ("HAN", "UIH", 880, 95, 1350000, 35),
    ("HAN", "VCL", 690, 85, 1100000, 28),
    ("HAN", "PXU", 870, 95, 1400000, 21),
    ("HAN", "BMV", 980, 105, 1500000, 28),
    ("HAN", "VCA", 1230, 135, 1800000, 35),
    ("HAN", "VDH", 400, 60, 950000, 14),
    ("HAN", "TBB", 950, 105, 1450000, 14),
    ("HAN", "DIN", 300, 55, 1100000, 14),
    ("HAN", "VII", 260, 50, 850000, 14),

    # Các đường bay từ TP. Hồ Chí Minh (SGN)
    ("SGN", "DAD", 610, 80, 1150000, 150),
    ("SGN", "HPH", 1120, 125, 1750000, 56),
    ("SGN", "VII", 940, 110, 1550000, 49),
    ("SGN", "THD", 1040, 120, 1650000, 42),
    ("SGN", "VDO", 1180, 130, 1800000, 14),
    ("SGN", "HUI", 640, 85, 1100000, 56),
    ("SGN", "VCL", 560, 75, 980000, 35),
    ("SGN", "UIH", 440, 65, 920000, 49),
    ("SGN", "TBB", 380, 60, 890000, 21),
    ("SGN", "CXR", 320, 55, 850000, 70),
    ("SGN", "PXU", 390, 60, 900000, 35),
    ("SGN", "BMV", 260, 50, 820000, 42),
    ("SGN", "DLI", 210, 45, 790000, 63),
    ("SGN", "VDH", 770, 95, 1300000, 21),
    ("SGN", "PQC", 300, 55, 950000, 84),
    ("SGN", "VCS", 230, 45, 1450000, 56),
    ("SGN", "CAH", 260, 55, 1200000, 7),
    ("SGN", "VKG", 200, 45, 1100000, 7),

    # Các đường bay từ Đà Nẵng (DAD) & liên vùng
    ("DAD", "HPH", 580, 75, 1100000, 28),
    ("DAD", "CXR", 450, 65, 980000, 21),
    ("DAD", "DLI", 500, 70, 1050000, 14),
    ("DAD", "BMV", 390, 60, 950000, 14),
    ("DAD", "VCA", 720, 90, 1250000, 21),
    ("DAD", "PQC", 860, 105, 1450000, 14),

    # Các chặng ngách kết nối vùng (Hải Phòng, Cần Thơ, Côn Đảo, Phú Quốc)
    ("HPH", "CXR", 1010, 110, 1550000, 14),
    ("HPH", "PQC", 1210, 130, 1850000, 14),
    ("HPH", "VCA", 1190, 130, 1750000, 14),
    ("HPH", "DLI", 1040, 115, 1550000, 7),
    ("VCA", "PQC", 190, 45, 850000, 14),
    ("VCA", "VCS", 210, 45, 1350000, 14),
    ("VII", "DLI", 840, 95, 1400000, 7),
    ("VII", "BMV", 740, 85, 1300000, 7),
]

# Tạo dữ liệu có hướng (2 chiều khứ hồi)
directed_routes = []
for src, dst, dist, dur, price, freq in base_routes:
    # Chiều đi
    directed_routes.append((src, dst, dist, dur, price, freq))
    # Chiều về (giá vé chiều về chênh lệch nhẹ 20.000đ để mô phỏng thực tế đồ thị có hướng)
    directed_routes.append((dst, src, dist, dur, price + 20000, freq))

df_routes = pd.DataFrame(
    directed_routes,
    columns=["source", "target", "distance_km", "duration_min", "price_vnd", "weekly_flights"]
)
df_routes.to_csv("data/routes.csv", index=False, encoding="utf-8-sig")

print(f"Đã tạo thành công {len(df_airports)} sân bay và {len(df_routes)} tuyến bay có hướng.")