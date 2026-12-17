# PHẦN 6: XÂY DỰNG WEB APP QUẢN LÝ ĐIỂM SINH VIÊN

# 1. Nhập các thư viện cần thiết
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 2. Cấu hình trang web
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="🎓",
    layout="wide"
)

# 3. Tiêu đề trang web
st.title("🎓 QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý và thống kê điểm sinh viên.")

# 4. Tạo dữ liệu cho 10 sinh viên
dữ_liệu = {
    "Họ tên": [
        "Nguyễn Văn An",
        "Trần Thị Bình",
        "Lê Minh Chi",
        "Phạm Quốc Dũng",
        "Hoàng Thị Hà",
        "Nguyễn Thị Lan",
        "Trần Văn Minh",
        "Lê Hoàng Nam",
        "Phạm Minh Phúc",
        "Đỗ Thị Trang"
    ],
    "Chuyên cần": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giữa kỳ": [7, 8, 8, 9, 7, 6, 9, 8, 7, 9],
    "Cuối kỳ": [8, 9, 7, 9, 8, 7, 9, 8, 8, 10]
}

# 5. Tạo DataFrame
df = pd.DataFrame(dữ_liệu)

# 6. Tính điểm tổng kết
df["Tổng kết"] = (
    0.2 * df["Chuyên cần"]
    + 0.3 * df["Giữa kỳ"]
    + 0.5 * df["Cuối kỳ"]
)

# 7. Tạo hàm xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

# 8. Thêm cột xếp loại
df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# 9. Hiển thị bảng điểm sinh viên
st.subheader("📋 BẢNG ĐIỂM SINH VIÊN")

bang_diem = df.rename(columns={
    "Họ tên": "Họ tên",
    "Chuyên cần": "Chuyên cần",
    "Giữa kỳ": "Giữa kỳ",
    "Cuối kỳ": "Cuối kỳ",
    "Tổng kết": "Tổng kết",
    "Xếp loại": "Xếp loại"
})

st.dataframe(
    bang_diem,
    hide_index=True,
    use_container_width=True
)

# 10. Tính toán các số liệu thống kê
diem_trung_binh = df["Tổng kết"].mean()
sinh_vien_cao_nhat = df.loc[df["Tổng kết"].idxmax()]
sinh_vien_thap_nhat = df.loc[df["Tổng kết"].idxmin()]
so_sinh_vien_dat = (df["Tổng kết"] >= 5).sum()

# 11. Hiển thị thống kê
st.subheader("📊 THỐNG KÊ KẾT QUẢ HỌC TẬP")

cot_1, cot_2, cot_3 = st.columns(3)

with cot_1:
    st.metric(
        "Điểm trung bình lớp",
        round(diem_trung_binh, 2)
    )

with cot_2:
    st.metric(
        "Điểm cao nhất",
        round(sinh_vien_cao_nhat["Tổng kết"], 2)
    )
    st.write("Sinh viên:", sinh_vien_cao_nhat["Họ tên"])

with cot_3:
    st.metric(
        "Số sinh viên đạt",
        f"{so_sinh_vien_dat}/{len(df)}"
    )

st.write(
    "Sinh viên có điểm thấp nhất:",
    sinh_vien_thap_nhat["Họ tên"],
    "- Điểm:",
    round(sinh_vien_thap_nhat["Tổng kết"], 2)
)

# 12. Tạo chức năng tra cứu sinh viên
st.subheader("🔎 TRA CỨU THÔNG TIN SINH VIÊN")

ten_sinh_vien = st.selectbox(
    "Chọn sinh viên cần tra cứu:",
    df["Họ tên"]
)

sinh_vien = df[df["Họ tên"] == ten_sinh_vien].iloc[0]

st.write("### Thông tin sinh viên")
st.write("Họ tên:", sinh_vien["Họ tên"])
st.write("Điểm chuyên cần:", sinh_vien["Chuyên cần"])
st.write("Điểm giữa kỳ:", sinh_vien["Giữa kỳ"])
st.write("Điểm cuối kỳ:", sinh_vien["Cuối kỳ"])
st.write("Điểm tổng kết:", round(sinh_vien["Tổng kết"], 2))
st.write("Xếp loại:", sinh_vien["Xếp loại"])

# 13. Vẽ biểu đồ điểm tổng kết
st.subheader("📈 BIỂU ĐỒ ĐIỂM TỔNG KẾT")

fig, ax = plt.subplots(figsize=(12, 6))

ax.bar(
    df["Họ tên"],
    df["Tổng kết"],
    color="skyblue",
    edgecolor="black"
)

ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT SINH VIÊN")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10.5)

plt.xticks(rotation=45, ha="right")

for i, diem in enumerate(df["Tổng kết"]):
    ax.text(i, diem + 0.1, str(round(diem, 2)),
            ha="center")

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# 14. Thông tin người thực hiện
st.divider()
st.caption("Người thực hiện: [Nguyễn Thị Quỳnh Nhi]")
st.caption("MSSV: [082308007610]")
