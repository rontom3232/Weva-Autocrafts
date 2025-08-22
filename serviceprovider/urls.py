from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    
    path('serviceprovider_dashboard',views.serviceprovider_dashboard,name="serviceprovider_dashboard"),
    path('changepassword',views.changepassword,name='changepassword'),
    path('updatepassword',views.updatepassword,name="updatepassword"),
    path('myprofile',views.myprofile,name="myprofile"),
    path('editprofile',views.editprofile,name='editprofile'),
    path('save_editprofile',views.save_editprofile,name='save_editprofile'),
    path('projects',views.projects,name='projects'),
    path('save_project',views.save_project,name='save_project'),
    path('proj_edit/<int:pid>',views.proj_edit,name='proj_edit'),
    path('update_proj',views.update_proj,name='update_proj'),
    path('delete_proj/<int:pid>',views.delete_proj,name='delete_proj'),
    path('payment',views.payment,name='payment'),
    path('portfolio_view/<int:pid>',views.portfolio_view,name='portfolio_view'),
    path('add_portfolio',views.add_portfolio,name='add_portfolio'),
    path('portfolio_edit/<int:port_id>',views.portfolio_edit,name='portfolio_edit'),
    path('save_portfolio',views.save_portfolio,name='save_portfolio'),
    path('delete_portfolio/<int:port_id>',views.delete_portfolio,name='delete_portfolio'),
    path('pack',views.pack,name='pack'),
    path('update_payment',views.update_payment,name='update_payment'),
    path('gallery/<int:port_id>',views.gallery,name='gallery'),
    path('add_image',views.add_image,name='add_image'),
    path('delete_image/<int:gal_id>',views.delete_image,name='delete_image'),
    path('update_gallery_changeimg',views.update_gallery_changeimg,name='update_gallery_changeimg'),
    path('gallery_changeimg/int<gallery_id>',views.gallery_changeimg,name='gallery_changeimg'),
    path('logout',views.logout,name="logout"),
    path('project_changeimg<int:proj_id>',views.project_changeimg,name='project_changeimg'),
    path('update_project_changeimg',views.update_project_changeimg,name='update_project_changeimg'),





]
