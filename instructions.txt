
## 🛠️ Getting Started

### 1. Clone the repository:

```bash
git clone [https://github.com/bravado-solutions/retail-product-classification.git](https://github.com/bravado-solutions/retail-product-classification.git)
cd retail-product-classification
```
### 2. Install dependencies:

```bash
pip install -r requirements.txt
```
### 3. Setup environment variables:
Fill in your Azure Custom Vision keys, endpoints, and Project ID in a `.env` file.


## 🚀 Usage

### Custom Model
* **Train model:**
```bash
python custom_model/train_classifier.py
```
* **Evaluate model:**
```bash
python custom_model/utils.py evaluate
```
### Prebuilt Model (Fallback)
* **Classify image using prebuilt model:**
```bash
python prebuilt_model/classify_prebuilt.py --image test-images/example_product.jpg
```
### OCR
* **Extract text from product images:**
```bash
python ocr/read_text.py --image test-images/example_product.jpg
```
### 🌐 API

* **Run FastAPI server:**
```bash
uvicorn api.app:app --reload
```
* **Endpoints:**
    * **POST `/train`**: Triggers the Custom Vision training and publication pipeline.
    * **POST `/predict`**: Accepts a product image and returns a JSON payload containing the classification result (class/confidence) and optional OCR text labels.

  

##  About Bravado Solutions

  

**Bravado Solutions** is an AI consulting and software development company specializing in building scalable AI systems for enterprise and retail applications. We transform complex data into autonomous, high-performance workflows that drive business value.

  

This project demonstrates our expertise in orchestrating **Azure AI Cognitive Services** for real-world retail product classification, combining custom vision models with intelligent OCR to bridge the gap between physical inventory and digital intelligence.

  

*  **🌐 Website:** [https://bravadosolutions.com](https://bravadosolutions.com)

*  **📧 Email:** [contact@bravadosolutions.com](mailto:contact@bravadosolutions.com)

  

**License:** MIT License © 2026 Bravado Solutions