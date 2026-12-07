"""مولّد تلقائياً — مكتبة mozrunner لـ APL.

مكتبة mozrunner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mozrunner، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOZRUNNER_FUNCS = {
    "موزرونير_أساس_بروسير_بلينك_رونتيم_رونير": "mozrunner.base.browser.BlinkRuntimeRunner",
    "موزرونير_أساس_بروسير_بلينك_رونتيم_رونير_تشيك_فور_كراشيس": "mozrunner.base.browser.BlinkRuntimeRunner.check_for_crashes",
    "موزرونير_أساس_بروسير_جيكو_رونتيم_رونير": "mozrunner.base.browser.GeckoRuntimeRunner",
    "موزرونير_أساس_بروسير_جيكو_رونتيم_رونير_بدء": "mozrunner.base.browser.GeckoRuntimeRunner.start",
    "موزرونير_أساس_بروسير_جيكو_رونتيم_رونير_كلينوب": "mozrunner.base.browser.GeckoRuntimeRunner.cleanup",
    "موزرونير_أساس_ديفيك_ديفيك_رونير": "mozrunner.base.device.DeviceRunner",
    "موزرونير_أساس_ديفيك_ديفيك_رونير_إيقاف": "mozrunner.base.device.DeviceRunner.stop",
    "موزرونير_أساس_ديفيك_ديفيك_رونير_انتظار": "mozrunner.base.device.DeviceRunner.wait",
    "موزرونير_أساس_ديفيك_ديفيك_رونير_بدء": "mozrunner.base.device.DeviceRunner.start",
    "موزرونير_أساس_ديفيك_ديفيك_رونير_تشيك_فور_كراشيس": "mozrunner.base.device.DeviceRunner.check_for_crashes",
    "موزرونير_أساس_ديفيك_ديفيك_رونير_عند_اوتبوت": "mozrunner.base.device.DeviceRunner.on_output",
    "موزرونير_أساس_ديفيك_ديفيك_رونير_عند_فينيش": "mozrunner.base.device.DeviceRunner.on_finish",
    "موزرونير_أساس_ديفيك_ديفيك_رونير_عند_مهلة": "mozrunner.base.device.DeviceRunner.on_timeout",
    "موزرونير_أساس_ديفيك_ديفيك_رونير_كلينوب": "mozrunner.base.device.DeviceRunner.cleanup",
    "موزرونير_أساس_ديفيك_فينيك_رونير": "mozrunner.base.device.FennecRunner",
    "موزرونير_أساس_رونير_أساس_رونير": "mozrunner.base.runner.BaseRunner",
    "موزرونير_أساس_رونير_أساس_رونير_إيقاف": "mozrunner.base.runner.BaseRunner.stop",
    "موزرونير_أساس_رونير_أساس_رونير_انتظار": "mozrunner.base.runner.BaseRunner.wait",
    "موزرونير_أساس_رونير_أساس_رونير_بدء": "mozrunner.base.runner.BaseRunner.start",
    "موزرونير_أساس_رونير_أساس_رونير_تشيك_فور_كراشيس": "mozrunner.base.runner.BaseRunner.check_for_crashes",
    "موزرونير_أساس_رونير_أساس_رونير_ريسيت": "mozrunner.base.runner.BaseRunner.reset",
    "موزرونير_أساس_رونير_أساس_رونير_كلينوب": "mozrunner.base.runner.BaseRunner.cleanup",
    "موزرونير_أساس_رونير_أساس_رونير_هل_رونينج": "mozrunner.base.runner.BaseRunner.is_running",
    "موزرونير_ابليكاتيون_افتراضي_كونتيكست": "mozrunner.application.DefaultContext",
    "موزرونير_ابليكاتيون_تشروم_كونتيكست": "mozrunner.application.ChromeContext",
    "موزرونير_ابليكاتيون_تشروميوم_كونتيكست": "mozrunner.application.ChromiumContext",
    "موزرونير_ابليكاتيون_ثونديربيرد_كونتيكست": "mozrunner.application.ThunderbirdContext",
    "موزرونير_ابليكاتيون_جلب_اب_كونتيكست": "mozrunner.application.get_app_context",
    "موزرونير_ابليكاتيون_ريموت_كونتيكست": "mozrunner.application.RemoteContext",
    "موزرونير_ابليكاتيون_ريموت_كونتيكست_إيقاف_ابليكاتيون": "mozrunner.application.RemoteContext.stop_application",
    "موزرونير_ابليكاتيون_ريموت_كونتيكست_وهيتش": "mozrunner.application.RemoteContext.which",
    "موزرونير_ابليكاتيون_فيريفوكس_كونتيكست": "mozrunner.application.FirefoxContext",
    "موزرونير_ابليكاتيون_فينيك_كونتيكست": "mozrunner.application.FennecContext",
    "موزرونير_ابليكاتيون_فينيك_كونتيكست_إيقاف_ابليكاتيون": "mozrunner.application.FennecContext.stop_application",
    "موزرونير_ابليكاتيون_فينيك_كونتيكست_جلب_ديفيك": "mozrunner.application.FennecContext.get_device",
    "موزرونير_ديفيسيس_أساس_بروفيل_إعداد_بارسير": "mozrunner.devices.base.ProfileConfigParser",
    "موزرونير_ديفيسيس_أساس_بروفيل_إعداد_بارسير_اكتب": "mozrunner.devices.base.ProfileConfigParser.write",
    "موزرونير_ديفيسيس_أساس_بروفيل_إعداد_بارسير_وبتيونكسفورم": "mozrunner.devices.base.ProfileConfigParser.optionxform",
    "موزرونير_ديفيسيس_أساس_ديفيك": "mozrunner.devices.base.Device",
    "موزرونير_ديفيسيس_أساس_ديفيك_انتظار_فور_نيت": "mozrunner.devices.base.Device.wait_for_net",
    "موزرونير_ديفيسيس_أساس_ديفيك_باكوب_ملف": "mozrunner.devices.base.Device.backup_file",
    "موزرونير_ديفيسيس_أساس_ديفيك_بول_مينيدومبس": "mozrunner.devices.base.Device.pull_minidumps",
    "موزرونير_ديفيسيس_أساس_ديفيك_ريبوت": "mozrunner.devices.base.Device.reboot",
    "موزرونير_ديفيسيس_أساس_ديفيك_سيتوب_بروفيل": "mozrunner.devices.base.Device.setup_profile",
    "موزرونير_ديفيسيس_أساس_ديفيك_كلينوب": "mozrunner.devices.base.Device.cleanup",
    "موزرونير_ديفيسيس_أساس_ديفيك_كونيكت": "mozrunner.devices.base.Device.connect",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_افد_معلومات": "mozrunner.devices.android_device.AvdInfo",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور": "mozrunner.devices.android_device.AndroidEmulator",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_انتظار": "mozrunner.devices.android_device.AndroidEmulator.wait",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_انتظار_فور_بدء": "mozrunner.devices.android_device.AndroidEmulator.wait_for_start",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_بدء": "mozrunner.devices.android_device.AndroidEmulator.start",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_تشيك_افد": "mozrunner.devices.android_device.AndroidEmulator.check_avd",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_تشيك_كومبليتيد": "mozrunner.devices.android_device.AndroidEmulator.check_completed",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_جلب_افد_ديسكريبتيون": "mozrunner.devices.android_device.AndroidEmulator.get_avd_description",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_كلينوب": "mozrunner.devices.android_device.AndroidEmulator.cleanup",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_هل_افيلابل": "mozrunner.devices.android_device.AndroidEmulator.is_available",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_هل_رونينج": "mozrunner.devices.android_device.AndroidEmulator.is_running",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_بريبيند_ادب_دير_إلى_مسار": "mozrunner.devices.android_device.prepend_adb_dir_to_path",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_جرانت_رونتيم_بيرميسيونس": "mozrunner.devices.android_device.grant_runtime_permissions",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_جلب_ادب_مسار": "mozrunner.devices.android_device.get_adb_path",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_جلب_اندرويد_ديفيك": "mozrunner.devices.android_device.get_android_device",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_شغّل_لدب_سيرفير": "mozrunner.devices.android_device.run_lldb_server",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_فيريفي_اندرويد_ديفيك": "mozrunner.devices.android_device.verify_android_device",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_ميتاداتا_فور_اب": "mozrunner.devices.android_device.metadata_for_app",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_ونينستال_ينتينت": "mozrunner.devices.android_device.UninstallIntent",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_ينستال_ينتينت": "mozrunner.devices.android_device.InstallIntent",
    "موزرونير_ديفيسيس_تيلنيتليب_تيست": "mozrunner.devices.telnetlib.test",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت": "mozrunner.devices.telnetlib.Telnet",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_أغلق": "mozrunner.devices.telnetlib.Telnet.close",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_افتح": "mozrunner.devices.telnetlib.Telnet.open",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اقرأ_سب_بيانات": "mozrunner.devices.telnetlib.Telnet.read_sb_data",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اقرأ_سوم": "mozrunner.devices.telnetlib.Telnet.read_some",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اقرأ_فيري_كسول": "mozrunner.devices.telnetlib.Telnet.read_very_lazy",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اقرأ_فيري_يجير": "mozrunner.devices.telnetlib.Telnet.read_very_eager",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اقرأ_كسول": "mozrunner.devices.telnetlib.Telnet.read_lazy",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اقرأ_كل": "mozrunner.devices.telnetlib.Telnet.read_all",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اقرأ_ونتيل": "mozrunner.devices.telnetlib.Telnet.read_until",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اقرأ_يجير": "mozrunner.devices.telnetlib.Telnet.read_eager",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اكتب": "mozrunner.devices.telnetlib.Telnet.write",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_بروسيس_راوق": "mozrunner.devices.telnetlib.Telnet.process_rawq",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_جلب_سوكيت": "mozrunner.devices.telnetlib.Telnet.get_socket",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_راوق_جيتشار": "mozrunner.devices.telnetlib.Telnet.rawq_getchar",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_سوك_افيل": "mozrunner.devices.telnetlib.Telnet.sock_avail",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_ضبط_خيار_نيجوتياتيون_رد_نداء": "mozrunner.devices.telnetlib.Telnet.set_option_negotiation_callback",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_ضبط_ديبوجليفيل": "mozrunner.devices.telnetlib.Telnet.set_debuglevel",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_فيل_راوق": "mozrunner.devices.telnetlib.Telnet.fill_rawq",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_فيلينو": "mozrunner.devices.telnetlib.Telnet.fileno",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_ليستينير": "mozrunner.devices.telnetlib.Telnet.listener",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_مت_ينتيراكت": "mozrunner.devices.telnetlib.Telnet.mt_interact",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_مسج": "mozrunner.devices.telnetlib.Telnet.msg",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_يكسبيكت": "mozrunner.devices.telnetlib.Telnet.expect",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_ينتيراكت": "mozrunner.devices.telnetlib.Telnet.interact",
    "موزرونير_ديفيسيس_هوست_وتيلس_جلب_هوست_بلاتفورم": "mozrunner.devices.host_utils.get_host_platform",
    "موزرونير_ديفيسيس_هوست_وتيلس_ينسور_هوست_وتيلس": "mozrunner.devices.host_utils.ensure_host_utils",
    "موزرونير_ديفيسيس_يمولاتور_SD_كارد": "mozrunner.devices.emulator.SDCard",
    "موزرونير_ديفيسيس_يمولاتور_SD_كارد_إنشاء_سدكارد": "mozrunner.devices.emulator.SDCard.create_sdcard",
    "موزرونير_ديفيسيس_يمولاتور_أساس_يمولاتور": "mozrunner.devices.emulator.BaseEmulator",
    "موزرونير_ديفيسيس_يمولاتور_أساس_يمولاتور_بدء": "mozrunner.devices.emulator.BaseEmulator.start",
    "موزرونير_ديفيسيس_يمولاتور_أساس_يمولاتور_كلينوب": "mozrunner.devices.emulator.BaseEmulator.cleanup",
    "موزرونير_ديفيسيس_يمولاتور_أساس_يمولاتور_كونيكت": "mozrunner.devices.emulator.BaseEmulator.connect",
    "موزرونير_ديفيسيس_يمولاتور_ارتش_كونتيكست": "mozrunner.devices.emulator.ArchContext",
    "موزرونير_ديفيسيس_يمولاتور_باتيري_يمولاتور_باتيري": "mozrunner.devices.emulator_battery.EmulatorBattery",
    "موزرونير_ديفيسيس_يمولاتور_باتيري_يمولاتور_باتيري_جلب_تشارجينج": "mozrunner.devices.emulator_battery.EmulatorBattery.get_charging",
    "موزرونير_ديفيسيس_يمولاتور_باتيري_يمولاتور_باتيري_جلب_حالة": "mozrunner.devices.emulator_battery.EmulatorBattery.get_state",
    "موزرونير_ديفيسيس_يمولاتور_باتيري_يمولاتور_باتيري_جلب_ليفيل": "mozrunner.devices.emulator_battery.EmulatorBattery.get_level",
    "موزرونير_ديفيسيس_يمولاتور_باتيري_يمولاتور_باتيري_ضبط_تشارجينج": "mozrunner.devices.emulator_battery.EmulatorBattery.set_charging",
    "موزرونير_ديفيسيس_يمولاتور_باتيري_يمولاتور_باتيري_ضبط_ليفيل": "mozrunner.devices.emulator_battery.EmulatorBattery.set_level",
    "موزرونير_ديفيسيس_يمولاتور_جيو_يمولاتور_جيو": "mozrunner.devices.emulator_geo.EmulatorGeo",
    "موزرونير_ديفيسيس_يمولاتور_جيو_يمولاتور_جيو_ضبط_افتراضي_لوكاتيون": "mozrunner.devices.emulator_geo.EmulatorGeo.set_default_location",
    "موزرونير_ديفيسيس_يمولاتور_جيو_يمولاتور_جيو_ضبط_لوكاتيون": "mozrunner.devices.emulator_geo.EmulatorGeo.set_location",
    "موزرونير_ديفيسيس_يمولاتور_سكرين_يمولاتور_سكرين": "mozrunner.devices.emulator_screen.EmulatorScreen",
    "موزرونير_ديفيسيس_يمولاتور_سكرين_يمولاتور_سكرين_جلب_ورينتاتيون": "mozrunner.devices.emulator_screen.EmulatorScreen.get_orientation",
    "موزرونير_ديفيسيس_يمولاتور_سكرين_يمولاتور_سكرين_ضبط_ورينتاتيون": "mozrunner.devices.emulator_screen.EmulatorScreen.set_orientation",
    "موزرونير_ديفيسيس_يمولاتور_سكرين_يمولاتور_سكرين_ينيتياليز": "mozrunner.devices.emulator_screen.EmulatorScreen.initialize",
    "موزرونير_ديفيسيس_يمولاتور_يمولاتور_AVD": "mozrunner.devices.emulator.EmulatorAVD",
    "موزرونير_ديفيسيس_يمولاتور_يمولاتور_AVD_بدء": "mozrunner.devices.emulator.EmulatorAVD.start",
    "موزرونير_وتيلس_تيست_ينفيرونمينت": "mozrunner.utils.test_environment",
    "موزرونير_وتيلس_جد_ين_مسار": "mozrunner.utils.findInPath",
    "موزرونير_وتيلس_جلب_ستاك_فيكسير_فونكتيون": "mozrunner.utils.get_stack_fixer_function",
    "موزرونير_يرورس_رونير_استثناء": "mozrunner.errors.RunnerException",
    "موزرونير_يرورس_رونير_نوت_ستارتيد_خطأ": "mozrunner.errors.RunnerNotStartedError",
    "موزرونير_يرورس_مهلة_استثناء": "mozrunner.errors.TimeoutException",
}

MOZRUNNER_CONSTS = {
    "موزرونير_ديفيسيس_اندرويد_ديفيك_LLDB_سيرفير_START_كوماندس_سكريبت": "mozrunner.devices.android_device.LLDB_SERVER_START_COMMANDS_SCRIPT",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_LLDB_سيرفير_ينستال_كوماندس_سكريبت": "mozrunner.devices.android_device.LLDB_SERVER_INSTALL_COMMANDS_SCRIPT",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_SHORT_مهلة": "mozrunner.devices.android_device.SHORT_TIMEOUT",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_موزبويلد_PATH": "mozrunner.devices.android_device.MOZBUILD_PATH",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_يمولاتور_AUTH_FILE": "mozrunner.devices.android_device.EMULATOR_AUTH_FILE",
    "موزرونير_ديفيسيس_اندرويد_ديفيك_يمولاتور_HOME_DIR": "mozrunner.devices.android_device.EMULATOR_HOME_DIR",
    "موزرونير_ديفيسيس_تيلنيتليب_AO": "mozrunner.devices.telnetlib.AO",
    "موزرونير_ديفيسيس_تيلنيتليب_AYT": "mozrunner.devices.telnetlib.AYT",
    "موزرونير_ديفيسيس_تيلنيتليب_BM": "mozrunner.devices.telnetlib.BM",
    "موزرونير_ديفيسيس_تيلنيتليب_BRK": "mozrunner.devices.telnetlib.BRK",
    "موزرونير_ديفيسيس_تيلنيتليب_COM_PORT_خيار": "mozrunner.devices.telnetlib.COM_PORT_OPTION",
    "موزرونير_ديفيسيس_تيلنيتليب_DET": "mozrunner.devices.telnetlib.DET",
    "موزرونير_ديفيسيس_تيلنيتليب_DM": "mozrunner.devices.telnetlib.DM",
    "موزرونير_ديفيسيس_تيلنيتليب_DO": "mozrunner.devices.telnetlib.DO",
    "موزرونير_ديفيسيس_تيلنيتليب_DONT": "mozrunner.devices.telnetlib.DONT",
    "موزرونير_ديفيسيس_تيلنيتليب_EC": "mozrunner.devices.telnetlib.EC",
    "موزرونير_ديفيسيس_تيلنيتليب_ECHO": "mozrunner.devices.telnetlib.ECHO",
    "موزرونير_ديفيسيس_تيلنيتليب_EL": "mozrunner.devices.telnetlib.EL",
    "موزرونير_ديفيسيس_تيلنيتليب_EOR": "mozrunner.devices.telnetlib.EOR",
    "موزرونير_ديفيسيس_تيلنيتليب_EXOPL": "mozrunner.devices.telnetlib.EXOPL",
    "موزرونير_ديفيسيس_تيلنيتليب_GA": "mozrunner.devices.telnetlib.GA",
    "موزرونير_ديفيسيس_تيلنيتليب_IAC": "mozrunner.devices.telnetlib.IAC",
    "موزرونير_ديفيسيس_تيلنيتليب_IP": "mozrunner.devices.telnetlib.IP",
    "موزرونير_ديفيسيس_تيلنيتليب_LFLOW": "mozrunner.devices.telnetlib.LFLOW",
    "موزرونير_ديفيسيس_تيلنيتليب_NAMS": "mozrunner.devices.telnetlib.NAMS",
    "موزرونير_ديفيسيس_تيلنيتليب_NAOL": "mozrunner.devices.telnetlib.NAOL",
    "موزرونير_ديفيسيس_تيلنيتليب_NAOP": "mozrunner.devices.telnetlib.NAOP",
    "موزرونير_ديفيسيس_تيلنيتليب_NAWS": "mozrunner.devices.telnetlib.NAWS",
    "موزرونير_ديفيسيس_تيلنيتليب_NEW_ينفيرون": "mozrunner.devices.telnetlib.NEW_ENVIRON",
    "موزرونير_ديفيسيس_تيلنيتليب_NOOPT": "mozrunner.devices.telnetlib.NOOPT",
    "موزرونير_ديفيسيس_تيلنيتليب_NOP": "mozrunner.devices.telnetlib.NOP",
    "موزرونير_ديفيسيس_تيلنيتليب_OLD_ينفيرون": "mozrunner.devices.telnetlib.OLD_ENVIRON",
    "موزرونير_ديفيسيس_تيلنيتليب_RCP": "mozrunner.devices.telnetlib.RCP",
    "موزرونير_ديفيسيس_تيلنيتليب_RCTE": "mozrunner.devices.telnetlib.RCTE",
    "موزرونير_ديفيسيس_تيلنيتليب_RSP": "mozrunner.devices.telnetlib.RSP",
    "موزرونير_ديفيسيس_تيلنيتليب_SB": "mozrunner.devices.telnetlib.SB",
    "موزرونير_ديفيسيس_تيلنيتليب_SE": "mozrunner.devices.telnetlib.SE",
    "موزرونير_ديفيسيس_تيلنيتليب_SEND_URL": "mozrunner.devices.telnetlib.SEND_URL",
    "موزرونير_ديفيسيس_تيلنيتليب_SGA": "mozrunner.devices.telnetlib.SGA",
    "موزرونير_ديفيسيس_تيلنيتليب_SSPI_LOGON": "mozrunner.devices.telnetlib.SSPI_LOGON",
    "موزرونير_ديفيسيس_تيلنيتليب_TLS": "mozrunner.devices.telnetlib.TLS",
    "موزرونير_ديفيسيس_تيلنيتليب_TM": "mozrunner.devices.telnetlib.TM",
    "موزرونير_ديفيسيس_تيلنيتليب_TTYPE": "mozrunner.devices.telnetlib.TTYPE",
    "موزرونير_ديفيسيس_تيلنيتليب_TUID": "mozrunner.devices.telnetlib.TUID",
    "موزرونير_ديفيسيس_تيلنيتليب_WILL": "mozrunner.devices.telnetlib.WILL",
    "موزرونير_ديفيسيس_تيلنيتليب_WONT": "mozrunner.devices.telnetlib.WONT",
    "موزرونير_ديفيسيس_تيلنيتليب_X3PAD": "mozrunner.devices.telnetlib.X3PAD",
    "موزرونير_ديفيسيس_تيلنيتليب_XAUTH": "mozrunner.devices.telnetlib.XAUTH",
    "موزرونير_ديفيسيس_تيلنيتليب_اوتمرك": "mozrunner.devices.telnetlib.OUTMRK",
    "موزرونير_ديفيسيس_تيلنيتليب_اوثينتيكاتيون": "mozrunner.devices.telnetlib.AUTHENTICATION",
    "موزرونير_ديفيسيس_تيلنيتليب_براجما_LOGON": "mozrunner.devices.telnetlib.PRAGMA_LOGON",
    "موزرونير_ديفيسيس_تيلنيتليب_براجما_هيرتبيت": "mozrunner.devices.telnetlib.PRAGMA_HEARTBEAT",
    "موزرونير_ديفيسيس_تيلنيتليب_بيناري": "mozrunner.devices.telnetlib.BINARY",
    "موزرونير_ديفيسيس_تيلنيتليب_تسبيد": "mozrunner.devices.telnetlib.TSPEED",
    "موزرونير_ديفيسيس_تيلنيتليب_تشارسيت": "mozrunner.devices.telnetlib.CHARSET",
    "موزرونير_ديفيسيس_تيلنيتليب_تن3270": "mozrunner.devices.telnetlib.TN3270E",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_PORT": "mozrunner.devices.telnetlib.TELNET_PORT",
    "موزرونير_ديفيسيس_تيلنيتليب_تيلوك": "mozrunner.devices.telnetlib.TTYLOC",
    "موزرونير_ديفيسيس_تيلنيتليب_ديبوجليفيل": "mozrunner.devices.telnetlib.DEBUGLEVEL",
    "موزرونير_ديفيسيس_تيلنيتليب_ستاتوس": "mozrunner.devices.telnetlib.STATUS",
    "موزرونير_ديفيسيس_تيلنيتليب_سندلوك": "mozrunner.devices.telnetlib.SNDLOC",
    "موزرونير_ديفيسيس_تيلنيتليب_سوبدوب": "mozrunner.devices.telnetlib.SUPDUP",
    "موزرونير_ديفيسيس_تيلنيتليب_سوبدوباوتبوت": "mozrunner.devices.telnetlib.SUPDUPOUTPUT",
    "موزرونير_ديفيسيس_تيلنيتليب_سوبريس_LOCAL_ECHO": "mozrunner.devices.telnetlib.SUPPRESS_LOCAL_ECHO",
    "موزرونير_ديفيسيس_تيلنيتليب_فت3270ريجيم": "mozrunner.devices.telnetlib.VT3270REGIME",
    "موزرونير_ديفيسيس_تيلنيتليب_فوروارد_X": "mozrunner.devices.telnetlib.FORWARD_X",
    "موزرونير_ديفيسيس_تيلنيتليب_كساسي": "mozrunner.devices.telnetlib.XASCII",
    "موزرونير_ديفيسيس_تيلنيتليب_كسديسبلوك": "mozrunner.devices.telnetlib.XDISPLOC",
    "موزرونير_ديفيسيس_تيلنيتليب_كيرميت": "mozrunner.devices.telnetlib.KERMIT",
    "موزرونير_ديفيسيس_تيلنيتليب_لوجاوت": "mozrunner.devices.telnetlib.LOGOUT",
    "موزرونير_ديفيسيس_تيلنيتليب_لينيمود": "mozrunner.devices.telnetlib.LINEMODE",
    "موزرونير_ديفيسيس_تيلنيتليب_ناوفتد": "mozrunner.devices.telnetlib.NAOVTD",
    "موزرونير_ديفيسيس_تيلنيتليب_ناوفتس": "mozrunner.devices.telnetlib.NAOVTS",
    "موزرونير_ديفيسيس_تيلنيتليب_ناوفد": "mozrunner.devices.telnetlib.NAOFFD",
    "موزرونير_ديفيسيس_تيلنيتليب_ناوكرد": "mozrunner.devices.telnetlib.NAOCRD",
    "موزرونير_ديفيسيس_تيلنيتليب_ناولفد": "mozrunner.devices.telnetlib.NAOLFD",
    "موزرونير_ديفيسيس_تيلنيتليب_ناوهتد": "mozrunner.devices.telnetlib.NAOHTD",
    "موزرونير_ديفيسيس_تيلنيتليب_ناوهتس": "mozrunner.devices.telnetlib.NAOHTS",
    "موزرونير_ديفيسيس_تيلنيتليب_ينكريبت": "mozrunner.devices.telnetlib.ENCRYPT",
    "موزرونير_ديفيسيس_هوست_وتيلس_TRY_URL": "mozrunner.devices.host_utils.TRY_URL",
    "موزرونير_ديفيسيس_هوست_وتيلس_تولتول_PATH": "mozrunner.devices.host_utils.TOOLTOOL_PATH",
    "موزرونير_ديفيسيس_هوست_وتيلس_مانيفيست_PATH": "mozrunner.devices.host_utils.MANIFEST_PATH",
    "موزرونير_ديفيسيس_هوست_وتيلس_موزبويلد_PATH": "mozrunner.devices.host_utils.MOZBUILD_PATH",
    "موزرونير_ديفيسيس_هوست_وتيلس_يمولاتور_HOME_DIR": "mozrunner.devices.host_utils.EMULATOR_HOME_DIR",
    "موزرونير_ديفيسيس_يمولاتور_سكرين_يمولاتور_سكرين_SO_بورتريت_بريماري": "mozrunner.devices.emulator_screen.EmulatorScreen.SO_PORTRAIT_PRIMARY",
    "موزرونير_ديفيسيس_يمولاتور_سكرين_يمولاتور_سكرين_SO_بورتريت_سيكونداري": "mozrunner.devices.emulator_screen.EmulatorScreen.SO_PORTRAIT_SECONDARY",
    "موزرونير_ديفيسيس_يمولاتور_سكرين_يمولاتور_سكرين_SO_لاندسكاب_بريماري": "mozrunner.devices.emulator_screen.EmulatorScreen.SO_LANDSCAPE_PRIMARY",
    "موزرونير_ديفيسيس_يمولاتور_سكرين_يمولاتور_سكرين_SO_لاندسكاب_سيكونداري": "mozrunner.devices.emulator_screen.EmulatorScreen.SO_LANDSCAPE_SECONDARY",
}

IMPORT_MODULES = ['mozrunner', 'mozrunner.application', 'mozrunner.base.browser', 'mozrunner.base.device', 'mozrunner.base.runner', 'mozrunner.cli', 'mozrunner.devices.android_device', 'mozrunner.devices.base', 'mozrunner.devices.emulator', 'mozrunner.devices.emulator_battery', 'mozrunner.devices.emulator_geo', 'mozrunner.devices.emulator_screen', 'mozrunner.devices.host_utils', 'mozrunner.devices.telnetlib', 'mozrunner.errors', 'mozrunner.runners', 'mozrunner.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mozrunner)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOZRUNNER_HELP = [
    "# mozrunner - مكتبة mozrunner للغة APL",
]

_MOZRUNNER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mozrunner_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOZRUNNER_CONSTS:
        return MOZRUNNER_CONSTS[word]
    if word in MOZRUNNER_FUNCS:
        return MOZRUNNER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOZRUNNER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOZRUNNER_TOKEN.sub(_mozrunner_replace, text)
