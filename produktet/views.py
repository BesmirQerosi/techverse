from django.shortcuts import render, get_object_or_404, redirect
from .models import Produkti, Kategoria
from django.http import JsonResponse
from .models import Subscriber
from django.contrib import messages
from .models import MesazhKontakt


def home(request):
    celular_kategoria = Kategoria.objects.get(emri="Celularë")
    laptop_kategoria = Kategoria.objects.get(emri="Laptop")
    tablet_kategoria = Kategoria.objects.get(emri="Tablet")
    aksesore_kategoria = Kategoria.objects.get(emri="Aksesorë")

    konteksti = {
        'celular_kategoria': celular_kategoria,
        'laptop_kategoria': laptop_kategoria,
        'tablet_kategoria': tablet_kategoria,
        'aksesore_kategoria': aksesore_kategoria,
    }
    return render(request, 'home.html', konteksti)

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def produkt_info(request, produkt_id):
    produkt = get_object_or_404(Produkti, id=produkt_id)
    return render(request, 'info.html', {'produkt': produkt})

def autocomplete_search(request):
    query = request.GET.get('q')
    results = []

    if query:
        produktet = Produkti.objects.filter(emri__icontains=query)[:5]
        results = [
            {
                'emri': produkt.emri,
                'id': produkt.id,
                'imazhi_url': produkt.imazhi.url if produkt.imazhi else ''
            }
            for produkt in produktet
        ]

    return JsonResponse(results, safe=False)


def subscribe_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')

        if email:
            ekziston = Subscriber.objects.filter(email=email).exists()
            if ekziston:
                messages.warning(request, "Ky email është regjistruar më parë.")
            else:
                Subscriber.objects.create(email=email)
                messages.success(request, "Faleminderit për abonimin!")

    return redirect('home')



def kontakt_view(request):
    if request.method == 'POST':
        emer = request.POST['emer']
        email = request.POST['email']
        subjekti = request.POST['subjekti']
        mesazhi = request.POST['mesazhi']

        if emer and email and mesazhi:
            MesazhKontakt(
                emer=emer,
                email=email,
                subjekti=subjekti,
                mesazhi=mesazhi
            ).save()
            messages.success(request, "Mesazhi juaj u dërgua me sukses!")
            return redirect('contact')
        else:
            messages.error(request, "Ju lutem plotësoni të gjitha fushat e detyrueshme.")

    return render(request, 'contact.html')