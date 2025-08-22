from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path('cust_dashboard', views.cust_dashboard, name="cust_dashboard"),
    path('ch_password/',views.ch_password,name='ch_password'),
    path('change_password/',views.change_password,name='change_password'),
    path('profile',views.profile,name='profile'),
    path('edit',views.edit,name='edit'),
       path('edits',views.edits,name='edits'),
path('service_provider_category',views.service_provider_category,name='service_provider_category'),
 path('ser_pro_cat',views.ser_pro_cat,name='ser_pro_cat'),
 path('ser_prov',views.ser_prov,name='ser_prov'),
 path('ser_prov_profile/<int:rid>',views.ser_prov_profile,name='ser_prov_profile'),
 path('portfolio/<int:pid>',views.portfolio,name='portfolio'),
  path('projects_search/',views.projects_search,name='projects_search'),
 path('ser_pro_projects/<int:rid>',views.ser_pro_projects,name='ser_pro_projects'),
 path('portfolio_search',views.portfolio_search,name='portfolio_search'),
 path('view_portfolio/<int:rid>',views.view_portfolio,name='view_portfolio'),
path('gallery_view<int:pid>',views.gallery_view,name='gallery_view'),
path('proj_view',views.proj_view,name='proj_view'),


]
