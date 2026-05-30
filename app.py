from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_mysqldb import MySQL
from functools import wraps
import MySQLdb.cursors
import re
import os
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'

# MySQL Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'hostel_db'

mysql = MySQL(app)

# Login decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'loggedin' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Admin decorator
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'loggedin' not in session or session['role'] not in ['admin', 'warden']:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Authentication Routes
@app.route('/')
def index():
    if 'loggedin' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        cursor.execute('SELECT * FROM users WHERE username = %s', (username,))
        user = cursor.fetchone()
        cursor.close()
        
        if user and check_password_hash(user['password'], password):
            session['loggedin'] = True
            session['user_id'] = user['user_id']
            session['username'] = user['username']
            session['role'] = user['role']
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', error='Invalid username or password')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# Dashboard
@app.route('/dashboard')
@login_required
def dashboard():
    cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    
    # Get statistics
    cursor.execute('SELECT COUNT(*) as total FROM students')
    total_students = cursor.fetchone()['total']
    
    cursor.execute('SELECT COUNT(*) as total FROM rooms')
    total_rooms = cursor.fetchone()['total']
    
    cursor.execute('SELECT COUNT(*) as available FROM rooms WHERE status = "Available"')
    available_rooms = cursor.fetchone()['available']
    
    cursor.execute('SELECT SUM(amount) as total_pending FROM fees WHERE status = "Pending"')
    pending_fees = cursor.fetchone()['total_pending'] or 0
    
    cursor.close()
    
    return render_template('dashboard.html', 
                         total_students=total_students,
                         total_rooms=total_rooms,
                         available_rooms=available_rooms,
                         pending_fees=pending_fees)

# Student Management
@app.route('/students')
@login_required
def students():
    cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    cursor.execute('SELECT * FROM students')
    students = cursor.fetchall()
    cursor.close()
    return render_template('students.html', students=students)

@app.route('/students/add', methods=['GET', 'POST'])
@admin_required
def add_student():
    if request.method == 'POST':
        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        
        data = {
            'registration_number': request.form.get('registration_number'),
            'first_name': request.form.get('first_name'),
            'last_name': request.form.get('last_name'),
            'email': request.form.get('email'),
            'phone': request.form.get('phone'),
            'date_of_birth': request.form.get('date_of_birth'),
            'gender': request.form.get('gender'),
            'address': request.form.get('address'),
            'city': request.form.get('city'),
            'state': request.form.get('state'),
            'postal_code': request.form.get('postal_code'),
            'country': request.form.get('country'),
            'parent_name': request.form.get('parent_name'),
            'parent_phone': request.form.get('parent_phone'),
            'admission_date': request.form.get('admission_date')
        }
        
        cursor.execute('''INSERT INTO students 
            (registration_number, first_name, last_name, email, phone, date_of_birth, 
            gender, address, city, state, postal_code, country, parent_name, parent_phone, admission_date)
            VALUES (%(registration_number)s, %(first_name)s, %(last_name)s, %(email)s, %(phone)s, 
            %(date_of_birth)s, %(gender)s, %(address)s, %(city)s, %(state)s, %(postal_code)s, 
            %(country)s, %(parent_name)s, %(parent_phone)s, %(admission_date)s)''', data)
        
        mysql.connection.commit()
        cursor.close()
        return redirect(url_for('students'))
    
    return render_template('add_student.html')

# Room Management
@app.route('/rooms')
@login_required
def rooms():
    cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    cursor.execute('SELECT * FROM rooms')
    rooms = cursor.fetchall()
    cursor.close()
    return render_template('rooms.html', rooms=rooms)

@app.route('/rooms/add', methods=['GET', 'POST'])
@admin_required
def add_room():
    if request.method == 'POST':
        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        
        data = {
            'room_number': request.form.get('room_number'),
            'floor_number': request.form.get('floor_number'),
            'room_type': request.form.get('room_type'),
            'capacity': request.form.get('capacity'),
            'rent_amount': request.form.get('rent_amount'),
            'amenities': request.form.get('amenities')
        }
        
        cursor.execute('''INSERT INTO rooms 
            (room_number, floor_number, room_type, capacity, rent_amount, amenities)
            VALUES (%(room_number)s, %(floor_number)s, %(room_type)s, %(capacity)s, %(rent_amount)s, %(amenities)s)''', data)
        
        mysql.connection.commit()
        cursor.close()
        return redirect(url_for('rooms'))
    
    return render_template('add_room.html')

# Allocations
@app.route('/allocations')
@login_required
def allocations():
    cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    cursor.execute('''SELECT a.*, s.first_name, s.last_name, r.room_number 
                      FROM allocations a
                      JOIN students s ON a.student_id = s.student_id
                      JOIN rooms r ON a.room_id = r.room_id''')
    allocations = cursor.fetchall()
    cursor.close()
    return render_template('allocations.html', allocations=allocations)

@app.route('/allocations/add', methods=['GET', 'POST'])
@admin_required
def add_allocation():
    cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    
    if request.method == 'POST':
        data = {
            'student_id': request.form.get('student_id'),
            'room_id': request.form.get('room_id'),
            'allocation_date': request.form.get('allocation_date'),
            'expected_checkout_date': request.form.get('expected_checkout_date')
        }
        
        cursor.execute('''INSERT INTO allocations 
            (student_id, room_id, allocation_date, expected_checkout_date)
            VALUES (%(student_id)s, %(room_id)s, %(allocation_date)s, %(expected_checkout_date)s)''', data)
        
        # Update room occupancy
        cursor.execute('UPDATE rooms SET current_occupancy = current_occupancy + 1 WHERE room_id = %s', 
                      (data['room_id'],))
        
        mysql.connection.commit()
        cursor.close()
        return redirect(url_for('allocations'))
    
    cursor.execute('SELECT * FROM students')
    students = cursor.fetchall()
    cursor.execute('SELECT * FROM rooms WHERE status = "Available"')
    rooms = cursor.fetchall()
    cursor.close()
    
    return render_template('add_allocation.html', students=students, rooms=rooms)

# Fees Management
@app.route('/fees')
@login_required
def fees():
    cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    cursor.execute('''SELECT f.*, s.first_name, s.last_name 
                      FROM fees f
                      JOIN students s ON f.student_id = s.student_id''')
    fees = cursor.fetchall()
    cursor.close()
    return render_template('fees.html', fees=fees)

# Maintenance Requests
@app.route('/maintenance')
@login_required
def maintenance():
    cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    cursor.execute('''SELECT m.*, s.first_name, s.last_name, r.room_number 
                      FROM maintenance_requests m
                      JOIN students s ON m.student_id = s.student_id
                      JOIN rooms r ON m.room_id = r.room_id''')
    requests = cursor.fetchall()
    cursor.close()
    return render_template('maintenance.html', requests=requests)

@app.route('/maintenance/add', methods=['GET', 'POST'])
@login_required
def add_maintenance():
    if request.method == 'POST':
        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        
        data = {
            'student_id': session.get('user_id'),
            'room_id': request.form.get('room_id'),
            'complaint_type': request.form.get('complaint_type'),
            'description': request.form.get('description'),
            'priority': request.form.get('priority')
        }
        
        cursor.execute('''INSERT INTO maintenance_requests 
            (student_id, room_id, complaint_type, description, priority)
            VALUES (%(student_id)s, %(room_id)s, %(complaint_type)s, %(description)s, %(priority)s)''', data)
        
        mysql.connection.commit()
        cursor.close()
        return redirect(url_for('maintenance'))
    
    return render_template('add_maintenance.html')

# Leave Requests
@app.route('/leave')
@login_required
def leave():
    cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    cursor.execute('''SELECT l.*, s.first_name, s.last_name 
                      FROM leave_requests l
                      JOIN students s ON l.student_id = s.student_id''')
    leaves = cursor.fetchall()
    cursor.close()
    return render_template('leave.html', leaves=leaves)

if __name__ == '__main__':
    app.run(debug=True)