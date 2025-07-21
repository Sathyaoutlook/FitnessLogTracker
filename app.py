from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your_fitness_secret_key'

workout_logs = [
    {
        "id": 1,
        "date": datetime(2023, 7, 18),
        "type": "Strength Training",
        "duration": 60,
        "calories": 400,
        "notes": "Leg day: squats, deadlifts, lunges"
    },
    {
        "id": 2,
        "date": datetime(2023, 7, 19),
        "type": "Cardio",
        "duration": 30,
        "calories": 300,
        "notes": "Morning run in the park"
    },
    {
        "id": 3,
        "date": datetime(2023, 7, 20),
        "type": "Yoga",
        "duration": 45,
        "calories": 150,
        "notes": "Evening relaxation yoga"
    }
]

next_log_id = len(workout_logs) + 1 if workout_logs else 1

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/add_workout', methods=['GET', 'POST'])
def add_workout():
    global next_log_id
    if request.method == 'POST':
        date_str = request.form.get('date', '').strip()
        workout_type = request.form.get('type', '').strip()
        duration_str = request.form.get('duration', '').strip()
        calories_str = request.form.get('calories', '').strip()
        notes = request.form.get('notes', '').strip()

        if not date_str or not workout_type or not duration_str:
            flash("Date, Workout Type, and Duration are required!", 'danger')
            return render_template('add_workout.html',
                                   date_str=date_str, workout_type=workout_type,
                                   duration_str=duration_str, calories_str=calories_str,
                                   notes=notes)
        
        try:
            log_date = datetime.strptime(date_str, '%Y-%m-%d')
            duration = int(duration_str)
            calories = int(calories_str) if calories_str else 0
        except ValueError:
            flash("Invalid date, duration, or calorie format. Please check your inputs.", 'danger')
            return render_template('add_workout.html',
                                   date_str=date_str, workout_type=workout_type,
                                   duration_str=duration_str, calories_str=calories_str,
                                   notes=notes)

        new_log = {
            "id": next_log_id,
            "date": log_date,
            "type": workout_type,
            "duration": duration,
            "calories": calories,
            "notes": notes
        }
        workout_logs.append(new_log)
        next_log_id += 1
        flash("Workout log added successfully!", 'success')
        return redirect(url_for('workout_logs'))
    return render_template('add_workout.html')

@app.route('/logs')
def workout_logs():
    sorted_logs = sorted(workout_logs, key=lambda x: x['date'], reverse=True)
    return render_template('workout_logs.html', logs=sorted_logs)

@app.route('/log/<int:log_id>')
def log_detail(log_id):
    log = next((l for l in workout_logs if l['id'] == log_id), None)
    if log:
        return render_template('log_detail.html', log=log)
    flash('Workout log not found!', 'danger')
    return redirect(url_for('workout_logs'))

@app.route('/delete_log/<int:log_id>')
def delete_log(log_id):
    global workout_logs
    original_len = len(workout_logs)
    workout_logs = [l for l in workout_logs if l['id'] != log_id]
    
    if len(workout_logs) < original_len:
        flash("Workout log deleted successfully!", 'success')
    else:
        flash("Workout log not found.", 'danger')
    
    return redirect(url_for('workout_logs'))

if __name__ == '__main__':
    app.run(debug=True, port=5019)