from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test

from .models import Student, HomeSlider
from .forms import StudentForm

# DRF imports (only needed if API is used)
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .services.api_client import ExternalAPIClient
from .serializers import PostSerializer


# --------------------
# DASHBOARD LOGIC
# --------------------

@login_required
def dashboard_router(request):
    if request.user.groups.filter(name="Students").exists():
        return redirect("student_dashboard")

    if request.user.groups.filter(name="Teachers").exists():
        return redirect("teacher_dashboard")

    return redirect("admin:index")


def is_student(user):
    return user.groups.filter(name="Students").exists()


def is_teacher(user):
    return user.groups.filter(name="Teachers").exists()


@login_required
@user_passes_test(is_student)
def student_dashboard(request):
    student = getattr(request.user, "student", None)

    context = {
        "student": student,
    }
    return render(request, "student/dashboard.html", context)


@login_required
@user_passes_test(is_teacher)
def teacher_dashboard(request):
    students = Student.objects.all()
    return render(request, "teacher/dashboard.html", {"students": students})


# --------------------
# PAGES
# --------------------

def index(request):
    sliders = HomeSlider.objects.filter(is_active=True)
    return render(request, "index.html", {"sliders": sliders})


@login_required
def student_form(request):
    students = Student.objects.all()

    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student added successfully.")
            return redirect("student_form")
    else:
        form = StudentForm()

    return render(
        request,
        "student_form.html",
        {"form": form, "students": students},
    )


@login_required
def update_student(request, id):
    if not request.user.is_staff:
        messages.error(request, "You are not authorized to access this page.")
        return redirect("student_form")

    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student updated successfully.")
            return redirect("student_form")
    else:
        form = StudentForm(instance=student)

    return render(request, "update_student.html", {"form": form})


@login_required
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    messages.success(request, "Student deleted successfully.")
    return redirect("student_form")


def posts_page(request):
    return render(request, "posts.html")


# --------------------
# API VIEWS (OPTIONAL)
# --------------------

# client = ExternalAPIClient()
#
# class PostListCreateAPIView(APIView):
#     def get(self, request):
#         posts = client.get_users()
#         return Response(posts, status=status.HTTP_200_OK)
#
#     def post(self, request):
#         serializer = PostSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         post = client.create_post(serializer.validated_data)
#         return Response(post, status=status.HTTP_201_CREATED)
#
#
# class PostRetrieveUpdateDeleteAPIView(APIView):
#     def get(self, request, post_id):
#         post = client.get_user(post_id)
#         return Response(post, status=status.HTTP_200_OK)
#
#     def put(self, request, post_id):
#         serializer = PostSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         updated_post = client.update_post(post_id, serializer.validated_data)
#         return Response(updated_post, status=status.HTTP_200_OK)
#
#     def delete(self, request, post_id):
#         result = client.delete_post(post_id)
#         return Response(result, status=status.HTTP_204_NO_CONTENT)
