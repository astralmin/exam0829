ATTENDANCE_FILE = "attendance_weekday_500.txt"
TEST_FILE = "Test.txt"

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

FILE_NOT_FOUND = "파일을 찾을 수 없습니다.\n"
TEST_SUCCESS_RESULT = ("NAME : Umar, POINT : 48, GRADE : SILVER\n"
           "NAME : Daisy, POINT : 45, GRADE : SILVER\n"
           "NAME : Alice, POINT : 61, GRADE : GOLD\n"
           "NAME : Xena, POINT : 91, GRADE : GOLD\n"
           "NAME : Ian, POINT : 23, GRADE : NORMAL\n"
           "NAME : Hannah, POINT : 127, GRADE : GOLD\n"
           "NAME : Ethan, POINT : 44, GRADE : SILVER\n"
           "NAME : Vera, POINT : 22, GRADE : NORMAL\n"
           "NAME : Rachel, POINT : 54, GRADE : GOLD\n"
           "NAME : Charlie, POINT : 58, GRADE : GOLD\n"
           "NAME : Steve, POINT : 38, GRADE : SILVER\n"
           "NAME : Nina, POINT : 79, GRADE : GOLD\n"
           "NAME : Bob, POINT : 8, GRADE : NORMAL\n"
           "NAME : George, POINT : 42, GRADE : SILVER\n"
           "NAME : Quinn, POINT : 6, GRADE : NORMAL\n"
           "NAME : Tina, POINT : 24, GRADE : NORMAL\n"
           "NAME : Will, POINT : 36, GRADE : SILVER\n"
           "NAME : Oscar, POINT : 13, GRADE : NORMAL\n"
           "NAME : Zane, POINT : 1, GRADE : NORMAL\n"
           "\n"
           "Removed player\n"
           "==============\n"
           "Bob\nZane\n"
           )

TEST_USER_ATTENDANCE_RESULT = ('NAME : noname, POINT : 1, GRADE : NORMAL\n'
           'NAME : noname1, POINT : 28, GRADE : NORMAL\n')

TEST_PRINT_REMOVAL_RESULT = ('NAME : noname, POINT : 1, GRADE : NORMAL\n'
           'NAME : noname1, POINT : 28, GRADE : NORMAL\n'
           '\n'
           'Removed player\n'
           '==============\n'
           'noname\n')

TEST_USER_OUTPUT_RESULT = ('NAME : noname1, POINT : 1, GRADE : NORMAL\n'
           'NAME : noname2, POINT : 3, GRADE : NORMAL\n'
           '\n'
           'Removed player\n'
           '==============\n'
           'noname1\n')
