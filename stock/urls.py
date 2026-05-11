from django.urls import path
from . import views

urlpatterns = [

    path('appareils/',views.liste_appareils,name='liste_appareils'),
    path('energivores/', views.appareils_energivores, name='appareils_energivores'),
    path('appareil/<int:appareil_id>/', views.detail_appareil, name='detail_appareil'),
]