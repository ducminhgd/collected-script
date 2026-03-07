"""Use to demo builtin functions
"""
from fake_data import STUDENT_DATA


def demo_filter_and_sort():
    """Demo filter and sort
    """
    # Filter students who are 15 years old and attendance > 90, sort by attendence descending
    students_15 = list(
        filter(
            lambda student: student["age"] == 15 and student["attendance"] > 90,
            STUDENT_DATA["students"].values(),
        )
    )
    students_15.sort(key=lambda student: (
        -student["attendance"],student["name"]), reverse=False)
    print("Students who are 15 years old:")
    for student in students_15:
        print(f"\t{student['name']}\t{student['attendance']}\t{student['marks']}")


if __name__ == "__main__":
    demo_filter_and_sort()
