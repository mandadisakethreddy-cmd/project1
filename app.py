from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from database import get_db_connection, init_db
import os

app = Flask(__name__, static_folder='.')
CORS(app)  # Enable CORS for all routes

# Initialize Database on Startup
with app.app_context():
    init_db()

@app.route('/')
def serve_index():
    return send_from_directory('.', 'login.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('.', path)

# --- API ROUTES ---

@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    full_name = data.get('full_name')
    email = data.get('email')
    password = data.get('password') # In production, hash this password!

    if not all([full_name, email, password]):
        return jsonify({'error': 'Missing fields'}), 400

    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO users (full_name, email, password) VALUES (%s, %s, %s)', 
                       (full_name, email, password))
        conn.commit()
        return jsonify({'message': 'User registered successfully', 'success': True}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400
    finally:
        cursor.close()
        conn.close()

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')

    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM users WHERE email = %s AND password = %s', (email, password))
        user = cursor.fetchone()
        
        if user:
            return jsonify({'message': 'Login successful', 'success': True, 'user': user}), 200
        else:
            return jsonify({'error': 'Invalid credentials', 'success': False}), 401
    finally:
        cursor.close()
        conn.close()

@app.route('/api/resume', methods=['POST'])
def save_resume():
    data = request.json
    user_id = data.get('user_id')
    resume_data = data.get('resume_data') # Expecting JSON string or object (MySQL 5.7+ supports JSON)

    if not user_id:
        return jsonify({'error': 'User ID required'}), 400
    
    # Simple JSON serialization if it's a dict
    import json
    if isinstance(resume_data, dict):
        resume_data = json.dumps(resume_data)

    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        # Check if resume exists for user
        cursor.execute('SELECT id FROM resumes WHERE user_id = %s', (user_id,))
        existing = cursor.fetchone()

        if existing:
            cursor.execute('UPDATE resumes SET data = %s WHERE user_id = %s', (resume_data, user_id))
        else:
            cursor.execute('INSERT INTO resumes (user_id, data) VALUES (%s, %s)', (user_id, resume_data))
        
        conn.commit()
        return jsonify({'message': 'Resume saved successfully', 'success': True}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/api/resume/<int:user_id>', methods=['GET'])
def get_resume(user_id):
    conn = get_db_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT data FROM resumes WHERE user_id = %s', (user_id,))
        result = cursor.fetchone()
        
        if result and result['data']:
            import json
            # Ensure we return a JSON object, not a string if possible
            try:
                data = json.loads(result['data']) if isinstance(result['data'], str) else result['data']
            except:
                data = result['data']
            return jsonify({'resume_data': data, 'success': True}), 200
        else:
            return jsonify({'resume_data': None, 'success': True}), 200 # No resume yet
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
