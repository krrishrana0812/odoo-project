from django.shortcuts import render, redirect
from .forms import SignupForm

def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            # Add logic to create user here
            return redirect('signup_success')
    else:
        form = SignupForm()
    return render(request, 'signup.html', {'form': form})
