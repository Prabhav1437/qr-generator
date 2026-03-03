# QR Code Generator 🚀

Transform any URL or text into a high-quality QR code instantly with this simple Python GUI application.

## ✨ Features

- **Quick Generation**: Just paste your URL and click generate.
- **Save Functionality**: Save your generated QR code locally as a `.png` file.
- **Built-in Preview**: View your QR code immediately within the application.
- **Lightweight & Fast**: Built using Python's standard `tkinter` library.

## 🛠️ Prerequisites

Ensue you have Python 3.x installed. The application depends on the following libraries:
- `qrcode`: For generating QR code data.
- `Pillow` (PIL): For image processing and display in the GUI.
- `tkinter`: Standard Python GUI library (usually pre-installed with Python).

## 🚀 Getting Started

1.  **Clone the Repository** (If you haven't already):
    ```bash
    git clone https://github.com/Prabhav1437/qr-generator.git
    cd qr-generator
    ```

2.  **Set up a Virtual Environment** (Recommended):
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the Application**:
    ```bash
    python3 qr_app.py
    ```

## 📖 How to Use

1.  Open the application.
2.  Enter the URL or text in the provided input field.
3.  Click **"Generate QR Code"** to create and preview the code.
4.  Once generated, click **"Save QR Code"** to save it as `qrcode.png` in the project directory.

## 📁 Project Structure

```bash
.
├── qr_app.py           # Main application logic
├── requirements.txt    # List of dependencies
├── .gitignore          # Files to ignore in git
└── README.md           # Project documentation
```