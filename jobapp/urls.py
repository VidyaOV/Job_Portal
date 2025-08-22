from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path("jobseekerlogin/", views.jobseeker_login, name="jobseeker_login"),
    path("jobseekersignup/", views.jobseeker_signup, name="jobseeker_signup"),
    path("jobseeker_homepage/", views.jobseeker_homepage, name="jobseeker_homepage"),
    path("all_jobs/", views.all_jobs, name="all_jobs"),
    path("job_detail/<int:myid>/", views.job_detail, name="job_detail"),
    path("job_apply/<int:myid>/", views.job_apply, name="job_apply"),

    path("logout/", views.Logout, name="logout"),

    path("employer_signup/", views.employer_signup, name="employer_signup"),
    path("employer_login/", views.employer_login, name="employer_login"),
    path("employer_homepage/", views.employer_homepage, name="employer_homepage"),
    path("add_job/", views.add_job, name="add_job"),
    path("job_list/", views.job_list, name="job_list"),
    path("job_search/", views.job_search, name="job_search"),
    path("edit_job/<int:myid>/", views.edit_job, name="edit_job"),
    path("delete_job/<int:job_id>/", views.delete_job, name="delete_job"),
    path("all_applicants/", views.all_applicants, name="all_applicants"),

    path("admin_login/", views.admin_login, name="admin_login"),
    path("all_companies/", views.all_companies, name="all_companies"),
    path("view_applicants/", views.view_applicants, name="view_applicants"),
    path("delete_applicant/<int:myid>/", views.delete_applicant, name="delete_applicant"),
    path("pending_companies/", views.pending_companies, name="pending_companies"),
    path("change_status/<int:myid>/", views.change_status, name="change_status"),
    path("accepted_companies/", views.accepted_companies, name="accepted_companies"),
    path("rejected_companies/", views.rejected_companies, name="rejected_companies"),
    path("delete_company/<int:myid>/", views.delete_company, name="delete_company"),

]