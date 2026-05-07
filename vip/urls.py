from django.urls import path
from .views import ay, al, ak

urlpatterns = [
    path('ay/', ay),
    path('al/', al),
    path('ak/', ak)
]