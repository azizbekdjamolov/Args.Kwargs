#1.*args orqali istalgancha son qabul qilib, ularning yig‘indisini hisoblaydigan funksiya yozing.
def yigindi(*args):
    return sum(args)
sonlar=yigindi(1,3,5,3,4)
print(sonlar)
#2.*args orqali istalgancha son qabul qilib, eng kattasini qaytaradigan funksiya yozing.
def eng_kattasi(*args):
    return max(args)
sonlar=eng_kattasi(1,3,5,3,4)
print(sonlar)
#3.*args orqali bir nechta so‘zlarni qabul qilib, ularni bitta satrga birlashtiradigan funksiya yozing.
def bitta_qator(*args,sep=" "):
    return sep.join(args)
yozuv=bitta_qator("Azizbek","Jamolov")
print(yozuv)
#4.*args orqali kiritilgan sonlarning o‘rtacha qiymatini hisoblaydigan funksiya yozing.
def ortacha(*args)->int:
    return sum(args)//len(args)
sonlar=ortacha(1,3,5,3,4)
print(sonlar)
#5.**kwargs orqali xodim haqida ma’lumotlar (ism, yosh, lavozim) qabul qilib, ularni ekranga chiqaruvchi funksiya yozing.
def malumot(**kwargs):
    return kwargs
print(malumot(ism="Azizbek",yosh=13,lavozim="Chala becend"))
#6.**kwargs orqali talaba haqidagi ma’lumotlarni qabul qilib, ularni matn shaklida qaytaruvchi funksiya yozing.
def matn(**kwargs,):
    matn1=[]
    for kalit,qiymat in kwargs.items():
        matn1.append(f"{kalit}:{qiymat}")
    return " ".join(matn1)
print(matn(ism="Azizbek",yosh=13,lavozim="Chala becend"))
#7.*args va **kwargs ni birgalikda ishlatib, raqamlar ustida turli amallarni bajaruvchi funksiya yozing (masalan: yig‘indi, ko‘paytma).
natija={}
def birga(*args,**kwargs):
    if args:
        if kwargs.get("yigindi",False):
            natija["yigindi"]=sum(args)
        if kwargs.get("bolish",False):
            natija["bolish"]=sum(args)/len(args)
        return natija
print(birga(1,2,3,4,5,6,7,yigindi=True,bolish=True))
#8. **kwargs yordamida foydalanuvchi haqidagi istalgan ma’lumotni qabul qilib, lug‘at sifatida qaytaruvchi funksiya yozing.
def lugat(**kwargs):
    return kwargs
print(lugat(ism="Azizbek",familiya="Jamolov",yosh=13))
#9.*args orqali mahsulot narxlarini, **kwargs orqali chegirma foizini qabul qilib, umumiy to‘lov summasini hisoblovchi funksiya yozing.
def chegirma(*args,**kwargs):
    natija=sum(args)
    chegirma1=kwargs.get("chegirma1",0)
    if chegirma1:
        natija=natija*(100-chegirma1)/100
    return natija
print(chegirma(10,30,20,chegirma1=10))
#10. *args orqali ismlar, **kwargs orqali tildagi salom so‘zini qabul qilib, har bir ismga salom so‘zi bilan murojaat qiluvchi funksiya yozing.
def salom(*args,**kwargs):
    salom1=kwargs.get("salom")
    for ism in args:
        print(salom1,ism)
salom("Azizbek","Jamolov",salom="privet")