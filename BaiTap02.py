# nhập doanh thu
print("----Nhập doanh thu----")

all_money = 0
count_day = 0

for day in range (1,8):
    money = int(input(f"Nhập doanh thu trong ngày thứ {day}"))

    all_money += money

    if money >= 5000000 :
        count_day += 1
    else:
        count_day += 0
# tính trung bình
avg_money = all_money / 7
# in
print("---BÁO CÁO DOANH THU TUẦN RIKKEI STORE---")
print(f"Tổng doanh thu cả tuần: {all_money} VNĐ")
print(f"Doanh thu trung bình mỗi ngày: {avg_money} VNĐ")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): {count_day} Ngày")  