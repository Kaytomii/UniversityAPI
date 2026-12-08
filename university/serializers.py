from rest_framework import serializers
from .models import (
    Student,
    Teacher,
    Department,
    Course,
    Enrollment
)


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = "__all__"


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = "__all__"


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = "__all__"


class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = "__all__"

    def validate(self, attrs):
        if Enrollment.objects.filter(
            student=attrs["student"],
            course=attrs["course"]
        ).exists():
            raise serializers.ValidationError(
                "Student is already enrolled in this course."
            )
        return attrs