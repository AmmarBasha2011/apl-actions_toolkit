# مكتبة actions_toolkit للغة APL

مكتبة actions_toolkit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `actions_toolkit`.

## التثبيت

```
عمار مكتبة تحميل actions_toolkit
```

أو من داخل مشروعك:

```apl
استورد actions_toolkit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `actions_toolkit`، فلازم تكون متسطبة:

```
pip install actions-toolkit
```

## الكلمات اللي بتضيفها

**68 عنصراً عربياً** (الدوال: 66، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اكتيونس_تولكيت_جيثوب_جلب_وكتوكيت` | `actions_toolkit.github.get_octokit` | دالة |
| `اكتيونس_تولكيت_جيثوب_ريبو` | `actions_toolkit.github.Repo` | دالة |
| `اكتيونس_تولكيت_جيثوب_كونتيكست` | `actions_toolkit.github.Context` | دالة |
| `اكتيونس_تولكيت_جيثوب_وكتوكيت` | `actions_toolkit.github.Octokit` | دالة |
| `اكتيونس_تولكيت_جيثوب_وكتوكيت_جرافقل` | `actions_toolkit.github.Octokit.graphql` | دالة |
| `اكتيونس_تولكيت_جيثوب_يسوي` | `actions_toolkit.github.Issue` | دالة |
| `اكتيونس_تولكيت_ذاكرة_مؤقتة_تشيك_باثس` | `actions_toolkit.cache.check_paths` | دالة |
| `اكتيونس_تولكيت_ذاكرة_مؤقتة_تشيك_مفتاح` | `actions_toolkit.cache.check_key` | دالة |
| `اكتيونس_تولكيت_ذاكرة_مؤقتة_جلب_دونلود_خيارات` | `actions_toolkit.cache.get_download_options` | دالة |
| `اكتيونس_تولكيت_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة_ابي_ورل` | `actions_toolkit.cache.get_cache_api_url` | دالة |
| `اكتيونس_تولكيت_ذاكرة_مؤقتة_جلب_وبلود_خيارات` | `actions_toolkit.cache.get_upload_options` | دالة |
| `اكتيونس_تولكيت_ذاكرة_مؤقتة_دونلود_خيارات` | `actions_toolkit.cache.DownloadOptions` | دالة |
| `اكتيونس_تولكيت_ذاكرة_مؤقتة_هل_فيتور_افيلابل` | `actions_toolkit.cache.is_feature_available` | دالة |
| `اكتيونس_تولكيت_ذاكرة_مؤقتة_وبلود_خيارات` | `actions_toolkit.cache.UploadOptions` | دالة |
| `اكتيونس_تولكيت_كور_أضف_مسار` | `actions_toolkit.core.add_path` | دالة |
| `اكتيونس_تولكيت_كور_إلى_بلاتفورم_مسار` | `actions_toolkit.core.to_platform_path` | دالة |
| `اكتيونس_تولكيت_كور_إلى_بوسيكس_مسار` | `actions_toolkit.core.to_posix_path` | دالة |
| `اكتيونس_تولكيت_كور_إلى_وين_32_مسار` | `actions_toolkit.core.to_win32_path` | دالة |
| `اكتيونس_تولكيت_كور_بدء_جمّع` | `actions_toolkit.core.start_group` | دالة |
| `اكتيونس_تولكيت_كور_جلب_بولين_ينبوت` | `actions_toolkit.core.get_boolean_input` | دالة |
| `اكتيونس_تولكيت_كور_جلب_حالة` | `actions_toolkit.core.get_state` | دالة |
| `اكتيونس_تولكيت_كور_جلب_مولتيلين_ينبوت` | `actions_toolkit.core.get_multiline_input` | دالة |
| `اكتيونس_تولكيت_كور_جلب_يد_توكين` | `actions_toolkit.core.get_id_token` | دالة |
| `اكتيونس_تولكيت_كور_جلب_ينبوت` | `actions_toolkit.core.get_input` | دالة |
| `اكتيونس_تولكيت_كور_جمّع` | `actions_toolkit.core.group` | دالة |
| `اكتيونس_تولكيت_كور_خطأ` | `actions_toolkit.core.error` | دالة |
| `اكتيونس_تولكيت_كور_ديبوج` | `actions_toolkit.core.debug` | دالة |
| `اكتيونس_تولكيت_كور_ساف_حالة` | `actions_toolkit.core.save_state` | دالة |
| `اكتيونس_تولكيت_كور_ضبط_اوتبوت` | `actions_toolkit.core.set_output` | دالة |
| `اكتيونس_تولكيت_كور_ضبط_سيكريت` | `actions_toolkit.core.set_secret` | دالة |
| `اكتيونس_تولكيت_كور_ضبط_فيليد` | `actions_toolkit.core.set_failed` | دالة |
| `اكتيونس_تولكيت_كور_ضبط_كوماند_يتشو` | `actions_toolkit.core.set_command_echo` | دالة |
| `اكتيونس_تولكيت_كور_معلومات` | `actions_toolkit.core.info` | دالة |
| `اكتيونس_تولكيت_كور_نهاية_جمّع` | `actions_toolkit.core.end_group` | دالة |
| `اكتيونس_تولكيت_كور_نوتيك` | `actions_toolkit.core.notice` | دالة |
| `اكتيونس_تولكيت_كور_هل_ديبوج` | `actions_toolkit.core.is_debug` | دالة |
| `اكتيونس_تولكيت_كور_وارنينج` | `actions_toolkit.core.warning` | دالة |
| `اكتيونس_تولكيت_كور_يكسبورت_فاريابل` | `actions_toolkit.core.export_variable` | دالة |
| `اكتيونس_تولكيت_كور_يكسيت_كود` | `actions_toolkit.core.ExitCode` | دالة |
| `اكتيونس_تولكيت_كور_ينبوت_خيارات` | `actions_toolkit.core.InputOptions` | دالة |
| `اكتيونس_تولكيت_كوماند_كوماند` | `actions_toolkit.command.Command` | دالة |
| `اكتيونس_تولكيت_كوماند_يسكاب_بروبيرتي` | `actions_toolkit.command.escape_property` | دالة |
| `اكتيونس_تولكيت_كوماند_يسكاب_بيانات` | `actions_toolkit.command.escape_data` | دالة |
| `اكتيونس_تولكيت_كوماند_يسوي` | `actions_toolkit.command.issue` | دالة |
| `اكتيونس_تولكيت_كوماند_يسوي_كوماند` | `actions_toolkit.command.issue_command` | دالة |
| `اكتيونس_تولكيت_ملف_كوماند_بريبار_مفتاح_قيمة_ميساج` | `actions_toolkit.file_command.prepare_key_value_message` | دالة |
| `اكتيونس_تولكيت_ملف_كوماند_يسوي_ملف_كوماند` | `actions_toolkit.file_command.issue_file_command` | دالة |
| `اكتيونس_تولكيت_وتيلس_إلى_كوماند_بروبيرتيس` | `actions_toolkit.utils.to_command_properties` | دالة |
| `اكتيونس_تولكيت_وتيلس_إلى_كوماند_قيمة` | `actions_toolkit.utils.to_command_value` | دالة |
| `اكتيونس_تولكيت_وتيلس_انوتاتيون_بروبيرتيس` | `actions_toolkit.utils.AnnotationProperties` | دالة |
| `اكتيونس_تولكيت_وتيلس_جلب_ابي_أساس_ورل` | `actions_toolkit.utils.get_api_base_url` | دالة |
| `اكتيونس_تولكيت_وتيلس_جلب_اوث_نص` | `actions_toolkit.utils.get_auth_string` | دالة |
| `اكتيونس_تولكيت_وتيلس_وكتوكيت_خيارات` | `actions_toolkit.utils.OctokitOptions` | دالة |
| `اكتيونس_تولكيت_ويدك_وتيلس_ويدك_كلينت` | `actions_toolkit.oidc_utils.OidcClient` | دالة |
| `اكتيونس_تولكيت_ويدك_وتيلس_ويدك_كلينت_جلب_استدعاء` | `actions_toolkit.oidc_utils.OidcClient.get_call` | دالة |
| `اكتيونس_تولكيت_ويدك_وتيلس_ويدك_كلينت_جلب_ريكويست_توكين` | `actions_toolkit.oidc_utils.OidcClient.get_request_token` | دالة |
| `اكتيونس_تولكيت_ويدك_وتيلس_ويدك_كلينت_جلب_يد_توكين` | `actions_toolkit.oidc_utils.OidcClient.get_id_token` | دالة |
| `اكتيونس_تولكيت_ويدك_وتيلس_ويدك_كلينت_جلب_يد_توكين_ورل` | `actions_toolkit.oidc_utils.OidcClient.get_id_token_url` | دالة |
| `اكتيونس_تولكيت_يو_وتيلس_تري_جلب_يكسيكوتابل_مسار` | `actions_toolkit.io_utils.try_get_executable_path` | دالة |
| `اكتيونس_تولكيت_يو_وتيلس_مكدير_ب` | `actions_toolkit.io_utils.mkdir_p` | دالة |
| `اكتيونس_تولكيت_يو_وتيلس_نورماليز_سيباراتورس` | `actions_toolkit.io_utils.normalize_separators` | دالة |
| `اكتيونس_تولكيت_يو_وتيلس_هل_ديريكتوري` | `actions_toolkit.io_utils.is_directory` | دالة |
| `اكتيونس_تولكيت_يو_وتيلس_هل_روتيد` | `actions_toolkit.io_utils.is_rooted` | دالة |
| `اكتيونس_تولكيت_يو_وتيلس_هل_ونيكس_يكسيكوتابل` | `actions_toolkit.io_utils.is_unix_executable` | دالة |
| `اكتيونس_تولكيت_يو_وتيلس_وراب` | `actions_toolkit.io_utils.wrap` | دالة |
| `اكتيونس_تولكيت_يو_وتيلس_يكسيستس` | `actions_toolkit.io_utils.exists` | دالة |
| `اكتيونس_تولكيت_كوماند_CMD_نص` | `actions_toolkit.command.CMD_STRING` | ثابت |
| `اكتيونس_تولكيت_يو_وتيلس_IS_نوافذ` | `actions_toolkit.io_utils.IS_WINDOWS` | ثابت |
