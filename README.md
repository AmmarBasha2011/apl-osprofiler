# مكتبة osprofiler للغة APL

مكتبة osprofiler للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `osprofiler`.

## التثبيت

```
عمار مكتبة تحميل osprofiler
```

أو من داخل مشروعك:

```apl
استورد osprofiler
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `osprofiler`، فلازم تكون متسطبة:

```
pip install osprofiler
```

## الكلمات اللي بتضيفها

**117 عنصراً عربياً** (الدوال: 109، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسبروفيلير_بروفيلير_إيقاف` | `osprofiler.profiler.stop` | دالة |
| `وسبروفيلير_بروفيلير_بدء` | `osprofiler.profiler.start` | دالة |
| `وسبروفيلير_بروفيلير_تراسيد_ميتا` | `osprofiler.profiler.TracedMeta` | دالة |
| `وسبروفيلير_بروفيلير_تراك` | `osprofiler.profiler.Trace` | دالة |
| `وسبروفيلير_بروفيلير_تراك_2` | `osprofiler.profiler.trace` | دالة |
| `وسبروفيلير_بروفيلير_تراك_كلس` | `osprofiler.profiler.trace_cls` | دالة |
| `وسبروفيلير_بروفيلير_جلب` | `osprofiler.profiler.get` | دالة |
| `وسبروفيلير_بروفيلير_كلين` | `osprofiler.profiler.clean` | دالة |
| `وسبروفيلير_بروفيلير_ينيت` | `osprofiler.profiler.init` | دالة |
| `وسبروفيلير_دريفيرس_أساس_جلب_دريفير` | `osprofiler.drivers.base.get_driver` | دالة |
| `وسبروفيلير_دريفيرس_أساس_دريفير` | `osprofiler.drivers.base.Driver` | دالة |
| `وسبروفيلير_دريفيرس_أساس_دريفير_جلب_اسم` | `osprofiler.drivers.base.Driver.get_name` | دالة |
| `وسبروفيلير_دريفيرس_أساس_دريفير_جلب_ريبورت` | `osprofiler.drivers.base.Driver.get_report` | دالة |
| `وسبروفيلير_دريفيرس_أساس_دريفير_قائمة_تراسيس` | `osprofiler.drivers.base.Driver.list_traces` | دالة |
| `وسبروفيلير_دريفيرس_أساس_دريفير_قائمة_خطأ_تراسيس` | `osprofiler.drivers.base.Driver.list_error_traces` | دالة |
| `وسبروفيلير_دريفيرس_أساس_دريفير_نوتيفي` | `osprofiler.drivers.base.Driver.notify` | دالة |
| `وسبروفيلير_دريفيرس_جايجير_جايجير` | `osprofiler.drivers.jaeger.Jaeger` | دالة |
| `وسبروفيلير_دريفيرس_جايجير_جايجير_جلب_اسم` | `osprofiler.drivers.jaeger.Jaeger.get_name` | دالة |
| `وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس` | `osprofiler.drivers.redis_driver.Redis` | دالة |
| `وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس_جلب_اسم` | `osprofiler.drivers.redis_driver.Redis.get_name` | دالة |
| `وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس_جلب_ريبورت` | `osprofiler.drivers.redis_driver.Redis.get_report` | دالة |
| `وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس_سينتينيل` | `osprofiler.drivers.redis_driver.RedisSentinel` | دالة |
| `وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس_سينتينيل_جلب_اسم` | `osprofiler.drivers.redis_driver.RedisSentinel.get_name` | دالة |
| `وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس_قائمة_تراسيس` | `osprofiler.drivers.redis_driver.Redis.list_traces` | دالة |
| `وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس_قائمة_خطأ_تراسيس` | `osprofiler.drivers.redis_driver.Redis.list_error_traces` | دالة |
| `وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس_نوتيفي` | `osprofiler.drivers.redis_driver.Redis.notify` | دالة |
| `وسبروفيلير_دريفيرس_ريديس_دريفير_ريديس_نوتيفي_خطأ_تراك` | `osprofiler.drivers.redis_driver.Redis.notify_error_trace` | دالة |
| `وسبروفيلير_دريفيرس_سقلالتشيمي_دريفير_SQL_التشيمي_دريفير` | `osprofiler.drivers.sqlalchemy_driver.SQLAlchemyDriver` | دالة |
| `وسبروفيلير_دريفيرس_سقلالتشيمي_دريفير_SQL_التشيمي_دريفير_جلب_اسم` | `osprofiler.drivers.sqlalchemy_driver.SQLAlchemyDriver.get_name` | دالة |
| `وسبروفيلير_دريفيرس_سقلالتشيمي_دريفير_SQL_التشيمي_دريفير_جلب_ريبورت` | `osprofiler.drivers.sqlalchemy_driver.SQLAlchemyDriver.get_report` | دالة |
| `وسبروفيلير_دريفيرس_سقلالتشيمي_دريفير_SQL_التشيمي_دريفير_قائمة_تراسيس` | `osprofiler.drivers.sqlalchemy_driver.SQLAlchemyDriver.list_traces` | دالة |
| `وسبروفيلير_دريفيرس_سقلالتشيمي_دريفير_SQL_التشيمي_دريفير_نوتيفي` | `osprofiler.drivers.sqlalchemy_driver.SQLAlchemyDriver.notify` | دالة |
| `وسبروفيلير_دريفيرس_سقلالتشيمي_موديلس_أساس` | `osprofiler.drivers.sqlalchemy.models.Base` | دالة |
| `وسبروفيلير_دريفيرس_سقلالتشيمي_موديلس_بيانات` | `osprofiler.drivers.sqlalchemy.models.Data` | دالة |
| `وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_دريفير` | `osprofiler.drivers.loginsight.LogInsightDriver` | دالة |
| `وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_دريفير_جلب_اسم` | `osprofiler.drivers.loginsight.LogInsightDriver.get_name` | دالة |
| `وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_دريفير_جلب_ريبورت` | `osprofiler.drivers.loginsight.LogInsightDriver.get_report` | دالة |
| `وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_دريفير_نوتيفي` | `osprofiler.drivers.loginsight.LogInsightDriver.notify` | دالة |
| `وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت` | `osprofiler.drivers.loginsight.LogInsightClient` | دالة |
| `وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت_سيند_يفينت` | `osprofiler.drivers.loginsight.LogInsightClient.send_event` | دالة |
| `وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت_كويري_يفينتس` | `osprofiler.drivers.loginsight.LogInsightClient.query_events` | دالة |
| `وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت_لوجين` | `osprofiler.drivers.loginsight.LogInsightClient.login` | دالة |
| `وسبروفيلير_دريفيرس_مونجودب_مونجو_DB` | `osprofiler.drivers.mongodb.MongoDB` | دالة |
| `وسبروفيلير_دريفيرس_مونجودب_مونجو_DB_جلب_اسم` | `osprofiler.drivers.mongodb.MongoDB.get_name` | دالة |
| `وسبروفيلير_دريفيرس_مونجودب_مونجو_DB_جلب_ريبورت` | `osprofiler.drivers.mongodb.MongoDB.get_report` | دالة |
| `وسبروفيلير_دريفيرس_مونجودب_مونجو_DB_قائمة_تراسيس` | `osprofiler.drivers.mongodb.MongoDB.list_traces` | دالة |
| `وسبروفيلير_دريفيرس_مونجودب_مونجو_DB_قائمة_خطأ_تراسيس` | `osprofiler.drivers.mongodb.MongoDB.list_error_traces` | دالة |
| `وسبروفيلير_دريفيرس_مونجودب_مونجو_DB_نوتيفي` | `osprofiler.drivers.mongodb.MongoDB.notify` | دالة |
| `وسبروفيلير_دريفيرس_مونجودب_مونجو_DB_نوتيفي_خطأ_تراك` | `osprofiler.drivers.mongodb.MongoDB.notify_error_trace` | دالة |
| `وسبروفيلير_دريفيرس_ميساجينج_سيجنال_هاندلير` | `osprofiler.drivers.messaging.signal_handler` | دالة |
| `وسبروفيلير_دريفيرس_ميساجينج_سيجنال_يكسيت` | `osprofiler.drivers.messaging.SignalExit` | دالة |
| `وسبروفيلير_دريفيرس_ميساجينج_ميساجينج` | `osprofiler.drivers.messaging.Messaging` | دالة |
| `وسبروفيلير_دريفيرس_ميساجينج_ميساجينج_جلب_اسم` | `osprofiler.drivers.messaging.Messaging.get_name` | دالة |
| `وسبروفيلير_دريفيرس_ميساجينج_ميساجينج_جلب_ريبورت` | `osprofiler.drivers.messaging.Messaging.get_report` | دالة |
| `وسبروفيلير_دريفيرس_ميساجينج_ميساجينج_نوتيفي` | `osprofiler.drivers.messaging.Messaging.notify` | دالة |
| `وسبروفيلير_دريفيرس_ميساجينج_نوتيفي_يندبوينت` | `osprofiler.drivers.messaging.NotifyEndpoint` | دالة |
| `وسبروفيلير_دريفيرس_ميساجينج_نوتيفي_يندبوينت_جلب_آخر_اقرأ_وقت` | `osprofiler.drivers.messaging.NotifyEndpoint.get_last_read_time` | دالة |
| `وسبروفيلير_دريفيرس_ميساجينج_نوتيفي_يندبوينت_جلب_ميساجيس` | `osprofiler.drivers.messaging.NotifyEndpoint.get_messages` | دالة |
| `وسبروفيلير_دريفيرس_ميساجينج_نوتيفي_يندبوينت_معلومات` | `osprofiler.drivers.messaging.NotifyEndpoint.info` | دالة |
| `وسبروفيلير_دريفيرس_وتلب_OTLP` | `osprofiler.drivers.otlp.OTLP` | دالة |
| `وسبروفيلير_دريفيرس_وتلب_OTLP_إنشاء_سبان_تاجس` | `osprofiler.drivers.otlp.OTLP.create_span_tags` | دالة |
| `وسبروفيلير_دريفيرس_وتلب_OTLP_جلب_اسم` | `osprofiler.drivers.otlp.OTLP.get_name` | دالة |
| `وسبروفيلير_دريفيرس_وتلب_OTLP_جلب_ريبورت` | `osprofiler.drivers.otlp.OTLP.get_report` | دالة |
| `وسبروفيلير_دريفيرس_وتلب_OTLP_قائمة_تراسيس` | `osprofiler.drivers.otlp.OTLP.list_traces` | دالة |
| `وسبروفيلير_دريفيرس_وتلب_OTLP_قائمة_خطأ_تراسيس` | `osprofiler.drivers.otlp.OTLP.list_error_traces` | دالة |
| `وسبروفيلير_دريفيرس_وتلب_OTLP_نوتيفي` | `osprofiler.drivers.otlp.OTLP.notify` | دالة |
| `وسبروفيلير_دريفيرس_يلاستيكسيرتش_دريفير_يلاستيكسيرتش_دريفير` | `osprofiler.drivers.elasticsearch_driver.ElasticsearchDriver` | دالة |
| `وسبروفيلير_دريفيرس_يلاستيكسيرتش_دريفير_يلاستيكسيرتش_دريفير_جلب_اسم` | `osprofiler.drivers.elasticsearch_driver.ElasticsearchDriver.get_name` | دالة |
| `وسبروفيلير_دريفيرس_يلاستيكسيرتش_دريفير_يلاستيكسيرتش_دريفير_جلب_ريبورت` | `osprofiler.drivers.elasticsearch_driver.ElasticsearchDriver.get_report` | دالة |
| `وسبروفيلير_دريفيرس_يلاستيكسيرتش_دريفير_يلاستيكسيرتش_دريفير_قائمة_تراسيس` | `osprofiler.drivers.elasticsearch_driver.ElasticsearchDriver.list_traces` | دالة |
| `وسبروفيلير_دريفيرس_يلاستيكسيرتش_دريفير_يلاستيكسيرتش_دريفير_قائمة_خطأ_تراسيس` | `osprofiler.drivers.elasticsearch_driver.ElasticsearchDriver.list_error_traces` | دالة |
| `وسبروفيلير_دريفيرس_يلاستيكسيرتش_دريفير_يلاستيكسيرتش_دريفير_نوتيفي` | `osprofiler.drivers.elasticsearch_driver.ElasticsearchDriver.notify` | دالة |
| `وسبروفيلير_دريفيرس_يلاستيكسيرتش_دريفير_يلاستيكسيرتش_دريفير_نوتيفي_خطأ_تراك` | `osprofiler.drivers.elasticsearch_driver.ElasticsearchDriver.notify_error_trace` | دالة |
| `وسبروفيلير_ريكويستس_سيند` | `osprofiler.requests.send` | دالة |
| `وسبروفيلير_ريكويستس_ينابل` | `osprofiler.requests.enable` | دالة |
| `وسبروفيلير_سقلالتشيمي_أضف_تراسينج` | `osprofiler.sqlalchemy.add_tracing` | دالة |
| `وسبروفيلير_سقلالتشيمي_ديسابل` | `osprofiler.sqlalchemy.disable` | دالة |
| `وسبروفيلير_سقلالتشيمي_هاندل_خطأ` | `osprofiler.sqlalchemy.handle_error` | دالة |
| `وسبروفيلير_سقلالتشيمي_وراب_سيسيون` | `osprofiler.sqlalchemy.wrap_session` | دالة |
| `وسبروفيلير_سقلالتشيمي_ينابل` | `osprofiler.sqlalchemy.enable` | دالة |
| `وسبروفيلير_كمد_شيل_OS_بروفيلير_شيل` | `osprofiler.cmd.shell.OSProfilerShell` | دالة |
| `وسبروفيلير_كمد_شيل_مين` | `osprofiler.cmd.shell.main` | دالة |
| `وسبروفيلير_كمد_كليوتيلس_أضف_ارج` | `osprofiler.cmd.cliutils.add_arg` | دالة |
| `وسبروفيلير_كمد_كليوتيلس_ارج` | `osprofiler.cmd.cliutils.arg` | دالة |
| `وسبروفيلير_كمد_كليوتيلس_ينف` | `osprofiler.cmd.cliutils.env` | دالة |
| `وسبروفيلير_كمد_كوماندس_أساس_كوماند` | `osprofiler.cmd.commands.BaseCommand` | دالة |
| `وسبروفيلير_كمد_كوماندس_تراك_كوماندس` | `osprofiler.cmd.commands.TraceCommands` | دالة |
| `وسبروفيلير_كمد_كوماندس_تراك_كوماندس_شو` | `osprofiler.cmd.commands.TraceCommands.show` | دالة |
| `وسبروفيلير_كمد_كوماندس_تراك_كوماندس_قائمة` | `osprofiler.cmd.commands.TraceCommands.list` | دالة |
| `وسبروفيلير_نوتيفير_إنشاء` | `osprofiler.notifier.create` | دالة |
| `وسبروفيلير_نوتيفير_امسح_نوتيفير_ذاكرة_مؤقتة` | `osprofiler.notifier.clear_notifier_cache` | دالة |
| `وسبروفيلير_نوتيفير_جلب` | `osprofiler.notifier.get` | دالة |
| `وسبروفيلير_نوتيفير_ضبط` | `osprofiler.notifier.set` | دالة |
| `وسبروفيلير_نوتيفير_نوتيفي` | `osprofiler.notifier.notify` | دالة |
| `وسبروفيلير_وبتس_ديسابل_ويب_تراك` | `osprofiler.opts.disable_web_trace` | دالة |
| `وسبروفيلير_وبتس_ضبط_ديفاولتس` | `osprofiler.opts.set_defaults` | دالة |
| `وسبروفيلير_وبتس_قائمة_وبتس` | `osprofiler.opts.list_opts` | دالة |
| `وسبروفيلير_وبتس_هل_تراك_ينابليد` | `osprofiler.opts.is_trace_enabled` | دالة |
| `وسبروفيلير_وبتس_هل_دب_تراك_ينابليد` | `osprofiler.opts.is_db_trace_enabled` | دالة |
| `وسبروفيلير_وبتس_ينابل_ويب_تراك` | `osprofiler.opts.enable_web_trace` | دالة |
| `وسبروفيلير_ويب_جلب_تراك_يد_هيديرس` | `osprofiler.web.get_trace_id_headers` | دالة |
| `وسبروفيلير_ويب_ديسابل` | `osprofiler.web.disable` | دالة |
| `وسبروفيلير_ويب_وسجي_ميدليوار` | `osprofiler.web.WsgiMiddleware` | دالة |
| `وسبروفيلير_ويب_وسجي_ميدليوار_فاكتوري` | `osprofiler.web.WsgiMiddleware.factory` | دالة |
| `وسبروفيلير_ويب_ينابل` | `osprofiler.web.enable` | دالة |
| `وسبروفيلير_يكسك_سجل_ينسيغت_API_خطأ` | `osprofiler.exc.LogInsightAPIError` | دالة |
| `وسبروفيلير_يكسك_سجل_ينسيغت_لوجين_مهلة` | `osprofiler.exc.LogInsightLoginTimeout` | دالة |
| `وسبروفيلير_يكسك_كوماند_خطأ` | `osprofiler.exc.CommandError` | دالة |
| `وسبروفيلير_ينيتياليزير_ينيت_فروم_كونف` | `osprofiler.initializer.init_from_conf` | دالة |
| `وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت_LI_وسبروفيلير_AGENT_ID` | `osprofiler.drivers.loginsight.LogInsightClient.LI_OSPROFILER_AGENT_ID` | ثابت |
| `وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت_QUERY_يفينتس_BASE_PATH` | `osprofiler.drivers.loginsight.LogInsightClient.QUERY_EVENTS_BASE_PATH` | ثابت |
| `وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت_سيسيونس_PATH` | `osprofiler.drivers.loginsight.LogInsightClient.SESSIONS_PATH` | ثابت |
| `وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت_كورينت_سيسيونس_PATH` | `osprofiler.drivers.loginsight.LogInsightClient.CURRENT_SESSIONS_PATH` | ثابت |
| `وسبروفيلير_دريفيرس_لوجينسيغت_سجل_ينسيغت_كلينت_يفينتس_ينجيست_PATH` | `osprofiler.drivers.loginsight.LogInsightClient.EVENTS_INGEST_PATH` | ثابت |
| `وسبروفيلير_ويب_TYPE_تشيكينج` | `osprofiler.web.TYPE_CHECKING` | ثابت |
| `وسبروفيلير_ويب_X_TRACE_HMAC` | `osprofiler.web.X_TRACE_HMAC` | ثابت |
| `وسبروفيلير_ويب_X_TRACE_INFO` | `osprofiler.web.X_TRACE_INFO` | ثابت |
