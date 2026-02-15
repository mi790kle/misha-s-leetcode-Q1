import random
random.seed(42)
nums: list = []
for i in range(50):
    nums.append(random.randint(-100, 100 ))
target = random.randint(-100, 100 )
_answer = []
print(target)
print(nums)
for num in nums:
    if len(_answer) == 0:
        for num2 in nums:
            if num + num2 == target and nums.index(num) != nums.index(num2):
                _answer.append(nums.index(num))
                _answer.append(nums.index(num2))
                break
    else:
        break
print(_answer)