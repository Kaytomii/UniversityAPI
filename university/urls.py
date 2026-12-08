from django.urls import path

from .views import (
    StudentListView,
    StudentView,
    StudentCoursesView,

    TeacherListView,
    TeacherView,
    TeacherCoursesView,

    DepartmentListView,
    DepartmentView,
    DepartmentTeachersView,

    CourseListView,
    CourseView,
    CourseStudentsView,

    EnrollmentListView,
    EnrollmentView
)

urlpatterns = [
    # Students
    path(
        "students/",
        StudentListView.as_view(),
        name="students-list"
    ),
    path(
        "students/<int:id>/",
        StudentView.as_view(),
        name="student-detail"
    ),
    path(
        "students/<int:id>/courses/",
        StudentCoursesView.as_view(),
        name="student-courses"
    ),

    # Teachers
    path(
        "teachers/",
        TeacherListView.as_view(),
        name="teachers-list"
    ),
    path(
        "teachers/<int:id>/",
        TeacherView.as_view(),
        name="teacher-detail"
    ),
    path(
        "teachers/<int:id>/courses/",
        TeacherCoursesView.as_view(),
        name="teacher-courses"
    ),

    # Departments
    path(
        "departments/",
        DepartmentListView.as_view(),
        name="departments-list"
    ),
    path(
        "departments/<int:id>/",
        DepartmentView.as_view(),
        name="department-detail"
    ),
    path(
        "departments/<int:id>/teachers/",
        DepartmentTeachersView.as_view(),
        name="department-teachers"
    ),

    # Courses
    path(
        "courses/",
        CourseListView.as_view(),
        name="courses-list"
    ),
    path(
        "courses/<int:id>/",
        CourseView.as_view(),
        name="course-detail"
    ),
    path(
        "courses/<int:id>/students/",
        CourseStudentsView.as_view(),
        name="course-students"
    ),

    # Enrollments
    path(
        "enrollments/",
        EnrollmentListView.as_view(),
        name="enrollments-list"
    ),
    path(
        "enrollments/<int:id>/",
        EnrollmentView.as_view(),
        name="enrollment-detail"
    ),
]