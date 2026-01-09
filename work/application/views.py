from django.shortcuts import render,redirect
from . models import Dish
# Create your views here.

def home(request):
    return render(request,'home.html')


def result(request):
    data = Dish.objects.all()
    dictionary= {
            'name':'python',
            'color':['red','blue','green'],
            'data':data
        }
    if request.method == 'POST':
        dishname = request.POST['dishname']
        dish_desc = request.POST['dish_desc']
        dish_img = request.FILES['dish_img']
        dish_price = request.POST['dish_price']
        Dish.objects.create(name=dishname,description=dish_desc,image=dish_img,price=dish_price)
        
        return redirect('result')
    return render(request,'result.html',dictionary)



def delete_item(request,pk):
     Del = Dish.objects.get(id=pk)
    #  print('deleted ',Del.name,'  ',Del.description )
     Del.delete()
     return redirect('result')

def update_item(request,pk):
     Data = Dish.objects.get(id=pk)
     if request.method == 'POST':
        dishname = request.POST['dishname']
        dish_desc = request.POST.get('dish_desc')
        dish_img = request.FILES.get('dish_img')
        dish_price = request.POST['dish_price']
        if dishname:
            Data.name=dishname
        if dish_desc:
            Data.description =dish_desc
        if dish_img:
            Data.image = dish_img
        if dish_price:
            Data.price = dish_price

        Data.save()
        return redirect('result')
     return render(request,'updateform.html',{'i':Data})
    

from . forms import registerform,loginform
def register_page(request):
    form = registerform()
    if request.method == "POST":
        form = registerform(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    return render(request,'register.html',{'form':form})

from django.contrib.auth import login,logout
def login_page(request):
    form = loginform()
    if request.method  == "POST":
        form = loginform(request,data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect('home')
    return render(request,'login.html',{'form':form})


def logout_page(request):
    logout(request)
    return redirect('login')