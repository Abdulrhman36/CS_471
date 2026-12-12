from django.shortcuts import render
from .models import Studet, Address

# Create your views here.
def insert(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        address = Address(city= request.POST.get('address'))
        address.save()
        if name and age and address:
            student = Studet(name=name, age=int(age), address=address)
            student.save()
    S = Studet.objects.all()
    search_results = None
    if request.method == 'GET':    
        city = request.GET.get('city')
        if city:
            search_results = Studet.objects.filter(address__city=city)
    return render(request, 'usermodule/insert.html', {'message': 'Data inserted successfully!',
                                                          "student": S,
                                                          "search_results": search_results})
