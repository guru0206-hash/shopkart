from django.shortcuts import render,redirect
from shop.forms import CustomUserForm
from .models import *
from django.contrib import messages

# Create your views here.

def home(req):
    products=Product.objects.filter(trending=1)
    return render(req,"shop/index.html",{"products":products})

def login(req):
    return render(req,"shop/login.html")


def register(req):
    form=CustomUserForm()
    if req.method=='POST':
       form=CustomUserForm(req.POST)
       if form.is_valid():
          form.save()
          messages.success(req,"Registration Success You Can Login Now...!")
          return redirect('/login')
          
    return render(req,"shop/register.html",{'form':form})

def login(req):
    return render(req,"shop/login.html")

def collections(req):
    catagory=Catagory.objects.filter(status=0)
    return render(req,"shop/collections.html",{"catagory":catagory})

def collectionsview(req,name):
    if(Catagory.objects.filter(name=name,status=0)):
        products=Product.objects.filter(category__name=name)
        return render(req,"shop/products/index.html",{"products":products,"category_name":name})
    else:
        messages.warning(req,"No Such Catagory Found")
        return redirect('collections')
    
def  product_details(req,cname,pname):
    if(Catagory.objects.filter(name=cname,status=0)):
      if(Product.objects.filter(name=pname,status=0)):
        products=Product.objects.filter(name=pname,status=0).first()
        return render(req,"shop/products/product_details.html",{"products":products})
      else:
         messages.error(req,"No Such Catagory Found")
         return redirect('collections')               

    else:
      messages.error(req,"No Such Catagory Found")
      return redirect('collections')

    


    
    
      
        
      






