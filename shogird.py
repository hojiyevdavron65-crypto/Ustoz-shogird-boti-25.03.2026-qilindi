from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from config import ADMIN_ID

from keyboards import start_menu

router = Router()

class ShogirdState(StatesGroup):
    fullname = State()
    age=State()
    techno=State()
    call=State()
    region=State()
    price=State()
    job=State()
    murojaat=State()
    goal=State()

#Shogird kerak tugmasi uchun
@router.message(F.text=="Shogird kerak")
async def shogird(message: Message,state: FSMContext):
    await message.answer(f"""
Shogird topish uchun ariza berish

Hozir sizga birnecha savollar beriladi. 
Har biriga javob bering. 
Oxirida agar hammasi to`g`ri bo`lsa, HA tugmasini bosing va arizangiz Adminga yuboriladi.
""")
    await message.answer("Ism, familiyangizni kiriting?")
    await state.set_state(ShogirdState.fullname)

#Ismi
@router.message(ShogirdState.fullname)
async def fullname_state(message: Message,state: FSMContext):
    await state.update_data(fullname=message.text)
    await message.answer(f"""
🕑 Yosh: 

Yoshingizni kiriting?
Masalan, 19""")
    await state.set_state(ShogirdState.age)

#Yoshi
@router.message(ShogirdState.age)
async def age_state(message: Message,state: FSMContext):
    await state.update_data(age=message.text)
    await message.answer(f"""
📚 Texnologiya:

Talab qilinadigan texnologiyalarni kiriting?
Texnologiya nomlarini vergul bilan ajrating. Masalan, 

Java, C++, C#""")
    await state.set_state(ShogirdState.techno)

#Texnologiya
@router.message(ShogirdState.techno)
async def techno_state(message: Message,state: FSMContext):
    await state.update_data(techno=message.text)
    await message.answer(f"""
📞 Aloqa: 

Bog`lanish uchun raqamingizni kiriting?
Masalan, +998 90 123 45 67""")
    await state.set_state(ShogirdState.call)

#Call
@router.message(ShogirdState.call)
async def call_state(message: Message,state: FSMContext):
    await state.update_data(call=message.text)
    await message.answer(f"""
🌐 Hudud: 

Qaysi hududdansiz?
Viloyat nomi, Toshkent shahar yoki Respublikani kiriting.""")
    await state.set_state(ShogirdState.region)

#Region
@router.message(ShogirdState.region)
async def region_state(message: Message,state: FSMContext):
    await state.update_data(region=message.text)
    await message.answer(f"""
💰 Narxi:

Tolov qilasizmi yoki Tekinmi?
Kerak bo`lsa, Summani kiriting?""")
    await state.set_state(ShogirdState.price)

#Price
@router.message(ShogirdState.price)
async def price_state(message: Message,state: FSMContext):
    await state.update_data(price=message.text)
    await message.answer(f"""
👨🏻‍💻 Kasbi: 

Ishlaysizmi yoki o`qiysizmi?
Masalan, Talaba""")
    await state.set_state(ShogirdState.job)

#Job
@router.message(ShogirdState.job)
async def job_state(message: Message,state: FSMContext):
    await state.update_data(job=message.text)
    await message.answer(f"""
🕰 Murojaat qilish vaqti: 

Qaysi vaqtda murojaat qilish mumkin?
Masalan, 9:00 - 18:00""")
    await state.set_state(ShogirdState.murojaat)

#Murojaat
@router.message(ShogirdState.murojaat)
async def murojaat_state(message: Message,state: FSMContext):
    await state.update_data(murojaat=message.text)
    await message.answer(f"""
🔎 Maqsad: 

Maqsadingizni qisqacha yozib bering.""")
    await state.set_state(ShogirdState.goal)

#Maqsad
@router.message(ShogirdState.goal)
async def goal_state(message: Message,state: FSMContext):
    await state.update_data(goal=message.text)


    data=await state.get_data()
    fullname=data["fullname"]
    age=data["age"]
    techno=data["techno"]
    call=data["call"]
    region=data["region"]
    price=data["price"]
    job=data["job"]
    murojaat=data["murojaat"]
    goal=data["goal"]
    result=f""""
Shogird kerak:

🎓 Ustoz: {fullname}
🌐 Yosh: {age}
📚 Texnologiya: {techno} 
🇺🇿 Telegram: @{message.from_user.username} 
📞 Aloqa: {call}
🌐 Hudud: {region}
💰 Narxi: {price} 
👨🏻‍💻 Kasbi: {job} 
🕰 Murojaat qilish vaqti: {murojaat}
🔎 Maqsad: {goal} 

#shogird
"""
    await message.answer(result)
    await message.bot.send_message(ADMIN_ID, result)
    await state.clear()



    
