
class Employee:
    # Parent Class
    def __init__(self, id: str, name: str):
        self.id = id
        self.name = name

    def get_id(self) -> str:
        return self.id

    def get_name(self) -> str:
        return self.name

    def calculate_salary(self) -> float:
        raise NotImplementedError("Subclass must implement this method")

    def get_info(self) -> str:
        return f"Employee ID: {self.id}, Name: {self.name}"


# Child Class 1: Full-Time Employee
class FullTimeEmployee(Employee):

    def __init__(self, id: str, name: str,
                 base_salary: float, bonus: float):
        super().__init__(id, name)
        self.base_salary = base_salary
        self.bonus = bonus

    def calculate_salary(self) -> float:
        return self.base_salary + self.bonus

    def get_info(self) -> str:
        return (f"Full-Time Employee: {self.name}, "
                f"ID: {self.id}, "
                f"Base Salary: {self.base_salary}, "
                f"Bonus: {self.bonus}, "
                f"Total Salary: {self.calculate_salary()}")


# Child Class 2: Part-Time Employee
class PartTimeEmployee(Employee):

    def __init__(self, id: str, name: str,
                 hourly_rate: float, hours_worked: int):
        super().__init__(id, name)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self) -> float:
        return self.hourly_rate * self.hours_worked

    def get_info(self) -> str:
        return (f"Part-Time Employee: {self.name}, "
                f"ID: {self.id}, "
                f"Hourly Rate: {self.hourly_rate}, "
                f"Hours Worked: {self.hours_worked}, "
                f"Total Salary: {self.calculate_salary()}")


# Child Class 3: Contractor
class Contractor(Employee):

    def __init__(self, id: str, name: str,
                 daily_rate: float, days_worked: int):
        super().__init__(id, name)
        self.daily_rate = daily_rate
        self.days_worked = days_worked

    def calculate_salary(self) -> float:
        return self.daily_rate * self.days_worked

    def get_info(self) -> str:
        return (f"Contractor: {self.name}, "
                f"ID: {self.id}, "
                f"Daily Rate: {self.daily_rate}, "
                f"Days Worked: {self.days_worked}, "
                f"Total Salary: {self.calculate_salary()}")


# Main Program
if __name__ == "__main__":

    # Creating Objects
    emp1 = FullTimeEmployee("E01", "Ali", 50000, 10000)

    emp2 = PartTimeEmployee("E02", "Ahmed", 500, 80)

    emp3 = Contractor("E03", "Sara", 3000, 20)

    # Polymorphism
    employees = [emp1, emp2, emp3]

    print("===== PAYROLL MANAGEMENT SYSTEM =====")

    for employee in employees:
        print(employee.get_info())
        print("Calculated Salary:", employee.calculate_salary())
        print("-------------------------------------")
