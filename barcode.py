import cv2
import numpy as np

def scan_barcode_from_image(uploaded_file):
    try:
        bytes_data = uploaded_file.read()
        np_arr = np.frombuffer(bytes_data, np.uint8)
        img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
        if img is None:
            return None, None
        detector = cv2.barcode.BarcodeDetector()
        retval, decoded_info, decoded_type, points = detector.detectAndDecode(img)
        if retval and len(decoded_info) > 0 and decoded_info[0]:
            return decoded_info[0], decoded_type[0]
        return None, None
    except Exception:
        return None, None