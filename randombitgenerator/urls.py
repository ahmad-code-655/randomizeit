from django.urls import path
from . import views
app_name="randombitgenerator"
urlpatterns=[
    path("bitgenerator/",views.bitgenerator,name="nrbgdrbg"),
    path("analysis/",views.analysis,name="analysis"),
    path("construction/",views.construction,name="underconstruction")
]