"""One possible answer to each exercise. Try before you open it."""


def copies_in_the_box():
    """Notebook 2."""
    box = [
        {"title": "Open sea", "copies": 2},
        {"title": "River tales", "copies": 1},
        {"title": "Atlas of birds", "copies": 5},
    ]
    box.pop(0)
    box.append({"title": "Market recipes", "copies": 3})
    total = 0
    for donation in box:
        total = total + donation["copies"]
    return total


def attendance_rate(came, rehearsals):
    """Notebook 3, step 1."""
    if rehearsals == 0:
        return 0
    return 100 * came / rehearsals


def group(percentage):
    """Notebook 3, step 2."""
    if percentage >= 80:
        return "steady"
    if percentage >= 50:
        return "watch"
    return "talk"


def count_groups(attendance):
    """Notebook 3, step 3."""
    count = {"steady": 0, "watch": 0, "talk": 0}
    for data in attendance.values():
        name = group(attendance_rate(data["came"], data["rehearsals"]))
        count[name] = count[name] + 1
    return count


class Workshop:
    """Notebook 4."""

    def __init__(self):
        self.items = []

    def receive(self, item, days):
        if days < 0:
            raise ValueError("the deadline cannot be negative")
        self.items.append((days, item))

    def next_item(self):
        if not self.items:
            return None
        chosen = self.items[0]
        for candidate in self.items:
            if candidate[0] < chosen[0]:  # in a tie, the first to arrive stays
                chosen = candidate
        self.items.remove(chosen)
        return chosen[1]

    def waiting(self):
        return len(self.items)
