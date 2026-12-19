
#QUẢN LÝ ĐIỂM SINH VIÊN BẰNG STREAMLIT

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

#1. CẤU HÌNH TRANG WEB

st.set_page_config(
page_title="Quản lý điểm sinh viên",
page_icon="📚",
layout="wide"
)

#2. TIÊU ĐỀ ỨNG DỤNG

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý, thống kê và xếp loại điểm sinh viên.")

#3. TẠO DỮ LIỆU SINH VIÊN

data = {
'Ho_va_ten': [
'Nguyen Van An',
'Tran Thi Binh',
'Le Minh Chi',
'Pham Quoc Dung',
'Hoang Thu Ha',
'Vo Ngoc Lan',
'Dang Hoang Minh',
'Nguyen Thanh Nam',
'Tran Minh Phuc',
'Ly Bao Trang'
],
'Chuyen_can': [9, 8, 10, 7, 9, 8, 9, 7, 8, 10],
'Giua_ky': [8, 7.5, 8, 8, 9, 6.5, 8.5, 7, 9, 9],
'Cuoi_ky': [8.5, 9, 7, 8, 9.5, 7, 8, 8, 8.5, 9]
}

df = pd.DataFrame(data)

#4. TÍNH ĐIỂM TỔNG KẾT

df['Tong_ket'] = (
df['Chuyen_can'] * 0.2 +
df['Giua_ky'] * 0.3 +
df['Cuoi_ky'] * 0.5
)
# 5. XẾP LOẠI SINH VIÊN

def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7:
        return 'Khá'
    elif diem >= 5:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xep_loai'] = df['Tong_ket'].apply(xep_loai)

#6. THỐNG KÊ ĐIỂM

diem_trung_binh = df['Tong_ket'].mean()
sinh_vien_cao_nhat = df.loc[df['Tong_ket'].idxmax()]
sinh_vien_thap_nhat = df.loc[df['Tong_ket'].idxmin()]
so_sinh_vien_dat = (df['Tong_ket'] >= 5).sum()

#7. HIỂN THỊ BẢNG ĐIỂM

st.header("1. Bảng điểm sinh viên")

st.dataframe(
df.rename(columns={
'Ho_va_ten': 'Họ và tên',
'Chuyen_can': 'Chuyên cần',
'Giua_ky': 'Giữa kỳ',
'Cuoi_ky': 'Cuối kỳ',
'Tong_ket': 'Tổng kết',
'Xep_loai': 'Xếp loại'
}),
use_container_width=True
)

#8. HIỂN THỊ THỐNG KÊ

st.header("2. Thống kê kết quả học tập")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", f"{diem_trung_binh:.2f}")
col2.metric("Điểm cao nhất", f"{sinh_vien_cao_nhat['Tong_ket']:.2f}")
col3.metric("Điểm thấp nhất", f"{sinh_vien_thap_nhat['Tong_ket']:.2f}")
col4.metric("Số sinh viên đạt", f"{so_sinh_vien_dat}/10")

st.write("Sinh viên có điểm cao nhất:", sinh_vien_cao_nhat['Ho_va_ten'])
st.write("Sinh viên có điểm thấp nhất:", sinh_vien_thap_nhat['Ho_va_ten'])

#9. CHỌN SINH VIÊN XEM ĐIỂM CHI TIẾT

st.header("3. Tra cứu điểm sinh viên")

ten_chon = st.selectbox(
"Chọn sinh viên:",
df['Ho_va_ten']
)

sinh_vien = df[df['Ho_va_ten'] == ten_chon].iloc[0]

st.write("Họ và tên:", sinh_vien['Ho_va_ten'])

col1, col2, col3 = st.columns(3)
col1.metric("Chuyên cần", sinh_vien['Chuyen_can'])
col2.metric("Giữa kỳ", sinh_vien['Giua_ky'])
col3.metric("Cuối kỳ", sinh_vien['Cuoi_ky'])

col4, col5 = st.columns(2)
col4.metric("Tổng kết", f"{sinh_vien['Tong_ket']:.2f}")
col5.metric("Xếp loại", sinh_vien['Xep_loai'])

#10. BIỂU ĐỒ ĐIỂM TỔNG KẾT

st.header("4. Biểu đồ điểm tổng kết của 10 sinh viên")

fig, ax = plt.subplots(figsize=(12, 6))

ax.bar(df['Ho_va_ten'], df['Tong_ket'], color='skyblue')
ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ và tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.tick_params(axis='x', rotation=45)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

#11. THÔNG TIN NGƯỜI THỰC HIỆN

st.divider()
st.caption("Người thực hiện: [Võ Thị Thu Ý]")
st.caption("Mã số sinh viên: [051308012041]")
