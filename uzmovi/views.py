from django.shortcuts import render

def navigation(request):
    return render(request, "navigation.html")

def footer(request):
    return render(request, "footer.html")

