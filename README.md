# ✅ TodoFlow - Professional TodoList API

<p align="center"> 
<img src="images/todoflow-logo.png" alt="TodoFlow Logo" width="300"/>
</p>

Welcome to **TodoFlow**, a scalable and feature-rich Django REST Framework-based project designed for professional task management, user authentication, and team collaboration.

---


## 🧩 Overview

TodoFlow is a complete backend system that supports:

* ✅ **Task Management with Advanced Features**  
* 🔐 **User Authentication and Account System**  
* 👥 **Task Collaboration and Sharing**  
* 📎 **Attachments and Commenting**  
* ⏳ **Deadlines and Scheduling**  
* 🚦 **Priority and Status Handling**  
* 🏷️ **Tagging System for Tasks**  
* 🔄 **Recurring Tasks (Daily, Weekly, Monthly)**  
* 🗂️ **Task Archiving**  
* 🛰️ **Background Task Processing with Celery**
* ⏰ **Deadline Reminder Emails with Celery**  
* 🐳 **Containerization with Docker**

---

## 🔧 Features

### ✅ Task Management System

* Create, update, delete tasks  
* Add `start_date`, `end_date`, and `deadline` fields to each task  
* Set task `priority` using choice fields (High, Medium, Low)  
* Track task `status` (Not Started, In Progress, Completed)  
* Attach multiple files to tasks with validations  
* Add multiple `comments` per task  
* Assign multiple `tags` to each task for easy categorization  
* Support recurring tasks with repeat intervals (None, Daily, Weekly, Monthly)  
* Archive tasks to hide them from active lists without deleting  

### 👥 User Account & Authentication

* JWT-based authentication via `djangorestframework-simplejwt`  
* Custom user model with email as the username field  
* APIs for registration with OTP email verification  
* Login and Logout endpoints  
* Password change API with old password validation  
* Profile retrieval and update endpoint  
* Welcome email sent on registration via Django signals  

### 🔄 Task Collaboration

* Share tasks with other registered users  
* Shared users can view tasks and add comments  
* Task visibility and sharing controlled by task owner  

### 💬 Comments & Attachments

* Multiple comments per task, by owner and shared users  
* File uploads as attachments to tasks with size and type checks  

### ⏰ Scheduling & Priority

* Support for `start_date`, `end_date`, and `deadline` fields  
* Tasks color-coded by priority levels (High, Medium, Low)  
* Task status can be updated manually or via frontend logic  

### 🏷️ Tagging System

* Create and manage tags per user  
* Assign multiple tags to tasks for better organization  

### 🔄 Recurring Tasks

* Support for repeating tasks on daily, weekly, or monthly basis  
* Repeat options configurable per task  

### 🗂️ Task Archiving

* Archive/unarchive tasks without deletion  
* Archived tasks are hidden from main task lists but remain accessible  

### ⏰ Deadline Reminder Emails

* A periodic Celery task checks tasks with deadlines approaching in the next 10 minutes  
* Sends automated email reminders to task owners  
* Helps users stay on track with their important tasks  

---

## 📁 Apps Structure

* **`account`** – Registration, login, OTP verification, profile, and password management  
* **`todos`** – Task management, tagging, comments, sharing, deadlines, status, recurring, attachments, and archiving  
* **`utility`** – Shared validators, permissions, serializers, signals, and helper utilities  

---

## 📦 Technologies Used

* 🐍 Python 3.x  
* 🕸️ Django 4.x  
* ⚙️ Django REST Framework  
* 🔐 Simple JWT for authentication  
* 📬 SMTP Email Backend for sending OTP and welcome emails  
* 🪄 Celery with Redis for async background processing  
* 🐳 Docker & Docker Compose for containerized development

---

## 🚀 Getting started

### ✅ Backend Setup

```bash
git clone https://github.com/Behnoushin/TodoFlow
cd TodoFlow

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run server
python manage.py runserver

```

Crafted with 💙 by Behnoushin (Behnoush Shahraeini)