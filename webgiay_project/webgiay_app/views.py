from django.shortcuts import render, get_object_or_404, redirect
from .models import SanPham, Loai,NguoiDung,DanhMuc
from .login import DangKyForm
from django.contrib import messages
def index(request):

    return render(request, 'index.html')
def sanpham_theo_danhmuc(request, id):
    danhmuc = DanhMuc.objects.get(id=id)
    ds_danhmuc = DanhMuc.objects.all()
    ds_loai = Loai.objects.filter(danhmuc_id=id)
    sanphams = SanPham.objects.filter(loai__danhmuc_id=id)

    return render(request, "product.html", {
        "danhmuc": danhmuc,
        "ds_danhmuc": ds_danhmuc,
        "ds_loai": ds_loai,
        "sanphams": sanphams,
    })


def product_detail(request, product_id):
    sp = get_object_or_404(SanPham.objects.prefetch_related('hinhanh'), id=product_id)
    return render(request, 'product-detail.html', {'sp': sp})
def cart(request):
    return render(request, 'cart.html')

def login(request):
    if request.method == "POST":
        tendangnhap = request.POST.get("tendangnhap")
        matkhau = request.POST.get("matkhau")
        try:
            user = NguoiDung.objects.get(tendangnhap=tendangnhap, matkhau=matkhau)
            request.session["user_id"] = user.id
            request.session["username"] = user.tendangnhap
            return redirect("index")
        except NguoiDung.DoesNotExist:
            messages.error(request, "Tên đăng nhập hoặc mật khẩu không đúng!")

    return render(request, "login.html")

def logout_view(request):
    request.session.flush()
    return redirect('index')

def dangky(request):
    if request.method == "POST":
        form = DangKyForm(request.POST)
        if form.is_valid():
            NguoiDung = form.save(commit=False)
            NguoiDung.save()
            messages.success(request, "Đăng ký thành công! Bạn có thể đăng nhập ngay.")
            return redirect('login')
        else:
            print(form.errors)
            messages.error(request, "Vui lòng kiểm tra lại thông tin.")
    else:
        form = DangKyForm()
    return render(request, 'dangky.html', {'form': form})
def checkout(request):
    return render(request, 'checkout.html')

def order_complete(request):
    return render(request, 'order-complete.html')


def men(request):
    sanphams = SanPham.objects.filter(gioitinh='Nam')
    ds_loai = Loai.objects.all()
    return render(request, 'product.html', {'sanphams': sanphams, 'ds_loai': ds_loai})

def women(request):
    sanphams = SanPham.objects.filter(gioitinh='Nu')
    ds_loai = Loai.objects.all()
    return render(request, 'product.html', {'sanphams': sanphams, 'ds_loai': ds_loai})

def product_list(request):
    sanphams = SanPham.objects.all()
    ds_loai = Loai.objects.all()
    return render(request, 'product.html', {'sanphams': sanphams, 'ds_loai': ds_loai})

def sanphamtheoloai(request, loai_id):
    loai = get_object_or_404(Loai, id=loai_id)
    sanphams = SanPham.objects.filter(loai=loai)
    ds_loai = Loai.objects.all()
    return render(request, 'product.html', {
        'sanphams': sanphams,
        'loai': loai,
        'ds_loai': ds_loai
    })


def add_to_cart_detail(request, product_id):
    sp = get_object_or_404(SanPham, id=product_id)
    cart = request.session.get('cart', {})
    soluong = int(request.POST.get('quantity', 1))
    mau = request.POST.get('mau', sp.mau)
    size = request.POST.get('size', sp.size)

    key = f"{product_id}_{mau}_{size}"
    if key in cart:
        cart[key]['soluong'] += soluong
    else:
        cart[key] = {
            'tensp': sp.tensp,
            'gia': float(sp.gia),
            'soluong': soluong,
            'mau': mau,
            'size': size,
            'hinhanh': sp.hinhanh.first().hinhanh.url if sp.hinhanh.exists() else '',
        }

    request.session['cart'] = cart
    messages.success(request, f"Đã thêm {sp.tensp} ({mau}, size {size}) vào giỏ hàng!")

    return redirect('cart')

def contact(request):
    return render(request, 'contact.html')


def loaitheodanhmuc(request, id):
    danhmuc = DanhMuc.objects.get(id=id)
    ds_danhmuc = DanhMuc.objects.all()
    ds_loai = Loai.objects.filter(danhmuc=danhmuc).order_by('tenloai')
    return render(request, 'product.html', {
        'ds_danhmuc': ds_danhmuc,
        'danhmuc': danhmuc,
        'ds_loai': ds_loai,
        # không tr
    })
def about(request):
    return render(request, 'about.html')
