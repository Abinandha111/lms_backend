from django.shortcuts import render,get_object_or_404

# Create your views here.
from rest_framework.generics import ListAPIView,CreateAPIView
from rest_framework import authentication,permissions

from enrollment_management.serializers import EnrollmentSerializer
from enrollment_management.models import Enrollment

from course_management.models import Course

class EnrollmentListView(ListAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]


    serializer_class = EnrollmentSerializer

    def get_queryset(self):
        return Enrollment.objects.filter(student=self.request.user)


class EnrollmentCreateView(CreateAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    serializer_class = EnrollmentSerializer

    def perform_create(self, serializer):
        course_id = self.kwargs.get("pk")

        course_object = get_object_or_404(Course,id=course_id)

        serializer.save(student=self.request.user,course=course_object)