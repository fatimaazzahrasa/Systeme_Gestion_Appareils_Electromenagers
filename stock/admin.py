from django.contrib import admin
from django.utils.html import format_html
from import_export.admin import ImportExportModelAdmin
from .models import Appareil, Marque, TypeAppareil


# 1. Marque Admin
class MarqueAdmin(ImportExportModelAdmin):
    list_display = ('nom_marque', 'pays_siege', 'site_web_support')
    search_fields = ('nom_marque',)


admin.site.register(Marque, MarqueAdmin)


# 2. TypeAppareil Admin
class TypeAppareilAdmin(ImportExportModelAdmin):
    list_display = ('libelle',)


admin.site.register(TypeAppareil, TypeAppareilAdmin)


# 3. Appareil Admin
class AppareilAdmin(ImportExportModelAdmin):
    list_display = (
        'nom',
        'marque',
        'type_appareil',
        'consommation',
        'get_energy_badge',
        'date_fabrication',
        'get_age'
    )

    list_filter = ('marque', 'type_appareil', 'consommation')
    search_fields = ('nom',)

    def get_energy_badge(self, obj):
        cons = str(obj.classe_energetique).upper().strip()

        if cons in ['A+++', 'A++', 'A+']:
            color = '#198754'
        elif cons == 'A':
            color = '#0dcaf0'
        elif cons == 'B':
            color = '#ffc107'
        else:
            color = '#dc3545'

        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; '
            'border-radius: 12px; font-weight: bold; font-size: 0.8em;">{}</span>',
            color,
            obj.classe_energetique
        )

    get_energy_badge.short_description = "Classe Énergétique"
    def get_age(self, obj):
        return f"{obj.calculer_age()} ans"

    get_age.short_description = "Âge de l'appareil"
    get_age.admin_order_field = 'date_fabrication'


admin.site.register(Appareil, AppareilAdmin)