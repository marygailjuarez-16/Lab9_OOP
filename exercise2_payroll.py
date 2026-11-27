from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id

    @abstractmethod
    def calculate_pay(self):
        pass

    def __str__(self):
        return f"[{self.emp_id}] {self.name}"


class FullTimeEmployee(Employee):
    def __init__(self, name, emp_id, monthly_salary):
        super().__init__(name, emp_id)
        self.monthly_salary = monthly_salary

    def calculate_pay(self):
        return self.monthly_salary


class PartTimeEmployee(Employee):
    def __init__(self, name, emp_id, hourly_rate, hours_worked):
        super().__init__(name, emp_id)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_pay(self):
        return self.hourly_rate * self.hours_worked


class PayrollSystem:
    def __init__(self):
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def process_payroll(self):
        print("=== Employee Payroll Summary ===")
        total = 0
        for emp in self.employees:
            pay = emp.calculate_pay()
            total += pay
            print(f"{emp} | Pay: P{pay:,.2f}")
        print(f"Total Payroll: P{total:,.2f}")


payroll = PayrollSystem()
payroll.add_employee(FullTimeEmployee("Mia Santos", "FT-101", 35000))
payroll.add_employee(PartTimeEmployee("Leo Cruz", "PT-204", 250, 60))
payroll.process_payroll()