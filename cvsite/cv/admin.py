from django.contrib import admin
from .models import KisiselBilgiler, Egitim, IsDeneyimi, Beceri, Kurs, Belge, Iletisim

# Register your models here.
class EgitimInline(admin.TabularInline):
    model = Egitim
    extra = 1

class IsDeneyimiInline(admin.TabularInline):
    model = IsDeneyimi
    extra = 1

class BeceriInline(admin.TabularInline):
    model = Beceri
    extra = 3

class KursInline(admin.TabularInline):
    model = Kurs
    extra = 1

class BelgeInline(admin.TabularInline):
    model = Belge
    extra = 1

class IletisimInline(admin.TabularInline):
    model = Iletisim
    extra = 1

@admin.register(KisiselBilgiler)
class KisiselBilgilerAdmin(admin.ModelAdmin):
    list_display = ('ad', 'soyad', 'meslek', 'su_an_ki_konum')
    inlines = [EgitimInline, IsDeneyimiInline, BeceriInline, KursInline, BelgeInline, IletisimInline]
