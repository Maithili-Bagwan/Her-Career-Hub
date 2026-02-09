from django.urls import path
from . import views
# MySite/urls.py (project level)


urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('register/', views.register, name='register'),
    path("login/", views.login_view, name="login"),
    path('logout/', views.logout_view, name='logout'),
    path('contact/', views.contact, name='contact'),
    path('forgot/', views.forgot, name='forgot'),
    # urls.py
   
    path('user_dashboard/', views.user_dashboard, name='user_dashboard'),
    path('userprofile/', views.userprofile, name='userprofile'),
    path('usermessages/', views.usermessages, name='usermessages'),
    path('usersettings/', views.usersettings, name='usersettings'),
    
    
   
    path('edit_profile/', views.edit_profile, name='edit_profile'),
    path('update_settings/', views.update_settings, name='update_settings'),
    path("userjobs/", views.userjobs, name="userjobs"),
    path("apply-job/<int:job_id>/", views.apply_job, name="apply_job"),
    path("save-job/<int:job_id>/", views.save_job, name="save_job"),
    path("admin_messages/", views.admin_messages_view, name="admin_messages"),

    
  
    
    path('admindashboard/', views.admindashboard, name='admindashboard'),
    path("manage_users/", views.manage_users, name="manage_users"),
    path("manage_jobs/", views.manage_jobs, name="manage_jobs"),
   
    path("admin_settings/", views.update_settings, name="admin_settings"),
    path("users/<int:user_id>/edit/", views.edit_profile, name="edit_profile"),
    # path("users/<int:user_id>/delete/", views.delete_user, name="delete_user"),
     path("edit-user/<int:user_id>/", views.edit_user, name="edit_user"),
    path("delete-user/<int:user_id>/", views.delete_user, name="delete_user"),
    # path("accounts/login/", views.login, name="accounts_login"),
   path("review/", views.review_page, name="review"),

 path("admin-messages/", views.admin_messages_view, name="admin_messages"),

]
