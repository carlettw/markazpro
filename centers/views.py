from rest_framework import viewsets
from .models import Center
from .serializers import CenterSerializer

class CenterViewSet(viewsets.ModelViewSet):
    queryset = Center.objects.all()
    serializer_class = CenterSerializer