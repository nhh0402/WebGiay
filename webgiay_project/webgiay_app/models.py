from django.db import models
from django.conf import settings
from django.core.files.storage import FileSystemStorage
import os

class StaticImageStorage(FileSystemStorage):
    location = os.path.join(settings.BASE_DIR, 'static', 'images')
    base_url = '/static/images/'


class DanhMuc(models.Model):
    tendanhmuc = models.CharField(max_length=100, unique=True)
    hinhdm = models.ImageField(upload_to='hinhdm/', null=True, blank=True)

    class Meta:
        ordering = ['tendanhmuc']

    def __str__(self):
        return self.tendanhmuc


class Loai(models.Model):
    tenloai = models.CharField(max_length=100)
    hinhloai = models.ImageField(upload_to='images/', null=True, blank=True)
    danhmuc = models.ForeignKey(DanhMuc, on_delete=models.CASCADE, related_name='loais')

    def __str__(self):
        return f"{self.tenloai} ({self.danhmuc.tendanhmuc})" if self.danhmuc else self.tenloai

class SanPham(models.Model):
    GIOITINH = [
        ('Nam', 'Nam'),
        ('Nu', 'Nữ'),
        ('Unisex', 'Unisex'),
    ]

    SIZE = [
        ('36', '36'),
        ('37', '37'),
        ('38', '38'),
        ('39', '39'),
        ('40', '40'),
        ('41', '41'),
        ('42', '42'),
        ('43', '43'),
        ('44', '44'),
    ]

    MAU = [
        ('Trắng', 'Trắng'),
        ('Đen', 'Đen'),
        ('Đỏ', 'Đỏ'),
        ('Xanh', 'Xanh'),
        ('Vàng', 'Vàng'),
    ]

    THUONG_HIEU = [
        ('Nike', 'Nike'),
        ('Gucci', 'Gucci'),
        ('Adidas', 'Adidas'),
        ('Puma', 'Puma'),
        ('MLB', 'MLB'),
    ]

    tensp = models.CharField(max_length=100)
    mota = models.TextField(blank=True, null=True)
    gia = models.DecimalField(max_digits=10, decimal_places=2)
    soluong = models.IntegerField(default=0)
    gioitinh = models.CharField(max_length=10, choices=GIOITINH, default='Unisex')
    size = models.CharField(max_length=5, choices=SIZE, default='39')
    mau = models.CharField(max_length=20, choices=MAU, default='Trắng')
    thuonghieu = models.CharField(max_length=20, choices=THUONG_HIEU, default='Nike')
    loai = models.ForeignKey(Loai, on_delete=models.CASCADE, related_name='sanphams')

    def __str__(self):
        return f"{self.tensp} - {self.thuonghieu} ({self.loai.tenloai})"

class HinhAnhSanPham(models.Model):
    sanpham = models.ForeignKey(SanPham, on_delete=models.CASCADE, related_name='hinhanh')
    hinhanh = models.ImageField(storage=StaticImageStorage(), upload_to='')

    def __str__(self):
        return f"Hình ảnh của {self.sanpham.tensp}"

class NguoiDung(models.Model):
    tendangnhap = models.CharField(max_length=50, unique=True)
    matkhau = models.CharField(max_length=100)
    hoten = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    sodienthoai = models.CharField(max_length=15, null=True, blank=True)

    def __str__(self):
        return self.tendangnhap


