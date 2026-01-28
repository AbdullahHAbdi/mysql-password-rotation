import subprocess
import string
import random

print("=" * 50)
print("    MySQL Password Rotation Script")
print("=" * 50)
print()

# Get current password from user input
current_password = input("Enter the current MySQL password: ")

# Generate a new password
new_password = ''.join(random.choice(string.ascii_letters + string.digits) for i in range(20))

print("\n🔄 Changing MySQL password...")

# Change MySQL password using subprocess
command = [
    r'C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe',
    '-u', 'root',
    '-p' + current_password,
    '-e', f"ALTER USER 'root'@'localhost' IDENTIFIED BY '{new_password}';"
]

# Run the command
result = subprocess.run(command, capture_output=True, text=True)

# Check if it worked
if result.returncode == 0:
    print("\n✅ SUCCESS! Password changed successfully!")
    print("\n" + "=" * 50)
    print(f"🔑 Your new MySQL password is:")
    print(f"   {new_password}")
    print("=" * 50)
    
    # Save to file
    with open('mysql_secret_password.txt', 'w') as f:
        f.write(new_password)
    
    print(f"\n💾 Password saved to: mysql_secret_password.txt")
    print("\n⚠️  IMPORTANT: Your old password will no longer work!")
    
else:
    print("\n❌ ERROR: Failed to change password")
    print(f"Details: {result.stderr}")