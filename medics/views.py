from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import PermissionDenied
from django.contrib import messages
from django.db.models import Q
from .models import Doctor
from .forms import DoctorForm, DoctorSearchForm
from django.contrib.auth.models import User, Group

# 医生列表视图
@login_required
def doctor_list(request):
    form = DoctorSearchForm(request.GET)
    doctors = Doctor.objects.all()

    if form.is_valid():
        search_query = form.cleaned_data.get('search_query')
        if search_query:
            doctors = doctors.filter(
                Q(full_name__icontains=search_query) | Q(specialization__icontains=search_query)
            )

    context = {'doctors': doctors, 'form': form, 'title': '医生列表'}
    return render(request, 'medics/doctor_list.html', context)


# 医生详情视图
@login_required
def doctor_detail(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    context = {'doctor': doctor, 'title': f'医生详情 - {doctor.full_name}'}
    return render(request, 'medics/doctor_detail.html', context)

    # 创建医生视图 (仅管理员)


@login_required
@permission_required('medics.add_doctor', raise_exception=True)
def doctor_create(request):
    if request.method == 'POST':
        form = DoctorForm(request.POST)
        if form.is_valid():
            # 从表单中获取所有清洗过的数据
            cleaned_data = form.cleaned_data

            # 从数据中分离出用户名和密码
            username = cleaned_data.pop('username')
            password = cleaned_data.pop('password')

            # 1. 先创建 User 对象（登录账户）
            user = User.objects.create_user(username=username, password=password)

            # 2. 将新用户加入“医生”组
            try:
                doctor_group = Group.objects.get(name='医生')
                user.groups.add(doctor_group)
            except Group.DoesNotExist:
                print("警告：'医生'组不存在，用户未被分配到任何组。")

            # 3. 再创建 Doctor 对象，并将它与刚创建的 User 对象关联
            doctor = Doctor.objects.create(user=user, **cleaned_data)

            messages.success(request, f'医生 {doctor.full_name} 创建成功！')
            return redirect('medics:doctor_list')
    else:
        form = DoctorForm()

    context = {'form': form, 'title': '添加新医生'}
    return render(request, 'medics/doctor_form.html', context)


# 更新医生视图 (管理员或本人)
@login_required
def doctor_update(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)

    # 权限检查逻辑
    is_admin = request.user.has_perm('medics.change_doctor')
    is_self_editing = hasattr(request.user, 'doctor') and request.user.doctor.pk == pk

    if not is_admin and not is_self_editing:
        raise PermissionDenied

    if request.method == 'POST':
        form = DoctorForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            messages.success(request, f'医生 {doctor.full_name} 信息更新成功！')
            return redirect('medics:doctor_detail', pk=doctor.pk)
    else:
        form = DoctorForm(instance=doctor)

    context = {'form': form, 'doctor': doctor, 'title': f'编辑医生 - {doctor.full_name}'}
    return render(request, 'medics/doctor_form.html', context)


# 删除医生视图 (仅管理员)
@login_required
@permission_required('medics.delete_doctor', raise_exception=True)
def doctor_delete(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        doctor_name = doctor.full_name
        doctor.delete()
        messages.success(request, f'医生 {doctor_name} 已删除！')
        return redirect('medics:doctor_list')

    context = {'doctor': doctor, 'title': f'删除医生 - {doctor.full_name}'}
    return render(request, 'medics/doctor_confirm_delete.html', context)
