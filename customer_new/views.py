

# Create your views here.
# Create your views here.
from django.shortcuts import render, redirect
from weva_drive import models
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.sessions.models import Session
def cust_dashboard(request):
	return render(request,"customer_new/customer.html")
def change_password(request):
    return render(request,"customer_new/ch_pw.html")
def ch_password(request):
    new_pass=request.POST['new_pw']
    conf_pass=request.POST['c_pw']
    if new_pass==conf_pass:
        uname=request.session['semail']
        log=models.Login.objects.get(user_name=uname)
        log.password=new_pass
        log.save()
        return redirect('login')
    else:
        return redirect('change_password')
# def profile(request):
#       return render(request,"customer_new/profile.html")
def profile(request):
    email = request.session['semail']
    rlist = models.Sam.objects.get(email=email)
    context = {'rlist': rlist}
    return render(request,"customer_new/profile.html",context)

def edit(request):
    uname = request.session['semail']
    rlist = models.Sam.objects.get(email=uname)
    context = {'rlist': rlist}
    return render(request,"customer_new/editpf.html",context)


def edits(request):
    reg_id=request.POST['new_reg_id']
    name=request.POST['new_name']
    phno=request.POST['new_phno']
    address=request.POST['new_address']
    state=request.POST['new_state']
    district=request.POST['new_district']
    city=request.POST['new_city']
    data=models.Sam.objects.get(reg_id=reg_id)
    data.name=name
    data.phno=phno
    data.address=address
    data.state=state
    data.district=district
    data.city=city
    data.save()
    return redirect('profile')

def service_provider_category(request):
    categ=models.Cat.objects.all()
    context={
        'clist':categ
    }
    return render(request,"customer_new/service_provider.html",context)

def ser_prov(request):
    service=models.Sam.objects.raw("select * from sam where user_type='service_provider'")
    categ=models.Cat.objects.all()
    context={
        'slist':service,
        'clist':categ
    }
    return render(request,"customer_new/service_provider.html",context)

def ser_pro_cat(request):
    categ=models.Cat.objects.all()
    stat=request.POST['op']
    reg=models.Sam.objects.raw("SELECT * FROM sam JOIN projects ON sam.reg_id = projects.fk_reg_id JOIN cat ON projects.fk_cat_id = cat.cat_id WHERE sam.user_type = 'service_provider' AND cat.cat_id = %s GROUP BY sam.reg_id", [stat])
    context={
        'rlist':reg,
         'clist':categ
    }
    return render(request,"customer_new/service_category.html",context)

def ser_prov_profile(request,rid):
    
    reg=models.Sam.objects.get(reg_id=rid)
    
    context={
        'rlist':reg
     }
    return render(request,"customer_new/provider_details.html",context)
    # return HttpResponse(name)
def ser_pro_projects(request,rid):
    categ=models.Projects.objects.filter(fk_reg_id=rid)
    cat=models.Cat.objects.all()
    
    context={
        'clist':categ,
        'catlist':cat,
        'rid':rid
    }
    return render(request,"customer_new/servicer_pro_prj.html",context)

def projects_search(request):
    categ=models.Cat.objects.all()
    
    stat=request.POST['op']
    rid=request.POST['rid']
    reg=models.Projects.objects.raw("SELECT * FROM projects JOIN cat ON projects.fk_cat_id = cat.cat_id WHERE cat.cat_id = %s and projects.fk_reg_id=%s",[stat,rid])
    context={
        'rlist':reg,
        'catlist':categ
        
         
    }
    # return redirect('ser_pro_projects')
    return render(request,"customer_new/servicer_pro_project.html",context)



# def portfolio(request):
#     categ=models.Cat.objects.all()
#     context={
#         'clist':categ
#     }
   
#     return render(request,"customer_new/portfolio.html",context)

def portfolio(request,pid):
    port=models.Portfolio.objects.filter(fk_prj_id=pid)
    
    # rid=request.POST['mid']
    reg=models.Portfolio.objects.raw("SELECT * FROM portfolio JOIN projects ON projects.proj_id = portfolio.fk_prj_id WHERE proj_id= %s",[pid])
    context={
        'clist':port,
        'llist':reg
        
    }
   
    return render(request,"customer_new/portfolio.html",context)

def portfolio_search(request):
    categ=models.Cat.objects.all()
    context={
        'clist':categ
    }
    stat=request.POST['o']
    reg=models.Projects.objects.raw("SELECT * FROM projects JOIN cat ON projects.fk_cat_id = cat.cat_id WHERE cat.cat_id = %s", [stat])
    context={
        'rlist':reg,
         'clist':categ
    }
    return render(request,"customer_new/portfolio.html",context)

def view_portfolio(request,rid):
     reg=models.Portfolio.objects.get(portfolio_id=rid)
     pid=reg.fk_prj_id
     pro=models.Projects.objects.get(proj_id=pid)
     context = {
        'rlist': reg,
        'llist':pro
     }
     return render(request,"customer_new/port_details.html",context)
    #  return HttpResponse(pid)

def gallery_view(request,pid):
    log=models.Portfolio.objects.get(portfolio_id=pid)
    logs=models.Gallery.objects.filter(fk_portfolio_id=pid)
    # logs=models.Gallery.objects.raw("SELECT * FROM gallery JOIN portfolio ON portfolio.portfolio_id = gallery.fk_portfolio_id where portfolio.portfolio_id= %s ", [pid])
    context = {
        'rlist': log,
        'clist': logs
     }
    return render(request,"customer_new/gallery.html",context)
    # return HttpResponse(logs)

def proj_view(request):
    categ=models.Projects.objects.all()
    context={
        'clist':categ,
       
    }
    return render(request,"customer_new/project.html",context)

