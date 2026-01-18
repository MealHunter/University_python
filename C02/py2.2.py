#连续赋值
a,b,c=4,5,6
print(a)
print(b)
print(c)

#字符串
bb='china'
aa="china"
print(aa)
print(bb)

#字符串的继续符和换行符
hello1="这是第1行\n\
这是第2行\n\
这是第3行\
结束。"
print(hello1)

#三重引号
hello2="""希望你学的开心
python并不难。
一个小小的提示：
开心就好。"""
print(hello2)

#字符串的连接
word='hello'+'A'
print(word)
print('<'+word*5+'>')

#字符串大小写互换
e_str1='china'
e_str2=e_str1.upper()
print(e_str2)

hh1=e_str1.upper()
print(hh1)

hh2=hh1.lower()
print(hh2)

#索引字符串
word='Help'
print(word[3])
print(word[0:2])
print(word[2:4])

#在存在的字符串中合并新的字符串
word1='h'+word[1:]
print(word1)