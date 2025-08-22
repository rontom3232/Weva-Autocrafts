from django.shortcuts import render,redirect
from weva_drive import models
from django.http import HttpResponse
from django.contrib import messages
from django.core.files.storage import default_storage
from django.conf import settings
import os
def serviceprovider_dashboard(request):
    return render(request,"serviceprovider/serviceprovider.html")
def changepassword(request):
    return render(request,"serviceprovider/changepassword.html")
def logout(request):
     return render(request,"index.html")
def updatepassword(request):
    new_pass=request.POST['newpassword']
    conf_pass=request.POST['confirmpassword']
    if new_pass==conf_pass:
        uname=request.session['semail']
        log=models.Login.objects.get(user_name=uname)
        log.password=new_pass
        log.save()
        messages.success(request,"saved successfully")
        return render(request,"login/index.html")
def myprofile(request):
        dname=request.session['semail']
        details=models.Sam.objects.get(email=dname)
        context={
            'dlist':details
        }
        return render(request,"serviceprovider/myprofile.html",context)
def editprofile(request):
    uname=request.session['semail']
    sdata=models.Sam.objects.get(email=uname) 
    context={
         'slist':sdata
    }
    return render(request,'serviceprovider/editprofile.html',context)

def save_editprofile(request):
    name=request.POST['Name']
    address=request.POST['Address']
    state=request.POST['State']
    city=request.POST['City']
    phone_number=request.POST['Number']
    district = request.POST['District']
    rid=request.POST['rid']
    mdata=models.Sam.objects.get(reg_id=rid)
    mdata.name=name
    mdata.address=address
    mdata.state=state
    mdata.city=city
    mdata.phone_number=phone_number
    mdata.district=district
    mdata.save()
    messages.success(request,"saved successfully")
    return redirect("myprofile")



def projects(request):
     categ=models.Cat.objects.all()
     uname=request.session['semail']
     my_data=models.Sam.objects.get(email=uname)
     rid=my_data.reg_id
     proj1=models.Projects.objects.raw('select * from projects join cat on(projects.fk_cat_id=cat.cat_id) where fk_reg_id=%s',[rid])
     context={
          'clist':categ,
          'plist':proj1
     }
     return render(request,"serviceprovider/projects.html",context)


def save_project(request):
     proj_title=request.POST['proj_title']
     cat_id=request.POST['categ']
     uname=request.session['semail']
     if request.method == 'POST' and request.FILES['image']:
        uploaded_image = request.FILES['image']
        file_path = default_storage.save(uploaded_image.name, uploaded_image)
     my_data=models.Sam.objects.get(email=uname)
     rid=my_data.reg_id
     pr=models.Projects.objects.filter(proj_title=proj_title,fk_reg_id=rid)
     if len(pr)==0:
          proj=models.Projects(proj_title=proj_title,fk_cat_id=cat_id,fk_reg_id=rid,image_name=file_path)
          proj.save()
          messages.success(request,"saved successfully")
          return redirect("projects")

     else:
          messages.warning(request,"Project already exists!")
          return redirect("projects")

def proj_edit(request,pid):
    proj_data=models.Projects.objects.get(proj_id=pid)
    categ=models.Cat.objects.all()
    context={
         'pdata' : proj_data,
         'clist' : categ
    }
    return render(request,"serviceprovider/proj_edit.html",context)
def update_proj(request):
    pid=request.POST['prjid']
    categ=request.POST['categ']
    title=request.POST['proj_title']
    pro=models.Projects.objects.filter(proj_title=title)
    if len(pro)==0:
          pdata=models.Projects.objects.get(proj_id=pid)
          pdata.fk_cat_id=categ
          pdata.proj_title=title
          pdata.save()
          messages.success(request,"saved successfully")
          return redirect('projects')
    else:
          messages.warning(request,"Project name already exists!")
          return redirect('projects')


         

def delete_proj(request,pid):
     port_proj=models.Portfolio.objects.filter(fk_prj_id=pid)
     if len(port_proj)==0:
          proj_data=models.Projects.objects.get(proj_id=pid)
          proj_data.delete()
          return redirect('projects')
     else:
          messages.warning(request,"This project contains portfolio, so it cannot be deleted")
          return redirect('projects')

def payment(request):
     package=models.Package.objects.all()
     context={
          'packlist' : package

     }
     return render(request,'serviceprovider/payment.html',context)
def update_payment(request):
     name=request.POST['aname']
     # acc_no=request.POST['acc_no']
     card_no=request.POST['card_no']
     se_email=request.session['semail']
     rate=float(request.POST['rate'])
     package_id=request.POST['package']
     acc_deta=models.AccountDetails.objects.get(acc_name = name)
     acc_det=models.AccountDetails.objects.filter(acc_name = name,card_no = card_no)
     # return HttpResponse(acc_det)
     # if len(acc_deta) == 0:
     #      messages.warning(request,"account doesnot exist!")
     if acc_det:
          if acc_deta.balance >= rate:
                    pay_det=models.ServiceproviderPayment(fk_pack_id=package_id,se_email=se_email,amount=rate,status='paid')
                    pay_det.save()
                    sam=models.Sam.objects.get(email=se_email)
                    sam.status='paid'
                    sam.save()
                    messages.success(request,"paid successfully")
                    return redirect('payment')
          else:
               messages.warning(request,"insufficient balance")
               return redirect('payment')
     else:
          messages.warning(request,"enter correct details!")
          return redirect('payment')
     


def portfolio_view(request,pid):
     portfolio=models.Portfolio.objects.raw('select * from portfolio where fk_prj_id=%s',[pid])
     pid=pid
     context={
          'pid':pid,
          'portfolio':portfolio
     }
     return render(request,'serviceprovider/portfolio.html',context)

def add_portfolio(request):
     name=request.POST['name']
     description=request.POST['description']
     piid=request.POST['pid']
     add_p=models.Portfolio.objects.filter(p_name=name)
     if len(add_p)==0:
          add_port=models.Portfolio(p_name=name,p_desc=description,fk_prj_id=piid,status='inactive')
          add_port.save()
          messages.success(request,"saved successfully")
          return redirect("portfolio_view",pid=piid)
     else:
          messages.warning(request,"Portfolio already exists!")
          return redirect("portfolio_view",pid=piid)




def portfolio_edit(request,port_id):
     port=models.Portfolio.objects.get(portfolio_id=port_id)
     context={
          'port': port
     }
     return render(request,'serviceprovider/portfolio_edit.html',context)

def save_portfolio(request):
     port_id=request.POST['port_id']
     name=request.POST['name']
     desc=request.POST['desc']
     port=models.Portfolio.objects.get(portfolio_id=port_id)
     port.p_name=name
     port.p_desc=desc
     port.save()
     messages.success(request,"saved successfully")
     return redirect('portfolio_view',port.fk_prj_id)

def delete_portfolio(request,port_id):
     port_gal=models.Gallery.objects.filter(fk_portfolio_id=port_id)
     port=models.Portfolio.objects.get(portfolio_id=port_id)
     prj_id=port.fk_prj_id
     if len(port_gal)==0:
          port.delete()
          return redirect('portfolio_view',prj_id)
     else:
          messages.warning(request,"This portfolio has a gallery, So this cannot be deleted")
          return redirect('portfolio_view',prj_id)



def pack(request):
     pack_id=request.GET['package_id']
     package=models.Package.objects.get(package_id=pack_id)
     amount=package.rate
     return HttpResponse(amount)

def gallery(request,port_id):
     gallery=models.Gallery.objects.raw('select * from gallery where fk_portfolio_id=%s',[port_id])
     context={
          'port_id' : port_id,
          'gallery' : gallery
     }
     return render(request,'serviceprovider/gallery.html',context,)


def add_image(request):
     
     port_id=request.POST['port_id']
     
     if request.method == 'POST' and request.FILES['image']:
        uploaded_image = request.FILES['image']
        # Save the file to the media directory
        file_path = default_storage.save(uploaded_image.name, uploaded_image)
        add_image=models.Gallery(fk_portfolio_id=port_id,image_name=file_path,status='uploaded')

        add_image.save()
        messages.success(request,"saved successfully")

        # Now you can use file_path to access the saved file's location
     return redirect('gallery',port_id)

def delete_image(request,gal_id):
     img=models.Gallery.objects.get(gallery_id=gal_id)
     port_id=img.fk_portfolio_id
     file_path=os.path.join(settings.MEDIA_ROOT,img.image_name)
     if os.path.isfile(file_path):
          os.remove(file_path)

     img.delete()
     return redirect('gallery',port_id)

def gallery_changeimg(request,gallery_id):
     context={
          'gallery_id':gallery_id
     }
     return render(request,'serviceprovider/gallery_changeimg.html',context)

def update_gallery_changeimg(request):
     gallery_id=request.POST['gallery_id']
     gal=models.Gallery.objects.get(gallery_id=gallery_id)
     port_id=gal.fk_portfolio_id

     if request.method == 'POST' and request.FILES['image']:
          uploaded_image = request.FILES['image']
          file_path = default_storage.save(uploaded_image.name, uploaded_image)
          gal.image_name=file_path
          gal.save()
          messages.success(request,"saved successfully")
     return redirect('gallery',port_id)

def project_changeimg(request,proj_id):
     context={
          'proj_id':proj_id
     }
     return render(request,'serviceprovider/project_changeimg.html',context)

def update_project_changeimg(request):
     proj_id=request.POST['proj_id']
     pdata=models.Projects.objects.get(proj_id=proj_id)
     if request.method == 'POST' and request.FILES['image']:
               uploaded_image = request.FILES['image']
               file_path = default_storage.save(uploaded_image.name, uploaded_image)
               pdata.image_name=file_path
               pdata.save()
               messages.success(request,"saved successfully")
               return redirect('projects')







