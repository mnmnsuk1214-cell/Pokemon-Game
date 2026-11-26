import random


class Pokemon:
    def __init__(self, name, hp, attack_power): # 포켓몬 정보 초기화
        self.name = name # 이름
        self.hp = hp # 체력
        self.attack_power = attack_power # 공격력
        self.element = "" # 속성을 정하기 전의 기본값

    def set_element(self, element):
        self.element = element

    def attack(self, target, skill): # skill은 강공격 or 일반공격
        damage = self.attack_power # 피해량

        if skill == 2: # 강공격
            if random.randint(0, 1) == 0: # 성공
                damage += 5
            else:
                print(f'{self.name}의 강공격이 빗나갔다!')
                return
        elif skill != 1:
            raise ValueError("알 수 없는 기술이다...")

        # 속성 상성에 따라 피해량 조정
        if self.element == "불":
            if target.element == "풀":
                damage = int(damage * 1.5)
            if target.element == "물":
                damage = int(damage * 0.5)

        if self.element == "물":
            if target.element == "불":
                damage = int(damage * 1.5)
            if target.element == "풀":
                damage = int(damage * 0.5)

        if self.element == "풀":
            if target.element == "물":
                damage = int(damage * 1.5)
            if target.element == "불":
                damage = int(damage * 0.5)

        if damage == 0 and self.attack_power > 0:
            damage = 1

        target.take_damage(damage)

        if skill == 1:
            print(f"{self.name}의 공격! {target.name}에게 {damage} 피해를 입혔다!")
        else:
            print(f"{self.name}의 강공격! {target.name}에게 {damage} 피해를 입혔다!")

    def take_damage(self, amount): # 함수를 호출한 객체가 피해를 받는 메서드
        self.hp -= amount

        if self.hp < 0:
            self.hp = 0

    def is_fainted(self):
        return self.hp == 0