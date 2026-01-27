# 📊 Customer Churn Prediction App (Random Forest)

A **Machine Learning–powered Streamlit web application** that predicts whether a customer is likely to churn using a **Random Forest Classifier**. The app is fully **Dockerized** and deployed on **Hugging Face Spaces**.

---

## 🚀 Features

* Predicts **customer churn probability** using Random Forest
* Clean & interactive **Streamlit UI**
* Uses a pre-trained model (`model.pkl`)
* Fully **Docker-based deployment**
* Optimized for **Hugging Face Spaces**

---

## 🧠 Model Details

* **Algorithm**: Random Forest Classifier
* **Type**: Supervised Machine Learning (Classification)
* **Output**: Probability of customer churn

### 🔢 Input Features

The model uses the following customer attributes:

* Age
* Tenure (years)
* Account Balance
* Is Active Member
* Estimated Salary
* Gender (encoded as Gender_Male)
* Number of Products
* Has Credit Card

### 📈 Prediction Logic

* If churn probability **> 0.5** → ❌ Customer will churn
* If churn probability **≤ 0.5** → ✅ Customer will not churn

---

## 🖥️ Tech Stack

* **Python 3.11**
* **Streamlit** – Web interface
* **Scikit-learn** – Machine Learning
* **Pandas** – Data handling
* **Joblib** – Model loading
* **Docker** – Containerization
* **Hugging Face Spaces** – Deployment

---

## 📁 Project Structure

```
├── .github/                # GitHub configuration
├── .gitattributes
├── app.py                  # Streamlit application
├── model.pkl               # Trained Random Forest model
├── requirements.txt        # Python dependencies
├── Dockerfile              # Docker configuration
├── README.md               # Project documentation
```

---

## ⚙️ How to Run Locally

### 1️⃣ Clone the repository

```bash
git clone <your-repo-url>
cd customer-churn-prediction
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Streamlit app

```bash
streamlit run app.py
```

The app will be available at:

```
http://localhost:8501
```

---

## 🐳 Run Using Docker

### 1️⃣ Build the Docker image

```bash
docker build -t customer-churn-app .
```

### 2️⃣ Run the container

```bash
docker run -p 7860:7860 customer-churn-app
```

Open in browser:

```
http://localhost:7860
```

---

## ☁️ Deployment on Hugging Face Spaces

* **Space Type**: Docker
* **Framework**: Streamlit
* **Port Used**: 7860 (Hugging Face standard)
* App runs automatically using the Dockerfile

---

## 📌 Future Enhancements

* Display churn probability with progress bar
* Feature importance visualization (Random Forest)
* Improved UI/UX styling
* Model retraining with additional features

---

## 👩‍💻 Author

**Mahek Bhatia**
Aspiring Machine Learning & Generative AI Engineer

---

⭐ If you find this project useful, feel free to star ⭐ the repository and fork it!

