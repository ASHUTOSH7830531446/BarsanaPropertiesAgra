from django.shortcuts import render, get_object_or_404
from .models import Property

def property_list(request):
    properties = Property.objects.all().order_by('-created_at')
    return render(request, 'properties/property_list.html', {'properties': properties})

def property_detail(request, pk):
    property = get_object_or_404(Property, pk=pk)
    return render(request, 'properties/property_detail.html', {'property': property})
