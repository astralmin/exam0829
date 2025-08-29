import os
import pytest

from attendance import AttendanceData
from constant import *


@pytest.fixture
def create_and_delete_file():
    file_path = TEST_FILE
    with open(file_path, "w") as f:
        f.write("noname1 monday\nnoname2 wednesday\n")

    yield

    if os.path.exists(file_path):
        os.remove(file_path)


def test_check_user_attendance():
    attendance_data = AttendanceData()
    attendance_data.check_user_attendance("noname", "monday")
    attendance_data.check_user_attendance("noname1", "friday")

    assert attendance_data.user_data[1][0] == 1
    assert attendance_data.user_data[2][4] == 1


def test_read_attendance_file(create_and_delete_file, capsys):
    attendance_data = AttendanceData()
    attendance_data.read_attendance_file(TEST_FILE)

    assert "noname1" in attendance_data.id_set
    assert "noname2" in attendance_data.id_set
    assert attendance_data.points[attendance_data.id_set["noname1"]] > 0
    captured = capsys.readouterr()
    assert TEST_USER_OUTPUT_RESULT == captured.out


def test_read_attendance_file_success_output(capsys):
    attendance_data = AttendanceData()
    attendance_data.read_attendance_file(ATTENDANCE_FILE)
    captured = capsys.readouterr()

    assert TEST_SUCCESS_RESULT == captured.out


def test_read_attendance_file_error_output(capsys):
    attendance_data = AttendanceData()
    attendance_data.read_attendance_file(TEST_FILE)
    captured = capsys.readouterr()

    assert FILE_NOT_FOUND == captured.out


def test_calculate_user_attendance_score(capsys):
    attendance_data = AttendanceData()
    attendance_data.check_user_attendance("noname", "monday")
    attendance_data.check_user_attendance("noname1", "friday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.calculate_user_attendance_score()
    captured = capsys.readouterr()

    assert TEST_USER_ATTENDANCE_RESULT == captured.out


def test_print_removal_user(capsys):
    attendance_data = AttendanceData()
    attendance_data.check_user_attendance("noname", "monday")
    attendance_data.check_user_attendance("noname1", "friday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.check_user_attendance("noname1", "wednesday")
    attendance_data.calculate_user_attendance_score()
    attendance_data.print_removal_user()
    captured = capsys.readouterr()

    assert TEST_PRINT_REMOVAL_RESULT == captured.out
