from django.urls import path
from User import views
app_name="User"
urlpatterns = [
    path('Homepage/',views.Homepage,name="Homepage"),
    path('Myprofile/',views.Myprofile,name="Myprofile"),
    path('Editprofile/',views.Editprofile,name="Editprofile"),
    path('Changepassword/',views.Changepassword,name="Changepassword"),
    path('Complaint/',views.complaint,name="complaint"),
    path('deletecomplaint/<int:complaint_id>/', views.deletecomplaint, name='deletecomplaint'),
    path('Feedback/',views.feedback,name="feedback"),
    path('logout/',views.logout,name="logout"),

    path("generate_key/",views.generate_key_view, name="generate_key"),
    path("generate_keys/",views.generate_key_see, name="generate_keys"),
    path("generate_keyes/",views.generate_key_show, name="generate_keyes"),

    path("encrypt_text/",views.encrypt_view, name="encrypt_text"),
    path("decrypt_text/",views.decrypt_view, name="decrypt_text"),
    # path("encrypt_file/",views.encrypt_file_view, name="encrypt_file"),
    # path("decrypt_file/",views.decrypt_file_view, name="decrypt_file"),
    path("encrypt_folder/",views.encrypt_folder_view, name="encrypt_folder"),
    path("decrypt_folder/",views.decrypt_folder_view, name="decrypt_folder"),


    path('steganographyEncode/', views.steganographyEncode, name='steganographyEncode'),
    path('steganographyDecode/', views.steganographyDecode, name='steganographyDecode'),
    path('Viewdata/',views.viewdata,name="viewdata"),

    path('view/',views.alldata,name="alldata"),
    path('viewencryptedtext/',views.viewencryptedtext,name="viewencryptedtext"),
    path("viewtext/<int:id>/",views.viewtext, name="viewtext"),
#=======

    path("upload/", views.upload_and_encrypt, name="upload_and_encrypt"),
    path("generate-key/", views.generate_key_view, name="generate_key"),
    path("files/", views.view_encrypted_files, name="view_encrypted_files"),
    path("decrypt/<int:file_id>/", views.decrypt_with_key, name="decrypt_with_key"),

]