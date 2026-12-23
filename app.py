import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# 1. Dữ liệu & xử lý
data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8.0, 9.0, 7.0, 9.5, 7.5, 6.0, 9.0, 7.0, 8.0, 9.5],
    "Giua_ky": [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    "Cuoi_ky": [7.8, 8.3, 6.3, 9.2, 7.1, 6.0, 8.6, 7.2, 7.4, 9.5],
}
df = pd.DataFrame(data)
df["Tong_ket"] = (0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Bảng điểm
st.subheader("Bảng điểm lớp")
st.dataframe(df, use_container_width=True, hide_index=True)

# Thống kê
diem_tb = df["Tong_ket"].mean()
max_val = df["Tong_ket"].max()
min_val = df["Tong_ket"].min()
sv_max = ", ".join(df[df["Tong_ket"] == max_val]["Ho_ten"].tolist())
sv_min = ", ".join(df[df["Tong_ket"] == min_val]["Ho_ten"].tolist())
so_dat = int((df["Tong_ket"] >= 5.0).sum())

st.subheader("Thống kê")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
c2.metric("Cao nhất", f"{max_val:.2f}", sv_max)
c3.metric("Thấp nhất", f"{min_val:.2f}", sv_min)
c4.metric("Số SV đạt (≥ 5.0)", f"{so_dat}/{len(df)}")

# Chọn sinh viên
st.subheader("Tra cứu sinh viên")
selected_name = st.selectbox("Chọn sinh viên", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == selected_name].iloc[0]

col_a, col_b, col_c, col_d, col_e = st.columns(5)
col_a.metric("Chuyên cần", f"{sv['Chuyen_can']:.1f}")
col_b.metric("Giữa kỳ", f"{sv['Giua_ky']:.1f}")
col_c.metric("Cuối kỳ", f"{sv['Cuoi_ky']:.1f}")
col_d.metric("Tổng kết", f"{sv['Tong_ket']:.2f}")
col_e.metric("Xếp loại", sv["Xep_loai"])

# Biểu đồ
st.subheader("Biểu đồ điểm tổng kết")
df_plot = df.sort_values("Ho_ten", ascending=False)
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df_plot["Ho_ten"], df_plot["Tong_ket"], color="#5B9BFA")
ax.set_xlim(0, 10)
ax.set_xticks([0, 2.5, 5, 7.5, 10])
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_title("Điểm tổng kết của 10 sinh viên")
st.pyplot(fig)

# Footer chữ nhỏ
st.markdown("---")
st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center;'>Người thực hiện: Nguyễn Khánh Linh - MSSV: 045307007400</p>",
    unsafe_allow_html=True,
)