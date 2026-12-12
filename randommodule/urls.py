from django.urls import path
from . import views
urlpatterns = [
    path("", views.homepage,name="home"),
    path("random/",views.randompage,name="randommodule"),
    
    path('random/integer/', views.random_integer, name='random_integer'),
    path('random/float/', views.random_float, name='random_float'),
    path('random/choice/', views.random_choice, name='random_choice'),

    path('random/shuffle/', views.random_shuffle, name='random_shuffle'),
    path("comparison/",views.compare,name="modulecompare"),
    path("generatevalues/",views.random_comparison,name="generatevalues")

]
