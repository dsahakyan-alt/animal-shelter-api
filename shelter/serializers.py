from rest_framework import serializers
from .models import Species, Animal, Adopter, AdoptionRequest, MedicalVisit


class SpeciesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Species
        fields = "__all__"


class AnimalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Animal
        fields = "__all__"


class AdopterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Adopter
        fields = "__all__"


class AdoptionRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdoptionRequest
        fields = "__all__"


class MedicalVisitSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalVisit
        fields = "__all__"