from django.urls import path
from .views import DreamListView, DreamDetailView, DreamCreateView, soon_list

app_name = 'dreams'

urlpatterns = [
    path('', DreamListView.as_view(), name='list'),
    path('add/', DreamCreateView.as_view(), name='add'),
    path('soon/', soon_list, name='soon'),
    path('<int:pk>/', DreamDetailView.as_view(), name='detail'),
]
