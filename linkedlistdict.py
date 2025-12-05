from typing import Optional, Dict, Any

class Node:
    def __init__(self, data: Dict[str, Any]):
        self.data: Dict[str, Any] = data
        self.next: Optional['Node'] = None

class LinkedList:
    def __init__(self):
        self.head: Optional[Node] = None

    def append(self, data: Dict[str, Any]) -> None:
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new_node

    def find_by_adm(self, adm: str) -> Optional[Dict[str, Any]]:
        cur = self.head
        while cur:
            if cur.data.get('adm') == adm:
                return cur.data
            cur = cur.next
        return None

    def delete_by_adm(self, adm: str) -> bool:
        prev = None
        cur = self.head
        while cur:
            if cur.data.get('adm') == adm:
                if prev:
                    prev.next = cur.next
                else:
                    self.head = cur.next
                return True
            prev = cur
            cur = cur.next
        return False

    def update_grades(self, adm: str, grades: Dict[str, int]) -> bool:
        cur = self.head
        while cur:
            if cur.data.get('adm') == adm:
                cur.data['grades'] = grades
                return True
            cur = cur.next
        return False

    def print_all(self) -> None:
        cur = self.head
        idx = 1
        while cur:
            d = cur.data
            grades = d.get('grades', {})
            avg = None
            if isinstance(grades, dict) and grades:
                avg = sum(grades.values()) / len(grades)
            avg_str = f"{avg:.2f}" if avg is not None else "N/A"
            print(
                f"Node {idx} - Name: {d.get('name')}, Adm: {d.get('adm')}, "
                f"Grades: {grades}, Average: {avg_str}"
            )
            cur = cur.next
            idx += 1

if __name__ == "__main__":
    # Demo: three students, each with 3 unit grades
    students = [
        {"name": "Asante Hene", "adm": "ADM001", "grades": {"Unit1": 85, "Unit2": 78, "Unit3": 92}},
        {"name": "Deric Kelvin", "adm": "ADM002", "grades": {"Unit1": 74, "Unit2": 81, "Unit3": 69}},
        {"name": "Alice Achieng", "adm": "ADM003", "grades": {"Unit1": 91, "Unit2": 88, "Unit3": 95}},
    ]

    ll = LinkedList()
    for s in students:
        ll.append(s)

    print("All students in linked list:\n")
    ll.print_all()

    print("\nLookup ADM002:")
    found = ll.find_by_adm("ADM002")
    if found:
        print(found)
    else:
        print("Not found")

    print("\nUpdate grades for ADM002 and show list again:")
    ll.update_grades("ADM002", {"Unit1": 80, "Unit2": 82, "Unit3": 75})
    ll.print_all()

    print("\nDelete ADM001 and show list again:")
    ll.delete_by_adm("ADM001")
    ll.print_all()

