import asyncio
from aiogram import F
from aiogram import Bot, Dispatcher
from aiogram.filters import Command, state
from keyboards import start_menu
from aiogram.types import Message
import requests
from aiogram.fsm.state import State,StatesGroup
from aiogram.fsm.context import FSMContext
from xodim import router as xodim_router
from ustoz import router as ustoz_router
from shogird import router as shogird_router
from config import TOKEN,ADMIN_ID




dp = Dispatcher()
dp.include_router(xodim_router)
dp.include_router(ustoz_router)
dp.include_router(shogird_router)

#sherik kerak state
class SherikState(StatesGroup):
    full_name=State()
    techno=State()
    contact=State()
    region=State()
    price=State()
    job=State()
    murojat=State()
    maqsad=State()
#Ish joyi kerak
class Ish_joyi(StatesGroup):
    full_name=State()
    age=State()
    TECHNO=State()
    call=State()
    REGION=State()
    price=State()
    JOB=State()
    MUROJAT=State()
    goal=State()
#xodim kerak








#start tugmai uchun
@dp.message(Command('start'))
async def start_handler(message:Message):
    txt=f"""
Assalom alaykum {message.from_user.full_name}
UstozShogird kanalining rasmiy botiga xush kelibsiz!

/help yordam buyrugi orqali nimalarga qodir ekanligimni bilib oling!
    """
    await message.answer(txt,reply_markup=start_menu)
    admin_text=f"Yangi foydalanuvchi keldi\n\n"
    admin_text+=f"Username: @{message.from_user.username}\n"
    await message.bot.send_message(ADMIN_ID,admin_text)



#sherik kerak tugmasi uchun
@dp.message(F.text=="Sherik kerak")
async def sherik_handler(message:Message,state:FSMContext):
    txt=f"""
Sherik topish uchun ariza berish

Hozir sizga birnecha savollar beriladi. 
Har biriga javob bering. 
Oxirida agar hammasi to`g`ri bo`lsa, HA tugmasini bosing va arizangiz Adminga yuboriladi.
"""
    await message.answer(txt, reply_markup=start_menu)
    await message.answer("Ism, familiyangizni kiriting?")
    await state.set_state(SherikState.full_name)




#ism familya kiritish holatida
@dp.message(SherikState.full_name)
async def full_state(message:Message,state:FSMContext):
    await state.update_data(full_name=message.text)
    await message.answer(f"""
📚 Texnologiya:

Talab qilinadigan texnologiyalarni kiriting?
Texnologiya nomlarini vergul bilan ajrating. Masalan, 

Java, C++, C#
""")
    await state.set_state(SherikState.techno)




#texnologiya kirish qismida
@dp.message(SherikState.techno)
async def techno_state(message:Message,state:FSMContext):
    await state.update_data(techno=message.text)
    await message.answer(f"""
📞 Aloqa: 

Bog`lanish uchun raqamingizni kiriting?
Masalan, +998 90 123 45 67
""")
    await state.set_state(SherikState.contact)



#Telefon raqam ulashashish
@dp.message(SherikState.contact)
async def contact_state(message:Message,state:FSMContext):
    await state.update_data(contact=message.text)
    await message.answer(f"""
🌐 Hudud: 

Qaysi hududdansiz?
Viloyat nomi, Toshkent shahar yoki Respublikani kiriting.
""")
    await state.set_state(SherikState.region)




#Hududini kiritish uchun
@dp.message(SherikState.region)
async def region_state(message:Message,state:FSMContext):
    await state.update_data(region=message.text)
    await message.answer(f"""
💰 Narxi:

Tolov qilasizmi yoki Tekinmi?
Kerak bo`lsa, Summani kiriting?
""")
    await state.set_state(SherikState.price)




#Summanani kiritish uchun
@dp.message(SherikState.price)
async def price_state(message:Message,state:FSMContext):
    await state.update_data(price=message.text)
    await message.answer(f"""
👨🏻‍💻 Kasbi: 

Ishlaysizmi yoki o`qiysizmi?
Masalan, Talaba
""")
    await state.set_state(SherikState.job)

#kasbini kiritish uchun
@dp.message(SherikState.job)
async def job_state(message:Message,state:FSMContext):
    await state.update_data(job=message.text)
    await message.answer(f"""
🕰 Murojaat qilish vaqti: 

Qaysi vaqtda murojaat qilish mumkin?
Masalan, 9:00 - 18:00
""")
    await state.set_state(SherikState.murojat)

#murojaat qiladi
@dp.message(SherikState.murojat)
async def murojat_state(message:Message,state:FSMContext):
    await state.update_data(murojat=message.text)
    await message.answer(f"""
🔎 Maqsad: 

Maqsadingizni qisqacha yozib bering.
""")
    await state.set_state(SherikState.maqsad)

#Maqsadini yozadi
@dp.message(SherikState.maqsad)
async def maqsad_state(message:Message,state:FSMContext):
    await state.update_data(maqsad=message.text)
    await state.set_state(SherikState.maqsad)

    data=await state.get_data()
    full_name=data["full_name"]
    techno=data["techno"]
    contact=data["contact"]
    region=data["region"]
    price=data["price"]
    job=data["job"]
    murojat=data["murojat"]
    maqsad=data["maqsad"]
    result="Sherik kerak:\n\n"
    result+=f"🏅 Sherik:{full_name}\n"
    result+=f"📚 Texnologiya:{techno}\n"
    result+=f"📞 Aloqa:{contact}\n"
    result+=f"🌐 Hudud{region}\n"
    result+=f"💰 Narxi:{price}\n"
    result+=f"👨🏻‍💻 Kasbi:{job}\n"
    result+=f"🕰 Murojaat qilish vaqti:{murojat}\n"
    result+=f"🔎 Maqsad:{maqsad}\n\n"
    result+=f"#sherik"
    await message.answer(result)
    await message.bot.send_message(ADMIN_ID,result)
    await state.clear()





#Ish joyi tugmasini bosish uchun
@dp.message(F.text=="Ish joyi kerak")
async def Ish_joyi_handler(message:Message,state:FSMContext):
    txt=f"""
Ish joyi topish uchun ariza berish

Hozir sizga birnecha savollar beriladi. 
Har biriga javob bering. 
Oxirida agar hammasi to`g`ri bo`lsa, HA tugmasini bosing va arizangiz Adminga yuboriladi.
"""
    await message.answer(txt, reply_markup=start_menu)
    await message.answer("Ism, familiyangizni kiriting?")
    await state.set_state(Ish_joyi.full_name)


#ism kiritish uchun
@dp.message(Ish_joyi.full_name)
async def fullname_state(message:Message,state:FSMContext):
    await state.update_data(full_name=message.text)
    await message.answer(f"""
🕑 Yosh: 

Yoshingizni kiriting?
Masalan, 19
""")
    await state.set_state(Ish_joyi.age)


#yoshini kiritadi
@dp.message(Ish_joyi.age)
async def age_state(message:Message,state:FSMContext):
    await state.update_data(age=message.text)
    await message.answer(f"""
📚 Texnologiya:

Talab qilinadigan texnologiyalarni kiriting?
Texnologiya nomlarini vergul bilan ajrating. Masalan, 

Java, C++, C#
""")
    await state.set_state(Ish_joyi.TECHNO)

#Qaysi ish bilan shugullanishi

@dp.message(Ish_joyi.TECHNO)
async def techno_state(message:Message,state:FSMContext):
    await state.update_data(TECHNO=message.text)
    await message.answer(f"""
📞 Aloqa: 

Bog`lanish uchun raqamingizni kiriting?
Masalan, +998 90 123 45 67
""")
    await state.set_state(Ish_joyi.call)
#Boglanish
@dp.message(Ish_joyi.call)
async def call_state(message:Message,state:FSMContext):
    await state.update_data(call=message.text)
    await message.answer(f"""
🌐 Hudud: 

Qaysi hududdansiz?
Viloyat nomi, Toshkent shahar yoki Respublikani kiriting.
""")
    await state.set_state(Ish_joyi.REGION)

#hududini kiritadi
@dp.message(Ish_joyi.REGION)
async def region_state(message:Message,state:FSMContext):
    await state.update_data(REGION=message.text)
    await message.answer(f"""
💰 Narxi:

Tolov qilasizmi yoki Tekinmi?
Kerak bo`lsa, Summani kiriting?
""")
    await state.set_state(Ish_joyi.price)

#Summani kiritadi
@dp.message(Ish_joyi.price)
async def summa_state(message:Message,state:FSMContext):
    await state.update_data(price=message.text)
    await message.answer(f"""
👨🏻‍💻 Kasbi: 

Ishlaysizmi yoki o`qiysizmi?
Masalan, Talaba
""")
    await state.set_state(Ish_joyi.JOB)

#Kasbini kiritadi
@dp.message(Ish_joyi.JOB)
async def job_state(message:Message,state:FSMContext):
    await state.update_data(JOB=message.text)
    await message.answer(f"""
🕰 Murojaat qilish vaqti: 

Qaysi vaqtda murojaat qilish mumkin?
Masalan, 9:00 - 18:00
""")
    await state.set_state(Ish_joyi.MUROJAT)

#Qachon murojat qilish uchun
@dp.message(Ish_joyi.MUROJAT)
async def murojaat_state(message:Message,state:FSMContext):
    await state.update_data(MUROJAT=message.text)
    await message.answer(f"""
🔎 Maqsad: 

Maqsadingizni qisqacha yozib bering.
""")
    await state.set_state(Ish_joyi.goal)

#Maqsadini yozadi
@dp.message(Ish_joyi.goal)
async def maqsad_state(message:Message,state:FSMContext):
    await state.update_data(goal=message.text)



    data=await state.get_data()
    full_name=data["full_name"]
    age=data["age"]
    TECHNO=data["TECHNO"]
    call=data["call"]
    REGION=data["REGION"]
    price=data["price"]
    JOB=data["JOB"]
    MUROJAT=data["MUROJAT"]
    goal=data["goal"]
    result="Ish joyi kerak:\n\n"
    result+=f"👨‍💼 Xodim:{full_name}\n"
    result+=f"🕑 Yosh: {age}\n"
    result+=f"📚 Texnologiya:{TECHNO}\n"
    result+=f"🇺🇿 Telegram:@{message.from_user.username}\n"
    result+=f"📞 Aloqa:{call}\n"
    result+=f"🌐 Hudud:{REGION}\n"
    result+=f"💰 Narxi: {price}\n"
    result+=f"👨🏻‍💻 Kasbi: {JOB}\n"
    result+=f"🕰 Murojaat qilish vaqti:{MUROJAT}\n"
    result+=f"🔎 Maqsad:{goal}\n\n"
    result+="#xodim"
    await message.answer(result)
    await message.bot.send_message(ADMIN_ID, result)
    await state.clear()






    









# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)



if __name__ == "__main__":
    asyncio.run(main())
