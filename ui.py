import customtkinter as ctk
from tkinter import ttk, messagebox
from datetime import date

from database import (
    add_expense,
    get_expenses,
    delete_expense,
    total_expense,
    save_budget,
    get_budget
)


class ExpenseTracker(ctk.CTk):

    def __init__(self):
        super().__init__()

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title("Smart Expense Tracker")
        self.geometry("1100x650")
        self.resizable(False, False)

        # ---------------- Sidebar ----------------

        self.sidebar = ctk.CTkFrame(self, width=220)
        self.sidebar.pack(side="left", fill="y")

        self.main = ctk.CTkFrame(self)
        self.main.pack(side="right", fill="both", expand=True)

        ctk.CTkLabel(
            self.sidebar,
            text="💰",
            font=("Arial", 40)
        ).pack(pady=(20, 5))

        ctk.CTkLabel(
            self.sidebar,
            text="Smart Expense\nTracker",
            font=("Arial", 22, "bold"),
            justify="center"
        ).pack()

        ctk.CTkLabel(
            self.sidebar,
            text="Personal Finance Manager",
            text_color="gray"
        ).pack(pady=(0, 25))

        ctk.CTkButton(
            self.sidebar,
            text="🏠 Dashboard",
            width=180,
            command=self.show_dashboard
        ).pack(pady=8)

        ctk.CTkButton(
            self.sidebar,
            text="➕ Add Expense",
            width=180,
            command=self.show_add
        ).pack(pady=8)

        ctk.CTkButton(
            self.sidebar,
            text="📋 View Expenses",
            width=180,
            command=self.show_expenses
        ).pack(pady=8)

        self.show_dashboard()

    def clear(self):
        for widget in self.main.winfo_children():
            widget.destroy()

    # ---------------- Dashboard ----------------

    def show_dashboard(self):

        self.clear()

        total = total_expense()
        budget = get_budget()
        left = budget - total

        ctk.CTkLabel(
            self.main,
            text="Dashboard",
            font=("Arial", 30, "bold")
        ).pack(pady=20)

        # Total Expense Card
        total_card = ctk.CTkFrame(self.main, width=300, height=100)
        total_card.pack(pady=10)

        ctk.CTkLabel(
            total_card,
            text="💰 Total Expense",
            font=("Arial", 18, "bold")
        ).pack(pady=(10, 5))

        ctk.CTkLabel(
            total_card,
            text=f"₹ {total:.2f}",
            font=("Arial", 28, "bold")
        ).pack()

        # Budget Card
        budget_card = ctk.CTkFrame(self.main, width=300, height=100)
        budget_card.pack(pady=10)

        ctk.CTkLabel(
            budget_card,
            text="💵 Monthly Budget",
            font=("Arial", 18, "bold")
        ).pack(pady=(10, 5))

        ctk.CTkLabel(
            budget_card,
            text=f"₹ {budget:.2f}",
            font=("Arial", 28, "bold")
        ).pack()

        # Budget Left Card
        left_card = ctk.CTkFrame(self.main, width=300, height=100)
        left_card.pack(pady=10)

        color = "green"

        if left < 0:
            color = "red"

        ctk.CTkLabel(
            left_card,
            text="✅ Budget Left",
            font=("Arial", 18, "bold")
        ).pack(pady=(10, 5))

        ctk.CTkLabel(
            left_card,
            text=f"₹ {left:.2f}",
            font=("Arial", 28, "bold"),
            text_color=color
        ).pack()

        # Budget Entry
        ctk.CTkLabel(
            self.main,
            text="Enter Monthly Budget"
        ).pack(pady=(20, 5))

        self.budget_entry = ctk.CTkEntry(
            self.main,
            width=220
        )
        self.budget_entry.pack()

        # Show the current budget in the entry
        if budget > 0:
            self.budget_entry.insert(0, str(int(budget)))

        ctk.CTkButton(
            self.main,
            text="Save Budget",
            command=self.save_budget_ui
        ).pack(pady=10)

    # ---------------- Add Expense ----------------

    def show_add(self):

        self.clear()

        ctk.CTkLabel(
            self.main,
            text="Add Expense",
            font=("Arial", 30, "bold")
        ).pack(pady=20)

        ctk.CTkLabel(self.main, text="Amount").pack()

        self.amount = ctk.CTkEntry(self.main, width=250)
        self.amount.pack(pady=8)

        ctk.CTkLabel(self.main, text="Category").pack()

        self.category = ctk.CTkComboBox(
            self.main,
            values=[
                "Food",
                "Travel",
                "Shopping",
                "Bills",
                "Medical",
                "Entertainment",
                "Other"
            ]
        )
        self.category.pack(pady=8)

        ctk.CTkButton(
            self.main,
            text="Save Expense",
            command=self.save
        ).pack(pady=20)

    def save(self):

        amount = self.amount.get().strip()

        if amount == "":
            messagebox.showwarning(
                "Warning",
                "Enter amount."
            )
            return

        try:
            amount = float(amount)
        except:
            messagebox.showerror(
                "Error",
                "Amount must be numeric."
            )
            return

        add_expense(
            amount,
            self.category.get(),
            str(date.today())
        )

        messagebox.showinfo(
            "Success",
            "Expense Saved Successfully."
        )

        self.show_dashboard()

            # ---------------- View Expenses ----------------

    def show_expenses(self):

        self.clear()

        ctk.CTkLabel(
            self.main,
            text="View Expenses",
            font=("Arial", 30, "bold")
        ).pack(pady=20)

        frame = ctk.CTkFrame(self.main)
        frame.pack(fill="both", expand=True, padx=20, pady=10)

        columns = ("ID", "Amount", "Category", "Date")

        self.tree = ttk.Treeview(
            frame,
            columns=columns,
            show="headings",
            height=15
        )

        self.tree.heading("ID", text="ID")
        self.tree.heading("Amount", text="Amount")
        self.tree.heading("Category", text="Category")
        self.tree.heading("Date", text="Date")

        self.tree.column("ID", width=60, anchor="center")
        self.tree.column("Amount", width=150, anchor="center")
        self.tree.column("Category", width=200, anchor="center")
        self.tree.column("Date", width=180, anchor="center")

        scrollbar = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.load_expenses()

        ctk.CTkButton(
            self.main,
            text="🗑 Delete Selected",
            fg_color="red",
            hover_color="#b30000",
            command=self.delete_selected
        ).pack(pady=15)

        ctk.CTkLabel(
            self.main,
            text=f"Total Expenses : ₹ {total_expense():.2f}",
            font=("Arial", 20, "bold")
        ).pack(pady=(5, 20))

    # ---------------- Load Expenses ----------------

    def load_expenses(self):

        for row in self.tree.get_children():
            self.tree.delete(row)

        for expense in get_expenses():

            self.tree.insert(
                "",
                "end",
                values=(
                    expense[0],
                    f"₹ {expense[1]:.2f}",
                    expense[2],
                    expense[3]
                )
            )

    # ---------------- Delete Expense ----------------

    def delete_selected(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select an expense."
            )
            return

        expense_id = self.tree.item(selected[0])["values"][0]

        delete_expense(expense_id)

        self.load_expenses()

        messagebox.showinfo(
            "Success",
            "Expense deleted successfully."
        )

        # ---------------- Save Budget ----------------

    def save_budget_ui(self):

        value = self.budget_entry.get().strip()

        if value == "":
            messagebox.showwarning(
                "Warning",
                "Please enter a budget."
            )
            return

        try:
            value = float(value)
        except ValueError:
            messagebox.showerror(
                "Error",
                "Budget must be a number."
            )
            return

        save_budget(value)

        messagebox.showinfo(
            "Success",
            "Budget saved successfully."
        )

        self.show_dashboard()