import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'clinic_management.settings')
django.setup()

from django.contrib.auth.models import User, Group, Permission
from medics.models import Doctor
from bookings.models import Patient


def create_users_and_groups():
    # 创建组
    admin_group, _ = Group.objects.get_or_create(name='管理员')
    doctor_group, _ = Group.objects.get_or_create(name='医生')
    patient_group, _ = Group.objects.get_or_create(name='患者')

    # 获取权限
    # 医生权限
    add_doctor_perm = Permission.objects.get(codename='add_doctor', content_type__app_label='medics')
    change_doctor_perm = Permission.objects.get(codename='change_doctor', content_type__app_label='medics')
    delete_doctor_perm = Permission.objects.get(codename='delete_doctor', content_type__app_label='medics')
    view_doctor_perm = Permission.objects.get(codename='view_doctor', content_type__app_label='medics')
    # 预约权限
    book_appt_perm = Permission.objects.get(codename='can_book_appointment', content_type__app_label='bookings')
    view_own_appt_perm = Permission.objects.get(codename='can_view_own_appointments',
                                                content_type__app_label='bookings')
    manage_appt_perm = Permission.objects.get(codename='can_manage_appointments', content_type__app_label='bookings')

    # 为组分配权限
    admin_group.permissions.set(
        [add_doctor_perm, change_doctor_perm, delete_doctor_perm, view_doctor_perm, book_appt_perm, view_own_appt_perm,
         manage_appt_perm])
    doctor_group.permissions.set([view_doctor_perm, change_doctor_perm, view_own_appt_perm, manage_appt_perm])
    patient_group.permissions.set([view_doctor_perm, book_appt_perm, view_own_appt_perm])

    # 创建用户
    # 1. 管理员
    admin_user, created = User.objects.get_or_create(username='admin',
                                                     defaults={'is_staff': True, 'is_superuser': True})
    if created: admin_user.set_password('password123'); admin_user.save()

    # 2. 医生用户
    doctor_user, created = User.objects.get_or_create(username='doctor_li')
    if created: doctor_user.set_password('password123'); doctor_user.save()
    doctor_user.groups.add(doctor_group)
    if not hasattr(doctor_user, 'doctor'):
        Doctor.objects.create(user=doctor_user, full_name='李医生', specialization='外科', experience_years=15,
                              hire_date='2018-01-01')

    # 3. 患者用户
    patient_user, created = User.objects.get_or_create(username='patient_zhao')
    if created: patient_user.set_password('password123'); patient_user.save()
    patient_user.groups.add(patient_group)
    if not hasattr(patient_user, 'patient'):
        Patient.objects.create(user=patient_user, date_of_birth='1992-05-15', phone_number='13900139000')

    print("用户和组创建完成！")
    print("管理员: admin/password123")
    print("医生: doctor_li/password123")
    print("患者: patient_zhao/password123")


if __name__ == '__main__':
    create_users_and_groups()
