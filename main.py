import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import CallbackQuery, Message
from aiogram.utils.keyboard import InlineKeyboardBuilder


def get_required_env(name: str) -> str:
    value = os.getenv(name)

    if not value:
        raise RuntimeError(f"Environment variable {name} is not set")

    return value


BOT_TOKEN = get_required_env("BOT_TOKEN")
CHANNEL_URL = get_required_env("CHANNEL_URL")
SUPPORT_URL = get_required_env("SUPPORT_URL")


bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


START_TEXT = """We’re glad to have you with us!

You can start learning to understand financial information calmly and step by step - even if you’ve never looked at a chart before.

We’ve prepared short and simple materials designed to help beginners grasp the basic logic of the market: what trend movement is, how prices react to levels, and why charts are never random for no reason. This approach builds attention to detail and strengthens confidence in decision-making.

There’s no complex terminology or professional jargon (at least not at the beginning) - only clear explanations that gradually help you build a solid foundation of knowledge.

You can study at your own pace, revisit sections anytime, and move forward as your understanding grows."""


PRICE_ANALYSIS_TEXT = """Price analysis is the skill of observing how asset prices change over time and understanding the factors that may influence those movements. It’s not about trading or making “higher-lower” decisions - it’s about learning the logic of the market and how price responds to events, levels, and overall dynamics.

The main value of price analysis is that it makes price behavior more predictable through patterns. You begin to see that movements aren’t random: similar structures, reaction zones, and moments of acceleration or slowdown repeat on the charts.

For beginners, this approach helps eliminate the feeling of chaos and reveals the market structure as a sequence. When you understand how charts form, it becomes easier to make thoughtful decisions in any financial situation - both in life and at work.

That’s why learning price analysis is a soft and safe starting point for anyone who wants to improve their financial literacy and learn to navigate the world around them.

Example:

You open a chart and notice the price has been moving upward for several hours but keeps stopping at roughly the same level and pulling back slightly. Even without experience, you can sense that there’s a “zone” the price is reacting to. Spotting these repeating moments is exactly what analysis helps you develop."""


PRICE_BASICS_TEXT = """The foundation of analysis is the ability to read price direction: where the market is moving right now and what’s happening within that movement. The first thing a beginner learns is how to distinguish upward movement, downward movement, and sideways ranges. This becomes a basic point of reference.

The next step is understanding levels — these are zones where the price has previously reversed or paused. These points naturally become landmarks and help you see where the market might slow down or speed up. Even without complex tools, these observations give you a structured understanding.

Strong movements also have their own logic. The market rarely changes direction “out of nowhere,” and analysis helps you notice this. You begin to understand why certain areas of a chart cause acceleration — and what makes the market more risky or calm.

This skill develops gradually: the more you observe, the more you start to feel the rhythm. And that’s exactly what makes this learning process safe and intuitive.

Example:

If a chart is moving downward, but every time it drops it stops near the same price level — that’s called a support level. When a beginner notices this kind of repetition for the first time, the market becomes clearer. That’s the first step toward seeing charts as a system."""


ANALYZE_CHART_TEXT = """Before making any prediction, it’s important to carefully evaluate the current picture.
Start by identifying the overall direction - upward trend, downward trend, or sideways range - this sets the context.
If the movement is clear, analysis becomes easier. If the market is moving sideways, your forecasts need to be more cautious.

Next, look for levels where the price clearly reacted in the past.
These show you where market participants made decisions.
Such levels become key reference points to watch as you continue observing the market.

Pay attention to sudden price jumps.
During moments of high volatility, the market can behave unpredictably, making any conclusions less reliable.
In contrast, calm sections of the chart allow for more thoughtful assessments.

A structured approach keeps you from jumping into chaos - it helps you analyze step by step.
This builds discipline and makes the learning process feel like discovering a new kind of logic - with no rush and minimal risk.

Example:

Let’s say you see a sideways movement: the price rises and falls, but stays within the same range.
In such moments, many people make hasty predictions.
But proper analysis suggests: it’s better to wait until the price breaks out of the range and shows a clearer direction."""


RISK_MANAGEMENT_TEXT = """Risk management is the key rule that keeps you safe throughout the learning process.
It helps you stay calm and avoid emotional decisions.
Even if you’re only studying theory for now, these principles are useful in everyday life.

First - Set clear boundaries.
Decide in advance how much time and attention you’re willing to dedicate to analysis.
This helps avoid impulsive actions and builds discipline - one of the core skills of financial literacy.

Second - Stay moderate.
Don’t try to grasp everything at once.
Newcomers often dive too deep into charts and forget about pacing.
Risk management teaches you to move step by step, without overwhelming yourself.

Third - Accept that mistakes are inevitable.
Learning always involves inaccuracies and wrong assumptions.
A risk-based mindset helps you process this calmly and learn from what you observe - instead of worrying about every misstep.

Example:
A beginner might stare at the chart for 2-3 hours straight and get tired, losing focus.
Risk management says: limit your analysis time to 20-30 minutes.
This reduces emotional fatigue and keeps your thinking clear - a simple but powerful principle."""


SIMPLE_LEARNING_METHOD_TEXT = """One of the most effective methods for beginners is studying the levels where the price has changed direction multiple times. These are called reaction zones. They show where market participants have acted most actively.

When you observe how the price approached a level in the past and what happened afterward, you begin to notice patterns. The chart stops looking chaotic - it becomes more structured and easier to understand.

The level-based method is powerful in its simplicity. It doesn’t require any complex tools and is ideal for those just starting out. You focus only on the basic mechanics of price behavior - and later build further knowledge on this foundation.

This approach teaches caution, attentiveness, and gradual progress - three qualities that are essential for learning financial literacy and understanding how the market works.

Example:
You notice that the price bounced off the 1.2500 level three times.
The fourth time it approaches this level, you already understand: the market tends to react here.
This isn’t a call to action - it’s a confirmation that levels really work as useful reference points."""


CHECKLIST_TEXT = """Before starting your analysis, it’s helpful to go through a short checklist. It helps you focus and reduces emotional influence. A clear structure brings peace of mind and makes the process more predictable.

✅ Is the overall direction clear?
If yes — you’re analyzing with awareness. If not — it’s better to wait and see how the price behaves next.

✅ Are there any visible levels?
Levels act as signals for possible price reactions. They simplify analysis.

✅ Is there high volatility?
Strong price swings can hide the true movement. Calm sections of the chart are safer to analyze.

✅ Are you following your own rules?
Your personal plan is the key tool for staying disciplined.

📝 Take notes on your observations: even brief entries help you track your progress and notice repeating patterns.

Example:
You open a chart and see sharp candles going in both directions.
According to the checklist, that’s a clear “no”: direction is unclear, levels are blurred, and volatility is too high.
So you simply close the chart and wait — and by doing so, you maintain discipline. That’s exactly how the checklist is meant to work."""


CONTINUE_LEARNING_TEXT = """To dive deeper into the topic, you can explore additional examples, analyzed charts, and practical tips. We regularly share such materials in our dedicated channel, so you can move forward at your own pace.

These expanded materials help you notice more nuances - how price behaves at different moments, which levels are strong and which are temporary. This makes the learning process more dynamic and visual.

You can continue your journey gradually, studying one section at a time. This format works well for beginners and for anyone who wants to improve their financial literacy carefully, without overwhelm.

All materials are purely educational. They’re created to help you better understand charts and price behavior - not to provide trading advice."""


HELP_TEXT = """🤖 This bot is designed to help you understand trading through a clear, step-by-step system.

What you can find here:

• 📚 Useful trading materials
• 🧠 Step-by-step guidance and support
• 🤝💬 Direct contact with support and the project author

If you have any questions or experience any issues, click the button below to contact support."""


SUPPORT_TEXT = """💬 Got questions about the bot? Something not working or need help?

Click the button below to get in touch directly with the creator or tech support.
Send us a message — we’ll help you sort it out!"""


def start_keyboard():
    kb = InlineKeyboardBuilder()
    kb.button(text="What Is Price Analysis", callback_data="price_analysis")
    kb.button(text="Help", callback_data="help")
    kb.button(text="Support", callback_data="support")
    kb.adjust(1)
    return kb.as_markup()


def price_analysis_keyboard():
    kb = InlineKeyboardBuilder()
    kb.button(text="The Basics of Price Analysis", callback_data="price_basics")
    kb.button(text="Back", callback_data="back_start")
    kb.adjust(1)
    return kb.as_markup()


def price_basics_keyboard():
    kb = InlineKeyboardBuilder()
    kb.button(text="How to Analyze a Chart Situation", callback_data="analyze_chart")
    kb.button(text="Back", callback_data="back_price_analysis")
    kb.adjust(1)
    return kb.as_markup()


def analyze_chart_keyboard():
    kb = InlineKeyboardBuilder()
    kb.button(text="Risk Management", callback_data="risk_management")
    kb.button(text="Back", callback_data="back_price_basics")
    kb.adjust(1)
    return kb.as_markup()


def risk_management_keyboard():
    kb = InlineKeyboardBuilder()
    kb.button(text="A Simple Learning Method", callback_data="simple_learning")
    kb.button(text="Back", callback_data="back_analyze_chart")
    kb.adjust(1)
    return kb.as_markup()


def simple_learning_keyboard():
    kb = InlineKeyboardBuilder()
    kb.button(text="Checklist", callback_data="checklist")
    kb.button(text="Back", callback_data="back_risk_management")
    kb.adjust(1)
    return kb.as_markup()


def checklist_keyboard():
    kb = InlineKeyboardBuilder()
    kb.button(text="Continue learning", callback_data="continue_learning")
    kb.button(text="Back", callback_data="back_simple_learning")
    kb.adjust(1)
    return kb.as_markup()


def continue_learning_keyboard():
    kb = InlineKeyboardBuilder()
    kb.button(text="Educational Material", url=CHANNEL_URL)
    kb.button(text="Back", callback_data="back_checklist")
    kb.adjust(1)
    return kb.as_markup()


def help_keyboard():
    kb = InlineKeyboardBuilder()
    kb.button(text="Support", callback_data="support")
    kb.adjust(1)
    return kb.as_markup()


def support_keyboard():
    kb = InlineKeyboardBuilder()
    kb.button(text="Contact Support", url=SUPPORT_URL)
    kb.adjust(1)
    return kb.as_markup()


@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        START_TEXT,
        reply_markup=start_keyboard()
    )


@dp.callback_query(F.data == "back_start")
async def back_start_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        START_TEXT,
        reply_markup=start_keyboard()
    )
    await callback.answer()


@dp.callback_query(F.data == "price_analysis")
async def price_analysis_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        PRICE_ANALYSIS_TEXT,
        reply_markup=price_analysis_keyboard()
    )
    await callback.answer()


@dp.callback_query(F.data == "back_price_analysis")
async def back_price_analysis_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        PRICE_ANALYSIS_TEXT,
        reply_markup=price_analysis_keyboard()
    )
    await callback.answer()


@dp.callback_query(F.data == "price_basics")
async def price_basics_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        PRICE_BASICS_TEXT,
        reply_markup=price_basics_keyboard()
    )
    await callback.answer()


@dp.callback_query(F.data == "back_price_basics")
async def back_price_basics_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        PRICE_BASICS_TEXT,
        reply_markup=price_basics_keyboard()
    )
    await callback.answer()


@dp.callback_query(F.data == "analyze_chart")
async def analyze_chart_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        ANALYZE_CHART_TEXT,
        reply_markup=analyze_chart_keyboard()
    )
    await callback.answer()


@dp.callback_query(F.data == "back_analyze_chart")
async def back_analyze_chart_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        ANALYZE_CHART_TEXT,
        reply_markup=analyze_chart_keyboard()
    )
    await callback.answer()


@dp.callback_query(F.data == "risk_management")
async def risk_management_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        RISK_MANAGEMENT_TEXT,
        reply_markup=risk_management_keyboard()
    )
    await callback.answer()


@dp.callback_query(F.data == "back_risk_management")
async def back_risk_management_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        RISK_MANAGEMENT_TEXT,
        reply_markup=risk_management_keyboard()
    )
    await callback.answer()


@dp.callback_query(F.data == "simple_learning")
async def simple_learning_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        SIMPLE_LEARNING_METHOD_TEXT,
        reply_markup=simple_learning_keyboard()
    )
    await callback.answer()


@dp.callback_query(F.data == "back_simple_learning")
async def back_simple_learning_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        SIMPLE_LEARNING_METHOD_TEXT,
        reply_markup=simple_learning_keyboard()
    )
    await callback.answer()


@dp.callback_query(F.data == "checklist")
async def checklist_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        CHECKLIST_TEXT,
        reply_markup=checklist_keyboard()
    )
    await callback.answer()


@dp.callback_query(F.data == "back_checklist")
async def back_checklist_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        CHECKLIST_TEXT,
        reply_markup=checklist_keyboard()
    )
    await callback.answer()


@dp.callback_query(F.data == "continue_learning")
async def continue_learning_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        CONTINUE_LEARNING_TEXT,
        reply_markup=continue_learning_keyboard()
    )
    await callback.answer()


@dp.callback_query(F.data == "help")
async def help_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        HELP_TEXT,
        reply_markup=help_keyboard()
    )
    await callback.answer()


@dp.callback_query(F.data == "support")
async def support_handler(callback: CallbackQuery):
    await callback.message.edit_text(
        SUPPORT_TEXT,
        reply_markup=support_keyboard()
    )
    await callback.answer()


async def main():
    print("Bot started")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
