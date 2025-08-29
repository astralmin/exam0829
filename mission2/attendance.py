from abc import ABC, abstractmethod
from dataclasses import dataclass

from constant import *


@dataclass
class UserPoint:
    name: str
    points: int
    user_id: int


class Grade(ABC):
    def __init__(self, item):
        self.item = item

    @abstractmethod
    def print_user_grade(self):
        ...


class GoldGrade(Grade):
    def print_user_grade(self):
        print(f"NAME : {self.item.name}, POINT : {self.item.points}, GRADE : GOLD")


class SilverGrade(Grade):
    def print_user_grade(self):
        print(f"NAME : {self.item.name}, POINT : {self.item.points}, GRADE : SILVER")


class NormalGrade(Grade):
    def print_user_grade(self):
        print(f"NAME : {self.item.name}, POINT : {self.item.points}, GRADE : NORMAL")


class AttendanceData:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        self.id_set = {}
        # user_data[사용자ID][요일]
        self.user_data = [[0] * 100 for _ in range(100)]
        self.points = [0] * 100
        self.grade_list = [] * 100
        self.names = [''] * 100
        self.wednesday_count = [0] * 100
        self.weekend_count = [0] * 100

    def check_user_attendance(self, name, attendance_day):
        self.make_user_id_set(name)
        user_id = self.id_set[name]

        day_index = WEEK_DATA[attendance_day][WEEKDAY_INDEX]
        add_point = WEEK_DATA[attendance_day][WEEKDAY_SCORE]
        self.wednesday_count[user_id] += WEEK_DATA[attendance_day][WEDNESDAY_COUNT]
        self.weekend_count[user_id] += WEEK_DATA[attendance_day][WEEKEND_COUNT]

        self.user_data[user_id][day_index] += 1
        self.points[user_id] += add_point

    def make_user_id_set(self, name):
        id_cnt = len(self.id_set)
        if name not in self.id_set:
            id_cnt += 1
            self.id_set[name] = id_cnt
            self.names[id_cnt] = name

    def read_attendance_file(self, filepath):
        try:
            with open(filepath, encoding='utf-8') as f:
                lines = f.readlines()

                for line in lines:
                    parts = line.strip().split()
                    if len(parts) == 2:
                        self.check_user_attendance(parts[0], parts[1])
                self.calculate_user_attendance_score()
                self.print_removal_user()
        except FileNotFoundError:
            print("파일을 찾을 수 없습니다.")

    def calculate_user_attendance_score(self):
        id_cnt = len(self.id_set)

        for i in range(1, id_cnt + 1):
            self.points[i] += self.bonus_score_count(i)
            grade_item = self.grade_item_creator(UserPoint(self.names[i], self.points[i], i))
            grade_item.print_user_grade()
            self.grade_list.append(grade_item)

    @staticmethod
    def grade_item_creator(item) -> Grade:
        if item.points >= GOLD_POINT:
            grade_item = GoldGrade
        elif item.points >= SILVER_POINT:
            grade_item = SilverGrade
        else:
            grade_item = NormalGrade
        return grade_item(item)

    def bonus_score_count(self, i):
        bonus_cnt = 0
        if self.user_data[i][WEDNESDAY_COUNT] >= BONUS_ATTENDANCE_COUNT:
            bonus_cnt += 1
        if self.user_data[i][SATURDAY_COUNT] + self.user_data[i][SUNDAY_COUNT] >= BONUS_ATTENDANCE_COUNT:
            bonus_cnt += 1
        return bonus_cnt * BONUS_POINT

    def print_removal_user(self):
        print("\nRemoved player")
        print("==============")
        for grade in self.grade_list:
            if (isinstance(grade, NormalGrade)
                    and self.wednesday_count[grade.item.user_id] == 0
                    and self.weekend_count[grade.item.user_id] == 0):
                print(grade.item.name)


if __name__ == "__main__":  # pragma: no cover
    AttendanceData().read_attendance_file(ATTENDANCE_FILE)
