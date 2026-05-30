# import asyncio
# import random
# import logging
# from aiogram import Bot, Dispatcher, types
# from aiogram.filters import Command
# from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
# from aiogram.fsm.context import FSMContext
# from aiogram.fsm.state import State, StatesGroup
#
# # Logging
# logging.basicConfig(level=logging.INFO)
#
# # ========== 50 SHTAT (TO'LIQ VA TO'G'RI) ==========
# ALL_STATES = [
#     "Alabama", "Alaska", "Arizona", "Arkansas", "California",
#     "Colorado", "Connecticut", "Delaware", "Florida", "Georgia",
#     "Hawaii", "Idaho", "Illinois", "Indiana", "Iowa",
#     "Kansas", "Kentucky", "Louisiana", "Maine", "Maryland",
#     "Massachusetts", "Michigan", "Minnesota", "Mississippi", "Missouri",
#     "Montana", "Nebraska", "Nevada", "New Hampshire", "New Jersey",
#     "New Mexico", "New York", "North Carolina", "North Dakota", "Ohio",
#     "Oklahoma", "Oregon", "Pennsylvania", "Rhode Island", "South Carolina",
#     "South Dakota", "Tennessee", "Texas", "Utah", "Vermont",
#     "Virginia", "Washington", "West Virginia", "Wisconsin", "Wyoming"
# ]
#
# # ========== 10 TA RED STATES (SIZ BERGAN RO'YXAT) ==========
# RED_STATES = [
#     "Washington", "Florida", "Oregon", "Wyoming", "Arizona",
#     "New Mexico", "Idaho", "Utah", "California", "Montana"
# ]
#
# # Qisqartmalar lug'ati (TO'LIQ VA TO'G'RI)
# ABBREVIATIONS = {
#     "Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR", "California": "CA",
#     "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE", "Florida": "FL", "Georgia": "GA",
#     "Hawaii": "HI", "Idaho": "ID", "Illinois": "IL", "Indiana": "IN", "Iowa": "IA",
#     "Kansas": "KS", "Kentucky": "KY", "Louisiana": "LA", "Maine": "ME", "Maryland": "MD",
#     "Massachusetts": "MA", "Michigan": "MI", "Minnesota": "MN", "Mississippi": "MS", "Missouri": "MO",
#     "Montana": "MT", "Nebraska": "NE", "Nevada": "NV", "New Hampshire": "NH", "New Jersey": "NJ",
#     "New Mexico": "NM", "New York": "NY", "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH",
#     "Oklahoma": "OK", "Oregon": "OR", "Pennsylvania": "PA", "Rhode Island": "RI", "South Carolina": "SC",
#     "South Dakota": "SD", "Tennessee": "TN", "Texas": "TX", "Utah": "UT", "Vermont": "VT",
#     "Virginia": "VA", "Washington": "WA", "West Virginia": "WV", "Wisconsin": "WI", "Wyoming": "WY"
# }
#
#
# # FSM holati
# class QuizState(StatesGroup):
#     mode = State()  # "all" yoki "red"
#     questions = State()  # savollar ro'yxati
#     current_index = State()  # joriy savol indeksi
#     correct_count = State()  # to'g'ri javoblar soni
#     total_count = State()  # jami savollar soni
#
#
# # Start buyrug'i
# async def start_command(message: types.Message, state: FSMContext):
#     keyboard = InlineKeyboardMarkup(inline_keyboard=[
#         [InlineKeyboardButton(text="🇺🇸 50 ta shtat (Barchasi)", callback_data="mode_all")],
#         [InlineKeyboardButton(text="🔴 10 ta Red States", callback_data="mode_red")]
#     ])
#     await message.answer(
#         "📚 *Amerika shtatlari viktorinasiga xush kelibsiz!*\n\n"
#         "Qaysi rejimda o‘ynashni tanlang:",
#         reply_markup=keyboard,
#         parse_mode="Markdown"
#     )
#     await state.set_state(QuizState.mode)
#
#
# # Rejim tanlash
# async def mode_callback(callback: types.CallbackQuery, state: FSMContext):
#     mode = callback.data.split("_")[1]  # "all" yoki "red"
#
#     if mode == "all":
#         questions = ALL_STATES.copy()
#     else:
#         questions = RED_STATES.copy()
#
#     # Savollarni aralashtirish (takrorlanmaydi)
#     random.shuffle(questions)
#
#     await state.update_data(
#         questions=questions,
#         current_index=0,
#         correct_count=0,
#         total_count=len(questions)
#     )
#
#     await callback.answer()
#     await ask_question(callback.message, state)
#     await callback.message.delete()
#
#
# # Savol berish
# async def ask_question(message: types.Message, state: FSMContext):
#     data = await state.get_data()
#     questions = data.get("questions", [])
#     index = data.get("current_index", 0)
#     total = data.get("total_count", 0)
#
#     if index >= len(questions):
#         # Viktorina tugadi
#         correct = data.get("correct_count", 0)
#
#         # Natija xabari
#         result_text = f"🎉 *Viktorina tugadi!*\n\n"
#         result_text += f"✅ *To'g'ri javoblar:* {correct}/{total}\n"
#         result_text += f"❌ *Noto'g'ri javoblar:* {total - correct}\n\n"
#
#         if total > 0:
#             result_text += f"📊 *Natija:* {correct * 100 // total}%\n\n"
#
#         if correct == total:
#             result_text += "🏆 *Ajoyib! Mukammal natija!*"
#         elif correct >= total * 0.7:
#             result_text += "👍 *Yaxshi! Oz qoldi zo'r bo'lasiz!*"
#         else:
#             result_text += "📚 *Ko'proq mashq qiling! Keyingi safar albatta zo'r natija bo'ladi!*"
#
#         await message.answer(result_text, parse_mode="Markdown")
#
#         # Qayta o'ynash tugmasi
#         keyboard = InlineKeyboardMarkup(inline_keyboard=[
#             [InlineKeyboardButton(text="🔄 Qayta o'ynash", callback_data="restart")]
#         ])
#         await message.answer("Yana o'ynashni xohlaysizmi?", reply_markup=keyboard)
#         await state.clear()
#         return
#
#     current_state = questions[index]
#     correct_abbr = ABBREVIATIONS[current_state]
#
#     # 3 ta noto'g'ri variant (boshqa shtatlardan)
#     other_states = [s for s in ALL_STATES if s != current_state]
#     wrong_options = random.sample(other_states, 3)
#     wrong_abbrs = [ABBREVIATIONS[s] for s in wrong_options]
#
#     # Variantlar: 1 to'g'ri + 3 noto'g'ri
#     options = wrong_abbrs + [correct_abbr]
#     random.shuffle(options)
#
#     # Tugmalar yaratish (2 qator, har birida 2 tadan)
#     keyboard = InlineKeyboardMarkup(inline_keyboard=[
#         [InlineKeyboardButton(text=opt, callback_data=f"ans_{opt}_{current_state}") for opt in options[:2]],
#         [InlineKeyboardButton(text=opt, callback_data=f"ans_{opt}_{current_state}") for opt in options[2:]]
#     ])
#
#     await message.answer(
#         f"📌 *Savol {index + 1}/{total}*\n\n"
#         f"🏷 *Shtat nomi:* {current_state}\n\n"
#         f"❓ *Qaysi qisqartma to'g'ri?*",
#         reply_markup=keyboard,
#         parse_mode="Markdown"
#     )
#     await state.set_state(QuizState.questions)
#
#
# # Javobni tekshirish
# async def answer_callback(callback: types.CallbackQuery, state: FSMContext):
#     data = await state.get_data()
#     parts = callback.data.split("_", 2)
#     _, user_answer, correct_state = parts
#     correct_abbr = ABBREVIATIONS[correct_state]
#
#     is_correct = (user_answer == correct_abbr)
#
#     # Statistikani yangilash
#     if is_correct:
#         correct_count = data.get("correct_count", 0) + 1
#         await state.update_data(correct_count=correct_count)
#         await callback.answer("✅ TO'G'RI! 👍", show_alert=True)
#     else:
#         await callback.answer(
#             f"❌ NOTO'G'RI!\n\nTo'g'ri javob: {correct_abbr}",
#             show_alert=True
#         )
#
#     # Keyingi savolga o'tish
#     current_index = data.get("current_index", 0) + 1
#     await state.update_data(current_index=current_index)
#
#     await callback.message.delete()
#     await ask_question(callback.message, state)
#
#
# # Qayta o'ynash
# async def restart_callback(callback: types.CallbackQuery, state: FSMContext):
#     await callback.answer()
#     await callback.message.delete()
#     await start_command(callback.message, state)
#
#
# # ========== BOTNI ISHGA TUSHIRISH ==========
# async def main():
#     TOKEN = "6564031591:AAFusYspFaj6Pell8QjPTWUCivTeXTjJBWw"  # Tokeningizni qo'ying!
#
#     bot = Bot(token=TOKEN)
#     dp = Dispatcher()
#
#     dp.message.register(start_command, Command("start"))
#     dp.callback_query.register(mode_callback, lambda c: c.data.startswith("mode_"))
#     dp.callback_query.register(answer_callback, lambda c: c.data.startswith("ans_"))
#     dp.callback_query.register(restart_callback, lambda c: c.data == "restart")
#
#     print("✅ Bot ishga tushdi...")
#     print(f"📊 50 ta shtat ro'yxati: {len(ALL_STATES)} ta")
#     print(f"🔴 10 ta Red States: {', '.join(RED_STATES)}")
#
#     await dp.start_polling(bot)
#
#
# if __name__ == "__main__":
#     asyncio.run(main())

import asyncio
import random
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

# Logging
logging.basicConfig(level=logging.INFO)

# ========== 50 SHTAT (TO'LIQ VA TO'G'RI) ==========
ALL_STATES = [
    "Alabama", "Alaska", "Arizona", "Arkansas", "California",
    "Colorado", "Connecticut", "Delaware", "Florida", "Georgia",
    "Hawaii", "Idaho", "Illinois", "Indiana", "Iowa",
    "Kansas", "Kentucky", "Louisiana", "Maine", "Maryland",
    "Massachusetts", "Michigan", "Minnesota", "Mississippi", "Missouri",
    "Montana", "Nebraska", "Nevada", "New Hampshire", "New Jersey",
    "New Mexico", "New York", "North Carolina", "North Dakota", "Ohio",
    "Oklahoma", "Oregon", "Pennsylvania", "Rhode Island", "South Carolina",
    "South Dakota", "Tennessee", "Texas", "Utah", "Vermont",
    "Virginia", "Washington", "West Virginia", "Wisconsin", "Wyoming"
]

# ========== 10 TA RED STATES (SIZ BERGAN RO'YXAT) ==========
RED_STATES = [
    "Washington", "Florida", "Oregon", "Wyoming", "Arizona",
    "New Mexico", "Idaho", "Utah", "California", "Montana"
]

# Qisqartmalar lug'ati (TO'LIQ VA TO'G'RI)
ABBREVIATIONS = {
    "Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR", "California": "CA",
    "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE", "Florida": "FL", "Georgia": "GA",
    "Hawaii": "HI", "Idaho": "ID", "Illinois": "IL", "Indiana": "IN", "Iowa": "IA",
    "Kansas": "KS", "Kentucky": "KY", "Louisiana": "LA", "Maine": "ME", "Maryland": "MD",
    "Massachusetts": "MA", "Michigan": "MI", "Minnesota": "MN", "Mississippi": "MS", "Missouri": "MO",
    "Montana": "MT", "Nebraska": "NE", "Nevada": "NV", "New Hampshire": "NH", "New Jersey": "NJ",
    "New Mexico": "NM", "New York": "NY", "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH",
    "Oklahoma": "OK", "Oregon": "OR", "Pennsylvania": "PA", "Rhode Island": "RI", "South Carolina": "SC",
    "South Dakota": "SD", "Tennessee": "TN", "Texas": "TX", "Utah": "UT", "Vermont": "VT",
    "Virginia": "VA", "Washington": "WA", "West Virginia": "WV", "Wisconsin": "WI", "Wyoming": "WY"
}

# Qisqartmadan shtat nomini topish uchun teskari lug'at
STATE_FROM_ABBR = {v: k for k, v in ABBREVIATIONS.items()}


# ========== QISQARTMA BO'YICHA TO'LIQ NOMNI TOPISH FUNKSIYASI ==========
def get_state_by_abbreviation(abbr):
    """Qisqartma bo'yicha shtatning to'liq nomini qaytaradi"""
    abbr_upper = abbr.upper()
    if abbr_upper in STATE_FROM_ABBR:
        return STATE_FROM_ABBR[abbr_upper]
    return None


def get_abbreviation_by_state(state):
    """Shtat nomi bo'yicha qisqartmani qaytaradi"""
    if state in ABBREVIATIONS:
        return ABBREVIATIONS[state]
    return None


# FSM holati
class QuizState(StatesGroup):
    mode = State()  # "all" yoki "red"
    questions = State()  # savollar ro'yxati (har biri: (shtat_nomi, savol_turi))
    current_index = State()  # joriy savol indeksi
    correct_count = State()  # to'g'ri javoblar soni
    total_count = State()  # jami savollar soni


def generate_questions(states_list):
    """Har bir shtat uchun tasodifiy savol turi yaratadi"""
    questions = []
    for state in states_list:
        # 0: shtat nomi beriladi, qisqartma topilsin
        # 1: qisqartma beriladi, shtat nomi topilsin
        q_type = random.choice([0, 1])
        questions.append((state, q_type))
    return questions


# ========== MENYUGA QAYTISH FUNKSIYASI ==========
async def back_to_menu(message: types.Message, state: FSMContext):
    """Menyuga qaytish va barcha holatlarni tozalash"""
    await state.clear()

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🇺🇸 50 ta shtat (Barchasi)", callback_data="mode_all")],
        [InlineKeyboardButton(text="🔴 10 ta Red States", callback_data="mode_red")],
        [InlineKeyboardButton(text="ℹ️ Qisqartma qidirish", callback_data="search_abbr")]
    ])

    await message.answer(
        "📚 *Amerika shtatlari viktorinasiga xush kelibsiz!*\n\n"
        "🎯 *Savol turlari:*\n"
        "• Shtat nomi beriladi → qisqartmasini toping\n"
        "• Qisqartma beriladi → shtat nomini toping\n\n"
        "🔍 *Qo'shimcha funksiyalar:*\n"
        "• Qisqartma bo'yicha shtat qidirish\n\n"
        "👇 *Quyidagi rejimlardan birini tanlang:*",
        reply_markup=keyboard,
        parse_mode="Markdown"
    )


# Start buyrug'i
async def start_command(message: types.Message, state: FSMContext):
    await back_to_menu(message, state)


# Qisqartma qidirish
async def search_abbr_callback(callback: types.CallbackQuery, state: FSMContext):
    await callback.answer()
    await callback.message.delete()

    await callback.message.answer(
        "🔍 *Qisqartma bo'yicha shtat qidirish*\n\n"
        "Misol: `CA`, `NY`, `TX`\n\n"
        "Istalgan qisqartmani yuboring (2 harf):",
        parse_mode="Markdown"
    )
    await state.set_state(QuizState.mode)  # Vaqtinchalik holat


async def handle_abbr_search(message: types.Message, state: FSMContext):
    """Foydalanuvchi yuborgan qisqartma bo'yicha shtatni topish"""
    abbr = message.text.strip().upper()

    if len(abbr) == 2 and abbr.isalpha():
        state_name = get_state_by_abbreviation(abbr)
        if state_name:
            full_name = get_state_by_abbreviation(abbr)
            keyboard = InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(text="◀️ Menyuga qaytish", callback_data="back_to_menu")],
                [InlineKeyboardButton(text="🔄 Qayta qidirish", callback_data="search_abbr")]
            ])
            await message.answer(
                f"✅ *Topildi!*\n\n"
                f"🔤 *Qisqartma:* {abbr}\n"
                f"🏷 *Shtat nomi:* {full_name}\n"
                f"📌 *To'liq ma'lumot:* {full_name} ({abbr})",
                reply_markup=keyboard,
                parse_mode="Markdown"
            )
        else:
            keyboard = InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(text="◀️ Menyuga qaytish", callback_data="back_to_menu")],
                [InlineKeyboardButton(text="🔄 Qayta urinish", callback_data="search_abbr")]
            ])
            await message.answer(
                f"❌ *Qisqartma topilmadi!*\n\n"
                f"'{abbr}' qisqartmasi Amerika shtatlari qisqartmalari ro'yxatida yo'q.\n\n"
                f"📝 *Mavjud qisqartmalar:*\n"
                f"AL, AK, AZ, AR, CA, CO, CT, DE, FL, GA, HI, ID, IL, IN, IA, KS, KY, LA, ME, MD, MA, MI, MN, MS, MO, MT, NE, NV, NH, NJ, NM, NY, NC, ND, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VT, VA, WA, WV, WI, WY",
                reply_markup=keyboard,
                parse_mode="Markdown"
            )
    else:
        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="◀️ Menyuga qaytish", callback_data="back_to_menu")],
            [InlineKeyboardButton(text="🔄 Qayta urinish", callback_data="search_abbr")]
        ])
        await message.answer(
            "❌ *Noto'g'ri format!*\n\n"
            "Iltimos, 2 harfdan iborat qisqartma yuboring.\n"
            "Misol: `CA`, `NY`, `TX`",
            reply_markup=keyboard,
            parse_mode="Markdown"
        )

    await state.clear()


# Rejim tanlash
async def mode_callback(callback: types.CallbackQuery, state: FSMContext):
    mode = callback.data.split("_")[1]  # "all" yoki "red"

    if mode == "all":
        questions = generate_questions(ALL_STATES)
    else:
        questions = generate_questions(RED_STATES)

    # Savollarni aralashtirish (takrorlanmaydi)
    random.shuffle(questions)

    await state.update_data(
        questions=questions,
        current_index=0,
        correct_count=0,
        total_count=len(questions)
    )

    await callback.answer()
    await ask_question(callback.message, state)
    await callback.message.delete()


# Savol berish
async def ask_question(message: types.Message, state: FSMContext):
    data = await state.get_data()
    questions = data.get("questions", [])
    index = data.get("current_index", 0)
    total = data.get("total_count", 0)

    if index >= len(questions):
        # Viktorina tugadi
        correct = data.get("correct_count", 0)

        # Natija xabari
        result_text = f"🎉 *Viktorina tugadi!*\n\n"
        result_text += f"✅ *To'g'ri javoblar:* {correct}/{total}\n"
        result_text += f"❌ *Noto'g'ri javoblar:* {total - correct}\n\n"

        if total > 0:
            result_text += f"📊 *Natija:* {correct * 100 // total}%\n\n"

        if correct == total:
            result_text += "🏆 *Ajoyib! Mukammal natija!*"
        elif correct >= total * 0.7:
            result_text += "👍 *Yaxshi! Oz qoldi zo'r bo'lasiz!*"
        else:
            result_text += "📚 *Ko'proq mashq qiling! Keyingi safar albatta zo'r natija bo'ladi!*"

        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🔄 Qayta o'ynash", callback_data="restart")],
            [InlineKeyboardButton(text="◀️ Menyuga qaytish", callback_data="back_to_menu")]
        ])

        await message.answer(result_text, reply_markup=keyboard, parse_mode="Markdown")
        await state.clear()
        return

    current_state, q_type = questions[index]
    correct_abbr = ABBREVIATIONS[current_state]

    # Menyuga qaytish tugmasini qo'shish
    back_button = InlineKeyboardButton(text="◀️ Menyuga qaytish", callback_data="back_to_menu")

    # Savol matnini tayyorlash
    if q_type == 0:
        # Shtat nomi beriladi, qisqartma topilsin
        question_text = f"📌 *Savol {index + 1}/{total}*\n\n"
        question_text += f"🏷 *Shtat nomi:* {current_state}\n\n"
        question_text += f"❓ *Ushbu shtatning qisqartmasi qaysi?*"

        # 3 ta noto'g'ri variant (boshqa shtatlarning qisqartmalari)
        other_states = [s for s in ALL_STATES if s != current_state]
        wrong_options = random.sample(other_states, 3)
        wrong_abbrs = [ABBREVIATIONS[s] for s in wrong_options]

        # Variantlar: 1 to'g'ri + 3 noto'g'ri
        options = wrong_abbrs + [correct_abbr]
        random.shuffle(options)

    else:
        # Qisqartma beriladi, shtat nomi topilsin
        question_text = f"📌 *Savol {index + 1}/{total}*\n\n"
        question_text += f"🔤 *Qisqartma:* {correct_abbr}\n\n"
        question_text += f"❓ *Ushbu qisqartma qaysi shtatga tegishli?*"

        # 3 ta noto'g'ri variant (boshqa shtatlar)
        other_states = [s for s in ALL_STATES if s != current_state]
        wrong_options = random.sample(other_states, 3)

        # Variantlar: 1 to'g'ri + 3 noto'g'ri
        options = wrong_options + [current_state]
        random.shuffle(options)

    # Tugmalar yaratish (2 qator, har birida 2 tadan + menyu tugmasi)
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=opt, callback_data=f"ans_{opt}_{current_state}_{q_type}") for opt in options[:2]],
        [InlineKeyboardButton(text=opt, callback_data=f"ans_{opt}_{current_state}_{q_type}") for opt in options[2:]],
        [back_button]
    ])

    await message.answer(question_text, reply_markup=keyboard, parse_mode="Markdown")
    await state.set_state(QuizState.questions)


# Javobni tekshirish
async def answer_callback(callback: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    parts = callback.data.split("_", 3)
    _, user_answer, correct_state, q_type = parts
    q_type = int(q_type)

    correct_abbr = ABBREVIATIONS[correct_state]

    # Javobni tekshirish
    if q_type == 0:
        # Shtat nomi berilgan, qisqartma topish kerak
        is_correct = (user_answer == correct_abbr)
        correct_display = correct_abbr
    else:
        # Qisqartma berilgan, shtat nomi topish kerak
        is_correct = (user_answer == correct_state)
        correct_display = correct_state

    # Statistikani yangilash
    if is_correct:
        correct_count = data.get("correct_count", 0) + 1
        await state.update_data(correct_count=correct_count)
        await callback.answer("✅ TO'G'RI! 👍", show_alert=True)
    else:
        await callback.answer(
            f"❌ NOTO'G'RI!\n\nTo'g'ri javob: {correct_display}",
            show_alert=True
        )

    # Keyingi savolga o'tish
    current_index = data.get("current_index", 0) + 1
    await state.update_data(current_index=current_index)

    await callback.message.delete()
    await ask_question(callback.message, state)


# Qayta o'ynash
async def restart_callback(callback: types.CallbackQuery, state: FSMContext):
    await callback.answer()
    await callback.message.delete()
    await start_command(callback.message, state)


# Qaytish funksiyalari
async def back_to_menu_callback(callback: types.CallbackQuery, state: FSMContext):
    await callback.answer()
    await callback.message.delete()
    await back_to_menu(callback.message, state)


# ========== BOTNI ISHGA TUSHIRISH ==========
async def main():
    TOKEN = "6564031591:AAFusYspFaj6Pell8QjPTWUCivTeXTjJBWw"  # Tokeningizni qo'ying!

    bot = Bot(token=TOKEN)
    dp = Dispatcher()

    # Handlerlar
    dp.message.register(start_command, Command("start"))
    dp.message.register(handle_abbr_search)

    dp.callback_query.register(mode_callback, lambda c: c.data.startswith("mode_"))
    dp.callback_query.register(answer_callback, lambda c: c.data.startswith("ans_"))
    dp.callback_query.register(restart_callback, lambda c: c.data == "restart")
    dp.callback_query.register(back_to_menu_callback, lambda c: c.data == "back_to_menu")
    dp.callback_query.register(search_abbr_callback, lambda c: c.data == "search_abbr")

    print("✅ Bot ishga tushdi...")
    print(f"📊 50 ta shtat ro'yxati: {len(ALL_STATES)} ta")
    print(f"🔴 10 ta Red States: {', '.join(RED_STATES)}")
    print("🎯 Savol turlari: Shtat→Qisqartma va Qisqartma→Shtat (50/50)")
    print("🔍 Qo'shimcha: Qisqartma bo'yicha qidirish funksiyasi mavjud")
    print("◀️ Menyuga qaytish tugmasi har bir sahifada mavjud")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())