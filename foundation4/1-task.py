class Student:
    def __init__(self, first_name, last_name, age, student_id, course):
        self.__first_name = first_name
        self.__last_name = last_name
        if 18 <= age <=30:
            self.__age = age
        else:
            print("notogri yosh kiritdingiz va yoshingizni 18 deb qabul qildik")
            self.__age = 18
        self.__student_id = student_id
        if 1 <= course <= 4:
            self.__course = course
        else:
            print("kursingizni notogri kiritdingiz va 1 - kust deb qabul qildik")
            self.__course = 1

    def get_full_name(self):
        return f"{self.__first_name} {self.__last_name}"

    def get_age(self):
        return self.__age

    def get_student_id(self):
        return self.__student_id

    def get_course(self):
        return self.__course

    def set_age(self, age):
        if 18 <= age <= 30:
            self.__age = age
        else:
            print("belgilangan yoshdan oshdi")

    def set_full_name(self, first_name, last_name):
        self.__first_name = first_name
        self.__last_name = last_name

    def increase_course(self):
        if self.__course >= 4:
            print ("boshqa kotarila olmaysiz!")
        else:
            self.__course += 1

    def update_student_id(self, new_id):
        self.__student_id = new_id
