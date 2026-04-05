TEXTS = {
    'ru': {
        'welcome': (
            "╔══════════════════════╗\n"
            "║  🤖 *CLAUDE TRADE BOT* ║\n"
            "╚══════════════════════╝\n\n"
            "👋 Привет, *{name}*!\n\n"
            "📊 Я ваш персональный торговый ИИ-помощник\n"
            "💹 Анализирую рынок Pocket Option 24/7\n"
            "🎯 Даю точные сигналы для успешной торговли\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "Выберите действие:"
        ),
        'main_menu_text': "🤖 *Claude Trade Bot* — Главное меню\n\nВыберите действие:",
        'btn_signal': '📊 Сигнал',
        'btn_analysis': '📈 Анализ рынка',
        'btn_register': '💎 Регистрация',
        'btn_verify': '🔍 Проверить ID',
        'btn_balance': '💰 Статистика',
        'btn_history': '📋 История',
        'btn_strategy': '📐 Стратегии',
        'btn_news': '📰 Новости',
        'btn_settings': '⚙️ Настройки',
        'btn_support': '💬 Поддержка',
        'btn_education': '🎓 Обучение',
        'btn_back': '◀️ Назад',
        'btn_main': '🏠 Главное меню',
        'btn_new_signal': '🔄 Новый сигнал',
        'choose_asset': "📊 *Выбор актива*\n\nВыберите торговый инструмент для анализа:",
        'choose_timeframe': "⏱ *Выбор таймфрейма*\n\nАктив: `{asset}`\n\nВыберите период анализа:",
        'analyzing': "🔍 Анализирую рынок",
        'asset': 'Актив',
        'timeframe': 'Таймфрейм',
        'direction': 'Направление',
        'buy': 'КУПИТЬ',
        'sell': 'ПРОДАТЬ',
        'confidence': 'Уверенность',
        'indicators': 'Индикаторы',
        'signal_time': 'Время сигнала',
        'date': 'Дата',
        'risk_warning': 'Торговля несёт риски. Инвестируйте только то, что можете позволить потерять.',
        'market_sentiment': 'Настроение рынка',
        'volatility': 'Волатильность',
        'top_pairs': 'Топ пары',
        'market_summary': 'Сводка',
        'register_bonus': 'Получите бонус при регистрации!',
        'reg_step1': 'Перейдите по реферальной ссылке',
        'reg_step2': 'Создайте аккаунт за 1 минуту',
        'reg_step3': 'Пополните счёт от $10',
        'reg_step4': 'Начните торговать с бонусом!',
        'reg_link': 'Ссылка для регистрации',
        'min_deposit': 'Минимальный депозит',
        'demo_account': 'Демо счёт',
        'min_trade': 'Минимальная ставка',
        'open_pocket_option': 'Открыть Pocket Option',
        'enter_id_prompt': "Введите ваш *ID аккаунта* Pocket Option для проверки регистрации:",
        'where_find_id': 'Где найти ID',
        'id_location': 'Профиль → Личные данные → ID аккаунта',
        'id_example': 'Пример ID',
        'verifying': 'Проверяю аккаунт',
        'verified_via_bot': '✅ Зарегистрирован через бота',
        'verified_via_site': '🌐 Зарегистрирован через сайт',
        'status': 'Статус',
        'reg_date': 'Дата регистрации',
        'account_balance': 'Баланс',
        'verification_success': 'Аккаунт успешно верифицирован! Вы можете получать сигналы.',
        'not_registered': 'Аккаунт не найден в системе.',
        'register_first': 'Зарегистрируйтесь по нашей ссылке',
        'use_menu': '👇 Используйте меню для навигации:',
        'total_signals': 'Всего сигналов',
        'win_signals': 'Прибыльных',
        'loss_signals': 'Убыточных',
        'win_rate': 'Процент успеха',
        'best_asset': 'Лучший актив',
        'avg_confidence': 'Средняя уверенность',
        'choose_strategy': 'Выберите торговую стратегию для изучения:',
        'strategy_martingale_desc': 'После каждого проигрыша удваивайте ставку. Высокий риск, высокий потенциал.',
        'strategy_antimartingale_desc': 'Удваивайте ставку после каждого выигрыша, уменьшайте после проигрыша.',
        'strategy_fixed_desc': 'Торгуйте фиксированной суммой. Безопасно и стабильно для новичков.',
        'strategy_fibonacci_desc': 'Используйте числа Фибоначчи для определения размера ставок.',
        'description': 'Описание',
        'risk_level': 'Уровень риска',
        'risk_high': 'Высокий',
        'risk_medium': 'Средний',
        'risk_low': 'Низкий',
        'example': 'Пример последовательности',
        'current_lang': 'Текущий язык',
        'notifications': 'Уведомления',
        'change_lang_hint': 'Нажмите на флаг для смены языка:',
        'support_admin': 'Администратор',
        'faq_title': 'Частые вопросы',
        'faq_q1': 'Как получить сигнал?',
        'faq_a1': 'Нажмите "Сигнал", выберите актив и таймфрейм.',
        'faq_q2': 'Насколько точны сигналы?',
        'faq_a2': 'Средняя точность 75-85%. Всегда управляйте рисками.',
        'faq_q3': 'Как пополнить счёт Pocket Option?',
        'faq_a3': 'Зайдите в профиль → Касса → Пополнить. Мин. $10.',
        'contact_admin': 'Написать администратору',
        'edu_basics': 'Основы трейдинга',
        'edu_indicators': 'Технические индикаторы',
        'edu_psychology': 'Психология трейдера',
        'edu_risk': 'Управление рисками',
        'edu_intro': 'Выберите тему для изучения. Знания — ваше главное оружие!',
        'edu_basics_title': 'Основы',
        'edu_basics_content': (
            "📊 *Базовые понятия:*\n\n"
            "• *Бинарный опцион* — ставка на рост или падение актива\n"
            "• *Call (BUY)* — ставка на рост цены\n"
            "• *Put (SELL)* — ставка на падение цены\n"
            "• *Экспирация* — время истечения сделки\n"
            "• *Выплата* — % прибыли при верном прогнозе (до 95%)\n\n"
            "💡 _Начинайте с демо-счёта!_"
        ),
        'edu_indicators_title': 'Индикаторы',
        'edu_indicators_content': (
            "📉 *Ключевые индикаторы:*\n\n"
            "• *RSI* — сила тренда (30=перепродан, 70=перекуплен)\n"
            "• *MACD* — пересечение скользящих средних\n"
            "• *Bollinger Bands* — волатильность цены\n"
            "• *EMA* — экспоненциальная скользящая средняя\n"
            "• *Stochastic* — momentum индикатор\n\n"
            "💡 _Используйте 2-3 индикатора вместе!_"
        ),
        'edu_psychology_title': 'Психология',
        'edu_psychology_content': (
            "🧠 *Правила трейдера:*\n\n"
            "• Не торгуйте на эмоциях\n"
            "• Придерживайтесь торгового плана\n"
            "• Принимайте убытки как часть системы\n"
            "• Не пытайтесь отыграть потери\n"
            "• Делайте перерывы после 3 убытков подряд\n\n"
            "💡 _Дисциплина важнее стратегии!_"
        ),
        'edu_risk_title': 'Риск-менеджмент',
        'edu_risk_content': (
            "💰 *Правила управления капиталом:*\n\n"
            "• Рискуйте не более 1-3% от депозита\n"
            "• Ставьте стоп-лосс на сессию (макс. 5-6 сделок)\n"
            "• Не вкладывайте больше, чем можете потерять\n"
            "• Фиксируйте прибыль регулярно\n"
            "• Начинайте с минимальных ставок ($1)\n\n"
            "💡 _Сохранить депозит важнее, чем заработать!_"
        ),
    },

    'en': {
        'welcome': (
            "╔══════════════════════╗\n"
            "║  🤖 *CLAUDE TRADE BOT* ║\n"
            "╚══════════════════════╝\n\n"
            "👋 Hello, *{name}*!\n\n"
            "📊 I'm your personal AI trading assistant\n"
            "💹 Analyzing Pocket Option markets 24/7\n"
            "🎯 Providing accurate signals for profitable trading\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "Select an action:"
        ),
        'main_menu_text': "🤖 *Claude Trade Bot* — Main Menu\n\nSelect an action:",
        'btn_signal': '📊 Signal',
        'btn_analysis': '📈 Market Analysis',
        'btn_register': '💎 Register',
        'btn_verify': '🔍 Verify ID',
        'btn_balance': '💰 Statistics',
        'btn_history': '📋 History',
        'btn_strategy': '📐 Strategies',
        'btn_news': '📰 News',
        'btn_settings': '⚙️ Settings',
        'btn_support': '💬 Support',
        'btn_education': '🎓 Education',
        'btn_back': '◀️ Back',
        'btn_main': '🏠 Main Menu',
        'btn_new_signal': '🔄 New Signal',
        'choose_asset': "📊 *Asset Selection*\n\nChoose a trading instrument to analyze:",
        'choose_timeframe': "⏱ *Timeframe Selection*\n\nAsset: `{asset}`\n\nChoose analysis period:",
        'analyzing': "🔍 Analyzing market",
        'asset': 'Asset',
        'timeframe': 'Timeframe',
        'direction': 'Direction',
        'buy': 'BUY',
        'sell': 'SELL',
        'confidence': 'Confidence',
        'indicators': 'Indicators',
        'signal_time': 'Signal Time',
        'date': 'Date',
        'risk_warning': 'Trading involves risk. Only invest what you can afford to lose.',
        'market_sentiment': 'Market Sentiment',
        'volatility': 'Volatility',
        'top_pairs': 'Top Pairs',
        'market_summary': 'Summary',
        'register_bonus': 'Get a bonus when you register!',
        'reg_step1': 'Click the referral link below',
        'reg_step2': 'Create your account in 1 minute',
        'reg_step3': 'Make a deposit from $10',
        'reg_step4': 'Start trading with a bonus!',
        'reg_link': 'Registration link',
        'min_deposit': 'Minimum deposit',
        'demo_account': 'Demo account',
        'min_trade': 'Minimum trade',
        'open_pocket_option': 'Open Pocket Option',
        'enter_id_prompt': "Enter your Pocket Option *Account ID* to verify registration:",
        'where_find_id': 'Where to find ID',
        'id_location': 'Profile → Personal Data → Account ID',
        'id_example': 'Example ID',
        'verifying': 'Verifying account',
        'verified_via_bot': '✅ Registered via bot',
        'verified_via_site': '🌐 Registered via website',
        'status': 'Status',
        'reg_date': 'Registration date',
        'account_balance': 'Balance',
        'verification_success': 'Account successfully verified! You can receive signals.',
        'not_registered': 'Account not found in the system.',
        'register_first': 'Register via our link',
        'use_menu': '👇 Use the menu to navigate:',
        'total_signals': 'Total signals',
        'win_signals': 'Winning',
        'loss_signals': 'Losing',
        'win_rate': 'Win rate',
        'best_asset': 'Best asset',
        'avg_confidence': 'Avg confidence',
        'choose_strategy': 'Choose a trading strategy to learn:',
        'strategy_martingale_desc': 'Double your bet after each loss. High risk, high potential.',
        'strategy_antimartingale_desc': 'Double after each win, reduce after each loss.',
        'strategy_fixed_desc': 'Trade with a fixed amount. Safe and stable for beginners.',
        'strategy_fibonacci_desc': 'Use Fibonacci numbers to determine bet sizes.',
        'description': 'Description',
        'risk_level': 'Risk level',
        'risk_high': 'High',
        'risk_medium': 'Medium',
        'risk_low': 'Low',
        'example': 'Example sequence',
        'current_lang': 'Current language',
        'notifications': 'Notifications',
        'change_lang_hint': 'Tap a flag to change language:',
        'support_admin': 'Administrator',
        'faq_title': 'FAQ',
        'faq_q1': 'How to get a signal?',
        'faq_a1': 'Press "Signal", choose asset and timeframe.',
        'faq_q2': 'How accurate are the signals?',
        'faq_a2': 'Average accuracy 75-85%. Always manage your risks.',
        'faq_q3': 'How to deposit to Pocket Option?',
        'faq_a3': 'Profile → Cashier → Deposit. Min $10.',
        'contact_admin': 'Contact administrator',
        'edu_basics': 'Trading Basics',
        'edu_indicators': 'Technical Indicators',
        'edu_psychology': 'Trader Psychology',
        'edu_risk': 'Risk Management',
        'edu_intro': 'Choose a topic to learn. Knowledge is your main weapon!',
        'edu_basics_title': 'Basics',
        'edu_basics_content': (
            "📊 *Basic Concepts:*\n\n"
            "• *Binary option* — bet on asset rise or fall\n"
            "• *Call (BUY)* — bet on price increase\n"
            "• *Put (SELL)* — bet on price decrease\n"
            "• *Expiry* — trade expiration time\n"
            "• *Payout* — % profit on correct prediction (up to 95%)\n\n"
            "💡 _Start with a demo account!_"
        ),
        'edu_indicators_title': 'Indicators',
        'edu_indicators_content': (
            "📉 *Key Indicators:*\n\n"
            "• *RSI* — trend strength (30=oversold, 70=overbought)\n"
            "• *MACD* — moving average crossover\n"
            "• *Bollinger Bands* — price volatility\n"
            "• *EMA* — exponential moving average\n"
            "• *Stochastic* — momentum indicator\n\n"
            "💡 _Use 2-3 indicators together!_"
        ),
        'edu_psychology_title': 'Psychology',
        'edu_psychology_content': (
            "🧠 *Trader Rules:*\n\n"
            "• Don't trade on emotions\n"
            "• Stick to your trading plan\n"
            "• Accept losses as part of the system\n"
            "• Don't try to chase losses\n"
            "• Take breaks after 3 consecutive losses\n\n"
            "💡 _Discipline beats strategy!_"
        ),
        'edu_risk_title': 'Risk Management',
        'edu_risk_content': (
            "💰 *Capital Management Rules:*\n\n"
            "• Risk no more than 1-3% of deposit\n"
            "• Set session stop-loss (max 5-6 trades)\n"
            "• Never invest more than you can lose\n"
            "• Fix profits regularly\n"
            "• Start with minimum bets ($1)\n\n"
            "💡 _Protecting capital beats making profit!_"
        ),
    },

    'es': {
        'welcome': (
            "╔══════════════════════╗\n"
            "║  🤖 *CLAUDE TRADE BOT* ║\n"
            "╚══════════════════════╝\n\n"
            "👋 ¡Hola, *{name}*!\n\n"
            "📊 Soy tu asistente personal de trading con IA\n"
            "💹 Analizando los mercados de Pocket Option 24/7\n"
            "🎯 Señales precisas para operar con éxito\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "Selecciona una opción:"
        ),
        'main_menu_text': "🤖 *Claude Trade Bot* — Menú Principal\n\nSelecciona una opción:",
        'btn_signal': '📊 Señal', 'btn_analysis': '📈 Análisis', 'btn_register': '💎 Registro',
        'btn_verify': '🔍 Verificar ID', 'btn_balance': '💰 Estadísticas', 'btn_history': '📋 Historial',
        'btn_strategy': '📐 Estrategias', 'btn_news': '📰 Noticias', 'btn_settings': '⚙️ Ajustes',
        'btn_support': '💬 Soporte', 'btn_education': '🎓 Educación', 'btn_back': '◀️ Atrás',
        'btn_main': '🏠 Menú Principal', 'btn_new_signal': '🔄 Nueva Señal',
        'choose_asset': "📊 *Selección de Activo*\n\nElige un instrumento:", 'choose_timeframe': "⏱ *Marco de Tiempo*\n\nActivo: `{asset}`\n\nElige período:", 'analyzing': "🔍 Analizando mercado",
        'asset': 'Activo', 'timeframe': 'Período', 'direction': 'Dirección', 'buy': 'COMPRAR', 'sell': 'VENDER',
        'confidence': 'Confianza', 'indicators': 'Indicadores', 'signal_time': 'Hora señal', 'date': 'Fecha',
        'risk_warning': 'El trading implica riesgos. Solo invierte lo que puedes perder.',
        'market_sentiment': 'Sentimiento', 'volatility': 'Volatilidad', 'top_pairs': 'Pares top', 'market_summary': 'Resumen',
        'register_bonus': '¡Obtén un bono al registrarte!', 'reg_step1': 'Haz clic en el enlace de referido',
        'reg_step2': 'Crea tu cuenta en 1 minuto', 'reg_step3': 'Deposita desde $10', 'reg_step4': '¡Empieza a operar!',
        'reg_link': 'Enlace de registro', 'min_deposit': 'Depósito mínimo', 'demo_account': 'Cuenta demo',
        'min_trade': 'Operación mínima', 'open_pocket_option': 'Abrir Pocket Option',
        'enter_id_prompt': "Ingresa tu *ID de cuenta* de Pocket Option:", 'where_find_id': 'Dónde encontrar ID',
        'id_location': 'Perfil → Datos personales → ID', 'id_example': 'Ejemplo de ID', 'verifying': 'Verificando cuenta',
        'verified_via_bot': '✅ Registrado via bot', 'verified_via_site': '🌐 Registrado via sitio web',
        'status': 'Estado', 'reg_date': 'Fecha de registro', 'account_balance': 'Balance',
        'verification_success': '¡Cuenta verificada exitosamente!', 'not_registered': 'Cuenta no encontrada.',
        'register_first': 'Regístrate con nuestro enlace', 'use_menu': '👇 Usa el menú:',
        'total_signals': 'Señales totales', 'win_signals': 'Ganadoras', 'loss_signals': 'Perdedoras',
        'win_rate': 'Tasa de éxito', 'best_asset': 'Mejor activo', 'avg_confidence': 'Confianza promedio',
        'choose_strategy': 'Elige una estrategia de trading:', 'strategy_martingale_desc': 'Dobla la apuesta tras cada pérdida.',
        'strategy_antimartingale_desc': 'Dobla tras ganar, reduce tras perder.', 'strategy_fixed_desc': 'Opera con monto fijo. Seguro para principiantes.',
        'strategy_fibonacci_desc': 'Usa números de Fibonacci para las apuestas.', 'description': 'Descripción',
        'risk_level': 'Nivel de riesgo', 'risk_high': 'Alto', 'risk_medium': 'Medio', 'risk_low': 'Bajo',
        'example': 'Ejemplo de secuencia', 'current_lang': 'Idioma actual', 'notifications': 'Notificaciones',
        'change_lang_hint': 'Toca una bandera para cambiar idioma:', 'support_admin': 'Administrador',
        'faq_title': 'Preguntas frecuentes', 'faq_q1': '¿Cómo obtener una señal?',
        'faq_a1': 'Presiona "Señal", elige activo y período.', 'faq_q2': '¿Qué tan precisas son las señales?',
        'faq_a2': 'Precisión promedio 75-85%. Siempre gestiona riesgos.', 'faq_q3': '¿Cómo depositar en Pocket Option?',
        'faq_a3': 'Perfil → Caja → Depositar. Mín $10.', 'contact_admin': 'Contactar administrador',
        'edu_basics': 'Bases del Trading', 'edu_indicators': 'Indicadores Técnicos',
        'edu_psychology': 'Psicología del Trader', 'edu_risk': 'Gestión de Riesgos',
        'edu_intro': '¡Elige un tema para aprender!', 'edu_basics_title': 'Bases',
        'edu_basics_content': "📊 *Conceptos Básicos:*\n\n• *Opción binaria* — apuesta a subida o bajada\n• *Call (BUY)* — apuesta a subida\n• *Put (SELL)* — apuesta a bajada\n• *Expiración* — tiempo de la operación\n\n💡 _¡Empieza con cuenta demo!_",
        'edu_indicators_title': 'Indicadores', 'edu_indicators_content': "📉 *Indicadores clave:*\n\n• RSI, MACD, Bandas Bollinger, EMA, Estocástico\n\n💡 _¡Combina 2-3 indicadores!_",
        'edu_psychology_title': 'Psicología', 'edu_psychology_content': "🧠 *Reglas del trader:*\n\n• No operes con emociones\n• Sigue tu plan\n• Acepta las pérdidas\n\n💡 _¡La disciplina supera a la estrategia!_",
        'edu_risk_title': 'Gestión de Riesgos', 'edu_risk_content': "💰 *Reglas de capital:*\n\n• Arriesga máximo 1-3%\n• Establece stop-loss por sesión\n• Comienza con apuestas mínimas ($1)\n\n💡 _¡Proteger capital es lo primero!_",
    },

    'fr': {
        'welcome': (
            "╔══════════════════════╗\n"
            "║  🤖 *CLAUDE TRADE BOT* ║\n"
            "╚══════════════════════╝\n\n"
            "👋 Bonjour, *{name}*!\n\n"
            "📊 Je suis votre assistant IA de trading personnel\n"
            "💹 Analyse des marchés Pocket Option 24/7\n"
            "🎯 Signaux précis pour trader avec succès\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "Choisissez une action:"
        ),
        'main_menu_text': "🤖 *Claude Trade Bot* — Menu Principal\n\nChoisissez une action:",
        'btn_signal': '📊 Signal', 'btn_analysis': '📈 Analyse', 'btn_register': '💎 Inscription',
        'btn_verify': '🔍 Vérifier ID', 'btn_balance': '💰 Statistiques', 'btn_history': '📋 Historique',
        'btn_strategy': '📐 Stratégies', 'btn_news': '📰 Actualités', 'btn_settings': '⚙️ Paramètres',
        'btn_support': '💬 Support', 'btn_education': '🎓 Formation', 'btn_back': '◀️ Retour',
        'btn_main': '🏠 Menu Principal', 'btn_new_signal': '🔄 Nouveau Signal',
        'choose_asset': "📊 *Choix d'Actif*\n\nChoisissez un instrument:", 'choose_timeframe': "⏱ *Période*\n\nActif: `{asset}`\n\nChoisissez la période:", 'analyzing': "🔍 Analyse du marché",
        'asset': 'Actif', 'timeframe': 'Période', 'direction': 'Direction', 'buy': 'ACHETER', 'sell': 'VENDRE',
        'confidence': 'Confiance', 'indicators': 'Indicateurs', 'signal_time': 'Heure signal', 'date': 'Date',
        'risk_warning': 'Le trading comporte des risques. N\'investissez que ce que vous pouvez perdre.',
        'market_sentiment': 'Sentiment', 'volatility': 'Volatilité', 'top_pairs': 'Meilleures paires', 'market_summary': 'Résumé',
        'register_bonus': 'Obtenez un bonus à l\'inscription!', 'reg_step1': 'Cliquez sur le lien de parrainage',
        'reg_step2': 'Créez votre compte en 1 minute', 'reg_step3': 'Déposez à partir de $10', 'reg_step4': 'Commencez à trader!',
        'reg_link': 'Lien d\'inscription', 'min_deposit': 'Dépôt minimum', 'demo_account': 'Compte démo',
        'min_trade': 'Trade minimum', 'open_pocket_option': 'Ouvrir Pocket Option',
        'enter_id_prompt': "Entrez votre *ID de compte* Pocket Option:", 'where_find_id': 'Où trouver l\'ID',
        'id_location': 'Profil → Données personnelles → ID', 'id_example': 'Exemple d\'ID', 'verifying': 'Vérification du compte',
        'verified_via_bot': '✅ Inscrit via le bot', 'verified_via_site': '🌐 Inscrit via le site',
        'status': 'Statut', 'reg_date': 'Date d\'inscription', 'account_balance': 'Solde',
        'verification_success': 'Compte vérifié avec succès!', 'not_registered': 'Compte non trouvé.',
        'register_first': 'Inscrivez-vous via notre lien', 'use_menu': '👇 Utilisez le menu:',
        'total_signals': 'Signaux totaux', 'win_signals': 'Gagnants', 'loss_signals': 'Perdants',
        'win_rate': 'Taux de réussite', 'best_asset': 'Meilleur actif', 'avg_confidence': 'Confiance moyenne',
        'choose_strategy': 'Choisissez une stratégie:', 'strategy_martingale_desc': 'Doublez la mise après chaque perte.',
        'strategy_antimartingale_desc': 'Doublez après chaque gain, réduisez après une perte.', 'strategy_fixed_desc': 'Tradez avec un montant fixe. Sûr pour les débutants.',
        'strategy_fibonacci_desc': 'Utilisez les nombres de Fibonacci.', 'description': 'Description',
        'risk_level': 'Niveau de risque', 'risk_high': 'Élevé', 'risk_medium': 'Moyen', 'risk_low': 'Faible',
        'example': 'Exemple de séquence', 'current_lang': 'Langue actuelle', 'notifications': 'Notifications',
        'change_lang_hint': 'Appuyez sur un drapeau pour changer la langue:', 'support_admin': 'Administrateur',
        'faq_title': 'FAQ', 'faq_q1': 'Comment obtenir un signal?', 'faq_a1': 'Appuyez sur "Signal", choisissez actif et période.',
        'faq_q2': 'Quelle est la précision des signaux?', 'faq_a2': 'Précision moyenne 75-85%. Gérez toujours vos risques.',
        'faq_q3': 'Comment déposer sur Pocket Option?', 'faq_a3': 'Profil → Caisse → Dépôt. Min $10.',
        'contact_admin': 'Contacter l\'administrateur',
        'edu_basics': 'Bases du Trading', 'edu_indicators': 'Indicateurs Techniques',
        'edu_psychology': 'Psychologie du Trader', 'edu_risk': 'Gestion des Risques',
        'edu_intro': 'Choisissez un sujet à apprendre!', 'edu_basics_title': 'Bases',
        'edu_basics_content': "📊 *Concepts de base:*\n\n• Option binaire, Call/Put, Expiration\n\n💡 _Commencez avec un compte démo!_",
        'edu_indicators_title': 'Indicateurs', 'edu_indicators_content': "📉 *Indicateurs clés:*\n\n• RSI, MACD, Bandes Bollinger, EMA\n\n💡 _Combinez 2-3 indicateurs!_",
        'edu_psychology_title': 'Psychologie', 'edu_psychology_content': "🧠 *Règles du trader:*\n\n• Ne tradez pas sous le coup des émotions\n• Respectez votre plan\n\n💡 _La discipline prime sur la stratégie!_",
        'edu_risk_title': 'Gestion des Risques', 'edu_risk_content': "💰 *Règles de capital:*\n\n• Risquez max 1-3%\n• Définissez un stop-loss par session\n\n💡 _Protéger le capital d'abord!_",
    },

    'ar': {
        'welcome': (
            "╔══════════════════════╗\n"
            "║  🤖 *CLAUDE TRADE BOT* ║\n"
            "╚══════════════════════╝\n\n"
            "👋 مرحباً، *{name}*!\n\n"
            "📊 أنا مساعد التداول الذكي الشخصي\n"
            "💹 تحليل أسواق Pocket Option على مدار الساعة\n"
            "🎯 إشارات دقيقة للتداول الناجح\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "اختر إجراءً:"
        ),
        'main_menu_text': "🤖 *Claude Trade Bot* — القائمة الرئيسية\n\nاختر إجراءً:",
        'btn_signal': '📊 إشارة', 'btn_analysis': '📈 تحليل', 'btn_register': '💎 تسجيل',
        'btn_verify': '🔍 تحقق من ID', 'btn_balance': '💰 إحصائيات', 'btn_history': '📋 السجل',
        'btn_strategy': '📐 استراتيجيات', 'btn_news': '📰 أخبار', 'btn_settings': '⚙️ إعدادات',
        'btn_support': '💬 دعم', 'btn_education': '🎓 تعليم', 'btn_back': '◀️ رجوع',
        'btn_main': '🏠 القائمة الرئيسية', 'btn_new_signal': '🔄 إشارة جديدة',
        'choose_asset': "📊 *اختيار الأصل*\n\nاختر أداة تداول:", 'choose_timeframe': "⏱ *الإطار الزمني*\n\nالأصل: `{asset}`\n\nاختر الفترة:", 'analyzing': "🔍 تحليل السوق",
        'asset': 'الأصل', 'timeframe': 'الإطار الزمني', 'direction': 'الاتجاه', 'buy': 'شراء', 'sell': 'بيع',
        'confidence': 'الثقة', 'indicators': 'المؤشرات', 'signal_time': 'وقت الإشارة', 'date': 'التاريخ',
        'risk_warning': 'التداول ينطوي على مخاطر. استثمر فقط ما يمكنك تحمل خسارته.',
        'market_sentiment': 'مزاج السوق', 'volatility': 'التقلب', 'top_pairs': 'أفضل الأزواج', 'market_summary': 'ملخص',
        'register_bonus': 'احصل على مكافأة عند التسجيل!', 'reg_step1': 'انقر على رابط الإحالة',
        'reg_step2': 'أنشئ حسابك في دقيقة', 'reg_step3': 'أودع من $10', 'reg_step4': 'ابدأ التداول!',
        'reg_link': 'رابط التسجيل', 'min_deposit': 'الحد الأدنى للإيداع', 'demo_account': 'حساب تجريبي',
        'min_trade': 'الحد الأدنى للصفقة', 'open_pocket_option': 'افتح Pocket Option',
        'enter_id_prompt': "أدخل *معرف حسابك* في Pocket Option للتحقق:", 'where_find_id': 'أين تجد الـ ID',
        'id_location': 'الملف الشخصي → البيانات الشخصية → معرف الحساب', 'id_example': 'مثال على الـ ID', 'verifying': 'جاري التحقق',
        'verified_via_bot': '✅ مسجل عبر البوت', 'verified_via_site': '🌐 مسجل عبر الموقع',
        'status': 'الحالة', 'reg_date': 'تاريخ التسجيل', 'account_balance': 'الرصيد',
        'verification_success': 'تم التحقق من الحساب بنجاح!', 'not_registered': 'الحساب غير موجود.',
        'register_first': 'سجل عبر رابطنا', 'use_menu': '👇 استخدم القائمة:',
        'total_signals': 'إجمالي الإشارات', 'win_signals': 'رابحة', 'loss_signals': 'خاسرة',
        'win_rate': 'معدل الفوز', 'best_asset': 'أفضل أصل', 'avg_confidence': 'متوسط الثقة',
        'choose_strategy': 'اختر استراتيجية تداول:', 'strategy_martingale_desc': 'ضاعف الرهان بعد كل خسارة.',
        'strategy_antimartingale_desc': 'ضاعف بعد الفوز، قلل بعد الخسارة.', 'strategy_fixed_desc': 'تداول بمبلغ ثابت. آمن للمبتدئين.',
        'strategy_fibonacci_desc': 'استخدم أرقام فيبوناتشي.', 'description': 'الوصف',
        'risk_level': 'مستوى المخاطرة', 'risk_high': 'مرتفع', 'risk_medium': 'متوسط', 'risk_low': 'منخفض',
        'example': 'مثال على التسلسل', 'current_lang': 'اللغة الحالية', 'notifications': 'الإشعارات',
        'change_lang_hint': 'اضغط على العلم لتغيير اللغة:', 'support_admin': 'المشرف',
        'faq_title': 'الأسئلة الشائعة', 'faq_q1': 'كيف أحصل على إشارة?', 'faq_a1': 'اضغط "إشارة"، اختر الأصل والإطار الزمني.',
        'faq_q2': 'ما دقة الإشارات?', 'faq_a2': 'دقة متوسطة 75-85%. دائماً أدر مخاطرك.',
        'faq_q3': 'كيف أودع في Pocket Option?', 'faq_a3': 'الملف الشخصي → الخزينة → إيداع. الحد الأدنى $10.',
        'contact_admin': 'تواصل مع المشرف',
        'edu_basics': 'أساسيات التداول', 'edu_indicators': 'المؤشرات الفنية',
        'edu_psychology': 'علم نفس المتداول', 'edu_risk': 'إدارة المخاطر',
        'edu_intro': 'اختر موضوعاً للتعلم!', 'edu_basics_title': 'الأساسيات',
        'edu_basics_content': "📊 *المفاهيم الأساسية:*\n\n• الخيار الثنائي، شراء/بيع، الانتهاء\n\n💡 _ابدأ بالحساب التجريبي!_",
        'edu_indicators_title': 'المؤشرات', 'edu_indicators_content': "📉 *المؤشرات الرئيسية:*\n\n• RSI, MACD, بولينجر, EMA\n\n💡 _استخدم 2-3 مؤشرات معاً!_",
        'edu_psychology_title': 'علم النفس', 'edu_psychology_content': "🧠 *قواعد المتداول:*\n\n• لا تتداول بعاطفة\n• التزم بخطتك\n\n💡 _الانضباط أهم من الاستراتيجية!_",
        'edu_risk_title': 'إدارة المخاطر', 'edu_risk_content': "💰 *قواعد رأس المال:*\n\n• خاطر بأقصى 1-3%\n• ابدأ بالحد الأدنى ($1)\n\n💡 _حماية رأس المال أولاً!_",
    },

    'it': {
        'welcome': (
            "╔══════════════════════╗\n"
            "║  🤖 *CLAUDE TRADE BOT* ║\n"
            "╚══════════════════════╝\n\n"
            "👋 Ciao, *{name}*!\n\n"
            "📊 Sono il tuo assistente AI personale per il trading\n"
            "💹 Analisi dei mercati Pocket Option 24/7\n"
            "🎯 Segnali precisi per il trading di successo\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "Seleziona un'azione:"
        ),
        'main_menu_text': "🤖 *Claude Trade Bot* — Menu Principale\n\nSeleziona un'azione:",
        'btn_signal': '📊 Segnale', 'btn_analysis': '📈 Analisi', 'btn_register': '💎 Registrati',
        'btn_verify': '🔍 Verifica ID', 'btn_balance': '💰 Statistiche', 'btn_history': '📋 Storico',
        'btn_strategy': '📐 Strategie', 'btn_news': '📰 Notizie', 'btn_settings': '⚙️ Impostazioni',
        'btn_support': '💬 Supporto', 'btn_education': '🎓 Formazione', 'btn_back': '◀️ Indietro',
        'btn_main': '🏠 Menu Principale', 'btn_new_signal': '🔄 Nuovo Segnale',
        'choose_asset': "📊 *Selezione Asset*\n\nScegli uno strumento:", 'choose_timeframe': "⏱ *Periodo*\n\nAsset: `{asset}`\n\nScegli il periodo:", 'analyzing': "🔍 Analisi del mercato",
        'asset': 'Asset', 'timeframe': 'Periodo', 'direction': 'Direzione', 'buy': 'ACQUISTA', 'sell': 'VENDI',
        'confidence': 'Confidenza', 'indicators': 'Indicatori', 'signal_time': 'Ora segnale', 'date': 'Data',
        'risk_warning': 'Il trading comporta rischi. Investi solo ciò che puoi permetterti di perdere.',
        'market_sentiment': 'Sentiment', 'volatility': 'Volatilità', 'top_pairs': 'Coppie top', 'market_summary': 'Riepilogo',
        'register_bonus': 'Ottieni un bonus alla registrazione!', 'reg_step1': 'Clicca sul link referral',
        'reg_step2': 'Crea il tuo account in 1 minuto', 'reg_step3': 'Deposita da $10', 'reg_step4': 'Inizia a fare trading!',
        'reg_link': 'Link di registrazione', 'min_deposit': 'Deposito minimo', 'demo_account': 'Conto demo',
        'min_trade': 'Trade minimo', 'open_pocket_option': 'Apri Pocket Option',
        'enter_id_prompt': "Inserisci il tuo *ID account* di Pocket Option:", 'where_find_id': 'Dove trovare l\'ID',
        'id_location': 'Profilo → Dati personali → ID account', 'id_example': 'Esempio ID', 'verifying': 'Verifica account',
        'verified_via_bot': '✅ Registrato tramite bot', 'verified_via_site': '🌐 Registrato tramite sito',
        'status': 'Stato', 'reg_date': 'Data di registrazione', 'account_balance': 'Saldo',
        'verification_success': 'Account verificato con successo!', 'not_registered': 'Account non trovato.',
        'register_first': 'Registrati tramite il nostro link', 'use_menu': '👇 Usa il menu:',
        'total_signals': 'Segnali totali', 'win_signals': 'Vincenti', 'loss_signals': 'Perdenti',
        'win_rate': 'Tasso di successo', 'best_asset': 'Miglior asset', 'avg_confidence': 'Confidenza media',
        'choose_strategy': 'Scegli una strategia di trading:', 'strategy_martingale_desc': 'Raddoppia la puntata dopo ogni perdita.',
        'strategy_antimartingale_desc': 'Raddoppia dopo ogni vincita, riduci dopo la perdita.', 'strategy_fixed_desc': 'Fai trading con importo fisso. Sicuro per principianti.',
        'strategy_fibonacci_desc': 'Usa i numeri di Fibonacci.', 'description': 'Descrizione',
        'risk_level': 'Livello di rischio', 'risk_high': 'Alto', 'risk_medium': 'Medio', 'risk_low': 'Basso',
        'example': 'Esempio di sequenza', 'current_lang': 'Lingua corrente', 'notifications': 'Notifiche',
        'change_lang_hint': 'Tocca una bandiera per cambiare lingua:', 'support_admin': 'Amministratore',
        'faq_title': 'Domande frequenti', 'faq_q1': 'Come ottenere un segnale?', 'faq_a1': 'Premi "Segnale", scegli asset e periodo.',
        'faq_q2': 'Quanto sono accurati i segnali?', 'faq_a2': 'Accuratezza media 75-85%. Gestisci sempre i rischi.',
        'faq_q3': 'Come depositare su Pocket Option?', 'faq_a3': 'Profilo → Cassa → Deposita. Min $10.',
        'contact_admin': 'Contatta l\'amministratore',
        'edu_basics': 'Basi del Trading', 'edu_indicators': 'Indicatori Tecnici',
        'edu_psychology': 'Psicologia del Trader', 'edu_risk': 'Gestione del Rischio',
        'edu_intro': 'Scegli un argomento da imparare!', 'edu_basics_title': 'Basi',
        'edu_basics_content': "📊 *Concetti base:*\n\n• Opzione binaria, Call/Put, Scadenza\n\n💡 _Inizia con un conto demo!_",
        'edu_indicators_title': 'Indicatori', 'edu_indicators_content': "📉 *Indicatori chiave:*\n\n• RSI, MACD, Bande di Bollinger, EMA\n\n💡 _Usa 2-3 indicatori insieme!_",
        'edu_psychology_title': 'Psicologia', 'edu_psychology_content': "🧠 *Regole del trader:*\n\n• Non fare trading con le emozioni\n• Rispetta il tuo piano\n\n💡 _La disciplina supera la strategia!_",
        'edu_risk_title': 'Gestione Rischio', 'edu_risk_content': "💰 *Regole sul capitale:*\n\n• Rischia max 1-3%\n• Inizia con puntate minime ($1)\n\n💡 _Prima proteggi il capitale!_",
    },
}
