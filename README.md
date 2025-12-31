# Tea Base API 🍵

A simple, fast, and efficient REST API built with **FastAPI** to manage a collection of teas. This project demonstrates the basics of CRUD (Create, Read, Update, Delete) operations.

## 🚀 What is FastAPI?

FastAPI is a modern, fast (high-performance) web framework for building APIs with Python 3.8+ based on standard Python type hints.
* **Fast**: Very high performance, on par with NodeJS and Go.
* **Easy**: Designed to be easy to use and learn.
* **Automatic Docs**: Automatically generates interactive Swagger UI documentation.

## 🧠 Key Concepts Implemented (What I Did)

In this project, I applied the following FastAPI and Python concepts:

1.  **Pydantic Models**: Created a `Tea` class using `BaseModel` to define the data structure (schema) and ensure strict type validation (ID, Name, Origin).
2.  **Decorators**: Used `@app.get`, `@app.post`, `@app.put`, and `@app.delete` to route URLs to specific functions.
3.  **Path Parameters**: implemented dynamic routing (e.g., `/teas/{tea_id}`) to handle specific items for updates and deletions.
4.  **CRUD Logic**:
    * **Create**: Using `append()` to add data to the list.
    * **Read**: Returning JSON data.
    * **Update**: Iterating through the list to find and replace data based on ID.
    * **Delete**: Using `pop()` to remove items from the list.

## 💻 Tech Stack

* **Language**: Python
* **Framework**: FastAPI
* **Server**: Uvicorn
* **Library**: Pydantic (for data validation)


This project was developed as part of a learning exercise 
<br>
Guidance : @hiteshchoudhary