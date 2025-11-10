# 🧪 Liquid Crystal CNN Analyzer

A web application that uses Convolutional Neural Networks (CNN) to analyze liquid crystal phase transitions from microscope images. This tool is designed for materials science research, specifically for detecting phase transitions in liquid crystal samples at different temperatures.

## 🎯 Features

- **Deep Learning Analysis**: Uses pre-trained VGG16 CNN for feature extraction
- **Phase Transition Detection**: Automatically detects liquid crystal phase transitions
- **Multiple Metrics**: Computes 6 different metrics (Mean, Std Deviation, RMS, Entropy, Contrast, Energy)
- **Interactive Visualization**: Real-time graphs with transition markers
- **Report Generation**: Exports results as CSV and PDF reports
- **Modern UI**: Clean, responsive interface built with React and Tailwind CSS

## 🏗️ Architecture

- **Backend**: Flask API with CNN analysis
- **Frontend**: React.js with Tailwind CSS
- **AI Model**: Pre-trained VGG16 CNN for feature extraction
- **Data Processing**: PCA, curvature analysis, and statistical metrics

## 📋 Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

## 🚀 Installation

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install Python dependencies:
```bash
pip install -r requirements.txt
```

4. Start the Flask server:
```bash
python app.py
```

The backend will run on `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install Node.js dependencies:
```bash
npm install
```

3. Start the React development server:
```bash
npm start
```

The frontend will run on `http://localhost:3000`

## 📸 Usage

1. **Prepare Images**: Ensure your microscope images have temperature information in the filename (e.g., "117.0C", "118.2C")

2. **Upload Images**: Use the file upload interface to select your images (JPG, JPEG, or PNG format)

3. **Analyze**: Click "Analyze Images" to process your data

4. **View Results**: 
   - Interactive graphs show temperature vs. metric relationships
   - Phase transition points are marked with vertical lines
   - Detected transitions are displayed with temperature values

5. **Download Reports**: 
   - CSV file contains all numerical data
   - PDF report includes graphs and analysis summary

## 🔬 Sample Data

The project includes sample images in `backend/backend/static/uploads/`:
- `IMG_1412 118.2C isotropic.JPG` (118.2°C)
- `IMG_1413 117.3C isotropic to nematic droplets.JPG` (117.3°C)  
- `IMG_1414 117.0C.JPG` (117.0°C)

## 📊 Metrics Explained

- **Mean**: Average feature values from CNN
- **Std Deviation**: Variability in feature values
- **RMS**: Root Mean Square of features
- **Entropy**: Information content measure
- **Contrast**: Feature contrast between image regions
- **Energy**: Signal energy content

## 🔍 Phase Transitions

The system detects three main liquid crystal phase transitions:
1. **Isotropic → Nematic Droplets**
2. **Fully Nematic Phase**
3. **Nematic → Solid**

## 🛠️ Technical Details

### Backend Components
- `app.py`: Flask API endpoints
- `analyzer.py`: CNN analysis and metric computation
- `report_generator.py`: CSV and PDF report generation

### Frontend Components
- `App.js`: Main application component
- `FileUploader.js`: Image upload interface
- `MetricGraph.js`: Interactive data visualization
- `ObservationPanel.js`: Metric selection and detailed view

## 🐛 Troubleshooting

1. **Backend Connection Error**: Ensure Flask server is running on port 5000
2. **Image Processing Error**: Check that images contain temperature in filename
3. **Dependency Issues**: Verify all Python packages are installed correctly
4. **Memory Issues**: Large images may require more RAM for processing

## 📝 License

This project is designed for research purposes. Please ensure proper attribution when using this tool in academic or commercial applications.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues and enhancement requests. 