branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]  # (Đơn vị: VNĐ)
target_achieved = [True, True, False, True, False] # (True là Đạt chỉ tiêu, False là Không đạt)
failed_branches = []

while True :
  choice = input("""\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4): _""")
  
  if choice.strip() == '' :
    print("Không được để trống")
    continue
  
  try:
    choice = int(choice)
  except ValueError :
    print("Vui lòng nhập số nguyên")
    continue
  
  if choice != 1 and choice !=2 and choice !=3 and choice !=4 :
    print('Vui lòng chọn chức năng 1 -> 4')
    continue
  
  match choice :
    case 1 :
      total = 0
      # zip ghép ghép nhiều list với nhau
      print("\n------------ BÁO CÁO DOANH THU TÔNG HỢP ------------")
      print('----------------------------------------------------')
      print(f"{'Tên cơ sở': <25}|{'Doanh thu': <15}|{'Trạng thái':<18}")
      for name , daily , target in zip(branch_names , daily_revenues , target_achieved) :
        
        total += daily
        status = 'Đạt' if target == True else 'Không Đạt'
        
        print(f'{name:<25}|{daily:<15,}|{status:<18}')
      
      print('----------------------------------------------------')
      print(f'TỔNG DOANH THU TOÀN VÙNG: {total:,} VNĐ')
    case 2 :
      
      max_daily = max(daily_revenues)
      min_daily = min(daily_revenues)
      
      max_index = daily_revenues.index(max_daily)
      min_index = daily_revenues.index(min_daily)
     
      print("\n----- THỐNG KÊ CƠ SỞ NỔI BẬT ------")
      print(f'- Cơ sở có doanh thu CAO NHẤT: {branch_names[max_index]} ({max_daily:,} VNĐ)')  
      print(f'- Cơ sở có doanh thu THẤP NHẤT: {branch_names[min_index]} ({min_daily:,} VNĐ)')  
    case 3 :
      for index , value in enumerate(target_achieved) :
        if value == False :
          failed_branches.append(branch_names[index])
          
      print("\n--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---")
      print(failed_branches)
    case 4 :
      print('Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!')
      break