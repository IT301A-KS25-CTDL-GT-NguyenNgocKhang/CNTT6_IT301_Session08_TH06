"""Nghiệp vụ lệnh chuyển tiền chờ xử lý tại Agribank."""
import sys
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class OrderLine:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.issued = 0

    def add_last(self, value):
        new_node = Node(value)
        if self.tail:
            self.tail.next = new_node
        else:
            self.head = new_node
        self.tail = new_node
        self.size += 1

    def remove_first(self):
        if self.head is None:
            raise IndexError("danh sách rỗng, không có phần tử để lấy")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return value


def money(value):
    return f"{value:,}".replace(",", ".") + "đ"


def submit(line, account_text, amount_text):
    if not (len(account_text.strip()) == 13 and account_text.strip().isdigit()):
        raise ValueError("Số tài khoản phải gồm 13 chữ số")
    try:
        amount = int(amount_text.strip())
        if not (10000 <= amount <= 500000000):
            raise ValueError
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên từ 10.000 đến 500.000.000")

    line.issued += 1
    order_id = f"LC{line.issued:04d}"
    order = (order_id, account_text.strip(), amount)
    line.add_last(order)
    return order


def make_line():
    line = OrderLine()
    for account, amount in [("1500201234567", "2500000"), ("3100205551234", "15000000"),
                            ("1500209876543", "750000"), ("5400201112223", "120000000")]:
        submit(line, account, amount)
    return line


def pending_total(line):
    total = 0
    curr = line.head
    while curr:
        total += curr.value[2]
        curr = curr.next
    return total


def process(line, k_text):
    try:
        k = int(k_text)
        if k <= 0:
            raise ValueError("Số lệnh phải là số nguyên dương")
    except (ValueError, TypeError):
        raise ValueError("Số lệnh phải là số nguyên dương")

    if line.size == 0:
        raise ValueError("Không có lệnh chờ xử lý")

    processed = []
    for _ in range(k):
        if line.size > 0:
            processed.append(line.remove_first())
    return processed


def bench_drain(sizes, number=1):
    results = []
    for n in sizes:
        # List test
        l_list = [f"LC{i}" for i in range(n)]
        t_list = timeit.timeit(lambda: l_list.pop(0) if l_list else None, number=n)

        # Node test
        l_node = OrderLine()
        for i in range(n): l_node.add_last(f"LC{i}")
        t_node = timeit.timeit(lambda: l_node.remove_first(), number=n)

        results.append((n, t_list * 1000, t_node * 1000))
    return results


def memory_per_item():
    expect_slot = (sys.getsizeof([0] * 1000) - sys.getsizeof([])) / 1000
    sample = Node(0)
    node_size = sys.getsizeof(sample) + sys.getsizeof(sample.__dict__)
    return (expect_slot, node_size)
