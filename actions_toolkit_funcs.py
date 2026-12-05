"""مولّد تلقائياً — مكتبة actions_toolkit لـ APL.

مكتبة actions_toolkit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية actions_toolkit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACTIONS_TOOLKIT_FUNCS = {
    "اكتيونس_تولكيت_جيثوب_جلب_وكتوكيت": "actions_toolkit.github.get_octokit",
    "اكتيونس_تولكيت_جيثوب_ريبو": "actions_toolkit.github.Repo",
    "اكتيونس_تولكيت_جيثوب_كونتيكست": "actions_toolkit.github.Context",
    "اكتيونس_تولكيت_جيثوب_وكتوكيت": "actions_toolkit.github.Octokit",
    "اكتيونس_تولكيت_جيثوب_وكتوكيت_جرافقل": "actions_toolkit.github.Octokit.graphql",
    "اكتيونس_تولكيت_جيثوب_يسوي": "actions_toolkit.github.Issue",
    "اكتيونس_تولكيت_ذاكرة_مؤقتة_تشيك_باثس": "actions_toolkit.cache.check_paths",
    "اكتيونس_تولكيت_ذاكرة_مؤقتة_تشيك_مفتاح": "actions_toolkit.cache.check_key",
    "اكتيونس_تولكيت_ذاكرة_مؤقتة_جلب_دونلود_خيارات": "actions_toolkit.cache.get_download_options",
    "اكتيونس_تولكيت_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة_ابي_ورل": "actions_toolkit.cache.get_cache_api_url",
    "اكتيونس_تولكيت_ذاكرة_مؤقتة_جلب_وبلود_خيارات": "actions_toolkit.cache.get_upload_options",
    "اكتيونس_تولكيت_ذاكرة_مؤقتة_دونلود_خيارات": "actions_toolkit.cache.DownloadOptions",
    "اكتيونس_تولكيت_ذاكرة_مؤقتة_هل_فيتور_افيلابل": "actions_toolkit.cache.is_feature_available",
    "اكتيونس_تولكيت_ذاكرة_مؤقتة_وبلود_خيارات": "actions_toolkit.cache.UploadOptions",
    "اكتيونس_تولكيت_كور_أضف_مسار": "actions_toolkit.core.add_path",
    "اكتيونس_تولكيت_كور_إلى_بلاتفورم_مسار": "actions_toolkit.core.to_platform_path",
    "اكتيونس_تولكيت_كور_إلى_بوسيكس_مسار": "actions_toolkit.core.to_posix_path",
    "اكتيونس_تولكيت_كور_إلى_وين_32_مسار": "actions_toolkit.core.to_win32_path",
    "اكتيونس_تولكيت_كور_بدء_جمّع": "actions_toolkit.core.start_group",
    "اكتيونس_تولكيت_كور_جلب_بولين_ينبوت": "actions_toolkit.core.get_boolean_input",
    "اكتيونس_تولكيت_كور_جلب_حالة": "actions_toolkit.core.get_state",
    "اكتيونس_تولكيت_كور_جلب_مولتيلين_ينبوت": "actions_toolkit.core.get_multiline_input",
    "اكتيونس_تولكيت_كور_جلب_يد_توكين": "actions_toolkit.core.get_id_token",
    "اكتيونس_تولكيت_كور_جلب_ينبوت": "actions_toolkit.core.get_input",
    "اكتيونس_تولكيت_كور_جمّع": "actions_toolkit.core.group",
    "اكتيونس_تولكيت_كور_خطأ": "actions_toolkit.core.error",
    "اكتيونس_تولكيت_كور_ديبوج": "actions_toolkit.core.debug",
    "اكتيونس_تولكيت_كور_ساف_حالة": "actions_toolkit.core.save_state",
    "اكتيونس_تولكيت_كور_ضبط_اوتبوت": "actions_toolkit.core.set_output",
    "اكتيونس_تولكيت_كور_ضبط_سيكريت": "actions_toolkit.core.set_secret",
    "اكتيونس_تولكيت_كور_ضبط_فيليد": "actions_toolkit.core.set_failed",
    "اكتيونس_تولكيت_كور_ضبط_كوماند_يتشو": "actions_toolkit.core.set_command_echo",
    "اكتيونس_تولكيت_كور_معلومات": "actions_toolkit.core.info",
    "اكتيونس_تولكيت_كور_نهاية_جمّع": "actions_toolkit.core.end_group",
    "اكتيونس_تولكيت_كور_نوتيك": "actions_toolkit.core.notice",
    "اكتيونس_تولكيت_كور_هل_ديبوج": "actions_toolkit.core.is_debug",
    "اكتيونس_تولكيت_كور_وارنينج": "actions_toolkit.core.warning",
    "اكتيونس_تولكيت_كور_يكسبورت_فاريابل": "actions_toolkit.core.export_variable",
    "اكتيونس_تولكيت_كور_يكسيت_كود": "actions_toolkit.core.ExitCode",
    "اكتيونس_تولكيت_كور_ينبوت_خيارات": "actions_toolkit.core.InputOptions",
    "اكتيونس_تولكيت_كوماند_كوماند": "actions_toolkit.command.Command",
    "اكتيونس_تولكيت_كوماند_يسكاب_بروبيرتي": "actions_toolkit.command.escape_property",
    "اكتيونس_تولكيت_كوماند_يسكاب_بيانات": "actions_toolkit.command.escape_data",
    "اكتيونس_تولكيت_كوماند_يسوي": "actions_toolkit.command.issue",
    "اكتيونس_تولكيت_كوماند_يسوي_كوماند": "actions_toolkit.command.issue_command",
    "اكتيونس_تولكيت_ملف_كوماند_بريبار_مفتاح_قيمة_ميساج": "actions_toolkit.file_command.prepare_key_value_message",
    "اكتيونس_تولكيت_ملف_كوماند_يسوي_ملف_كوماند": "actions_toolkit.file_command.issue_file_command",
    "اكتيونس_تولكيت_وتيلس_إلى_كوماند_بروبيرتيس": "actions_toolkit.utils.to_command_properties",
    "اكتيونس_تولكيت_وتيلس_إلى_كوماند_قيمة": "actions_toolkit.utils.to_command_value",
    "اكتيونس_تولكيت_وتيلس_انوتاتيون_بروبيرتيس": "actions_toolkit.utils.AnnotationProperties",
    "اكتيونس_تولكيت_وتيلس_جلب_ابي_أساس_ورل": "actions_toolkit.utils.get_api_base_url",
    "اكتيونس_تولكيت_وتيلس_جلب_اوث_نص": "actions_toolkit.utils.get_auth_string",
    "اكتيونس_تولكيت_وتيلس_وكتوكيت_خيارات": "actions_toolkit.utils.OctokitOptions",
    "اكتيونس_تولكيت_ويدك_وتيلس_ويدك_كلينت": "actions_toolkit.oidc_utils.OidcClient",
    "اكتيونس_تولكيت_ويدك_وتيلس_ويدك_كلينت_جلب_استدعاء": "actions_toolkit.oidc_utils.OidcClient.get_call",
    "اكتيونس_تولكيت_ويدك_وتيلس_ويدك_كلينت_جلب_ريكويست_توكين": "actions_toolkit.oidc_utils.OidcClient.get_request_token",
    "اكتيونس_تولكيت_ويدك_وتيلس_ويدك_كلينت_جلب_يد_توكين": "actions_toolkit.oidc_utils.OidcClient.get_id_token",
    "اكتيونس_تولكيت_ويدك_وتيلس_ويدك_كلينت_جلب_يد_توكين_ورل": "actions_toolkit.oidc_utils.OidcClient.get_id_token_url",
    "اكتيونس_تولكيت_يو_وتيلس_تري_جلب_يكسيكوتابل_مسار": "actions_toolkit.io_utils.try_get_executable_path",
    "اكتيونس_تولكيت_يو_وتيلس_مكدير_ب": "actions_toolkit.io_utils.mkdir_p",
    "اكتيونس_تولكيت_يو_وتيلس_نورماليز_سيباراتورس": "actions_toolkit.io_utils.normalize_separators",
    "اكتيونس_تولكيت_يو_وتيلس_هل_ديريكتوري": "actions_toolkit.io_utils.is_directory",
    "اكتيونس_تولكيت_يو_وتيلس_هل_روتيد": "actions_toolkit.io_utils.is_rooted",
    "اكتيونس_تولكيت_يو_وتيلس_هل_ونيكس_يكسيكوتابل": "actions_toolkit.io_utils.is_unix_executable",
    "اكتيونس_تولكيت_يو_وتيلس_وراب": "actions_toolkit.io_utils.wrap",
    "اكتيونس_تولكيت_يو_وتيلس_يكسيستس": "actions_toolkit.io_utils.exists",
}

ACTIONS_TOOLKIT_CONSTS = {
    "اكتيونس_تولكيت_كوماند_CMD_نص": "actions_toolkit.command.CMD_STRING",
    "اكتيونس_تولكيت_يو_وتيلس_IS_نوافذ": "actions_toolkit.io_utils.IS_WINDOWS",
}

IMPORT_MODULES = ['actions_toolkit', 'actions_toolkit.cache', 'actions_toolkit.command', 'actions_toolkit.core', 'actions_toolkit.file_command', 'actions_toolkit.github', 'actions_toolkit.io_utils', 'actions_toolkit.oidc_utils', 'actions_toolkit.utils']
IMPORT_CHECK = r"(?<![\w.])(?:actions_toolkit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACTIONS_TOOLKIT_HELP = [
    "# actions_toolkit - مكتبة actions_toolkit للغة APL",
]

_ACTIONS_TOOLKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _actions_toolkit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACTIONS_TOOLKIT_CONSTS:
        return ACTIONS_TOOLKIT_CONSTS[word]
    if word in ACTIONS_TOOLKIT_FUNCS:
        return ACTIONS_TOOLKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACTIONS_TOOLKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACTIONS_TOOLKIT_TOKEN.sub(_actions_toolkit_replace, text)
