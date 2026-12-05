"""مولّد تلقائياً — مكتبة osprofiler لـ APL.

مكتبة osprofiler للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية osprofiler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSPROFILER_FUNCS = {
    "وسبروفيلير_بروفيلير_إيقاف": "osprofiler.profiler.stop",
    "وسبروفيلير_بروفيلير_بدء": "osprofiler.profiler.start",
    "وسبروفيلير_بروفيلير_تراسيد_ميتا": "osprofiler.profiler.TracedMeta",
    "وسبروفيلير_بروفيلير_تراك": "osprofiler.profiler.Trace",
    "وسبروفيلير_بروفيلير_تراك_2": "osprofiler.profiler.trace",
    "وسبروفيلير_بروفيلير_تراك_كلس": "osprofiler.profiler.trace_cls",
    "وسبروفيلير_بروفيلير_جلب": "osprofiler.profiler.get",
    "وسبروفيلير_بروفيلير_كلين": "osprofiler.profiler.clean",
    "وسبروفيلير_بروفيلير_ينيت": "osprofiler.profiler.init",
    "وسبروفيلير_دريفيرس_أساس_جلب_دريفير": "osprofiler.drivers.base.get_driver",
    "وسبروفيلير_دريفيرس_أساس_دريفير": "osprofiler.drivers.base.Driver",
    "وسبروفيلير_دريفيرس_أساس_دريفير_جلب_اسم": "osprofiler.drivers.base.Driver.get_name",
    "وسبروفيلير_دريفيرس_أساس_دريفير_جلب_ريبورت": "osprofiler.drivers.base.Driver.get_report",
    "وسبروفيلير_دريفيرس_أساس_دريفير_قائمة_تراسيس": "osprofiler.drivers.base.Driver.list_traces",
    "وسبروفيلير_دريفيرس_أساس_دريفير_قائمة_خطأ_تراسيس": "osprofiler.drivers.base.Driver.list_error_traces",
    "وسبروفيلير_دريفيرس_أساس_دريفير_نوتيفي": "osprofiler.drivers.base.Driver.notify",
    "وسبروفيلير_دريفيرس_جايجير_جايجير": "osprofiler.drivers.jaeger.Jaeger",
    "وسبروفيلير_دريفيرس_جايجير_جايجير_جلب_اسم": "osprofiler.drivers.jaeger.Jaeger.get_name",
    "وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس": "osprofiler.drivers.redis_driver.Redis",
    "وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس_جلب_اسم": "osprofiler.drivers.redis_driver.Redis.get_name",
    "وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس_جلب_ريبورت": "osprofiler.drivers.redis_driver.Redis.get_report",
    "وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس_سينتينيل": "osprofiler.drivers.redis_driver.RedisSentinel",
    "وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس_سينتينيل_جلب_اسم": "osprofiler.drivers.redis_driver.RedisSentinel.get_name",
    "وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس_قائمة_تراسيس": "osprofiler.drivers.redis_driver.Redis.list_traces",
    "وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس_قائمة_خطأ_تراسيس": "osprofiler.drivers.redis_driver.Redis.list_error_traces",
    "وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس_نوتيفي": "osprofiler.drivers.redis_driver.Redis.notify",
    "وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس_نوتيفي_خطأ_تراك": "osprofiler.drivers.redis_driver.Redis.notify_error_trace",
    "وسبروفيلير_دريفيرس_سقلالتشيمي_دريفير_SQL_التشيمي_دريفير": "osprofiler.drivers.sqlalchemy_driver.SQLAlchemyDriver",
    "وسبروفيلير_دريفيرس_سقلالتشيمي_دريفير_SQL_التشيمي_دريفير_جلب_اسم": "osprofiler.drivers.sqlalchemy_driver.SQLAlchemyDriver.get_name",
    "وسبروفيلير_دريفيرس_سقلالتشيمي_دريفير_SQL_التشيمي_دريفير_جلب_ريبورت": "osprofiler.drivers.sqlalchemy_driver.SQLAlchemyDriver.get_report",
    "وسبروفيلير_دريفيرس_سقلالتشيمي_دريفير_SQL_التشيمي_دريفير_قائمة_تراسيس": "osprofiler.drivers.sqlalchemy_driver.SQLAlchemyDriver.list_traces",
    "وسبروفيلير_دريفيرس_سقلالتشيمي_دريفير_SQL_التشيمي_دريفير_نوتيفي": "osprofiler.drivers.sqlalchemy_driver.SQLAlchemyDriver.notify",
    "وسبروفيلير_دريفيرس_سقلالتشيمي_موديلس_أساس": "osprofiler.drivers.sqlalchemy.models.Base",
    "وسبروفيلير_دريفيرس_سقلالتشيمي_موديلس_بيانات": "osprofiler.drivers.sqlalchemy.models.Data",
    "وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_دريفير": "osprofiler.drivers.loginsight.LogInsightDriver",
    "وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_دريفير_جلب_اسم": "osprofiler.drivers.loginsight.LogInsightDriver.get_name",
    "وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_دريفير_جلب_ريبورت": "osprofiler.drivers.loginsight.LogInsightDriver.get_report",
    "وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_دريفير_نوتيفي": "osprofiler.drivers.loginsight.LogInsightDriver.notify",
    "وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت": "osprofiler.drivers.loginsight.LogInsightClient",
    "وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت_سيند_يفينت": "osprofiler.drivers.loginsight.LogInsightClient.send_event",
    "وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت_كويري_يفينتس": "osprofiler.drivers.loginsight.LogInsightClient.query_events",
    "وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت_لوجين": "osprofiler.drivers.loginsight.LogInsightClient.login",
    "وسبروفيلير_دريفيرس_مونجودب_مونجو_DB": "osprofiler.drivers.mongodb.MongoDB",
    "وسبروفيلير_دريفيرس_مونجودب_مونجو_DB_جلب_اسم": "osprofiler.drivers.mongodb.MongoDB.get_name",
    "وسبروفيلير_دريفيرس_مونجودب_مونجو_DB_جلب_ريبورت": "osprofiler.drivers.mongodb.MongoDB.get_report",
    "وسبروفيلير_دريفيرس_مونجودب_مونجو_DB_قائمة_تراسيس": "osprofiler.drivers.mongodb.MongoDB.list_traces",
    "وسبروفيلير_دريفيرس_مونجودب_مونجو_DB_قائمة_خطأ_تراسيس": "osprofiler.drivers.mongodb.MongoDB.list_error_traces",
    "وسبروفيلير_دريفيرس_مونجودب_مونجو_DB_نوتيفي": "osprofiler.drivers.mongodb.MongoDB.notify",
    "وسبروفيلير_دريفيرس_مونجودب_مونجو_DB_نوتيفي_خطأ_تراك": "osprofiler.drivers.mongodb.MongoDB.notify_error_trace",
    "وسبروفيلير_دريفيرس_ميساجينج_سيجنال_هاندلير": "osprofiler.drivers.messaging.signal_handler",
    "وسبروفيلير_دريفيرس_ميساجينج_سيجنال_يكسيت": "osprofiler.drivers.messaging.SignalExit",
    "وسبروفيلير_دريفيرس_ميساجينج_ميساجينج": "osprofiler.drivers.messaging.Messaging",
    "وسبروفيلير_دريفيرس_ميساجينج_ميساجينج_جلب_اسم": "osprofiler.drivers.messaging.Messaging.get_name",
    "وسبروفيلير_دريفيرس_ميساجينج_ميساجينج_جلب_ريبورت": "osprofiler.drivers.messaging.Messaging.get_report",
    "وسبروفيلير_دريفيرس_ميساجينج_ميساجينج_نوتيفي": "osprofiler.drivers.messaging.Messaging.notify",
    "وسبروفيلير_دريفيرس_ميساجينج_نوتيفي_يندبوينت": "osprofiler.drivers.messaging.NotifyEndpoint",
    "وسبروفيلير_دريفيرس_ميساجينج_نوتيفي_يندبوينت_جلب_آخر_اقرأ_وقت": "osprofiler.drivers.messaging.NotifyEndpoint.get_last_read_time",
    "وسبروفيلير_دريفيرس_ميساجينج_نوتيفي_يندبوينت_جلب_ميساجيس": "osprofiler.drivers.messaging.NotifyEndpoint.get_messages",
    "وسبروفيلير_دريفيرس_ميساجينج_نوتيفي_يندبوينت_معلومات": "osprofiler.drivers.messaging.NotifyEndpoint.info",
    "وسبروفيلير_دريفيرس_وتلب_OTLP": "osprofiler.drivers.otlp.OTLP",
    "وسبروفيلير_دريفيرس_وتلب_OTLP_إنشاء_سبان_تاجس": "osprofiler.drivers.otlp.OTLP.create_span_tags",
    "وسبروفيلير_دريفيرس_وتلب_OTLP_جلب_اسم": "osprofiler.drivers.otlp.OTLP.get_name",
    "وسبروفيلير_دريفيرس_وتلب_OTLP_جلب_ريبورت": "osprofiler.drivers.otlp.OTLP.get_report",
    "وسبروفيلير_دريفيرس_وتلب_OTLP_قائمة_تراسيس": "osprofiler.drivers.otlp.OTLP.list_traces",
    "وسبروفيلير_دريفيرس_وتلب_OTLP_قائمة_خطأ_تراسيس": "osprofiler.drivers.otlp.OTLP.list_error_traces",
    "وسبروفيلير_دريفيرس_وتلب_OTLP_نوتيفي": "osprofiler.drivers.otlp.OTLP.notify",
    "وسبروفيلير_دريفيرس_يلاستيكسيرتش_دريفير_يلاستيكسيرتش_دريفير": "osprofiler.drivers.elasticsearch_driver.ElasticsearchDriver",
    "وسبروفيلير_دريفيرس_يلاستيكسيرتش_دريفير_يلاستيكسيرتش_دريفير_جلب_اسم": "osprofiler.drivers.elasticsearch_driver.ElasticsearchDriver.get_name",
    "وسبروفيلير_دريفيرس_يلاستيكسيرتش_دريفير_يلاستيكسيرتش_دريفير_جلب_ريبورت": "osprofiler.drivers.elasticsearch_driver.ElasticsearchDriver.get_report",
    "وسبروفيلير_دريفيرس_يلاستيكسيرتش_دريفير_يلاستيكسيرتش_دريفير_قائمة_تراسيس": "osprofiler.drivers.elasticsearch_driver.ElasticsearchDriver.list_traces",
    "وسبروفيلير_دريفيرس_يلاستيكسيرتش_دريفير_يلاستيكسيرتش_دريفير_قائمة_خطأ_تراسيس": "osprofiler.drivers.elasticsearch_driver.ElasticsearchDriver.list_error_traces",
    "وسبروفيلير_دريفيرس_يلاستيكسيرتش_دريفير_يلاستيكسيرتش_دريفير_نوتيفي": "osprofiler.drivers.elasticsearch_driver.ElasticsearchDriver.notify",
    "وسبروفيلير_دريفيرس_يلاستيكسيرتش_دريفير_يلاستيكسيرتش_دريفير_نوتيفي_خطأ_تراك": "osprofiler.drivers.elasticsearch_driver.ElasticsearchDriver.notify_error_trace",
    "وسبروفيلير_ريكويستس_سيند": "osprofiler.requests.send",
    "وسبروفيلير_ريكويستس_ينابل": "osprofiler.requests.enable",
    "وسبروفيلير_سقلالتشيمي_أضف_تراسينج": "osprofiler.sqlalchemy.add_tracing",
    "وسبروفيلير_سقلالتشيمي_ديسابل": "osprofiler.sqlalchemy.disable",
    "وسبروفيلير_سقلالتشيمي_هاندل_خطأ": "osprofiler.sqlalchemy.handle_error",
    "وسبروفيلير_سقلالتشيمي_وراب_سيسيون": "osprofiler.sqlalchemy.wrap_session",
    "وسبروفيلير_سقلالتشيمي_ينابل": "osprofiler.sqlalchemy.enable",
    "وسبروفيلير_كمد_شيل_OS_بروفيلير_شيل": "osprofiler.cmd.shell.OSProfilerShell",
    "وسبروفيلير_كمد_شيل_مين": "osprofiler.cmd.shell.main",
    "وسبروفيلير_كمد_كليوتيلس_أضف_ارج": "osprofiler.cmd.cliutils.add_arg",
    "وسبروفيلير_كمد_كليوتيلس_ارج": "osprofiler.cmd.cliutils.arg",
    "وسبروفيلير_كمد_كليوتيلس_ينف": "osprofiler.cmd.cliutils.env",
    "وسبروفيلير_كمد_كوماندس_أساس_كوماند": "osprofiler.cmd.commands.BaseCommand",
    "وسبروفيلير_كمد_كوماندس_تراك_كوماندس": "osprofiler.cmd.commands.TraceCommands",
    "وسبروفيلير_كمد_كوماندس_تراك_كوماندس_شو": "osprofiler.cmd.commands.TraceCommands.show",
    "وسبروفيلير_كمد_كوماندس_تراك_كوماندس_قائمة": "osprofiler.cmd.commands.TraceCommands.list",
    "وسبروفيلير_نوتيفير_إنشاء": "osprofiler.notifier.create",
    "وسبروفيلير_نوتيفير_امسح_نوتيفير_ذاكرة_مؤقتة": "osprofiler.notifier.clear_notifier_cache",
    "وسبروفيلير_نوتيفير_جلب": "osprofiler.notifier.get",
    "وسبروفيلير_نوتيفير_ضبط": "osprofiler.notifier.set",
    "وسبروفيلير_نوتيفير_نوتيفي": "osprofiler.notifier.notify",
    "وسبروفيلير_وبتس_ديسابل_ويب_تراك": "osprofiler.opts.disable_web_trace",
    "وسبروفيلير_وبتس_ضبط_ديفاولتس": "osprofiler.opts.set_defaults",
    "وسبروفيلير_وبتس_قائمة_وبتس": "osprofiler.opts.list_opts",
    "وسبروفيلير_وبتس_هل_تراك_ينابليد": "osprofiler.opts.is_trace_enabled",
    "وسبروفيلير_وبتس_هل_دب_تراك_ينابليد": "osprofiler.opts.is_db_trace_enabled",
    "وسبروفيلير_وبتس_ينابل_ويب_تراك": "osprofiler.opts.enable_web_trace",
    "وسبروفيلير_ويب_جلب_تراك_يد_هيديرس": "osprofiler.web.get_trace_id_headers",
    "وسبروفيلير_ويب_ديسابل": "osprofiler.web.disable",
    "وسبروفيلير_ويب_وسجي_ميدليوار": "osprofiler.web.WsgiMiddleware",
    "وسبروفيلير_ويب_وسجي_ميدليوار_فاكتوري": "osprofiler.web.WsgiMiddleware.factory",
    "وسبروفيلير_ويب_ينابل": "osprofiler.web.enable",
    "وسبروفيلير_يكسك_سجل_ينسيغت_API_خطأ": "osprofiler.exc.LogInsightAPIError",
    "وسبروفيلير_يكسك_سجل_ينسيغت_لوجين_مهلة": "osprofiler.exc.LogInsightLoginTimeout",
    "وسبروفيلير_يكسك_كوماند_خطأ": "osprofiler.exc.CommandError",
    "وسبروفيلير_ينيتياليزير_ينيت_فروم_كونف": "osprofiler.initializer.init_from_conf",
}

OSPROFILER_CONSTS = {
    "وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت_LI_وسبروفيلير_AGENT_ID": "osprofiler.drivers.loginsight.LogInsightClient.LI_OSPROFILER_AGENT_ID",
    "وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت_QUERY_يفينتس_BASE_PATH": "osprofiler.drivers.loginsight.LogInsightClient.QUERY_EVENTS_BASE_PATH",
    "وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت_سيسيونس_PATH": "osprofiler.drivers.loginsight.LogInsightClient.SESSIONS_PATH",
    "وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت_كورينت_سيسيونس_PATH": "osprofiler.drivers.loginsight.LogInsightClient.CURRENT_SESSIONS_PATH",
    "وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت_يفينتس_ينجيست_PATH": "osprofiler.drivers.loginsight.LogInsightClient.EVENTS_INGEST_PATH",
    "وسبروفيلير_ويب_TYPE_تشيكينج": "osprofiler.web.TYPE_CHECKING",
    "وسبروفيلير_ويب_X_TRACE_HMAC": "osprofiler.web.X_TRACE_HMAC",
    "وسبروفيلير_ويب_X_TRACE_INFO": "osprofiler.web.X_TRACE_INFO",
}

IMPORT_MODULES = ['osprofiler', 'osprofiler.cmd.cliutils', 'osprofiler.cmd.commands', 'osprofiler.cmd.shell', 'osprofiler.drivers.base', 'osprofiler.drivers.elasticsearch_driver', 'osprofiler.drivers.jaeger', 'osprofiler.drivers.loginsight', 'osprofiler.drivers.messaging', 'osprofiler.drivers.mongodb', 'osprofiler.drivers.otlp', 'osprofiler.drivers.redis_driver', 'osprofiler.drivers.sqlalchemy.models', 'osprofiler.drivers.sqlalchemy_driver', 'osprofiler.exc', 'osprofiler.initializer', 'osprofiler.notifier', 'osprofiler.opts', 'osprofiler.profiler', 'osprofiler.requests', 'osprofiler.sqlalchemy', 'osprofiler.web']
IMPORT_CHECK = r"(?<![\w.])(?:osprofiler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSPROFILER_HELP = [
    "# osprofiler - مكتبة osprofiler للغة APL",
]

_OSPROFILER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _osprofiler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSPROFILER_CONSTS:
        return OSPROFILER_CONSTS[word]
    if word in OSPROFILER_FUNCS:
        return OSPROFILER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSPROFILER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSPROFILER_TOKEN.sub(_osprofiler_replace, text)
