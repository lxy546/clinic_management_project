from django.db import models
from django.contrib.auth.models import User
from medics.models import Doctor

# 患者模型，与User一对一关联
class Patient(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="关联用户")
    date_of_birth = models.DateField(null=True, blank=True, verbose_name="出生日期")
    phone_number = models.CharField(max_length=15, null=True, blank=True, verbose_name="电话号码")

    class Meta:
        verbose_name = "患者"
        verbose_name_plural = "患者列表"

    def __str__(self):
        return self.user.username

# 预约模型
class Appointment(models.Model):
    STATUS_CHOICES = [
        ('scheduled', '已安排'),
        ('completed', '已完成'),
        ('cancelled', '已取消'),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, verbose_name="患者")
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, verbose_name="医生")
    appointment_date = models.DateTimeField(verbose_name="预约时间")
    reason = models.TextField(verbose_name="预约原因")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled', verbose_name="状态")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        # 定义自定义权限
        permissions = [
            ("can_book_appointment", "可以预约"),
            ("can_view_own_appointments", "可以查看自己的预约"),
            ("can_manage_appointments", "可以管理预约"), # 医生或管理员
        ]
        verbose_name = "预约"
        verbose_name_plural = "预约列表"

    def __str__(self):
        return f"{self.patient.user.username} 预约了 {self.doctor.full_name}"
