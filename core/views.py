from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import DisasterType, Guide, CommunityPost, EmergencyHotline, Checklist
from .forms import (
    DisasterTypeForm,
    ChecklistForm,
    CommunityPostForm,
    ContactForm,
    GuideForm,
    EmergencyHotlineForm
)

# ---------- PAGES ----------

def home(request):
    context = {
        'total_disasters': DisasterType.objects.count(),
        'total_guides': Guide.objects.count(),
        'total_hotlines': EmergencyHotline.objects.count(),
    }
    return render(request, 'core/home.html', context)

def about(request):
    return render(request, 'core/about.html')

def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form = ContactForm()  # Reset the form after submission
        return render(request, 'core/contact.html', {'form': form, 'success': True})
    return render(request, 'core/contact.html', {'form': form})

# ---------- AUTHENTICATION ----------


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('core:home')  # or any other page after login
        else:
            messages.error(request, 'Invalid username or password')
            return redirect('core:login')  # Redirect back to the login page

    return render(request, 'registration/login.html')

def logout_view(request):
    logout(request)
    return redirect('core:login')

def signup(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        try:
            user = User.objects.create_user(username=username, email=email, password=password)
            messages.success(request, "Account created successfully!")
            return redirect('registration:login')  # Redirect to the login page after successful signup
        except Exception as e:
            messages.error(request, f"Error creating account: {str(e)}")
    return render(request, 'registration/signup.html')

# ---------- DISASTERS ----------

@login_required
def disaster_list(request):
    disasters = DisasterType.objects.all()
    return render(request, 'disaster/list.html', {'disasters': disasters})

@login_required
def disaster_create(request):
    if request.method == 'POST':
        form = DisasterTypeForm(request.POST, request.FILES)
        if form.is_valid():
            disaster = form.save(commit=False)
            disaster.created_by = request.user  # Set the current user as the creator
            disaster.save()
            messages.success(request, "Disaster created successfully!")
            return redirect('core:disaster_list')
    else:
        form = DisasterTypeForm()
    return render(request, 'disaster/create.html', {'form': form})

@login_required
def disaster_update(request, pk):
    disaster = get_object_or_404(DisasterType, pk=pk)
    if disaster.created_by != request.user:
        messages.error(request, "You don't have permission to edit this disaster.")
        return redirect('core:disaster_list')

    form = DisasterTypeForm(request.POST or None, request.FILES or None, instance=disaster)
    if form.is_valid():
        form.save()
        messages.success(request, "Disaster updated successfully!")
        return redirect('core:disaster_list')

    return render(request, 'disaster/create.html', {'form': form})


@login_required
def disaster_delete(request, pk):
    disaster = get_object_or_404(DisasterType, pk=pk)
    disaster.delete()
    messages.success(request, "Disaster deleted successfully.")
    return redirect('core:disaster_list')

# ---------- GUIDES ----------

def guide_list(request):
    disasters = DisasterType.objects.all()
    selected_disaster = request.GET.get('disaster')
    guides = Guide.objects.all()
    if selected_disaster:
        guides = guides.filter(disaster_id=selected_disaster)
    return render(request, 'guide/list.html', {
        'guides': guides,
        'disasters': disasters,
        'selected_disaster': selected_disaster,
    })

@login_required
def guide_create(request):
    if request.method == 'POST':
        form = GuideForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Guide created successfully!")
            return redirect('core:guide_list')
    else:
        form = GuideForm()
    return render(request, 'guide/create.html', {'form': form})

@login_required
def guide_update(request, pk):
    guide = get_object_or_404(Guide, pk=pk)
    form = GuideForm(request.POST or None, request.FILES or None, instance=guide)
    if form.is_valid():
        form.save()
        messages.success(request, "Guide updated successfully.")
        return redirect('core:guide_list')
    return render(request, 'guide/update.html', {'form': form, 'guide': guide})

@login_required
def guide_delete(request, pk):
    guide = get_object_or_404(Guide, pk=pk)
    guide.delete()
    messages.success(request, "Guide deleted successfully.")
    return redirect('core:guide_list')

# ---------- COMMUNITY ----------


@login_required
def community_list(request):
    posts = CommunityPost.objects.filter(approved_by_admin=True).order_by('-created_at')
    if request.method == 'POST':
        form = CommunityPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user  # Associate the post with the current user
            if not post.guide:
                post.guide = Guide.objects.first()  # Or choose another guide logic
            post.approved_by_admin = True
            post.save()
            messages.success(request, "Post created successfully.")
            return redirect('core:community_list')
    else:
        form = CommunityPostForm()
    return render(request, 'community/list.html', {'form': form, 'posts': posts})

@login_required
def community_create(request):
    form = CommunityPostForm(request.POST or None)

    if form.is_valid():
        post = form.save(commit=False)
        post.user = request.user

        # Ensure that the 'guide' field is set before saving
        if not post.guide:
            post.guide = Guide.objects.first()  # Default to the first guide

        post.approved_by_admin = True  # Automatically approve the post
        post.save()
        messages.success(request, "Post created successfully.")
        return redirect('core:community_list')

    return render(request, 'community/create.html', {'form': form})


# ---------- CHECKLIST ----------

@login_required
def checklist_list(request):
    items = Checklist.objects.filter(user=request.user).order_by('-created_at')
    form = ChecklistForm(request.POST or None)
    if form.is_valid():
        item = form.save(commit=False)
        item.user = request.user
        item.save()
        return redirect('core:checklist_list')
    return render(request, 'checklist/list.html', {'items': items, 'form': form})

def checklist_delete(request, id):
    checklist_item = get_object_or_404(Checklist, id=id)
    checklist_item.delete()
    messages.success(request, "Checklist item deleted successfully.")
    return redirect('core:checklist_list')

@login_required
def add_post(request, guide_id):
    guide = get_object_or_404(Guide, id=guide_id)

    if request.method == 'POST':
        form = CommunityPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.guide = guide  # Associate the post with the guide
            post.approved_by_admin = True  # Automatically approve the post
            post.save()
            messages.success(request, "Post added successfully!")
            return redirect('core:community_list')  # Redirect to the community list
    else:
        form = CommunityPostForm()

    return render(request, 'community/create.html', {'form': form, 'guide': guide})

@login_required
def hotline_list(request):
    hotlines = EmergencyHotline.objects.all()  # Get all hotlines from the database
    return render(request, 'hotline/list.html', {'hotlines': hotlines})

