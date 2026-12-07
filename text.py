TEXTS = {
    # منوی اصلی
    'menu_transactions': '💸 تراکنش‌ها',
    'menu_categories': '🗂️ دسته‌بندی‌ها',
    'menu_budgets': '📊 بودجه‌ها',
    'menu_reports': '📈 گزارش مالی',
    'menu_user_info': '👤 دریافت اطلاعات',
    'menu_help': '❓ راهنما',

    # پیام شروع
    'welcome': (
        '👋 به بات مدیریت مالی شخصی خوش اومدی!\n\n'
        '💰 با این بات می‌تونی درآمدها و هزینه‌هات رو ثبت کنی، '
        'وضعیت مالی‌ات رو بررسی کنی.\n\n'
        '👇 برای شروع، یکی از گزینه‌های منوی زیر رو انتخاب کن.'
    ),

    # بخش تراکنش‌ها
    'transactions_title': 'به بخش تراکنش‌ها خوش آمدی!',
    'transaction_add': 'ثبت تراکنش',
    'transaction_list': 'مشاهده تراکنش‌ها',
    'transaction_edit': 'ویرایش تراکنش',
    'transaction_delete': 'حذف تراکنش',

    # بخش دسته‌بندی‌ها
    'categories_title': 'به بخش دسته‌بندی‌ها خوش آمدی!',
    'category_add': 'افزودن دسته‌بندی',
    'category_list': 'دسته‌بندی‌های من',
    'category_edit': 'ویرایش نام دسته‌بندی',
    'category_delete': 'حذف دسته‌بندی',

    # بخش بودجه‌ها
    'budgets_title': 'به بخش بودجه‌بندی خوش آمدی!',
    'budget_add': 'ثبت بودجه',
    'budget_show': 'مشاهده بودجه‌ها',
    'budget_edit': 'ویرایش بودجه',
    'budget_delete': 'حذف بودجه',

    # بخش گزارش مالی
    'reports_title': 'به بخش گزارش مالی خوش آمدی!',
    'report_overall': 'گزارش کلی',
    'report_monthly': 'گزارش ماهانه',

    # راهنما
    'help_title': '📊 راهنمای بات مدیریت مالی',
    'help_menu': {
        '/start': '👋 شروع کار با بات و نمایش منوی اصلی.',
        '💸 تراکنش‌ها': 'ثبت و مشاهده درآمدها و هزینه‌ها.',
        '📊 بودجه‌ها': 'تعیین بودجه برای مدیریت هزینه‌ها.',
        '🗂️ دسته‌بندی‌ها': 'مدیریت دسته‌بندی‌هایی مانند غذا، خرید و حمل‌ونقل.',
        '📈 گزارش مالی': 'مشاهده مجموع درآمدها، هزینه‌ها و وضعیت مالی.',
        '👤 دریافت اطلاعات': 'مشاهده اطلاعات حساب کاربری خود در بات.',
        '❓ راهنما': 'نمایش راهنمای بات و توضیح امکانات آن.',
    },
    # گزارش مالی---------------------------------------------------------------
    'report_request_registered': 'درخواست ثبت شد',

    'report_overall_title': '📊 گزارش کلی وضعیت مالی شما',

    'report_total_income': '🟢 مجموع درآمدها: {income:,} تومان',
    'report_total_expense': '🔴 مجموع هزینه‌ها: {expense:,} تومان',
    'report_net_income': '💰 خالص درآمد: {net_income:,} تومان',

    'report_category_amount': '📁 {name}: {amount:,} تومان\n',

    # ماه‌های سال
    'month_farvardin': 'فروردین',
    'month_ordibehesht': 'اردیبهشت',
    'month_khordad': 'خرداد',
    'month_tir': 'تیر',
    'month_mordad': 'مرداد',
    'month_shahrivar': 'شهریور',
    'month_mehr': 'مهر',
    'month_aban': 'آبان',
    'month_azar': 'آذر',
    'month_dey': 'دی',
    'month_bahman': 'بهمن',
    'month_esfand': 'اسفند',

    'report_month_prompt': 'لطفاً ماه موردنظرت رو انتخاب کن:',
    'report_no_expenses': 'هزینه‌ای در این ماه ثبت نشده است.',

    'report_monthly_title': '📊 گزارش مالی ماه {month} {year}',

    # بودجه‌ها------------------------------------------------------------------

    'request_registered': 'درخواست ثبت شد',

    'budget_no_categories': 'دسته بندی وجود ندارد که بودجه ای برای ان تعیین کنی',
    'budget_category_prompt': 'لطفاً دسته‌بندی موردنظر رو انتخاب کن',
    'budget_show_month_prompt': 'بودجه کدام ماه میخوای ببینی ؟',

    'budget_not_created': 'هنوز بودجه‌ای ایجاد نکردی.',
    'budget_unknown_category': 'نامشخص',

    'budget_option_label': 'تومان.{amount}-{category}',
    'budget_edit_prompt': 'کدام بودجه را می‌خوای ویرایش کنی؟',
    'budget_delete_prompt': 'کدام بودجه را می‌خوای حذف کنی؟',

    'budget_deleted': 'بودجه با موفقیت حذف شد',
    'budget_edit_amount_prompt': 'لطفاً مبلغ جدید بودجه رو به تومان وارد کن.',
    'budget_amount_updated': 'مبلغ بودجه با موفقیت ویرایش شد.',
    'budget_invalid_number': 'فقط عدد وارد کنید.\nدوباره تلاش کنید',

    'budget_no_month_budgets': 'هنوز هیچ بودجه ای ایجاد نکردی.',
    'budget_month_report_title': '📊 گزارش بودجه ماه {month}\n\n',

    'budget_report_category': '📁 دسته‌بندی: {category}\n',
    'budget_report_amount': '💰 بودجه: {amount:,}\n',
    'budget_report_spent': '💸 هزینه‌شده: {spent:,}\n',
    'budget_report_remaining': '💵 باقی‌مانده: {remaining:,}\n',
    'budget_report_percent': '📊 درصد باقی‌مانده: {percent:.1f}%\n\n',

    'budget_report_warning': '⚠️ هشدار! از بودجه تعیین‌شده عبور کرده‌اید.\n',
    'budget_report_extra_expense': 'مبلغ اضافه‌هزینه: {amount:,} تومان\n\n',

    'budget_amount_category_prompt': 'لطفاً مبلغ بودجه برای {category} رو به تومان وارد کن.',
    'budget_month_prompt': 'بودجه برای کدام ماه باشه؟',

    'budget_past_month_alert': 'امکان ثبت بودجه برای ماه‌های گذشته وجود ندارد.',
    'budget_previous_updated': 'مبلغ بودجه قبلی با موفقیت به‌روزرسانی شد.',
    'budget_created': 'بودجه با موفقیت ایجاد شد.',


    # تراکنش‌ها--------------------------
    'transaction_add_expense': 'ثبت هزینه',
    'transaction_add_income': 'ثبت درامد',
    'transaction_back': 'بازگشت',

    'transaction_expense_prompt': '💰 **ثبت هزینه جدید**\nلطفاً مبلغ هزینه رو به تومان وارد کن:\nمثال:15000000',
    'transaction_income_prompt': '💰 **ثبت درامد جدید**\nلطفاً مبلغ درامد رو به تومان وارد کن:\nمثال:15000000',

    'transaction_empty_list': 'هنوز هیچ تراکنشی ایجاد نکردی.',
    'transaction_list_title': '**تراکنش ها**\n',
    'transaction_type_expense': 'هزینه',
    'transaction_type_income': 'درآمد',

    'transaction_amount_label': '💰 مبلغ: {amount} تومان\n',
    'transaction_type_label': '📌 نوع: {type}\n',
    'transaction_category_label': '🗂 دسته‌بندی: {category}\n',
    'transaction_description_label': '📝 توضیحات: {description}\n',
    'transaction_date_label': '📅 تاریخ: {date}\n',
    'transaction_separator': '━━━━━━━━━━━━━━\n',
    'transaction_total_count': '📌 تعداد کل تراکنش ها: {count}',

    'transaction_no_delete': 'تراکنشی برای حذف وجود ندارد.',
    'transaction_number_label': '🔢 شماره تراکنش: {number}\n',
    'transaction_delete_prompt': 'برای حذف تراکنش مورد نظر شماره تراکنش را وارد کن.\nبرای حذف تمامی تراکنش‌ها پیام (پاک کردن همه) را بنویس.\n{transactions}',
    'transaction_delete_all_command': 'پاک کردن همه',

    'transaction_no_edit': 'تراکنشی برای ویرایش وجود ندارد.',
    'transaction_edit_prompt': 'برای ویرایش تراکنش مورد نظر شماره تراکنش را وارد کن.\n{transactions}',
    'transaction_invalid_input': 'ورودی نامعتبر',
    'transaction_invalid_input_space': 'ورودی نا معتبر',
    'transaction_new_amount_prompt': 'مبلغ جدید را وارد کن',

    'transaction_edit_success': 'تراکنش با موفیت ویرایش شد.',
    'transaction_delete_success': 'تراکنش با موفیت حذف شد.',
    'transaction_delete_all_success': 'نمام تراکنش ها با موفیت حذف شدن.',

    'transaction_empty_amount': 'مبلغ هزینه نمی‌تونه خالی باشه. دوباره وارد کن:',
    'transaction_invalid_number': 'فقط عدد وارد کنید.\nدوباره تلاش کنید',
    'transaction_description_prompt': 'توضیحات تراکنش رو وارد کن:',
    'transaction_no_categories': 'اول دسته بندی مربوط به هزینه را ایجاد کنید',
    'transaction_category_prompt': '🗂️ انتخاب دسته‌بندی \nلطفاً دسته‌بندی مربوط به این هزینه رو انتخاب کن:',

    'transaction_income_success': '✅ درآمد با موفقیت ثبت شد!\n\n💸 مبلغ: {amount} تومان\n📝 توضیحات: {description}\n',
    'transaction_expense_success': '✅ هزینه با موفقیت ثبت شد!\n\n💸 مبلغ: {amount} تومان\n🗂️ دسته‌بندی: {category}\n📝 توضیحات: {description}\n',
    # دسته‌بندی‌ها----------------------------
    'category_add_prompt': '🗂️ نام دسته‌بندی جدید رو وارد کن',
    'category_empty_list': 'هنوز هیچ دسته‌بندی‌ای ایجاد نکردی.',

    'category_list_title': '**دسته بندی ها**\n',
    'category_list_separator_top': '━━━━━━━━━━━━━━\n\n',
    'category_list_separator_bottom': '━━━━━━━━━━━━━━\n',
    'category_total_count': '📌 تعداد کل دسته‌بندی‌ها: {count}',

    'category_no_edit': 'دسته بندی برای ویرایش وجود ندارد',
    'category_edit_prompt': '✏️ ویرایش دسته‌بندی\nکدوم دسته‌بندی رو می‌خوای تغییر بدی؟ یکی رو انتخاب کن:',
    'category_new_name_prompt': 'نام جدیدی که می‌خوای برای این دسته‌بندی ثبت بشه رو وارد کن.',

    'category_no_delete': 'دسته بندی برای حذف وجود ندارد',
    'category_delete_prompt': '🗑 حذف دسته‌بندی\nکدوم دسته‌بندی رو می‌خوای حذف کنی؟🗑 یکی رو انتخاب کن:',
    'category_delete_success': 'دسته بندی {name} با موفقیت حذف شد.',

    'category_edit_empty_name': 'نام دسته‌بندی نمی‌تواند خالی باشد. دوباره وارد کن:',
    'category_add_empty_name': 'نام دسته بندی نمی‌تونه خالی باشه. دوباره وارد کن:',

    'category_duplicate_name': 'دسته «{name}» قبلاً ایجاد شده❗\n\nلطفاً یک نام متفاوت وارد کنید:',
    'category_edit_success': 'نام دسته بندی باموفقیت تغییر یافت.',
    'category_created': 'دسته {name} با موفقیت ایجاد شد ',
    # اطلاعات کاربر-----------------------------------------------------------------
    'user_info_welcome': '👤 به بخش دریافت اطلاعات خوش آمدی!\n\n',
    'user_info_name': '📝 نام: {name}\n',
    'user_info_username': '🔹 نام کاربری: {username}\n',
    'user_info_no_username': ' وجود ندارد',
    'user_info_registration_date': '📅 تاریخ عضویت: {date}',
    'unknown_message': 'متوجه درخواستت نشدم! لطفاً از گزینه‌های منوی ربات استفاده کن. 👇',

}
