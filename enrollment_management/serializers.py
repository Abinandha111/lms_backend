from rest_framework import serializers

from enrollment_management.models import Enrollment

from course_management.models import Course
from course_management.serializers import CourseSerializers

class EnrollmentSerializer(serializers.ModelSerializer):

    student = serializers.StringRelatedField(read_only=True)

    course = serializers.SerializerMethodField(read_only=True)

    class Meta:

        model = Enrollment

        fields = "__all__"

        read_only_fields = ["id","student","course","enrolled_at","created_at"]


    def get_course(self,obj):

        course_object = Course.objects.get(id=obj.course.id)

        serializer_instance = CourseSerializers(course_object)

        return serializer_instance.data

