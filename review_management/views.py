from django.shortcuts import render,get_object_or_404

from rest_framework.generics import ListAPIView,CreateAPIView
from rest_framework import authentication,permissions

from review_management.models import Review
from review_management.serializers import ReviewSerializer

from course_management.models import Course
# Create your views here.

class ReviewListView(ListAPIView):
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    
    serializer_class = ReviewSerializer
    
    def get_queryset(self):
        return Review.objects.filter(student = self.request.user)
    
class ReviewCreateView(CreateAPIView):
    authentication_classes  = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = ReviewSerializer
    
    def perform_create(self, serializer):
        course_id = self.kwargs.get("pk")
        course_object = get_object_or_404(Course,id=course_id)
        serializer.save(student = self.request.user,course = course_object)