from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import USERS,TASK

# Create your views here.

def loginPageResponse(request):
    return render(request,'./login.html')

def RegisterPageResponse(request):
    return render(request,'./register.html')

def ListPageResponse(request):

    if request.method == 'POST':
        Username=request.POST['uname']
        Password=request.POST['password']
        ConfirmPassword=request.POST['confirmpassword']

        if Password != ConfirmPassword:
            return HttpResponse("Password does not match")

        if USERS.objects.filter(NAME=Username).exists():
            return HttpResponse("Username already exists. Please choose another username.")

        # insert data into model
        obj=USERS()
        obj.NAME=Username
        obj.PASSWORD=Password
        obj.CONFIRMPASSWORD=ConfirmPassword
        obj.save()

        request.session['username'] = Username

        return redirect('/list')
    
    Username=request.session.get('username')

    if Username:    
        user=USERS.objects.get(NAME=Username)
        search=request.GET.get('search','')
        tasks=TASK.objects.filter(USER=user,TITLE__icontains=search)
        Incomplete_count=tasks.filter(COMPLETE=False).count()

        return render(request,'./list.html',context={'name':Username,'tasks':tasks,'incomplete_count':Incomplete_count})
    
    return render(request,'./login.html') 
   
def UserLoginResponse(request):

    Name=request.POST['name']
    Password=request.POST['password']

    try:
        getdata=USERS.objects.get(NAME=Name,PASSWORD=Password)
        # print("User found:", getdata.NAME)
        Username=getdata.NAME
        
        request.session['username']=Username


        if Username:    
            user=USERS.objects.get(NAME=Username)
            search=request.GET.get('search','')
            tasks=TASK.objects.filter(USER=user,TITLE__icontains=search)
            Incomplete_count=tasks.filter(COMPLETE=False).count()
        
            return render(request,'./list.html',context={'name':Username,'tasks':tasks,'incomplete_count':Incomplete_count})

    except USERS.DoesNotExist:
        return HttpResponse("User not found")
    except Exception as err:
        return HttpResponse(err)
        


def TaskPageResponse(request):
    Username=request.session.get('username')

    if not Username:
        return render(request,'./login.html')

    user=USERS.objects.get(NAME=Username)

    if request.method=='POST':

        Title=request.POST['title']
        Description=request.POST['description']
        Complete=request.POST.get('complete')=='on'

        obj=TASK()
        obj.USER=user
        obj.TITLE=Title
        obj.DESCRIPTION=Description
        obj.COMPLETE=Complete
        obj.save()

        return redirect('/list')

    return render(request,'./task.html',context={'name':Username})

def UpdatePageResponse(request,id):
    Username=request.session.get('username')

    if not Username:
        return render(request,'./login.html')

    user=USERS.objects.get(NAME=Username)

    tasks = get_object_or_404(TASK,id=id,USER=user)

    if request.method=='POST':
        tasks.TITLE=request.POST.get('title',tasks.TITLE)
        tasks.DESCRIPTION=request.POST.get('description',tasks.DESCRIPTION)
        tasks.COMPLETE=request.POST.get('complete')=='on'

        tasks.save()

        return redirect('/list')
    
    return render(request,'./update.html',context={'name':Username,'tasks':tasks})


def DeletePageResponse(request,id):
    Username=request.session.get('username')

    if not Username:
        return render(request,'./login.html')

    user=USERS.objects.get(NAME=Username)

    tasks=get_object_or_404(TASK,id=id,USER=user)

    if request.method=='POST':
        tasks.delete()
        return redirect('/list')
    
    return render(request,'./delete.html',context={'name':Username,'tasks':tasks})