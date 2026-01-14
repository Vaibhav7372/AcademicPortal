from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth.views import LoginView, LogoutView

from students import views
from students.views import dashboard_router, student_dashboard, teacher_dashboard


urlpatterns = [
    path('admin/', admin.site.urls),

    # API urls
    path("api/", include("students.urls")),

    # Public pages
    path('', views.index, name='index'),
    path('student_form/', views.student_form, name='student_form'),
    path('update_student/<int:id>/', views.update_student, name='update_student'),
    path('delete_student/<int:id>/', views.delete_student, name='delete_student'),

    # Auth
    path("login/", LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),

    # Dashboards
    path("dashboard/", dashboard_router, name="dashboard"),
    path("student/dashboard/", student_dashboard, name="student_dashboard"),
    path("teacher/dashboard/", teacher_dashboard, name="teacher_dashboard"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
