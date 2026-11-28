# FridgeMind – Dataset Sources and Licenses

## 1. Overview

The FridgeMind Computer Vision module uses multiple publicly available datasets to train a custom YOLO11n object detection model for food ingredient recognition.

This document provides dataset attribution, licensing information, original sources, and descriptions of the modifications performed during dataset preparation.

All four source datasets declare the Creative Commons Attribution 4.0 International (CC BY 4.0) license.

## 2. Original Dataset Sources

### 2.1. Fridge Items Dataset

- **Dataset:** Fridge Items
- **Version:** 2
- **Roboflow workspace:** vladimir-sosa-k8x1s
- **Platform:** Roboflow Universe
- **Original image count:** 2,139
- **Annotation format:** YOLOv11
- **Image resolution:** 512 × 512
- **License:** CC BY 4.0
- **Source:** https://universe.roboflow.com/vladimir-sosa-k8x1s/fridge-items-2aph9
- **License URL:** https://creativecommons.org/licenses/by/4.0/

**Purpose:**

Used as the initial dataset for developing the FridgeMind ingredient recognition model.

**Modifications:**

- Dataset inspection and cleaning.
- Selection of relevant food categories.
- Annotation validation.
- Class ID remapping.
- Integration with supplementary datasets.

### 2.2. Potato Detection Dataset

- **Dataset:** Potato detection
- **Version:** 11
- **Roboflow workspace:** vegetable-quality-detection
- **Platform:** Roboflow Universe
- **Annotation format:** YOLOv11
- **License:** CC BY 4.0
- **Source:** https://universe.roboflow.com/vegetable-quality-detection/potato-detection-3et6q
- **License URL:** https://creativecommons.org/licenses/by/4.0/

**Purpose:**

Used to increase the number of potato training examples and improve potato detection performance.

**Modifications:**

- Selection of relevant potato annotations.
- Remapping of source class ID 0 to FridgeMind class ID 3.
- Preparation of training, validation, and test subsets.
- Integration into the combined FridgeMind dataset.

### 2.3. Cabbage Cauliflower Broccoli Dataset

- **Dataset:** Cabbage Cauliflower Broccoli
- **Version:** 7 – CCBv4
- **Roboflow workspace:** cxd
- **Platform:** Roboflow Universe
- **Original image count:** 2,105
- **Annotation format:** YOLOv11
- **Image resolution:** 640 × 640
- **License:** CC BY 4.0
- **Source:** https://universe.roboflow.com/cxd/cabbage-cauliflower-broccoli
- **License URL:** https://creativecommons.org/licenses/by/4.0/

**Purpose:**

Used to improve broccoli recognition by increasing the number of available broccoli examples.

**Modifications:**

- Selection of broccoli-related images and annotations.
- Remapping of source class ID 0 to FridgeMind class ID 5.
- Addition of 730 supplementary training images.
- Integration into the combined FridgeMind dataset.

### 2.4. Kitchen Dataset

- **Dataset:** Kitchen
- **Version:** 2
- **Roboflow workspace:** abinavn
- **Platform:** Roboflow Universe
- **Original image count:** 3,068
- **Annotation format:** YOLOv11
- **License:** CC BY 4.0
- **Source:** https://universe.roboflow.com/abinavn/kitchen-gt6wi/dataset/2
- **License URL:** https://creativecommons.org/licenses/by/4.0/

**Purpose:**

Used during the second training phase to improve the recognition of underrepresented food categories, particularly banana, carrot, milk, and cheese.

**Modifications:**

- Selection of images containing target food categories.
- Preservation of supported co-occurring ingredient annotations.
- Removal of unsupported annotations.
- Class ID remapping.
- Image and annotation validation.
- Duplicate image checks.
- Integration of 385 supplementary images.

## 3. FridgeMind Class Mapping

All selected annotations were standardized according to the following class mapping:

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

## 4. Derived Datasets

### 4.1. FridgeMind Combined

The initial combined dataset was created using selected images and annotations from:

- Fridge Items
- Potato Detection
- Cabbage Cauliflower Broccoli

| Split | Images |
|---|---:|
| Training | 7,963 |
| Validation | 307 |
| Testing | 308 |
| Total | 8,578 |

### 4.2. FridgeMind Improved

The improved dataset was created by extending the combined dataset with selected images and annotations from the Kitchen dataset.

| Split | Images |
|---|---:|
| Training | 8,257 |
| Validation | 358 |
| Testing | 348 |
| Total | 8,963 |

The original dataset attribution and licensing requirements remain applicable to the derived datasets.

## 5. Dataset Preparation and Validation

The following operations were performed during dataset development:

- Dataset cleaning and filtering.
- Image and annotation matching.
- Class ID standardization.
- Annotation format validation.
- Corrupted image checks.
- Duplicate image checks during supplementary dataset integration.
- Training, validation, and test split preparation.
- Dataset merging.
- YOLO-compatible configuration preparation.

These modifications were performed specifically for the FridgeMind Computer Vision module.

## 6. License Information

The source datasets declare the Creative Commons Attribution 4.0 International license.

CC BY 4.0 permits sharing and adaptation, including commercial use, subject to its applicable conditions.

These conditions include:

- Providing appropriate attribution.
- Providing a link to the original source.
- Providing a link to the license.
- Indicating whether modifications were made.
- Retaining applicable copyright and attribution notices.

Full license text:

https://creativecommons.org/licenses/by/4.0/legalcode

## 7. Ownership and Attribution

The FridgeMind development team does not claim ownership of the original datasets.

Credit remains with the original dataset creators and contributors.

The FridgeMind Computer Vision contribution includes dataset preparation, annotation standardization, dataset integration, model training, model evaluation, and ingredient recognition module development.

## 8. Model and Software Licensing

Dataset licensing is separate from model and software licensing.

The FridgeMind Computer Vision module uses Ultralytics YOLO11n. Distribution of the trained model weights and associated software must comply with the applicable Ultralytics licensing requirements.

Ultralytics licensing information:

https://www.ultralytics.com/license

## 9. External Test Images

Additional external images were used for informal real-world model evaluation.

These images are not part of the four licensed source datasets. Their redistribution rights have not been independently verified.

Therefore, external test images and their corresponding visual prediction outputs are excluded from GitHub distribution.

## 10. Acknowledgements

Special thanks to the original dataset creators, contributors, and the Roboflow Universe community for making these computer vision resources available.

This document is maintained as part of the FridgeMind Computer Vision module to support transparency, reproducibility, and responsible dataset usage.