FridgeMind – Computer Vision Module
1. Project Overview
The Computer Vision module recognizes food ingredients using a custom YOLO11n model. The public API, detect_ingredients(image_path: str) -> list[dict], validates images, performs inference, removes duplicate detections, groups instances and filters unsupported classes. It does not write to the inventory database. Users must confirm or correct predictions before saving. V3 is a software integration update, not a newly trained model.
2. Technologies and Libraries
Technology	Purpose
Python 3.14.3	Main programming language
YOLO11n	Object detection and ingredient recognition
Ultralytics	Model training, evaluation, and inference
PyTorch	Deep learning framework
OpenCV	Image processing
Pillow	Image loading and validation
PyYAML	Dataset configuration management
Pytest	Automated software testing


Local environment observed during V3 testing: Python 3.14.3, ultralytics 8.4.197, torch 2.15.0, torchvision 0.29.2, Pillow 13.0.0, opencv-python 5.0.0.93, numpy 2.5.4, PyYAML 6.0.4 and pytest 9.2.0. These are observed versions, not an approved shared dependency lock.
3. Supported Food Classes
The custom YOLO model supports nine food classes.
Class ID	Ingredient
0	Apple
1	Banana
2	Tomato
3	Potato
4	Carrot
5	Broccoli
6	Egg
7	Milk
8	Cheese


4. Dataset Preparation
Two dataset versions were prepared during the development process.
4.1. Initial Dataset (V1)
The initial dataset was created by combining food image datasets and supplementary potato and broccoli datasets.
Dataset Split	Number of Images
Training	7,963
Validation	307
Testing	308
Total	8,578


4.2. Improved Dataset (V2)
The initial dataset contained a significant class imbalance. Additional images were collected to improve the representation of banana, carrot, milk, and cheese classes.

A supplementary Kitchen dataset was used to extend the original dataset.
Dataset Split	Initial Dataset	Improved Dataset
Training	7,963	8,257
Validation	307	358
Testing	308	348
Total	8,578	8,963


A total of 385 additional images and 894 additional object annotations were included.
4.3. Dataset Preprocessing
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
5. Model Training
Two YOLO11n models were developed and evaluated.
5.1. Initial Model (V1)
The first model was trained using the initial combined dataset.
Parameter	Value
Architecture	YOLO11n
Epochs	30
Image Size	416 × 416
Batch Size	4
Device	CPU
Workers	0
Patience	10
Training Duration	Approximately 21.88 hours


5.2. Improved Model (V2)
The second model was fine-tuned using the best weights obtained from the initial model and the improved dataset.
Parameter	Value
Architecture	YOLO11n
Initial Weights	V1 best weights
Epochs	30
Image Size	416 × 416
Batch Size	4
Device	CPU
Workers	0
Patience	10
Optimizer	AdamW
Random Seed	42
Training Duration	Approximately 9.33 hours


The total training duration was approximately 31.21 hours.

Both training processes were performed locally using an Intel Core Ultra 5 125U processor without GPU acceleration.
6. Model Evaluation and Comparison
Both models were evaluated using the same improved test dataset containing 348 images and 1,076 annotated objects.
Metric	Initial Model (V1)	Improved Model (V2)
Precision	67.1%	36.1%
Recall	24.7%	46.3%
mAP@50	26.0%	41.6%
mAP@50–95	19.2%	28.7%
Inference Time per Image	19.1 ms	22.0 ms


The improved model achieved:
- A 15.6 percentage-point increase in mAP@50.
- A 9.5 percentage-point increase in mAP@50–95.
- A 21.6 percentage-point increase in recall.
- Improved detection performance for the targeted supplementary food classes.
However, precision decreased, indicating a trade-off between detecting more ingredients and producing incorrect detections. Precision and recall are reported at the respective evaluation operating points of each model.
6.1. Class-Based Performance
The following table presents mAP@50 results obtained using the same test dataset.
Ingredient	V1	V2
Apple	13.5%	66.2%
Banana	8.26%	29.6%
Tomato	6.83%	0.98%
Potato	91.6%	90.5%
Carrot	3.92%	18.2%
Broccoli	93.7%	89.8%
Egg	6.63%	2.83%
Milk	5.38%	38.7%
Cheese	4.52%	37.7%


The improved model was selected because of its higher overall mAP, recall, and improved performance on banana, carrot, milk, and cheese classes.

The results for classes with very few test annotations should be interpreted cautiously.

The evaluation metrics above are historical V1/V2 results; they were not remeasured for V3.
7. Real-World Image Testing
Both models were additionally tested using ten externally collected food and refrigerator images.

The testing process included:
- Single-ingredient images
- Multiple-ingredient images
- Refrigerator images
- Different image resolutions
- Different confidence thresholds
- Comparison of prediction results
The following configurations were explored:
Image Size	Confidence Threshold
416 × 416	0.25
640 × 640	0.25
416 × 416	0.40


The final configuration was selected through exploratory testing.

These images were used for qualitative evaluation rather than formal accuracy measurement. Incorrect classifications, missed ingredients, and duplicate detections were observed.
7.1. V3 local smoke tests
Image	Prediction	Confidence
fridge_test.png	broccoli × 2	0.927
broccoli_cleaned_test.jpg	broccoli × 6	Not recorded
clean_apple_preview.jpg	No detection	—
clean_banana_preview.jpg	No detection	—
clean_carrot_preview.jpg	No detection	—
clean_potato_preview.jpg	potato × 1	0.926
clean_tomato_preview.jpg	carrot × 1	0.645
clean_broccoli_preview.jpg	broccoli × 4	0.629
egg_crop_preview.jpg	No detection	—


All seven preview images were processed without runtime errors. Expected classes were inferred from filenames; object counts were not independently verified. Milk and cheese were not tested in this run. These qualitative observations are not a formal accuracy measurement. Seven calls in one process produced six cache hits and one miss.
8. Final Model Configuration
The improved YOLO11n model was selected for integration into the FridgeMind project.
Parameter	Value
Model Version	V2
Model File	fridgemind_best.pt
Image Size	416 × 416
Confidence Threshold	0.25
Device	CPU
Number of Classes	9
Model File Size	Approximately 5.5 MB


Model location:

fridgemind/weights/fridgemind_best.pt

The model is loaded using a path relative to the Python module rather than an absolute machine-specific path.

The model is loaded lazily using lru_cache(maxsize=1). A lock serializes model loading and prediction within the inference path. The model class names were compared with the supported configuration and all nine matched.
9. Module Components
9.1. Image Recognition
File: fridgemind/image_recognition.py

Responsibilities:
- Checking supported image formats.
- Checking whether an image exists.
- Validating image files using is_file(), Pillow verify() and a separate full decode using load().
- Loading the trained YOLO model.
- Detecting food ingredients.
- Extracting class names and confidence scores.
- Extracting bounding box coordinates.
- Returning raw detections through _detect_raw() and grouped, filtered results through the public detect_ingredients() wrapper.
Supported image formats:
- JPG
- JPEG
- PNG
- WEBP
9.2. Ingredient Counter
File: fridgemind/ingredient_counter.py

Responsibilities:
- Validating finite bounding box coordinates with positive width and height.
- Calculating Intersection over Union (IoU), returning zero for invalid boxes or nonpositive/nonfinite union.
- Identifying overlapping detections.
- Removing duplicate detections.
- Grouping detected ingredients.
- Counting detected ingredient instances as detected_count, not inventory quantity.
- Keeping the IoU duplicate threshold at 0.7 (same class, IoU greater than threshold).
- Sorting unknown confidence as zero and averaging only known confidence values; returning None if all are unknown.
9.3. Ingredient Filter
File: fridgemind/ingredient_filter.py

Responsibilities:
- Identifying supported ingredients.
- Identifying unsupported ingredients.
- Filtering ingredient detection results.
10. Computer Vision Workflow
1. Validate the image extension, file existence and integrity.
2. Load or reuse the cached model and perform inference under the lock.
3. Extract class names, confidence and valid bounding boxes.
4. Normalize names using the shared fridgemind.models.normalize_name() function.
5. Remove duplicate detections and group by ingredient name.
6. Filter unsupported classes and return the supported list.
7. The UI displays predictions and lets the user correct names, select units and confirm quantities before inventory insertion.
The CV module does not write to the database. Unsupported ingredients may be added manually through the UI, subject to inventory validation.
11. Installation
Create a Python virtual environment from the project root:
python -m venv .venv
Activate the virtual environment on Windows PowerShell:
.\.venv\Scripts\Activate.ps1
Install the required dependencies:
python -m pip install -r requirements.txt
The module was developed and tested on Windows using Python 3.14.3 and a CPU-based PyTorch environment.

All project dependencies are listed in the shared root requirements.txt (the former fridgemind/requirements.txt was merged into it). The CV pins (ultralytics, torch, opencv-python, PyYAML) are unchanged; Pillow is constrained to >=12,<13 for compatibility with Streamlit 1.66, and pip check reports no broken requirements. The common Python version (V3 proposes Python 3.11) and a clean installation test remain pending team agreement. Dependency compatibility and CPU-specific PyTorch installation requirements may vary across operating systems.
Standalone CV branch preparation
The CV module imports the shared normalize_name function from fridgemind/models.py, owned by Person 2. For standalone CV branch tests, if that file is absent, retrieve the exact tested version from the inventory branch history:
git fetch origin
git restore --source=a05e700a --worktree -- fridgemind/models.py
Do not overwrite an existing file or stage this temporary copy in the CV commit. The final integrated project obtains the shared file from the inventory branch; no temporary copy is needed there. The 33 local tests were run with this shared file present.
12. Usage Example
from fridgemind.image_recognition import detect_ingredients

results = detect_ingredients("test_images/fridge_test.png")
print(results)
Example Output
Actual grouped model output from the local V3 test:
[
  {
    "name": "broccoli",
    "detected_count": 2,
    "confidence": 0.9269264936447144,
    "source": "image",
    "detections": [
      {
        "name": "broccoli",
        "confidence": 0.9360001087188721,
        "source": "image",
        "bbox": {"x1": 91.92105865478516, "y1": 244.10589599609375, "x2": 344.71990966796875, "y2": 443.0519104003906}
      },
      {
        "name": "broccoli",
        "confidence": 0.9178528785705566,
        "source": "image",
        "bbox": {"x1": 319.2588195800781, "y1": 160.5694122314453, "x2": 500.48974609375, "y2": 409.79949951171875}
      }
    ]
  }
]
detected_count is an instance count, not a weight or volume. Confidence is a score between 0 and 1 or None (JSON null), not a guarantee of correctness. The nested detections field is optional in the shared contract. No supported detections returns []. Missing model/image and invalid image errors are handled by the UI. So that the UI can show the right message, errors use specific classes that keep the old base classes: InvalidImageError (ValueError) for a corrupt or non-image file, UnsupportedImageFormatError (InvalidImageError) for an unsupported extension, and ModelNotFoundError (FileNotFoundError) for a missing weights file. Existing code that catches ValueError or FileNotFoundError keeps working. Person 4's current fake CV and application code match the output contract on inspection; live integration remains pending.
13. Automated Testing
Run from the project root:
python -m pytest tests/ -v
Test file	Passed
test_ingredient_counter.py	14
test_ingredient_filter.py	6
test_image_recognition.py	13
Total	33


Latest local full run: 33 passed in 3.31 seconds. Coverage includes missing, corrupt and unsupported images; real inference; empty results; duplicate and separate boxes; invalid coordinates; unknown confidence; unsupported classes; missing model and cache reuse. Three additional tests verify shared name normalization, grouping of aliases and filtering after normalization. Clean-environment tests remain pending. Passing software tests does not imply perfect recognition accuracy.

The model and test_images/fridge_test.png are tracked in Git. Test image provenance and redistribution permissions must be verified before final distribution.
14. Portability
The model loading mechanism was designed to avoid machine-specific absolute paths.

A portability test was performed by changing the current working directory and executing the ingredient detection function.

The model was successfully located and executed.

Cross-machine compatibility and full team integration testing remain to be verified.
15. Current Limitations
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
16. Future Improvements
Potential improvements include:
- Collecting additional food images.
- Improving dataset class balance.
- Increasing the representation of tomato and egg classes.
- Improving annotation quality and consistency.
- Expanding the supported ingredient classes.
- Improving duplicate detection handling.
- Performing systematic confidence threshold optimization.
- Evaluating the model using a larger annotated real-world test dataset.
- Further optimizing inference performance and evaluating cache behavior across deployment environments.
- Exploring GPU-accelerated training.
17. Dataset References and Attribution
Supplementary Kitchen Dataset
- Dataset: Kitchen
- Creator / Workspace: abinavn
- Project: kitchen-gt6wi
- Version: 2
- Platform: Roboflow Universe
- License: Creative Commons Attribution 4.0 International (CC BY 4.0)
- Source: https://universe.roboflow.com/abinavn/kitchen-gt6wi/dataset/2
- License: https://creativecommons.org/licenses/by/4.0/
The supplementary dataset was filtered to include images containing banana, carrot, cheese, or milk. Supported co-occurring annotations were preserved, and class IDs were remapped to match the FridgeMind class configuration.

See [DATASET_LICENSES.md](DATASET_LICENSES.md) for all four source datasets, declared licenses, modifications and Ultralytics licensing information. Dataset and model/software licensing are separate. External test image provenance and redistribution rights remain to be verified; the current Git-tracked images must be reconciled with the exclusion policy in that document before distribution.
Framework References
- Ultralytics: https://docs.ultralytics.com/
- PyTorch: https://pytorch.org/
- OpenCV: https://opencv.org/
- Pillow: https://python-pillow.org/
- Pytest: https://docs.pytest.org/
18. Development Status
Development Stage	Status
Dataset preparation, V1/V2 training and evaluation	Completed historically
V3 public API, counting, validation, cache and filtering	Implemented and tested locally
Model/config class comparison	9/9 matched
Local automated testing	33/33 passed
Local real-image and cache smoke tests	Completed; recognition limitations observed
Person 4 output contract review	Compatible on code inspection
Shared normalize_name()	Implemented and tested with Person 2 commit a05e700a; final merge pending
Shared requirements	Merged into root requirements.txt
Common Python version	Pending team agreement
Clean environment and cross-machine verification	Pending
Test image provenance and distribution review	Pending
Full system integration and integration testing	Pending


The CV module is locally tested but final delivery is conditional on the pending checks. Model retraining is not required for V3 integration; user confirmation and manual correction remain essential.
FridgeMind – Computer Vision & Image Recognition Module