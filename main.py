
class Students():
    def __init__(self, id, name, thoery_score, practice_score, assignment_score, average_score, academic_type):
        self.id = id
        self.name = name
        self.thoery_score = thoery_score
        self.practice_score = practice_score
        self.assignment_score = assignment_score

        self.average_score = Students.callate_avarage()
        self.academic_type = Students.classify_type()

    def callate_avarage(self):
        return self.thoery_score * 0.4 + self.practice_score * 0.4 + self.assignment_score * 0.2
    def classify_type(self):
        if self.average_score >= 8.0:
            return "Giỏi"
        elif self.average_score >= 6.5:
            return "khá"
        elif self.average_score >= 5.0:
            return "Trung bình"
        else:
            return "Yếu"


class StudentManager():
    def __init__(self):
        self.students = []

    def add_student(self):
        while True:
            id = input("Mời nhập id sinh viên: ").strip().upper()
            if StudentManager.find_by_id(id, self.students) != -1:
                print("ID đã bị trùng!")
                continue
            break
        while True:
            name = input("Mời nhập tên sinh viên: ").strip().capitalize()
            if len(name) == 0:
                print("Tên sinh viên không được trống!")
                continue
            break
        while True:
            try:
                thoery_score = int(input("Mời nhập điểm lý thuyết: "))
                if StudentManager.validate(thoery_score):
                    break
                else:
                    print("Điểm không hợp lệ!")
                    continue
            except ValueError:
                print("Vui lòng nhập số nguyên!")
        while True:
            try:
                practice_score = int(input("Mời nhập điểm thực hành: "))
                if StudentManager.validate(practice_score):
                    break
                else:
                    print("Điểm không hợp lệ!")
                    continue
            except ValueError:
                print("Vui lòng nhập số nguyên!")
        while True:
            try:
                assignment_score = int(input("Mời nhập điểm thực hành: "))
                if StudentManager.validate(assignment_score):
                    break
                else:
                    print("Điểm không hợp lệ!")
                    continue
            except ValueError:
                print("Vui lòng nhập số nguyên!")
        Student = [id, name, thoery_score, practice_score, assignment_score, Students.callate_avarage(), Students.classify_type()]
        self.students.append(Student)
        print("Thêm sinh viên thành công!")
    
    def show_all(self):
        if len(self.students) == 0:
            print("Danh sách đang rỗng !")
            return
        print("Mã sinh viên | Họ tên    | Điểm lý thuyết    | Điểm thực hành    | Điểm bài tập  |  Điểm tổng kết |  Học lực")
        for item in self.students:
            print(f"{item.id} | {item.name}    | {item.thoery_score}    | {item.practice_score}    | {item.assignment_score}  |  {item.average_score} |  {item.academic_type}")


    def update_student(self):
        while True:
            id = input("Mời nhập id sinh viên: ").strip().upper()
            index = StudentManager.find_by_id(id, self.students)
            if index != -1:
                while True:
                    try:
                        thoery_score = int(input("Mời nhập điểm lý thuyết: "))
                        if StudentManager.validate(thoery_score):
                            break
                        else:
                            print("Điểm không hợp lệ!")
                            continue
                    except ValueError:
                        print("Vui lòng nhập số nguyên!")
                while True:
                    try:
                        practice_score = int(input("Mời nhập điểm thực hành: "))
                        if StudentManager.validate(practice_score):
                            break
                        else:
                            print("Điểm không hợp lệ!")
                            continue
                    except ValueError:
                        print("Vui lòng nhập số nguyên!")
                while True:
                    try:
                        assignment_score = int(input("Mời nhập điểm thực hành: "))
                        if StudentManager.validate(assignment_score):
                            break
                        else:
                            print("Điểm không hợp lệ!")
                            continue
                    except ValueError:
                        print("Vui lòng nhập số nguyên!")
                self.students[index].thoery_score = thoery_score
                self.students[index].practice_score = practice_score
                self.students[index].assignment_score = assignment_score
                self.students[index].average_score = Students.callate_avarage()
                self.students[index].academic_type = Students.classify_type()
                print("Đã cập nhập thành công!")
                return
            else: 
                print("Không tìm thấy mã sinh viên")
                return
    def delete_student(self):
        while True:
            id = input("Mời nhập id sinh viên: ").strip().upper()
            index = StudentManager.find_by_id(id, self.students)
            if index != -1:
                while True:
                    chosse = input("Bạn có chắc muốn xóa sinh viên này không? (Y/N)").strip().upper()
                    match chosse:
                        case "Y":
                            self.students.pop(index)
                            print("Đã xóa sinh viên thành công!")
                            return
                        case "N":
                            print("Sinh viên đã được giữ lại trong danh sách!")
                            return
                        case _:
                            print("Mời nhập đúng lựa chọn!")
            else: 
                print("Không tìm thấy mã sinh viên")
                return
            
    def search_student(self):
        while True:
            name = input("Mời nhập tên sinh viên: ").strip().capitalize()
            if len(name) == 0:
                print("Tên sinh viên không được trống!")
                continue
            break
        flag = 1
        for item in self.students:
            flag = 0
            print("Mã sinh viên | Họ tên    | Điểm lý thuyết    | Điểm thực hành    | Điểm bài tập  |  Điểm tổng kết |  Học lực")
            print(f"{item.id} | {item.name}    | {item.thoery_score}    | {item.practice_score}    | {item.assignment_score}  |  {item.average_score} |  {item.academic_type}")
        if flag:
            print("Không tìm thấy tên sinh viên!")
        return

    def find_by_id(id, self):
        for index, item in enumerate(self):
            if item.id == id:
                return index
        return -1

    def validate(thoery_score):
        if thoery_score >= 0 and thoery_score <= 10:
            return True
        else: return False




def print_menu():
    print("""
============ MENU ============
1. Hiển thị danh sách sinh viên
2. Thêm sinh viên mới
3. Cập nhập điểm sinh viên
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Thoát
==============================
""")
    
def main():
    while True:
        manager = StudentManager()
        print_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        match choice:
            case "1":
                manager.show_all()
            case "2":
                manager.add_student()
            case "3":
                manager.update_student()
            case "4":
                manager.delete_student()
            case "5":
                manager.search_student()
            case "6":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()
