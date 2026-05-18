from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.core.exceptions import PermissionDenied
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView, UpdateView

from .decorators import role_required
from .forms import LoginForm, UserProfileForm
from .models import User
from .roles import Role


class UserLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = LoginForm
    redirect_authenticated_user = True


class UserLogoutView(LogoutView):
    next_page = reverse_lazy("accounts:login")


class ProfileView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = UserProfileForm
    template_name = "accounts/profile.html"
    success_url = reverse_lazy("accounts:profile")

    def get_object(self, queryset=None):
        return self.request.user


@method_decorator(role_required(Role.SUPER_ADMIN, Role.CITY_ADMIN), name="dispatch")
class UserManagementView(LoginRequiredMixin, TemplateView):
    """Super admin / city admin user overview."""

    template_name = "accounts/user_management.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        qs = User.objects.select_related("city").order_by("-created_at")
        if self.request.user.role == Role.CITY_ADMIN and self.request.user.city_id:
            qs = qs.filter(city=self.request.user.city)
        context["users"] = qs
        return context
