from django.urls import path
from . import views

app_name = 'produktet'

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('<int:id>/', views.product_detail, name='product_detail'),
    path('autocomplete/', views.autocomplete_search, name='autocomplete_search'),
    path('subscribe/', views.subscribe_view, name='subscribe'),
]
