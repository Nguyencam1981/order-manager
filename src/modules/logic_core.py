from src.modules.data_handler import load_data, save_data, get_next_id

def add_new_order(name, quantity, status="Mới"):
    orders = load_data()
    new_id = get_next_id(orders)
    new_order = {
        'id': new_id,
        'name': name,
        'quantity': quantity,
        'status': status
    }
    orders.append(new_order)
    save_data(orders)
    return new_order

def get_all_orders():
    return load_data()
