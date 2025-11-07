from django.shortcuts import render
from .models import KisiselBilgiler, Egitim, IsDeneyimi, Beceri, Kurs, Belge, Iletisim

def cv_view(request):
    kisisel = KisiselBilgiler.objects.first()
    egitimler = Egitim.objects.all()
    deneyimler = IsDeneyimi.objects.all()
    beceriler = Beceri.objects.all()
    kurslar = Kurs.objects.all()
    belgeler = Belge.objects.all()
    iletisim = Iletisim.objects.first()

    context = {
        'kisisel': kisisel,
        'egitimler': egitimler,
        'deneyimler': deneyimler,
        'beceriler': beceriler,
        'kurslar': kurslar,
        'belgeler': belgeler,
        'iletisim': iletisim,
    }
    return render(request, 'cv/cv.html', context)
