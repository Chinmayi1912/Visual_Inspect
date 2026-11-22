
from django.urls import path

from inspections.views import (
    InspectionUploadView,
    SupervisorInspectionListView,
    SupervisorInspectionDetailView,
    SupervisorInspectionReviewView,
    EngineerInspectionHistoryView,
    EngineerNormalImagesPDFView,
)

urlpatterns = [
    path(
        "upload/",
        InspectionUploadView.as_view(),
        name="inspection-upload",
    ),
    path(
        "supervisor/",
        SupervisorInspectionListView.as_view(),
        name="supervisor-inspections",
    ),
    path(
        "supervisor/<int:pk>/",
        SupervisorInspectionDetailView.as_view(),
        name="supervisor-inspection-detail",
    ),
    path(
        "supervisor/<int:pk>/review/",
        SupervisorInspectionReviewView.as_view(),
        name="supervisor-inspection-review",
    ),
    path(
        "my-history/",
        EngineerInspectionHistoryView.as_view(),
        name="engineer-inspection-history",
    ),
    path(
        "<int:pk>/normal-pdf/",
        EngineerNormalImagesPDFView.as_view(),
        name="inspection-normal-pdf",
    ),
]
