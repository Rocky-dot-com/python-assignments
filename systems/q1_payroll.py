class EmployeePayrollSystem:
    def __init__(self):
        self.employees={}

    def add_employee(self,name,salary):
        self.employees[name]=salary
        return True
    
    def update_salary(self,name,salary):
        if name in self.employees:
            self.employees[name]=salary
            return True
        return False
    
    def view_all_employees(self):
        return self.employees
    
    def delete_employee(self,name):
        if name in self.employees:
            del self.employees[name]
            return True
        return False
    
