from datetime import date, timedelta


# ─────────────────────────── Guest ───────────────────────────

class Guest:
    def __init__(self, name: str, check_in: date, check_out: date, budget: float):
        self.name = name
        self.check_in = check_in
        self.check_out = check_out
        self.budget = budget

    def stay_days(self) -> int:
        return (self.check_out - self.check_in).days

    def __str__(self):
        return (f"Guest({self.name}, {self.check_in}–{self.check_out}, "
                f"budget={self.budget:.2f})")


# ─────────────────────────── Room ────────────────────────────

class Room:
    def __init__(self, number: int, price_per_day: float):
        self.number = number
        self.price_per_day = price_per_day
        self.bookings: list[tuple[Guest, date, date]] = []  # (guest, check_in, check_out)

    def is_available(self, check_in: date, check_out: date) -> bool:
        for _, booked_in, booked_out in self.bookings:
            if not (check_out <= booked_in or check_in >= booked_out):
                return False
        return True

    def book(self, guest: Guest, check_in: date, check_out: date) -> bool:
        if self.is_available(check_in, check_out):
            self.bookings.append((guest, check_in, check_out))
            return True
        return False

    def cost(self, check_in: date, check_out: date) -> float:
        return (check_out - check_in).days * self.price_per_day

    def revenue_in_period(self, period_start: date, period_end: date) -> float:
        total = 0.0
        for _, booked_in, booked_out in self.bookings:
            overlap_start = max(booked_in, period_start)
            overlap_end = min(booked_out, period_end)
            if overlap_start < overlap_end:
                total += (overlap_end - overlap_start).days * self.price_per_day
        return total

    def __str__(self):
        return f"Room({self.number}, {self.price_per_day:.2f}/day)"


# ─────────────────────────── Hotel ───────────────────────────

class Hotel:
    def __init__(self, name: str):
        self.name = name
        self.rooms: list[Room] = []

    def add_room(self, room: Room):
        self.rooms.append(room)

    # a) Кількість вільних кімнат на момент
    def free_rooms_at(self, moment: date) -> int:
        next_day = moment + timedelta(days=1)
        return sum(1 for r in self.rooms if r.is_available(moment, next_day))

    # b) Пошук вільної кімнати у період
    def find_free_room(self, check_in: date, check_out: date) -> Room | None:
        for r in self.rooms:
            if r.is_available(check_in, check_out):
                return r
        return None

    # c) Поселити жильця
    def check_in_guest(self, guest: Guest) -> bool:
        room = self.find_free_room(guest.check_in, guest.check_out)
        if room is None:
            print(f"  [!] Немає вільних кімнат для {guest.name}")
            return False
        cost = room.cost(guest.check_in, guest.check_out)
        if cost > guest.budget:
            print(f"  [!] {guest.name}: бюджет {guest.budget:.2f} < вартість {cost:.2f}")
            return False
        room.book(guest, guest.check_in, guest.check_out)
        print(f"  ✓ {guest.name} поселено у кімнату {room.number} "
              f"({guest.check_in}–{guest.check_out}), вартість={cost:.2f}")
        return True

    # d) Вартість проживання гостя
    def guest_cost(self, guest: Guest) -> float:
        for room in self.rooms:
            for g, ci, co in room.bookings:
                if g is guest:
                    return room.cost(ci, co)
        return 0.0

    # e) Прибуток готелю за період
    def revenue(self, period_start: date, period_end: date) -> float:
        return sum(r.revenue_in_period(period_start, period_end) for r in self.rooms)

    # f) Пошук гостя у готелі в заданий період
    def find_guest(self, name: str, period_start: date, period_end: date) -> list:
        results = []
        for room in self.rooms:
            for g, ci, co in room.bookings:
                if g.name == name:
                    if not (co <= period_start or ci >= period_end):
                        results.append((room, g, ci, co))
        return results


# ─────────────────────────── Main ────────────────────────────

def main():
    hotel = Hotel("PyHotel")

    # Додаємо кімнати
    for num, price in [(101, 50.0), (102, 75.0), (103, 100.0),
                       (201, 60.0), (202, 80.0)]:
        hotel.add_room(Room(num, price))

    # Гості
    guests = [
        Guest("Sasha",   date(2024, 3, 1),  date(2024, 3,  5),  300.0),
        Guest("Kevin",     date(2024, 3, 3),  date(2024, 3,  8),  500.0),
        Guest("Sofia", date(2024, 3, 1),  date(2024, 3, 10),  900.0),
        Guest("Diana",   date(2024, 3, 5),  date(2024, 3,  7),  200.0),
        Guest("Maria",     date(2024, 3, 1),  date(2024, 3,  3),  150.0),
        Guest("Steve",   date(2024, 3, 10), date(2024, 3, 15),  400.0),
    ]

    print("=" * 55)
    print("  Поселення гостей")
    print("=" * 55)
    for g in guests:
        hotel.check_in_guest(g)

    print("\n" + "=" * 55)
    # a) Вільні кімнати на дату
    check_date = date(2024, 3, 4)
    print(f"  a) Вільних кімнат на {check_date}: "
          f"{hotel.free_rooms_at(check_date)}")

    # b) Вільна кімната у період
    ci, co = date(2024, 3, 6), date(2024, 3, 9)
    free = hotel.find_free_room(ci, co)
    print(f"  b) Вільна кімната {ci}–{co}: "
          f"{free.number if free else 'немає'}")

    # d) Вартість проживання кожного гостя
    print("\n  d) Вартість проживання:")
    for g in guests:
        cost = hotel.guest_cost(g)
        if cost > 0:
            print(f"     {g.name}: {cost:.2f}")

    # e) Прибуток за березень
    p_start, p_end = date(2024, 3, 1), date(2024, 3, 31)
    print(f"\n  e) Прибуток готелю за березень 2024: "
          f"{hotel.revenue(p_start, p_end):.2f}")

    # f) Пошук гостя
    search_name = "Sasha"
    found = hotel.find_guest(search_name, p_start, p_end)
    print(f"\n  f) Пошук '{search_name}' у березні:")
    if found:
        for room, g, ci, co in found:
            print(f"     Кімната {room.number}, {ci}–{co}")
    else:
        print("     Не знайдено")


if __name__ == "__main__":
    main()