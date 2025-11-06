# 🏗️ Steel Merchants Digital System

> **A smart inventory, sales, and automation web system for steel companies.**  
> Built with **Python (Django)** to simplify stock management, automate invoicing, and help business owners stay in control — anywhere, anytime.

---

## 🧠 Overview

Steel Merchants is a company that deals with different kinds of steel products:  
**rectangular tubes, square tubes, flat bars, deformed bars, round bars**, and more.  

This project provides a **complete digital solution** to:
- Track stock levels accurately
- Record sales automatically
- Generate PDF + QR code invoices instantly
- Alert owners when stock runs low
- Provide data-driven reports for smarter decisions

---

## ⚙️ Tech Stack

| Layer | Technology |
|-------|-------------|
| **Backend** | Python (Django) |
| **Database** | SQLite (default) — scalable to PostgreSQL |
| **Frontend** | HTML, CSS, Bootstrap |
| **Automation** | Django Signals |
| **PDF Generation** | ReportLab |
| **QR Codes** | Python `qrcode` library |
| **Version Control** | Git + GitHub |

---

## ✨ Features

✅ **Smart Stock Tracking**  
Automatically adjusts inventory when sales are recorded.

✅ **Sales & Invoicing System**  
Generates clean PDF invoices with QR verification.

✅ **Low Stock Alerts (coming soon)**  
Warns the owner via WhatsApp or Email when stock levels drop.

✅ **Analytics Dashboard (coming soon)**  
Shows revenue charts, best-selling products, and total profits.

✅ **User Roles**  
Admin, Cashier, and Manager permissions (planned feature).

✅ **Marketing Tools (future)**  
Integration for promotional SMS/email based on product sales data.

---

## 🧩 System Architecture

```plaintext
┌──────────────────────────────┐
│        Django Backend        │
│  (Inventory, Sales, Admin)   │
└────────────┬─────────────────┘
             │
             ▼
┌──────────────────────────────┐
│    Database (SQLite/Postgre) │
│   Stores Products & Sales    │
└────────────┬─────────────────┘
             │
             ▼
┌──────────────────────────────┐
│  Smart Logic Layer (Signals) │
│  Auto stock reduction, etc.  │
└────────────┬─────────────────┘
             │
             ▼
┌──────────────────────────────┐
│ Frontend (HTML / Bootstrap)  │
│ User UI + Admin Dashboard    │
└──────────────────────────────┘

