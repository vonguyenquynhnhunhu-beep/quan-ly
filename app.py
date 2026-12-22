import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    "Họ và tên": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [8.0, 8.5, 6.5, 9.5, 7.5, 6.0, 9.0, 7.0, 7.5, 9.5],
    "Giữa kỳ": [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 7.0, 7.5, 9.5],
    "Cuối kỳ": [8.0, 8.5, 6.5, 9.0, 7.0, 6.0, 8.5, 7.0, 7.5, 9.5],
}
df = pd.DataFrame(data)
df["Tổng kết"] = (0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

st.subheader("Thống kê")
diem_tb = df["Tổng kết"].mean()
sv_max = df.loc[df["Tổng kết"].idxmax()]
sv_min = df.loc[df["Tổng kết"].idxmin()]
so_dat = int((df["Tổng kết"] >= 5.0).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
c2.metric("Cao nhất", f"{sv_max['Họ và tên']} ({sv_max['Tổng kết']})")
c3.metric("Thấp nhất", f"{sv_min['Họ và tên']} ({sv_min['Tổng kết']})")
c4.metric("Số SV đạt (≥ 5.0)", f"{so_dat}/{len(df)}")

st.subheader("Tra cứu chi tiết sinh viên")
sv_chon = st.selectbox("Chọn sinh viên", df["Họ và tên"])
row = df[df["Họ và tên"] == sv_chon].iloc[0]

col_a, col_b, col_c, col_d, col_e = st.columns(5)
col_a.metric("Chuyên cần", row["Chuyên cần"])
col_b.metric("Giữa kỳ", row["Giữa kỳ"])
col_c.metric("Cuối kỳ", row["Cuối kỳ"])
col_d.metric("Điểm tổng kết", row["Tổng kết"])
col_e.metric("Xếp loại", row["Xếp loại"])

st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df["Họ và tên"], df["Tổng kết"], color="#5B9BD5")
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
ax.set_xticks([0, 2.5, 5, 7.5, 10])
ax.invert_yaxis()
plt.tight_layout()
st.pyplot(fig)

st.markdown("---")
st.caption("Người tạo: Võ Nguyễn Quỳnh Như - MSSV: [Điền MSSV]")
