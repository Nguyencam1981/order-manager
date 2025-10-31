import os
import sys
import tkinter as tk
from tkinter import messagebox

# --- Bổ sung đường dẫn để Python hiểu đúng các module ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))        # thư mục hiện tại: src
PARENT_DIR = os.path.dirname(BASE_DIR)                       # thư mục cha: order_manager
sys.path.insert(0, BASE_DIR)                                 # thêm src vào đường dẫn import
sys.path.insert(0, PARENT_DIR)                               # thêm order_manager vào đường dẫn import

# --- Import các module ---
from modules.logic_core import add_new_order, get_all_orders
from src.ui_components.add_order_frame import AddOrderFrame
from src.ui_components.order_list_frame import OrderListFrame


class ManagerApp:
    def __init__(self, master):
        self.master = master
        master.title("🧾 Hệ thống Quản lý Đơn hàng Đơn giản")
        master.geometry("650x500")

        # --- Khung thêm đơn hàng ---
        self.add_frame = AddOrderFrame(master, self._handle_add_order)
        self.add_frame.pack(padx=15, pady=10, fill='x')

        # --- Khung danh sách đơn hàng ---
        self.list_frame = OrderListFrame(master)
        self.list_frame.pack(padx=15, pady=10, fill='both', expand=True)

        # --- Tải dữ liệu ban đầu ---
        self.refresh_data()

    def _handle_add_order(self, name, quantity):
        """Xử lý thêm đơn hàng từ giao diện người dùng."""
        try:
            add_new_order(name, quantity)
            messagebox.showinfo("Thành công", f"✅ Đã thêm đơn hàng: {name} (SL: {quantity})")
            self.refresh_data()  # Cập nhật danh sách
        except Exception as e:
            messagebox.showerror("Lỗi", f"❌ Không thể thêm đơn hàng:\n{e}")

    def refresh_data(self):
        """Tải lại dữ liệu đơn hàng và hiển thị."""
        orders = get_all_orders()
        self.list_frame.update_list(orders)


# 🏁 Khởi chạy ứng dụng Tkinter
if __name__ == "__main__":
    root = tk.Tk()
    app = ManagerApp(root)
    root.mainloop()
