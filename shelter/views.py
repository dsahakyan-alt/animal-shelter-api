from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response

from .permissions import IsAdminOrReadOnly
from .models import Species, Animal, Adopter, AdoptionRequest, MedicalVisit
from .serializers import (
    SpeciesSerializer,
    AnimalSerializer,
    AdopterSerializer,
    AdoptionRequestSerializer,
    MedicalVisitSerializer,
)

class SpeciesViewSet(viewsets.ModelViewSet):
    queryset = Species.objects.all().order_by("name")
    serializer_class = SpeciesSerializer
    permission_classes = [IsAdminOrReadOnly]


class AnimalViewSet(viewsets.ModelViewSet):
    queryset = Animal.objects.all().order_by("-intake_date")
    serializer_class = AnimalSerializer
    permission_classes = [IsAdminOrReadOnly]

    @action(detail=False, methods=["get"], url_path="available")
    def available(self, request):
        qs = self.get_queryset().filter(is_available=True)
        serializer = self.get_serializer(qs, many=True)
        return Response(serializer.data)


class AdopterViewSet(viewsets.ModelViewSet):
    queryset = Adopter.objects.all().order_by("full_name")
    serializer_class = AdopterSerializer
    permission_classes = [IsAuthenticated]
    
    


class AdoptionRequestViewSet(viewsets.ModelViewSet):
    queryset = AdoptionRequest.objects.all().order_by("-requested_at")
    serializer_class = AdoptionRequestSerializer
    permission_classes = [IsAuthenticated]


class MedicalVisitViewSet(viewsets.ModelViewSet):
    queryset = MedicalVisit.objects.all().order_by("-visit_date")
    serializer_class = MedicalVisitSerializer
    permission_classes = [IsAdminOrReadOnly]