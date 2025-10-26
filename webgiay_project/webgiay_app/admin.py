from django.contrib import admin
from .models import DanhMuc, Loai, SanPham, HinhAnhSanPham, NguoiDung


# ------------------ INLINE: Hình ảnh trong Sản phẩm ------------------
class HinhAnhInline(admin.TabularInline):
    model = HinhAnhSanPham
    extra = 3
    fields = ['hinhanh']
    verbose_name = "Hình ảnh"
    verbose_name_plural = "Danh sách hình ảnh"


# ------------------ INLINE: Loại trong Danh mục ------------------
class LoaiInline(admin.TabularInline):
    model = Loai
    extra = 1
    fields = ['tenloai']
    verbose_name = "Loại"
    verbose_name_plural = "Danh sách loại"


# ------------------ ADMIN: Danh mục ------------------
@admin.register(DanhMuc)
class DanhMucAdmin(admin.ModelAdmin):
    list_display = ('tendanhmuc',)
    search_fields = ('tendanhmuc',)
    inlines = [LoaiInline]


# ------------------ ADMIN: Loại ------------------
@admin.register(Loai)
class LoaiAdmin(admin.ModelAdmin):
    list_display = ('tenloai', 'danhmuc')
    list_filter = ('danhmuc',)
    search_fields = ('tenloai',)


# ------------------ ADMIN: Sản phẩm ------------------
@admin.register(SanPham)
class SanPhamAdmin(admin.ModelAdmin):
    list_display = (
        'tensp',
        'thuonghieu',
        'loai',
        'gia',
        'soluong',
        'gioitinh',
        'size',
        'mau',
    )
    list_filter = (
        'thuonghieu',
        'loai__danhmuc',
        'loai',
        'gioitinh',
        'mau',
        'size',
    )
    search_fields = ('tensp', 'thuonghieu')
    inlines = [HinhAnhInline]


# ------------------ ADMIN: Hình ảnh sản phẩm ------------------
@admin.register(HinhAnhSanPham)
class HinhAnhSanPhamAdmin(admin.ModelAdmin):
    list_display = ('sanpham', 'hinhanh')
    search_fields = ('sanpham__tensp',)


# ------------------ ADMIN: Người dùng ------------------
@admin.register(NguoiDung)
class NguoiDungAdmin(admin.ModelAdmin):
    list_display = ('tendangnhap', 'hoten', 'email', 'sodienthoai')
    search_fields = ('tendangnhap', 'hoten', 'email')
    list_filter = ('email',)
