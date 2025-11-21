# Finance Tracker

A personal finance tracking application with both CLI and Web interfaces.

## Features

- User authentication (signup/login)
- Add, view, edit, and delete transactions
- Track income and expenses
- Generate financial reports
- View balance and category breakdowns
- Modern web interface

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

### Web Interface (Recommended)

Run the Flask web server:
```bash
python run.py
```

Then open your browser and navigate to:
```
http://localhost:5000
```

### Command Line Interface

Run the CLI version:
```bash
python main.py
```

## Project Structure

```
FinanaceTracker/
├── api/              # Flask API backend
│   └── app.py       # Main Flask application
├── core/            # Core business logic
│   ├── user.py      # User management
│   ├── transaction.py  # Transaction management
│   └── report.py    # Report generation
├── database/        # Database management
│   └── db_manager.py
├── templates/       # HTML templates
│   └── index.html
├── static/          # CSS and JavaScript
│   ├── style.css
│   └── app.js
├── main.py          # CLI entry point
├── run.py           # Web server entry point
└── requirements.txt  # Python dependencies
```

## Usage

### Web Interface

1. Start the server: `python run.py`
2. Open `http://localhost:5000` in your browser
3. Sign up for a new account or login
4. Add transactions and view your financial data

### CLI Interface

1. Run: `python main.py`
2. Follow the menu prompts to:
   - Sign up or login
   - Add/view/edit/delete transactions
   - Generate reports
   - View balance

## API Endpoints

- `POST /api/signup` - Create new user account
- `POST /api/login` - User login
- `POST /api/logout` - User logout
- `GET /api/check-auth` - Check authentication status
- `GET /api/transactions` - Get all transactions
- `POST /api/transactions` - Add new transaction
- `PUT /api/transactions/<index>` - Update transaction
- `DELETE /api/transactions/<index>` - Delete transaction
- `GET /api/balance` - Get user balance
- `GET /api/report` - Get financial report

## Technologies

- Python 3
- Flask (Web framework)
- bcrypt (Password hashing)
- HTML/CSS/JavaScript (Frontend)

