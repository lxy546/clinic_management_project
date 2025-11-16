from django.db import models
from django.contrib.auth.models import User

class Doctor(models.Model):
    # 关联到Django的User模型，实现一对一关系
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="关联用户")
    full_name = models.CharField(max_length=100, verbose_name="全名")
    specialization = models.CharField(max_length=50, verbose_name="专科")
    experience_years = models.PositiveIntegerField(verbose_name="工作年限")
    is_available = models.BooleanField(default=True, verbose_name="是否在岗")
    hire_date = models.DateField(verbose_name="入职日期")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        verbose_name = "医生"
        verbose_name_plural = "医生列表"

    def __str__(self):
        return f"{self.full_name} - {self.specialization}"
