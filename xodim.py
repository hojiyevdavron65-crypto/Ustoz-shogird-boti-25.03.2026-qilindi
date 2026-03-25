from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from config import ADMIN_ID

from keyboards import start_menu

router = Router()


class XodimState(StatesGroup):
    idora= State()
    tech = State()
    call = State()
    region = State()
    director = State()
    murojaat = State()
    time=State()
    money=State()
    qoshimcha=State()

@router.message(F.text=="Hodim kerak")
async def ishchi_handler(message: Message,state: FSMContext):
    await message.answer(f"""
Xodim topish uchun ariza berish

Hozir sizga birnecha savollar beriladi. 
Har biriga javob bering. 
Oxirida agar hammasi to`g`ri bo`lsa, HA tugmasini bosing va arizangiz Adminga yuboriladi.
""" ,reply_markup=start_menu)
    await message.answer("🎓 Idora nomi?")
    await state.set_state(XodimState.idora)


#idora nomini kiritadi
@router.message(XodimState.idora)
async def idora_state(message: Message,state: FSMContext):
    await state.update_data(idora=message.text)
    await message.answer(f"""
📚 Texnologiya:

Talab qilinadigan texnologiyalarni kiriting?
Texnologiya nomlarini vergul bilan ajrating. Masalan, 

Java, C++, C#""")
    await state.set_state(XodimState.tech)

#Technology
@router.message(XodimState.tech)
async def tech_state(message: Message,state: FSMContext):
    await state.update_data(tech=message.text)
    await message.answer(f"""
📞 Aloqa: 

Bog`lanish uchun raqamingizni kiriting?
Masalan, +998 90 123 45 67""")
    await state.set_state(XodimState.call)


#Call
@router.message(XodimState.call)
async def call_state(message: Message,state: FSMContext):
    await state.update_data(call=message.text)
    await message.answer(f"""
🌐 Hudud: 

Qaysi hududdansiz?
Viloyat nomi, Toshkent shahar yoki Respublikani kiriting.""")
    await state.set_state(XodimState.region)


#Region
@router.message(XodimState.region)
async def region_state(message: Message,state: FSMContext):
    await state.update_data(region=message.text)
    await message.answer(f"""
✍️Mas'ul ism sharifi?""")
    await state.set_state(XodimState.director)


#Director
@router.message(XodimState.director)
async def director_state(message: Message,state: FSMContext):
    await state.update_data(director=message.text)
    await message.answer(f"""
🕰 Murojaat qilish vaqti: 

Qaysi vaqtda murojaat qilish mumkin?
Masalan, 9:00 - 18:00""")
    await state.set_state(XodimState.murojaat)

#Murojaat
@router.message(XodimState.murojaat)
async def murojaat_state(message: Message,state: FSMContext):
    await state.update_data(murojaat=message.text)
    await message.answer(f"""
🕰 Ish vaqtini kiriting?""")
    await state.set_state(XodimState.time)


#Time
@router.message(XodimState.time)
async def time_state(message: Message,state: FSMContext):
    await state.update_data(time=message.text)
    await message.answer(f"""
💰 Maoshni kiriting?""")
    await state.set_state(XodimState.money)

#Money
@router.message(XodimState.money)
async def money_state(message: Message,state: FSMContext):
    await state.update_data(money=message.text)
    await message.answer(f"""
‼️ Qo`shimcha ma`lumotlar?""")
    await state.set_state(XodimState.qoshimcha)

#Maqsad
@router.message(XodimState.qoshimcha)
async def qoshimcha_state(message: Message,state: FSMContext):
    await state.update_data(qoshimcha=message.text)
    data=await state.get_data()
    idora=data["idora"]
    tech=data["tech"]
    call=data["call"]
    region=data["region"]
    director=data["director"]
    murojaat=data["murojaat"]
    time=data["time"]
    money=data["money"]
    qoshimcha=data["qoshimcha"]
    result="Xodim kerak:\n\n"
    result+=f"🏢 Idora:{idora}\n"
    result+=f"📚 Texnologiya:{tech}\n"
    result+=f"🇺🇿 Telegram:@{message.from_user.username}\n"
    result+=f"📞 Aloqa: {call}\n"
    result+=f"🌐 Hudud:{region}\n"
    result+=f"✍️ Mas'ul: {director}\n"
    result+=f"🕰 Murojaat vaqti:{murojaat}\n"
    result+=f"🕰 Ish vaqti{time}\n"
    result+=f"💰 Maosh:{money}\n"
    result+=f"‼️ Qo`shimcha:{qoshimcha}\n\n"
    result+="#ishJoyi"
    await message.answer(result)
    await message.bot.send_message(ADMIN_ID,result)
    await state.clear()










