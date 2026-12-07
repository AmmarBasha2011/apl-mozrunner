# مكتبة mozrunner للغة APL

مكتبة mozrunner للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mozrunner`.

## التثبيت

```
عمار مكتبة تحميل mozrunner
```

أو من داخل مشروعك:

```apl
استورد mozrunner
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mozrunner`، فلازم تكون متسطبة:

```
pip install mozrunner
```

## الكلمات اللي بتضيفها

**210 عنصراً عربياً** (الدوال: 122، الثوابت: 88).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موزرونير_أساس_بروسير_بلينك_رونتيم_رونير` | `mozrunner.base.browser.BlinkRuntimeRunner` | دالة |
| `موزرونير_أساس_بروسير_بلينك_رونتيم_رونير_تشيك_فور_كراشيس` | `mozrunner.base.browser.BlinkRuntimeRunner.check_for_crashes` | دالة |
| `موزرونير_أساس_بروسير_جيكو_رونتيم_رونير` | `mozrunner.base.browser.GeckoRuntimeRunner` | دالة |
| `موزرونير_أساس_بروسير_جيكو_رونتيم_رونير_بدء` | `mozrunner.base.browser.GeckoRuntimeRunner.start` | دالة |
| `موزرونير_أساس_بروسير_جيكو_رونتيم_رونير_كلينوب` | `mozrunner.base.browser.GeckoRuntimeRunner.cleanup` | دالة |
| `موزرونير_أساس_ديفيك_ديفيك_رونير` | `mozrunner.base.device.DeviceRunner` | دالة |
| `موزرونير_أساس_ديفيك_ديفيك_رونير_إيقاف` | `mozrunner.base.device.DeviceRunner.stop` | دالة |
| `موزرونير_أساس_ديفيك_ديفيك_رونير_انتظار` | `mozrunner.base.device.DeviceRunner.wait` | دالة |
| `موزرونير_أساس_ديفيك_ديفيك_رونير_بدء` | `mozrunner.base.device.DeviceRunner.start` | دالة |
| `موزرونير_أساس_ديفيك_ديفيك_رونير_تشيك_فور_كراشيس` | `mozrunner.base.device.DeviceRunner.check_for_crashes` | دالة |
| `موزرونير_أساس_ديفيك_ديفيك_رونير_عند_اوتبوت` | `mozrunner.base.device.DeviceRunner.on_output` | دالة |
| `موزرونير_أساس_ديفيك_ديفيك_رونير_عند_فينيش` | `mozrunner.base.device.DeviceRunner.on_finish` | دالة |
| `موزرونير_أساس_ديفيك_ديفيك_رونير_عند_مهلة` | `mozrunner.base.device.DeviceRunner.on_timeout` | دالة |
| `موزرونير_أساس_ديفيك_ديفيك_رونير_كلينوب` | `mozrunner.base.device.DeviceRunner.cleanup` | دالة |
| `موزرونير_أساس_ديفيك_فينيك_رونير` | `mozrunner.base.device.FennecRunner` | دالة |
| `موزرونير_أساس_رونير_أساس_رونير` | `mozrunner.base.runner.BaseRunner` | دالة |
| `موزرونير_أساس_رونير_أساس_رونير_إيقاف` | `mozrunner.base.runner.BaseRunner.stop` | دالة |
| `موزرونير_أساس_رونير_أساس_رونير_انتظار` | `mozrunner.base.runner.BaseRunner.wait` | دالة |
| `موزرونير_أساس_رونير_أساس_رونير_بدء` | `mozrunner.base.runner.BaseRunner.start` | دالة |
| `موزرونير_أساس_رونير_أساس_رونير_تشيك_فور_كراشيس` | `mozrunner.base.runner.BaseRunner.check_for_crashes` | دالة |
| `موزرونير_أساس_رونير_أساس_رونير_ريسيت` | `mozrunner.base.runner.BaseRunner.reset` | دالة |
| `موزرونير_أساس_رونير_أساس_رونير_كلينوب` | `mozrunner.base.runner.BaseRunner.cleanup` | دالة |
| `موزرونير_أساس_رونير_أساس_رونير_هل_رونينج` | `mozrunner.base.runner.BaseRunner.is_running` | دالة |
| `موزرونير_ابليكاتيون_افتراضي_كونتيكست` | `mozrunner.application.DefaultContext` | دالة |
| `موزرونير_ابليكاتيون_تشروم_كونتيكست` | `mozrunner.application.ChromeContext` | دالة |
| `موزرونير_ابليكاتيون_تشروميوم_كونتيكست` | `mozrunner.application.ChromiumContext` | دالة |
| `موزرونير_ابليكاتيون_ثونديربيرد_كونتيكست` | `mozrunner.application.ThunderbirdContext` | دالة |
| `موزرونير_ابليكاتيون_جلب_اب_كونتيكست` | `mozrunner.application.get_app_context` | دالة |
| `موزرونير_ابليكاتيون_ريموت_كونتيكست` | `mozrunner.application.RemoteContext` | دالة |
| `موزرونير_ابليكاتيون_ريموت_كونتيكست_إيقاف_ابليكاتيون` | `mozrunner.application.RemoteContext.stop_application` | دالة |
| `موزرونير_ابليكاتيون_ريموت_كونتيكست_وهيتش` | `mozrunner.application.RemoteContext.which` | دالة |
| `موزرونير_ابليكاتيون_فيريفوكس_كونتيكست` | `mozrunner.application.FirefoxContext` | دالة |
| `موزرونير_ابليكاتيون_فينيك_كونتيكست` | `mozrunner.application.FennecContext` | دالة |
| `موزرونير_ابليكاتيون_فينيك_كونتيكست_إيقاف_ابليكاتيون` | `mozrunner.application.FennecContext.stop_application` | دالة |
| `موزرونير_ابليكاتيون_فينيك_كونتيكست_جلب_ديفيك` | `mozrunner.application.FennecContext.get_device` | دالة |
| `موزرونير_ديفيسيس_أساس_بروفيل_إعداد_بارسير` | `mozrunner.devices.base.ProfileConfigParser` | دالة |
| `موزرونير_ديفيسيس_أساس_بروفيل_إعداد_بارسير_اكتب` | `mozrunner.devices.base.ProfileConfigParser.write` | دالة |
| `موزرونير_ديفيسيس_أساس_بروفيل_إعداد_بارسير_وبتيونكسفورم` | `mozrunner.devices.base.ProfileConfigParser.optionxform` | دالة |
| `موزرونير_ديفيسيس_أساس_ديفيك` | `mozrunner.devices.base.Device` | دالة |
| `موزرونير_ديفيسيس_أساس_ديفيك_انتظار_فور_نيت` | `mozrunner.devices.base.Device.wait_for_net` | دالة |
| `موزرونير_ديفيسيس_أساس_ديفيك_باكوب_ملف` | `mozrunner.devices.base.Device.backup_file` | دالة |
| `موزرونير_ديفيسيس_أساس_ديفيك_بول_مينيدومبس` | `mozrunner.devices.base.Device.pull_minidumps` | دالة |
| `موزرونير_ديفيسيس_أساس_ديفيك_ريبوت` | `mozrunner.devices.base.Device.reboot` | دالة |
| `موزرونير_ديفيسيس_أساس_ديفيك_سيتوب_بروفيل` | `mozrunner.devices.base.Device.setup_profile` | دالة |
| `موزرونير_ديفيسيس_أساس_ديفيك_كلينوب` | `mozrunner.devices.base.Device.cleanup` | دالة |
| `موزرونير_ديفيسيس_أساس_ديفيك_كونيكت` | `mozrunner.devices.base.Device.connect` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_افد_معلومات` | `mozrunner.devices.android_device.AvdInfo` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور` | `mozrunner.devices.android_device.AndroidEmulator` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_انتظار` | `mozrunner.devices.android_device.AndroidEmulator.wait` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_انتظار_فور_بدء` | `mozrunner.devices.android_device.AndroidEmulator.wait_for_start` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_بدء` | `mozrunner.devices.android_device.AndroidEmulator.start` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_تشيك_افد` | `mozrunner.devices.android_device.AndroidEmulator.check_avd` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_تشيك_كومبليتيد` | `mozrunner.devices.android_device.AndroidEmulator.check_completed` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_جلب_افد_ديسكريبتيون` | `mozrunner.devices.android_device.AndroidEmulator.get_avd_description` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_كلينوب` | `mozrunner.devices.android_device.AndroidEmulator.cleanup` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_هل_افيلابل` | `mozrunner.devices.android_device.AndroidEmulator.is_available` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_اندرويد_يمولاتور_هل_رونينج` | `mozrunner.devices.android_device.AndroidEmulator.is_running` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_بريبيند_ادب_دير_إلى_مسار` | `mozrunner.devices.android_device.prepend_adb_dir_to_path` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_جرانت_رونتيم_بيرميسيونس` | `mozrunner.devices.android_device.grant_runtime_permissions` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_جلب_ادب_مسار` | `mozrunner.devices.android_device.get_adb_path` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_جلب_اندرويد_ديفيك` | `mozrunner.devices.android_device.get_android_device` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_شغّل_لدب_سيرفير` | `mozrunner.devices.android_device.run_lldb_server` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_فيريفي_اندرويد_ديفيك` | `mozrunner.devices.android_device.verify_android_device` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_ميتاداتا_فور_اب` | `mozrunner.devices.android_device.metadata_for_app` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_ونينستال_ينتينت` | `mozrunner.devices.android_device.UninstallIntent` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_ينستال_ينتينت` | `mozrunner.devices.android_device.InstallIntent` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيست` | `mozrunner.devices.telnetlib.test` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت` | `mozrunner.devices.telnetlib.Telnet` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_أغلق` | `mozrunner.devices.telnetlib.Telnet.close` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_افتح` | `mozrunner.devices.telnetlib.Telnet.open` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اقرأ_سب_بيانات` | `mozrunner.devices.telnetlib.Telnet.read_sb_data` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اقرأ_سوم` | `mozrunner.devices.telnetlib.Telnet.read_some` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اقرأ_فيري_كسول` | `mozrunner.devices.telnetlib.Telnet.read_very_lazy` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اقرأ_فيري_يجير` | `mozrunner.devices.telnetlib.Telnet.read_very_eager` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اقرأ_كسول` | `mozrunner.devices.telnetlib.Telnet.read_lazy` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اقرأ_كل` | `mozrunner.devices.telnetlib.Telnet.read_all` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اقرأ_ونتيل` | `mozrunner.devices.telnetlib.Telnet.read_until` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اقرأ_يجير` | `mozrunner.devices.telnetlib.Telnet.read_eager` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_اكتب` | `mozrunner.devices.telnetlib.Telnet.write` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_بروسيس_راوق` | `mozrunner.devices.telnetlib.Telnet.process_rawq` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_جلب_سوكيت` | `mozrunner.devices.telnetlib.Telnet.get_socket` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_راوق_جيتشار` | `mozrunner.devices.telnetlib.Telnet.rawq_getchar` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_سوك_افيل` | `mozrunner.devices.telnetlib.Telnet.sock_avail` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_ضبط_خيار_نيجوتياتيون_رد_نداء` | `mozrunner.devices.telnetlib.Telnet.set_option_negotiation_callback` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_ضبط_ديبوجليفيل` | `mozrunner.devices.telnetlib.Telnet.set_debuglevel` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_فيل_راوق` | `mozrunner.devices.telnetlib.Telnet.fill_rawq` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_فيلينو` | `mozrunner.devices.telnetlib.Telnet.fileno` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_ليستينير` | `mozrunner.devices.telnetlib.Telnet.listener` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_مت_ينتيراكت` | `mozrunner.devices.telnetlib.Telnet.mt_interact` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_مسج` | `mozrunner.devices.telnetlib.Telnet.msg` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_يكسبيكت` | `mozrunner.devices.telnetlib.Telnet.expect` | دالة |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_ينتيراكت` | `mozrunner.devices.telnetlib.Telnet.interact` | دالة |
| `موزرونير_ديفيسيس_هوست_وتيلس_جلب_هوست_بلاتفورم` | `mozrunner.devices.host_utils.get_host_platform` | دالة |
| `موزرونير_ديفيسيس_هوست_وتيلس_ينسور_هوست_وتيلس` | `mozrunner.devices.host_utils.ensure_host_utils` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_SD_كارد` | `mozrunner.devices.emulator.SDCard` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_SD_كارد_إنشاء_سدكارد` | `mozrunner.devices.emulator.SDCard.create_sdcard` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_أساس_يمولاتور` | `mozrunner.devices.emulator.BaseEmulator` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_أساس_يمولاتور_بدء` | `mozrunner.devices.emulator.BaseEmulator.start` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_أساس_يمولاتور_كلينوب` | `mozrunner.devices.emulator.BaseEmulator.cleanup` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_أساس_يمولاتور_كونيكت` | `mozrunner.devices.emulator.BaseEmulator.connect` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_ارتش_كونتيكست` | `mozrunner.devices.emulator.ArchContext` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_باتيري_يمولاتور_باتيري` | `mozrunner.devices.emulator_battery.EmulatorBattery` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_باتيري_يمولاتور_باتيري_جلب_تشارجينج` | `mozrunner.devices.emulator_battery.EmulatorBattery.get_charging` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_باتيري_يمولاتور_باتيري_جلب_حالة` | `mozrunner.devices.emulator_battery.EmulatorBattery.get_state` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_باتيري_يمولاتور_باتيري_جلب_ليفيل` | `mozrunner.devices.emulator_battery.EmulatorBattery.get_level` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_باتيري_يمولاتور_باتيري_ضبط_تشارجينج` | `mozrunner.devices.emulator_battery.EmulatorBattery.set_charging` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_باتيري_يمولاتور_باتيري_ضبط_ليفيل` | `mozrunner.devices.emulator_battery.EmulatorBattery.set_level` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_جيو_يمولاتور_جيو` | `mozrunner.devices.emulator_geo.EmulatorGeo` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_جيو_يمولاتور_جيو_ضبط_افتراضي_لوكاتيون` | `mozrunner.devices.emulator_geo.EmulatorGeo.set_default_location` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_جيو_يمولاتور_جيو_ضبط_لوكاتيون` | `mozrunner.devices.emulator_geo.EmulatorGeo.set_location` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_سكرين_يمولاتور_سكرين` | `mozrunner.devices.emulator_screen.EmulatorScreen` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_سكرين_يمولاتور_سكرين_جلب_ورينتاتيون` | `mozrunner.devices.emulator_screen.EmulatorScreen.get_orientation` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_سكرين_يمولاتور_سكرين_ضبط_ورينتاتيون` | `mozrunner.devices.emulator_screen.EmulatorScreen.set_orientation` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_سكرين_يمولاتور_سكرين_ينيتياليز` | `mozrunner.devices.emulator_screen.EmulatorScreen.initialize` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_يمولاتور_AVD` | `mozrunner.devices.emulator.EmulatorAVD` | دالة |
| `موزرونير_ديفيسيس_يمولاتور_يمولاتور_AVD_بدء` | `mozrunner.devices.emulator.EmulatorAVD.start` | دالة |
| `موزرونير_وتيلس_تيست_ينفيرونمينت` | `mozrunner.utils.test_environment` | دالة |
| `موزرونير_وتيلس_جد_ين_مسار` | `mozrunner.utils.findInPath` | دالة |
| `موزرونير_وتيلس_جلب_ستاك_فيكسير_فونكتيون` | `mozrunner.utils.get_stack_fixer_function` | دالة |
| `موزرونير_يرورس_رونير_استثناء` | `mozrunner.errors.RunnerException` | دالة |
| `موزرونير_يرورس_رونير_نوت_ستارتيد_خطأ` | `mozrunner.errors.RunnerNotStartedError` | دالة |
| `موزرونير_يرورس_مهلة_استثناء` | `mozrunner.errors.TimeoutException` | دالة |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_LLDB_سيرفير_START_كوماندس_سكريبت` | `mozrunner.devices.android_device.LLDB_SERVER_START_COMMANDS_SCRIPT` | ثابت |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_LLDB_سيرفير_ينستال_كوماندس_سكريبت` | `mozrunner.devices.android_device.LLDB_SERVER_INSTALL_COMMANDS_SCRIPT` | ثابت |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_SHORT_مهلة` | `mozrunner.devices.android_device.SHORT_TIMEOUT` | ثابت |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_موزبويلد_PATH` | `mozrunner.devices.android_device.MOZBUILD_PATH` | ثابت |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_يمولاتور_AUTH_FILE` | `mozrunner.devices.android_device.EMULATOR_AUTH_FILE` | ثابت |
| `موزرونير_ديفيسيس_اندرويد_ديفيك_يمولاتور_HOME_DIR` | `mozrunner.devices.android_device.EMULATOR_HOME_DIR` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_AO` | `mozrunner.devices.telnetlib.AO` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_AYT` | `mozrunner.devices.telnetlib.AYT` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_BM` | `mozrunner.devices.telnetlib.BM` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_BRK` | `mozrunner.devices.telnetlib.BRK` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_COM_PORT_خيار` | `mozrunner.devices.telnetlib.COM_PORT_OPTION` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_DET` | `mozrunner.devices.telnetlib.DET` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_DM` | `mozrunner.devices.telnetlib.DM` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_DO` | `mozrunner.devices.telnetlib.DO` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_DONT` | `mozrunner.devices.telnetlib.DONT` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_EC` | `mozrunner.devices.telnetlib.EC` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_ECHO` | `mozrunner.devices.telnetlib.ECHO` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_EL` | `mozrunner.devices.telnetlib.EL` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_EOR` | `mozrunner.devices.telnetlib.EOR` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_EXOPL` | `mozrunner.devices.telnetlib.EXOPL` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_GA` | `mozrunner.devices.telnetlib.GA` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_IAC` | `mozrunner.devices.telnetlib.IAC` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_IP` | `mozrunner.devices.telnetlib.IP` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_LFLOW` | `mozrunner.devices.telnetlib.LFLOW` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_NAMS` | `mozrunner.devices.telnetlib.NAMS` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_NAOL` | `mozrunner.devices.telnetlib.NAOL` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_NAOP` | `mozrunner.devices.telnetlib.NAOP` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_NAWS` | `mozrunner.devices.telnetlib.NAWS` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_NEW_ينفيرون` | `mozrunner.devices.telnetlib.NEW_ENVIRON` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_NOOPT` | `mozrunner.devices.telnetlib.NOOPT` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_NOP` | `mozrunner.devices.telnetlib.NOP` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_OLD_ينفيرون` | `mozrunner.devices.telnetlib.OLD_ENVIRON` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_RCP` | `mozrunner.devices.telnetlib.RCP` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_RCTE` | `mozrunner.devices.telnetlib.RCTE` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_RSP` | `mozrunner.devices.telnetlib.RSP` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_SB` | `mozrunner.devices.telnetlib.SB` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_SE` | `mozrunner.devices.telnetlib.SE` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_SEND_URL` | `mozrunner.devices.telnetlib.SEND_URL` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_SGA` | `mozrunner.devices.telnetlib.SGA` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_SSPI_LOGON` | `mozrunner.devices.telnetlib.SSPI_LOGON` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_TLS` | `mozrunner.devices.telnetlib.TLS` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_TM` | `mozrunner.devices.telnetlib.TM` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_TTYPE` | `mozrunner.devices.telnetlib.TTYPE` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_TUID` | `mozrunner.devices.telnetlib.TUID` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_WILL` | `mozrunner.devices.telnetlib.WILL` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_WONT` | `mozrunner.devices.telnetlib.WONT` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_X3PAD` | `mozrunner.devices.telnetlib.X3PAD` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_XAUTH` | `mozrunner.devices.telnetlib.XAUTH` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_اوتمرك` | `mozrunner.devices.telnetlib.OUTMRK` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_اوثينتيكاتيون` | `mozrunner.devices.telnetlib.AUTHENTICATION` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_براجما_LOGON` | `mozrunner.devices.telnetlib.PRAGMA_LOGON` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_براجما_هيرتبيت` | `mozrunner.devices.telnetlib.PRAGMA_HEARTBEAT` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_بيناري` | `mozrunner.devices.telnetlib.BINARY` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_تسبيد` | `mozrunner.devices.telnetlib.TSPEED` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_تشارسيت` | `mozrunner.devices.telnetlib.CHARSET` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_تن3270` | `mozrunner.devices.telnetlib.TN3270E` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلنيت_PORT` | `mozrunner.devices.telnetlib.TELNET_PORT` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_تيلوك` | `mozrunner.devices.telnetlib.TTYLOC` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_ديبوجليفيل` | `mozrunner.devices.telnetlib.DEBUGLEVEL` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_ستاتوس` | `mozrunner.devices.telnetlib.STATUS` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_سندلوك` | `mozrunner.devices.telnetlib.SNDLOC` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_سوبدوب` | `mozrunner.devices.telnetlib.SUPDUP` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_سوبدوباوتبوت` | `mozrunner.devices.telnetlib.SUPDUPOUTPUT` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_سوبريس_LOCAL_ECHO` | `mozrunner.devices.telnetlib.SUPPRESS_LOCAL_ECHO` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_فت3270ريجيم` | `mozrunner.devices.telnetlib.VT3270REGIME` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_فوروارد_X` | `mozrunner.devices.telnetlib.FORWARD_X` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_كساسي` | `mozrunner.devices.telnetlib.XASCII` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_كسديسبلوك` | `mozrunner.devices.telnetlib.XDISPLOC` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_كيرميت` | `mozrunner.devices.telnetlib.KERMIT` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_لوجاوت` | `mozrunner.devices.telnetlib.LOGOUT` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_لينيمود` | `mozrunner.devices.telnetlib.LINEMODE` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_ناوفتد` | `mozrunner.devices.telnetlib.NAOVTD` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_ناوفتس` | `mozrunner.devices.telnetlib.NAOVTS` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_ناوفد` | `mozrunner.devices.telnetlib.NAOFFD` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_ناوكرد` | `mozrunner.devices.telnetlib.NAOCRD` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_ناولفد` | `mozrunner.devices.telnetlib.NAOLFD` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_ناوهتد` | `mozrunner.devices.telnetlib.NAOHTD` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_ناوهتس` | `mozrunner.devices.telnetlib.NAOHTS` | ثابت |
| `موزرونير_ديفيسيس_تيلنيتليب_ينكريبت` | `mozrunner.devices.telnetlib.ENCRYPT` | ثابت |
| `موزرونير_ديفيسيس_هوست_وتيلس_TRY_URL` | `mozrunner.devices.host_utils.TRY_URL` | ثابت |
| `موزرونير_ديفيسيس_هوست_وتيلس_تولتول_PATH` | `mozrunner.devices.host_utils.TOOLTOOL_PATH` | ثابت |
| `موزرونير_ديفيسيس_هوست_وتيلس_مانيفيست_PATH` | `mozrunner.devices.host_utils.MANIFEST_PATH` | ثابت |
| `موزرونير_ديفيسيس_هوست_وتيلس_موزبويلد_PATH` | `mozrunner.devices.host_utils.MOZBUILD_PATH` | ثابت |
| `موزرونير_ديفيسيس_هوست_وتيلس_يمولاتور_HOME_DIR` | `mozrunner.devices.host_utils.EMULATOR_HOME_DIR` | ثابت |
| `موزرونير_ديفيسيس_يمولاتور_سكرين_يمولاتور_سكرين_SO_بورتريت_بريماري` | `mozrunner.devices.emulator_screen.EmulatorScreen.SO_PORTRAIT_PRIMARY` | ثابت |
| `موزرونير_ديفيسيس_يمولاتور_سكرين_يمولاتور_سكرين_SO_بورتريت_سيكونداري` | `mozrunner.devices.emulator_screen.EmulatorScreen.SO_PORTRAIT_SECONDARY` | ثابت |
| `موزرونير_ديفيسيس_يمولاتور_سكرين_يمولاتور_سكرين_SO_لاندسكاب_بريماري` | `mozrunner.devices.emulator_screen.EmulatorScreen.SO_LANDSCAPE_PRIMARY` | ثابت |
| `موزرونير_ديفيسيس_يمولاتور_سكرين_يمولاتور_سكرين_SO_لاندسكاب_سيكونداري` | `mozrunner.devices.emulator_screen.EmulatorScreen.SO_LANDSCAPE_SECONDARY` | ثابت |
