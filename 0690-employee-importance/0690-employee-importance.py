class Solution:
    def getImportance(self, employees, id):
        # Map IDs to employees for constant time lookup.
        employee_by_id = {employee.id: employee for employee in employees}

        total = 0
        stack = [id]

        while stack:
            # Add this employee's importance and visit their subordinates.
            employee = employee_by_id[stack.pop()]
            total += employee.importance
            stack.extend(employee.subordinates)

        return total
