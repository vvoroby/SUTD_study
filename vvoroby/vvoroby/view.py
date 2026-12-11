from django.http import HttpResponse

def hello_page(request):
    return HttpResponse("<H1>Hello, VVOROBY!</H1>")
