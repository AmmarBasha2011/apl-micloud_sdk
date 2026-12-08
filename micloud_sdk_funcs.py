"""مولّد تلقائياً — مكتبة micloud_sdk لـ APL.

مكتبة micloud_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية micloud_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MICLOUD_SDK_FUNCS = {
    "ميكلاود_سدك_ريساورسيس_اوث_اوث_ماناجير": "micloud_sdk.resources.auth.AuthManager",
    "ميكلاود_سدك_ريساورسيس_اوث_اوث_ماناجير_جلب_إحصاءات": "micloud_sdk.resources.auth.AuthManager.get_stats",
    "ميكلاود_سدك_ريساورسيس_اوث_اوث_ماناجير_جلب_إحصاءات_اسينك": "micloud_sdk.resources.auth.AuthManager.get_stats_async",
    "ميكلاود_سدك_ريساورسيس_اوث_اوث_ماناجير_جلب_ابي_مفتاح": "micloud_sdk.resources.auth.AuthManager.get_api_key",
    "ميكلاود_سدك_ريساورسيس_اوث_اوث_ماناجير_جلب_ابي_مفتاح_اسينك": "micloud_sdk.resources.auth.AuthManager.get_api_key_async",
    "ميكلاود_سدك_ريساورسيس_اوث_اوث_ماناجير_جلب_فول_وسير": "micloud_sdk.resources.auth.AuthManager.get_full_user",
    "ميكلاود_سدك_ريساورسيس_اوث_اوث_ماناجير_جلب_فول_وسير_اسينك": "micloud_sdk.resources.auth.AuthManager.get_full_user_async",
    "ميكلاود_سدك_ريساورسيس_اوث_اوث_ماناجير_جلب_كورينت_وسير": "micloud_sdk.resources.auth.AuthManager.get_current_user",
    "ميكلاود_سدك_ريساورسيس_اوث_اوث_ماناجير_جلب_كورينت_وسير_اسينك": "micloud_sdk.resources.auth.AuthManager.get_current_user_async",
    "ميكلاود_سدك_ريساورسيس_اوث_اوث_ماناجير_ريجينيرات_ابي_مفتاح": "micloud_sdk.resources.auth.AuthManager.regenerate_api_key",
    "ميكلاود_سدك_ريساورسيس_اوث_اوث_ماناجير_ريجينيرات_ابي_مفتاح_اسينك": "micloud_sdk.resources.auth.AuthManager.regenerate_api_key_async",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير": "micloud_sdk.resources.repos.ReposManager",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_أضف_ملف": "micloud_sdk.resources.repos.ReposManager.add_file",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_أضف_ملف_اسينك": "micloud_sdk.resources.repos.ReposManager.add_file_async",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_إنشاء": "micloud_sdk.resources.repos.ReposManager.create",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_إنشاء_اسينك": "micloud_sdk.resources.repos.ReposManager.create_async",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_احذف": "micloud_sdk.resources.repos.ReposManager.delete",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_احذف_اسينك": "micloud_sdk.resources.repos.ReposManager.delete_async",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_احذف_ملف": "micloud_sdk.resources.repos.ReposManager.remove_file",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_احذف_ملف_اسينك": "micloud_sdk.resources.repos.ReposManager.remove_file_async",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_جلب": "micloud_sdk.resources.repos.ReposManager.get",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_جلب_اسينك": "micloud_sdk.resources.repos.ReposManager.get_async",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_جلب_ديبلوي_ستاتوس": "micloud_sdk.resources.repos.ReposManager.get_deploy_status",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_جلب_ديبلوي_ستاتوس_اسينك": "micloud_sdk.resources.repos.ReposManager.get_deploy_status_async",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_جلب_فيليس": "micloud_sdk.resources.repos.ReposManager.get_files",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_جلب_فيليس_اسينك": "micloud_sdk.resources.repos.ReposManager.get_files_async",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_جلب_كوميت": "micloud_sdk.resources.repos.ReposManager.get_commit",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_جلب_كوميت_اسينك": "micloud_sdk.resources.repos.ReposManager.get_commit_async",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_جلب_كوميتس": "micloud_sdk.resources.repos.ReposManager.get_commits",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_جلب_كوميتس_اسينك": "micloud_sdk.resources.repos.ReposManager.get_commits_async",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_حدّث": "micloud_sdk.resources.repos.ReposManager.update",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_حدّث_اسينك": "micloud_sdk.resources.repos.ReposManager.update_async",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_ديبلوي": "micloud_sdk.resources.repos.ReposManager.deploy",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_ديبلوي_اسينك": "micloud_sdk.resources.repos.ReposManager.deploy_async",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_قائمة": "micloud_sdk.resources.repos.ReposManager.list",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_قائمة_اسينك": "micloud_sdk.resources.repos.ReposManager.list_async",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_ونديبلوي": "micloud_sdk.resources.repos.ReposManager.undeploy",
    "ميكلاود_سدك_ريساورسيس_ريبوس_ريبوس_ماناجير_ونديبلوي_اسينك": "micloud_sdk.resources.repos.ReposManager.undeploy_async",
    "ميكلاود_سدك_ريساورسيس_شاريس_شاريس_ماناجير": "micloud_sdk.resources.shares.SharesManager",
    "ميكلاود_سدك_ريساورسيس_شاريس_شاريس_ماناجير_إنشاء": "micloud_sdk.resources.shares.SharesManager.create",
    "ميكلاود_سدك_ريساورسيس_شاريس_شاريس_ماناجير_إنشاء_اسينك": "micloud_sdk.resources.shares.SharesManager.create_async",
    "ميكلاود_سدك_ريساورسيس_شاريس_شاريس_ماناجير_احذف": "micloud_sdk.resources.shares.SharesManager.delete",
    "ميكلاود_سدك_ريساورسيس_شاريس_شاريس_ماناجير_احذف_اسينك": "micloud_sdk.resources.shares.SharesManager.delete_async",
    "ميكلاود_سدك_ريساورسيس_شاريس_شاريس_ماناجير_جلب": "micloud_sdk.resources.shares.SharesManager.get",
    "ميكلاود_سدك_ريساورسيس_شاريس_شاريس_ماناجير_جلب_اسينك": "micloud_sdk.resources.shares.SharesManager.get_async",
    "ميكلاود_سدك_ريساورسيس_شاريس_شاريس_ماناجير_حدّث": "micloud_sdk.resources.shares.SharesManager.update",
    "ميكلاود_سدك_ريساورسيس_شاريس_شاريس_ماناجير_حدّث_اسينك": "micloud_sdk.resources.shares.SharesManager.update_async",
    "ميكلاود_سدك_ريساورسيس_فولديرس_فولديرس_ماناجير": "micloud_sdk.resources.folders.FoldersManager",
    "ميكلاود_سدك_ريساورسيس_فولديرس_فولديرس_ماناجير_إنشاء": "micloud_sdk.resources.folders.FoldersManager.create",
    "ميكلاود_سدك_ريساورسيس_فولديرس_فولديرس_ماناجير_إنشاء_اسينك": "micloud_sdk.resources.folders.FoldersManager.create_async",
    "ميكلاود_سدك_ريساورسيس_فولديرس_فولديرس_ماناجير_احذف": "micloud_sdk.resources.folders.FoldersManager.delete",
    "ميكلاود_سدك_ريساورسيس_فولديرس_فولديرس_ماناجير_احذف_اسينك": "micloud_sdk.resources.folders.FoldersManager.delete_async",
    "ميكلاود_سدك_ريساورسيس_فولديرس_فولديرس_ماناجير_رينام": "micloud_sdk.resources.folders.FoldersManager.rename",
    "ميكلاود_سدك_ريساورسيس_فولديرس_فولديرس_ماناجير_رينام_اسينك": "micloud_sdk.resources.folders.FoldersManager.rename_async",
    "ميكلاود_سدك_ريساورسيس_فيليس_فيليس_ماناجير": "micloud_sdk.resources.files.FilesManager",
    "ميكلاود_سدك_ريساورسيس_فيليس_فيليس_ماناجير_احذف": "micloud_sdk.resources.files.FilesManager.delete",
    "ميكلاود_سدك_ريساورسيس_فيليس_فيليس_ماناجير_احذف_اسينك": "micloud_sdk.resources.files.FilesManager.delete_async",
    "ميكلاود_سدك_ريساورسيس_فيليس_فيليس_ماناجير_جلب_تري_حسب_يد": "micloud_sdk.resources.files.FilesManager.get_tree_by_id",
    "ميكلاود_سدك_ريساورسيس_فيليس_فيليس_ماناجير_جلب_تري_حسب_يد_اسينك": "micloud_sdk.resources.files.FilesManager.get_tree_by_id_async",
    "ميكلاود_سدك_ريساورسيس_فيليس_فيليس_ماناجير_دونلود": "micloud_sdk.resources.files.FilesManager.download",
    "ميكلاود_سدك_ريساورسيس_فيليس_فيليس_ماناجير_دونلود_اسينك": "micloud_sdk.resources.files.FilesManager.download_async",
    "ميكلاود_سدك_ريساورسيس_فيليس_فيليس_ماناجير_رينام": "micloud_sdk.resources.files.FilesManager.rename",
    "ميكلاود_سدك_ريساورسيس_فيليس_فيليس_ماناجير_رينام_اسينك": "micloud_sdk.resources.files.FilesManager.rename_async",
    "ميكلاود_سدك_ريساورسيس_فيليس_فيليس_ماناجير_قائمة_تري": "micloud_sdk.resources.files.FilesManager.list_tree",
    "ميكلاود_سدك_ريساورسيس_فيليس_فيليس_ماناجير_قائمة_تري_اسينك": "micloud_sdk.resources.files.FilesManager.list_tree_async",
    "ميكلاود_سدك_ريساورسيس_فيليس_فيليس_ماناجير_قائمة_فولدير": "micloud_sdk.resources.files.FilesManager.list_folder",
    "ميكلاود_سدك_ريساورسيس_فيليس_فيليس_ماناجير_قائمة_فولدير_اسينك": "micloud_sdk.resources.files.FilesManager.list_folder_async",
    "ميكلاود_سدك_ريساورسيس_فيليس_فيليس_ماناجير_وبلود": "micloud_sdk.resources.files.FilesManager.upload",
    "ميكلاود_سدك_ريساورسيس_فيليس_فيليس_ماناجير_وبلود_اسينك": "micloud_sdk.resources.files.FilesManager.upload_async",
    "ميكلاود_سدك_كلينت_مي_كلاود_كلينت": "micloud_sdk.client.MiCloudClient",
    "ميكلاود_سدك_كلينت_مي_كلاود_كلينت_أغلق": "micloud_sdk.client.MiCloudClient.close",
    "ميكلاود_سدك_كلينت_مي_كلاود_كلينت_بينج": "micloud_sdk.client.MiCloudClient.ping",
    "ميكلاود_سدك_كلينت_مي_كلاود_كلينت_بينج_اسينك": "micloud_sdk.client.MiCloudClient.ping_async",
    "ميكلاود_سدك_موديلس_API_مفتاح": "micloud_sdk.models.APIKey",
    "ميكلاود_سدك_موديلس_تري_نود": "micloud_sdk.models.TreeNode",
    "ميكلاود_سدك_موديلس_ديبلوي_معلومات": "micloud_sdk.models.DeployInfo",
    "ميكلاود_سدك_موديلس_ريبوسيتوري": "micloud_sdk.models.Repository",
    "ميكلاود_سدك_موديلس_شار": "micloud_sdk.models.Share",
    "ميكلاود_سدك_موديلس_فولدير_معلومات": "micloud_sdk.models.FolderInfo",
    "ميكلاود_سدك_موديلس_كوميت": "micloud_sdk.models.Commit",
    "ميكلاود_سدك_موديلس_ملف_معلومات": "micloud_sdk.models.FileInfo",
    "ميكلاود_سدك_موديلس_نوتيفيكاتيون": "micloud_sdk.models.Notification",
    "ميكلاود_سدك_موديلس_وسير": "micloud_sdk.models.User",
    "ميكلاود_سدك_موديلس_وسير_إحصاءات": "micloud_sdk.models.UserStats",
    "ميكلاود_سدك_موديلس_وسير_معلومات": "micloud_sdk.models.UserInfo",
    "ميكلاود_سدك_يكسيبتيونس_اوثينتيكاتيون_خطأ": "micloud_sdk.exceptions.AuthenticationError",
    "ميكلاود_سدك_يكسيبتيونس_بيرميسيون_دينيد_خطأ": "micloud_sdk.exceptions.PermissionDeniedError",
    "ميكلاود_سدك_يكسيبتيونس_سيرفير_خطأ": "micloud_sdk.exceptions.ServerError",
    "ميكلاود_سدك_يكسيبتيونس_فاليداتيون_خطأ": "micloud_sdk.exceptions.ValidationError",
    "ميكلاود_سدك_يكسيبتيونس_كوتا_يكسيديد_خطأ": "micloud_sdk.exceptions.QuotaExceededError",
    "ميكلاود_سدك_يكسيبتيونس_معدل_حد_خطأ": "micloud_sdk.exceptions.RateLimitError",
    "ميكلاود_سدك_يكسيبتيونس_مي_كلاود_خطأ": "micloud_sdk.exceptions.MiCloudError",
    "ميكلاود_سدك_يكسيبتيونس_نوت_فاوند_خطأ": "micloud_sdk.exceptions.NotFoundError",
}

MICLOUD_SDK_CONSTS = {
}

IMPORT_MODULES = ['micloud_sdk', 'micloud_sdk.client', 'micloud_sdk.exceptions', 'micloud_sdk.models', 'micloud_sdk.resources.auth', 'micloud_sdk.resources.files', 'micloud_sdk.resources.folders', 'micloud_sdk.resources.repos', 'micloud_sdk.resources.shares']
IMPORT_CHECK = r"(?<![\w.])(?:micloud_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MICLOUD_SDK_HELP = [
    "# micloud_sdk - مكتبة micloud_sdk للغة APL",
]

_MICLOUD_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _micloud_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MICLOUD_SDK_CONSTS:
        return MICLOUD_SDK_CONSTS[word]
    if word in MICLOUD_SDK_FUNCS:
        return MICLOUD_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MICLOUD_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MICLOUD_SDK_TOKEN.sub(_micloud_sdk_replace, text)
