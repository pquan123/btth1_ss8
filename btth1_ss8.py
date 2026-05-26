tai_khoan = ""
tieu_de = ""
mo_ta = ""
danh_sach_hashtag = []
while True:
    print("\n" + "="*40)
    print(" HỆ THỐNG KIỂM DUYỆT VIDEO TIKTOK ")
    print("="*40)
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ và thêm mới")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình")
    print("="*40)
    
    lua_chon_raw = input("Vui lòng chọn chức năng (1-5): ").strip()
    
    if lua_chon_raw.isdigit() == False:
        print("Lỗi: Lựa chọn không hợp lệ (phải là số nguyên). Vui lòng nhập lại!")
        continue 
        
    lua_chon = int(lua_chon_raw)
    
    if lua_chon < 1 or lua_chon > 5:
        print("Lỗi: Chức năng không tồn tại. Vui lòng chọn từ 1 đến 5!")
        continue  
        
    #  CHỨC NĂNG 1: NHẬP DỮ LIỆU VÀ XEM BÁO CÁO THỐNG KÊ 
    if lua_chon == 1:
        nhap_tai_khoan = input("Nhập tên tài khoản người đăng: ")
        if nhap_tai_khoan.strip() == "":
            print("Lỗi: Tên tài khoản không được rỗng!")
            continue
            
        nhap_mo_ta = input("Nhập mô tả video: ")
        if nhap_mo_ta.strip() == "":
            print("Lỗi: Mô tả video không được rỗng!")
            continue
            
        nhap_tieu_de = input("Nhập tiêu đề video: ")
        nhap_hashtag = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")

        tai_khoan = nhap_tai_khoan.strip()
        tieu_de = nhap_tieu_de.strip()
        mo_ta = nhap_mo_ta.strip()
        danh_sach_hashtag = []
        if nhap_hashtag.strip() != "":
            danh_sach_tam = nhap_hashtag.split(",")
            for tag in danh_sach_tam:
                if tag.strip() != "":  # Loại bỏ các khoảng trống hoặc phần tử rỗng
                    danh_sach_hashtag.append(tag.strip())
                    
        print("\n--- BÁO CÁO THỐNG KÊ VIDEO ---")
        print("- Tên tài khoản (đã xóa khoảng trắng đầu cuối):", tai_khoan)
        print("- Tiêu đề chuẩn hóa (viết hoa chữ đầu):", tieu_de.title())
        print("- Mô tả chuẩn hóa:", mo_ta)
        print("- Độ dài ký tự của mô tả:", len(mo_ta))
        danh_sach_tu_mo_ta = mo_ta.split()
        print("- Số lượng từ trong mô tả video:", len(danh_sach_tu_mo_ta))
        print("- Danh sách hashtag hiện tại:", danh_sach_hashtag)
        print("- Số lượng hashtag:", len(danh_sach_hashtag))
        print("- Mô tả dạng chữ thường:", mo_ta.lower())
        print("- Mô tả dạng chữ hoa:", mo_ta.upper())
        print("-" * 30)

    # CHỨC NĂNG 2: CHUẨN HÓA TÊN TÀI KHOẢN TIKTOK 
    elif lua_chon == 2:
        # Kiểm tra nếu người dùng chưa chạy chức năng 1 để nhập dữ liệu
        if tai_khoan == "":
            print("Cảnh báo: Bạn chưa nhập dữ liệu video. Vui lòng chọn chức năng 1 trước!")
            continue
            
        tai_khoan_chuan_hoa = "@" + tai_khoan.lower()
        print("\n--- KẾT QUẢ CHUẨN HÓA TÀI KHOẢN ---")
        print("Tên tài khoản ban đầu:", tai_khoan)
        print("Tên tài khoản sau khi chuẩn hóa:", tai_khoan_chuan_hoa)

    #  CHỨC NĂNG 3: KIỂM TRA HASHTAG HỢP LỆ VÀ THÊM MỚI 
    elif lua_chon == 3:
        hashtag_moi = input("Nhập một hashtag cần kiểm tra: ").strip()
        
        if hashtag_moi == "":
            print("Không hợp lệ! Lý do: Hashtag không được để rỗng.")
            
        elif hashtag_moi.startswith("#") == False:
            print("Không hợp lệ! Lý do: Hashtag phải bắt đầu bằng ký tự '#'.")
            
        elif len(hashtag_moi) < 2:
            print("Không hợp lệ! Lý do: Hashtag phải có ít nhất 2 ký tự (bao gồm cả dấu #).")
            
        elif " " in hashtag_moi:
            print("Không hợp lệ! Lý do: Hashtag không được chứa khoảng trắng ở giữa.")
            
        else:
            noi_dung_sau_dau_thang = hashtag_moi[1:]
        
            chuoi_kiem_tra = noi_dung_sau_dau_thang.replace("_", "")
            
            if chuoi_kiem_tra.isalnum() == False and chuoi_kiem_tra != "":
                print("Không hợp lệ! Lý do: Hashtag chỉ được dùng chữ cái, chữ số hoặc dấu gạch dưới.")
            else:
                # Nếu vượt qua tất cả các điều kiện sai ở trên -> Hợp lệ
                print("Hashtag hợp lệ!")
                danh_sach_hashtag.append(hashtag_moi)
                print("Danh sách hashtag của video sau khi thêm:", danh_sach_hashtag)

    #  CHỨC NĂNG 4: TÌM KIẾM VÀ THAY THẾ TỪ KHÓA TRONG MÔ TẢ 
    elif lua_chon == 4:
        if mo_ta == "":
            print("Cảnh báo: Bạn chưa nhập mô tả video. Vui lòng chọn chức năng 1 trước!")
            continue
            
        tu_can_tim = input("Nhập từ khóa cần tìm: ")
        tu_thay_the = input("Nhập từ khóa thay thế: ")
        
        if tu_can_tim in mo_ta:
            so_lan_xuat_hien = mo_ta.count(tu_can_tim)
            mo_ta = mo_ta.replace(tu_can_tim, tu_thay_the)
            
            print("\n--- KẾT QUẢ THAY THẾ TỪ KHÓA ---")
            print("Mô tả video sau khi thay thế:", mo_ta)
            print(f"Số lần từ khóa '{tu_can_tim}' xuất hiện và đã được thay thế: {so_lan_xuat_hien} lần.")
        else:
            print(f"Thông báo: Không tìm thấy từ khóa '{tu_can_tim}' trong mô tả video.")

    #  CHỨC NĂNG 5: THOÁT CHƯƠNG TRÌNH 
    elif lua_chon == 5:
        print("\nThoát chương trình. Cảm ơn bạn đã sử dụng hệ thống!")
        break  