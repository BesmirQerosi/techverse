from django.db import models

class Kategoria(models.Model):
    emri = models.CharField(max_length=100)
    pershkrimi = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Kategoritë"

    def __str__(self):
        return self.emri

class Produkti(models.Model):
    kategoria = models.ForeignKey(Kategoria, on_delete=models.CASCADE, related_name='produktet')
    emri = models.CharField(max_length=200)
    pershkrimi = models.TextField()
    cmimi_vjeter = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    cmimi_ri = models.DecimalField(max_digits=10, decimal_places=2)
    oferta = models.BooleanField(default=False)
    imazhi = models.ImageField(upload_to='produktet/', blank=True, null=True)
    data_krijimit = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.emri

class Subscriber(models.Model):
    email = models.EmailField(unique=True)
    data_regjistrimit = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email


class MesazhKontakt(models.Model):
    emer = models.CharField(max_length=100)
    email = models.EmailField()
    subjekti = models.CharField(max_length=200, blank=True)
    mesazhi = models.TextField()
    data_dergimit = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Mesazh nga {self.emer}"