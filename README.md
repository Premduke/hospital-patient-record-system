# Hospital Patient Record System (Flask + MySQL)

## Quick setup (XAMPP)
1. Start Apache and MySQL in XAMPP.
2. Create/import the database:
   - Import `db.sql` using phpMyAdmin or run `mysql -u root -p < db.sql`.
3. Create a virtual environment and install dependencies:
   ```
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and set DB credentials (or use environment variables).
5. Run the app:
   ```
   python app.py
   ```
6. Open http://127.0.0.1:5000/

## Notes
- Do not store real passwords in .env when pushing to remote repositories.
- This app is for learning/demo purposes.
