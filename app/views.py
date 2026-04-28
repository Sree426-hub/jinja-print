from django.shortcuts import render

# Create your views here.
def jinjaprint(request):
    d={'name':'Sreelakshmi','qualification':'MSc,computer science'}
    return render(request,'jinjaprint.html',context=d)