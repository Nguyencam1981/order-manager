import tkinter as tk
from tkinter import ttk

class OrderListFrame(tk.LabelFrame):
    def __init__(self, master):
        super().__init__(master, text="Danh sách đơn hàng")
        self.tree = ttk.Treeview(self, columns=("id", "name", "quantity", "status"), show="headings")
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Tên đơn hàng")
        self.tree.heading("quantity", text="Số lượng")
        self.tree.heading("status", text="Trạng thái")
        self.tree.pack(fill="both", expand=True)

    def update_list(self, orders):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for order in orders:
            self.tree.insert("", "end", values=(order["id"], order["name"], order["quantity"], order["status"]))
