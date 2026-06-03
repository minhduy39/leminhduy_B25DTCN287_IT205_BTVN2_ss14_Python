# 1. Phân tích
#   - Biến total_points là biến toàn cục (Global)
#   - Khi Python thấy toán tử gán = tác động lên một biến bên trong hàm, nó sẽ tự động ngầm định
#    biến đó là một Biến cục bộ (Local Variable) mới hoàn toàn trong phạm vi của hàm đó,
#   - Chương trình không lỗi
#   - Cách sửa 1: Dùng từ khóa global total_points
#   - Cách sửa 2: Dùng return

# Code hoàn chỉnh theo cách 2:
total_points = 100

def add_reward_points(current_points, points_earned):
    print(f"Đã cộng thêm {points_earned} điểm.")
    return current_points + points_earned

total_points = add_reward_points(total_points, 50)
print("Tổng điểm hiện tại của khách hàng:", total_points) 


