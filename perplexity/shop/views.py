from django.shortcuts import render,redirect
from shop.forms import CustomUserForm
from .models import *
from django.contrib import messages

# Create your views here.

def home(req):
    user=User.objects.all
    products=Product.objects.filter(trending=1)
    return render(req,"shop/index.html",{"products":products})

# def logout_page(req):
#     if req.user.is_authenticate:
#       logout(req)
#       messages.success(req,"Logged Out Successfully")
#     return redirect("/")

# def login_page(req):
#     if req.method=='POST':
#         name=req.POST.get('username')
#         pwd=req.POST.get('password')
#         user=authenticate(req,username=name,password=pwd)
#         if user is not None:
#            login(req,user)
#            messages.success(req,"Logged in Successfully")
#            return redirect("/")
#         else:
#            messages.error(req,"Invalid User Name or Password")
#            return redirect("/login")
#     return render(req,"shop/login.html")


def register(req):
    form=CustomUserForm()
    if req.method=='POST':
       form=CustomUserForm(req.POST)
       if form.is_valid():
          form.save()
          messages.success(req,"Registration Successfully direct into collections ...!")
          return redirect('/collections')
    return render(req,"shop/register.html",{'form':form})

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

    


    
    
      
        
      






