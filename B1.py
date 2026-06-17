"""
PHÂN TÍCH GIẢI PHÁP

1. Phân tích lỗi Kế thừa (Inheritance)

- Lớp Warrior kế thừa từ Character nhưng trong hàm
  __init__() lại không gọi constructor của lớp cha.

- Constructor hiện tại:

    def __init__(self, name, hp,
                 attack_power, bonus_armor):
        self.bonus_armor = bonus_armor

- Khi tạo đối tượng Warrior, chỉ có thuộc tính
  bonus_armor được khởi tạo.

- Các thuộc tính của Character:

    self.name
    self.hp
    self.attack_power

  không tồn tại trong đối tượng Warrior.

- Vì vậy khi chương trình thực hiện:

    print(w1.name)

  Python không tìm thấy thuộc tính name và phát sinh:

    AttributeError:
    'Warrior' object has no attribute 'name'

- Cách sửa đúng:

    super().__init__(
        name,
        hp,
        attack_power
    )

- Nếu không dùng super() vẫn có thể gọi trực tiếp:

    Character.__init__(
        self,
        name,
        hp,
        attack_power
    )

  Tuy nhiên cách này không được khuyến khích vì
  không hỗ trợ tốt Multiple Inheritance.

2. Phân tích lỗi Operator Overloading

- Sau khi sửa lỗi kế thừa, chương trình sẽ chạy
  đến dòng:

    if w1 > w2:

- Python không biết phải so sánh hai đối tượng
  Warrior theo tiêu chí nào:

    + hp
    + attack_power
    + bonus_armor
    + tổng sức mạnh

- Do đó Python phát sinh:

    TypeError:
    '>' not supported between instances of
    'Warrior' and 'Warrior'

- Để sử dụng toán tử > cho đối tượng tự định nghĩa,
  cần nạp chồng toán tử bằng Dunder Method:

    __gt__(self, other)

- Hàm nhận 2 tham số:

    self  -> đối tượng bên trái
    other -> đối tượng bên phải

- Khi viết:

    w1 > w2

  Python sẽ tự động gọi:

    w1.__gt__(w2)

3. Giải pháp triển khai

- Sử dụng super().__init__() để kế thừa đầy đủ:

    name
    hp
    attack_power

- Xây dựng hàm:

    get_total_power()

  để tính:

    attack_power + bonus_armor

- Nạp chồng toán tử:

    __gt__()

  để so sánh tổng sức mạnh chiến đấu giữa
  hai Warrior.

- Nhờ đó có thể sử dụng trực tiếp:

    w1 > w2

  thay vì phải gọi thủ công các hàm so sánh.
"""

class Character:
    def __init__(
        self,
        name,
        hp,
        attack_power
    ):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power


class Warrior(Character):
    def __init__(
        self,
        name,
        hp,
        attack_power,
        bonus_armor
    ):
        super().__init__(
            name,
            hp,
            attack_power
        )

        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return (
            self.attack_power
            + self.bonus_armor
        )

    def __gt__(self, other):
        return (
            self.get_total_power()
            > other.get_total_power()
        )


w1 = Warrior(
    "Arthur",
    1000,
    150,
    50
)

w2 = Warrior(
    "Lancelot",
    900,
    180,
    10
)

print(
    f"Chiến binh {w1.name} xuất trận!"
)

if w1 > w2:
    print(
        f"{w1.name} mạnh hơn {w2.name}!"
    )
else:
    print(
        f"{w2.name} mạnh hơn hoặc hòa!"
    )