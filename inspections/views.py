
from django.db import transaction
from django.http import HttpResponse
from django.shortcuts import get_object_or_404

from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.exceptions import ValidationError

from inspections.models import Inspection
from inspections.serializers import (
    InspectionUploadSerializer,
    InspectionListSerializer,
    InspectionReviewSerializer,
)
from inspections.tasks import process_inspection
from inspections.pdf_utils import build_normal_images_pdf

from accounts.permissions import IsEngineer, IsSupervisor


class InspectionUploadView(generics.CreateAPIView):
    queryset = Inspection.objects.all()
    serializer_class = InspectionUploadSerializer
    permission_classes = [IsAuthenticated, IsEngineer]
    parser_classes = [MultiPartParser, FormParser]

    def perform_create(self, serializer):
        inspection = serializer.save()
        transaction.on_commit(
            lambda: process_inspection.delay(inspection.id)
        )


class SupervisorInspectionListView(generics.ListAPIView):
    queryset = (
        Inspection.objects
        .select_related("product", "inspector")
        .prefetch_related("images")
        .order_by("-created_at")
    )
    serializer_class = InspectionListSerializer
    permission_classes = [IsAuthenticated, IsSupervisor]


class SupervisorInspectionDetailView(generics.RetrieveAPIView):
    queryset = (
        Inspection.objects
        .select_related("product", "inspector")
        .prefetch_related("images")
    )
    serializer_class = InspectionListSerializer
    permission_classes = [IsAuthenticated, IsSupervisor]


class SupervisorInspectionReviewView(generics.UpdateAPIView):
    queryset = Inspection.objects.all()
    serializer_class = InspectionReviewSerializer
    permission_classes = [IsAuthenticated, IsSupervisor]
    http_method_names = ["patch", "options", "head"]


class EngineerInspectionHistoryView(generics.ListAPIView):
    serializer_class = InspectionListSerializer
    permission_classes = [IsAuthenticated, IsEngineer]

    def get_queryset(self):
        return (
            Inspection.objects
            .filter(inspector=self.request.user)
            .select_related("product", "inspector")
            .prefetch_related("images")
            .order_by("-created_at")
        )


class EngineerNormalImagesPDFView(APIView):
    permission_classes = [IsAuthenticated, IsEngineer]

    def get(self, request, pk):
        inspection = get_object_or_404(
            Inspection.objects.select_related("product", "inspector"),
            pk=pk,
            inspector=request.user,
        )

        try:
            pdf_buffer = build_normal_images_pdf(inspection)
        except ValueError as error:
            raise ValidationError({"detail": str(error)})

        response = HttpResponse(
            pdf_buffer.getvalue(),
            content_type="application/pdf",
        )

        response["Content-Disposition"] = (
            f'attachment; filename="inspection_{inspection.id}_normal_images.pdf"'
        )

        return response
