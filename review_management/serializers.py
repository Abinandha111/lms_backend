from rest_framework import serializers

from review_management.models import Review

class ReviewSerializer(serializers.ModelSerializer):
    
    student = serializers.StringRelatedField(read_only=True)
    
    course = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        
        model = Review
        
        fields = "__all__"
        
        read_only_fields = ["id","student","course","created_at","updated_at"]
        