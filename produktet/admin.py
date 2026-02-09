from django.contrib import admin
from .models import Kategoria, Produkti, MesazhKontakt, Subscriber

admin.site.register(Kategoria)
admin.site.register(Produkti)

@admin.register(MesazhKontakt)
class MesazhKontaktAdmin(admin.ModelAdmin):
    list_display = ('emer', 'email', 'subjekti', 'data_dergimit')
    search_fields = ('emer', 'email', 'subjekti', 'mesazhi')
    list_filter = ('data_dergimit',)
    ordering = ('-data_dergimit',)
    

@admin.register(Subscriber)
class SubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'data_regjistrimit')
    search_fields = ('email',)
    ordering = ('-data_regjistrimit',)