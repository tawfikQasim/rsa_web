# 🔐 RSA Web Encryption Project
## 📌 Overview
#### This project is a web-based implementation of the RSA algorithm, one of the most widely used public-key cryptographic systems. It allows users to generate RSA keys, encrypt messages, and decrypt ciphertext through a simple and interactive interface.

#### The goal of this project is to demonstrate how RSA encryption works in practice by combining theoretical cryptography concepts with a functional web application. It is designed mainly for educational purposes, especially for students and beginners in cybersecurity.

## 🚀 Features

#### * 🔑 RSA key pair generation (Public & Private keys)
#### * 🔒 Message encryption using public key
#### * 🔓 Message decryption using private key
#### * 💻 User-friendly web interface
#### * ⚡ Real-time processing
#### * 📚 Educational demonstration of cryptographic concepts

## 🛠️ Technologies Used
##### Frontend: HTML, CSS, JavaScript
##### Backend: Python (Flask / Django – adjust if needed)
#####  Cryptography Logic: Custom RSA implementation
#####  Development Environment: Local machine / Google Colab (optional)

## 📂 Project Structure

```
rsa-web-project/
│
├── static/            # CSS, JS, images
├── templates/         # HTML pages
├── app.py             # Main application file
├── rsa.py             # RSA algorithm implementation
├── requirements.txt   # Dependencies
└── README.md
```
## ⚙️ Installation
### 1. Clone the repository

```
git clone https://github.com/your-username/rsa-web-project.git
cd rsa-web-project
```
### 2. Install dependencies
``` pip install -r requirements.txt ```
### 3. Run the application
``` python app.py ```
### 4. Open in browser
```http://127.0.0.1:5000/ ```
### 🧠 How It Works
#### 1. The system generates two large prime numbers.
#### 2. It computes:
- Public key (e, n)
- Private key (d, n)
#### 3. Users can:
- Encrypt a message using the public key
- Decrypt it using the private key

#### RSA is based on the mathematical difficulty of factoring large numbers, which ensures security.

## 📸 Screenshots 

#### 1. screenshot for input example
![screenshot for input example](/image//input.png)

#### 2. screenshot for output example

![screenshot for output example](/image/output.png)

#### 2. fullscreen image

![fullscreen image](/image/fullscreen%20.png)

## 🎯 Use Cases
Learning cryptography basics
Demonstrating RSA algorithm
Academic projects
Cybersecurity practice
## ⚠️ Disclaimer

This project is intended for educational purposes only. It is not recommended for real-world secure communication without proper optimization and security enhancements.

## 📈 Future Improvements
Add support for file encryption
Improve UI/UX design
Implement stronger key sizes
Add API endpoints
Deploy to cloud (AWS / Azure)
## 🤝 Contributing

Contributions are welcome! Feel free to fork the repository and submit a pull request.

## 📄 License

This project is open-source and available under the MIT License.

## 👤 Author

* Tawfiq Qasim

* IT & Network Specialist
* Cybersecurity Enthusiast
