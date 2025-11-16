from django import forms
from .models import Doctor

class DoctorForm(forms.ModelForm):
    # 这两个字段是必须的，用于创建登录账户
    username = forms.CharField(max_length=150, label="登录用户名")
    password = forms.CharField(widget=forms.PasswordInput, label="登录密码")

    class Meta:
        model = Doctor
        fields = ['full_name', 'specialization', 'experience_years', 'is_available', 'hire_date']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '请输入医生全名'}),
            'specialization': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '请输入专科'}),
            'experience_years': forms.NumberInput(attrs={'class': 'form-control', 'min': '0'}),
            'is_available': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'hire_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
        labels = {
            'full_name': '全名', 'specialization': '专科', 'experience_years': '工作年限',
            'is_available': '在岗状态', 'hire_date': '入职日期',
        }

class DoctorSearchForm(forms.Form):
    search_query = forms.CharField(
        max_length=100, required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '按姓名或专科搜索...'})
    )
