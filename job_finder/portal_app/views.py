from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from portal_app.forms import *
from django.db.models import Q


def home_page(request):

    return render(request, 'home.html')

def register_page(request):
    if request.user.is_authenticated:
        return redirect('home_page')
    if request.method == 'POST':
        form_data = RegisterForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            return redirect('login_page')
    form_data = RegisterForm()
    context = {
        'form_data':form_data
    }

    return render(request, 'register.html', context)

def login_page(request):
    if request.user.is_authenticated:
        return redirect('home_page')
    if request.method == 'POST':
        form_data = LoginForm(request, request.POST)
        if form_data.is_valid():
            user = form_data.get_user()
            login(request, user)
            return redirect('home_page')
    form_data = LoginForm()
    context = {
        'form_data':form_data
    }

    return render(request, 'login.html',context)

@login_required
def logout_page(request):
    logout(request)

    return redirect('login_page')

@login_required
def profile_page(request):

    return render(request, 'profile.html')

@login_required
def profile_update(request):
    user = request.user
    if user.user_type == 'Recruiter':
        try:
            profile_info = user.recruiter_profile
        except RecruiterProfileModel.DoesNotExist:
            profile_info = None

        if request.method == 'POST':
            form_data = RecProfileUpdateForm(request.POST, request.FILES, instance = profile_info)
            if form_data.is_valid():
                data = form_data.save(commit=False)
                data.recruiter = user
                data.save()
                return redirect('profile_page')
        form_data = RecProfileUpdateForm(instance = profile_info)
    else:
        try:
            profile_info = user.seeker_profile
        except SeekerProfileModel.DoesNotExist:
            profile_info = None
        
        if request.method == 'POST':
            form_data = SeekProfileUpdateForm(request.POST, request.FILES, instance = profile_info)
            if form_data.is_valid():
                data = form_data.save(commit=False)
                data.seeker = user
                data.save()
                return redirect('profile_page')
        form_data = SeekProfileUpdateForm(instance = profile_info)

    context = {
        'form_data': form_data,
        'form_title': 'Update User Profile Info',
        'btn_name': 'Update Profile'
    }
    return render(request, 'master/base-form.html',context)


def job_list(request):
    user = request.user

    if user.is_authenticated and user.user_type == 'Recruiter':
        job_data = JobPostModel.objects.filter(posted_by=user.recruiter_profile)
    else:
        job_data = JobPostModel.objects.all()

    category_id = request.GET.get("category_id")
    if category_id:
        job_data = job_data.filter(category_id=category_id)

    q = request.GET.get("q")
    if q:
        job_data = job_data.filter(
            Q(title__icontains=q) |
            Q(job_description__icontains=q)
        )

    return render(request, 'job_list.html', {
        'job_data': job_data,
        'category': CategoryModel.objects.all()
    })


@login_required
def job_post(request):
    if request.method == 'POST':
        form_data = JobPostForm(request.POST)
        if form_data.is_valid():
            data = form_data.save(commit=False)
            data.posted_by = request.user.recruiter_profile
            data.save()
            return redirect('job_list')
        
    form_data = JobPostForm()
    context = {
        'form_data': form_data,
        'form_title': 'Add Job Post Info',
        'btn_name': 'Post Job',
        
    }
    
    return render(request, 'master/base-form.html', context)


@login_required
def edit_job(request, job_id):
    job_data = get_object_or_404(JobPostModel, id=job_id)

    if request.method == 'POST':
        form_data = JobPostForm(request.POST, instance=job_data)
        if form_data.is_valid():
            data = form_data.save(commit=False)
            data.posted_by = request.user.recruiter_profile
            data.save()
            return redirect('job_list')


    form_data = JobPostForm(instance=job_data)

    context = {
        'form_data': form_data,
        'form_title': 'Update Job Info',
        'btn_name': 'Update Job',
    }

    return render(request, 'master/base-form.html', context)


@login_required
def delete_job(request, job_id):
    get_object_or_404(JobPostModel, id=job_id).delete()

    return redirect('job_list')

@login_required
def apply_job(request, job_id):
    user = request.user
    job_data = get_object_or_404(JobPostModel, id = job_id)
    if request.method == 'POST':
        form_data = AppliedJobForm(request.POST, request.FILES)
        if form_data.is_valid():
            data = form_data.save(commit=False)
            data.applied_by = user.seeker_profile
            data.applied_job = job_data
            form_data.save()
            return redirect('job_list')
        
    form_data = AppliedJobForm()    
    context = {
        'form_data':form_data,
        'form_title':'Apply Job',
        'btn_name':'Apply now'
    }
    return render(request, 'master/base-form.html', context)


def applied_job_list(request):
    job_data = ApplyJobModel.objects.filter(applied_by = request.user.seeker_profile)
    
    context = {
        'job_data':job_data
    }
    
    return render(request,'applied_job_list.html', context)


def candidate_list(request, job_id):
    job_data = get_object_or_404(JobPostModel, id = job_id)
    candidate_data = ApplyJobModel.objects.filter(applied_job = job_data)

    context = {
        'candidate_data':candidate_data
    }
    
    return render (request,'candidate_list.html', context)
