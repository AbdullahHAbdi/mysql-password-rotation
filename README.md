# Python Mysql Credential Rotation 

## 📋 Overview
A Python automation script that securely rotates MySQL database passwords, demonstrating automated security credential management and database administration skills.

## 🎯 Purpose
This project showcases:
- Automated security credential rotation
- Python subprocess management for database operations
- Secure random password generation
- Database administration automation
- File I/O for credential storage

## ✨ Features
- Generates cryptographically random 20-character passwords
- Automatically updates MySQL root user credentials
- Securely stores new passwords in a local file
- Error handling and user feedback
- Cross-platform compatible (Windows/Mac/Linux)

## 🛠️ Technologies Used
- **Python 3.14.2** - Core scripting language
- **MySQL 8.0.45** - Database management system
- **subprocess module** - Execute MySQL commands from Python
- **random & string libraries** - Secure password generation

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- MySQL Server 8.0 or higher
- Command line access

### Setup Steps

1. **Clone the repository**
```bash
   git clone https://github.com/AbdullahHAbdi/mysql-password-rotation.git
   cd mysql-password-rotation
```

2. **Verify MySQL is installed**
```bash
   mysql --version
```

3. **Ensure you know your current MySQL root password**

## 🚀 Usage

### Run the script
```bash
python password_rotation.py
```

### What happens:
1. Script prompts for current MySQL password
2. Generates a secure random password
3. Updates MySQL root user credentials
4. Saves new password to `mysql_secret_password.txt`
5. Displays success message with new password

### Example Output
```
==================================================
    MySQL Password Rotation Script
==================================================

Enter the current MySQL password: ****

🔄 Changing MySQL password...

✅ SUCCESS! Password changed successfully!

==================================================
🔑 Your new MySQL password is:
   aB3xK9mN2pQ7rS4tV8wY
==================================================

💾 Password saved to: mysql_secret_password.txt

⚠️  IMPORTANT: Your old password will no longer work!
```

## 📸 Screenshots

### Initial MySQL Login
![Initial Login](screenshots/01_initial_login.png)

### Script Execution
![Script Success](screenshots/02_script_success.png)

### Password Saved
![Password File](screenshots/03_password_file.png)

### Verification
![New Password Works](screenshots/04_new_password_works.png)

## 🔐 Security Considerations

- **Never commit `mysql_secret_password.txt` to version control** - This file is excluded via `.gitignore`
- Password generation uses Python's `random` module (suitable for development; use `secrets` module for production)
- In production environments, integrate with secret managers:
  - AWS Secrets Manager
  - HashiCorp Vault
  - Azure Key Vault
- Implement additional authentication layers for production use
- Consider encrypting stored passwords

## 📅 Automation Options

### Schedule with Windows Task Scheduler
1. Open Task Scheduler
2. Create Basic Task
3. Set trigger (e.g., weekly)
4. Action: Start a program
5. Program: `python`
6. Arguments: `C:\path\to\password_rotation.py`

### Schedule with Cron (Linux/Mac)
```bash
# Edit crontab
crontab -e

# Run every Sunday at 2 AM
0 2 * * 0 /usr/bin/python3 /path/to/password_rotation.py
```

## 🔄 Future Enhancements

- [ ] Add password complexity options (length, special characters)
- [ ] Implement logging with timestamps
- [ ] Support for multiple database users
- [ ] Integration with cloud secret managers (AWS, Azure)
- [ ] Email notifications on password rotation
- [ ] Support for PostgreSQL and other databases
- [ ] Docker containerization
- [ ] Password strength validation
- [ ] Backup of previous passwords with encryption

## 🛠️ Troubleshooting

### "mysql: command not found"
- Ensure MySQL bin directory is in your system PATH
- Or use full path in script: `C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe`

### "Access Denied" error
- Verify current password is correct
- Check MySQL user has ALTER USER privileges

### Script hangs or no output
- Check MySQL service is running
- Verify network connectivity to MySQL server

## 🤝 Contributing
Contributions, issues, and feature requests are welcome!

## 📄 License
This project is [MIT](LICENSE) licensed.

## 👤 Author

**Abdullah Abdi**
- GitHub: [@AbdullahHAbdi](https://github.com/AbdullahHAbdi)

## 🙏 Acknowledgments

- Inspired by database security best practices
- Thanks to the Python and MySQL communities

---

⭐ **Star this repo if you find it helpful!**
