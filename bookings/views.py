from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from .models import Appointment, Patient
from medics.models import Doctor
from .forms import AppointmentForm, AppointmentStatusForm


# 用户登录视图
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'欢迎回来, {user.username}!')
            return redirect('medics:doctor_list')
        else:
            messages.error(request, '用户名或密码错误')
    return render(request, 'registration/login.html')


# 用户登出视图
def user_logout(request):
    logout(request)
    messages.info(request, '您已成功登出')
    return redirect('bookings:login')


# 患者创建预约
@login_required
@permission_required('bookings.can_book_appointment', raise_exception=True)
def appointment_create(request, doctor_id):
    doctor = get_object_or_404(Doctor, pk=doctor_id)
    patient = get_object_or_404(Patient, user=request.user)  # 确保当前登录用户是患者

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = patient
            appointment.doctor = doctor
            appointment.save()
            messages.success(request, f'您已成功预约 {doctor.full_name} 医生！')
            return redirect('bookings:appointment_list')
    else:
        form = AppointmentForm(initial={'doctor': doctor})

    context = {'form': form, 'doctor': doctor, 'title': f'预约 {doctor.full_name}'}
    return render(request, 'bookings/appointment_form.html', context)


# 预约列表（根据用户角色显示不同内容）
@login_required
def appointment_list(request):
    user = request.user

    if user.is_superuser:
        appointments = Appointment.objects.all()
    elif hasattr(user, 'doctor'):
        appointments = Appointment.objects.filter(doctor=user.doctor)
    elif hasattr(user, 'patient'):
        appointments = Appointment.objects.filter(patient=user.patient)
    else:
        appointments = Appointment.objects.none()

    context = {'appointments': appointments, 'title': '我的预约'}
    return render(request, 'bookings/appointment_list.html', context)


# 更新预约状态（医生或管理员）
@login_required
@permission_required('bookings.can_manage_appointments', raise_exception=True)
def appointment_update(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)

    if not request.user.is_superuser and appointment.doctor.user != request.user:
        raise PermissionDenied

    if request.method == 'POST':
        form = AppointmentStatusForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            messages.success(request, '预约状态已更新！')
            return redirect('bookings:appointment_list')
    else:
        form = AppointmentStatusForm(instance=appointment)

    context = {'form': form, 'appointment': appointment, 'title': '更新预约状态'}
    return render(request, 'bookings/appointment_update.html', context)
