from rest_framework import serializers
from .models import TeacherProfile, StudentProfile, ParentProfile, Class, Subject

class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = '__all__'

class ClassSerializer(serializers.ModelSerializer):
    subjects = SubjectSerializer(many=True, read_only=True)

    class Meta:
        model = Class
        fields = '__all__'

class TeacherProfileSerializer(serializers.ModelSerializer):
    subjects_handled = serializers.PrimaryKeyRelatedField(many=True, queryset=Subject.objects.all())
    classes_assigned = serializers.PrimaryKeyRelatedField(many=True, queryset=Class.objects.all())

    class Meta:
        model = TeacherProfile
        fields = '__all__'

class StudentProfileSerializer(serializers.ModelSerializer):
    guardians = serializers.PrimaryKeyRelatedField(many=True, queryset=ParentProfile.objects.all(), required=False)

    class Meta:
        model = StudentProfile
        fields = '__all__'

class ParentProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParentProfile
        fields = '__all__'
