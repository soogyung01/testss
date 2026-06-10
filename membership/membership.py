import membership_config 
import datetime
import os
import json

class CoinLaundry:

    def __init__(self):
        self.balance = {}
        self.plan = None
        self.membership = {}
        self.init_membership_database()
        self.init_balance_database()

    def money_charging(self):

        flag = True
        while flag:

            print("===== 카드충전 =====")
            money = int(input("충전할 금액 입력: "))
            
            if money < 500:
                print("500원 미만 금액은 충전할 수 없습니다.")
                break
                
            elif flag == False:
                print("잘못 입력")

            
            self.balance = {
                "balance": money
            }
            self.save_balance(self.balance)

            print(f"{meony}원이 충전되었습니다.")
            print(f"현재 잔액 : {self.balance["balance"]}원")
            flag = False

    def subscription_charging(self):

        print("===== 정액제 선택 =====")

        print("1. BASIC (30,000원 / 10회)")
        print("2. PREMIUM (50,000원 / 20회)")
        print("3. VIP (80,000원 / 30일 무제한)")

        flag = True
        while flag:
            subscription_choice = int(input("선택 : "))
        
            if subscription_choice == membership_config.BASIC:

                self.plan = {
                    "name": "BASIC",
                    "price": 30000,
                    "count": 10,
                    "start_date": str(datetime.date.today())
                }

                self.save_membership(self.plan)

            elif subscription_choice == membership_config.PREMIUM:

                self.plan = {
                    "name": "PREMIUM",
                    "price": 50000,
                    "count": 20,
                    "start_date": str(datetime.date.today())
                }

                self.save_membership(self.plan)

            elif subscription_choice == membership_config.VIP:

                self.plan = {
                    "name": "VIP",
                    "price": 80000,
                    "days": 30,
                    "start_date": str(datetime.date.today())
                }

                self.save_membership(self.plan)

            else:
                print("잘못 입력")
                return
                
            print("\n===== 구매 완료 =====")

            for key, value in self.plan.items():

                print(key, ":", value)

            flag = False

    def subscription_count(self):
        print("===== 정액제 사용 =====")
        if self.plan is None:
            print("구매한 정액제가 없습니다.")
            return

        elif "count" not in self.plan:
            
            expire_date = datetime.date.fromisoformat(self.plan["start_date"]) + datetime.timedelta(days=30)
            if expire_date < datetime.date.today():
                print('사용기간이 끝났습니다.')
                self.plan = None
                return
            else:
                print("무제한 요금제입니다.")
                return #사용가능한자리 확인            

        elif self.plan["count"] <= 0:
            print("남은 횟수가 없습니다.")
            return

        self.plan["count"] -= 1
        self.save_membership(self.plan)

        print("1회 사용 완료")
        print("남은 횟수 :", self.plan["count"])
        #사용가능한자리 확인

    def charging_count(self):
        print("===== 일반 사용 =====")
        use = int(input("1.세탁기 사용  2.건조기 사용")) # 4,000원

        if use == membership_config.WASHER:
            print('세탁기 이용금액: 4,000원 입니다.')
            self.payment_choice()
            
        elif use == membership_config.DRYER:
            print('건조기 이용금액: 4,000원 입니다.')
            self.payment_choice()

    def payment_choice(self):
        print("===== 일반 결제 =====")
        payment = int(input('결제 금액을 입력하세요: '))
        if payment < membership_config.GENERAL_AMOUNT:
            print('잔액이 부족합니다. ')
        else:
            print('결제 완료')

    def prepaid_count(self):
        print("===== 회원 사용 =====")
        member_use = int(input("1.세탁기 사용  2.건조기 사용")) # 3,500원

        if member_use == membership_config.WASHER:
            print('세탁기 이용금액: 3,500원 입니다.')
            self.member_payment_choice()
            
        elif member_use == membership_config.DRYER:
            print('건조기 이용금액: 3,500원 입니다.')
            self.member_payment_choice()

    def member_payment_choice(self):
        print("===== 회원 결제 =====")
        if self.balance < membership_config.MEMBERSHIP_AMOUNT:
            print('잔액이 부족합니다. ')
            
        else:
            self.balance -= membership_config.MEMBERSHIP_AMOUNT
            self.save_balance(self.balance)
            print(f"현재 잔액 : {self.balance}원")
            print('결제 완료')

    def menu(self):
        flag = True
        while flag:
            print("===== 코인세탁방 요금제 =====")
            print("1.회원카드 충전\n2.정액제 구매\n3.회원 카드 사용\n4.정액제 사용\n5.일반 카드 사용\n0.종료") # 화남이슈로 충전식카드로 결제하는 모듈 없음...ㅎㅎ
        
            select = int(input("선택하세요 : "))

            if select == membership_config.PREPAID:

                self.money_charging()

            elif select == membership_config.SUBSCRIPTION:

                self.subscription_charging()

            elif select == membership_config.MEMBER_COUNT:
                self.prepaid_count()

            elif select == membership_config.SUBSCRIPTION_COUNT:

                self.subscription_count()

            elif select == membership_config.PAYMENT_COUNT:

                self.charging_count()

            elif select == membership_config.SYSTEM_OUT:

                flag = False

            else:
                print("잘못 입력")

    def init_membership_database(self):
        #현재 파일 위치
        BASE_PATH = os.path.dirname(os.path.abspath(__file__))
        print(f'BASE_PATH: {BASE_PATH}')
        #프로젝트 위치 경로
        ROOT_DIR = os.path.dirname(BASE_PATH)
        print(F'ROOT_DIR: {ROOT_DIR}')
        
        #파일 존재 여부
        self.dbFile = os.path.join(ROOT_DIR, 'db', 'membership.json')
        print(f'self.dbFile: {self.dbFile}')

        if not os.path.exists(self.dbFile):
            self.save_membership(self.membership)
        else:
            self.membership = self.load_membership()

    #json 파일 저장
    def save_membership(self, membership):
        with open(self.dbFile, 'w', encoding='utf-8') as f:
            json.dump(membership, f, ensure_ascii=False, indent=4)

    def load_membership(self):
        with open(self.dbFile, 'r', encoding='utf-8') as f:
            return json.load(f)
        
    def init_balance_database(self):
        #현재 파일 위치
        BASE_PATH = os.path.dirname(os.path.abspath(__file__))
        print(f'BASE_PATH: {BASE_PATH}')
        #프로젝트 위치 경로
        ROOT_DIR = os.path.dirname(BASE_PATH)
        print(F'ROOT_DIR: {ROOT_DIR}')
        
        #파일 존재 여부
        self.dbFile = os.path.join(ROOT_DIR, 'db', 'balance.json')
        print(f'self.dbFile: {self.dbFile}')

        if not os.path.exists(self.dbFile):
            self.save_balance(self.balance)
        else:
            self.balance = self.load_balance()

    #json 파일 저장
    def save_balance(self, balance):
        with open(self.dbFile, 'w', encoding='utf-8') as f:
            json.dump(balance, f, ensure_ascii=False, indent=4)

    def load_balance(self):
        with open(self.dbFile, 'r', encoding='utf-8') as f:
            return json.load(f)
        



def main():

    laundry = CoinLaundry()

    laundry.menu()

        


if __name__ == "__main__":
    main()