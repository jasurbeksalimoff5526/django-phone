from django.db import models
from shared.models import BaseModel

class Platform(BaseModel):
    OS_CHOISE = (
    ('android', 'ANDROID'),
    ('ios', 'IOS'),
    )

    main_os = models.CharField(max_length=150, choices=OS_CHOISE)
    ui = models.CharField(max_length=255)


    class Meta:
        db_table = 'os'
        ordering = ['-id']

    def __str__(self):
        return f"{self.main_os} | {self.ui}"

class Phones(BaseModel):
    MAKE = (
    ('samsung', 'SAMSUNG'),
    ('apple', 'APPLE'),
    ('xiaomi', 'XIAOMI'),
    ('honor', 'HONOR'),
    ('oneplus', 'ONEPLUS'),
    )
    make = models.CharField(max_length=155, choices=MAKE)
    model = models.CharField(max_length=155)
    platform = models.ForeignKey(Platform, on_delete=models.CASCADE)
    display = models.CharField(max_length=120)
    memory = models.PositiveIntegerField(max_length=2)
    storage = models.PositiveIntegerField(max_length=4)
    camera = models.CharField()
    battery = models.CharField()
    price = models.DecimalField(decimal_places=2, max_digits=9)
    image = models.ImageField(blank=True, null=True)

    class Meta:
        db_table = 'phones'
        ordering = ['-id']

    def __str__(self):
        return self.model


class Order(BaseModel):
    user = models.CharField(max_length=155)
    phone = models.ForeignKey(Phones, on_delete=models.CASCADE)
    count = models.PositiveIntegerField()
    total_price = models.DecimalField(max_digits=9, decimal_places=2, blank=True, null=True)

    class Meta:
        db_table = 'order'
        ordering = ['-id']

    def __str__(self):
        return f"{self.user} | {self.phone.model}"

    def save(self, *args, **kwargs):
        self.total_price = self.count * self.phone.price
        super().save(*args, **kwargs)
