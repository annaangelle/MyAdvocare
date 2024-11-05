
# Create your views here.
from django.views import View
from django.shortcuts import render, redirect
from .models import Profile  # Adjust import according to your models
from django.contrib.auth import login
from django.shortcuts import redirect

class ProfileMedicationView(View):
    def get(self, request):
        profiles = Profile.objects.filter(user=request.user)  # Assuming you have a ForeignKey to the user in Profile
        return render(request, 'user/profile_medications.html', {'profiles': profiles})

    def post(self, request):
        selected_profile_id = request.POST.get('profile_id')
        return redirect('medication:medication-list')  # Redirect to medication list after selection

def login_view(request):
    # Your existing login logic here...

    if request.method == 'POST':
        # Perform login logic...
        if user is not None:  # Assume user is authenticated successfully
            login(request, user)
            return redirect('select-profile')  # Redirect to the profile selection page
    return render(request, 'users/login.html')  # Adjust according to your login template