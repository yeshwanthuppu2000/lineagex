# Flask Project

This is a simple Flask project that demonstrates a basic web application with user authentication and a separate admin console for user management.

## Getting Started

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

Before you begin, ensure you have the following installed:

*   Python (version 3.6 or higher)
*   `pip` (Python package installer)
*   `virtualenv` (recommended for creating isolated Python environments)

### Cloning the Repository

First, clone the repository to your local machine using Git:

```bash
git clone <repository-url>
cd <repository-directory>
```

### Setup and Installation

**On macOS and Linux:**

1.  **Create and activate a virtual environment:**

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

2.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

3.  **Initialize the database:**

    ```bash
    python initialize_db.py
    ```
    This will create the `users.db` SQLite database and a default admin user.

4.  **Run the application:**

    ```bash
    ./devserver.sh
    ```

**On Windows:**

1.  **Create and activate a virtual environment:**

    ```bash
    python -m venv .venv
    .venv\Scripts\activate
    ```

2.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

3.  **Initialize the database:**

    ```bash
    python initialize_db.py
    ```
    This will create the `users.db` SQLite database and a default admin user.

4.  **Run the application:**

    ```bash
    flask run
    ```

### Accessing the Application

Once the server is running, you can access the application by navigating to `http://127.0.0.1:8080` in your web browser.

**Default Admin Credentials:**

*   **Username:** `admin`
*   **Password:** `admin`

### User Management

You can manage users (create, update, delete) through the admin console, which is accessible after logging in with an admin account.

You can also manage users via the command line:

*   **Create a new user:**

    ```bash
    flask user create <username> <password> <email> <full_name> <role>
    ```

*   **Update a user:**

    ```bash
    flask user update <username> --password <new_password>
    ```

*   **Delete a user:**

    ```bash
    flask user delete <username>
    ```

