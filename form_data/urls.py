from django.urls import path
from .views import FormSubmissionListCreateAPIView

urlpatterns = [
    path('forms/', FormSubmissionListCreateAPIView.as_view(), name='form-list-create'),
]