import tkinter as tk

class AddOrderFrame(tk.LabelFrame):
    def __init__(self, master, on_add):
        super().__init__(master, text="Thêm đơn hàng")
        self.on_add = on_add

        tk.Label(self, text="Tên đơn hàng:").grid(row=0, column=0, padx=5, pady=5)
        self.name_entry = tk.Entry(self, width=25)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(self, text="Số lượng:").grid(row=1, column=0, padx=5, pady=5)
        self.qty_entry = tk.Entry(self, width=25)
        self.qty_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Button(self, text="Thêm", command=self._add).grid(row=2, column=0, columnspan=2, pady=10)

    def _add(self):
        name = self.name_entry.get().strip()
        qty = self.qty_entry.get().strip()
        if name and qty.isdigit():
            self.on_add(name, int(qty))
            self.name_entry.delete(0, tk.END)
            self.qty_entry.delete(0, tk.END)
        else:
            tk.messagebox.showerror("Lỗi", "Vui lòng nhập tên và số lượng hợp lệ.")
