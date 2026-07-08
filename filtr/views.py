from django.shortcuts import render
from django.http import JsonResponse
from .models import Filter

def items_list(request):
    category = request.GET.get('category')
    qs = Filter.objects.all()

    if category:
        qs = qs.filter(category=category)

    data = [
        {
            "id": item.id,
            "name": item.name,
            "price": str(item.price),
            "category": item.category,
        }
        for item in qs
    ]

    return JsonResponse(data, safe=False)