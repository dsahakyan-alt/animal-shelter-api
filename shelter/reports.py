from django.db.models import Count
from django.db.models.functions import ExtractMonth
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import AdoptionRequest


class AdoptionRequestsMonthlyReport(APIView):
    """
    Zwraca liczbę zgłoszeń adopcji w każdym miesiącu.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        year = request.query_params.get("year")
        if not year:
            return Response({"error": "Provide ?year=YYYY"}, status=400)

        try:
            year_int = int(year)
        except ValueError:
            return Response({"error": "year must be a number, e.g. 2026"}, status=400)

        qs = (
            AdoptionRequest.objects
            .filter(requested_at__year=year_int)
            .annotate(month=ExtractMonth("requested_at"))
            .values("month")
            .annotate(count=Count("id"))
            .order_by("month")
        )

        return Response(list(qs))