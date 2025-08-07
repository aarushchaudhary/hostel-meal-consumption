from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from bson.objectid import ObjectId
from datetime import datetime

app = Flask(__name__)

# MongoDB setup
client = MongoClient("mongodb://localhost:27017/")
db = client.hostel_db
meals = db.meal_consumption

@app.route('/')
def index():
    # 1) Raw meal entries
    records = meals.find().sort([("date", 1), ("student_id", 1)])

    # 2) Aggregated summary: total meals per student per day
    pipeline_meals_per_student = [
        {
            "$group": {
                "_id": {"student_id": "$student_id", "date": "$date"},
                "count": {"$sum": 1}
            }
        },
        {"$sort": {"_id.date": 1, "_id.student_id": 1}}
    ]
    summary = list(meals.aggregate(pipeline_meals_per_student))

    # 3) Students per meal type per day (distinct student count)
    pipeline_students_per_meal = [
        {
            "$group": {
                "_id": {"date": "$date", "meal_type": "$meal_type"},
                "students": {"$addToSet": "$student_id"}
            }
        },
        {
            "$project": {
                "_id": 1,
                "studentsCount": {"$size": "$students"}
            }
        },
        {"$sort": {"_id.date": 1, "_id.meal_type": 1}}
    ]
    students_summary = list(meals.aggregate(pipeline_students_per_meal))

    return render_template(
        'index.html',
        records=records,
        summary=summary,
        students_summary=students_summary
    )

@app.route('/add', methods=('GET','POST'))
def add():
    if request.method == 'POST':
        meals.insert_one({
            "student_id": request.form['student_id'],
            "date": datetime.strptime(request.form['date'], '%Y-%m-%d'),
            "meal_type": request.form['meal_type']
        })
        return redirect(url_for('index'))
    return render_template('form.html', action="Add", record={})

@app.route('/edit/<id>', methods=('GET','POST'))
def edit(id):
    rec = meals.find_one({"_id": ObjectId(id)})
    if request.method == 'POST':
        meals.update_one(
            {"_id": ObjectId(id)},
            {"$set": {
                "student_id": request.form['student_id'],
                "date": datetime.strptime(request.form['date'], '%Y-%m-%d'),
                "meal_type": request.form['meal_type']
            }}
        )
        return redirect(url_for('index'))
    rec['date'] = rec['date'].strftime('%Y-%m-%d')
    return render_template('form.html', action="Edit", record=rec)

@app.route('/delete/<id>', methods=('POST',))
def delete(id):
    meals.delete_one({"_id": ObjectId(id)})
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
