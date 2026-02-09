from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('manage-skills/', views.manage_skills, name='manage_skills'),
    path('search/', views.search_skills, name='search_skills'),
    path('my-sessions/', views.my_sessions, name='my_sessions'),
    path('book-session/', views.book_session, name='book_session'),
    path('rate-teacher/', views.rate_teacher, name='rate_teacher'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('user-management/', views.user_management, name='user_management'),
    path('logout/', views.logout_view, name='logout'),
]
