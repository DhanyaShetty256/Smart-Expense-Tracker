from database import create_database, create_budget_table
from ui import ExpenseTracker

create_database()
create_budget_table()

app = ExpenseTracker()
app.mainloop()