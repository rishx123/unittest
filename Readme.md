# 🧪 Task Manager API with Testing (Flask)

## 📌 Overview

This project is a simple **Task Manager API** built using Flask, designed to demonstrate:

* Unit Testing using `unittest`
* Mocking using `unittest.mock`
* Test execution and discovery
* Code coverage using `coverage`

The goal is to understand how **testing works in real backend development**.

---

## 🧱 Project Structure

```
task-app/
│
├── app.py              # Flask API
├── services.py         # Business logic
├── models.py           # In-memory data storage
│
├── tests/
│   ├── test_app.py     # API tests
│   ├── test_services.py # Unit tests
│
└── requirements.txt
```

---

## ⚙️ Features

* Create a task
* Get all tasks
* Get a single task
* Delete a task
* Input validation
* Notification simulation

---

## 🧠 Testing Concepts Covered

### ✅ Unit Testing

* Testing individual functions
* Example: `create_task()`, `get_task()`

### ✅ Mocking

* Replacing real dependencies with fake ones
* Example: `send_notification()` is mocked during tests

### ✅ API Testing

* Testing Flask endpoints using test client

### ✅ Coverage Testing

* Measuring how much code is tested

---

## 🚀 Step 1: Run Tests (Basic Unit Testing)

Run all tests:

```
python -m unittest discover tests
```

### 🔍 What happens:

* Finds all test files inside `tests/`
* Runs all test functions
* Shows results (pass/fail)

### ✅ Output Example:

```
........
----------------------------------------------------------------------
Ran 8 tests

OK
```

---

## 🧪 Step 2: Understanding Mocking

Mocking is used to replace real dependencies.

Example:

```
@patch('services.send_notification')
def test_create_task_with_mock(self, mock_notify):
```

### What it does:

* Replaces `send_notification()` with a fake function
* Prevents actual execution
* Allows checking if it was called

---

## ⚙️ Step 3: Coverage Testing

Install coverage:

```
pip install coverage
```

Run tests with coverage:

```
coverage run -m unittest discover tests
```

Generate report:

```
coverage report
```

---

### 📊 Example Output:

```
Name           Stmts   Miss  Cover
----------------------------------
services.py      30      2    93%
app.py           25      5    80%
```

### 📌 Meaning:

| Column | Description         |
| ------ | ------------------- |
| Stmts  | Total lines of code |
| Miss   | Lines not executed  |
| Cover  | Percentage covered  |

---

## 🔄 Full Testing Flow

```
Write Code
   ↓
Write Tests
   ↓
Run Tests (unittest)
   ↓
Fix Failures
   ↓
Add Mocking
   ↓
Run Coverage
   ↓
Analyze Missing Tests
```

---

## 🧠 How Execution Works Internally

1. Test runner finds test files
2. Each test runs independently
3. `setUp()` resets state before each test
4. Functions are executed
5. Assertions verify output
6. Mocking replaces dependencies
7. Coverage tracks executed lines

---

## 🔥 Key Learnings

* Tests help detect bugs early
* Mocking isolates your logic
* Coverage shows untested code
* Proper structure improves maintainability

---

## ⚠️ Important Notes

* Always reset shared state (`tasks.clear()`)
* Avoid global state issues
* Mock external dependencies
* High coverage ≠ bug-free code

---

## 🛠️ Tools Used

* Python
* Flask
* unittest
* unittest.mock
* coverage

---

## 🚀 Future Improvements

* Replace in-memory storage with database
* Add authentication (JWT)
* Use pytest for cleaner tests
* Integrate CI/CD pipeline

---

## 🎯 Conclusion

This project demonstrates how to:

* Build a backend API
* Write effective unit tests
* Use mocking for dependencies
* Measure code coverage

These are **core skills required for real-world backend development**.
