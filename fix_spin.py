import os
import re

filepath = r"c:\Users\Hieu\Downloads\WEB b2\templates\lucky_spin.html"
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace corrupted strings
content = content.replace("ThĂ´ng tin cĂ¡ nhĂ¢n", "Vòng Quay May Mắn")
content = content.replace("âœ¨ ToolShop", "✨ ToolShop")
content = content.replace("TĂ¬m kiáº¿m sáº£n ph...", "Tìm kiếm sản phẩm...")
content = content.replace("đŸ‘¤  â–¼", "👤  ▼")
content = content.replace("đŸ”‘ Ä Äƒng nháº­p", "🔑 Đăng nhập")
content = content.replace("VĂ²ng Quay May Máº¯n", "Vòng Quay May Mắn")
content = content.replace("Thử vận may của bạn để trúng ngay Xe Máy hoặc vô vàn quà tặng hấp dẫn!", "Thử vận may của bạn để trúng ngay Xe Máy hoặc vô vàn quà tặng hấp dẫn!")
content = content.replace("LÆ°á»£t quay cá»§a báº¡n: ", "Lượt quay của bạn: ")
content = content.replace("QUAY NGAY", "QUAY NGAY")
content = content.replace("Ä Ă£ Ä‘Äƒng xuáº¥t", "Đã đăng xuất")
content = content.replace("Lá»—i káº¿t ná»‘i", "Lỗi kết nối")
content = content.replace("Háº¿t lÆ°á»£t quay!", "Hết lượt quay!")
content = content.replace("Ä ang quay...", "Đang quay...")
content = content.replace("Lá»—i táº£i giáº£i thÆ°á»Ÿng", "Lỗi tải giải thưởng")
content = content.replace("Vui lĂ²ng Ä‘Äƒng nháº­p", "Vui lòng đăng nhập")
content = content.replace("Ä Äƒng nháº­p Ä‘á»ƒ tham gia vĂ²ng quay may máº¯n", "Đăng nhập để tham gia vòng quay may mắn")
content = content.replace("Ä Äƒng nháº­p ngay", "Đăng nhập ngay")
content = content.replace("Quay lại trang chủ", "Quay lại trang chủ")
content = content.replace("CĂ¡c Ä‘Æ°á» ng link", "Các đường link")
content = content.replace("Trang chá»§", "Trang chủ")
content = content.replace("Sáº£n pháº©m", "Sản phẩm")
content = content.replace("Vá» chá»©ng tĂ´i", "Về chúng tôi")
content = content.replace("HĂ— trá»£ khĂ¡ch hĂ ng", "Hỗ trợ khách hàng")
content = content.replace("ChĂ­nh sĂ¡ch báº£o mĂ¢t", "Chính sách bảo mật")
content = content.replace("Ä iá» u khoáº£n sá» dĂºng", "Điều khoản sử dụng")
content = content.replace("LiĂŞn há»‡", "Liên hệ")
content = content.replace("Chat trá»±c tuyáº¿n", "Chat trực tuyến")
content = content.replace("Ä á»‹a chá»‰", "Địa chỉ")
content = content.replace("Ä Æ°á» ng Nguyá»…n Huá»‡", "Đường Nguyễn Huệ")
content = content.replace("TP. Há»“ ChĂ­ Minh", "TP. Hồ Chí Minh")
content = content.replace("Thiáº¿t káº¿ bá»Ÿi", "Thiết kế bởi")
content = content.replace("MĂ£ 10%", "Mã 10%")
content = content.replace("May máº¯n", "May mắn")
content = content.replace("ThĂŞm lÆ°á»£t", "Thêm lượt")
content = content.replace("Sáº£n pháº©m", "Sản phẩm")

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("lucky_spin.html encoded strings fixed.")
