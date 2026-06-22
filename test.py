class Player:
    def __init__(self, id, name, speed_score, technique_score, goal_score):
        self.id = id
        self.name = name
        self.speed_score = speed_score
        self.technique_score = technique_score
        self.goal_score = goal_score

        self.average_score = 0
        self.performance_type = ""

        self.calculate_average()
        self.classify_performance()

    def calculate_average(self):
        average = (
            self.speed_score * 0.3
            + self.technique_score * 0.4
            + self.goal_score * 0.3
        )

        self.average_score = round(average, 2)

    def classify_performance(self):
        if self.average_score < 5:
            self.performance_type = "Dự bị yếu"

        elif self.average_score < 6.5:
            self.performance_type = "Trung bình"

        elif self.average_score < 8:
            self.performance_type = "Tốt"

        else:
            self.performance_type = "Ngôi sao"


class PlayerManager:
    def __init__(self):
        self.players = []

    def show_all(self):
        if len(self.players) == 0:
            print("Danh sách cầu thủ đang rỗng!")
            return

        for player in self.players:
            print(
                f"Mã: {player.id} | "
                f"Họ Tên: {player.name} | "
                f"Tốc Độ: {player.speed_score} | "
                f"Kỹ Thuật: {player.technique_score} | "
                f"Ghi Bàn: {player.goal_score} | "
                f"Điểm Phong Độ: {player.average_score} | "
                f"Phân Loại: {player.performance_type}"
            )

    def add_player(self):
        id_new = input(
            "Mời Người Dùng Nhập Mã Cầu Thủ: "
        ).strip()

        if id_new == "":
            print("Mã Cầu Thủ Không Được Để Trống")
            return

        for player in self.players:
            if id_new == player.id:
                print("Mã Cầu Thủ Đã Tồn Tại")
                return

        name_new = input(
            "Mời Người Dùng Nhập Họ Tên: "
        ).strip()

        if name_new == "":
            print("Họ Tên Không Được Để Trống")
            return

        try:
            speed_new = float(
                input("Nhập Điểm Tốc Độ: ")
            )
        except:
            print("Dữ Liệu Không Hợp Lệ")
            return

        if speed_new < 0 or speed_new > 10:
            print("Điểm Phải Từ 0 Đến 10")
            return

        try:
            technique_new = float(
                input("Nhập Điểm Kỹ Thuật: ")
            )
        except:
            print("Dữ Liệu Không Hợp Lệ")
            return

        if technique_new < 0 or technique_new > 10:
            print("Điểm Phải Từ 0 Đến 10")
            return

        try:
            goal_new = float(
                input("Nhập Điểm Ghi Bàn: ")
            )
        except:
            print("Dữ Liệu Không Hợp Lệ")
            return

        if goal_new < 0 or goal_new > 10:
            print("Điểm Phải Từ 0 Đến 10")
            return

        new_player = Player(
            id_new,
            name_new,
            speed_new,
            technique_new,
            goal_new
        )

        self.players.append(new_player)

        print("Thêm Cầu Thủ Thành Công!")

    def update_player(self):
        id_update = input(
            "Mời Người Dùng Nhập Mã Cầu Thủ Cần Cập Nhật: "
        ).strip()

        for player in self.players:

            if id_update == player.id:

                try:
                    player.speed_score = float(
                        input("Nhập Điểm Tốc Độ Mới: ")
                    )

                    player.technique_score = float(
                        input("Nhập Điểm Kỹ Thuật Mới: ")
                    )

                    player.goal_score = float(
                        input("Nhập Điểm Ghi Bàn Mới: ")
                    )

                except:
                    print("Dữ Liệu Không Hợp Lệ")
                    return

                if (
                    player.speed_score < 0
                    or player.speed_score > 10
                    or player.technique_score < 0
                    or player.technique_score > 10
                    or player.goal_score < 0
                    or player.goal_score > 10
                ):
                    print("Điểm Phải Từ 0 Đến 10")
                    return

                player.calculate_average()
                player.classify_performance()

                print("Cập Nhật Cầu Thủ Thành Công!")
                return

        print("Không Tìm Thấy Cầu Thủ Cần Cập Nhật!")

    def delete_player(self):
        id_delete = input(
            "Mời Người Dùng Nhập Mã Cầu Thủ Cần Xóa: "
        ).strip()

        for player in self.players:

            if id_delete == player.id:

                confirm = input(
                    "Bạn Có Chắc Muốn Xóa Cầu Thủ Này Không? (Y/N): "
                )

                if confirm.upper() == "Y":

                    self.players.remove(player)

                    print("Xóa Cầu Thủ Thành Công!")

                elif confirm.upper() == "N":

                    print("Đã Hủy Thao Tác!")

                else:

                    print("Nhập Chưa Đúng!")

                return

        print("Không Tìm Thấy Cầu Thủ Cần Xóa!")

    def search_player(self):
        list = []

        keyword = input(
            "Mời Người Dùng Nhập Từ Khóa Muốn Tìm: "
        ).lower()

        for player in self.players:

            if keyword in player.name.lower():

                list.append(player)

        if len(list) == 0:

            print("Không Tìm Thấy Cầu Thủ Phù Hợp!")

        else:

            for player in list:

                print(
                    f"Mã: {player.id} | "
                    f"Họ Tên: {player.name} | "
                    f"Tốc Độ: {player.speed_score} | "
                    f"Kỹ Thuật: {player.technique_score} | "
                    f"Ghi Bàn: {player.goal_score} | "
                    f"Điểm Phong Độ: {player.average_score} | "
                    f"Phân Loại: {player.performance_type}"
                )


def main():
    manager = PlayerManager()

    while True:

        try:
            choice = int(input('''
================ MENU ================
1. Hiển thị danh sách cầu thủ
2. Thêm cầu thủ mới
3. Cập nhật thông tin cầu thủ
4. Xóa cầu thủ
5. Tìm kiếm cầu thủ
6. Thoát
=====================================
Nhập lựa chọn của bạn:
'''))
        except:
            print("Vui Lòng Nhập Số!")
            continue

        match choice:

            case 1:
                manager.show_all()

            case 2:
                manager.add_player()

            case 3:
                manager.update_player()

            case 4:
                manager.delete_player()

            case 5:
                manager.search_player()

            case 6:
                print(
                    "Cảm ơn bạn đã sử dụng hệ thống quản lý cầu thủ bóng đá!"
                )
                break

            case _:
                print("Lựa Chọn Không Hợp Lệ!")


main()
