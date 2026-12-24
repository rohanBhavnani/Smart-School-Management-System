
from flask import Flask, render_template, request
from database import get_db_connection
from werkzeug.security import generate_password_hash
import mysql.connector

app = Flask(__name__)


# --------------------------------
# 1. Display Registration Webpage
# --------------------------------

@app.route("/")
def home():
    return render_template("register.html")


# --------------------------------
# 2. Register Student
# --------------------------------

@app.route("/register", methods=["POST"])
def register():

    # Receive information from HTML
    name = request.form.get("full_name", "").strip()
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    # Validate information
    if not all([name, email, password]):
        return "Please fill in all fields.", 400

    if len(password) < 8:
        return "Password must be at least 8 characters.", 400

    # Convert password into secure hash
    password_hash = generate_password_hash(password)

    connection = None
    cursor = None

    try:

        # Connect to MySQL
        connection = get_db_connection()
        cursor = connection.cursor()

        # Insert student information
        query = """
            INSERT INTO users
            (full_name, email, password_hash)
            VALUES (%s, %s, %s)
        """

        values = (name, email, password_hash)

        cursor.execute(query, values)

        # Save changes
        connection.commit()

        # Get automatically generated ID
        student_id = cursor.lastrowid

        return f"""
            <h2>Registration Successful!</h2>
            <p>Welcome, {name}!</p>
            <p>Your Account ID: {student_id}</p>
        """

    except mysql.connector.IntegrityError:

        if connection:
            connection.rollback()

        return "This email is already registered.", 409

    except mysql.connector.Error as error:

        if connection:
            connection.rollback()

        print("Database Error:", error)

        return "Registration failed. Please try again.", 500

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# --------------------------------
# 3. Run Flask Application
# --------------------------------

if __name__ == "__main__":
    app.run(debug=True)



