# Complaint Management System

## Overview

The Complaint Management System is a Django-based web application that allows users to submit complaints, track their statuses, and enables administrators to review and manage these complaints. The system is built using Django REST Framework (DRF) and supports JWT-based authentication.

---

## Features

### User Features

- **Register and Login**: Users can register and log in to the system.
- **Submit Complaints**: Users can create complaints with a title and description.
- **View Complaints**: Users can view a list of their submitted complaints.
- **Complaint Details**: Users can view detailed information about a specific complaint.

### Admin Features

- **View All Complaints**: Admins can view all complaints submitted by users.
- **Review Complaints**: Admins can update the status of complaints and assign them to staff members.

---

## Installation

### Prerequisites

- Python 3.10+
- Django 5.2.9
- SQLite (default database)

### Steps

1. Clone the repository:

   ```bash
   git clone complaint_management_drf.git
   cd complaint_management_drf
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Apply migrations:

   ```bash
   python manage.py migrate
   ```

5. Run the development server:

   ```bash
   python manage.py runserver
   ```

6. Access the application at `http://127.0.0.1:8000/`.

---

## API Endpoints

### Authentication

- **POST** `/register/`: Register a new user.
- **POST** `/login`: Obtain JWT tokens.
- **POST** `/logout`: Logout and blacklist the refresh token.
- **POST** `/password-change`: Change the user's password.

### User Complaints

- **POST** `/create/`: Create a new complaint.
- **GET** `/my/`: List all complaints submitted by the logged-in user.
- **GET** `/<int:pk>/`: Retrieve details of a specific complaint.

### Admin Complaints

- **GET** `/admin/all/`: List all complaints.
- **PATCH** `/admin/review/<int:pk>/`: Update the status and review a complaint.

---

## Project Structure

- **accounts/**: Handles user authentication and profile management.
- **complaints/**: Manages complaint-related functionality.
- **complain_management/**: Project-level settings and configurations.

---

## Models

### User

- `first_name`, `last_name`, `email`, `role`, `is_active`, `is_staff`, `date_joined`

### Complaint

- `title`, `description`, `status`, `admin_review`, `user`, `assigned_to`, `created_at`, `updated_at`

---

## Permissions

- **IsOwner**: Ensures that only the owner of a complaint can access it.
- **IsAdmin**: Grants access to admin users.

---

## Dependencies

- Django==5.2.9
- djangorestframework==3.16.1
- djangorestframework_simplejwt==5.5.1

---

## License

This project is licensed under the MIT License. See the LICENSE file for details.

---

## Author

Developed by Enigmatix.
