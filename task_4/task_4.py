class Student:
    def __init__(self, fio, age, group, avg_score):
        self.fio = fio
        self.age = age
        self.group = group
        self.avg_score = avg_score
    
    def info(self):
        return f"{self.fio}, {self.age} лет, группа {self.group}"
    
    def stipend(self):
        if self.avg_score == 5:
            return 6000
        elif self.avg_score < 5:
            return 4000
        else:
            return 0
    
    def compare_stipend(self, other):
        my_stip = self.stipend()
        other_stip = other.stipend()
        if my_stip > other_stip:
            return "больше"
        elif my_stip < other_stip:
            return "меньше"
        else:
            return "равна"

class Aspirant(Student):
    def __init__(self, fio, age, group, avg_score, work):
        super().__init__(fio, age, group, avg_score)
        self.work = work
    
    def info(self):
        base_info = super().info()
        return f"{base_info}, работа: {self.work}"
    
    def stipend(self):
        if self.avg_score == 5:
            return 8000
        elif self.avg_score < 5:
            return 6000
        else:
            return 0
        