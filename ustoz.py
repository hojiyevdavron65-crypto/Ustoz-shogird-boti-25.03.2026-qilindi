from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from config import ADMIN_ID

from keyboards import start_menu

router = Router()

class UstozState(StatesGroup):
    name=State()
    age=State()
    techno=State()
    phone=State()
    address=State()
    price=State()
    job=State()
    murojaat=State()
    goal=State()


#Ustoz kerak tugmasi uchun
@router.message(F.text=="Ustoz kerak")
async def ustoz_handler(message: Message,state: FSMContext):
    txt=f"""
Ustoz topish uchun ariza berish

Hozir sizga birnecha savollar beriladi. 
Har biriga javob bering. 
Oxirida agar hammasi to`g`ri bo`lsa, HA tugmasini bosing va arizangiz Adminga yuboriladi."""
    await message.answer(txt,reply_markup=start_menu)
    await message.answer("Ism, familiyangizni kiriting?")
    await state.set_state(UstozState.name)

#Ism
@router.message(UstozState.name)
async def name_state(message: Message,state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer(f"""
🕑 Yosh: 

Yoshingizni kiriting?
Masalan, 19
""")
    await state.set_state(UstozState.age)

#Age
@router.message(UstozState.age)
async def age_state(message: Message,state: FSMContext):
    await state.update_data(age=message.text)
    await message.answer(f"""
📚 Texnologiya:

Talab qilinadigan texnologiyalarni kiriting?
Texnologiya nomlarini vergul bilan ajrating. Masalan, 

Java, C++, C#""")
    await state.set_state(UstozState.techno)


#Technology
@router.message(UstozState.techno)
async def techno_state(message: Message,state: FSMContext):
    await state.update_data(techno=message.text)
    await message.answer(f"""
📞 Aloqa: 

Bog`lanish uchun raqamingizni kiriting?
Masalan, +998 90 123 45 67
""")
    await state.set_state(UstozState.phone)

#Phone
@router.message(UstozState.phone)
async def phone_state(message: Message,state: FSMContext):
    await state.update_data(phone=message.text)
    await message.answer(f"""
🌐 Hudud: 

Qaysi hududdansiz?
Viloyat nomi, Toshkent shahar yoki Respublikani kiriting.""")
    await state.set_state(UstozState.address)

#Adrdress
@router.message(UstozState.address)
async def address_state(message: Message,state: FSMContext):
    await state.update_data(address=message.text)
    await message.answer(f"""
💰 Narxi:

Tolov qilasizmi yoki Tekinmi?
Kerak bo`lsa, Summani kiriting?""")
    await state.set_state(UstozState.price)

#Money
@router.message(UstozState.price)
async def price_state(message: Message,state: FSMContext):
    await state.update_data(price=message.text)
    await message.answer(f"""
👨🏻‍💻 Kasbi: 

Ishlaysizmi yoki o`qiysizmi?
Masalan, Talaba""")
    await state.set_state(UstozState.job)

#Jobs
@router.message(UstozState.job)
async def job_state(message: Message,state: FSMContext):
    await state.update_data(job=message.text)
    await message.answer(f"""   
🕰 Murojaat qilish vaqti: 

Qaysi vaqtda murojaat qilish mumkin?
Masalan, 9:00 - 18:00""")
    await state.set_state(UstozState.murojaat)

#Murojaat
@router.message(UstozState.murojaat)
async def murojaat_state(message: Message,state: FSMContext):
    await state.update_data(murojaat=message.text)
    await message.answer(f"""
🔎 Maqsad: 

Maqsadingizni qisqacha yozib bering.
""")
    await state.set_state(UstozState.goal)

#Goals
@router.message(UstozState.goal)
async def goal_state(message: Message,state: FSMContext):
    await state.update_data(goal=message.text)

    data=await state.get_data()
    name=data["name"]
    age=data["age"]
    techno=data["techno"]
    phone=data["phone"]
    address=data["address"]
    price=data["price"]
    job=data["job"]
    murojaat=data["murojaat"]
    goal=data["goal"]
    txt=f"""
Ustoz kerak:

🎓 Shogird: {name}
🌐 Yosh: {age}
📚 Texnologiya: {techno}
🇺🇿 Telegram: @{message.from_user.username}
📞 Aloqa: {phone}
🌐 Hudud: {address} 
💰 Narxi: {price} 
👨🏻‍💻 Kasbi: {job} 
🕰 Murojaat qilish vaqti: {murojaat} 
🔎 Maqsad: {goal} 

#shogird
"""
    await message.answer(txt)
    await message.bot.send_message(ADMIN_ID,txt)
    await state.clear()
