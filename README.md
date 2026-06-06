# 🔐 Text Hash Generator using Python

## 📌 Project Overview

The Text Hash Generator is a cybersecurity-focused Python project that generates hash values for user-provided text using multiple cryptographic hashing algorithms. Hashing is an essential concept in cybersecurity, used for data integrity verification, password storage, digital signatures, and forensic investigations.

This project demonstrates how different hashing algorithms produce unique fixed-length outputs for the same input data. Even a small change in the input text results in a completely different hash value.

---

## 🎯 Objectives

* Understand the fundamentals of cryptographic hashing.
* Generate hash values using different algorithms.
* Compare the output of various hashing techniques.
* Learn practical applications of hashing in cybersecurity.
* Develop a simple command-line security tool using Python.

---

## 🛠 Technologies Used

| Technology | Purpose                             |
| ---------- | ----------------------------------- |
| Python 3.x | Programming Language                |
| hashlib    | Built-in Python library for hashing |

---

## 🔒 Hashing Algorithms Implemented

### MD5 (Message Digest Algorithm 5)

* Produces a 128-bit hash value.
* Fast but no longer considered secure for cryptographic purposes.
* Commonly used for file integrity checks.

### SHA-1 (Secure Hash Algorithm 1)

* Produces a 160-bit hash value.
* More secure than MD5 but vulnerable to collision attacks.
* Mostly deprecated in modern security applications.

### SHA-256 (Secure Hash Algorithm 256)

* Produces a 256-bit hash value.
* Part of the SHA-2 family.
* Widely used in cybersecurity, SSL/TLS, blockchain, and digital certificates.

### SHA-512 (Secure Hash Algorithm 512)

* Produces a 512-bit hash value.
* Offers stronger security than SHA-256.
* Used in highly secure environments.

---

## ⚙️ Features

* Generate MD5 hash values.
* Generate SHA-1 hash values.
* Generate SHA-256 hash values.
* Generate SHA-512 hash values.
* User-friendly command-line interface.
* Supports multiple hash generations in a single session.
* No external dependencies required.

---

## 📂 Project Structure

```text
Hash-Generator/
│
├── hash_generator.py
├── README.md
└── requirements.txt
```

---

## 🚀 Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/hash-generator.git
```

### Step 2: Navigate to the Project Folder

```bash
cd hash-generator
```

### Step 3: Run the Program

```bash
python hash_generator.py
```

---

## ▶️ Usage

After running the program, enter any text when prompted.

Example:

```text
Enter text to hash: cybersecurity
```

Output:

```text
MD5    : xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
SHA-1  : xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
SHA-256: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
SHA-512: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

---

## 🧪 Sample Test Case

### Input

```text
hello
```

### Output

```text
MD5:
5d41402abc4b2a76b9719d911017c592

SHA-1:
aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d

SHA-256:
2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824
