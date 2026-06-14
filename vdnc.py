"""
====================================================
PHÂN TÍCH & CLEAN CODE
====================================================

1. Các vấn đề của hệ thống cũ

- Vi phạm PEP8:
    + Tên biến khó hiểu.
    + Không có docstring.
    + Logic dồn vào một hàm lớn.

- Không có Exception Handling:
    + Nhập sai kiểu dữ liệu làm chương trình crash.
    + API thiếu dữ liệu gây KeyError.

- Không có Logging:
    + Không biết người dùng đã thao tác gì.
    + Không biết lỗi xảy ra ở đâu.

- Không có Unit Test:
    + Logic xác định đội thắng không được kiểm thử.


====================================================
GIẢI PHÁP REFACTOR
====================================================

1. Chia nhỏ chức năng thành các hàm:
    - display_matches()
    - add_match()
    - update_score()
    - determine_winner()
    - generate_report()

2. Logging:
    - Ghi log vào file tournament_app.log

3. Exception Handling:
    - ValueError
    - KeyError

4. Tuân thủ PEP8:
    - snake_case
    - docstring đầy đủ

====================================================
"""

import logging


# ==================================================
# LOGGING CONFIG
# ==================================================

logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)


# ==================================================
# DATA
# ==================================================

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]


# ==================================================
# FUNCTIONS
# ==================================================

def display_matches(match_list):
    """
    Hiển thị danh sách trận đấu.

    Args:
        match_list (list)

    Returns:
        None
    """

    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")

    print(
        f"{'Mã trận':<10} | "
        f"{'Đội A':<15} | "
        f"{'Đội B':<15} | "
        f"{'Tỷ số':<8} | "
        f"Trạng thái"
    )

    print("-" * 70)

    for match in match_list:
        try:
            print(
                f"{match['match_id']:<10} | "
                f"{match['team_a']:<15} | "
                f"{match['team_b']:<15} | "
                f"{match['score_a']}-{match['score_b']:<5} | "
                f"{match['status']}"
            )

        except KeyError as error:
            logging.error(
                f"Missing key in match data: {error}"
            )

    logging.info("User viewed the match list.")


def add_match(match_list):
    """
    Thêm trận đấu mới.
    """

    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = input("Nhập mã trận đấu: ").strip()

    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning(
            "User tried to add a match with empty match ID."
        )
        return

    for match in match_list:
        if match["match_id"] == match_id:
            print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(
                f"Match ID {match_id} already exists."
            )
            return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logging.warning(
            "User tried to add a match with empty team name."
        )
        return

    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }

    match_list.append(new_match)

    print(
        f"Thành công: Đã thêm trận đấu {match_id}."
    )

    logging.info(
        f"Match {match_id} added successfully"
    )


def input_score(team_name):
    """
    Nhập điểm hợp lệ.
    """

    while True:

        try:
            score = int(
                input(f"Nhập điểm {team_name}: ")
            )

            if score < 0:
                print(
                    "Điểm số phải lớn hơn hoặc bằng 0."
                )

                logging.error(
                    f"Negative score input detected: {score}"
                )

                continue

            return score

        except ValueError as error:

            print(
                "Điểm số phải là số nguyên. Vui lòng nhập lại."
            )

            logging.error(
                f"Invalid score input. Error: {error}"
            )


def update_score(match_list):
    """
    Cập nhật tỷ số.
    """

    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")

    match_id = input(
        "Nhập mã trận đấu cần cập nhật: "
    ).strip()

    target_match = None

    for match in match_list:
        if match["match_id"] == match_id:
            target_match = match
            break

    if target_match is None:
        print(
            f"Không tìm thấy trận đấu mang mã {match_id}."
        )

        logging.warning(
            f"User tried to update non-existing match {match_id}"
        )

        return

    print(
        f"\nTrận đấu: "
        f"{target_match['team_a']} vs "
        f"{target_match['team_b']} "
        f"({target_match['status']})"
    )

    score_a = input_score("Đội A")
    score_b = input_score("Đội B")

    status = "Pending"

    if score_a == 0 and score_b == 0:

        confirm = input(
            "Tỷ số đang là 0-0. "
            "Trọng tài có xác nhận trận đã hoàn thành không? (y/n): "
        ).lower()

        if confirm == "y":
            status = "Completed"

    else:
        status = "Completed"

    target_match["score_a"] = score_a
    target_match["score_b"] = score_b
    target_match["status"] = status

    print(
        f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}."
    )

    logging.info(
        f"Match {match_id} score updated successfully"
    )


def determine_winner(match):
    """
    Xác định đội thắng.

    Args:
        match (dict)

    Returns:
        str
    """

    if match["status"] == "Pending":
        return "Not Started"

    if match["score_a"] > match["score_b"]:
        return match["team_a"]

    if match["score_b"] > match["score_a"]:
        return match["team_b"]

    return "Draw"


def generate_report(match_list):
    """
    Báo cáo thống kê.
    """

    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")

    completed_count = 0

    for match in match_list:

        try:

            if match["status"] == "Completed":

                winner = determine_winner(match)

                print(
                    f"{match['match_id']}: "
                    f"{match['team_a']} "
                    f"{match['score_a']}-"
                    f"{match['score_b']} "
                    f"{match['team_b']} "
                    f"| Kết quả: {winner}"
                )

                completed_count += 1

        except KeyError as error:

            logging.error(
                f"Missing key in report: {error}"
            )

    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")

    print(
        f"\nTổng số trận đã hoàn thành: "
        f"{completed_count}"
    )

    logging.info(
        "User generated tournament report."
    )


# ==================================================
# MAIN PROGRAM
# ==================================================

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
    print("1. Hiển thị lịch thi đấu & Kết quả")
    print("2. Thêm trận đấu mới")
    print("3. Cập nhật tỷ số trận đấu")
    print("4. Báo cáo thống kê")
    print("5. Thoát chương trình")
    print("==================================================")

    choice = input(
        "Chọn chức năng (1-5): "
    )

    if choice == "1":
        display_matches(matches)

    elif choice == "2":
        add_match(matches)

    elif choice == "3":
        update_score(matches)

    elif choice == "4":
        generate_report(matches)

    elif choice == "5":
        logging.info(
            "Tournament system closed."
        )

        print("Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ.")

        logging.warning(
            "Invalid menu choice selected"
        )

        """
====================================================
UNIT TEST
====================================================

Test determine_winner()

1. Team A thắng
2. Trận hòa
3. Trận chưa diễn ra
====================================================
"""

import unittest

from main import determine_winner


class TestDetermineWinner(unittest.TestCase):

    def test_team_a_win(self):

        match = {
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 2,
            "score_b": 0,
            "status": "Completed"
        }

        self.assertEqual(
            determine_winner(match),
            "T1"
        )

    def test_draw(self):

        match = {
            "team_a": "JDG",
            "team_b": "BLG",
            "score_a": 1,
            "score_b": 1,
            "status": "Completed"
        }

        self.assertEqual(
            determine_winner(match),
            "Draw"
        )

    def test_pending_match(self):

        match = {
            "team_a": "G2",
            "team_b": "FNC",
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }

        self.assertEqual(
            determine_winner(match),
            "Not Started"
        )


if __name__ == "__main__":
    unittest.main()