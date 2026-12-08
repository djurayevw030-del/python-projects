class MyDate:
    def __init__(self, day, month, year):
        if self.isValidDate(day, month, year) == True:
            self.day = day
            self.month = month
            self.year = year
        else:
            raise ValueError("Invalid date")

    def isLeapYear(self, year):
        if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
            return True
        else:
            return False

    def isValidDate(self, day, month, year):
        if not 1 <= year <= 9999:
            return False
        if not 1 <= month <= 12:
            return False
        if month in (1, 3, 5, 7, 8, 10, 12):
            if not 1 <= day <= 31:
                return False
        elif month in (4, 6, 9, 11):
            if not 1 <= day <= 30:
                return False
        elif month == 2:
            if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
                if not 1 <= day <= 29:
                    return False
            else:
                if not 1 <= day <= 28:
                    return False
        return True

    def setDate(self, day, month, year):
        if self.isValidDate(day, month, year) == True:
            self.day = day
            self.month = month
            self.year = year
        else:
            raise ValueError("Invalid date")

    def nextDay(self):
        if self.day < 28:
            self.day += 1
        elif self.month == 2:
            if self.isLeapYear(self.year) and self.day == 28:
                self.day += 1
            else:
                self.day = 1
                self.month += 1
        elif self.month in (4, 6, 9, 11) and self.day == 30:
            self.day = 1
            self.month += 1
        elif self.day == 31:
            self.day = 1
            if self.month == 12:
                self.month = 1
                self.year += 1
            else:
                self.month += 1
        else:
            self.day += 1

    def previousDay(self):
        if self.day > 1:
            self.day -= 1
        elif self.month == 1:
            self.day = 31
            self.month = 12
            self.year -= 1
        else:
            self.month -= 1
            if self.month == 2:
                if self.isLeapYear(self.year):
                    self.day = 29
                else:
                    self.day = 28
            elif self.month in (4, 6, 9, 11):
                self.day = 30
            else:
                self.day = 31

    def nextMonth(self):
        if self.month == 12:
            self.month = 1
            self.year += 1
        else:
            self.month += 1
        if self.month == 2:
            if self.isLeapYear(self.year) and self.day > 29:
                self.day = 29
            elif not self.isLeapYear(self.year) and self.day > 28:
                self.day = 28
        elif self.month in (4, 6, 9, 11):
            if self.day > 30:
                self.day = 30

    def previousMonth(self):
        if self.month == 1:
            self.month = 12
            self.year -= 1
        else:
            self.month -= 1
        if self.month == 2:
            if self.isLeapYear(self.year) and self.day > 29:
                self.day = 29
            elif not self.isLeapYear(self.year) and self.day > 28:
                self.day = 28
        elif self.month in (4, 6, 9, 11):
            if self.day > 30:
                self.day = 30

    def nextYear(self):
        self.year += 1
        if self.month == 2 and self.day == 29:
            if not self.isLeapYear(self.year):
                self.day = 28

    def previousYear(self):
        self.year -= 1
        if self.month == 2 and self.day == 29:
            if not self.isLeapYear(self.year):
                self.day = 28

    def __str__(self):
        return f"{self.day:02d}.{self.month:02d}.{self.year:04d}"

sana = MyDate(15, 6, 2023)
sana.nextDay()
print(sana)  # 16-Iyun 2023 yil

sana = MyDate(30, 4, 2023)
sana.nextDay()
print(sana)  # 01-May 2023 yil

sana = MyDate(31, 12, 2023)
sana.nextDay()
print(sana)  # 01-Yanvar 2024 yil

sana = MyDate(1, 5, 2023)
sana.previousDay()
print(sana)  # 30-Aprel 2023 yil

sana = MyDate(28, 2, 2024)
sana.nextDay()
print(sana)  # 29-Fevral 2024 yil

sana = MyDate(29, 2, 2024)
sana.nextDay()
print(sana)  # 01-Mart 2024 yil

sana = MyDate(28, 2, 2023)
sana.nextDay()
print(sana)  # 01-Mart 2023 yil

sana = MyDate(1, 1, 2023)
sana.previousDay()
print(sana)  # 31-Dekabr 2022 yil

try:
    sana = MyDate(15, 6, 10000)
except ValueError as e:
    print(e)  # Noto'g'ri sana kiritildi!

try:
    sana = MyDate(15, 13, 2023)
except ValueError as e:
    print(e)  # Noto'g'ri sana kiritildi

try:
    sana = MyDate(32, 5, 2023)
except ValueError as e:
    print(e)  # Noto'g'ri sana kiritildi!

sana = MyDate(15, 6, 2023)
sana.setDate(5, 7, 2023)
print(sana)  # 05-Iyul 2023 yil

try:
    sana = MyDate(15, 6, 2023)
    sana.setDate(31, 4, 2023)
except ValueError as e:
    print(e)  # Noto'g'ri sana kiritildi!