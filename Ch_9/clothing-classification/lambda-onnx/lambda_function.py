
import os

import numpy as np
import onnxruntime as ort
from keras_image_helper import create_preprocessor


MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "clothing_classifier_mobilenet_v2.onnx"
)


def preprocess_pytorch_style(X):
    # Convert pixel values from [0, 255] to [0, 1]
    X = X.astype(np.float32) / 255.0

    # Convert NHWC to NCHW
    X = X.transpose(0, 3, 1, 2)

    # ImageNet normalization
    mean = np.array(
        [0.485, 0.456, 0.406],
        dtype=np.float32
    ).reshape(1, 3, 1, 1)

    std = np.array(
        [0.229, 0.224, 0.225],
        dtype=np.float32
    ).reshape(1, 3, 1, 1)

    X = (X - mean) / std

    return X.astype(np.float32)


preprocessor = create_preprocessor(
    preprocess_pytorch_style,
    target_size=(224, 224)
)


session = ort.InferenceSession(
    MODEL_NAME,
    providers=["CPUExecutionProvider"]
)

input_name = session.get_inputs()[0].name
output_name = session.get_outputs()[0].name


classes = [
    "dress",
    "hat",
    "longsleeve",
    "outwear",
    "pants",
    "shirt",
    "shoes",
    "shorts",
    "skirt",
    "t-shirt",
]


def predict(url):
    X = preprocessor.from_url(url)

    result = session.run(
        [output_name],
        {input_name: X}
    )

    # PyTorch model outputs logits, so convert them to probabilities
    logits = result[0][0]

    exp_scores = np.exp(logits - np.max(logits))
    probabilities = exp_scores / np.sum(exp_scores)

    return dict(zip(classes, probabilities.tolist()))


def lambda_handler(event, context):
    url = event["url"]
    result = predict(url)

    return result
