from django.shortcuts import render
from .models import Appareil, Marque, TypeAppareil

def liste_appareils(request):
    query = request.GET.get('q')
    marque_id = request.GET.get('marque')
    type_id = request.GET.get('type')
    classe = request.GET.get('classe')

    appareils = Appareil.objects.all()

    if query:
        appareils = appareils.filter(nom__icontains=query)
    
    if marque_id:
        appareils = appareils.filter(marque_id=marque_id)
    if type_id:
        appareils = appareils.filter(type_appareil_id=type_id)
    if classe:
        appareils = appareils.filter(classe_energetique=classe)

    marques = Marque.objects.all()
    types = TypeAppareil.objects.all()
    
    classes_energie = ['A+++', 'A++', 'A+', 'A', 'B', 'C', 'D']

    contexte = {
        'appareils': appareils,
        'marques': marques,
        'types': types,
        'classes_energie': classes_energie,
        'query': query,
    }
    return render(request, 'liste.html', contexte)
def appareils_energivores(request):
    energivores = Appareil.objects.filter(classe_energetique__in=['C', 'D'])
    
    contexte = {
        'appareils': energivores,
    }
    return render(request, 'energivores.html', contexte)
from django.shortcuts import render, get_object_or_404

def detail_appareil(request, appareil_id):
    appareil = Appareil.objects.get(id=appareil_id)
    return render(request, 'details.html', {'appareil': appareil})