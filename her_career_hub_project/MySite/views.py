from django.utils import timezone
from datetime import timedelta
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib import messages
from MySite.models import Applied_job, Feedback, Job, Message, SavedJob, UserProfile
from MySite.templates.MySite.forms import FeedbackForm

# from .forms import FeedbackForm   # make sure your forms.py has FeedbackForm


# ------------------------
# PUBLIC PAGES
# ------------------------
def index(request):
    jobs = Job.objects.all()
    return render(request, 'MySite/index.html', {'jobs': jobs})

def about(request):
    return render(request, 'MySite/about.html')

def contact(request):
    return render(request, 'MySite/contact.html')

def forgot(request):
    return render(request, 'MySite/forgot.html')


# ------------------------
# AUTHENTICATION
# ------------------------
def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            messages.error(request, "Passwords do not match!")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken!")
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
            return redirect('register')

        # Create user
        new_user = User.objects.create_user(username=username, email=email, password=password1)
        new_user.save()
        messages.success(request, "Account created successfully!")
        return redirect('login')

    return render(request, 'MySite/register.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # 🔹 Hard-coded Admin bypass (no authenticate needed)
        if username == "Admin" and password == "admin@123":
            return redirect("admindashboard")

        # 🔹 Normal user login
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("user_dashboard")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "MySite/login.html")


def logout_view(request):
    logout(request)
    return redirect('login')


# ------------------------
# USER DASHBOARD & PROFILE
# ------------------------
@login_required
def user_dashboard(request):
    applied_count = Applied_job.objects.filter(user=request.user).count()
    saved_count = SavedJob.objects.filter(user=request.user).count()
    message_count = Message.objects.filter(user=request.user).count()
    jobs = Job.objects.all().order_by('-id') # latest 5 jobs

    return render(request, 'MySite/user_dashboard.html', {
        'applied_count': applied_count,
        'saved_count': saved_count,
        'message_count': message_count,
        'jobs': jobs,
    })


@login_required
def userprofile(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    return render(request, "MySite/userprofile.html", {"profile": profile})


@login_required
def usermessages(request):
    messages_list = Message.objects.filter(user=request.user)

    return render(request, 'MySite/usermessages.html', {
        'messages': messages_list
    })


@login_required
def usersettings(request):
    return render(request, "MySite/usersettings.html")


@login_required
def userjobs(request):
    user = request.user
    applied = Applied_job.objects.filter(user=user).values_list("job_id", flat=True)
    saved = SavedJob.objects.filter(user=user).values_list("job_id", flat=True)

    user_job_ids = list(applied) + list(saved)
    user_jobs = Job.objects.filter(id__in=user_job_ids)
    open_jobs = Job.objects.exclude(id__in=user_job_ids)

    return render(request, "MySite/userjobs.html", {
        "jobs": user_jobs,
        "open_jobs": open_jobs,
    })


@login_required
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    Applied_job.objects.get_or_create(user=request.user, job=job)
    return redirect("userjobs")


@login_required
def save_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    SavedJob.objects.get_or_create(user=request.user, job=job)
    return redirect("userjobs")


@login_required
def edit_profile(request):
    if request.method == "POST":
        user = request.user
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.email = request.POST.get('email')
        user.save()
        return redirect('userprofile')
    return render(request, 'MySite/edit_profile.html')


@login_required
def update_settings(request):
    # if request.method == "POST":
    #     request.user.profile.setting_field = request.POST.get('setting')
    #     request.user.profile.save()
    #     return redirect('admin_settings')
    # return render(request, 'MySite/admin_settings.html')
    return render(request, "MySite/admin_settings.html")

# ------------------------
# ADMIN DASHBOARD
# ------------------------
def admindashboard(request):
    labels = []
    data = []
    for i in range(7):
        day = timezone.now() - timedelta(days=i)
        count = User.objects.filter(date_joined__date=day.date()).count()
        labels.append(day.strftime("%d %b"))
        data.append(count)

    labels.reverse()
    data.reverse()

    context = {
        "total_users": User.objects.count(),
        "active_jobs": Job.objects.count(),
        "new_messages": 5,
        "reports": 2,
        "recent_users": User.objects.order_by("-date_joined")[:5],
        "chart_labels": labels,
        "chart_data": data,
    }
    return render(request, "MySite/admindashboard.html", context)


def manage_users(request):
    users = User.objects.all()
    return render(request, "MySite/manage_users.html", {"users": users})


@login_required
def manage_jobs(request):
    return render(request, "MySite/manage_jobs.html")


def is_admin(user):
    return user.is_authenticated and user.is_staff


@login_required
@user_passes_test(is_admin)
def admin_messages_view(request):
    messages_list = Message.objects.all().order_by('-timestamp')
    return render(request, "MySite/admin_messages.html", {"messages": messages_list})


# ------------------------
# FEEDBACK
# ------------------------
def feedbacklist(request):
    feedbacks = Feedback.objects.all().order_by('-created_at')
    return render(request, 'MySite/feedbacklist.html', {'feedbacks': feedbacks})


def addfeedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user
            feedback.save()
            return redirect('feedbacklist')
    else:
        form = FeedbackForm()
    return render(request, 'MySite/add_feedback.html', {'form': form})
def edit_user(request, user_id):
    # Get the user object or return 404 if not found
    user = get_object_or_404(User, id=user_id)

    if request.method == "POST":
        # Update user fields from form data
        user.username = request.POST.get("username")
        user.email = request.POST.get("email")
        user.first_name = request.POST.get("first_name")
        user.last_name = request.POST.get("last_name")
        user.save()

        # Redirect back to admin dashboard after saving
        return redirect("admindashboard")

    # Render edit form with current user data
    return render(request, "MySite/edit_user.html", {"user": user})
def delete_user(request, user_id):
    # Get the user object or return 404 if not found
    user = get_object_or_404(User, id=user_id)

    # Delete the user
    user.delete()

    # Redirect back to admin dashboard after deletion
    return redirect("admindashboard")
def admin_messages_view(request):
    messages_list = Message.objects.all().order_by('-sent_on')
    return render(request, "MySite/admin_messages.html", {"messages": messages_list})
def review_page(request):
    return render(request, "MySite/review.html")


def apply_job(request, job_id):
    job = Job.objects.get(id=job_id)
    Applied_job.objects.get_or_create(user=request.user, job=job)
    return redirect('user_dashboard')

def save_job(request, job_id):
    job = Job.objects.get(id=job_id)
    SavedJob.objects.get_or_create(user=request.user, job=job)
    return redirect('user_dashboard')
