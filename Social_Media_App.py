### Step 1: Connection to MySQL:
import mysql.connector
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Shekhar@6352",
    database="social_media"
)
###2️⃣ Update Python Code (using mysql-connector)
import mysql.connector
import hashlib

# ✅ Connection function (reusable)
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Shekhar@6352",
        database="social_media"
    )

# ✅ Register user
def register_user(username, password, name):
    try:
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO users (username, password, name)
            VALUES (%s, %s, %s)
        """, (username, hashed_password, name))
        conn.commit()
    except mysql.connector.Error as e:
        print(f"Error: {e}")
    finally:
        cursor.close()
        conn.close()

# ✅ Login
def login_user(username, password):
    try:
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT * FROM users WHERE username=%s AND password=%s
        """, (username, hashed_password))
        user = cursor.fetchone()
        return user
    except mysql.connector.Error as e:
        print(f"Error: {e}")
    finally:
        cursor.close()
        conn.close()

# ✅ Create post
def create_post(user_id, content):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO posts (user_id, content)
            VALUES (%s, %s)
        """, (user_id, content))
        conn.commit()
    except mysql.connector.Error as e:
        print(f"Error: {e}")
    finally:
        cursor.close()
        conn.close()

# ✅ Get posts
def get_posts():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT users.name, posts.content, posts.timestamp
            FROM posts
            JOIN users ON posts.user_id = users.id
            ORDER BY posts.timestamp DESC
        """)
        posts = cursor.fetchall()
        return posts
    except mysql.connector.Error as e:
        print(f"Error: {e}")
    finally:
        cursor.close()
        conn.close()


import tkinter as tk
from tkinter import messagebox, scrolledtext
import mysql.connector
import hashlib

# ✅ Database connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Shekhar@6352",  # change to your MySQL password
        database="social_media"
    )

# ✅ Backend functions
def register_user(username, password, name):
    try:
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO users (username, password, name)
            VALUES (%s, %s, %s)
        """, (username, hashed_password, name))
        conn.commit()
        messagebox.showinfo("Success", "Registration successful! Please login.")
    except mysql.connector.Error as e:
        messagebox.showerror("Error", f"Registration failed: {e}")
    finally:
        cursor.close()
        conn.close()

def login_user(username, password):
    try:
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT * FROM users WHERE username=%s AND password=%s
        """, (username, hashed_password))
        user = cursor.fetchone()
        return user
    except mysql.connector.Error as e:
        messagebox.showerror("Error", f"Login failed: {e}")
    finally:
        cursor.close()
        conn.close()

def create_post(user_id, content):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO posts (user_id, content)
            VALUES (%s, %s)
        """, (user_id, content))
        conn.commit()
        messagebox.showinfo("Success", "Post created successfully!")
    except mysql.connector.Error as e:
        messagebox.showerror("Error", f"Failed to create post: {e}")
    finally:
        cursor.close()
        conn.close()

def get_posts():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT users.name, posts.content, posts.timestamp
            FROM posts
            JOIN users ON posts.user_id = users.id
            ORDER BY posts.timestamp DESC
        """)
        posts = cursor.fetchall()
        return posts
    except mysql.connector.Error as e:
        messagebox.showerror("Error", f"Could not fetch posts: {e}")
    finally:
        cursor.close()
        conn.close()

# ✅ GUI
class SocialMediaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Mini Social Media App")
        self.root.geometry("500x500")

        self.current_user = None

        self.login_screen()

    # ------------------- Login Screen -------------------
    def login_screen(self):
        self.clear_screen()

        tk.Label(self.root, text="Login", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Username").pack()
        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack()

        tk.Label(self.root, text="Password").pack()
        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack()

        tk.Button(self.root, text="Login", command=self.handle_login).pack(pady=5)
        tk.Button(self.root, text="Register", command=self.register_screen).pack()

    # ------------------- Register Screen -------------------
    def register_screen(self):
        self.clear_screen()

        tk.Label(self.root, text="Register", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Name").pack()
        self.reg_name_entry = tk.Entry(self.root)
        self.reg_name_entry.pack()

        tk.Label(self.root, text="Username").pack()
        self.reg_username_entry = tk.Entry(self.root)
        self.reg_username_entry.pack()

        tk.Label(self.root, text="Password").pack()
        self.reg_password_entry = tk.Entry(self.root, show="*")
        self.reg_password_entry.pack()

        tk.Button(self.root, text="Submit", command=self.handle_register).pack(pady=5)
        tk.Button(self.root, text="Back", command=self.login_screen).pack()

    # ------------------- Feed Screen -------------------
    def feed_screen(self):
        self.clear_screen()

        tk.Label(self.root, text=f"Welcome, {self.current_user['name']}!", font=("Arial", 14)).pack(pady=10)

        # Post box
        self.post_text = tk.Text(self.root, height=3, width=40)
        self.post_text.pack(pady=5)
        tk.Button(self.root, text="Post", command=self.handle_post).pack()

        # Posts feed
        tk.Label(self.root, text="--- News Feed ---", font=("Arial", 12)).pack(pady=5)
        self.feed_box = scrolledtext.ScrolledText(self.root, width=50, height=15)
        self.feed_box.pack()

        self.load_posts()

        tk.Button(self.root, text="Logout", command=self.login_screen).pack(pady=5)

    # ------------------- Handlers -------------------
    def handle_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        user = login_user(username, password)
        if user:
            self.current_user = user
            self.feed_screen()
        else:
            messagebox.showerror("Error", "Invalid username or password")

    def handle_register(self):
        name = self.reg_name_entry.get()
        username = self.reg_username_entry.get()
        password = self.reg_password_entry.get()
        register_user(username, password, name)
        self.login_screen()

    def handle_post(self):
        content = self.post_text.get("1.0", tk.END).strip()
        if content:
            create_post(self.current_user['id'], content)
            self.post_text.delete("1.0", tk.END)
            self.load_posts()

    def load_posts(self):
        posts = get_posts()
        self.feed_box.delete("1.0", tk.END)
        for p in posts:
            self.feed_box.insert(tk.END, f"{p[0]} ({p[2]}):\n{p[1]}\n\n")

    # ------------------- Utility -------------------
    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

# ✅ Run app
if __name__ == "__main__":
    root = tk.Tk()
    app = SocialMediaApp(root)
    root.mainloop()
