from django import forms
from .models import NguoiDung
import re

class DangKyForm(forms.ModelForm):
    matkhau = forms.CharField(
        widget=forms.PasswordInput,
        label="Mật khẩu",
        error_messages={'required': 'Vui lòng nhập mật khẩu.'}
    )
    nhap_lai_matkhau = forms.CharField(
        widget=forms.PasswordInput,
        label="Nhập lại mật khẩu",
        error_messages={'required': 'Vui lòng nhập lại mật khẩu.'}
    )

    class Meta:
        model = NguoiDung
        fields = ['tendangnhap', 'matkhau', 'nhap_lai_matkhau', 'hoten', 'email', 'sodienthoai']
        error_messages = {
            'tendangnhap': {
                'required': 'Vui lòng nhập tên đăng nhập.',
                'unique': 'Tên đăng nhập này đã tồn tại.'
            },
            'email': {
                'required': 'Vui lòng nhập email.',
                'invalid': 'Email không hợp lệ.',
                'unique': 'Email này đã được sử dụng.'
            },
        }
    def clean(self):
        cleaned_data = super().clean()
        matkhau = cleaned_data.get("matkhau")
        nhap_lai_matkhau = cleaned_data.get("nhap_lai_matkhau")
        if matkhau and nhap_lai_matkhau and matkhau != nhap_lai_matkhau:
            self.add_error('nhap_lai_matkhau', "Mật khẩu nhập lại không khớp.")
        return cleaned_data

    def clean_sodienthoai(self):
        sodienthoai = self.cleaned_data.get("sodienthoai")
        if sodienthoai:
            sdt = re.sub(r"\D", "", sodienthoai)
            if not re.match(r"^\d{10}$", sdt):
                raise forms.ValidationError("Số điện thoại phải gồm đúng 10 chữ số.")
        return sodienthoai
