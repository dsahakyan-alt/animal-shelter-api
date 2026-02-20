from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Species(models.Model):
    # np. Dog, Cat, Rabbit
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Animal(models.Model):
    class Sex(models.TextChoices):
        MALE = "M", "Male"
        FEMALE = "F", "Female"
        UNKNOWN = "U", "Unknown"

    name = models.CharField(max_length=80)
    species = models.ForeignKey(Species, on_delete=models.PROTECT, related_name="animals")
    sex = models.CharField(max_length=1, choices=Sex.choices, default=Sex.UNKNOWN)
    birth_date = models.DateField(null=True, blank=True)

    is_available = models.BooleanField(default=True)  # czy jest do adopcji
    intake_date = models.DateField(auto_now_add=True)  # kiedy trafił do schroniska

    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} ({self.species})"


class Adopter(models.Model):
    # osoba, która może adoptować
    full_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)

    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.full_name


class AdoptionRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        APPROVED = "APPROVED", "Approved"
        REJECTED = "REJECTED", "Rejected"

    animal = models.ForeignKey(Animal, on_delete=models.CASCADE, related_name="adoption_requests")
    adopter = models.ForeignKey(Adopter, on_delete=models.CASCADE, related_name="adoption_requests")

    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    requested_at = models.DateTimeField(auto_now_add=True)
    decided_at = models.DateTimeField(null=True, blank=True)

    comment = models.TextField(blank=True)

    def __str__(self):
        return f"{self.adopter} -> {self.animal} ({self.status})"


class MedicalVisit(models.Model):
    # wizyty weterynaryjne, szczepienia, kontrole
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE, related_name="medical_visits")
    visit_date = models.DateField()
    description = models.CharField(max_length=200)
    cost = models.DecimalField(max_digits=8, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.animal} - {self.visit_date}"