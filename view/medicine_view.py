import tkinter as tk
from tkinter import ttk
from controller.medicine_controller import MedicineController


class MedicineView:

    def __init__(self, root):

        self.root = root
        self.root.title("Pharmacy Management System")
        self.root.geometry("900x600")

        self.controller = MedicineController()

        # ==========================
        # Heading
        # ==========================

        title = tk.Label(
            root,
            text="PHARMACY MANAGEMENT SYSTEM",
            font=("Arial",20,"bold")
        )

        title.pack(pady=15)

        # ==========================
        # Form Frame
        # ==========================

        form = tk.Frame(root)

        form.pack()

        tk.Label(form,text="Medicine Name").grid(row=0,column=0,padx=10,pady=8)
        tk.Label(form,text="Company").grid(row=1,column=0,padx=10,pady=8)
        tk.Label(form,text="Category").grid(row=2,column=0,padx=10,pady=8)
        tk.Label(form,text="Batch No").grid(row=3,column=0,padx=10,pady=8)
        tk.Label(form,text="Price").grid(row=4,column=0,padx=10,pady=8)
        tk.Label(form,text="Quantity").grid(row=5,column=0,padx=10,pady=8)
        tk.Label(form,text="Expiry Date").grid(row=6,column=0,padx=10,pady=8)

        self.name=tk.Entry(form,width=30)
        self.company=tk.Entry(form,width=30)
        self.category=tk.Entry(form,width=30)
        self.batch=tk.Entry(form,width=30)
        self.price=tk.Entry(form,width=30)
        self.quantity=tk.Entry(form,width=30)
        self.expiry=tk.Entry(form,width=30)

        self.name.grid(row=0,column=1)
        self.company.grid(row=1,column=1)
        self.category.grid(row=2,column=1)
        self.batch.grid(row=3,column=1)
        self.price.grid(row=4,column=1)
        self.quantity.grid(row=5,column=1)
        self.expiry.grid(row=6,column=1)

        # ==========================
        # Buttons
        # ==========================

        tk.Button(
            root,
            text="Add Medicine",
            width=20,
            command=self.add_medicine
        ).pack(pady=15)

        tk.Button(
            root,
            text="Show Medicines",
            width=20,
            command=self.show_medicines
        ).pack()

        # ==========================
        # Table
        # ==========================

        columns=(
            "ID",
            "Name",
            "Company",
            "Category",
            "Batch",
            "Price",
            "Quantity",
            "Expiry"
        )

        self.table=ttk.Treeview(
            root,
            columns=columns,
            show="headings",
            height=10
        )

        for col in columns:

            self.table.heading(col,text=col)

        self.table.pack(fill="both",expand=True,pady=20)
    # ==========================
    # Add Medicine
    # ==========================

    def add_medicine(self):

        data = (
            self.name.get(),
            self.company.get(),
            self.category.get(),
            self.batch.get(),
            self.price.get(),
            self.quantity.get(),
            self.expiry.get()
        )

        self.controller.add_medicine(data)

        self.clear_fields()

        self.show_medicines()


    # ==========================
    # Show Medicines
    # ==========================

    def show_medicines(self):

        for row in self.table.get_children():
            self.table.delete(row)

        records = self.controller.get_all()

        for record in records:

            self.table.insert("", tk.END, values=record)


    # ==========================
    # Clear Fields
    # ==========================

    def clear_fields(self):

        self.name.delete(0, tk.END)
        self.company.delete(0, tk.END)
        self.category.delete(0, tk.END)
        self.batch.delete(0, tk.END)
        self.price.delete(0, tk.END)
        self.quantity.delete(0, tk.END)
        self.expiry.delete(0, tk.END)