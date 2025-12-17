# Auth API Testing

This project contains automated API tests for **user registration and login** for a Laravel backend application. It uses **Python**, **pytest**, and **requests**, with **HTML reporting** .

---

## 🧰 Tech Stack

- **Python 3.11+**  
- **pytest** – test framework  
- **requests** – HTTP client for API calls  
- **pytest-html** – HTML report generation  


---

## 📁 Project Structure

## ⚙️ Setup
1. **Clone the repository:**

```bash
git clone <https://github.com/sobhysayed/auth-api-test.git>
cd api-testing
```
2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## 🏃 Running Tests
**Run a specific test:**
```bash
pytest -v tests/test_register_login.py::test_register
```


## 🧪 Features
- **Stable assertions:** Checks status codes, token existence, user object
- **Parameterized test cases:** Easily add more scenarios
- **HTML reporting:** Detailed test results with project metadata

## 📝 Test Cases Covered
### Registration
- Happy Path – valid registration
- Empty fields
- Invalid email format
- Password mismatch
- Short password
- Duplicate email
- Leading/trailing spaces in email

### Login
- Happy Path – valid login
- Empty fields
- Empty email
- Empty password
- Invalid email format
- Incorrect password
- Not-existent email
- Leading/trailing spaces in email
