# 🎯 OCR Text Extractor with Region Selection

## 📖 Overview

OCR Text Extractor is a web-based application that enables users to extract text from images by selecting a specific Region of Interest (ROI). Instead of processing the entire image, users can highlight the exact area containing text and obtain OCR results instantly.

The application is built using Streamlit and Tesseract OCR and provides an interactive interface for image upload, region selection, and text extraction.

---

## ✨ Features

* Upload PNG, JPG, and JPEG images
* Interactive text region selection
* OCR-based text extraction
* Multiple OCR modes for comparison
* Automatic image scaling for large images
* Real-time text extraction
* Copy extracted text easily
* User-friendly web interface

---

## 🛠️ Technologies Used

| Technology                | Purpose                   |
| ------------------------- | ------------------------- |
| Python                    | Core Programming Language |
| Streamlit                 | Web Application Framework |
| Tesseract OCR             | Text Recognition Engine   |
| OpenCV                    | Image Preprocessing       |
| Pillow (PIL)              | Image Handling            |
| NumPy                     | Image Array Processing    |
| Streamlit Drawable Canvas | Region Selection          |

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/your-username/ocr-text-extractor.git
cd ocr-text-extractor
```

### 2. Create Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 📥 Install Tesseract OCR

### Windows

Download and install Tesseract OCR.

After installation verify:

```bash
tesseract --version
```

If Tesseract is not added to PATH, specify its location inside `app.py`:

```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

### Linux

```bash
sudo apt install tesseract-ocr
```

### Mac

```bash
brew install tesseract
```

---

## 🚀 Running the Application

Start the Streamlit server:

```bash
streamlit run app.py
```
If streamlit doesn't work then :
```bash
python -m streamlit run app.py
```

The application will open automatically in your browser.

If not, visit:

```text
http://localhost:8501
```

---

## 🔄 Workflow

```text
Upload Image
      ↓
Select Region of Interest
      ↓
Image Preprocessing
      ↓
Tesseract OCR
      ↓
Display Extracted Text
```

---

## 🧠 OCR Modes Used

### PSM 6

Assumes a block of text.

Best for:

* Paragraphs
* Articles
* Books

### PSM 11

Assumes sparse text.

Best for:

* Labels
* Posters
* Random text regions

Displaying multiple OCR modes allows users to select the most accurate result.

---

## 📂 Project Structure

```text
OCR-Text-Extractor/
│
├── app.py
├── requirements.txt
├── README.md
│
└── screenshots/
    ├── upload.png
    ├── selection.png
    └── output.png
```



## 🎯 Use Cases

* Document Digitization
* Text Extraction from Images
* Screenshot Text Capture
* Educational Material Processing
* Research Data Collection
* OCR-Based Automation

---

## ⚠️ Limitations

* Accuracy depends on image quality.
* Decorative and stylized fonts may reduce OCR accuracy.
* Handwritten text is not fully supported.
* OCR performance decreases for blurry images.


## 👨‍💻 Author

Developed as a web-based OCR system for extracting text from selected image regions using Streamlit and Tesseract OCR.  


https://github.com/user-attachments/assets/2155b5ef-0876-431c-ace9-a4a21f3ed2fe


