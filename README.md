# Animal Shelter REST API (Django REST Framework)

## Opis projektu

Projekt REST API dla schroniska dla zwierząt.  
Pozwala zarządzać zwierzętami, gatunkami, adopcjami i wizytami medycznymi.

Projekt został wykonany w Django REST Framework z użyciem JWT Authentication.


## Technologie

- Python
- Django
- Django REST Framework
- SimpleJWT (Token Authentication)
- GitHub

## Modele

Projekt zawiera 5 modeli:

- Species
- Animal
- Adopter
- AdoptionRequest
- MedicalVisit

## Autoryzacja (JWT)

### Logowanie
POST: /api/token/
Body:
```json
{
  "username": "AdminDAwid",
  "password": "Azr@el999"
}
Uprawnienia

Admin:

pełny dostęp (CRUD)

User:

może czytać dane

nie może tworzyć / usuwać Species, Animal, MedicalVisit
Endpointy CRUD

GET /api/species/

GET /api/animals/

GET /api/adopters/

GET /api/adoption-requests/

GET /api/medical-visits/

POST /api/species/

POST /api/animals/

Endpointy niestandardowe

/api/animals/available/

Raport adopcji miesięcznych
/api/reports/adoption-requests-monthly/?year=2026





## Uruchomienie projektu

1. Aktywuj virtual environment:

Windows:
.venv\Scripts\activate

2. Zainstaluj zależności:

pip install -r requirements.txt

3. Wykonaj migracje:

python manage.py migrate

4. Utwórz admina:

python manage.py createsuperuser

5. Uruchom serwer:

python manage.py runserver

API dostępne pod:
http://127.0.0.1:8000/api/

