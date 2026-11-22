
from django.contrib.auth.views import LoginView
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.contrib.auth.models import User
from django.contrib import messages

from accounts.forms import FirstTimePasswordForm


class VisualInspectLoginView(LoginView):
    template_name = 'login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        user = self.request.user

        if hasattr(user, 'profile'):
            role = user.profile.role

            if role == 'ADMIN':
                return reverse_lazy('admin-dashboard')
            elif role == 'ENGINEER':
                return reverse_lazy('engineer-dashboard')
            elif role == 'SUPERVISOR':
                return reverse_lazy('supervisor-dashboard')

        return reverse_lazy('login')


def first_time_password_setup(request):
    role_usernames = {
        'ENGINEER': 'inspector1',
        'ADMIN': 'chinmayi.m',
        'SUPERVISOR': 'supervisor1',
    }

    if request.method == 'POST':
        role = request.POST.get('role')
        username = role_usernames.get(role)

        if not username:
            return render(request, 'setup_password.html', {
                'error': 'Please select a valid role.',
                'form': FirstTimePasswordForm(),
            })

        user = User.objects.get(username=username)

        if user.profile.password_setup_done:
            return render(request, 'setup_password.html', {
                'error': 'Password setup has already been completed.',
                'form': FirstTimePasswordForm(),
            })

        form = FirstTimePasswordForm(request.POST)

        if form.is_valid():
            user.set_password(form.cleaned_data['new_password'])
            user.save()

            user.profile.password_setup_done = True
            user.profile.save()

            messages.success(
                request,
                'Password created successfully. Please sign in.'
            )

            return redirect('login')

        return render(request, 'setup_password.html', {
            'form': form,
            'selected_role': role,
        })

    return render(request, 'setup_password.html', {
        'form': FirstTimePasswordForm(),
    })


@login_required
def admin_dashboard(request):
    if not hasattr(request.user, 'profile'):
        return redirect('login')

    if request.user.profile.role != 'ADMIN':
        return redirect('login')

    return render(request, 'admin_dashboard.html')


@login_required
def engineer_dashboard(request):
    if not hasattr(request.user, 'profile'):
        return redirect('login')

    if request.user.profile.role != 'ENGINEER':
        return redirect('login')

    return render(request, 'inspector_dashboard.html')


@login_required
def supervisor_dashboard(request):
    if not hasattr(request.user, 'profile'):
        return redirect('login')

    if request.user.profile.role != 'SUPERVISOR':
        return redirect('login')

    return render(request, 'supervisor_dashboard.html')
