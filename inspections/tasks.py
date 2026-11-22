
from celery import shared_task

from inspections.models import Inspection, InspectionImage
from inspections.ai_service import run_inspection


@shared_task
def process_inspection(inspection_id):

    inspection = Inspection.objects.get(id=inspection_id)

    image_records = InspectionImage.objects.filter(
        inspection=inspection
    )

    if not image_records.exists():
        inspection.predicted_class = "FAILED"
        inspection.save()
        raise ValueError("No images found for this inspection.")

    normal_count = 0
    defective_count = 0
    failed_count = 0

    successful_results = []

    # Process each image independently
    for image_record in image_records:

        try:
            result = run_inspection(image_record.image.path)

            predicted_class = result["predicted_class"].upper()

            if predicted_class not in ["NORMAL", "DEFECTIVE"]:
                raise ValueError("Invalid prediction returned by model.")

            image_record.predicted_class = predicted_class
            image_record.confidence = result["confidence"]
            image_record.defect_probability = result["defect_probability"]
            image_record.model_version = result["model_version"]

            image_record.save()

            successful_results.append(result)

            if predicted_class == "NORMAL":
                normal_count += 1

            elif predicted_class == "DEFECTIVE":
                defective_count += 1

        except Exception as error:

            image_record.predicted_class = "FAILED"
            image_record.save()

            failed_count += 1

            print(
                f"Image {image_record.id} processing failed: {error}"
            )

    # Calculate overall inspection result
    if failed_count > 0:
        inspection.predicted_class = "FAILED"

    elif defective_count > 0:
        inspection.predicted_class = "DEFECTIVE"

    elif normal_count > 0:
        inspection.predicted_class = "NORMAL"

    else:
        inspection.predicted_class = "FAILED"

    # Store highest defect probability
    if successful_results:

        highest_risk_result = max(
            successful_results,
            key=lambda result: result["defect_probability"]
        )

        inspection.defect_probability = max(
            result["defect_probability"]
            for result in successful_results
        )

        inspection.confidence = highest_risk_result["confidence"]
        inspection.model_version = highest_risk_result["model_version"]

    inspection.save()

    return {
        "inspection_id": inspection.id,
        "total_images": image_records.count(),
        "normal_count": normal_count,
        "defective_count": defective_count,
        "failed_count": failed_count,
        "predicted_class": inspection.predicted_class,
        "status": "completed"
    }
