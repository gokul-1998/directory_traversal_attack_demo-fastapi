# Directory Traversal Attack Demo (FastAPI)

This project demonstrates a classic directory traversal (or path traversal) vulnerability in a simple Python web application built with FastAPI.

## How it Works

The application has an endpoint `/read-file` that is intended to serve files from a specific directory (`project/files`). However, it fails to properly sanitize the user-provided `file_name` parameter. This allows an attacker to use `../` sequences to navigate up the directory tree and access files outside of the intended directory.

## Setup

1.  **Install dependencies:**
    This project uses `uv` for package management. To install the required packages, run:
    ```bash
    uv add fastapi uvicorn
    ```

## Running the Application

1.  **Navigate to the project directory:**
    ```bash
    cd project
    ```

2.  **Start the server:**
    Use `uvicorn` to run the application. The `--reload` flag will automatically restart the server when you make code changes.
    ```bash
    uvicorn vulnerable:app --reload --port 8001
    ```
    The server will be running at `http://127.0.0.1:8001`.

## Demonstrating the Vulnerability

You can use `curl` or your web browser to test the endpoint.

1.  **Accessing a safe file (intended behavior):**
    This command requests `public.txt`, which is inside the allowed `files` directory.
    ```bash
    curl http://127.0.0.1:8001/read-file?file_name=public.txt
    ```
    *Expected Output:*
    ```
    this is a public file
    ```

2.  **Performing the directory traversal attack:**
    This command uses `../` to move up one level from the `files` directory and access `safe.py`.
    ```bash
    curl "http://127.0.0.1:8001/read-file?file_name=../safe.py"
    ```
    *Expected Output:*
    The contents of the `safe.py` file will be displayed, demonstrating that the attacker has successfully read a file outside the designated directory.

3.  **Performing an absolute path traversal attack:**
    Instead of navigating relative to the application's directory, an attacker can provide an absolute path to a known sensitive file on the server.
    ```bash
    curl "http://127.0.0.1:8001/read-file?file_name=/etc/passwd"
    ```
    *Expected Output:*
    The contents of the `/etc/passwd` file will be displayed, revealing a list of all user accounts on the system. This is a critical information disclosure vulnerability.