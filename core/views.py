from django.shortcuts import redirect

def home_redirect(request):
    from catalog.views import home_view
    return home_view(request)