# 🔳 QR Code Generator Web Application

A full-stack Django-based web application that allows users to generate customizable QR codes with advanced features such as color selection, logo embedding, and secure image processing.

---

## 🚀 Features

* 🎨 Customize QR code colors (foreground & background)
* 📏 Adjust size and border of QR codes
* 🖼️ Upload and embed logos/images inside QR codes
* ⚙️ Supports error correction levels (L, M, Q, H)
* ⚡ Fast QR code generation within seconds
* 📥 Download QR codes as PNG images
* 🔄 Regenerate and modify QR codes easily
* 🔐 Secure file validation and input sanitization
* 📱 Fully responsive UI (mobile, tablet, desktop)

---

## 🛠️ Tech Stack

* **Backend:** Django (Python)
* **Frontend:** HTML, CSS
* **Libraries:**

  * qrcode
  * Pillow (Image Processing)
* **Database:** SQLite (default)

---

## 📁 Project Structure

```
qr_project/
│
├── qr_project/        # Main project settings
├── qrgen/            # QR Generator app
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── services.py
│   ├── templates/
│   └── static/
│
├── media/            # Generated QR codes
├── static/           # Global static files
├── manage.py
└── requirements.txt
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```
git clone <your-repo-link>
cd qr-code
```

### 2️⃣ Create virtual environment

```
python -m venv venv
```

### 3️⃣ Activate virtual environment

**Windows:**

```
venv\Scripts\activate
```

**Mac/Linux:**

```
source venv/bin/activate
```

### 4️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 5️⃣ Run migrations

```
python manage.py migrate
```

### 6️⃣ Start server

```
python manage.py runserver
```

### 7️⃣ Open in browser

```
http://127.0.0.1:8000/
```

---

## 🖼️ Supported Image Formats

* PNG
* JPG
* JPEG

---

## 🔐 Security Features

* Input validation for all fields
* File size restriction for uploads
* Protection against XSS & CSRF attacks
* No storage of sensitive user data

---

## 📈 Future Enhancements

* Dynamic QR codes with analytics
* User authentication system
* Cloud storage (AWS S3)
* REST API integration
* QR scan tracking dashboard

---

## 📌 Use Cases

* Business cards
* Product packaging
* Event tickets
* Website sharing
* Marketing campaigns

---

## 👨‍💻 Author

**Yaqoob Ahmed**

* GitHub: https://github.com/yaqoob2

If you like this project, give it a ⭐ on GitHub!
