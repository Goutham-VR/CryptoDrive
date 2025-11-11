from django.shortcuts import render,redirect
from Guest.models import *
def UserReg(request):
    district = tbl_district.objects.all()
    if request.method=="POST":
          name=request.POST.get("txt_name")
          email=request.POST.get("txt_email")
          contact=request.POST.get("txt_contact")
          address=request.POST.get("txt_address")
          password=request.POST.get("pswd_password")
          photo=request.FILES.get("file_photo")
          place=tbl_place.objects.get(id=request.POST.get("slct_place"))

          tbl_user.objects.create(user_name=name,user_email=email,user_contact=contact,user_address=address,user_password=password,user_photo=photo,place=place)
          
          return redirect("Guest:index")
    else:
        return render(request,"Guest/UserRegistration.html",{'drop':district})


def ajaxplace(request):
    place=tbl_place.objects.filter(district=request.GET.get("did"))
    return render(request,'Guest/AjaxPlace.html',{'place':place})        

def Login(request):
    if request.method=='POST':
        email=request.POST.get('txt_email')
        password=request.POST.get('pswd_password')
        admincount=tbl_admin.objects.filter(admin_email=email,admin_password=password).count()
        usercount=tbl_user.objects.filter(user_email=email,user_password=password).count()

        if admincount>0:
            admindata=tbl_admin.objects.get(admin_email=email,admin_password=password)
            request.session['aid']=admindata.id
            return redirect('Admin:viewfeedback')
        elif usercount>0:
            userdata=tbl_user.objects.get(user_email=email,user_password=password)
            request.session['uid']=userdata.id
            return redirect('User:Homepage')     
        else:
            return render(request,"Guest/Login.html",{'msg':"Invalid Data"})
    else:
        return render(request,"Guest/Login.html")

def index(request):
    return render(request,"Guest/Index.html")


            
    


