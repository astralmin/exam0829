ATTENDANCE_FILE = "attendance_weekday_500.txt"

BONUS_ATTENDANCE_COUNT = 10

GOLD_POINT = 50
SILVER_POINT = 30
BONUS_POINT = 10

GOLD = 1
SILVER = 2
NORMAL = 0

WEEKDAY_INDEX = 0
WEEKDAY_SCORE = 1
WEDNESDAY_COUNT = 2
WEEKEND_COUNT = 3
SATURDAY_COUNT = 5
SUNDAY_COUNT = 6


id_set = {}

# user_data[사용자ID][요일]
user_data = [[0] * 100 for _ in range(100)]
points = [0] * 100
grade = [0] * 100
names = [''] * 100
wednesday_count = [0] * 100
weekend_count = [0] * 100

# WEEK_DATA = 요일 : [WEEKDAY_INDEX, WEEKDAY_SCORE, WEDNESDAY_COUNT, WEEKEND_COUNT]
WEEK_DATA = {
    "monday": [0, 1, 0, 0],
    "tuesday": [1, 1, 0, 0],
    "wednesday": [2, 3, 1, 0],
    "thursday": [3, 1, 0, 0],
    "friday": [4, 1, 0, 0],
    "saturday": [5, 2, 0, 1],
    "sunday": [6, 2, 0, 1]
}

def check_user_attendance(name, attendance_day):
    make_user_id_set(name)
    user_id = id_set[name]

    day_index = WEEK_DATA[attendance_day][WEEKDAY_INDEX]
    add_point = WEEK_DATA[attendance_day][WEEKDAY_SCORE]
    wednesday_count[user_id] += WEEK_DATA[attendance_day][WEDNESDAY_COUNT]
    weekend_count[user_id] += WEEK_DATA[attendance_day][WEEKEND_COUNT]

    user_data[user_id][day_index] += 1
    points[user_id] += add_point


def make_user_id_set(name):
    id_cnt = len(id_set)
    if name not in id_set:
        id_cnt += 1
        id_set[name] = id_cnt
        names[id_cnt] = name


def read_attendance_file():
    try:
        with open(ATTENDANCE_FILE, encoding='utf-8') as f:
            for _ in range(500):
                line = f.readline()
                if not line:
                    break
                parts = line.strip().split()
                if len(parts) == 2:
                    check_user_attendance(parts[0], parts[1])
            calculate_user_attendance_score()
            print_removal_user()
    except FileNotFoundError:
        print("파일을 찾을 수 없습니다.")


def calculate_user_attendance_score():
    id_cnt = len(id_set)

    for i in range(1, id_cnt + 1):
        points[i] += bonus_score_count(i)
        grade[i] = calculate_grade(i)
        print_user_grade(i)


def print_user_grade(i):
    print(f"NAME : {names[i]}, POINT : {points[i]}, GRADE : {grade_to_label(i)}")


def grade_to_label(i):
    return {
        GOLD: "GOLD",
        SILVER: "SILVER",
        NORMAL: "NORMAL"
    }[grade[i]]


def calculate_grade(i):
    if points[i] >= GOLD_POINT:
        return GOLD
    elif points[i] >= SILVER_POINT:
        return SILVER
    else:
        return NORMAL


def bonus_score_count(i):
    bonus_cnt = 0
    if user_data[i][WEDNESDAY_COUNT] >= BONUS_ATTENDANCE_COUNT:
        bonus_cnt += 1
    if user_data[i][SATURDAY_COUNT] + user_data[i][SUNDAY_COUNT] >= BONUS_ATTENDANCE_COUNT:
        bonus_cnt += 1
    return bonus_cnt * BONUS_POINT


def print_removal_user():
    print("\nRemoved player")
    print("==============")
    id_cnt = len(id_set)
    for i in range(1, id_cnt + 1):
        if grade[i] not in (1, 2) and wednesday_count[i] == 0 and weekend_count[i] == 0:
            print(names[i])


if __name__ == "__main__":
    read_attendance_file()
