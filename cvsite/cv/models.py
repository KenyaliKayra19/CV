from django.db import models

# Create your models here.
class KisiselBilgiler(models.Model):
    ad = models.CharField(max_length=100)
    soyad = models.CharField(max_length=100)
    meslek = models.CharField(max_length=200, blank=True)
    ozet = models.TextField(blank=True)
    dogum_tarihi = models.DateField(blank=True, null=True)
    dogum_yeri = models.CharField(max_length=100, blank=True)
    okul = models.CharField(max_length=200, blank=True,)
    ilgi_alanlari = models.CharField(max_length=300, blank=True,)
    diller = models.CharField(max_length=300, blank=True)
    su_an_ki_konum = models.CharField(max_length=200, blank=True)
    uyruk = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.ad} {self.soyad}"
    
class Egitim(models.Model):
    kisi = models.ForeignKey(KisiselBilgiler, on_delete=models.CASCADE, related_name='egitimler', null=True, blank=True)
    seviye = models.CharField(max_length=100)
    kurum = models.CharField(max_length=200)
    baslangic_yili = models.IntegerField()
    bitis_yili = models.IntegerField(blank=True, null=True)
    konum = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.seviye} - {self.kurum}"


class IsDeneyimi(models.Model):
    kisi = models.ForeignKey(KisiselBilgiler, on_delete=models.CASCADE, related_name='is_deneyimleri', null=True, blank=True)
    pozisyon = models.CharField(max_length=200)
    sirket = models.CharField(max_length=200)
    baslangic_yili = models.IntegerField()
    bitis_yili = models.IntegerField(blank=True, null=True)
    konum = models.CharField(max_length=200)
    sorumluluklar = models.TextField()

    def __str__(self):
        return f"{self.pozisyon} - {self.sirket}"


class Beceri(models.Model):
    kisi = models.ForeignKey(KisiselBilgiler, on_delete=models.CASCADE, related_name='beceriler', null=True, blank=True)
    isim = models.CharField(max_length=100)

    def __str__(self):
        return self.isim


class Kurs(models.Model):
    kisi = models.ForeignKey(KisiselBilgiler, on_delete=models.CASCADE, related_name='kurslar', null=True, blank=True)
    ad = models.CharField(max_length=200)
    aciklama = models.TextField()
    yil = models.IntegerField()

    def __str__(self):
        return self.ad


class Belge(models.Model):
    kisi = models.ForeignKey(KisiselBilgiler, on_delete=models.CASCADE, related_name='belge_kayitlari', null=True, blank=True)
    basari = models.CharField(max_length=300)

    def __str__(self):
        return self.basari


class Iletisim(models.Model):
    kisi = models.ForeignKey(KisiselBilgiler, on_delete=models.CASCADE, related_name='iletisim_bilgileri', null=True, blank=True)
    eposta = models.EmailField()
    telefon = models.CharField(max_length=20)
    instagram = models.URLField(blank=True)
    github = models.URLField(blank=True)

    def __str__(self):
        return self.eposta
