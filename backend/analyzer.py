import os
import re
import numpy as np
import cv2
from collections import Counter
from tensorflow.keras.applications.vgg16 import VGG16, preprocess_input # type: ignore
from tensorflow.keras.preprocessing.image import img_to_array # type: ignore
from sklearn.decomposition import PCA
from scipy.stats import entropy

# Load pretrained VGG16 model without top
model = VGG16(weights='imagenet', include_top=False, input_shape=(128, 128, 3))

def extract_temperature(filename):
    match = re.search(r'(\d+\.\d+|\d+)C', filename)
    if match:
        return float(match.group(1))
    return None

def normalize(arr):
    arr = np.array(arr)
    return (arr - arr.min()) / (arr.max() - arr.min() + 1e-8)

def detect_transitions(metrics_data, sorted_temps, top_n=5):
    all_detected = []
    for label, values in metrics_data:
        dy = np.gradient(values)
        ddy = np.gradient(dy)
        curvature = np.abs(ddy)
        peak_indices = np.argsort(curvature)[-top_n:]
        detected_temps = [round(sorted_temps[i], 1) for i in peak_indices]
        all_detected.extend(detected_temps)

    temp_counts = Counter(all_detected)
    top_transitions = [t for t, _ in temp_counts.most_common(3)]
    top_transitions.sort(reverse=True)

    phase_labels = [
        "Isotropic → Nematic Droplets",
        "Fully Nematic Phase",
        "Nematic → Solid"
    ]
    return {label: temp for label, temp in zip(phase_labels, top_transitions)}

def run_cnn_analysis(image_folder):
    image_files = sorted([
        f for f in os.listdir(image_folder)
        if f.lower().endswith(('.jpg', '.jpeg', '.png'))
    ])

    cnn_features, temps, filenames = [], [], []

    for filename in image_files:
        temp = extract_temperature(filename)
        if temp is None:
            continue

        filepath = os.path.join(image_folder, filename)
        img = cv2.imread(filepath)
        if img is None:
            continue

        img = cv2.resize(img, (128, 128))
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img_array = img_to_array(img)
        img_array = preprocess_input(img_array)
        img_array = np.expand_dims(img_array, axis=0)

        features = model.predict(img_array, verbose=0)
        cnn_features.append(features.flatten())
        temps.append(temp)
        filenames.append(filename)

    if len(cnn_features) < 3:
        raise ValueError("At least 3 valid images with temperature labels are required for analysis.")

    features_array = np.array(cnn_features)
    temps_array = np.array(temps)

    pca = PCA(n_components=1)
    reduced = pca.fit_transform(features_array).flatten()

    sorted_idx = np.argsort(temps_array)
    sorted_temps = temps_array[sorted_idx]
    sorted_features = features_array[sorted_idx]
    sorted_filenames = [filenames[i] for i in sorted_idx]

    # Metric Computation
    mean_vals, std_vals, rms_vals, entropy_vals, contrast_vals, energy_vals = [], [], [], [], [], []

    for feat in sorted_features:
        feat_norm = normalize(feat)
        mean_vals.append(np.mean(feat_norm))
        std_vals.append(np.std(feat_norm))
        rms_vals.append(np.sqrt(np.mean(feat_norm**2)))

        hist, _ = np.histogram(feat_norm, bins=64, range=(0, 1), density=True)
        hist += 1e-8
        entropy_vals.append(entropy(hist))

        mid = len(feat_norm) // 2
        contrast_vals.append(np.abs(np.std(feat_norm[:mid]) - np.std(feat_norm[mid:])))
        energy_vals.append(np.sum(feat_norm**2))

    metric_data = {
        "Temperature": [float(t) for t in sorted_temps.tolist()],
        "Filename": sorted_filenames,
        "Mean": [float(v) for v in mean_vals],
        "Std Deviation": [float(v) for v in std_vals],
        "RMS": [float(v) for v in rms_vals],
        "Entropy": [float(v) for v in entropy_vals],
        "Contrast": [float(v) for v in contrast_vals],
        "Energy": [float(v) for v in energy_vals]
    }

    metrics_for_transition = [
        ("Mean", mean_vals),
        ("Std Deviation", std_vals),
        ("RMS", rms_vals),
        ("Entropy", entropy_vals),
        ("Contrast", contrast_vals),
        ("Energy", energy_vals)
    ]
    transitions = detect_transitions(metrics_for_transition, sorted_temps)
    
    # Convert transition temperatures to float for JSON serialization
    transitions = {label: float(temp) for label, temp in transitions.items()}

    return {
        "metric_data": metric_data,
        "transitions": transitions
    }
