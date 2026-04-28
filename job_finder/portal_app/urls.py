from django.urls import path
from portal_app.views import *

urlpatterns = [
    path('', home_page, name='home_page'),
    path('login/', login_page, name='login_page'),
    path('register/', register_page, name='register_page'),
    path('logout/', logout_page, name='logout_page'),
    
    path('profile/', profile_page, name='profile_page'),
    path('profile_update/', profile_update, name='profile_update'),
    
    path('job_list/', job_list, name='job_list'),
    path('job_post/', job_post, name='job_post'),
    path('edit_job/<int:job_id>/', edit_job, name='edit_job'),
    path('delete_job/<int:job_id>/', delete_job, name='delete_job'),
    path('apply_job/<int:job_id>/', apply_job, name='apply_job'),
    path('applied_job_list', applied_job_list, name='applied_job_list'),
    path('candidate_list/<int:job_id>', candidate_list, name='candidate_list'),


]
