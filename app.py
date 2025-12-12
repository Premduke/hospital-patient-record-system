import os
from flask import Flask, render_template, request, redirect, url_for, flash
import pymysql
from datetime import datetime

# Load config from environment variables for safety
DB_HOST = os.getenv('DB_HOST', '127.0.0.1')
DB_USER = os.getenv('DB_USER', 'root')
DB_PASS = os.getenv('DB_PASS', '')
DB_NAME = os.getenv('DB_NAME', 'hospital_db')

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET', 'change-me-to-a-secret')

DB_CONFIG = {
    'host': '127.0.0.1',
    'user': 'hospital_user',
    'password': 'Paapu1726',
    'db': 'hospital_db',
    'cursorclass': pymysql.cursors.DictCursor
}


def get_conn():
    return pymysql.connect(**DB_CONFIG)

@app.route('/')
def index():
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM patients ORDER BY created_at DESC")
            patients = cur.fetchall()
    finally:
        conn.close()
    return render_template('index.html', patients=patients)

@app.route('/add', methods=['GET','POST'])
def add_patient():
    if request.method == 'POST':
        patient_id = request.form.get('patient_id').strip()
        name = request.form.get('name').strip()
        age = request.form.get('age') or None
        gender = request.form.get('gender') or None
        address = request.form.get('address') or None
        contact = request.form.get('contact') or None
        admission_date = request.form.get('admission_date') or None
        status = request.form.get('status') or 'admitted'
        notes = request.form.get('notes') or None

        conn = get_conn()
        try:
            with conn.cursor() as cur:
                sql = (
                    "INSERT INTO patients "
                    "(patient_id, name, age, gender, address, contact, admission_date, status, notes) "
                    "VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)"
                )
                cur.execute(sql, (patient_id, name, age, gender, address, contact, admission_date, status, notes))
            conn.commit()
            flash('Patient added successfully', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            conn.rollback()
            flash(f'Error adding patient: {e}', 'danger')
        finally:
            conn.close()
    return render_template('add_patient.html')

@app.route('/edit/<int:id>', methods=['GET','POST'])
def edit_patient(id):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            if request.method == 'POST':
                patient_id = request.form.get('patient_id').strip()
                name = request.form.get('name').strip()
                age = request.form.get('age') or None
                gender = request.form.get('gender') or None
                address = request.form.get('address') or None
                contact = request.form.get('contact') or None
                admission_date = request.form.get('admission_date') or None
                discharge_date = request.form.get('discharge_date') or None
                status = request.form.get('status') or 'admitted'
                notes = request.form.get('notes') or None

                sql = ("""
                    UPDATE patients SET patient_id=%s, name=%s, age=%s, gender=%s, address=%s,
                    contact=%s, admission_date=%s, discharge_date=%s, status=%s, notes=%s
                    WHERE id=%s
                """)
                cur.execute(sql, (patient_id, name, age, gender, address, contact, admission_date, discharge_date, status, notes, id))
                conn.commit()
                flash('Patient updated successfully', 'success')
                return redirect(url_for('index'))

            cur.execute('SELECT * FROM patients WHERE id=%s', (id,))
            patient = cur.fetchone()
    finally:
        conn.close()

    if not patient:
        flash('Patient not found', 'warning')
        return redirect(url_for('index'))

    return render_template('edit_patient.html', patient=patient)

@app.route('/delete/<int:id>', methods=['POST'])
def delete_patient(id):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute('DELETE FROM patients WHERE id=%s', (id,))
        conn.commit()
        flash('Patient deleted', 'success')
    except Exception as e:
        conn.rollback()
        flash(f'Error deleting patient: {e}', 'danger')
    finally:
        conn.close()
    return redirect(url_for('index'))

@app.route('/view/<int:id>')
def view_patient(id):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute('SELECT * FROM patients WHERE id=%s', (id,))
            patient = cur.fetchone()
    finally:
        conn.close()
    if not patient:
        flash('Patient not found', 'warning')
        return redirect(url_for('index'))
    return render_template('view_patient.html', patient=patient)

@app.route('/search')
def search():
    q = request.args.get('q','').strip()
    results = []
    if q:
        conn = get_conn()
        try:
            with conn.cursor() as cur:
                like = f"%{q}%"
                cur.execute("SELECT * FROM patients WHERE name LIKE %s OR patient_id LIKE %s", (like, like))
                results = cur.fetchall()
        finally:
            conn.close()
    return render_template('index.html', patients=results, q=q)

if __name__ == '__main__':
    app.run(debug=True)
