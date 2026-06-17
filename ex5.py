from abc import ABC, abstractmethod

class Companion(ABC):
    def __init__(self, name, level=1, **kwargs):
        super().__init__(**kwargs)
        self.name = name
        self.level = level

    @abstractmethod
    def unleash_skill(self):
        pass

    def __add__(self, other):
        if type(self) != type(other):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")
        
        new_name = f"{self.name} {other.name}"
        new_level = max(self.level, other.level) + 1
        
        init_args = {"name": new_name, "level": new_level}
        
        if hasattr(self, 'bonus_atk'):
            init_args['bonus_atk'] = self.bonus_atk + other.bonus_atk
        if hasattr(self, 'bonus_speed'):
            init_args['bonus_speed'] = self.bonus_speed + other.bonus_speed
            
        return type(self)(**init_args)


class Pet(Companion):
    def __init__(self, name, bonus_atk=0, **kwargs):
        super().__init__(name=name, **kwargs)
        self.bonus_atk = bonus_atk

    def unleash_skill(self):
        print(f">> {self.name} gầm gừ: Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")


class Mount(Companion):
    def __init__(self, name, bonus_speed=0, **kwargs):
        super().__init__(name=name, **kwargs)
        self.bonus_speed = bonus_speed

    def unleash_skill(self):
        print(f">> {self.name} hí vang: Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")


class Dragon(Pet, Mount):
    def __init__(self, name, bonus_atk=0, bonus_speed=0, **kwargs):
        super().__init__(name=name, bonus_atk=bonus_atk, bonus_speed=bonus_speed, **kwargs)

    def unleash_skill(self):
        print(f">> {self.name} thị uy: ")
        print(f"   - Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")
        print(f"   - Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")


def display_companions(companions_list):
    print("\n--- DANH SÁCH ĐỘI HÌNH SINH VẬT ---")
    if not companions_list:
        print("(Trống)")
        return
    for i, c in enumerate(companions_list, start=1):
        if isinstance(c, Dragon):
            print(f"{i}. [Dragon] {c.name} | Cấp: {c.level} | Atk: +{c.bonus_atk} | Speed: +{c.bonus_speed}")
        elif isinstance(c, Pet):
            print(f"{i}. [Pet] {c.name} | Cấp: {c.level} | Atk: +{c.bonus_atk}")
        elif isinstance(c, Mount):
            print(f"{i}. [Mount] {c.name} | Cấp: {c.level} | Speed: +{c.bonus_speed}")


def main():
    active_companions = []

    print("=== CHẠY THỬ MÔ PHỎNG KIỂM TRA BẪY DỮ LIỆU ===")
    
    print("\n[Test Bẫy 1] Khởi tạo trực tiếp lớp Companion...")
    try:
        c = Companion("Lỗi")
    except TypeError as e:
        print(f"Bẫy thành công lỗi ABC: {e}")

    p1 = Pet("Sói Trắng", bonus_atk=50)
    p2 = Pet("Sói Đen", bonus_atk=60)
    m1 = Mount("Hắc Mã", bonus_speed=20)
    
    print("\n[Test Lai tạo chuẩn] p1 + p2...")
    p3 = p1 + p2
    print(f"Kết quả lai tạo: {p3.name} (Cấp: {p3.level}, Atk: +{p3.bonus_atk})")
    
    print("\n[Test Bẫy 2] Lai tạo sai loài (Pet + Mount)...")
    try:
        error_breed = p1 + m1
    except TypeError as e:
        print(f"Bẫy thành công lỗi lai tạo: {e}")

    print("\n[Test Bẫy 2] Lai tạo sinh vật với một con số (Pet + 100)...")
    try:
        error_breed_num = p1 + 100
    except TypeError as e:
        print(f"Bẫy thành công lỗi lai tạo với số: {e}")

    print("\n[Test Bẫy 3] Kiểm tra nút thắt MRO của Dragon...")
    d1 = Dragon("Rồng Lửa", bonus_atk=500, bonus_speed=200)
    print(f"Khởi tạo Dragon thành công! Atk: +{d1.bonus_atk} | Speed: +{d1.bonus_speed}")

    print("\n[Test Đa hình] Kích hoạt kỹ năng mảng [p3, m1, d1]...")
    equipped = [p3, m1, d1]
    for c in equipped:
        c.unleash_skill()
        
    active_companions.extend([p1, m1, d1])
    print("\n" + "="*40 + "\n")

    while True:
        print("=== COMPANION SYSTEM MENU ===")
        print("1. Xem đội hình sinh vật")
        print("2. Triệu hồi Thú cưng / Thú cưỡi")
        print("3. Triệu hồi Rồng Thần")
        print("4. Lai tạo sinh vật (Toán tử +)")
        print("5. Xuất chiến (Kích hoạt Kỹ năng)")
        print("6. Thoát")
        print("==============================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == "1":
            display_companions(active_companions)
            
        elif choice == "2":
            print("\n1. Triệu hồi Pet")
            print("2. Triệu hồi Mount")
            sub_choice = input("Chọn loại (1-2): ").strip()
            name = input("Nhập tên sinh vật: ").strip()
            if sub_choice == "1":
                atk = int(input("Nhập chỉ số bonus_atk: ") or 0)
                active_companions.append(Pet(name, bonus_atk=atk))
                print(f">> Triệu hồi thành công Pet: {name}")
            elif sub_choice == "2":
                speed = int(input("Nhập chỉ số bonus_speed: ") or 0)
                active_companions.append(Mount(name, bonus_speed=speed))
                print(f">> Triệu hồi thành công Mount: {name}")
            else:
                print("Lựa chọn không hợp lệ.")
                
        elif choice == "3":
            name = input("Nhập tên Rồng Thần: ").strip()
            atk = int(input("Nhập chỉ số bonus_atk: ") or 0)
            speed = int(input("Nhập chỉ số bonus_speed: ") or 0)
            active_companions.append(Dragon(name, bonus_atk=atk, bonus_speed=speed))
            print(f">> Triệu hồi thành công Rồng Thần: {name}")
            
        elif choice == "4":
            display_companions(active_companions)
            if len(active_companions) < 2:
                print("Không đủ số lượng sinh vật trong đội hình để lai tạo.")
                continue
            try:
                idx1 = int(input("Chọn sinh vật 1 (STT): ")) - 1
                idx2 = int(input("Chọn sinh vật 2 (STT): ")) - 1
                
                if idx1 == idx2:
                    print("Không thể tự lai tạo với chính nó.")
                    continue

                obj1 = active_companions[idx1]
                obj2 = active_companions[idx2]
                
                new_beast = obj1 + obj2
                active_companions.append(new_beast)
                
                stat_str = f"Atk: {new_beast.bonus_atk}" if hasattr(new_beast, 'bonus_atk') else ""
                stat_str += f" | Speed: {new_beast.bonus_speed}" if hasattr(new_beast, 'bonus_speed') else ""
                print(f">> Lai tạo thành công! Nhận được: {new_beast.name} (Cấp {new_beast.level}, {stat_str.strip(' | ')})")
            except (ValueError, IndexError):
                print("Vị trí chọn không hợp lệ.")
            except TypeError as e:
                print(f">> Thất bại: {e}")
                
        elif choice == "5":
            print("\n--- XUẤT CHIẾN ---")
            if not active_companions:
                print("(Không có sinh vật nào xuất chiến)")
            for c in active_companions:
                c.unleash_skill()
                
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Companion System!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng thử lại.")

if __name__ == "__main__":
    main()