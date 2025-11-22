const API_BASE = '';

// Check authentication on page load
document.addEventListener('DOMContentLoaded', () => {
    checkAuth();
});

// Authentication Functions
async function checkAuth() {
    try {
        const response = await fetch(`${API_BASE}/api/check-auth`);
        const data = await response.json();
        
        if (data.authenticated) {
            showApp(data.username);
            loadDashboard();
        } else {
            showAuthModal();
        }
    } catch (error) {
        console.error('Auth check failed:', error);
        showAuthModal();
    }
}

function showAuthModal() {
    document.getElementById('authModal').style.display = 'flex';
    document.getElementById('app').classList.add('hidden');
}

function showApp(username) {
    document.getElementById('authModal').style.display = 'none';
    document.getElementById('app').classList.remove('hidden');
    const usernameText = document.querySelector('.username-text');
    if (usernameText) {
        usernameText.textContent = username;
    }
}

function switchTab(tab) {
    // Update tab buttons
    document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');
    
    // Update tab content
    document.querySelectorAll('.tab-content').forEach(content => content.classList.remove('active'));
    document.getElementById(tab + 'Tab').classList.add('active');
    
    // Clear errors
    document.querySelectorAll('.error-message').forEach(err => {
        err.classList.remove('show');
        err.textContent = '';
    });
}

async function handleSignup(event) {
    event.preventDefault();
    const errorDiv = document.getElementById('signupError');
    
    const username = document.getElementById('signupUsername').value;
    const password = document.getElementById('signupPassword').value;
    const confirmPassword = document.getElementById('confirmPassword').value;
    
    try {
        const response = await fetch(`${API_BASE}/api/signup`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, password, confirm_password: confirmPassword })
        });
        
        const data = await response.json();
        
        if (data.success) {
            errorDiv.textContent = '';
            errorDiv.classList.remove('show');
            // Automatically log in after successful signup
            showApp(data.username || username);
            loadDashboard();
            document.getElementById('signupForm').reset();
        } else {
            errorDiv.textContent = data.message;
            errorDiv.classList.add('show');
        }
    } catch (error) {
        errorDiv.textContent = 'An error occurred. Please try again.';
        errorDiv.classList.add('show');
    }
}

async function handleLogin(event) {
    event.preventDefault();
    const errorDiv = document.getElementById('loginError');
    
    const username = document.getElementById('loginUsername').value;
    const password = document.getElementById('loginPassword').value;
    
    try {
        const response = await fetch(`${API_BASE}/api/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, password })
        });
        
        const data = await response.json();
        
        if (data.success) {
            errorDiv.textContent = '';
            errorDiv.classList.remove('show');
            showApp(username);
            loadDashboard();
            document.getElementById('loginForm').reset();
        } else {
            errorDiv.textContent = data.message;
            errorDiv.classList.add('show');
        }
    } catch (error) {
        errorDiv.textContent = 'An error occurred. Please try again.';
        errorDiv.classList.add('show');
    }
}

async function handleLogout() {
    try {
        const response = await fetch(`${API_BASE}/api/logout`, { 
            method: 'POST',
            credentials: 'include' // Include cookies for session management
        });
        
        const data = await response.json();
        
        if (data.success || response.ok) {
            // Clear the app and show login modal
            showAuthModal();
            // Reset all forms
            document.getElementById('loginForm').reset();
            document.getElementById('signupForm').reset();
            // Clear transactions list
            document.getElementById('transactionsList').innerHTML = '<p class="empty-state">No transactions yet. Add one above!</p>';
            // Reset dashboard stats
            document.getElementById('totalIncome').textContent = '₦0.00';
            document.getElementById('totalExpense').textContent = '₦0.00';
            document.getElementById('netBalance').textContent = '₦0.00';
            // Clear report
            document.getElementById('reportContent').innerHTML = '';
        } else {
            console.error('Logout failed:', data.message);
            // Still try to show auth modal even if logout response wasn't perfect
            showAuthModal();
        }
    } catch (error) {
        console.error('Logout failed:', error);
        // Still show auth modal even if there's an error
        showAuthModal();
    }
}

// Transaction Functions
async function loadDashboard() {
    await Promise.all([
        loadTransactions(),
        loadBalance(),
        loadReport()
    ]);
}

async function loadTransactions() {
    try {
        const response = await fetch(`${API_BASE}/api/transactions`);
        const data = await response.json();
        
        if (data.success) {
            displayTransactions(data.transactions);
        }
    } catch (error) {
        console.error('Failed to load transactions:', error);
    }
}

function displayTransactions(transactions) {
    const container = document.getElementById('transactionsList');
    
    if (transactions.length === 0) {
        container.innerHTML = '<p class="empty-state">No transactions yet. Add one above!</p>';
        return;
    }
    
    container.innerHTML = transactions.map((transaction, index) => `
        <div class="transaction-item">
            <div class="transaction-info">
                <div class="date"><i class="fas fa-calendar-alt"></i> ${formatDate(transaction.date)}</div>
                <div class="description">${transaction.description}</div>
                <span class="type ${transaction.type}">
                    <i class="fas ${transaction.type === 'income' ? 'fa-arrow-up' : 'fa-arrow-down'}"></i> ${transaction.type}
                </span>
            </div>
            <div class="transaction-amount ${transaction.type}">
                ${transaction.type === 'income' ? '+' : '-'}₦${parseFloat(transaction.amount).toFixed(2)}
            </div>
            <div class="transaction-actions">
                <button class="btn btn-edit" onclick="editTransaction(${index})"><i class="fas fa-edit"></i> Edit</button>
                <button class="btn btn-danger" onclick="deleteTransaction(${index})"><i class="fas fa-trash"></i> Delete</button>
            </div>
        </div>
    `).join('');
}

async function handleAddTransaction(event) {
    event.preventDefault();
    
    const type = document.getElementById('transactionType').value;
    const amount = parseFloat(document.getElementById('transactionAmount').value);
    const description = document.getElementById('transactionDescription').value;
    
    try {
        const response = await fetch(`${API_BASE}/api/transactions`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ type, amount, description })
        });
        
        const data = await response.json();
        
        if (data.success) {
            document.getElementById('transactionForm').reset();
            loadDashboard();
        } else {
            alert(data.message);
        }
    } catch (error) {
        alert('Failed to add transaction. Please try again.');
    }
}

async function deleteTransaction(index) {
    if (!confirm('Are you sure you want to delete this transaction?')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE}/api/transactions/${index}`, {
            method: 'DELETE'
        });
        
        const data = await response.json();
        
        if (data.success) {
            loadDashboard();
        } else {
            alert(data.message);
        }
    } catch (error) {
        alert('Failed to delete transaction. Please try again.');
    }
}

function editTransaction(index) {
    // Simple edit - in a real app, you'd have a proper edit modal
    const newType = prompt('Enter new type (income/expense):');
    const newAmount = parseFloat(prompt('Enter new amount:'));
    const newDescription = prompt('Enter new description:');
    
    if (newType && newAmount && newDescription) {
        updateTransaction(index, newType, newAmount, newDescription);
    }
}

async function updateTransaction(index, type, amount, description) {
    try {
        const response = await fetch(`${API_BASE}/api/transactions/${index}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ type, amount, description })
        });
        
        const data = await response.json();
        
        if (data.success) {
            loadDashboard();
        } else {
            alert(data.message);
        }
    } catch (error) {
        alert('Failed to update transaction. Please try again.');
    }
}

async function loadBalance() {
    try {
        const response = await fetch(`${API_BASE}/api/balance`);
        const data = await response.json();
        
        if (data.success) {
            // Balance is calculated from transactions, so we'll get it from the report
        }
    } catch (error) {
        console.error('Failed to load balance:', error);
    }
}

async function loadReport() {
    try {
        const reportContent = document.getElementById('reportContent');
        reportContent.innerHTML = '<p>Loading report...</p>';
        
        const response = await fetch(`${API_BASE}/api/report`);
        const data = await response.json();
        
        if (data.success) {
            const report = data.report;
            
            // Update dashboard stats
            document.getElementById('totalIncome').textContent = `₦${report.total_income.toFixed(2)}`;
            document.getElementById('totalExpense').textContent = `₦${report.total_expenses.toFixed(2)}`;
            document.getElementById('netBalance').textContent = `₦${report.net_balance.toFixed(2)}`;
            
            // Display report summary with remaining money
            let html = '<div class="report-summary">';
            html += '<h3><i class="fas fa-chart-line"></i> Financial Summary</h3>';
            html += '<div class="summary-grid">';
            html += `
                <div class="summary-item">
                    <div class="summary-label"><i class="fas fa-arrow-up"></i> Total Income</div>
                    <div class="summary-value income">₦${report.total_income.toFixed(2)}</div>
                </div>
                <div class="summary-item">
                    <div class="summary-label"><i class="fas fa-arrow-down"></i> Total Expenses</div>
                    <div class="summary-value expense">₦${report.total_expenses.toFixed(2)}</div>
                </div>
                <div class="summary-item highlight">
                    <div class="summary-label"><i class="fas fa-wallet"></i> Remaining Money</div>
                    <div class="summary-value remaining">₦${report.net_balance.toFixed(2)}</div>
                </div>
            `;
            html += '</div></div>';
            
            // Display category breakdown
            html += '<div class="category-breakdown"><h3><i class="fas fa-tags"></i> Category Breakdown</h3>';
            
            if (Object.keys(report.category_breakdown).length === 0) {
                html += '<p class="empty-state"><i class="fas fa-chart-bar"></i> No transactions to categorize yet.</p>';
            } else {
                for (const [category, amount] of Object.entries(report.category_breakdown)) {
                    html += `
                        <div class="category-item">
                            <span><i class="fas fa-tag"></i> ${category}</span>
                            <strong>₦${parseFloat(amount).toFixed(2)}</strong>
                        </div>
                    `;
                }
            }
            
            html += '</div>';
            reportContent.innerHTML = html;
        } else {
            reportContent.innerHTML = `<p class="error-message">Error: ${data.message || 'Failed to generate report'}</p>`;
        }
    } catch (error) {
        console.error('Failed to load report:', error);
        const reportContent = document.getElementById('reportContent');
        reportContent.innerHTML = `<p class="error-message">Error: Failed to load report. Please try again.</p>`;
    }
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString();
}

