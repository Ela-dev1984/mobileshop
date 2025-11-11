from django.shortcuts import HttpResponse
from .models import MobileShop


def home(request):
  mobiles = MobileShop.objects.all().order_by("price")
  mojoodi = [f"{m.name_model}-{m.price}" for m in mobiles]
  content = "<br>".join(mojoodi)
  return HttpResponse(f"<h2>{content}</h2>")
    
def search(request,name_model):
    mobiles = MobileShop.objects.filter(name_model__exact=name_model)
    natijejostejoo = [f"{m.name_model}-{m.price}" for m in mobiles]
    content = "<br>".join(natijejostejoo)
    return HttpResponse(f"<h2>{content}</h2>")