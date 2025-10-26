from webgiay_app.models import DanhMuc, Loai

# Danh sách danh mục
danhmucs = {
    "Giày Nam": ["Sneaker Nam", "Giày Tây", "Giày Lười", "Giày Thể Thao", "Sandal Nam", "Dép Nam"],
    "Giày Nữ": ["Sneaker Nữ", "Giày Cao Gót", "Giày Búp Bê", "Giày Thể Thao Nữ", "Sandal Nữ", "Boot Nữ"],
    "Giày Teen Nam": ["Sneaker Teen Nam", "Giày Thể Thao Teen Nam", "Sandal Teen Nam", "Dép Teen Nam"],
    "Giày Teen Nữ": ["Sneaker Teen Nữ", "Giày Thể Thao Teen Nữ", "Giày Búp Bê Teen Nữ", "Sandal Teen Nữ"],
    "Giày Bé Trai": ["Sneaker Bé Trai", "Giày Thể Thao Bé Trai", "Sandal Bé Trai", "Dép Bé Trai"],
    "Giày Bé Gái": ["Giày Búp Bê Bé Gái", "Giày Thể Thao Bé Gái", "Sandal Bé Gái", "Dép Bé Gái"],
    "Phụ Kiện Giày": ["Dây Giày", "Tất/Vớ", "Lót Giày", "Túi Đựng Giày", "Sản Phẩm Vệ Sinh Giày"],
}

for tendm, loais in danhmucs.items():
    dm, _ = DanhMuc.objects.get_or_create(tendanhmuc=tendm)
    for tenloai in loais:
        Loai.objects.get_or_create(tenloai=tenloai, danhmuc=dm)

print("✅ Đã thêm toàn bộ danh mục và loại giày mẫu vào database.")
