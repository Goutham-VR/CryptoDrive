from django.urls import path
from Admin import views
app_name="Admin"
urlpatterns = [
    path('Admin_Register/',views.admin,name="Register"),

    path('District/',views.district,name="district"),
    path('Deletedis/<int:did>',views.Deletedis,name="Deletedis"),
    path('Editdis/<int:eid>',views.Editdis,name="Editdis"),
   
    path('Place/',views.place,name="place"),
    path('Deleteplace/<int:pid>',views.Deleteplace,name="Deleteplace"),
    path('Editplace/<int:eid>',views.Editplace,name="Editplace"),

    path('Viewuser/',views.Viewuser,name="Viewuser"),

    path('ViewComplaint/',views.viewcomplaint,name="Viewcomplaint"),
    path('Replay/<int:id>',views.replay,name="replay"), 

    path('Viewreplay/',views.viewreplay,name="viewreplay"),
    path('Viewfeedback/',views.viewfeedback,name="viewfeedback"),
    path('Homepage/',views.homepage,name="homepage"),


  

    



    

]