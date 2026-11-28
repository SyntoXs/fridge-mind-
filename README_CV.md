# FridgeMind – Computer Vision Module

## 1. Project Overview

The Computer Vision module of FridgeMind is designed to automatically recognize food ingredients from images using deep learning and object detection techniques.

The module detects supported food ingredients, extracts bounding box coordinates and confidence scores, removes duplicate detections, groups detected ingredients, and filters supported and unsupported ingredients.

The module is designed to provide structured detection results for integration with other FridgeMind components.

## 2. Technologies and Libraries

| Technology | Purpose |
|---|---|
| Python 3.14.3 | Main programming language |
| YOLO11n | Object detection and ingredient recognition |
| Ultralytics | Model training, evaluation, and inference |
| PyTorch | Deep learning framework |
| OpenCV | Image processing |
| Pillow | Image loading and validation |
| PyYAML | Dataset configuration management |
| Pytest | Automated software testing |

## 3. Supported Food Classes

The custom YOLO model supports nine food classes.

| Class ID | Ingredient |
|---|---|
| 0 | Apple |
| 1 | Banana |
| 2 | Tomato |
| 3 | Potato |
| 4 | Carrot |
| 5 | Broccoli |
| 6 | Egg |
| 7 | Milk |
| 8 | Cheese |

## 4. Dataset Preparation

Two dataset versions were prepared during the development process.

### 4.1. Initial Dataset (V1)

The initial dataset was created by combining food image datasets and supplementary potato and broccoli datasets.

| Dataset Split | Number of Images |
|---|---:|
| Training | 7,963 |
| Validation | 307 |
| Testing | 308 |
| Total | 8,578 |

### 4.2. Improved Dataset (V2)

The initial dataset contained a significant class imbalance. Additional images were collected to improve the representation of banana, carrot, milk, and cheese classes.

A supplementary Kitchen dataset was used to extend the original dataset.

| Dataset Split | Initial Dataset | Improved Dataset |
|---|---:|---:|
| Training | 7,963 | 8,257 |
| Validation | 307 | 358 |
| Testing | 308 | 348 |
| Total | 8,578 | 8,963 |

A total of 385 additional images and 894 additional object annotations were included.

### 4.3. Dataset Preprocessing

The following preprocessing and validation operations were performed:

- Dataset merging
- Class ID remapping
- Unsupported annotation filtering
- Image and label matching
- Duplicate image detection
- Filename collision checking
- Corrupted image checking
- Annotation format validation
- Dataset configuration using YAML
- Preservation of training, validation, and testing splits

The improved dataset passed the implemented structural validation checks without missing labels, corrupted images, or invalid annotation lines.

## 5. Model Training

Two YOLO11n models were developed and evaluated.

### 5.1. Initial Model (V1)

The first model was trained using the initial combined dataset.

| Parameter | Value |
|---|---|
| Architecture | YOLO11n |
| Epochs | 30 |
| Image Size | 416 × 416 |
| Batch Size | 4 |
| Device | CPU |
| Workers | 0 |
| Patience | 10 |
| Training Duration | Approximately 21.88 hours |

### 5.2. Improved Model (V2)

The second model was fine-tuned using the best weights obtained from the initial model and the improved dataset.

| Parameter | Value |
|---|---|
| Architecture | YOLO11n |
| Initial Weights | V1 best weights |
| Epochs | 30 |
| Image Size | 416 × 416 |
| Batch Size | 4 |
| Device | CPU |
| Workers | 0 |
| Patience | 10 |
| Optimizer | AdamW |
| Random Seed | 42 |
| Training Duration | Approximately 9.33 hours |

The total training duration was approximately 31.21 hours.

Both training processes were performed locally using an Intel Core Ultra 5 125U processor without GPU acceleration.

## 6. Model Evaluation and Comparison

Both models were evaluated using the same improved test dataset containing 348 images and 1,076 annotated objects.

| Metric | Initial Model (V1) | Improved Model (V2) |
|---|---:|---:|
| Precision | 67.1% | 36.1% |
| Recall | 24.7% | 46.3% |
| mAP@50 | 26.0% | 41.6% |
| mAP@50–95 | 19.2% | 28.7% |
| Inference Time per Image | 19.1 ms | 22.0 ms |

The improved model achieved:

- A 15.6 percentage-point increase in mAP@50.
- A 9.5 percentage-point increase in mAP@50–95.
- A 21.6 percentage-point increase in recall.
- Improved detection performance for the targeted supplementary food classes.

However, precision decreased, indicating a trade-off between detecting more ingredients and producing incorrect detections. Precision and recall are reported at the respective evaluation operating points of each model.

### 6.1. Class-Based Performance

The following table presents mAP@50 results obtained using the same test dataset.

| Ingredient | V1 | V2 |
|---|---:|---:|
| Apple | 13.5% | 66.2% |
| Banana | 8.26% | 29.6% |
| Tomato | 6.83% | 0.98% |
| Potato | 91.6% | 90.5% |
| Carrot | 3.92% | 18.2% |
| Broccoli | 93.7% | 89.8% |
| Egg | 6.63% | 2.83% |
| Milk | 5.38% | 38.7% |
| Cheese | 4.52% | 37.7% |

The improved model was selected because of its higher overall mAP, recall, and improved performance on banana, carrot, milk, and cheese classes.

The results for classes with very few test annotations should be interpreted cautiously.

## 7. Real-World Image Testing

Both models were additionally tested using ten externally collected food and refrigerator images.

The testing process included:

- Single-ingredient images
- Multiple-ingredient images
- Refrigerator images
- Different image resolutions
- Different confidence thresholds
- Comparison of prediction results

The following configurations were explored:

| Image Size | Confidence Threshold |
|---|---:|
| 416 × 416 | 0.25 |
| 640 × 640 | 0.25 |
| 416 × 416 | 0.40 |

The final configuration was selected through exploratory testing.

These images were used for qualitative evaluation rather than formal accuracy measurement. Incorrect classifications, missed ingredients, and duplicate detections were observed.

## 8. Final Model Configuration

The improved YOLO11n model was selected for integration into the FridgeMind project.

| Parameter | Value |
|---|---|
| Model Version | V2 |
| Model File | fridgemind_best.pt |
| Image Size | 416 × 416 |
| Confidence Threshold | 0.25 |
| Device | CPU |
| Number of Classes | 9 |
| Model File Size | Approximately 5.5 MB |

Model location:

`fridgemind/models/fridgemind_best.pt`

The model is loaded using a path relative to the Python module rather than an absolute machine-specific path.

## 9. Module Components

### 9.1. Image Recognition

File: `fridgemind/image_recognition.py`

Responsibilities:

- Checking supported image formats.
- Checking whether an image exists.
- Validating image files.
- Loading the trained YOLO model.
- Detecting food ingredients.
- Extracting class names and confidence scores.
- Extracting bounding box coordinates.
- Returning structured detection results.

Supported image formats:

- JPG
- JPEG
- PNG
- WEBP

### 9.2. Ingredient Counter

File: `fridgemind/ingredient_counter.py`

Responsibilities:

- Calculating Intersection over Union (IoU).
- Identifying overlapping detections.
- Removing duplicate detections.
- Grouping detected ingredients.
- Counting detected ingredient instances.

### 9.3. Ingredient Filter

File: `fridgemind/ingredient_filter.py`

Responsibilities:

- Identifying supported ingredients.
- Identifying unsupported ingredients.
- Filtering ingredient detection results.

## 10. Computer Vision Workflow

1. Receive an image file.
2. Validate the image format.
3. Check file existence and image integrity.
4. Load the trained YOLO11n model.
5. Perform object detection.
6. Extract ingredient names, confidence scores, and bounding boxes.
7. Remove duplicate detections.
8. Group and count detected ingredients.
9. Filter supported and unsupported ingredients.
10. Provide structured results for integration.

## 11. Installation

Create a Python virtual environment from the project root:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
python -m pip install -r fridgemind/requirements.txt
```

The module was developed and tested on Windows using Python 3.14.3 and a CPU-based PyTorch environment.

Dependency compatibility and CPU-specific PyTorch installation requirements may vary across operating systems.

## 12. Usage Example

```python
from fridgemind.image_recognition import detect_ingredients

results = detect_ingredients("example.jpg")

for ingredient in results:
    print(ingredient)
```

Replace `example.jpg` with the path to an existing image.

### Example Output

The following is an illustrative detection result:

```python
{
    "name": "banana",
    "confidence": 0.9473,
    "source": "image",
    "bbox": {
        "x1": 11.39,
        "y1": 17.85,
        "x2": 1313.16,
        "y2": 1607.12
    }
}
```

The detection function returns a list of dictionaries containing ingredient information.

## 13. Automated Testing

Automated tests were implemented using Pytest.

Run the tests from the project root:

```bash
python -m pytest -v
```

### Test Results

| Test | Result |
|---|---|
| test_missing_image | PASSED |
| test_unsupported_format | PASSED |
| test_corrupted_image | PASSED |
| test_valid_image | PASSED |
| test_calculate_iou | PASSED |
| test_remove_duplicate_detections | PASSED |
| test_group_ingredients | PASSED |
| test_filter_supported_and_unsupported_ingredients | PASSED |

Final test results:

- Total tests: 8
- Passed: 8
- Failed: 0
- Test success rate: 100%
- Execution time: 22.90 seconds

All implemented automated tests passed after the improved model was integrated into the Computer Vision module.

Passing software tests does not imply perfect ingredient recognition accuracy.

## 14. Portability

The model loading mechanism was designed to avoid machine-specific absolute paths.

A portability test was performed by changing the current working directory and executing the ingredient detection function.

The model was successfully located and executed.

Cross-machine compatibility and full team integration testing remain to be verified.

## 15. Current Limitations

The Computer Vision module is an academic prototype and has the following limitations:

- Significant class imbalance remains in the training dataset.
- Some food classes contain insufficient training and testing samples.
- Tomato and egg detection performance remains low.
- Incorrect classifications and false-positive detections may occur.
- Multiple detections may correspond to the same physical ingredient.
- Complex refrigerator images may contain overlapping or partially visible ingredients.
- Detection performance may vary depending on lighting, image quality, and object size.
- The selected confidence threshold was determined through exploratory testing.
- The model supports only nine predefined food classes.
- Full system integration testing has not yet been completed.

## 16. Future Improvements

Potential improvements include:

- Collecting additional food images.
- Improving dataset class balance.
- Increasing the representation of tomato and egg classes.
- Improving annotation quality and consistency.
- Expanding the supported ingredient classes.
- Improving duplicate detection handling.
- Performing systematic confidence threshold optimization.
- Evaluating the model using a larger annotated real-world test dataset.
- Optimizing model loading and inference performance.
- Exploring GPU-accelerated training.

## 17. Dataset References and Attribution

### Supplementary Kitchen Dataset

- Dataset: Kitchen
- Creator / Workspace: abinavn
- Project: kitchen-gt6wi
- Version: 2
- Platform: Roboflow Universe
- License: Creative Commons Attribution 4.0 International (CC BY 4.0)
- Source: https://universe.roboflow.com/abinavn/kitchen-gt6wi/dataset/2
- License: https://creativecommons.org/licenses/by/4.0/

The supplementary dataset was filtered to include images containing banana, carrot, cheese, or milk. Supported co-occurring annotations were preserved, and class IDs were remapped to match the FridgeMind class configuration.

Additional original dataset sources and their respective licenses must be documented and verified before public distribution.

### Framework References

- Ultralytics: https://docs.ultralytics.com/
- PyTorch: https://pytorch.org/
- OpenCV: https://opencv.org/
- Pillow: https://python-pillow.org/
- Pytest: https://docs.pytest.org/

## 18. Development Status

| Development Stage | Status |
|---|---|
| Dataset Preparation | Completed |
| Initial Model Training | Completed |
| Improved Dataset Preparation | Completed |
| Improved Model Training | Completed |
| Model Evaluation and Comparison | Completed |
| Real-World Image Testing | Completed |
| Final Model Selection | Completed |
| Computer Vision Module Development | Completed |
| Dependency Configuration | Completed |
| Automated Testing | Completed |
| Local Portability Testing | Completed |
| Full System Integration | Pending |
| Integration Testing | Pending |

The Computer Vision module has completed its local development and automated testing stages and is ready for the next integration phase, subject to dependency and licensing check
---

**FridgeMind – Computer Vision & Image Recognition Module**
