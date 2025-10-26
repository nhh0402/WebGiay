from .models import Loai,DanhMuc

def menu_context(request):
    ds_danhmuc = DanhMuc.objects.prefetch_related('loais').all()
    return {'ds_danhmuc': ds_danhmuc}