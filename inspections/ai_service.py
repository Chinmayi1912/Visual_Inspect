from pathlib import Path

from Model.inference import predict


def run_inspection(image_path):
    """
    Runs the provided visual inspection model
    on an uploaded image.
    """

    project_root = Path(__file__).resolve().parent.parent
    model_path = project_root / "Model" / "classifier.npz"

    result = predict(
        image_path=str(image_path),
        model_path=str(model_path)
    )

    return result