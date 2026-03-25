# Paso 10: crear las URLs de la app
from django.urls import path
from .views import (
    NotebookListView,
    NotebookCreateView,
    NotebookUpdateView,
    NotebookDeleteView,
    NotebookDetailView,
    ReporteInternoView,
    AccesoDenegadoView,
)
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', NotebookListView.as_view(), name='notebook_list'),
    path('detalle/<int:pk>/', NotebookDetailView.as_view(), name='notebook_detail'),
    path('nuevo/', NotebookCreateView.as_view(), name='notebook_create'),
    path('editar/<int:pk>/', NotebookUpdateView.as_view(), name='notebook_update'),
    path('eliminar/<int:pk>/', NotebookDeleteView.as_view(),name='notebook_delete'),
    path('reporte-interno/', ReporteInternoView.as_view(), name='reporte_interno'),
    path('logout/', LogoutView.as_view(next_page='notebook_list'), name='logout'),
    path('acceso_denegado/', AccesoDenegadoView.as_view(), name='acceso_denegado'),
    ]