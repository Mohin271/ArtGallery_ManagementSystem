import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
from io import BytesIO
import requests

# -------------------- DATABASE CONNECTION --------------------
def connect_db():
    try:
        conn = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="Mohseen@123",  # your MySQL password
            database="artgallery",
            port=3306
        )
        return conn
    except mysql.connector.Error as e:
        messagebox.showerror("Database Error", str(e))
        return None


# -------------------- GENERIC QUERY FUNCTIONS --------------------
def execute_query(query, values=None):
    conn = connect_db()
    if conn is None:
        return
    try:
        cursor = conn.cursor()
        cursor.execute(query, values or ())
        conn.commit()
        messagebox.showinfo("Success", "Operation successful!")
    except mysql.connector.Error as e:
        messagebox.showerror("SQL Error", str(e))
    finally:
        conn.close()


def fetch_query(query):
    conn = connect_db()
    if conn is None:
        return []
    cursor = conn.cursor()
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()
    return rows


# -------------------- CRUD WINDOWS --------------------
def add_record_window(table, fields):
    win = tk.Toplevel(root)
    win.title(f"Add {table}")
    win.geometry("400x450")

    entries = {}
    for i, f in enumerate(fields):
        tk.Label(win, text=f"{f}:").grid(row=i, column=0, padx=10, pady=8)
        e = tk.Entry(win, width=30)
        e.grid(row=i, column=1, padx=10, pady=8)
        entries[f] = e

    def save():
        values = [entries[f].get() for f in fields]
        columns = ", ".join(fields)
        placeholders = ", ".join(["%s"] * len(values))
        query = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"
        execute_query(query, tuple(values))
        win.destroy()

    tk.Button(win, text="Save", bg="lightgreen", command=save).grid(row=len(fields), column=1, pady=15)


def view_records_window(table):
    win = tk.Toplevel(root)
    win.title(f"View {table}")
    win.geometry("900x400")

    # Create tree widget
    tree = ttk.Treeview(win)
    tree.pack(fill="both", expand=True)

    # Connect and fetch data
    conn = connect_db()
    if conn is None:
        messagebox.showerror("Error", "Cannot connect to database")
        return

    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM {table}")
    rows = cursor.fetchall()
    columns = [col[0] for col in cursor.description]  # <-- ✅ correct way to get column names

    conn.close()

    # Configure treeview columns
    tree["columns"] = columns
    tree["show"] = "headings"
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=120, anchor="center")

    # Insert all rows
    for row in rows:
        tree.insert("", "end", values=row)

    # If no data found
    if not rows:
        messagebox.showinfo("Info", f"No records found in {table}.")


def update_record_window(table, id_field, fields):
    win = tk.Toplevel(root)
    win.title(f"Update {table}")
    win.geometry("400x450")

    tk.Label(win, text=f"{id_field} (ID to update):").grid(row=0, column=0, padx=10, pady=8)
    id_entry = tk.Entry(win, width=30)
    id_entry.grid(row=0, column=1, padx=10, pady=8)

    entries = {}
    for i, f in enumerate(fields):
        tk.Label(win, text=f"{f}:").grid(row=i+1, column=0, padx=10, pady=8)
        e = tk.Entry(win, width=30)
        e.grid(row=i+1, column=1, padx=10, pady=8)
        entries[f] = e

    def update():
        id_val = id_entry.get()
        vals = [entries[f].get() for f in fields]
        set_clause = ", ".join([f"{f}=%s" for f in fields])
        query = f"UPDATE {table} SET {set_clause} WHERE {id_field}=%s"
        execute_query(query, tuple(vals + [id_val]))
        win.destroy()

    tk.Button(win, text="Update", bg="lightblue", command=update).grid(row=len(fields)+1, column=1, pady=15)


def delete_record_window(table, id_field):
    win = tk.Toplevel(root)
    win.title(f"Delete {table}")
    win.geometry("300x200")

    tk.Label(win, text=f"{id_field} to delete:").pack(pady=10)
    id_entry = tk.Entry(win, width=30)
    id_entry.pack(pady=10)

    def delete():
        query = f"DELETE FROM {table} WHERE {id_field}=%s"
        execute_query(query, (id_entry.get(),))
        win.destroy()

    tk.Button(win, text="Delete", bg="lightcoral", command=delete).pack(pady=10)


# -------------------- MAIN GUI --------------------
root = tk.Tk()
root.title("Art Gallery Management System")
root.geometry("1200x750")
root.resizable(False, False)

# ---- BACKGROUND IMAGE ----
img_url = "https://t4.ftcdn.net/jpg/06/28/11/15/240_F_628111557_IpEUU3RaOFV7vwTcEG7sV6wn3nZuLZ4U.jpg"
response = requests.get(img_url)
bg_image = Image.open(BytesIO(response.content))
bg_image = bg_image.resize((1200, 750), Image.Resampling.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_image)
tk.Label(root, image=bg_photo).place(x=0, y=0, relwidth=1, relheight=1)

# ---- HEADER ----
tk.Label(
    root,
    text="🎨 Art Gallery Management System",
    font=("Arial", 22, "bold"),
    bg="white",
    fg="black"
).pack(pady=20)

# ---- STYLE SETTINGS ----
section_style = {"bg": "white", "bd": 2, "relief": "groove", "padx": 10, "pady": 10}
button_style = {"width": 15, "height": 1, "font": ("Arial", 10, "bold"), "relief": "ridge"}

# ---- ARTIST SECTION ----
artist_frame = tk.LabelFrame(root, text="🎭 Artist Section", **section_style)
artist_frame.place(x=40, y=100)
tk.Button(artist_frame, text="Add Artist", bg="lightblue",
           command=lambda: add_record_window("Artist", ["Artist_ID", "Nationality", "Gender", "First_Name", "Last_Name", "DOB", "Style"])).grid(row=0, column=0, padx=5, pady=5)
tk.Button(artist_frame, text="View Artists", bg="lightgreen",
           command=lambda: view_records_window("Artist")).grid(row=0, column=1, padx=5, pady=5)
tk.Button(artist_frame, text="Update Artist", bg="khaki",
           command=lambda: update_record_window("Artist", "Artist_ID", ["Nationality", "Gender", "First_Name", "Last_Name", "DOB", "Style"])).grid(row=1, column=0, padx=5, pady=5)
tk.Button(artist_frame, text="Delete Artist", bg="lightcoral",
           command=lambda: delete_record_window("Artist", "Artist_ID")).grid(row=1, column=1, padx=5, pady=5)

# ---- VISITOR SECTION ----
visitor_frame = tk.LabelFrame(root, text="🧍 Visitor Section", **section_style)
visitor_frame.place(x=850, y=100)
tk.Button(visitor_frame, text="Add Visitor", bg="lightblue",
           command=lambda: add_record_window("Visitor", ["Visitor_ID", "Name", "Age", "Phone", "Email"])).grid(row=0, column=0, padx=5, pady=5)
tk.Button(visitor_frame, text="View Visitors", bg="lightgreen",
           command=lambda: view_records_window("Visitor")).grid(row=0, column=1, padx=5, pady=5)
tk.Button(visitor_frame, text="Update Visitor", bg="khaki",
           command=lambda: update_record_window("Visitor", "Visitor_ID", ["Name", "Age", "Phone", "Email"])).grid(row=1, column=0, padx=5, pady=5)
tk.Button(visitor_frame, text="Delete Visitor", bg="lightcoral",
           command=lambda: delete_record_window("Visitor", "Visitor_ID")).grid(row=1, column=1, padx=5, pady=5)

# ---- ARTWORK SECTION ----
artwork_frame = tk.LabelFrame(root, text="🖼 Artwork Section", **section_style)
artwork_frame.place(x=40, y=500)
tk.Button(artwork_frame, text="Add Artwork", bg="lightblue",
           command=lambda: add_record_window("Artwork", ["Artwork_ID", "Year_Created", "City", "Country", "Artist_ID", "Title", "Medium", "Value"])).grid(row=0, column=0, padx=5, pady=5)
tk.Button(artwork_frame, text="View Artworks", bg="lightgreen",
           command=lambda: view_records_window("Artwork")).grid(row=0, column=1, padx=5, pady=5)
tk.Button(artwork_frame, text="Update Artwork", bg="khaki",
           command=lambda: update_record_window("Artwork", "Artwork_ID", ["Year_Created", "City", "Country", "Artist_ID", "Title", "Medium", "Value"])).grid(row=1, column=0, padx=5, pady=5)
tk.Button(artwork_frame, text="Delete Artwork", bg="lightcoral",
           command=lambda: delete_record_window("Artwork", "Artwork_ID")).grid(row=1, column=1, padx=5, pady=5)

# ---- PURCHASE SECTION ----
purchase_frame = tk.LabelFrame(root, text="💰 Purchase Section", **section_style)
purchase_frame.place(x=850, y=500)
tk.Button(purchase_frame, text="Add Purchase", bg="lightblue",
           command=lambda: add_record_window("Purchase", ["Purchase_ID", "Date", "Price", "Payment_Mode", "Visitor_ID", "Artwork_ID"])).grid(row=0, column=0, padx=5, pady=5)
tk.Button(purchase_frame, text="View Purchases", bg="lightgreen",
           command=lambda: view_records_window("Purchase")).grid(row=0, column=1, padx=5, pady=5)
tk.Button(purchase_frame, text="Update Purchase", bg="khaki",
           command=lambda: update_record_window("Purchase", "Purchase_ID", ["Date", "Price", "Payment_Mode", "Visitor_ID", "Artwork_ID"])).grid(row=1, column=0, padx=5, pady=5)
tk.Button(purchase_frame, text="Delete Purchase", bg="lightcoral",
           command=lambda: delete_record_window("Purchase", "Purchase_ID")).grid(row=1, column=1, padx=5, pady=5)

# ---- EXIT ----
tk.Button(root, text="❌ Exit", bg="lightcoral", font=("Arial", 12, "bold"), command=root.destroy).place(x=560, y=700)

root.mainloop()
