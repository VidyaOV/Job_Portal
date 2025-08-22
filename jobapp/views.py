from django.shortcuts import render,redirect,get_object_or_404
from . models import *
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from datetime import date



# Create your views here.

def home(request):
    return render(request,'index.html')

#the login page for the job seeker
def jobseeker_login(request):
    if request.user.is_authenticated:
        return redirect("/")
    else:
        if request.method == "POST":
            username = request.POST['username']
            password = request.POST['password']
            user = authenticate(username=username, password=password)

            if user is not None:
                user1 = Jobseeker.objects.get(user=user)
                if user1.type == "applicant":
                    login(request, user)
                    return redirect("/jobseeker_homepage")
            else:
                thank = True
                return render(request, "jobseekerlogin.html", {"thank":thank})
    return render(request, "jobseekerlogin.html")




def jobseeker_signup(request):
    if request.method == "POST":
        username = request.POST.get('email', '')  # Use .get() to avoid KeyError
        first_name = request.POST.get('first_name', '')
        last_name = request.POST.get('last_name', '')
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')
        email = request.POST.get('email', '') 
        phone = request.POST.get('phone', '')
        gender = request.POST.get('gender', '')
        image = request.FILES.get('image')  # Use .get() to prevent KeyError

        # Password validation
        if password1 != password2:
            messages.error(request, "Passwords do not match.")
            return redirect('/jobseekersignup')
        
        # Check if username (email) already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Email is already registered.")
            return redirect('/jobseekersignup')

        # Create User and Jobseeker safely
        try:
            user = User.objects.create_user(
                first_name=first_name,
                last_name=last_name,
                username=username,
                email=email,
                password=password1
            )
            user.save()

            Jobseeker.objects.create(
                user=user,
                phone=phone,
                gender=gender,
                image=image,
                type="applicant"
            )

            messages.success(request, "Registration successful! Please log in.")
            return redirect('/jobseekerlogin/')  # Better to redirect after successful registration

        except Exception as e:
            messages.error(request, f"Error during signup: {str(e)}")
            return redirect('/jobseekersignup')

    return render(request, "jobseeker_signup.html")

def Logout(request):
    logout(request)
    return redirect('/')

def jobseeker_homepage(request):
    if not request.user.is_authenticated:
        return redirect('/jobseekerlogin/')
    applicant = Jobseeker.objects.get(user=request.user)
    print(f"Email in Database: {applicant.user.email}")
    if request.method=="POST":   
        email = request.POST['email']
        first_name=request.POST['first_name']
        last_name=request.POST['last_name']
        phone = request.POST['phone']
        gender = request.POST['gender']

        applicant.user.email = email
        applicant.user.first_name = first_name
        applicant.user.last_name = last_name
        applicant.phone = phone
        applicant.gender = gender
        applicant.save()
        applicant.user.save()

        try:
            image = request.FILES['image']
            applicant.image = image
            applicant.save()
        except:
            pass
        alert = True
        return render(request, "jobseeker_homepage.html", {'alert':alert})
    return render(request, "jobseeker_homepage.html", {'applicant':applicant})


# def employer_signup(request):
#     if request.method=="POST":   
#         username = request.POST['username']
#         email = request.POST['email']
#         first_name=request.POST['first_name']
#         last_name=request.POST['last_name']
#         password1 = request.POST['password1']
#         password2 = request.POST['password2']
#         phone = request.POST['phone']
#         gender = request.POST['gender']
#         image = request.FILES['image']
#         company_name = request.POST['company_name']

#         if password1 != password2:
#             messages.error(request, "Passwords do not match.")
#             return redirect('/signup')
        
#         user = User.objects.create_user(first_name=first_name, last_name=last_name, email=email, username=username, password=password1)
#         company = Employer.objects.create(user=user, phone=phone, gender=gender, image=image, company_name=company_name, type="company", status="pending")
#         user.save()
#         company.save()
#         return render(request, "employer_login.html")
#     return render(request, "employer_signup.html")

def employer_signup(request):
    if request.method == "POST":
        username = request.POST.get('username', '')
        email = request.POST.get('email', '')
        first_name = request.POST.get('first_name', '')
        last_name = request.POST.get('last_name', '')
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')
        phone = request.POST.get('phone', '')
        gender = request.POST.get('gender', '')
        image = request.FILES.get('image')  # Safe file retrieval
        company_name = request.POST.get('company_name', '')

        # Password mismatch validation
        if password1 != password2:
            messages.error(request, "Passwords do not match.")
            return redirect('/signup')

        # Creating the user and employer profile
        user = User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            email=email,
            username=username,
            password=password1
        )
        
        company = Employer.objects.create(
            user=user,
            phone=phone,
            gender=gender,
            image=image,  
            company_name=company_name,
            type="company",
            status="pending"
        )

        user.save()
        company.save()

        messages.success(request, "Account created successfully! Please log in.")
        return redirect('/employer_login')
    
    return render(request, "employer_signup.html")


def employer_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username, password=password)

        if user is not None:
            user1 = Employer.objects.get(user=user)
        #STATUS SHOULD BE CHNGED LTER AFTER ADDING ADMIN FEATURES
            if user1.type == "company" and user1.status != "pending":
                login(request, user)
                return redirect("/employer_homepage")
            # if user1.type == "company" :
            #     login(request, user)
            #     return redirect("/employer_homepage")
            
        else:
            alert = True
            return render(request, "employer_login.html", {"alert":alert})
    return render(request, "employer_login.html")

def employer_homepage(request):
    if not request.user.is_authenticated:
        return redirect("/employer_login")
    company = Employer.objects.get(user=request.user)
   
    if request.method == "POST":
        email = request.POST.get('email', '')  # Safer way to fetch data
        first_name = request.POST.get('first_name', '')
        last_name = request.POST.get('last_name', '')
        phone = request.POST.get('phone', '')
        gender = request.POST.get('gender', '')

        company.user.email = email
        company.user.first_name = first_name
        company.user.last_name = last_name
        company.phone = phone
        company.gender = gender
        company.save()
        company.user.save()

        try:
            image = request.FILES['image']
            company.image = image
            company.save()
        except:
            pass
        alert = True
        return render(request, "employer_homepage.html", {'alert':alert})
    return render(request, "employer_homepage.html", {'company':company})


def all_jobs(request):
    jobs = Job.objects.all().order_by('-start_date')
    applicant = Jobseeker.objects.get(user=request.user)
    apply = Application.objects.filter(applicant=applicant)
    locations = Job.objects.values_list('location', flat=True).distinct()
    categories = Job.objects.values_list('category', flat=True).distinct()
    companies = Job.objects.values_list('company__company_name', flat=True).distinct()
    data = []
    for i in apply:
        data.append(i.job.id)
    return render(request, "all_jobs.html", {'jobs':jobs, 'data':data,'locations': locations,'categories': categories,'companies': companies,})

def job_search(request):
    # Retrieve the search parameters from the GET request.
    company = request.GET.get("company", "")
    category = request.GET.get("category", "")
    location = request.GET.get("location", "")
    
    # Start with all jobs.
    jobs = Job.objects.all()
    
    # Apply filters if a search value is provided.
    if company:
        jobs = jobs.filter(company__company_name__icontains=company)
    if category:
        jobs = jobs.filter(category__icontains=category)
    if location:
        jobs = jobs.filter(location__icontains=location)
    
    # Render the filtered jobs in your template.
    return render(request, "filtered_jobs.html", {"jobs": jobs})

# def all_jobs(request):
#     jobs = Job.objects.all().order_by('-start_date')
#     applicant = Jobseeker.objects.get(user=request.user)
#     apply = Application.objects.filter(applicant=applicant)
#     locations = Job.objects.values_list('location', flat=True).distinct()
#     categories = Job.objects.values_list('category', flat=True).distinct()
#     companies = Job.objects.values_list('company', flat=True).distinct()
#     data = []
#     for i in apply:
#         data.append(i.job.id)
#     return render(request, "all_jobs.html", {'jobs':jobs, 'data':data,})




def add_job(request):
    if not request.user.is_authenticated:
        return redirect("/employer_login")

    if request.method == "POST":
        title = request.POST['job_title']
        start_date = request.POST['start_date']
        end_date = request.POST['end_date']
        salary = request.POST['salary']
        experience = request.POST['experience']
        location = request.POST['location']
        skills = request.POST['skills']
        description = request.POST['description']
        category = request.POST['category']  # Added category field

        user = request.user
        company = Employer.objects.get(user=user)

        # Creating the job object with the new 'category' field
        job = Job.objects.create(
            company=company,
            title=title,
            start_date=start_date,
            end_date=end_date,
            salary=salary,
            image=company.image,
            experience=experience,
            location=location,
            skills=skills,
            description=description,
            category=category,  # Saving category in the model
            creation_date=date.today()
        )

        job.save()
        alert = True
        return render(request, "add_job.html", {'alert': alert})

    return render(request, "add_job.html")


def job_list(request):
    if not request.user.is_authenticated:
        return redirect("/employer_login")
    companies = Employer.objects.get(user=request.user)
    jobs = Job.objects.filter(company=companies)
    return render(request, "job_list.html", {'jobs':jobs})

def delete_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)  # Fetch job or return 404
    job.delete()
    messages.success(request, "Job deleted successfully.")  # Success message
    return redirect("job_list")

# def all_applicants(request):
#     company = Employer.objects.get(user=request.user)
#     application = Application.objects.filter(company=company)
#     return render(request, "all_applicants.html", {'application':application})

def job_detail(request, myid):
    job = Job.objects.get(id=myid)
    return render(request, "job_detail.html", {'job':job})

def job_apply(request, myid):
    if not request.user.is_authenticated:
        return redirect("/user_login")

    applicant = Jobseeker.objects.get(user=request.user)
    job = Job.objects.get(id=myid)
    date1 = date.today()

    if job.end_date < date1:
        return render(request, "job_apply.html", {"closed": "True"})
    
    elif job.start_date > date1:
        return render(request, "job_apply.html", {"notopen": "True"})

    if request.method == "POST":
        resume = request.FILES.get("resume")
        if resume:
            Application.objects.create(job=job, company=job.company, applicant=applicant, resume=resume, apply_date=date.today())
            return render(request, "job_apply.html", {"alert": "True"})
    
    return render(request, "job_apply.html", {"job": job})


# def job_apply(request, myid):
#     if not request.user.is_authenticated:
#         return redirect("/user_login")
#     applicant = Jobseeker.objects.get(user=request.user)
#     job = Job.objects.get(id=myid)
#     date1 = date.today()
#     if job.end_date < date1:
#         closed=True
#         return render(request, "job_apply.html", {'closed':closed})
#     elif job.start_date > date1:
#         notopen=True
#         return render(request, "job_apply.html", {'notopen':notopen})
#     else:
#         if request.method == "POST":
#             resume = request.FILES['resume']
#             Application.objects.create(job=job, company=job.company, applicant=applicant, resume=resume, apply_date=date.today())
#             alert=True
#             return render(request, "job_apply.html", {'alert':alert})
#     return render(request, "job_apply.html", {'job':job})


def edit_job(request, myid):
    if not request.user.is_authenticated:
        return redirect("/employer_login")
    job = Job.objects.get(id=myid)
    if request.method == "POST":
        title = request.POST['job_title']
        start_date = request.POST['start_date']
        end_date = request.POST['end_date']
        salary = request.POST['salary']
        experience = request.POST['experience']
        location = request.POST['location']
        skills = request.POST['skills']
        description = request.POST['description']
        category = request.POST['category']

        job.title = title
        job.salary = salary
        job.experience = experience
        job.location = location
        job.skills = skills
        job.description = description
        job.category = category

        job.save()
        if start_date:
            job.start_date = start_date
            job.save()
        if end_date:
            job.end_date = end_date
            job.save()
        alert = True
        return render(request, "edit_job.html", {'alert':alert})
    return render(request, "edit_job.html", {'job':job})



def all_applicants(request):
    company = Employer.objects.get(user=request.user)
    application = Application.objects.filter(company=company)
    return render(request, "all_applicants.html", {'application':application})


def admin_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username, password=password)

        # if user.is_superuser:
        #     login(request, user)
        #     return redirect("/all_companies")
        # else:
        #     alert = True
        #     return render(request, "admin_login.html", {"alert":alert})
        if user is not None:   # check if authentication worked
            if user.is_superuser:
                login(request, user)
                return redirect("/all_companies")
            else:
                alert = "You are not authorized to access admin login."
                return render(request, "admin_login.html", {"alert": alert})
        else:
            alert = "Invalid username or password."
            return render(request, "admin_login.html", {"alert": alert})

    return render(request, "admin_login.html")


def all_companies(request):
    if not request.user.is_authenticated:
        return redirect("/admin_login")
    companies = Employer.objects.all()
    return render(request, "all_companies.html", {'companies':companies})


def view_applicants(request):
    if not request.user.is_authenticated:
        return redirect("/admin_login")
    applicants = Jobseeker.objects.all()
    return render(request, "view_applicants.html", {'applicants':applicants})


def delete_applicant(request, myid):
    if not request.user.is_authenticated:
        return redirect("/admin_login")
    applicant = User.objects.filter(id=myid)
    applicant.delete()
    return redirect("/view_applicants")

def pending_companies(request):
    if not request.user.is_authenticated:
        return redirect("/admin_login")
    companies = Employer.objects.filter(status="pending")
    return render(request, "pending_companies.html", {'companies':companies})

def change_status(request, myid):
    if not request.user.is_authenticated:
        return redirect("/admin_login")
    company = Employer.objects.get(id=myid)
    if request.method == "POST":
        status = request.POST['status']
        company.status=status
        company.save()
        alert = True
        return render(request, "change_status.html", {'alert':alert})
    return render(request, "change_status.html", {'company':company})

def accepted_companies(request):
    if not request.user.is_authenticated:
        return redirect("/admin_login")
    companies = Employer.objects.filter(status="Accepted")
    return render(request, "accepted_companies.html", {'companies':companies})

def rejected_companies(request):
    if not request.user.is_authenticated:
        return redirect("/admin_login")
    companies = Employer.objects.filter(status="Rejected")
    return render(request, "rejected_companies.html", {'companies':companies})

def delete_company(request, myid):
    if not request.user.is_authenticated:
        return redirect("/admin_login")
    company = User.objects.filter(id=myid)
    company.delete()
    return redirect("/all_companies")
    

