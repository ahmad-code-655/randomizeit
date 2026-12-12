from django.shortcuts import render,redirect

# Create your views here.
def construction(request):
    return render(request,"randombitgenerator/construction.html")

def bitgenerator(request):
    return redirect("randombitgenerator:underconstruction")
def analysis(request):
    return redirect("randombitgenerator:underconstruction")
