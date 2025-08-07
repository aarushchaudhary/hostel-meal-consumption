# Hostel Meal Consumption Tracker

A simple Flask web application for recording and aggregating hostel meal data. Users can perform CRUD operations on individual meal entries (breakfast/lunch/dinner) and view aggregated summaries:

- **Raw Meal Entries**: List of all meal records.  
- **Meals per Student per Day**: Total meals each student had on each date.  
- **Students per Meal Type per Day**: Number of distinct students who took each meal on each date.

<p align="center">
  <img src="static/media/app.png" alt="App Screenshot" width="600">
</p>

---

## 🛠️ Tech Stack

- **Backend**: Python, Flask  
- **Database**: MongoDB (via PyMongo)  
- **Frontend**: HTML, CSS  
- **Styling**: Custom CSS (NMIMS-style ribbon, centered cards, sticky footer)

---

## ⚙️ Prerequisites

- Python 3.7+  
- MongoDB (Community or Atlas)  
- pip (Python package manager)

---

## 🚀 Installation & Setup

1. **Clone the repository**  
   ```bash
   git clone https://github.com/aarushchaudhary/hostel-meal-consumption.git
   cd hostel-meal-consumption
