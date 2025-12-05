from django.db import models


# --- 1

class IshlabChiqaruvchi(models.Model):
    nomi = models.CharField(max_length=100, unique=True)
    mamlakat = models.CharField(max_length=50)

    def __str__(self):
        return self.nomi


class Avtomobil(models.Model):
    modeli = models.CharField(max_length=100)
    yili = models.IntegerField()
    narxi = models.DecimalField(max_digits=10, decimal_places=2)

    ishlab_chiqaruvchi = models.ForeignKey(IshlabChiqaruvchi, on_delete=models.CASCADE, related_name='avtomobillar')

    def __str__(self):
        return f"{self.ishlab_chiqaruvchi.nomi} {self.modeli}"


class Sotuvchi(models.Model):
    ism = models.CharField(max_length=100)
    familiya = models.CharField(max_length=100)

    sotilgan_avtomobillar = models.ManyToManyField(Avtomobil, related_name='sotuvchilar')

    def __str__(self):
        return f"{self.ism} {self.familiya}"