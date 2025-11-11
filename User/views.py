from django.shortcuts import render,redirect
from User.models import *
from Guest.models import *
from datetime import datetime
from django.db.models import Q
from django.core.files.storage import default_storage
import os
import shutil
from django.http import FileResponse, HttpResponse,JsonResponse
from django.shortcuts import render, get_object_or_404
from django.http import FileResponse

from django.core.files.storage import default_storage
from django.conf import settings
import random
from cryptography.fernet import Fernet
import uuid

from mimetypes import guess_type
from django.core.files.storage import default_storage
from django.shortcuts import render
import os
from User.encryption_utils import encrypt_file
import os
from .crypto_utils import (
    generate_key,
    encrypt_text,
    decrypt_text,
    encrypt_file,
    decrypt_file,
    encrypt_folder,
    decrypt_folder,
)


from django.core.files.storage import FileSystemStorage
from .steganography import encode_text_in_image, decode_text_from_image

def Homepage(request):
    return render(request,"User/Homepage.html")

def Myprofile(request):
    data=tbl_user.objects.get(id=request.session['uid'])
    return render(request,"User/MyProfile.html",{'user':data}) 

def Editprofile(request):
    data=tbl_user.objects.get(id=request.session['uid'])
    if request.method=='POST':
        uname=request.POST.get('txt_name')
        uemail=request.POST.get('txt_email')
        uaddress=request.POST.get('txt_address')
        data.user_name=uname
        data.user_email=uemail
        data.user_address=uaddress
        data.save()
        return redirect("User:Myprofile")
    else:
        return render(request,"User/Editprofile.html",{'user':data}) 

def Changepassword(request):
    data=tbl_user.objects.get(id=request.session['uid'])
    dbpass=data.user_password
    if request.method=='POST':
        oldpass=request.POST.get('txt_cpass')
        newpass=request.POST.get('txt_npass')
        confirmpass=request.POST.get('txt_cnpass')
        if dbpass==oldpass:
            if newpass==confirmpass:
                data.user_password=newpass
                data.save()
                return render(request,"User/Changepassword.html",{'msg1':"Password Updated"})
            else:
                return render(request,"User/Changepassword.html",{'msg':"Password Does Not Match"})
        else:
            return render(request,"User/Changepassword.html",{'msg':"Incorrect Current Password"})
    else:
        return render(request,"User/Changepassword.html")

def complaint(request):
    data=tbl_complaint.objects.filter(user_id=request.session['uid'])
    if request.method=='POST':
        userid=tbl_user.objects.get(id=request.session['uid'])
        tname=request.POST.get('txt_title')
        content=request.POST.get('txt_complaint')

        tbl_complaint.objects.create(complaint_title=tname,complaint_content=content,user_id=userid)
        return redirect("User:complaint")
    else:
        return render(request,"User/Complaint.html",{'user':data})

def deletecomplaint(request, complaint_id):
    # Get and delete the complaint if it belongs to the current user
    complaint = tbl_complaint.objects.get(id=complaint_id, user_id=request.session['uid'])
    complaint.delete()
    return redirect("User:complaint")

def feedback(request):
    data=tbl_feedback.objects.all()
    if request.method=='POST':
        fname=request.POST.get('txt_feedback')
        tbl_feedback.objects.create(feedback_content=fname)
        return redirect("User:feedback")
    else:
        return render(request,"User/Feedback.html",{'data':data})
         



#encryption======================================================================================

# def encrypt_file_view(request):
#     """Encrypt an uploaded file and move it to Assets/EncryptedFiles with a unique name."""
#     if request.method == "POST" and request.FILES.get("file") and request.POST.get("key"):
#         file = request.FILES["file"]
#         key = request.POST["key"]
        
#         # Save the uploaded file temporarily
#         file_path = default_storage.save(file.name, file)
#         full_file_path = os.path.join(settings.MEDIA_ROOT, file_path)
        
#         # Encrypt the file and move it to Assets/EncryptedFiles with a unique name
#         encrypted_file_path = encrypt_file(full_file_path, key)
        
#         # Store the encrypted file path in the database
#         tbl_encryptiondata.objects.create(
#             encryptiondata_file=os.path.relpath(encrypted_file_path, settings.MEDIA_ROOT),
#             user_id=tbl_user.objects.get(id=request.session['uid'])
#         )
        
#         return render(
#             request,
#             "User/Encrypt_file.html",
#             {"encrypted_file": os.path.basename(encrypted_file_path), "key": key},
#         )
#     return render(
#         request, "User/Encrypt_file.html", {"error": "File and key are required for encryption."}
#     )



# def decrypt_file_view(request):
#     """Decrypt an uploaded encrypted file and return it for download."""
#     if request.method == "POST" and request.FILES.get("file") and request.POST.get("key"):
#         file = request.FILES["file"]
#         key = request.POST["key"]

#         # Save uploaded file temporarily
#         file_path = default_storage.save(file.name, file)

#         try:
#             decrypted_file_path = decrypt_file(file_path, key)

#             # Open the decrypted file to send as download
#             file_handle = open(decrypted_file_path, 'rb')
#             response = FileResponse(file_handle, as_attachment=True, filename=os.path.basename(decrypted_file_path))
#             return response

#         except Exception as e:
#             return render(
#                 request,
#                 "User/Decrypt_file.html",
#                 {"error": f"Decryption failed: {str(e)}"},
#             )

#     return render(
#         request,
#         "User/Decrypt_file.html",
#         {"error": "File and key are required for decryption."}
#     )


def generate_key_view(request):
    """Generate a secure encryption key and display it on the page."""
    key = generate_key()
    return render(request,"User/Encrypt_text.html", {"generated_key": key})   

def generate_key_see(request):
    """Generate a secure encryption key and display it on the page."""
    key = generate_key()
    return render(request,"User/Encrypt_file.html", {"generated_key": key})  

def generate_key_show(request):
    """Generate a secure encryption key and display it on the page."""
    key = generate_key()
    return render(request,"User/Encrypt_folder.html", {"generated_key": key})

def encrypt_view(request):
    """Encrypt the input text."""
    if request.method == "POST":
        text = request.POST.get("text")
        key = request.POST.get("key")
        if not text or not key:
            return render(
                request, "User/Encrypt_text.html", {"error": "Text and Key are required!"}
            )
        try:
            encrypted_text = encrypt_text(text, key)
            tbl_encryptiondata.objects.create(encryptiondata_text=encrypted_text,user_id=tbl_user.objects.get(id=request.session['uid']))

            return render(
                request,
                "User/Encrypt_text.html",
                {"encrypted_text": encrypted_text, "key": key},
            )
        except ValueError as e:

            return render(request, "User/Encrypt_text.html", {"error": str(e)})        
    return render(request, "User/Encrypt_text.html")  

def decrypt_view(request):
    """Decrypt the encrypted text."""
    if request.method == "POST":
        encrypted_text = request.POST.get("encrypted_text")
        key = request.POST.get("key")
        if not encrypted_text or not key:
            return render(
                request, "User/Encrypt_text.html", {"error": "Encrypted Text and Key are required!"}
            )
        try:
            decrypted_text = decrypt_text(encrypted_text, key)
            return render(
                request,
                "User/Decrypt_text.html",
                {"decrypted_text": decrypted_text, "key": key},
            )
        except ValueError as e:
            return render(request, "User/Decrypt_text.html", {"error": str(e)})
    return render(request, "User/Decrypt_text.html")   





def encrypt_folder_view(request):
    """Encrypt an uploaded folder and move it to Assets/EncryptedFiles with a unique name."""
    if request.method == "POST" and request.FILES.getlist("files") and request.POST.get("key"):
        files = request.FILES.getlist("files")
        key = request.POST["key"]

        # Create a temporary folder to store uploaded files
        temp_folder = os.path.join(settings.MEDIA_ROOT, "temp_folder")
        os.makedirs(temp_folder, exist_ok=True)

        try:
            # Save uploaded files to the temporary folder
            for file in files:
                relative_path = file.name
                file_path = os.path.join(temp_folder, relative_path)
                os.makedirs(os.path.dirname(file_path), exist_ok=True)
                with open(file_path, "wb+") as destination:
                    for chunk in file.chunks():
                        destination.write(chunk)

            # Encrypt the folder and move it to Assets/EncryptedFiles with a unique name
            encrypted_folder_path = encrypt_folder(temp_folder, key)
            
            # Store the encrypted folder path in the database
            encrypted_folder_name = os.path.relpath(encrypted_folder_path, settings.MEDIA_ROOT)
            tbl_encryptiondata.objects.create(
                encryptiondata_file=encrypted_folder_name,
                user_id=tbl_user.objects.get(id=request.session['uid'])
            )

            download_url = default_storage.url(encrypted_folder_name)
            return render(
                request,
                "User/Encrypt_folder.html",
                {
                    "encrypted_folder": os.path.basename(encrypted_folder_path),
                    "download_url": download_url,
                    "key": key,
                },
            )
        finally:
            # Clean up the temporary folder
            shutil.rmtree(temp_folder, ignore_errors=True)

    return render(
        request, "User/Encrypt_folder.html", {"error": "Files and key are required for folder encryption."}
    )

def decrypt_folder_view(request):
    """Decrypt an uploaded encrypted folder."""
    if request.method == "POST" and request.FILES.getlist("files") and request.POST.get("key"):
        files = request.FILES.getlist("files")
        key = request.POST["key"]

        # Create a temporary folder to store uploaded files
        temp_folder = os.path.join(settings.MEDIA_ROOT, "temp_folder_encrypted")
        os.makedirs(temp_folder, exist_ok=True)

        try:
            # Save uploaded files to the temporary folder while preserving directory structure
            for file in files:
                # Extract the relative path from the file name
                relative_path = file.name
                file_path = os.path.join(temp_folder, relative_path)

                # Ensure the directory structure exists
                os.makedirs(os.path.dirname(file_path), exist_ok=True)

                # Save the file
                with open(file_path, "wb+") as destination:
                    for chunk in file.chunks():
                        destination.write(chunk)

            # Decrypt the folder
            decrypted_folder_path = decrypt_folder(temp_folder, key)

            # Provide a download link for the decrypted folder
            decrypted_folder_name = os.path.basename(decrypted_folder_path)
            download_url = default_storage.url(decrypted_folder_name)

            return render(
                request,
                "User/Decrypt_folder.html",
                {
                    "decrypted_folder": decrypted_folder_name,
                    "download_url": download_url,
                    "key": key,
                },
            )
        finally:
            # Clean up the temporary folder
            shutil.rmtree(temp_folder, ignore_errors=True)

    return render(
        request, "User/Decrypt_folder.html", {"error": "Files and key are required for folder decryption."}
    )    

def steganographyEncode(request):
    if request.method == 'POST' and request.FILES.get('image'):
        image = request.FILES['image']
        message = request.POST.get('message', '')

        if not message.strip():
            return render(request, 'User/steganographyEncode.html', {'error': 'Please enter a message to encode.'})

        fs = FileSystemStorage()
        filename = fs.save(image.name, image)
        uploaded_file_path = fs.path(filename)
        output_filename = f"encoded_{filename}"
        output_path = fs.path(output_filename)

        try:
            encode_text_in_image(uploaded_file_path, message, output_path)
            return render(request, 'User/steganographyEncode.html', {
                'download_url': fs.url(output_filename),
                'action': 'encoded'
            })
        except ValueError as e:
            return render(request, 'User/steganographyEncode.html', {'error': f"Encoding failed: {str(e)}"})
        except Exception as e:
            return render(request, 'User/steganographyEncode.html', {'error': f"Unexpected error: {str(e)}"})

    return render(request, 'User/steganographyEncode.html')


def steganographyDecode(request):
    if request.method == 'POST' and request.FILES.get('image'):
        image = request.FILES['image']
        fs = FileSystemStorage()
        filename = fs.save(image.name, image)
        uploaded_file_path = fs.path(filename)

        try:
            message = decode_text_from_image(uploaded_file_path)
            if not message.strip():
                raise ValueError("No hidden message found or invalid format.")

            return render(request, 'User/steganographyEncode.html', {
                'message': message,
                'action': 'decoded'
            })
        except Exception as e:
            return render(request, 'User/steganographyEncode.html', {
                'error': f"Decoding failed: {str(e)}"
            })

    return render(request, 'User/steganographyEncode.html')


def viewdata(request):
    data=tbl_encryptiondata.objects.filter(user_id=request.session['uid'])
    return render(request,'User/steganographyEncode.html',{'data':data})     

#==========================================================================================

import os
import mimetypes
from django.conf import settings
from django.shortcuts import render
from .models import tbl_encryptiondata, tbl_user


def viewencryptedtext(request):
    data=tbl_encryptiondata.objects.filter(user_id=request.session['uid'],encryptiondata_text__isnull=False)
    return render(request,'User/viewencryptedtext.html',{'data':data})    

def viewtext(request,id):
    data=tbl_encryptiondata.objects.get(id=id)
    if request.method == "POST":
        encrypted_text = request.POST.get("encrypted_text")
        key = request.POST.get("key")
        decrypted_text = decrypt_text(encrypted_text, key)
        print(decrypted_text)
        data.encryptiondata_text=decrypted_text
        data.encryptiondata_status=1
        data.save()
        return redirect("User:viewencryptedtext")
    else:
        return render(request,'User/Viewtext.html',{'data':data})

def upload_and_encrypt(request):
    if request.method == "POST":
        uploaded_file = request.FILES["file"]
        encryption_key = request.POST.get("encryption_key")  # ✅ get key from form

        if not encryption_key:
            return render(request, "upload.html", {"error": "Please generate or enter a key."})

        cipher = Fernet(encryption_key.encode())

        # Make sure directories exist
        upload_dir = os.path.join(settings.MEDIA_ROOT, "uploads")
        encrypted_dir = os.path.join(settings.MEDIA_ROOT, "encrypted")
        os.makedirs(upload_dir, exist_ok=True)
        os.makedirs(encrypted_dir, exist_ok=True)

        # Save original temporarily
        original_path = os.path.join(upload_dir, uploaded_file.name)
        with open(original_path, "wb+") as f:
            for chunk in uploaded_file.chunks():
                f.write(chunk)

        # Encrypt file
        with open(original_path, "rb") as f:
            data = f.read()
        encrypted_data = cipher.encrypt(data)

        encrypted_path = os.path.join(encrypted_dir, uploaded_file.name + ".enc")
        with open(encrypted_path, "wb") as f:
            f.write(encrypted_data)

        # Save DB record
        tbl_encryptionfile.objects.create(
            encryptionfile_file=os.path.relpath(encrypted_path, settings.MEDIA_ROOT),
            user=tbl_user.objects.get(id=request.session['uid'])
        )

        return redirect("User:view_encrypted_files")

    return render(request, "User/upload.html")


def view_encrypted_files(request):
    files = tbl_encryptionfile.objects.all()

    for f in files:
        if f.decrypted_file:
            url = f.decrypted_file.url.lower()
            if url.endswith(".pdf"):
                f.filetype = "pdf"
            elif url.endswith((".jpg", ".jpeg", ".png", ".gif")):
                f.filetype = "image"
            else:
                f.filetype = "other"
        else:
            f.filetype = None

    return render(request, "User/encrypted_files.html", {"files": files})


from django.http import FileResponse
from User.encryption_utils import decrypt_file

from django.http import FileResponse
from User.encryption_utils import decrypt_file_with_key
import os
#ith
def decrypt_with_key(request, file_id):
    file_obj = tbl_encryptionfile.objects.get(id=file_id, user=tbl_user.objects.get(id=request.session['uid']))

    if request.method == "POST":
        key = request.POST.get("encryption_key")
        if not key:
            return render(request, "User/decrypt.html", {"file": file_obj, "error": "Key is required!"})

        encrypted_path = file_obj.encryptionfile_file.path
        decrypted_name = os.path.basename(encrypted_path).replace(".enc", "")
        decrypted_path = os.path.join(settings.MEDIA_ROOT, "decrypted_files", decrypted_name)

        os.makedirs(os.path.dirname(decrypted_path), exist_ok=True)

        try:
            decrypt_file_with_key(encrypted_path, decrypted_path, key)
        except Exception as e:
            return render(request, "User/decrypt.html", {"file": file_obj, "error": f"Invalid key: {e}"})

        # Save decrypted file path in DB
        relative_path = os.path.relpath(decrypted_path, settings.MEDIA_ROOT)
        file_obj.decrypted_file.name = relative_path
        file_obj.encryptionfile_status = 1
        file_obj.save()

        return redirect("User:view_encrypted_files")

    return render(request, "User/decrypt.html", {"file": file_obj})



def generate_key_view(request):
    """Return a new encryption key (Base64 32-byte)."""
    key = Fernet.generate_key().decode()
    return JsonResponse({"key": key})

def logout(request):
    del request.session['uid']
    return redirect('Guest:index')

def alldata(request):
    data=tbl_encryptiondata.objects.filter(user_id=request.session['uid'])
    return render(request, "User/decrypt.html", {"data": data})

