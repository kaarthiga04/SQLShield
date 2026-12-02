# SQLShield – SQL Injection Detection & Prevention System

## Project Overview
SQLShield is a lightweight web-based security application designed to detect and prevent SQL injection attacks and protect sensitive user information.

It combines input validation, secure database queries, AES-256 encryption, and capability-code authorization to provide multiple layers of protection against unauthorized access and data leaks.

## Live Application
🌐 https://sqlshield-pa8z.onrender.com/

## Key Features

- **SQL Injection Detection:** Identifies suspicious and malicious user inputs.
- **Attack Prevention:** Blocks detected SQL injection attempts.
- **AES-256 Encryption:** Encrypts sensitive information before storage.
- **Secure Password Storage:** Uses password hashing to protect user credentials.
- **Capability Code Authorization:** Verifies access using a secure capability code.
- **Parameterized SQL Queries:** Prevents malicious input from being executed as SQL commands.
- **Double-Layer Security:** Combines attack detection with secure database operations.
- **Security Logging:** Records detected attack attempts.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite | Database |
| HTML | Frontend structure |
| CSS | User interface design |
| AES-256 | Sensitive data encryption |
| Werkzeug | Password hashing |
| Git & GitHub | Version control |
| Render | Cloud deployment |

## Security Architecture

1. User submits information through the web interface.
2. Input validation checks the submitted data.
3. SQL injection detection identifies malicious patterns.
4. Suspicious requests are blocked.
5. Capability-code authorization verifies access.
6. Parameterized queries safely interact with the database.
7. Sensitive information is encrypted before storage.

## Testing and Verification

| Test Case | Expected Result | Status |
|---|---|---|
| Valid user registration with correct capability code | SECURITY VERIFIED | PASSED |
| Incorrect capability code | ACCESS DENIED | PASSED |
| SQL injection attempt | ATTACK BLOCKED | PASSED |
| AES-256 encryption and decryption | Successful encryption and decryption | PASSED |
| Double-layer security verification | Malicious input blocked | PASSED |

## Installation and Execution

1. Clone the repository:

   ```bash
   git clone https://github.com/kaarthiga04/SQLShield.git
   ```

2. Navigate into the project:

   ```bash
   cd SQLShield
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate the environment (Windows):

   ```bash
   venv\Scripts\activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Run the application:

   ```bash
   python app.py
   ```

7. Open your browser:

   ```text
   http://127.0.0.1:5000/
   ```

**Configuration note:** Keep encryption keys and capability secrets out of GitHub. Configure the `CAPABILITY_CODE` environment variable for cloud deployment.

## Project Objective

To develop a lightweight and accessible security system that detects SQL injection attacks, prevents unauthorized database access, and protects sensitive user information through encryption and layered security mechanisms.

## Author
**Kaarthiga S**

## Project
CodeAlpha – Task 2: Detecting Data Leaks Using SQL Injection
