from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

mapping_patterns = [
    path('', views.create_mapping, name='create-mapping'),
    path('list/', views.list_mappings, name='list-mappings'),
    path('<int:patient_id>/', views.get_patient_doctors, name='patient-doctors'),
    path('delete/<int:mapping_id>/', views.delete_mapping, name='delete-mapping'),
]

router = DefaultRouter()
router.register(r'', views.DoctorViewSet, basename='doctor')

urlpatterns = [
    path('mappings/', include(mapping_patterns)),
    path('', include(router.urls)),
]
