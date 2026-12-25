def add_student(db: dict, student: str)->None:
    db[student]=[]


def print_student(db:dict, student: str)->None:
    print(f"{student}:")
    if student in db:
        if db:
            sum_grades: float = 0
            for course in db[student]:
                print(course[0], course[1])
                sum_grades += course[1]
            avg: float = sum_grades/len(db[student])
            print(f"average grade {avg}")
        else:
            print("no completed courses")
    else:
        print("no such student in the database")


def add_course(
        db: dict,
        student: str,
        course_info: tuple[str, int],
        )->None:
    courses: list[str] = [course[0] for course in db[student]]
    if course_info[0] not in courses and course_info[1] != 0:
        db[student].append(course_info)


def summary(db: dict)->None:
    print(f"students {len(db)}")
    max_len: int = 0
    high_achiever: str = ""
    max_avg: float = 0
    most_courses_person: str = ""
    for key in db:
        if len(db[key])>max_len:
            max_len = len(db[key])
            most_courses_person = key
        sum_grades: float = 0
        for course in db[key]:
            sum_grades += course[1]
        avg: float = sum_grades / len(db[key])
        if avg > max_avg:
            max_avg = avg
            high_achiever = key
    print(f"most courses completed {max_len} {most_courses_person}")
    print(f"best average grade {max_avg} {high_achiever}")


if __name__ == "__main__":

    students: dict = {}
    add_student(students, "Peter")
    add_student(students, "Eliza")
    add_course(students, "Peter", ("Data Structures and Algorithms", 1))
    add_course(students, "Peter", ("Introduction to Programming", 1))
    add_course(students, "Peter", ("Advanced Course in Programming", 1))
    #peters a bum fr 
    add_course(students, "Eliza", ("Introduction to Programming", 5))
    add_course(students, "Eliza", ("Introduction to Computer Science", 4))
    summary(students)
