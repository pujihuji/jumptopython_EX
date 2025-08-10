a="life is smart"
print(a)
head="hello"
tail=' smart'
print(head + tail)
print(head*3)
print(a[::-11])

a="나는 사과를 %10s개 먹었다" %head
print(a)
name="ghdrlf"
age=30
a=f"나는 {name}이고, 나이는 {age**2}살입니다."
print(a)
print(a.find("x"))
a=".".join(["a", "b", "c"])
print(a)
a="life is life"
print(a.replace("life", "smart"))
a="a:b:c:d"
print(a.split(":"))
a=[1,2,[3,4]]
print(a[2][:])

#터미널 지우기 = cls
#백슬래쉬뒤에 특수문자(따옴표등 보존역할)
#!! 줄바꾸기= \n (\\는 \그대로 표시)
# %(띄어쓰기수.소수점표현자리수)s,d + %변수값 %%는 %그대로표시 == {인덱스값} .format(변수값)
# f 포맷팅 = f"문자열{변수값}문자열"
# 문자열 메서드 = find, replace, split, join


