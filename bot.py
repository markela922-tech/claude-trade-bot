import logging
import random
import asyncio
from datetime import datetime, timedelta
from telegram import (
    Update, InlineKeyboardButton, InlineKeyboardMarkup,
    ReplyKeyboardMarkup, KeyboardButton
)
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    MessageHandler, filters, ContextTypes, ConversationHandler
)
from config import BOT_TOKEN, POCKET_OPTION_REF_LINK
from translations import TEXTS
from market_analyzer import MarketAnalyzer

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

CHOOSING_LANG, MAIN_MENU, WAITING_ID, WAITING_AMOUNT, CHOOSING_ASSET, CHOOSING_TIME = range(6)

analyzer = MarketAnalyzer()

def get_lang(context):
    return context.user_data.get('lang', 'ru')

def t(key, context):
    lang = get_lang(context)
    return TEXTS.get(lang, TEXTS['ru']).get(key, key)

def main_menu_keyboard(context):
    lang = get_lang(context)
    tx = TEXTS.get(lang, TEXTS['ru'])
    keyboard = [
        [InlineKeyboardButton(tx['btn_signal'], callback_data='signal'),
         InlineKeyboardButton(tx['btn_analysis'], callback_data='analysis')],
        [InlineKeyboardButton(tx['btn_register'], callback_data='register'),
         InlineKeyboardButton(tx['btn_verify'], callback_data='verify')],
        [InlineKeyboardButton(tx['btn_balance'], callback_data='balance'),
         InlineKeyboardButton(tx['btn_history'], callback_data='history')],
        [InlineKeyboardButton(tx['btn_strategy'], callback_data='strategy'),
         InlineKeyboardButton(tx['btn_news'], callback_data='news')],
        [InlineKeyboardButton(tx['btn_settings'], callback_data='settings'),
         InlineKeyboardButton(tx['btn_support'], callback_data='support')],
        [InlineKeyboardButton(tx['btn_education'], callback_data='education')],
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🇷🇺 Русский", callback_data='lang_ru'),
         InlineKeyboardButton("🇬🇧 English", callback_data='lang_en')],
        [InlineKeyboardButton("🇪🇸 Español", callback_data='lang_es'),
         InlineKeyboardButton("🇫🇷 Français", callback_data='lang_fr')],
        [InlineKeyboardButton("🇸🇦 العربية", callback_data='lang_ar'),
         InlineKeyboardButton("🇮🇹 Italiano", callback_data='lang_it')],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    welcome_text = (
        "🌐 *Claude Trade Bot*\n\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        "🤖 *AI-powered trading signals*\n"
        "📊 *Market analysis 24/7*\n"
        "💹 *Pocket Option integration*\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        "Please select your language / Выберите язык:"
    )
    await update.message.reply_text(welcome_text, reply_markup=reply_markup, parse_mode='Markdown')
    return CHOOSING_LANG

async def language_selected(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    lang = query.data.split('_')[1]
    context.user_data['lang'] = lang
    tx = TEXTS.get(lang, TEXTS['ru'])
    
    welcome_msg = tx['welcome'].format(name=query.from_user.first_name)
    await query.edit_message_text(
        welcome_msg,
        reply_markup=main_menu_keyboard(context),
        parse_mode='Markdown'
    )
    return MAIN_MENU

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == 'signal':
        await show_signal_menu(query, context)
    elif data == 'analysis':
        await show_analysis(query, context)
    elif data == 'register':
        await show_register(query, context)
    elif data == 'verify':
        await ask_for_id(query, context)
    elif data == 'balance':
        await show_balance(query, context)
    elif data == 'history':
        await show_history(query, context)
    elif data == 'strategy':
        await show_strategy(query, context)
    elif data == 'news':
        await show_news(query, context)
    elif data == 'settings':
        await show_settings(query, context)
    elif data == 'support':
        await show_support(query, context)
    elif data == 'education':
        await show_education(query, context)
    elif data.startswith('asset_'):
        asset = data.split('_', 1)[1]
        context.user_data['chosen_asset'] = asset
        await show_timeframe_menu(query, context, asset)
    elif data.startswith('tf_'):
        tf = data.split('_', 1)[1]
        asset = context.user_data.get('chosen_asset', 'EUR/USD')
        await generate_signal(query, context, asset, tf)
    elif data == 'main_menu':
        await go_main_menu(query, context)
    elif data.startswith('strategy_'):
        sname = data.split('_', 1)[1]
        await show_strategy_detail(query, context, sname)
    elif data.startswith('edu_'):
        topic = data.split('_', 1)[1]
        await show_edu_topic(query, context, topic)

    return MAIN_MENU

async def show_signal_menu(query, context):
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    assets = [
        ("💱 EUR/USD", "asset_EUR/USD"), ("💱 GBP/USD", "asset_GBP/USD"),
        ("💱 USD/JPY", "asset_USD/JPY"), ("💱 AUD/USD", "asset_AUD/USD"),
        ("🪙 BTC/USD", "asset_BTC/USD"), ("🪙 ETH/USD", "asset_ETH/USD"),
        ("📈 S&P 500", "asset_S&P500"), ("🛢 OIL/USD", "asset_OIL"),
        ("🥇 GOLD/USD", "asset_GOLD"), ("💱 USD/CAD", "asset_USD/CAD"),
    ]
    keyboard = []
    row = []
    for i, (name, cb) in enumerate(assets):
        row.append(InlineKeyboardButton(name, callback_data=cb))
        if len(row) == 2:
            keyboard.append(row)
            row = []
    if row:
        keyboard.append(row)
    keyboard.append([InlineKeyboardButton(tx['btn_back'], callback_data='main_menu')])
    await query.edit_message_text(
        tx['choose_asset'],
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown'
    )

async def show_timeframe_menu(query, context, asset):
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    keyboard = [
        [InlineKeyboardButton("⚡ 1 min", callback_data='tf_1m'),
         InlineKeyboardButton("⏱ 5 min", callback_data='tf_5m')],
        [InlineKeyboardButton("🕐 15 min", callback_data='tf_15m'),
         InlineKeyboardButton("🕑 30 min", callback_data='tf_30m')],
        [InlineKeyboardButton("🕐 1 hour", callback_data='tf_1h'),
         InlineKeyboardButton("📅 4 hours", callback_data='tf_4h')],
        [InlineKeyboardButton(tx['btn_back'], callback_data='signal')],
    ]
    await query.edit_message_text(
        tx['choose_timeframe'].format(asset=asset),
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown'
    )

async def generate_signal(query, context, asset, timeframe):
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    await query.edit_message_text("⏳ " + tx['analyzing'] + "...", parse_mode='Markdown')
    await asyncio.sleep(2)
    signal_data = analyzer.get_signal(asset, timeframe)
    
    direction_emoji = "🟢📈" if signal_data['direction'] == 'BUY' else "🔴📉"
    direction_text = tx['buy'] if signal_data['direction'] == 'BUY' else tx['sell']
    confidence_bar = analyzer.get_confidence_bar(signal_data['confidence'])
    indicator_text = "\n".join([
        f"  • {k}: `{v}`" for k, v in signal_data['indicators'].items()
    ])
    
    msg = (
        f"╔══════════════════════╗\n"
        f"║  📊 *TRADING SIGNAL*   ║\n"
        f"╚══════════════════════╝\n\n"
        f"🎯 *{tx['asset']}:* `{asset}`\n"
        f"⏱ *{tx['timeframe']}:* `{timeframe}`\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"{direction_emoji} *{tx['direction']}:* `{direction_text}`\n"
        f"📊 *{tx['confidence']}:* `{signal_data['confidence']}%`\n"
        f"{confidence_bar}\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"📉 *{tx['indicators']}:*\n"
        f"{indicator_text}\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"⏰ *{tx['signal_time']}:* `{datetime.now().strftime('%H:%M:%S')}`\n"
        f"📅 *{tx['date']}:* `{datetime.now().strftime('%d.%m.%Y')}`\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"⚠️ _{tx['risk_warning']}_"
    )
    keyboard = [
        [InlineKeyboardButton(tx['btn_new_signal'], callback_data='signal'),
         InlineKeyboardButton(tx['btn_main'], callback_data='main_menu')],
    ]
    await query.edit_message_text(
        msg, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown'
    )

async def show_analysis(query, context):
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    market_data = analyzer.get_market_overview()
    pairs_text = "\n".join([
        f"  {'🟢' if d > 0 else '🔴'} `{p}` — `{'+' if d > 0 else ''}{d:.2f}%`"
        for p, d in market_data['pairs'].items()
    ])
    msg = (
        f"╔══════════════════════╗\n"
        f"║  📊 *MARKET ANALYSIS*  ║\n"
        f"╚══════════════════════╝\n\n"
        f"🌡 *{tx['market_sentiment']}:* `{market_data['sentiment']}`\n"
        f"📈 *{tx['volatility']}:* `{market_data['volatility']}`\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"💱 *{tx['top_pairs']}:*\n{pairs_text}\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"📰 *{tx['market_summary']}:*\n_{market_data['summary']}_\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🕐 `{datetime.now().strftime('%H:%M:%S %d.%m.%Y')}`"
    )
    keyboard = [[InlineKeyboardButton(tx['btn_back'], callback_data='main_menu')]]
    await query.edit_message_text(
        msg, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown'
    )

async def show_register(query, context):
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    msg = (
        f"╔══════════════════════╗\n"
        f"║  💎 *POCKET OPTION*    ║\n"
        f"╚══════════════════════╝\n\n"
        f"🎁 *{tx['register_bonus']}*\n\n"
        f"✅ {tx['reg_step1']}\n"
        f"✅ {tx['reg_step2']}\n"
        f"✅ {tx['reg_step3']}\n"
        f"✅ {tx['reg_step4']}\n\n"
        f"🔗 *{tx['reg_link']}:*\n"
        f"`{POCKET_OPTION_REF_LINK}`\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"💰 *{tx['min_deposit']}:* `$10`\n"
        f"📊 *{tx['demo_account']}:* `$10,000`\n"
        f"⚡ *{tx['min_trade']}:* `$1`"
    )
    keyboard = [
        [InlineKeyboardButton("🔗 " + tx['open_pocket_option'], url=POCKET_OPTION_REF_LINK)],
        [InlineKeyboardButton(tx['btn_verify'], callback_data='verify')],
        [InlineKeyboardButton(tx['btn_back'], callback_data='main_menu')],
    ]
    await query.edit_message_text(
        msg, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown'
    )

async def ask_for_id(query, context):
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    context.user_data['waiting_for'] = 'pocket_id'
    msg = (
        f"╔══════════════════════╗\n"
        f"║  🔍 *VERIFY ACCOUNT*   ║\n"
        f"╚══════════════════════╝\n\n"
        f"{tx['enter_id_prompt']}\n\n"
        f"📍 *{tx['where_find_id']}:*\n"
        f"  → {tx['id_location']}\n\n"
        f"💡 _{tx['id_example']}:_ `12345678`"
    )
    keyboard = [[InlineKeyboardButton(tx['btn_back'], callback_data='main_menu')]]
    await query.edit_message_text(
        msg, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown'
    )
    return WAITING_ID

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    waiting_for = context.user_data.get('waiting_for')
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    
    if waiting_for == 'pocket_id':
        user_id = update.message.text.strip()
        context.user_data['waiting_for'] = None
        await update.message.reply_text("⏳ " + tx['verifying'] + "...", parse_mode='Markdown')
        await asyncio.sleep(2)
        
        verified = analyzer.verify_account(user_id)
        if verified['registered']:
            emoji = "✅"
            status = tx['verified_via_bot'] if verified['via_bot'] else tx['verified_via_site']
            msg = (
                f"╔══════════════════════╗\n"
                f"║  ✅ *ACCOUNT VERIFIED* ║\n"
                f"╚══════════════════════╝\n\n"
                f"🆔 *ID:* `{user_id}`\n"
                f"📋 *{tx['status']}:* {status}\n"
                f"📅 *{tx['reg_date']}:* `{verified['date']}`\n"
                f"💰 *{tx['account_balance']}:* `${verified['balance']}`\n"
                f"━━━━━━━━━━━━━━━━━━━━\n"
                f"{emoji} _{tx['verification_success']}_"
            )
        else:
            msg = (
                f"╔══════════════════════╗\n"
                f"║  ❌ *NOT FOUND*        ║\n"
                f"╚══════════════════════╝\n\n"
                f"🆔 *ID:* `{user_id}`\n\n"
                f"❌ _{tx['not_registered']}_\n\n"
                f"🔗 {tx['register_first']}:\n`{POCKET_OPTION_REF_LINK}`"
            )
        keyboard = [
            [InlineKeyboardButton("🔗 Pocket Option", url=POCKET_OPTION_REF_LINK)],
            [InlineKeyboardButton(tx['btn_back'], callback_data='main_menu')],
        ]
        await update.message.reply_text(
            msg, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown'
        )
    else:
        await update.message.reply_text(
            tx['use_menu'],
            reply_markup=main_menu_keyboard(context),
            parse_mode='Markdown'
        )

async def show_balance(query, context):
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    stats = analyzer.get_trading_stats()
    msg = (
        f"╔══════════════════════╗\n"
        f"║  💰 *TRADING STATS*    ║\n"
        f"╚══════════════════════╝\n\n"
        f"📊 *{tx['total_signals']}:* `{stats['total']}`\n"
        f"✅ *{tx['win_signals']}:* `{stats['wins']}`\n"
        f"❌ *{tx['loss_signals']}:* `{stats['losses']}`\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🎯 *{tx['win_rate']}:* `{stats['winrate']}%`\n"
        f"📈 *{tx['best_asset']}:* `{stats['best_asset']}`\n"
        f"⭐ *{tx['avg_confidence']}:* `{stats['avg_confidence']}%`\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🕐 `{datetime.now().strftime('%H:%M:%S %d.%m.%Y')}`"
    )
    keyboard = [[InlineKeyboardButton(tx['btn_back'], callback_data='main_menu')]]
    await query.edit_message_text(
        msg, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown'
    )

async def show_history(query, context):
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    history = analyzer.get_signal_history()
    history_text = ""
    for item in history:
        emoji = "✅" if item['result'] == 'WIN' else "❌"
        dir_emoji = "📈" if item['direction'] == 'BUY' else "📉"
        history_text += f"{emoji} {dir_emoji} `{item['asset']}` | `{item['confidence']}%` | `{item['time']}`\n"
    
    msg = (
        f"╔══════════════════════╗\n"
        f"║  📋 *SIGNAL HISTORY*   ║\n"
        f"╚══════════════════════╝\n\n"
        f"{history_text}\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"✅ WIN  |  ❌ LOSS  |  📈 BUY  |  📉 SELL"
    )
    keyboard = [[InlineKeyboardButton(tx['btn_back'], callback_data='main_menu')]]
    await query.edit_message_text(
        msg, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown'
    )

async def show_strategy(query, context):
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    keyboard = [
        [InlineKeyboardButton("🔥 Martingale", callback_data='strategy_martingale')],
        [InlineKeyboardButton("📊 Anti-Martingale", callback_data='strategy_antimartingale')],
        [InlineKeyboardButton("🎯 Fixed Amount", callback_data='strategy_fixed')],
        [InlineKeyboardButton("📐 Fibonacci", callback_data='strategy_fibonacci')],
        [InlineKeyboardButton(tx['btn_back'], callback_data='main_menu')],
    ]
    msg = (
        f"╔══════════════════════╗\n"
        f"║  📐 *STRATEGIES*       ║\n"
        f"╚══════════════════════╝\n\n"
        f"_{tx['choose_strategy']}_"
    )
    await query.edit_message_text(
        msg, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown'
    )

async def show_strategy_detail(query, context, strategy_name):
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    strategies = {
        'martingale': {
            'name': '🔥 Martingale',
            'desc': tx['strategy_martingale_desc'],
            'risk': '🔴 ' + tx['risk_high'],
            'example': '$1 → $2 → $4 → $8 → $16'
        },
        'antimartingale': {
            'name': '📊 Anti-Martingale',
            'desc': tx['strategy_antimartingale_desc'],
            'risk': '🟡 ' + tx['risk_medium'],
            'example': '$10 → $20 → $40 (on win)'
        },
        'fixed': {
            'name': '🎯 Fixed Amount',
            'desc': tx['strategy_fixed_desc'],
            'risk': '🟢 ' + tx['risk_low'],
            'example': '$5 → $5 → $5 → $5'
        },
        'fibonacci': {
            'name': '📐 Fibonacci',
            'desc': tx['strategy_fibonacci_desc'],
            'risk': '🟡 ' + tx['risk_medium'],
            'example': '$1 → $1 → $2 → $3 → $5 → $8'
        },
    }
    s = strategies.get(strategy_name, strategies['fixed'])
    msg = (
        f"╔══════════════════════╗\n"
        f"║  {s['name'][:20]:<20}║\n"
        f"╚══════════════════════╝\n\n"
        f"📝 *{tx['description']}:*\n_{s['desc']}_\n\n"
        f"⚠️ *{tx['risk_level']}:* {s['risk']}\n\n"
        f"💡 *{tx['example']}:*\n`{s['example']}`"
    )
    keyboard = [
        [InlineKeyboardButton(tx['btn_back'], callback_data='strategy')],
        [InlineKeyboardButton(tx['btn_main'], callback_data='main_menu')],
    ]
    await query.edit_message_text(
        msg, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown'
    )

async def show_news(query, context):
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    news = analyzer.get_market_news()
    news_text = "\n\n".join([
        f"📰 *{item['title']}*\n_{item['desc']}_\n🕐 `{item['time']}`"
        for item in news
    ])
    msg = (
        f"╔══════════════════════╗\n"
        f"║  📰 *MARKET NEWS*      ║\n"
        f"╚══════════════════════╝\n\n"
        f"{news_text}"
    )
    keyboard = [[InlineKeyboardButton(tx['btn_back'], callback_data='main_menu')]]
    await query.edit_message_text(
        msg, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown'
    )

async def show_settings(query, context):
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    lang = get_lang(context)
    lang_names = {'ru': '🇷🇺 Русский', 'en': '🇬🇧 English', 'es': '🇪🇸 Español',
                  'fr': '🇫🇷 Français', 'ar': '🇸🇦 العربية', 'it': '🇮🇹 Italiano'}
    msg = (
        f"╔══════════════════════╗\n"
        f"║  ⚙️ *SETTINGS*          ║\n"
        f"╚══════════════════════╝\n\n"
        f"🌐 *{tx['current_lang']}:* {lang_names.get(lang, lang)}\n"
        f"🔔 *{tx['notifications']}:* ✅\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"_{tx['change_lang_hint']}_"
    )
    keyboard = [
        [InlineKeyboardButton("🇷🇺 RU", callback_data='lang_ru'),
         InlineKeyboardButton("🇬🇧 EN", callback_data='lang_en'),
         InlineKeyboardButton("🇪🇸 ES", callback_data='lang_es')],
        [InlineKeyboardButton("🇫🇷 FR", callback_data='lang_fr'),
         InlineKeyboardButton("🇸🇦 AR", callback_data='lang_ar'),
         InlineKeyboardButton("🇮🇹 IT", callback_data='lang_it')],
        [InlineKeyboardButton(tx['btn_back'], callback_data='main_menu')],
    ]
    await query.edit_message_text(
        msg, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown'
    )

async def show_support(query, context):
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    msg = (
        f"╔══════════════════════╗\n"
        f"║  💬 *SUPPORT*          ║\n"
        f"╚══════════════════════╝\n\n"
        f"👨‍💻 *{tx['support_admin']}:* @ClaudeTradeSupport\n\n"
        f"📋 *{tx['faq_title']}:*\n\n"
        f"❓ *{tx['faq_q1']}*\n_{tx['faq_a1']}_\n\n"
        f"❓ *{tx['faq_q2']}*\n_{tx['faq_a2']}_\n\n"
        f"❓ *{tx['faq_q3']}*\n_{tx['faq_a3']}_"
    )
    keyboard = [
        [InlineKeyboardButton("💬 " + tx['contact_admin'], url='https://t.me/ClaudeTradeSupport')],
        [InlineKeyboardButton(tx['btn_back'], callback_data='main_menu')],
    ]
    await query.edit_message_text(
        msg, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown'
    )

async def show_education(query, context):
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    keyboard = [
        [InlineKeyboardButton("📊 " + tx['edu_basics'], callback_data='edu_basics')],
        [InlineKeyboardButton("📉 " + tx['edu_indicators'], callback_data='edu_indicators')],
        [InlineKeyboardButton("🧠 " + tx['edu_psychology'], callback_data='edu_psychology')],
        [InlineKeyboardButton("💰 " + tx['edu_risk'], callback_data='edu_risk')],
        [InlineKeyboardButton(tx['btn_back'], callback_data='main_menu')],
    ]
    msg = (
        f"╔══════════════════════╗\n"
        f"║  🎓 *EDUCATION*        ║\n"
        f"╚══════════════════════╝\n\n"
        f"_{tx['edu_intro']}_"
    )
    await query.edit_message_text(
        msg, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown'
    )

async def show_edu_topic(query, context, topic):
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    topics = {
        'basics': (tx['edu_basics_title'], tx['edu_basics_content']),
        'indicators': (tx['edu_indicators_title'], tx['edu_indicators_content']),
        'psychology': (tx['edu_psychology_title'], tx['edu_psychology_content']),
        'risk': (tx['edu_risk_title'], tx['edu_risk_content']),
    }
    title, content = topics.get(topic, (topic, '...'))
    msg = (
        f"╔══════════════════════╗\n"
        f"║  🎓 *{title[:20]:<20}*║\n"
        f"╚══════════════════════╝\n\n"
        f"{content}"
    )
    keyboard = [
        [InlineKeyboardButton(tx['btn_back'], callback_data='education')],
        [InlineKeyboardButton(tx['btn_main'], callback_data='main_menu')],
    ]
    await query.edit_message_text(
        msg, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown'
    )

async def go_main_menu(query, context):
    tx = TEXTS.get(get_lang(context), TEXTS['ru'])
    await query.edit_message_text(
        tx['main_menu_text'],
        reply_markup=main_menu_keyboard(context),
        parse_mode='Markdown'
    )

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler('start', start)],
        states={
            CHOOSING_LANG: [CallbackQueryHandler(language_selected, pattern='^lang_')],
            MAIN_MENU: [
                CallbackQueryHandler(language_selected, pattern='^lang_'),
                CallbackQueryHandler(button_handler),
                MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message),
            ],
            WAITING_ID: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message),
                CallbackQueryHandler(button_handler),
            ],
        },
        fallbacks=[CommandHandler('start', start)],
    )
    
    app.add_handler(conv_handler)
    app.add_handler(CommandHandler('menu', lambda u, c: u.message.reply_text(
        t('main_menu_text', c), reply_markup=main_menu_keyboard(c), parse_mode='Markdown'
    )))
    
    logger.info("🤖 Claude Trade Bot started!")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    import asyncio
    asyncio.set_event_loop(asyncio.new_event_loop())
    main()
