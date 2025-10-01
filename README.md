# Bank Management System

A Python-based bank management system with three different implementations showcasing progressive complexity and features.

## 📁 Project Structure

- **basic/** - Simple in-memory bank management system
- **basic_with_db/** - Basic system with MySQL database integration
- **intermediate_with_db/** - Advanced system with user authentication and role-based access

## ✨ Features

### Basic Version
- Create bank accounts
- Deposit and withdraw money
- Check balance
- View account information
- In-memory storage (no database)

### Basic with Database
- All basic features
- MySQL database integration
- Persistent data storage
- Account management with database

### Intermediate with Database
- User authentication system
- Role-based access control (Admin/User)
- Secure login with PIN
- Admin dashboard to view all accounts
- User-specific account operations
- MySQL database with relational design

## 🛠️ Technologies Used

- Python 3.x
- MySQL
- mysql-connector-python

## 📋 Prerequisites

- Python 3.7 or higher
- MySQL Server 8.0 or higher
- pip (Python package manager)

## 🚀 Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/bank-management-system.git
cd bank-management-system
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

3. Set up MySQL database:
```bash
mysql -u root -p < database/schema.sql
```

4. Update database credentials in the Python files:
```python
db_manager = DBManager(
    host="localhost",
    user="your_username",
    password="your_password",
    database="bank_db"
)
```

## 💻 Usage

### Running Basic Version
```bash
cd basic
python bank_basic.py
```

### Running Basic with Database
```bash
cd basic_with_db
python bank_db.py
```

### Running Intermediate with Database
```bash
cd intermediate_with_db
python bank_management_db.py
```

## 📊 Database Schema

### For basic_with_db:
- **accounts** table: account_no, name, pin, balance

### For intermediate_with_db:
- **users** table: user_id, username, pin, role
- **accounts** table: account_no, balance, user_id (foreign key)

## 🔐 Default Admin Access (Intermediate Version)

To create an admin user, run this SQL command:
```sql
INSERT INTO users (username, pin, role) VALUES ('admin', '0000', 'admin');
```

Then login with:
- Username: admin
- PIN: 0000

## 🎯 Features Comparison

| Feature | Basic | Basic + DB | Intermediate + DB |
|---------|-------|------------|-------------------|
| Account Creation | ✅ | ✅ | ✅ |
| Deposit/Withdraw | ✅ | ✅ | ✅ |
| Balance Check | ✅ | ✅ | ✅ |
| Database Storage | ❌ | ✅ | ✅ |
| User Authentication | ❌ | ❌ | ✅ |
| Role-based Access | ❌ | ❌ | ✅ |
| Admin Dashboard | ❌ | ❌ | ✅ |

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👤 Author

Your Name
- GitHub: [@SURYANARAYANA B G](https://github.com/Suryanarayana3606)

## 🙏 Acknowledgments

- Thanks to the Python and MySQL communities
- Inspired by real-world banking systems