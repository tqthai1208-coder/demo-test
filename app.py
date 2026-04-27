import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.title("🧪 Trợ Lý Phân Tích Hóa Chất (cực tốt :D)")
st.write("Kéo và thả ảnh lọ hóa chất vào đây để mình đoán nhé!")

# 1. Tạo ô kéo thả ảnh
uploaded_file = st.file_uploader("Chọn một tấm ảnh...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Hiển thị ảnh đã chọn
    image = Image.open(uploaded_file)
    st.image(image, caption='Ảnh bạn đã tải lên', use_container_width=True)
    
    # Chuyển ảnh sang dạng OpenCV để xử lý
    img_array = np.array(image)
    img_cv = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
    
    # 2. Xử lý lấy màu (giống file ha của bạn)
    height, width, _ = img_cv.shape
    b, g, r = img_cv[height//2, width//2]
    
    # 3. Hiển thị kết quả ra màn hình web
    st.subheader("--- Kết quả phân tích ---")
    st.write(f"Mã màu tại tâm ảnh: **Red: {r}, Green: {g}, Blue: {b}**")
    
    if b > 150 and r < 100:
        st.success("Dự đoán: **Dung dịch Đồng(II) Sulfate (CuSO4)**")
    elif r > 120 and b > 120:
        st.success("Dự đoán: **Dung dịch Thuốc tím (KMnO4)**")
    elif r > 180 and g > 150:
        st.warning("Dự đoán: **Dung dịch Kali Dicromat (K2Cr2O7)**")
    else:
        st.info("Chưa xác định được chất cụ thể dựa trên màu này.")
# --- Phần chữ ký xác nhận ---
st.markdown("---") # Dấu gạch ngang phân cách
st.markdown(
    """
    <div style="text-align: center; color: #888888; font-size: 0.9em;">
        Dự án được thực hiện bởi <b>Diaz_Tony(Thái)</b> & <b>AI Assistant</b> ✨ <br>
        <i>Xác nhận: App phân tích hóa chất phiên bản 1.0(demo)</i>
    </div>
    """, 
    unsafe_allow_html=True
)

# Thêm một biểu tượng nhỏ ở góc màn hình (Sidebar)
st.sidebar.title("Thông tin dự án")
st.sidebar.info("Đây là sản phẩm hỗ trợ phân tích hóa chất do tui + kiến thức gu gồ tạo ra")
st.sidebar.write("✅ Người thực hiện: T.Q.Thái")
st.sidebar.write("✅ Trợ lý: Gemini AI")
st.sidebar.write("✅ Người lên ý tưởng sản phẩm: Đức Hòa")
st.sidebar.write("✅ ngày phát hành demo: 25/4/2026")
