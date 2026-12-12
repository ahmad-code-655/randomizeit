from django.urls import path
from . import views
app_name = 'secretmodule'
urlpatterns=[
    path('', views.secrets_page,name='secret_page'),

    path('password/', views.password_generator,name='password_generator'),
    path('otp/', views.otp_generator,name='otp_generator'),

    path('token/', views.token_generator,name='token_generator'),
    path('compare/', views.comparesecurely,name='securelycompare')
    ]
