from django.db import models

from django.core.validators import MinValueValidator, MaxValueValidator

from accounts.models import User

from course_management.models import Course

# Create your models here.

class Review(models.Model):
    
    student = models.ForeignKey(User,on_delete=models.CASCADE,related_name="review")
    
    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name="review")
    
    message = models.TextField()
    
    rating = models.PositiveSmallIntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["student","course"],
                name="unique_review_student_course"
            )
        ]
        
    def __str__(self):
        return f"{self.student} - {self.course} review"