from abc import ABC, abstractmethod


class BaseChar(ABC):
    def __init__(self, base_hp):
        self.__base_hp = base_hp

    @property
    def base_hp(self):
        return self.__base_hp

    @abstractmethod
    def attack_enemy(self):
        pass

    def __add__(self, other):
        if isinstance(other, BaseChar):
            return self.base_hp + other.base_hp
        return NotImplemented


class MagicBuff:
    def attack_enemy(self):
        return 150.0


class Warrior(BaseChar):
    def __init__(self, base_hp, strength):
        super().__init__(base_hp)
        self.strength = strength

    def attack_enemy(self):
        return self.strength * 2.5


class SpellKnife(Warrior, MagicBuff):
    def __init__(self, base_hp, strength):
        super().__init__(base_hp, strength)

    def attack_enemy(self):
        physical_damage = super().attack_enemy()
        magical_damage = MagicBuff.attack_enemy(self)
        return physical_damage + magical_damage


def apply_battleground_effect(environment, character):
    environment.activate_buff(character)


class VolcanoRound:
    def activate_buff(self, character):
        print("\n--- Trái tim dung nhqm ban cho bạn 1 buff nhỏ! ---")

        if hasattr(character, "strength"):
            character.strength += 20

            print(
                f"-> {type(character).__name__} Bây giờ sẽ có sức mạnh chính xác là: {character.strength}"
            )






current_hero = None



while True:
    print("\n===== RPG GAME CORE MENU =====")
    print("1.Khởi tạo ma kiếm sĩ & xem cấu trúc MRO")
    print("2.Ra lệnh tấn công & Kích hoạt chiến trường")
    print("0.Thoát")


    choice = input("Mời người chơi nhập lựa chọn ")




    match choice:
        case "1":
            print("\n--- Tạo ma kiếm sĩ mới ---")

            hp = int(input("HP: "))
            strength = int(input("Sức mạnh: "))

            current_hero = SpellKnife(hp, strength)

            total_hp = current_hero + current_hero

            print("\n[INFO]")
            print(f"HP: {current_hero.base_hp}")
            print(f"Sức mạnh: {current_hero.strength}")
            print(f"HP cộng hưởng: {total_hp}")

            print("\nCấu trúc MRO:")
            print(SpellKnife.__mro__)






        case "2":
            if current_hero is None:
                print("\nError: Tạo ra nhân vật trước!")
            else:
                print("=== Phase đấu ===")

                damage = current_hero.attack_enemy()

                print(f"Ma kiếm sĩ gây ra sát thương: {damage:.2f}")

                battleground = VolcanoRound()

                apply_battleground_effect(
                    battleground,
                    current_hero
                )




        case "0":
            print("Thoát gmae, tam biệt người chơi")
            break

        case _:
            print("Lựa chọn sai, nhập lại!")