from django.core.exceptions import ObjectDoesNotExist

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status

from .models import (
    Student,
    Teacher,
    Department,
    Course,
    Enrollment
)

from .serializers import (
    StudentSerializer,
    TeacherSerializer,
    DepartmentSerializer,
    CourseSerializer,
    EnrollmentSerializer
)


class StudentListView(APIView):

    def get(self, request: Request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request: Request):
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid(raise_exception=True):
            serializer.save()

            return Response({
                "status": status.HTTP_201_CREATED,
                "message": "Student successfully created",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)


class StudentView(APIView):

    def get(self, request: Request, id):
        try:
            student = Student.objects.get(id=id)

            return Response({
                "status": status.HTTP_200_OK,
                "message": "Ok",
                "data": StudentSerializer(student).data
            }, status=status.HTTP_200_OK)

        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Student not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

    def put(self, request: Request, id):
        try:
            student = Student.objects.get(id=id)

            serializer = StudentSerializer(
                student,
                data=request.data
            )

            if serializer.is_valid(raise_exception=True):
                serializer.save()

                return Response({
                    "status": status.HTTP_200_OK,
                    "message": "Student updated",
                    "data": serializer.data
                }, status=status.HTTP_200_OK)

        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Student not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request: Request, id):
        try:
            student = Student.objects.get(id=id)
            student.delete()

            return Response({
                "status": status.HTTP_204_NO_CONTENT,
                "message": "Student deleted",
                "data": None
            }, status=status.HTTP_204_NO_CONTENT)

        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Student not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)


class StudentCoursesView(APIView):

    def get(self, request: Request, id):
        enrollments = Enrollment.objects.filter(student_id=id)

        courses = CourseSerializer(
            [item.course for item in enrollments],
            many=True
        )

        return Response(courses.data, status=status.HTTP_200_OK)


class TeacherListView(APIView):

    def get(self, request: Request):
        teachers = Teacher.objects.all()
        serializer = TeacherSerializer(teachers, many=True)

        return Response(serializer.data)

    def post(self, request: Request):
        serializer = TeacherSerializer(data=request.data)

        if serializer.is_valid(raise_exception=True):
            serializer.save()

            return Response(serializer.data,
                            status=status.HTTP_201_CREATED)


class TeacherView(APIView):

    def get(self, request: Request, id):
        try:
            teacher = Teacher.objects.get(id=id)

            return Response(
                TeacherSerializer(teacher).data,
                status=status.HTTP_200_OK
            )

        except ObjectDoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request: Request, id):
        try:
            teacher = Teacher.objects.get(id=id)

            serializer = TeacherSerializer(
                teacher,
                data=request.data
            )

            if serializer.is_valid(raise_exception=True):
                serializer.save()
                return Response(serializer.data)

        except ObjectDoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request: Request, id):
        try:
            teacher = Teacher.objects.get(id=id)
            teacher.delete()

            return Response(status=status.HTTP_204_NO_CONTENT)

        except ObjectDoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)


class TeacherCoursesView(APIView):

    def get(self, request: Request, id):
        courses = Course.objects.filter(teacher_id=id)

        serializer = CourseSerializer(
            courses,
            many=True
        )

        return Response(serializer.data)


class DepartmentListView(APIView):

    def get(self, request: Request):
        departments = Department.objects.all()

        serializer = DepartmentSerializer(
            departments,
            many=True
        )

        return Response(serializer.data)

    def post(self, request: Request):
        serializer = DepartmentSerializer(
            data=request.data
        )

        if serializer.is_valid(raise_exception=True):
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )


class DepartmentView(APIView):

    def get(self, request: Request, id):
        department = Department.objects.get(id=id)

        return Response(
            DepartmentSerializer(department).data
        )

    def put(self, request: Request, id):
        department = Department.objects.get(id=id)

        serializer = DepartmentSerializer(
            department,
            data=request.data
        )

        if serializer.is_valid(raise_exception=True):
            serializer.save()

            return Response(serializer.data)

    def delete(self, request: Request, id):
        department = Department.objects.get(id=id)
        department.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)


class DepartmentTeachersView(APIView):

    def get(self, request: Request, id):
        teachers = Teacher.objects.filter(
            department_id=id
        )

        serializer = TeacherSerializer(
            teachers,
            many=True
        )

        return Response(serializer.data)


class CourseListView(APIView):

    def get(self, request: Request):
        courses = Course.objects.all()

        department = request.query_params.get(
            "department"
        )

        search = request.query_params.get(
            "search"
        )

        if department:
            courses = courses.filter(
                department_id=department
            )

        if search:
            courses = courses.filter(
                name__icontains=search
            )

        serializer = CourseSerializer(
            courses,
            many=True
        )

        return Response(serializer.data)

    def post(self, request: Request):
        serializer = CourseSerializer(
            data=request.data
        )

        if serializer.is_valid(raise_exception=True):
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )


class CourseView(APIView):

    def get(self, request: Request, id):
        course = Course.objects.get(id=id)

        return Response(
            CourseSerializer(course).data
        )

    def put(self, request: Request, id):
        course = Course.objects.get(id=id)

        serializer = CourseSerializer(
            course,
            data=request.data
        )

        if serializer.is_valid(raise_exception=True):
            serializer.save()

            return Response(serializer.data)

    def delete(self, request: Request, id):
        course = Course.objects.get(id=id)
        course.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)


class CourseStudentsView(APIView):

    def get(self, request: Request, id):
        enrollments = Enrollment.objects.filter(
            course_id=id
        )

        students = StudentSerializer(
            [item.student for item in enrollments],
            many=True
        )

        return Response(students.data)


class EnrollmentListView(APIView):

    def get(self, request: Request):
        enrollments = Enrollment.objects.all()

        serializer = EnrollmentSerializer(
            enrollments,
            many=True
        )

        return Response(serializer.data)

    def post(self, request: Request):

        student = request.data.get("student")
        course = request.data.get("course")

        exists = Enrollment.objects.filter(
            student_id=student,
            course_id=course
        ).exists()

        if exists:
            return Response(
                {
                    "message":
                    "Student already enrolled"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = EnrollmentSerializer(
            data=request.data
        )

        if serializer.is_valid(
                raise_exception=True):
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )


class EnrollmentView(APIView):

    def get(self, request: Request, id):
        enrollment = Enrollment.objects.get(id=id)

        return Response(
            EnrollmentSerializer(
                enrollment
            ).data
        )

    def put(self, request: Request, id):
        enrollment = Enrollment.objects.get(id=id)

        serializer = EnrollmentSerializer(
            enrollment,
            data=request.data
        )

        if serializer.is_valid(
                raise_exception=True):
            serializer.save()

            return Response(serializer.data)

    def patch(self, request: Request, id):
        enrollment = Enrollment.objects.get(id=id)

        serializer = EnrollmentSerializer(
            enrollment,
            data=request.data,
            partial=True
        )

        if serializer.is_valid(
                raise_exception=True):
            serializer.save()

            return Response(serializer.data)

    def delete(self, request: Request, id):
        enrollment = Enrollment.objects.get(id=id)
        enrollment.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )