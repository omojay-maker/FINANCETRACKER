import sys
import os
from pathlib import Path

# Add parent directory to path to allow imports
parent_dir = Path(__file__).parent.parent
sys.path.insert(0, str(parent_dir))

from flask import Flask, request, jsonify, session, render_template, redirect, url_for
from flask_cors import CORS
from core.user import User
from core.transaction import Transaction
from core.report import Report
from database.db_manager import DBManager

app = Flask(__name__, template_folder='../templates', static_folder='../static')
# Use environment variable for secret key in production, or generate one
app.secret_key = os.environ.get('SECRET_KEY', os.urandom(24).hex())
# Configure session to work with cookies
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
CORS(app, supports_credentials=True)

# Initialize systems
user_db = DBManager("User.json")
user_system = User(user_db)
transaction_system = Transaction()
report_system = None


# ============ AUTHENTICATION ROUTES ============

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')


@app.route('/api/signup', methods=['POST'])
def signup():
    """User signup endpoint - automatically logs in after signup"""
    data = request.json
    username = data.get('username', '').strip()
    password = data.get('password', '').strip()
    confirm_password = data.get('confirm_password', '').strip()
    
    if not username or not password:
        return jsonify({'success': False, 'message': 'Username and password are required'}), 400
    
    if password != confirm_password:
        return jsonify({'success': False, 'message': 'Passwords do not match'}), 400
    
    result = user_system.signup(username, password, confirm_password)
    if result['success']:
        # Automatically log in the user after successful signup
        session['user_id'] = username
        session['logged_in'] = True
        return jsonify({'success': True, 'message': 'Signup successful! You are now logged in.', 'username': username}), 201
    else:
        return jsonify(result), 400


@app.route('/api/login', methods=['POST'])
def login():
    """User login endpoint"""
    data = request.json
    username = data.get('username', '').strip()
    password = data.get('password', '').strip()
    
    if not username or not password:
        return jsonify({'success': False, 'message': 'Username and password are required'}), 400
    
    result = user_system.login(username, password)
    if result['success']:
        session['user_id'] = username
        session['logged_in'] = True
        return jsonify(result), 200
    else:
        return jsonify(result), 401


@app.route('/api/logout', methods=['POST'])
def logout():
    """User logout endpoint"""
    try:
        if 'user_id' in session:
            username = session.get('user_id')
            session.clear()
            return jsonify({'success': True, 'message': f'Logged out successfully. Goodbye {username}!'}), 200
        else:
            # Even if not logged in, return success to allow frontend to reset
            return jsonify({'success': True, 'message': 'Logged out successfully'}), 200
    except Exception as e:
        # Clear session even if there's an error
        session.clear()
        return jsonify({'success': True, 'message': 'Logged out successfully'}), 200


@app.route('/api/check-auth', methods=['GET'])
def check_auth():
    """Check if user is authenticated"""
    if 'user_id' in session and session.get('logged_in'):
        return jsonify({'authenticated': True, 'username': session['user_id']}), 200
    return jsonify({'authenticated': False}), 401


@app.route('/api/delete-account', methods=['POST'])
def delete_account():
    """Delete user account"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Not logged in'}), 401
    
    data = request.json
    password = data.get('password', '').strip()
    
    if not password:
        return jsonify({'success': False, 'message': 'Password is required'}), 400
    
    result = user_system.delete(session['user_id'], password)
    if result['success']:
        session.clear()
    return jsonify(result), 200 if result['success'] else 400


# ============ TRANSACTION ROUTES ============

@app.route('/api/transactions', methods=['GET'])
def get_transactions():
    """Get all transactions for the logged-in user"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Not logged in'}), 401
    
    transactions = transaction_system.get_transactions(session['user_id'])
    return jsonify({'success': True, 'transactions': transactions}), 200


@app.route('/api/transactions', methods=['POST'])
def add_transaction():
    """Add a new transaction"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Not logged in'}), 401
    
    data = request.json
    t_type = data.get('type', '').strip().lower()
    amount = data.get('amount', 0)
    description = data.get('description', '').strip()
    
    if not t_type or t_type not in ['income', 'expense']:
        return jsonify({'success': False, 'message': 'Type must be income or expense'}), 400
    
    if not amount or amount <= 0:
        return jsonify({'success': False, 'message': 'Amount must be greater than 0'}), 400
    
    result = transaction_system.add_transaction(session['user_id'], t_type, amount, description)
    return jsonify(result), 201 if result['success'] else 400


@app.route('/api/transactions/<int:index>', methods=['PUT'])
def update_transaction(index):
    """Update a transaction by index"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Not logged in'}), 401
    
    data = request.json
    t_type = data.get('type', '').strip().lower()
    amount = data.get('amount', 0)
    description = data.get('description', '').strip()
    
    if not t_type or t_type not in ['income', 'expense']:
        return jsonify({'success': False, 'message': 'Type must be income or expense'}), 400
    
    if not amount or amount <= 0:
        return jsonify({'success': False, 'message': 'Amount must be greater than 0'}), 400
    
    result = transaction_system.update_transaction(session['user_id'], index, t_type, amount, description)
    return jsonify(result), 200 if result['success'] else 400


@app.route('/api/transactions/<int:index>', methods=['DELETE'])
def delete_transaction(index):
    """Delete a transaction by index"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Not logged in'}), 401
    
    result = transaction_system.delete_transaction(session['user_id'], index)
    return jsonify(result), 200 if result['success'] else 400


@app.route('/api/balance', methods=['GET'])
def get_balance():
    """Get user balance"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Not logged in'}), 401
    
    balance = transaction_system.get_balance(session['user_id'])
    return jsonify({'success': True, 'balance': balance}), 200


# ============ REPORT ROUTES ============

@app.route('/api/report', methods=['GET'])
def get_report():
    """Get financial report"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Not logged in'}), 401
    
    try:
        global report_system
        # Always create a new Report instance to ensure fresh data
        report_system = Report(session['user_id'])
        report_data = report_system.get_report_data()
        return jsonify({'success': True, 'report': report_data}), 200
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error generating report: {str(e)}'}), 500


@app.route('/api/report/date-range', methods=['POST'])
def get_transactions_by_date():
    """Get transactions within a date range"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Not logged in'}), 401
    
    data = request.json
    start_date = data.get('start_date', '')
    end_date = data.get('end_date', '')
    
    if not start_date or not end_date:
        return jsonify({'success': False, 'message': 'Start date and end date are required'}), 400
    
    global report_system
    if report_system is None or report_system.user_id != session['user_id']:
        report_system = Report(session['user_id'])
    
    transactions = report_system.transactions_by_date(start_date, end_date)
    return jsonify({'success': True, 'transactions': transactions}), 200


if __name__ == '__main__':
    app.run(debug=True, port=5000)

