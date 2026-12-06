"""مولّد تلقائياً — مكتبة hindsight_embed لـ APL.

مكتبة hindsight_embed للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hindsight_embed، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HINDSIGHT_EMBED_FUNCS = {
    "هيندسيغت_يمبيد_بروفيل_ماناجير_اكتب_بريفات_ملف": "hindsight_embed.profile_manager.write_private_file",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بارس_ينف_ملف": "hindsight_embed.profile_manager.parse_env_file",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بروفيل_باثس": "hindsight_embed.profile_manager.ProfilePaths",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بروفيل_قفل_مهلة": "hindsight_embed.profile_manager.ProfileLockTimeout",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بروفيل_ماناجير": "hindsight_embed.profile_manager.ProfileManager",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بروفيل_ماناجير_إنشاء_بروفيل": "hindsight_embed.profile_manager.ProfileManager.create_profile",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بروفيل_ماناجير_احذف_بروفيل": "hindsight_embed.profile_manager.ProfileManager.delete_profile",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بروفيل_ماناجير_بروفيل_يكسيستس": "hindsight_embed.profile_manager.ProfileManager.profile_exists",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بروفيل_ماناجير_جلب_اكتيف_بروفيل": "hindsight_embed.profile_manager.ProfileManager.get_active_profile",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بروفيل_ماناجير_جلب_بروفيل": "hindsight_embed.profile_manager.ProfileManager.get_profile",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بروفيل_ماناجير_حمّل_بروفيل_إعداد": "hindsight_embed.profile_manager.ProfileManager.load_profile_config",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بروفيل_ماناجير_ريسولف_بروفيل_باثس": "hindsight_embed.profile_manager.ProfileManager.resolve_profile_paths",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بروفيل_ماناجير_ضبط_اكتيف_بروفيل": "hindsight_embed.profile_manager.ProfileManager.set_active_profile",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بروفيل_ماناجير_قائمة_بروفيليس": "hindsight_embed.profile_manager.ProfileManager.list_profiles",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بروفيل_معلومات": "hindsight_embed.profile_manager.ProfileInfo",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بروفيل_ميتاداتا": "hindsight_embed.profile_manager.ProfileMetadata",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_جلب_كلي_بروفيل_وفيريد": "hindsight_embed.profile_manager.get_cli_profile_override",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_ريبلاك_ملف": "hindsight_embed.profile_manager.replace_file",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_ريسولف_اكتيف_بروفيل": "hindsight_embed.profile_manager.resolve_active_profile",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_ضبط_كلي_بروفيل_وفيريد": "hindsight_embed.profile_manager.set_cli_profile_override",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_فاليدات_بروفيل_يكسيستس": "hindsight_embed.profile_manager.validate_profile_exists",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_قفل_ملف": "hindsight_embed.profile_manager.lock_file",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_ونلوك_ملف": "hindsight_embed.profile_manager.unlock_file",
    "هيندسيغت_يمبيد_جلب_يمبيد_ماناجير": "hindsight_embed.get_embed_manager",
    "هيندسيغت_يمبيد_دايمون_كلينت_إيقاف_دايمون": "hindsight_embed.daemon_client.stop_daemon",
    "هيندسيغت_يمبيد_دايمون_كلينت_إيقاف_وي": "hindsight_embed.daemon_client.stop_ui",
    "هيندسيغت_يمبيد_دايمون_كلينت_بدء_وي": "hindsight_embed.daemon_client.start_ui",
    "هيندسيغت_يمبيد_دايمون_كلينت_جد_كلي_بيناري": "hindsight_embed.daemon_client.find_cli_binary",
    "هيندسيغت_يمبيد_دايمون_كلينت_جلب_دايمون_ورل": "hindsight_embed.daemon_client.get_daemon_url",
    "هيندسيغت_يمبيد_دايمون_كلينت_جلب_وي_ورل": "hindsight_embed.daemon_client.get_ui_url",
    "هيندسيغت_يمبيد_دايمون_كلينت_شغّل_كلي": "hindsight_embed.daemon_client.run_cli",
    "هيندسيغت_يمبيد_دايمون_كلينت_كلي_نوافذ_دونلود_ورل": "hindsight_embed.daemon_client.cli_windows_download_url",
    "هيندسيغت_يمبيد_دايمون_كلينت_كلي_ينستالير_كوماند": "hindsight_embed.daemon_client.cli_installer_command",
    "هيندسيغت_يمبيد_دايمون_كلينت_هل_دايمون_رونينج": "hindsight_embed.daemon_client.is_daemon_running",
    "هيندسيغت_يمبيد_دايمون_كلينت_هل_كلي_ينستاليد": "hindsight_embed.daemon_client.is_cli_installed",
    "هيندسيغت_يمبيد_دايمون_كلينت_هل_وي_رونينج": "hindsight_embed.daemon_client.is_ui_running",
    "هيندسيغت_يمبيد_دايمون_كلينت_ينستال_كلي": "hindsight_embed.daemon_client.install_cli",
    "هيندسيغت_يمبيد_دايمون_كلينت_ينسور_دايمون_رونينج": "hindsight_embed.daemon_client.ensure_daemon_running",
    "هيندسيغت_يمبيد_دايمون_كلينت_ينسور_كلي_ينستاليد": "hindsight_embed.daemon_client.ensure_cli_installed",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_دايمون_يمبيد_ماناجير": "hindsight_embed.daemon_embed_manager.DaemonEmbedManager",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_دايمون_يمبيد_ماناجير_إيقاف": "hindsight_embed.daemon_embed_manager.DaemonEmbedManager.stop",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_دايمون_يمبيد_ماناجير_إيقاف_وي": "hindsight_embed.daemon_embed_manager.DaemonEmbedManager.stop_ui",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_دايمون_يمبيد_ماناجير_بدء_وي": "hindsight_embed.daemon_embed_manager.DaemonEmbedManager.start_ui",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_دايمون_يمبيد_ماناجير_جلب_داتاباس_ورل": "hindsight_embed.daemon_embed_manager.DaemonEmbedManager.get_database_url",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_دايمون_يمبيد_ماناجير_جلب_ورل": "hindsight_embed.daemon_embed_manager.DaemonEmbedManager.get_url",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_دايمون_يمبيد_ماناجير_جلب_وي_ورل": "hindsight_embed.daemon_embed_manager.DaemonEmbedManager.get_ui_url",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_دايمون_يمبيد_ماناجير_ريسولف_داتاباس_ورل": "hindsight_embed.daemon_embed_manager.DaemonEmbedManager.resolve_database_url",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_دايمون_يمبيد_ماناجير_هل_رونينج": "hindsight_embed.daemon_embed_manager.DaemonEmbedManager.is_running",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_دايمون_يمبيد_ماناجير_هل_وي_رونينج": "hindsight_embed.daemon_embed_manager.DaemonEmbedManager.is_ui_running",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_دايمون_يمبيد_ماناجير_ينسور_رونينج": "hindsight_embed.daemon_embed_manager.DaemonEmbedManager.ensure_running",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_وف_ترامبولين": "hindsight_embed.daemon_embed_manager.UvTrampoline",
    "هيندسيغت_يمبيد_كلي_برينت_هيلب": "hindsight_embed.cli.print_help",
    "هيندسيغت_يمبيد_كلي_جلب_إعداد": "hindsight_embed.cli.get_config",
    "هيندسيغت_يمبيد_كلي_حمّل_إعداد_ملف": "hindsight_embed.cli.load_config_file",
    "هيندسيغت_يمبيد_كلي_دو_بروفيل_كوماند": "hindsight_embed.cli.do_profile_command",
    "هيندسيغت_يمبيد_كلي_دو_دايمون": "hindsight_embed.cli.do_daemon",
    "هيندسيغت_يمبيد_كلي_دو_كونترول": "hindsight_embed.cli.do_control",
    "هيندسيغت_يمبيد_كلي_دو_كونفيجور": "hindsight_embed.cli.do_configure",
    "هيندسيغت_يمبيد_كلي_دو_وي": "hindsight_embed.cli.do_ui",
    "هيندسيغت_يمبيد_كلي_سيتوب_تسجيل": "hindsight_embed.cli.setup_logging",
    "هيندسيغت_يمبيد_كلي_مين": "hindsight_embed.cli.main",
    "هيندسيغت_يمبيد_كونترول_سينتير_بروفيديرس_بروفيدير_معلومات": "hindsight_embed.control_center.providers.ProviderInfo",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفير_سيرف": "hindsight_embed.control_center.server.serve",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفير_كونترول_سينتير_هاندلير": "hindsight_embed.control_center.server.ControlCenterHandler",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفير_كونترول_سينتير_هاندلير_دو_GET": "hindsight_embed.control_center.server.ControlCenterHandler.do_GET",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفير_كونترول_سينتير_هاندلير_دو_POST": "hindsight_embed.control_center.server.ControlCenterHandler.do_POST",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفير_كونترول_سينتير_هاندلير_سجل_ميساج": "hindsight_embed.control_center.server.ControlCenterHandler.log_message",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفير_مين": "hindsight_embed.control_center.server.main",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_إلى_جسون": "hindsight_embed.control_center.service.to_json",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_إيقاف_دايمون": "hindsight_embed.control_center.service.stop_daemon",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_إيقاف_وي": "hindsight_embed.control_center.service.stop_ui",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_احذف_بروفيل": "hindsight_embed.control_center.service.delete_profile",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_اقرأ_ينف_ملف": "hindsight_embed.control_center.service.read_env_file",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_اكتب_ينف_ملف": "hindsight_embed.control_center.service.write_env_file",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_بدء_دايمون": "hindsight_embed.control_center.service.start_daemon",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_بدء_وي": "hindsight_embed.control_center.service.start_ui",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_بروفيل_إعداد_عرض": "hindsight_embed.control_center.service.ProfileConfigView",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_بروفيل_احذف_نتيجة": "hindsight_embed.control_center.service.ProfileDeleteResult",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_بروفيل_باثس_عرض": "hindsight_embed.control_center.service.ProfilePathsView",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_بروفيل_سوماري": "hindsight_embed.control_center.service.ProfileSummary",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_جلب_بروفيل_إعداد": "hindsight_embed.control_center.service.get_profile_config",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_جلب_بروفيل_باثس": "hindsight_embed.control_center.service.get_profile_paths",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_دايمون_اكتيون_نتيجة": "hindsight_embed.control_center.service.DaemonActionResult",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_دايمون_ستاتوس": "hindsight_embed.control_center.service.daemon_status",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_ذيل_سجل": "hindsight_embed.control_center.service.tail_log",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_ريستارت_دايمون": "hindsight_embed.control_center.service.restart_daemon",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_ريستارت_وي": "hindsight_embed.control_center.service.restart_ui",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_ساف_لم_إعداد": "hindsight_embed.control_center.service.save_llm_config",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_سجل_ذيل_عرض": "hindsight_embed.control_center.service.LogTailView",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_قائمة_بروفيليس": "hindsight_embed.control_center.service.list_profiles",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_نورماليز_بروفيل": "hindsight_embed.control_center.service.normalize_profile",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_هيلث": "hindsight_embed.control_center.service.health",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_هيلث_عرض": "hindsight_embed.control_center.service.HealthView",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_وي_ستاتوس": "hindsight_embed.control_center.service.ui_status",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_وي_ستاتوس_عرض": "hindsight_embed.control_center.service.UiStatusView",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_ينف_ملف_عرض": "hindsight_embed.control_center.service.EnvFileView",
    "هيندسيغت_يمبيد_كونترول_سينتير_ليفيسيكل_إيقاف_كونترول_سينتير": "hindsight_embed.control_center.lifecycle.stop_control_center",
    "هيندسيغت_يمبيد_كونترول_سينتير_ليفيسيكل_اقرأ_توكين": "hindsight_embed.control_center.lifecycle.read_token",
    "هيندسيغت_يمبيد_كونترول_سينتير_ليفيسيكل_بدء_كونترول_سينتير": "hindsight_embed.control_center.lifecycle.start_control_center",
    "هيندسيغت_يمبيد_كونترول_سينتير_ليفيسيكل_بويلد_ورل": "hindsight_embed.control_center.lifecycle.build_url",
    "هيندسيغت_يمبيد_كونترول_سينتير_ليفيسيكل_بيد_ملف": "hindsight_embed.control_center.lifecycle.pid_file",
    "هيندسيغت_يمبيد_كونترول_سينتير_ليفيسيكل_توكين_ملف": "hindsight_embed.control_center.lifecycle.token_file",
    "هيندسيغت_يمبيد_كونترول_سينتير_ليفيسيكل_جلب_ور_إنشاء_توكين": "hindsight_embed.control_center.lifecycle.get_or_create_token",
    "هيندسيغت_يمبيد_كونترول_سينتير_ليفيسيكل_ريسولف_كونترول_بورت": "hindsight_embed.control_center.lifecycle.resolve_control_port",
    "هيندسيغت_يمبيد_كونترول_سينتير_ليفيسيكل_سجل_ملف": "hindsight_embed.control_center.lifecycle.log_file",
    "هيندسيغت_يمبيد_كونترول_سينتير_ليفيسيكل_كونترول_بدء_نتيجة": "hindsight_embed.control_center.lifecycle.ControlStartResult",
    "هيندسيغت_يمبيد_كونترول_سينتير_ليفيسيكل_كونترول_ستاتوس": "hindsight_embed.control_center.lifecycle.ControlStatus",
    "هيندسيغت_يمبيد_كونترول_سينتير_ليفيسيكل_كونترول_ستاتوس_2": "hindsight_embed.control_center.lifecycle.control_status",
    "هيندسيغت_يمبيد_يمبيد_ماناجير_يمبيد_ماناجير": "hindsight_embed.embed_manager.EmbedManager",
    "هيندسيغت_يمبيد_يمبيد_ماناجير_يمبيد_ماناجير_إيقاف": "hindsight_embed.embed_manager.EmbedManager.stop",
    "هيندسيغت_يمبيد_يمبيد_ماناجير_يمبيد_ماناجير_جلب_داتاباس_ورل": "hindsight_embed.embed_manager.EmbedManager.get_database_url",
    "هيندسيغت_يمبيد_يمبيد_ماناجير_يمبيد_ماناجير_جلب_ورل": "hindsight_embed.embed_manager.EmbedManager.get_url",
    "هيندسيغت_يمبيد_يمبيد_ماناجير_يمبيد_ماناجير_ريسولف_داتاباس_ورل": "hindsight_embed.embed_manager.EmbedManager.resolve_database_url",
    "هيندسيغت_يمبيد_يمبيد_ماناجير_يمبيد_ماناجير_هل_رونينج": "hindsight_embed.embed_manager.EmbedManager.is_running",
    "هيندسيغت_يمبيد_يمبيد_ماناجير_يمبيد_ماناجير_ينسور_رونينج": "hindsight_embed.embed_manager.EmbedManager.ensure_running",
    "هيندسيغت_يمبيد_ينف_تيمبلات_حمّل_تيمبلات": "hindsight_embed.env_template.load_template",
    "هيندسيغت_يمبيد_ينف_تيمبلات_ريندير_إعداد": "hindsight_embed.env_template.render_config",
}

HINDSIGHT_EMBED_CONSTS = {
    "هيندسيغت_يمبيد_بروفيل_ماناجير_ENV_API_PORT": "hindsight_embed.profile_manager.ENV_API_PORT",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_ENV_CP_PORT": "hindsight_embed.profile_manager.ENV_CP_PORT",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_ENV_LOCK_مهلة": "hindsight_embed.profile_manager.ENV_LOCK_TIMEOUT",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_UI_PORT_وفسيت": "hindsight_embed.profile_manager.UI_PORT_OFFSET",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_افتراضي_LOCK_مهلة": "hindsight_embed.profile_manager.DEFAULT_LOCK_TIMEOUT",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_افتراضي_PORT": "hindsight_embed.profile_manager.DEFAULT_PORT",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بروفيل_PORT_BASE": "hindsight_embed.profile_manager.PROFILE_PORT_BASE",
    "هيندسيغت_يمبيد_بروفيل_ماناجير_بروفيل_PORT_RANGE": "hindsight_embed.profile_manager.PROFILE_PORT_RANGE",
    "هيندسيغت_يمبيد_دايمون_كلينت_CLI_ريليس_BASE_URL": "hindsight_embed.daemon_client.CLI_RELEASE_BASE_URL",
    "هيندسيغت_يمبيد_دايمون_كلينت_CLI_نوافذ_ASSET": "hindsight_embed.daemon_client.CLI_WINDOWS_ASSET",
    "هيندسيغت_يمبيد_دايمون_كلينت_CLI_ينستالير_URL": "hindsight_embed.daemon_client.CLI_INSTALLER_URL",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_ENV_دايمون_LOG_MAX_BYTES": "hindsight_embed.daemon_embed_manager.ENV_DAEMON_LOG_MAX_BYTES",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_ENV_دايمون_LOG_باكوب_COUNT": "hindsight_embed.daemon_embed_manager.ENV_DAEMON_LOG_BACKUP_COUNT",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_PORT_هيلث_CHECK_ينتيرفال": "hindsight_embed.daemon_embed_manager.PORT_HEALTH_CHECK_INTERVAL",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_PORT_هيلث_GRACE_مهلة": "hindsight_embed.daemon_embed_manager.PORT_HEALTH_GRACE_TIMEOUT",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_PROBE_كونيكت_مهلة": "hindsight_embed.daemon_embed_manager.PROBE_CONNECT_TIMEOUT",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_UI_LOG_TAIL_LINES": "hindsight_embed.daemon_embed_manager.UI_LOG_TAIL_LINES",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_UI_دونلود_HINT_AFTER": "hindsight_embed.daemon_embed_manager.UI_DOWNLOAD_HINT_AFTER",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_UI_ستارتوب_مهلة": "hindsight_embed.daemon_embed_manager.UI_STARTUP_TIMEOUT",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_افتراضي_دايمون_IDLE_مهلة": "hindsight_embed.daemon_embed_manager.DEFAULT_DAEMON_IDLE_TIMEOUT",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_افتراضي_دايمون_LOG_MAX_BYTES": "hindsight_embed.daemon_embed_manager.DEFAULT_DAEMON_LOG_MAX_BYTES",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_افتراضي_دايمون_LOG_باكوب_COUNT": "hindsight_embed.daemon_embed_manager.DEFAULT_DAEMON_LOG_BACKUP_COUNT",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_بريفياوس_دايمون_EXIT_مهلة": "hindsight_embed.daemon_embed_manager.PREVIOUS_DAEMON_EXIT_TIMEOUT",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_دايمون_ستارتوب_تيرمينات_مهلة": "hindsight_embed.daemon_embed_manager.DAEMON_STARTUP_TERMINATE_TIMEOUT",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_دايمون_ستارتوب_مهلة": "hindsight_embed.daemon_embed_manager.DAEMON_STARTUP_TIMEOUT",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_ليفينيس_PROBE_مهلة": "hindsight_embed.daemon_embed_manager.LIVENESS_PROBE_TIMEOUT",
    "هيندسيغت_يمبيد_دايمون_يمبيد_ماناجير_هيلث_PROBE_مهلة": "hindsight_embed.daemon_embed_manager.HEALTH_PROBE_TIMEOUT",
    "هيندسيغت_يمبيد_كلي_ENV_LLM_API_KEY": "hindsight_embed.cli.ENV_LLM_API_KEY",
    "هيندسيغت_يمبيد_كلي_ENV_LLM_بروفيدير": "hindsight_embed.cli.ENV_LLM_PROVIDER",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_API_KEY_ونتشانجيد": "hindsight_embed.control_center.service.API_KEY_UNCHANGED",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_ENV_API_PORT": "hindsight_embed.control_center.service.ENV_API_PORT",
    "هيندسيغت_يمبيد_كونترول_سينتير_سيرفيك_ENV_CP_PORT": "hindsight_embed.control_center.service.ENV_CP_PORT",
    "هيندسيغت_يمبيد_كونترول_سينتير_كونترول_PORT_افتراضي": "hindsight_embed.control_center.CONTROL_PORT_DEFAULT",
    "هيندسيغت_يمبيد_كونترول_سينتير_ليفيسيكل_ENV_كونترول_PORT": "hindsight_embed.control_center.lifecycle.ENV_CONTROL_PORT",
    "هيندسيغت_يمبيد_كونترول_سينتير_ليفيسيكل_كونترول_PORT_افتراضي": "hindsight_embed.control_center.lifecycle.CONTROL_PORT_DEFAULT",
}

IMPORT_MODULES = ['hindsight_embed', 'hindsight_embed.cli', 'hindsight_embed.control_center', 'hindsight_embed.control_center.lifecycle', 'hindsight_embed.control_center.providers', 'hindsight_embed.control_center.server', 'hindsight_embed.control_center.service', 'hindsight_embed.daemon_client', 'hindsight_embed.daemon_embed_manager', 'hindsight_embed.embed_manager', 'hindsight_embed.env_template', 'hindsight_embed.profile_manager']
IMPORT_CHECK = r"(?<![\w.])(?:hindsight_embed)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HINDSIGHT_EMBED_HELP = [
    "# hindsight_embed - مكتبة hindsight_embed للغة APL",
]

_HINDSIGHT_EMBED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hindsight_embed_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HINDSIGHT_EMBED_CONSTS:
        return HINDSIGHT_EMBED_CONSTS[word]
    if word in HINDSIGHT_EMBED_FUNCS:
        return HINDSIGHT_EMBED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HINDSIGHT_EMBED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HINDSIGHT_EMBED_TOKEN.sub(_hindsight_embed_replace, text)
