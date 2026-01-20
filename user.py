class User:
    def __init__(self, age, gender, income):
        self.age = age
        self.gender = gender
        self.income = income

    def to_list(self):
        return [self.age, self.gender, self.income]