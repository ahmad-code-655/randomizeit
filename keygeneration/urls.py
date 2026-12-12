from django.urls import path
from  . import views


app_name="keygeneration"
urlpatterns=[
    path("",views.keyspage,name="keyspage"),

    path('aes/', views.aes, name='aes'),
    path("aeskey/",views.aes_keygeneration,name="aes_keygeneration"),
    path("aesencrypt/",views.aes_encrypt,name="aes_encrypt"),
     path("aesdecrypt/",views.aes_decrypt,name="aes_decrypt"),
    path('diffiehellman/', views.diffie_hellman, name='diffie_hellman'),
    path('ecdh/', views.ecdh, name='ecdh'),
    path('rsa/', views.rsa, name='rsa'),
    path("rsa/generate/",views.generate_key,name="rsa_generate"),
    path("rsa/encrypt",views.encrypt_rsa,name="rsa_encrypt"),
    path("rsa/decrypt",views.decrypt_rsa,name="rsa_decrypt")

]