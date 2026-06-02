
""" 
    Biến total_point được khai báo dòng 2 là biến toàn cục vì có thể truy cập ở trong các vùng khác ngoài 
    function - scope 
    + Tại trong function 
    => ta đang khai báo biến mới cũng như cùng tên với total_points
    => biến đó đang gán lại với chính nó cộng với số được nhận 
    => Nhưng biến đó đang mới được khai báo
    => Gây lỗi dữ liệu 
    
    + Nếu muốn đọc trong hàm thay vì gán 
    => có tại vì nó sẽ lấy giá trị toàn bộ nếu ta không khai báo trong biến mà dùng biến toàn bộ
    
    + Cách 1: dùng global 
    + Cách 2: Nhận tham số
"""

# Biến toàn cục lưu tổng điểm hiện tại của khách hàng
total_points = 100

# Hàm cộng điểm thưởng
def add_reward_points(points_earned):
    global total_points
    # Cố gắng lấy tổng điểm cũ cộng thêm điểm mới
    total_points = total_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")
    # print(f"Tổng điểm hiện tại của khách là {total_points}")

# Khách mua hàng được thưởng 50 điểm
add_reward_points(50)

# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", total_points)

print("CÁCH 2 \n\n")
def add_reward_points2(point,points_earned):
    # Cố gắng lấy tổng điểm cũ cộng thêm điểm mới
    total_points = point + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")
    # print(f"Tổng điểm hiện tại của khách là {total_points}")
    return total_points
# Khách mua hàng được thưởng 50 điểm
total_points = add_reward_points2(total_points,50)

# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", total_points)