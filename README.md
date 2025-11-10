# 🎨 Art Gallery Management System

## 🏫 Project Information
**Course:** Database Management Systems (DBMS)  
**Institution:** PES University  
**Project Title:** Art Gallery Management System  

**Developed By:**
- Mohin Nayumsab (PES1UG23AM173)
- Mohammed Sadatullah (PES1UG23AM172)

---

## 📘 Overview
The **Art Gallery Management System** is a database-driven Python application that simplifies the management of artists, artworks, exhibitions, and visitor data for an art gallery.

It uses **MySQL** as the backend database and **Python Tkinter** for the graphical user interface (GUI).  
This project demonstrates practical integration of SQL triggers, functions, and views with a real-time Python frontend.

---

## 🛠️ Tech Stack

| Component | Technology Used |
|------------|-----------------|
| Programming Language | Python 3 |
| GUI Framework | Tkinter |
| Database | MySQL |
| Database Connector | mysql-connector-python |
| Image Library | Pillow (PIL) |
| Version Control | Git & GitHub |

---

## 🗂️ Database Structure

### **Tables**
- `Artist`
- `Artwork`
- `Exhibition`
- `Visitor`
- `Purchase`
- `Insurance`
- `Attends`

### **Relationships**
- Each artist can have multiple artworks.
- Visitors can attend multiple exhibitions.
- Purchases and insurance policies are linked to artworks.

---

## ⚙️ Features
✅ Add, update, view, and delete records (CRUD operations)  
✅ GUI-based management using Python Tkinter  
✅ Trigger-based data validation (e.g., prevent deleting artists with artworks)  
✅ SQL function to count total artworks by an artist  
✅ SQL view for exhibition-based report  
✅ Real-time database connection via MySQL  
✅ Simple, user-friendly interface  

---

## 🧰 Installation and Setup

### **1️⃣ Prerequisites**
Install:
- [Python 3](https://www.python.org/downloads/)
- [MySQL Server](https://dev.mysql.com/downloads/)
- Required Python packages:
  ```bash
  pip install mysql-connector-python pillow requests

