from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)        # ESR (ESTTEE)
    description = models.TextField(blank=True)     # 적혈구침강속도
    price = models.DecimalField(max_digits=10, decimal_places=2)  # 가격
    created_at = models.DateTimeField(auto_now_add=True)           # 등록 시간 자동 기록

    def __str__(self):
        return self.name