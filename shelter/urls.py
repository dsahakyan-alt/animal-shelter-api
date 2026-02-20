from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    SpeciesViewSet,
    AnimalViewSet,
    AdopterViewSet,
    AdoptionRequestViewSet,
    MedicalVisitViewSet,
)
from .reports import AdoptionRequestsMonthlyReport

router = DefaultRouter()
router.register("species", SpeciesViewSet)
router.register("animals", AnimalViewSet)
router.register("adopters", AdopterViewSet)
router.register("adoption-requests", AdoptionRequestViewSet)
router.register("medical-visits", MedicalVisitViewSet)

urlpatterns = [
    # raporty (bez cruda )
    path("reports/adoption-requests-monthly/", AdoptionRequestsMonthlyReport.as_view()),
]

urlpatterns += router.urls