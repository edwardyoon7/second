
import random

payment=int(input('얼마만큼 드릴까요? 1000, 2000, 단위로 입력하세요! ): '))

i=1
n=payment/1000
array = []

print ('========================================')
print ('| 행운의 로또 복권 번호를 알려드립니다! |')
print ('========================================')

while(i<=n):

        rand_list = random.sample(range(1, 45), 6)
        array = sorted(rand_list)
        # print(i,'♣ 행운의 번호 : ', rand_list)
        print(i, '♣ 행운의 번호 : ', array)
        i+=1
