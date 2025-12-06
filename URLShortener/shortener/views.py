from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import URL
from .serializers import URLSerializer
from django.shortcuts import redirect, get_object_or_404

# Create your views here.

@api_view(['POST'])
def create_short_url(request):
    serializer = URLSerializer(data=request.data)
    if serializer.is_valid():
        url = serializer.save()
        host = request.get_host()
        short_url = f"http://{host}/{url.short_code}"
        return Response({'short_url': short_url}, status=201)
    return Response(serializer.errors, status=400)

def redirect_url(request, code):
    entry = get_object_or_404(URL, short_code=code)
    entry.clicks += 1
    entry.save()
    return redirect(entry.original_url)