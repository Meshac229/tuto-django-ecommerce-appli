from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def index(request):
    #name = 'proxidev'
    name = None
    first_name = 'shadrac'
    last_name = 'DIMON'
    name = first_name + ' ' + last_name
    return render(request,'index.html', {'name_key': name})
#    return HttpResponse('Hello world')
