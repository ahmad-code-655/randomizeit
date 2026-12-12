from django.shortcuts import render
from django.http import JsonResponse
import string
import secrets
# Create your views here.
def secrets_page(request):
    return render(request,"secretmodule/secretpage.html")
def password_generator(request):
    if request.method=="GET":
        return render(request,"secretmodule/passwordgenerator.html")
    if request.method=="POST":
        secret=secrets.SystemRandom()
        
        
        data=request.POST
        print(data)
        length=int(data.get("length",16))
        lowercase=data.get("lowercase",None)
        uppercase=data.get("uppercase",None)
        numbers=data.get("numbers",None)
        symbols=data.get("symbols",None)
        characters=""
        password=[]
        if lowercase:
            characters+=string.ascii_lowercase
            print(characters)
            password.append(secrets.choice(string.ascii_lowercase))
        if uppercase:
            characters+=string.ascii_uppercase
            password.append(secrets.choice(string.ascii_uppercase))
        if symbols:
            characters+=string.punctuation
            password.append(secrets.choice(string.punctuation))
        if numbers:
            characters+=string.digits
            password.append(secrets.choice(string.digits))
        print(characters)
        for i in range(length-len(password)):
            password.append(secrets.choice(list(characters)))
        print(password)
        secret.shuffle(password)
        print(password)
        generated_password="".join(password)
        return JsonResponse({"password":generated_password})


        

        
def otp_generator(request):
    if request.method=="GET":
        return render(request,"secretmodule/otpgenerator.html")
    if request.method=="POST":
        data=request.POST
        length=int(data.get("length"))
        otp=[]
        for i in range(length):
            otp.append(secrets.choice(list(string.digits)))
        secrets.SystemRandom().shuffle(otp)
        final="".join(otp)
        return JsonResponse({"otp":final})
def token_generator(request):
    if request.method=="GET":
        return render(request,"secretmodule/tokengenerator.html")
    if request.method=="POST":
        data=request.POST
        info=data.getlist("type")[0]
        if info=="urlsafe":
            token=secrets.token_urlsafe()
        else:
            length=int(info)
            token=secrets.token_hex(nbytes=length)
        
        return JsonResponse({"value":token})
        
def comparesecurely(request):
    if request.method=="GET":
        return render(request,"secretmodule/compare.html")
    if request.method=="POST":
        data=request.POST
        firstinput=data.get("value1")
        secondinput=data.get("value2")
        print(firstinput)
        status=secrets.compare_digest(firstinput,secondinput)
        message= "Inputs Match" if status else "No Match"
        return JsonResponse({"match":status,"message":message})