from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import random
import secrets
# Create your views here.
def homepage(request):
    return render(request,"randommodule/homepage.html")
def randompage(request):
    return render(request,"randommodule/randompage.html")
def random_integer(request):
    if request.method=="GET":
        return render(request,"randommodule/randomint.html")
    if request.method=="POST":
        data=request.POST
        seed=data.get("seed")
        min=int(data.get("min"))
        max=int(data.get("max"))
        if seed:
            random.seed(int(seed))
        number=random.randint(min,max)
        return JsonResponse({"number":number})
def random_float(request):
    if request.method=="GET":
        return render(request,"randommodule/randomfloat.html")
    elif request.method=="POST":
        data=request.POST
        seed=data.get("seed")
        min=float(data.get("min"))
        max=float(data.get("max"))
        if seed:
            random.seed(int(seed))
        number=round(random.uniform(min,max),2)
        return JsonResponse({"number":number})
def random_choice(request):
    if request.method=="GET":
        return render(request,"randommodule/randomchoice.html")
    elif request.method=="POST":

        data=request.POST
        print(data)
        chioce=data.get("sample_size")
        if chioce:
            chioce=int(chioce)
        else:
            chioce=1
        elements=data.getlist("elements")
        print(elements)
        selectedelement=random.sample(elements,chioce)
        return JsonResponse({"selected":selectedelement})

def random_shuffle(request):
    suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    ranks = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]
    cards=[]
    for suit in suits:
        for rank in ranks:
            cards.append(f"{rank} of {suit}")
    if request.method=="GET":
        
        return render(request,"randommodule/randomshuffle.html",context={"cards":cards})
    elif request.method=="POST":
        random.shuffle(cards)
        return JsonResponse({"cards":cards})
def compare(request):
    return render(request,"randommodule/modulecomparison.html")




@require_POST
def random_comparison(request):

    module = request.POST.get("module")

    if module == "random":
        print("heloo")

        try:
            seed = int(request.POST.get("seed", 42))

        except (ValueError, TypeError):
            return JsonResponse(
                {"error": "Invalid seed"},
                status=400
            )

        generator = random.Random(seed)

        values = [
            generator.randint(1, 100)
            for _ in range(5)
        ]
        print(values)

        return JsonResponse({
            "module": "random",
            "values": values
        })

    elif module == "secrets":

        try:
            count = int(request.POST.get("count", 5))
        except (ValueError, TypeError):
            return JsonResponse(
                {"error": "Invalid count"},
                status=400
            )

        if not 1 <= count <= 20:
            return JsonResponse(
                {"error": "Count must be between 1 and 20"},
                status=400
            )

        values = [
            secrets.randbelow(100) + 1
            for _ in range(count)
        ]

        return JsonResponse({
            "module": "secrets",
            "values": values
        })

    return JsonResponse(
        {"error": "Invalid module"},
        status=400
    )
