# 🔗 Flask URL Shortener Service 🚀

A scalable, production-ready microservice to shorten URLs, built with Flask. This service supports robust error handling, RESTful API design, comprehensive testing, and is ready for concurrent workloads in production environments.

---

## 📋 Project Evaluation Criteria

This project is built and assessed based on four foundational pillars of software engineering:

---

### ✨ A. Code Quality 

- **Readable & Maintainable**: Follows PEP 8 conventions, with clear function/class naming, consistent indentation, and meaningful comments.
- **Robust Error Handling**: Implements `@app.errorhandler` decorators for handling 400, 404, and other error scenarios with structured JSON responses.
- **RESTful API Design**: Follows REST principles:
  - `POST /api/shorten` – create short URL
  - `GET /{short_code}` – redirect to original URL
  - `GET /api/stats/{short_code}` – retrieve metadata

---

### ⚙️ B. Functionality 

- ✅ **Feature-Complete**:
  - URL Shortening
  - Redirection
  - Statistics
- 🧱 **Edge Case Handling**:
  - Invalid or malformed URLs
  - Nonexistent short codes
  - Excessively long inputs
- ⚡ **Concurrency-Ready**:
  - Designed to run on **Gunicorn** with multiple workers
  - Optional `gevent` workers for asynchronous I/O

---

### 🧪 C. Testing 

- ✅ **Happy Path Tests**:
  - Verifies shortening, redirection, and stats endpoints
- ⚠️ **Error Case Tests**:
  - Validates 400, 404 responses with proper JSON output
- 🧾 **Descriptive Test Naming**:
  - e.g., `test_shorten_returns_400_for_malformed_url()`

---

### 🏗️ D. Architecture 

- 🧩 **Blueprint-Based Modularization**:
  - Clear separation into routes, services, and models
- 🧱 **Separation of Concerns**:
  - Presentation Layer (Routes)
  - Business Logic Layer (Services)
  - Data Access Layer (Models)
- 🏭 **App Factory Pattern**:
  - Easily configurable environments (`create_app()`)

---

## 🛠️ Setup & Usage Guide

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```
📌 Ensures consistent environments between development and production.

2️⃣ Run the Application

```
python -m flask --app app.main run
```
🧠 This uses Flask’s built-in dev server for local testing. For production, use Gunicorn.

3️⃣ Shorten a URL (PowerShell Example)
```
Invoke-RestMethod -Uri http://localhost:5000/api/shorten `
  -Method Post `
  -Body (@{ url = "https://example.com/long/path" } | ConvertTo-Json) `
  -ContentType "application/json"
```
🧪 Sends a POST request to generate a short URL.

4️⃣ Use the Short Link
```
Start-Process http://localhost:5000/99gvW5
```
🧭 Replace 99gvW5 with the code returned in the previous step.

5️⃣ Get URL Statistics
```
Invoke-RestMethod -Uri http://localhost:5000/api/stats/99gvW5
```
📈 Returns JSON data with visit count, creation date, and original URL.
