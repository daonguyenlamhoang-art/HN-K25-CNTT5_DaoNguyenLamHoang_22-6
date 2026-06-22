class Team:
    def __init__(self,code,country,wins,draws,goals_for,goals_against):
        self.code = code
        self.country = country
        self.wins = wins
        self.draws = draws
        self.goals_for = goals_for
        self.goals_against = goals_against

        self.goal_difference = 0
        self.points = 0
        self.status = ""
    
        self.calculate_stats()
        self.evaluate_status()

    def calculate_stats(self):
        hieu_so = self.goals_for - self.goals_against
        total = (self.wins * 3) + (self.draws * 1)

        self.goal_difference = hieu_so
        self.points = total

    def evaluate_status(self):
        status = self.points
        if status < 3:
            self.status = "Nguy cơ bị loại"
        elif 3 <= status < 5:
            self.status = "Cần nỗ lực"
        elif 5 <= status < 7:
            self.status = "Cơ hội cao"
        else:
            self.status = "Chắc chắn đi tiếp"

class WorldCupManager:
    def __init__(self):
        self.teams = []
    def show_table(self):
        if len(self.teams) == 0:
            print("Danh sách rỗng")
            return
        for team in self.teams:
            print(f"Mã: {team.code} | Quốc Gia: {team.country} | Số Trận Thắng: {team.wins} | Số Trận Hoà: {team.draws} | Số bàn ghi: {team.goals_for} | Số Bàn Thủng: {team.goals_against} | Hiệu Số: {team.goal_difference} | Tổng Điểm Số: {team.points} | Đánh Gia: {team.status}   ")

    def add_team(self):
        ma_new = input("Mời Người Dùng Nhập Mã Mới: ")
        if ma_new == "":
            print("Mã Không Đuoc Để Trống")
            return
        for team in self.teams:
            if ma_new == team.code:
                print("Mã Sản Phẩm Đã Tồn Tại")
            
        country_new = input("Mời Người Dùng Nhập Tên quốc gia: ")
        if country_new == "":
            print("Tên Quốc Gia Không Đuoc Để Trống")
            return
        
        wins_new = int(input("mời người dùng nhập số trận thangws: "))
        if wins_new < 0:
            print("phải là số nguyên lớn hơn 0")
        
        draws_new = int(input("mời người dùng nhập số trận hoà: "))
        if draws_new < 0:
            print("phải là số nguyên lớn hơn 0")

        goals_for_new = int(input("mời người dùng nhập số bàn thắng: "))
        if goals_for_new < 0:
            print("phải là số nguyên lớn hơn 0")
        
        goals_against_new = int(input("mời người dùng nhập số bàn thua: "))
        if goals_against_new < 0:
            print("phải là số nguyên lớn hơn 0")

        new_team = Team(
            ma_new,
            country_new,
            wins_new,
            draws_new,
            goals_for_new,
            goals_against_new
        )
        self.teams.append(new_team)
        print("Thêm Dữ Liệu Mới Thành Công")

    def update_match_result(self):
        id_cap_nhat = input("Mời người dùng nhập ID cần cập nhật: ")
        for team in self.teams:
            if id_cap_nhat == team.code:
                team.wins = int(input("Nhập số trận thắng mới: "))
                team.draws = int(input("Nhập số trận hoà mới: "))
                team.goals_for = int(input("Nhập số bàn thắng mới: "))
                team.goals_against = int(input("Nhập số bàn thua mới: "))

                team.calculate_stats()
                team.evaluate_status()

                print("Cập nhật sản phẩm thành công!")
                return

    def delete_team(self):
        id_can_xoa = input("Mời người dùng nhập ID cần xoá: ")
        for team in self.teams:
            if id_can_xoa == team.code:
                confirm = input("Bạn có muốn xoá không Y/N: ")
            
            if confirm.upper() == "Y":
                self.teams.remove(team)
                print("Xoá Thành Công")
            elif confirm.upper() == "N":
                print("Huỷ Thành Công")
            else:
                print("Lựa Chọn Không Hợp Lệ")
            return
        print("không tìm thấy sản phẩm cần xoá")

    def search_team(self):
        list = []
        keyboard = input("Mời Người Dùng Nhập Từ Khoá Muốn Tìm: ").lower()
        for team in self.teams:
            if keyboard in team.country.lower():
                list.append(team)
        if len(list) == 0:
            print("không tìm thấy")
        else:
            for team in list:
                print(f"MÃ: {team.code} | Quốc Gia: {team.country} | Số Trận Thắng: {team.wins} | Số Trận Hoà: {team.draws} | Số bàn ghi: {team.goals_for} | Số Bàn Thủng: {team.goals_against} | Hiệu Số: {team.goal_difference} | Tổng Điểm Số: {team.points} | Đánh Gia: {team.status}")




def main():
    manager = WorldCupManager()
    while True:
        choice = int(input('''
        ================ WORLD CUP 2026 MENU ================
        1. Hiển thị bảng xếp hạng các đội bóng
        2. Thêm đội bóng mới
        3. Cập nhật số liệu trận đấu của đội bóng
        4. Xóa đội bóng khỏi danh sách
        5. Tìm kiếm đội bóng theo quốc gia
        6. Thoát hệ thống
        =====================================================3
        Nhập lựa chọn của bạn:
    '''))
        match choice:
            case 1:
                manager.show_table()
            case 2:
                manager.add_team()
            case 3:
                manager.update_match_result()
            case 4:
                manager.delete_team()
            case 5:
                manager.search_team()
            case 6:
                print("BAI")
                break
main()