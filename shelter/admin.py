from django.contrib import admin
from .models import Species, Animal, Adopter, AdoptionRequest, MedicalVisit

admin.site.register(Species)
admin.site.register(Animal)
admin.site.register(Adopter)
admin.site.register(AdoptionRequest)
admin.site.register(MedicalVisit)
