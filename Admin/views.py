from django.shortcuts import render,redirect
from Admin.models import *
from User.models import *
def admin(request):
     admin = tbl_admin.objects.all()
     if request.method=="POST":
          name=request.POST.get("txt_nme")
          email=request.POST.get("txt_eml")
          password=request.POST.get("txt_password")
          tbl_admin.objects.create(admin_name=name,admin_email=email,admin_password=password)
          return redirect("Admin:Register")
     else:
          return render(request,"Admin/Admin_Registration.html",{'admin':admin})
     
def district(request):
     dis=tbl_district.objects.all()
     if request.method=="POST":
          name=request.POST.get("txt_dst")
          tbl_district.objects.create(district_name=name)
          return redirect("Admin:district")
     else:
          return render(request,"Admin/District.html",{'district':dis})
                

def Deletedis(request,did):
     tbl_district.objects.get(id=did).delete()
     return redirect("Admin:district")

def Editdis(request,eid):
     dis=tbl_district.objects.all()
     edit=tbl_district.objects.get(id=eid)
     if request.method=="POST":
          district=request.POST.get("txt_dst")
          edit.district_name=district
          edit.save()
          return redirect("Admin:district")
     else:
          return render(request,'Admin/District.html',{'data':edit,'district':dis})




def place(request):
     dis=tbl_district.objects.all()
     plc=tbl_place.objects.all()
     if request.method=="POST":
          place=request.POST.get("txt_place")
          districtid=tbl_district.objects.get(id=request.POST.get("slct_district"))
          
          tbl_place.objects.create(place_name=place,district=districtid)
          return redirect("Admin:place")
     else:
          return render(request,'Admin/Place.html',{'disdata':dis,'place':plc})

def Deleteplace(request,pid):
     tbl_place.objects.get(id=pid).delete()
     return redirect("Admin:place")

def Editplace(request,eid):
     plc=tbl_place.objects.all()
     edit=tbl_place.objects.get(id=eid)
     dis=tbl_district.objects.all()
     if request.method=="POST":
          place=request.POST.get("txt_place")
          edit.place_name=place
          edit.save()
          return redirect("Admin:place")
     else:
          return render(request,'Admin/Place.html',{'data':edit,'place':plc,'disdata':dis})

def Viewuser(request):
     data=tbl_user.objects.all()
     return render(request,'Admin/ViewUser.html',{'data':data})   

def replay(request,id):
     data=tbl_complaint.objects.get(id=id)
     if request.method=='POST':
          rname=request.POST.get('txt_replay')
          data.complaint_replay=rname
          data.save()
          return redirect("Admin:Viewcomplaint")
     else:
          return render(request,'Admin/Replay.html') 


def viewcomplaint(request):
     data=tbl_complaint.objects.all()
     return render(request,'Admin/Viewcomplaint.html',{'data':data}) 


def viewreplay(request):
     data=tbl_complaint.objects.all()
     return render(request,'Admin/Viewreplay.html',{'data':data}) 


def viewfeedback(request):
     data=tbl_feedback.objects.all()
     return render(request,'Admin/Viewfeedback.html',{'data':data}) 

def homepage(request):
     return render(request,'Admin/Homepage.html') 






               
          



