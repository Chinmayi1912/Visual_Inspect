
from django.db import transaction
from rest_framework import serializers

from inspections.models import Inspection, InspectionImage
from inspections.validators import validate_inspection_image


class InspectionUploadSerializer(serializers.ModelSerializer):

    images = serializers.ListField(
        child=serializers.ImageField(),
        write_only=True,
        allow_empty=False,
        min_length=1,
        max_length=100
    )

    class Meta:
        model = Inspection
        fields = ['id', 'product', 'images']

    def validate_images(self, images):
        for image in images:
            try:
                validate_inspection_image(image)
            except Exception as error:
                raise serializers.ValidationError(
                    f"{image.name}: {error}"
                )

        return images

    @transaction.atomic
    def create(self, validated_data):
        images = validated_data.pop('images')
        request = self.context.get('request')

        inspection = Inspection.objects.create(
            **validated_data,
            inspector=request.user
        )

        for image in images:
            InspectionImage.objects.create(
                inspection=inspection,
                image=image
            )

        return inspection


class InspectionImageSerializer(serializers.ModelSerializer):

    class Meta:
        model = InspectionImage
        fields = [
            'id',
            'image',
            'predicted_class',
            'confidence',
            'defect_probability',
            'model_version',
            'created_at'
        ]


class InspectionListSerializer(serializers.ModelSerializer):

    images = InspectionImageSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Inspection
        fields = [
            'id',
            'product',
            'inspector',
            'image',
            'images',
            'predicted_class',
            'confidence',
            'defect_probability',
            'model_version',
            'review_status',
            'review_comment',
            'created_at'
        ]


class InspectionReviewSerializer(serializers.ModelSerializer):

    class Meta:
        model = Inspection
        fields = [
            'review_status',
            'review_comment'
        ]

    def validate(self, attrs):
        status = attrs.get(
            'review_status',
            self.instance.review_status
        )

        comment = attrs.get(
            'review_comment',
            self.instance.review_comment
        )

        if status == 'REJECTED' and not comment.strip():
            raise serializers.ValidationError({
                'review_comment': 'A rejection comment is required.'
            })

        if status == 'APPROVED':
            attrs['review_comment'] = ''

        if status not in ['APPROVED', 'REJECTED']:
            raise serializers.ValidationError({
                'review_status': 'Choose APPROVED or REJECTED.'
            })

        return attrs
