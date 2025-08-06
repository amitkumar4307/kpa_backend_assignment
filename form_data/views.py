from django.shortcuts import render

# Create your views here.
from rest_framework import generics, status
from rest_framework.response import Response
from .models import FormSubmission
from .serializers import FormSubmissionSerializer

class FormSubmissionListCreateAPIView(generics.ListCreateAPIView):
    queryset = FormSubmission.objects.all().order_by('-created_at')
    serializer_class = FormSubmissionSerializer

    def post(self, request, *args, **kwargs):
        serializer = FormSubmissionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
