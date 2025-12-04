import unittest
from systems.q1_payroll import EmployeePayrollSystem

class TestEmployeePayrollSystem(unittest.TestCase):
    def setUp(self):
        self.system=EmployeePayrollSystem()
        self.system.add_employee("Rajan",20000)

    def test_add_employee(self):
        result=self.system.add_employee("mahi",15000)
        self.assertTrue(result)
        self.assertIn("mahi",self.system.employees)

    def test_update_salary_success(self):
        # ensure the employee exists before updating
        self.system.add_employee("mahi",15000)
        result=self.system.update_salary("mahi",35000)
        self.assertTrue(result)
        self.assertEqual(35000,self.system.employees["mahi"])

    def test_update_salary_fail(self):
        result=self.system.update_salary("Roshan",20000)
        self.assertFalse(result)
        # existing employee salary must remain unchanged
        self.assertEqual(20000,self.system.employees["Rajan"])

    def test_view_all_employees(self):
        employees=self.system.view_all_employees()
        self.assertEqual(employees,{"Rajan":20000})

    def test_delete_employees_success(self):
        result=self.system.delete_employee("Rajan")
        self.assertTrue(result)
        self.assertFalse(self.system.delete_employee("Pradeep"))

    def test_delete_employee_fail(self):
        result=self.system.delete_employee("Pradeep")
        self.assertFalse(result)

if __name__=="__main__":
    unittest.main()