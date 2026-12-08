from django.contrib.auth.views import PasswordResetDoneView, PasswordResetConfirmView, PasswordResetCompleteView
from django.urls import path, reverse_lazy
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('author/<str:author_id>/', views.author_detail, name='author_detail'),
    path('add-author/', views.add_author, name='add_author'),
    path('add-quote/', views.add_quote, name='add_quote'),
    path("register/", views.register, name="register"),
    path("login/", views.user_login , name="login"),
    path('logout/', views.user_logout, name='logout'),
    path('reset-password/', views.ResetPasswordView.as_view(), name='password_reset'),
    path('reset-password/done/', PasswordResetDoneView.as_view(template_name='quotes_app/password_reset_done.html'),
         name='password_reset_done'),
    path('reset-password/confirm/<uidb64>/<token>/',PasswordResetConfirmView.as_view(
            template_name='quotes_app/password_reset_confirm.html',
            success_url=reverse_lazy('password_reset_complete')),
        name='password_reset_confirm'),
    path('reset-password/complete/',
         PasswordResetCompleteView.as_view(template_name='quotes_app/password_reset_complete.html'),
         name='password_reset_complete'),
]