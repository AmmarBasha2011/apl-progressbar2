"""مولّد تلقائياً — مكتبة progressbar2 لـ APL.

أشرطة تقدم.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية progressbar، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROGRESSBAR2_FUNCS = {
    "بروغرس_بار_أساس_خطأ_ميتا": "progressbar.base.FalseMeta",
    "بروغرس_بار_أساس_ونديفينيد": "progressbar.base.Undefined",
    "بروغرس_بار_أساس_ونكنون_طول": "progressbar.base.UnknownLength",
    "بروغرس_بار_الجوريثمس_أسّي_موفينج_متوسط": "progressbar.algorithms.ExponentialMovingAverage",
    "بروغرس_بار_الجوريثمس_أسّي_موفينج_متوسط_حدّث": "progressbar.algorithms.ExponentialMovingAverage.update",
    "بروغرس_بار_الجوريثمس_داوبل_أسّي_موفينج_متوسط": "progressbar.algorithms.DoubleExponentialMovingAverage",
    "بروغرس_بار_الجوريثمس_داوبل_أسّي_موفينج_متوسط_حدّث": "progressbar.algorithms.DoubleExponentialMovingAverage.update",
    "بروغرس_بار_الجوريثمس_سموثينج_الجوريثم": "progressbar.algorithms.SmoothingAlgorithm",
    "بروغرس_بار_الجوريثمس_سموثينج_الجوريثم_حدّث": "progressbar.algorithms.SmoothingAlgorithm.update",
    "بروغرس_بار_بار_افتراضي_فد_ميكسين": "progressbar.bar.DefaultFdMixin",
    "بروغرس_بار_بار_افتراضي_فد_ميكسين_بدء": "progressbar.bar.DefaultFdMixin.start",
    "بروغرس_بار_بار_افتراضي_فد_ميكسين_برينت": "progressbar.bar.DefaultFdMixin.print",
    "بروغرس_بار_بار_افتراضي_فد_ميكسين_حدّث": "progressbar.bar.DefaultFdMixin.update",
    "بروغرس_بار_بار_افتراضي_فد_ميكسين_فينيش": "progressbar.bar.DefaultFdMixin.finish",
    "بروغرس_بار_بار_بروجريس_بار": "progressbar.bar.ProgressBar",
    "بروغرس_بار_بار_بروجريس_بار_أساس": "progressbar.bar.ProgressBarBase",
    "بروغرس_بار_بار_بروجريس_بار_افتراضي_ويدجيتس": "progressbar.bar.ProgressBar.default_widgets",
    "بروغرس_بار_بار_بروجريس_بار_التالي": "progressbar.bar.ProgressBar.next",
    "بروغرس_بار_بار_بروجريس_بار_بدء": "progressbar.bar.ProgressBar.start",
    "بروغرس_بار_بار_بروجريس_بار_بيانات": "progressbar.bar.ProgressBar.data",
    "بروغرس_بار_بار_بروجريس_بار_حدّث": "progressbar.bar.ProgressBar.update",
    "بروغرس_بار_بار_بروجريس_بار_فينيش": "progressbar.bar.ProgressBar.finish",
    "بروغرس_بار_بار_بروجريس_بار_ميكسين_أساس": "progressbar.bar.ProgressBarMixinBase",
    "بروغرس_بار_بار_بروجريس_بار_ميكسين_أساس_بدء": "progressbar.bar.ProgressBarMixinBase.start",
    "بروغرس_بار_بار_بروجريس_بار_ميكسين_أساس_بيانات": "progressbar.bar.ProgressBarMixinBase.data",
    "بروغرس_بار_بار_بروجريس_بار_ميكسين_أساس_جلب_آخر_حدّث_وقت": "progressbar.bar.ProgressBarMixinBase.get_last_update_time",
    "بروغرس_بار_بار_بروجريس_بار_ميكسين_أساس_حدّث": "progressbar.bar.ProgressBarMixinBase.update",
    "بروغرس_بار_بار_بروجريس_بار_ميكسين_أساس_ستارتيد": "progressbar.bar.ProgressBarMixinBase.started",
    "بروغرس_بار_بار_بروجريس_بار_ميكسين_أساس_ضبط_آخر_حدّث_وقت": "progressbar.bar.ProgressBarMixinBase.set_last_update_time",
    "بروغرس_بار_بار_بروجريس_بار_ميكسين_أساس_فينيش": "progressbar.bar.ProgressBarMixinBase.finish",
    "بروغرس_بار_بار_بروجريس_بار_ميكسين_أساس_فينيشيد": "progressbar.bar.ProgressBarMixinBase.finished",
    "بروغرس_بار_بار_بروجريس_بار_ينكريمينت": "progressbar.bar.ProgressBar.increment",
    "بروغرس_بار_بار_بروجريس_بار_ينيت": "progressbar.bar.ProgressBar.init",
    "بروغرس_بار_بار_بيانات_ترانسفير_بار": "progressbar.bar.DataTransferBar",
    "بروغرس_بار_بار_بيانات_ترانسفير_بار_افتراضي_ويدجيتس": "progressbar.bar.DataTransferBar.default_widgets",
    "بروغرس_بار_بار_ريسيزابل_ميكسين": "progressbar.bar.ResizableMixin",
    "بروغرس_بار_بار_ريسيزابل_ميكسين_فينيش": "progressbar.bar.ResizableMixin.finish",
    "بروغرس_بار_بار_ستد_ريديريكت_ميكسين": "progressbar.bar.StdRedirectMixin",
    "بروغرس_بار_بار_ستد_ريديريكت_ميكسين_بدء": "progressbar.bar.StdRedirectMixin.start",
    "بروغرس_بار_بار_ستد_ريديريكت_ميكسين_حدّث": "progressbar.bar.StdRedirectMixin.update",
    "بروغرس_بار_بار_ستد_ريديريكت_ميكسين_فينيش": "progressbar.bar.StdRedirectMixin.finish",
    "بروغرس_بار_بار_نول_بار": "progressbar.bar.NullBar",
    "بروغرس_بار_بار_نول_بار_بدء": "progressbar.bar.NullBar.start",
    "بروغرس_بار_بار_نول_بار_حدّث": "progressbar.bar.NullBar.update",
    "بروغرس_بار_بار_نول_بار_فينيش": "progressbar.bar.NullBar.finish",
    "بروغرس_بار_تيرمينال_تدفق_آخر_سطر_تدفق": "progressbar.terminal.stream.LastLineStream",
    "بروغرس_بار_تيرمينال_تدفق_آخر_سطر_تدفق_اقرأ": "progressbar.terminal.stream.LastLineStream.read",
    "بروغرس_بار_تيرمينال_تدفق_آخر_سطر_تدفق_اكتب": "progressbar.terminal.stream.LastLineStream.write",
    "بروغرس_بار_تيرمينال_تدفق_آخر_سطر_تدفق_ترونكات": "progressbar.terminal.stream.LastLineStream.truncate",
    "بروغرس_بار_تيرمينال_تدفق_آخر_سطر_تدفق_ريدابل": "progressbar.terminal.stream.LastLineStream.readable",
    "بروغرس_بار_تيرمينال_تدفق_آخر_سطر_تدفق_ريدلين": "progressbar.terminal.stream.LastLineStream.readline",
    "بروغرس_بار_تيرمينال_تدفق_آخر_سطر_تدفق_سيكابل": "progressbar.terminal.stream.LastLineStream.seekable",
    "بروغرس_بار_تيرمينال_تدفق_آخر_سطر_تدفق_وريتيلينيس": "progressbar.terminal.stream.LastLineStream.writelines",
    "بروغرس_بار_تيرمينال_تدفق_سطر_وفسيت_تدفق_غلاف": "progressbar.terminal.stream.LineOffsetStreamWrapper",
    "بروغرس_بار_تيرمينال_تدفق_سطر_وفسيت_تدفق_غلاف_اكتب": "progressbar.terminal.stream.LineOffsetStreamWrapper.write",
    "بروغرس_بار_تيرمينال_تدفق_نص_IO_اوتبوت_غلاف": "progressbar.terminal.stream.TextIOOutputWrapper",
    "بروغرس_بار_تيرمينال_تدفق_نص_IO_اوتبوت_غلاف_أغلق": "progressbar.terminal.stream.TextIOOutputWrapper.close",
    "بروغرس_بار_تيرمينال_تدفق_نص_IO_اوتبوت_غلاف_ابحث": "progressbar.terminal.stream.TextIOOutputWrapper.seek",
    "بروغرس_بار_تيرمينال_تدفق_نص_IO_اوتبوت_غلاف_اقرأ": "progressbar.terminal.stream.TextIOOutputWrapper.read",
    "بروغرس_بار_تيرمينال_تدفق_نص_IO_اوتبوت_غلاف_ترونكات": "progressbar.terminal.stream.TextIOOutputWrapper.truncate",
    "بروغرس_بار_تيرمينال_تدفق_نص_IO_اوتبوت_غلاف_تيل": "progressbar.terminal.stream.TextIOOutputWrapper.tell",
    "بروغرس_بار_تيرمينال_تدفق_نص_IO_اوتبوت_غلاف_ريدابل": "progressbar.terminal.stream.TextIOOutputWrapper.readable",
    "بروغرس_بار_تيرمينال_تدفق_نص_IO_اوتبوت_غلاف_ريدلين": "progressbar.terminal.stream.TextIOOutputWrapper.readline",
    "بروغرس_بار_تيرمينال_تدفق_نص_IO_اوتبوت_غلاف_ريدلينيس": "progressbar.terminal.stream.TextIOOutputWrapper.readlines",
    "بروغرس_بار_تيرمينال_تدفق_نص_IO_اوتبوت_غلاف_سيكابل": "progressbar.terminal.stream.TextIOOutputWrapper.seekable",
    "بروغرس_بار_تيرمينال_تدفق_نص_IO_اوتبوت_غلاف_فلوش": "progressbar.terminal.stream.TextIOOutputWrapper.flush",
    "بروغرس_بار_تيرمينال_تدفق_نص_IO_اوتبوت_غلاف_فيلينو": "progressbar.terminal.stream.TextIOOutputWrapper.fileno",
    "بروغرس_بار_تيرمينال_تدفق_نص_IO_اوتبوت_غلاف_وريتابل": "progressbar.terminal.stream.TextIOOutputWrapper.writable",
    "بروغرس_بار_تيرمينال_تدفق_نص_IO_اوتبوت_غلاف_وريتيلينيس": "progressbar.terminal.stream.TextIOOutputWrapper.writelines",
    "بروغرس_بار_تيرمينال_تدفق_نص_IO_اوتبوت_غلاف_يساتي": "progressbar.terminal.stream.TextIOOutputWrapper.isatty",
    "بروغرس_بار_تيرمينال_وس_سبيسيفيك_بوسيكس_جيتش": "progressbar.terminal.os_specific.posix.getch",
    "بروغرس_بار_شورتكوتس_بروجريسبار": "progressbar.shortcuts.progressbar",
    "بروغرس_بار_فاست_فاست_بروجريس_بار": "progressbar.fast.FastProgressBar",
    "بروغرس_بار_فاست_فاست_بروجريس_بار_افتراضي_ويدجيتس": "progressbar.fast.FastProgressBar.default_widgets",
    "بروغرس_بار_مولتي_رتّب_مفتاح": "progressbar.multi.SortKey",
    "بروغرس_بار_مولتي_مولتي_بار": "progressbar.multi.MultiBar",
    "بروغرس_بار_مولتي_مولتي_بار_إيقاف": "progressbar.multi.MultiBar.stop",
    "بروغرس_بار_مولتي_مولتي_بار_اربط": "progressbar.multi.MultiBar.join",
    "بروغرس_بار_مولتي_مولتي_بار_اسحب": "progressbar.multi.MultiBar.pop",
    "بروغرس_بار_مولتي_مولتي_بار_اسحب_عنصراً": "progressbar.multi.MultiBar.popitem",
    "بروغرس_بار_مولتي_مولتي_بار_امسح": "progressbar.multi.MultiBar.clear",
    "بروغرس_بار_مولتي_مولتي_بار_بدء": "progressbar.multi.MultiBar.start",
    "بروغرس_بار_مولتي_مولتي_بار_برينت": "progressbar.multi.MultiBar.print",
    "بروغرس_بار_مولتي_مولتي_بار_جلب_مرتب_بارس": "progressbar.multi.MultiBar.get_sorted_bars",
    "بروغرس_بار_مولتي_مولتي_بار_حدّث": "progressbar.multi.MultiBar.update",
    "بروغرس_بار_مولتي_مولتي_بار_ريندير": "progressbar.multi.MultiBar.render",
    "بروغرس_بار_مولتي_مولتي_بار_شغّل": "progressbar.multi.MultiBar.run",
    "بروغرس_بار_مولتي_مولتي_بار_ضبط_افتراضي": "progressbar.multi.MultiBar.setdefault",
    "بروغرس_بار_مولتي_مولتي_بار_فلوش": "progressbar.multi.MultiBar.flush",
    "بروغرس_بار_وتيلس_اتريبوت_قاموس": "progressbar.utils.AttributeDict",
    "بروغرس_بار_وتيلس_تدفق_غلاف": "progressbar.utils.StreamWrapper",
    "بروغرس_بار_وتيلس_تدفق_غلاف_إيقاف_كابتورينج": "progressbar.utils.StreamWrapper.stop_capturing",
    "بروغرس_بار_وتيلس_تدفق_غلاف_بدء_كابتورينج": "progressbar.utils.StreamWrapper.start_capturing",
    "بروغرس_بار_وتيلس_تدفق_غلاف_حدّث_كابتورينج": "progressbar.utils.StreamWrapper.update_capturing",
    "بروغرس_بار_وتيلس_تدفق_غلاف_فلوش": "progressbar.utils.StreamWrapper.flush",
    "بروغرس_بار_وتيلس_تدفق_غلاف_نيدس_امسح": "progressbar.utils.StreamWrapper.needs_clear",
    "بروغرس_بار_وتيلس_تدفق_غلاف_وراب": "progressbar.utils.StreamWrapper.wrap",
    "بروغرس_بار_وتيلس_تدفق_غلاف_وراب_تسجيل": "progressbar.utils.StreamWrapper.wrap_logging",
    "بروغرس_بار_وتيلس_تدفق_غلاف_وراب_ستداوت": "progressbar.utils.StreamWrapper.wrap_stdout",
    "بروغرس_بار_وتيلس_تدفق_غلاف_وراب_ستدير": "progressbar.utils.StreamWrapper.wrap_stderr",
    "بروغرس_بار_وتيلس_تدفق_غلاف_وراب_يكسيبثوك": "progressbar.utils.StreamWrapper.wrap_excepthook",
    "بروغرس_بار_وتيلس_تدفق_غلاف_ونوراب": "progressbar.utils.StreamWrapper.unwrap",
    "بروغرس_بار_وتيلس_تدفق_غلاف_ونوراب_تسجيل": "progressbar.utils.StreamWrapper.unwrap_logging",
    "بروغرس_بار_وتيلس_تدفق_غلاف_ونوراب_ستداوت": "progressbar.utils.StreamWrapper.unwrap_stdout",
    "بروغرس_بار_وتيلس_تدفق_غلاف_ونوراب_ستدير": "progressbar.utils.StreamWrapper.unwrap_stderr",
    "بروغرس_بار_وتيلس_تدفق_غلاف_ونوراب_يكسيبثوك": "progressbar.utils.StreamWrapper.unwrap_excepthook",
    "بروغرس_بار_وتيلس_تدفق_غلاف_يكسيبثوك": "progressbar.utils.StreamWrapper.excepthook",
    "بروغرس_بار_وتيلس_ديلتاس_إلى_ثوانٍ": "progressbar.utils.deltas_to_seconds",
    "بروغرس_بار_وتيلس_طول_كولور": "progressbar.utils.len_color",
    "بروغرس_بار_وتيلس_نو_كولور": "progressbar.utils.no_color",
    "بروغرس_بار_وتيلس_ورابينج_IO": "progressbar.utils.WrappingIO",
    "بروغرس_بار_وتيلس_ورابينج_IO_أغلق": "progressbar.utils.WrappingIO.close",
    "بروغرس_بار_وتيلس_ورابينج_IO_ابحث": "progressbar.utils.WrappingIO.seek",
    "بروغرس_بار_وتيلس_ورابينج_IO_اقرأ": "progressbar.utils.WrappingIO.read",
    "بروغرس_بار_وتيلس_ورابينج_IO_اكتب": "progressbar.utils.WrappingIO.write",
    "بروغرس_بار_وتيلس_ورابينج_IO_ترونكات": "progressbar.utils.WrappingIO.truncate",
    "بروغرس_بار_وتيلس_ورابينج_IO_تيل": "progressbar.utils.WrappingIO.tell",
    "بروغرس_بار_وتيلس_ورابينج_IO_ريدابل": "progressbar.utils.WrappingIO.readable",
    "بروغرس_بار_وتيلس_ورابينج_IO_ريدلين": "progressbar.utils.WrappingIO.readline",
    "بروغرس_بار_وتيلس_ورابينج_IO_ريدلينيس": "progressbar.utils.WrappingIO.readlines",
    "بروغرس_بار_وتيلس_ورابينج_IO_سيكابل": "progressbar.utils.WrappingIO.seekable",
    "بروغرس_بار_وتيلس_ورابينج_IO_فلوش": "progressbar.utils.WrappingIO.flush",
    "بروغرس_بار_وتيلس_ورابينج_IO_فلوش_تارجيت": "progressbar.utils.WrappingIO.flush_target",
    "بروغرس_بار_وتيلس_ورابينج_IO_فيلينو": "progressbar.utils.WrappingIO.fileno",
    "بروغرس_بار_وتيلس_ورابينج_IO_وريتابل": "progressbar.utils.WrappingIO.writable",
    "بروغرس_بار_وتيلس_ورابينج_IO_وريتيلينيس": "progressbar.utils.WrappingIO.writelines",
    "بروغرس_بار_وتيلس_ورابينج_IO_يساتي": "progressbar.utils.WrappingIO.isatty",
    "بروغرس_بار_ويدجيتس_ETA": "progressbar.widgets.ETA",
    "بروغرس_بار_ويدجيتس_T_ثابت_كولورس": "progressbar.widgets.TFixedColors",
    "بروغرس_بار_ويدجيتس_T_جرادينت_كولورس": "progressbar.widgets.TGradientColors",
    "بروغرس_بار_ويدجيتس_إنشاء_غلاف": "progressbar.widgets.create_wrapper",
    "بروغرس_بار_ويدجيتس_إنشاء_ماركير": "progressbar.widgets.create_marker",
    "بروغرس_بار_ويدجيتس_ابسولوت_ETA": "progressbar.widgets.AbsoluteETA",
    "بروغرس_بار_ويدجيتس_ادابتيف_ETA": "progressbar.widgets.AdaptiveETA",
    "بروغرس_بار_ويدجيتس_ادابتيف_ترانسفير_سبيد": "progressbar.widgets.AdaptiveTransferSpeed",
    "بروغرس_بار_ويدجيتس_اعكس_بار": "progressbar.widgets.ReverseBar",
    "بروغرس_بار_ويدجيتس_انيماتيد_ماركير": "progressbar.widgets.AnimatedMarker",
    "بروغرس_بار_ويدجيتس_اوتو_ويدث_ويدجيت_أساس": "progressbar.widgets.AutoWidthWidgetBase",
    "بروغرس_بار_ويدجيتس_بار": "progressbar.widgets.Bar",
    "بروغرس_بار_ويدجيتس_باونسينج_بار": "progressbar.widgets.BouncingBar",
    "بروغرس_بار_ويدجيتس_بوستفيكس": "progressbar.widgets.Postfix",
    "بروغرس_بار_ويدجيتس_بيانات_حجم": "progressbar.widgets.DataSize",
    "بروغرس_بار_ويدجيتس_بيرسينتاج": "progressbar.widgets.Percentage",
    "بروغرس_بار_ويدجيتس_بيرسينتاج_جلب_فورمات": "progressbar.widgets.Percentage.get_format",
    "بروغرس_بار_ويدجيتس_بيرسينتاج_لابيل_بار": "progressbar.widgets.PercentageLabelBar",
    "بروغرس_بار_ويدجيتس_تيمير": "progressbar.widgets.Timer",
    "بروغرس_بار_ويدجيتس_تيمير_فورمات_وقت": "progressbar.widgets.Timer.format_time",
    "بروغرس_بار_ويدجيتس_جرانولار_بار": "progressbar.widgets.GranularBar",
    "بروغرس_بار_ويدجيتس_جرانولار_ماركيرس": "progressbar.widgets.GranularMarkers",
    "بروغرس_بار_ويدجيتس_جوب_ستاتوس_بار": "progressbar.widgets.JobStatusBar",
    "بروغرس_بار_ويدجيتس_جوب_ستاتوس_بار_جلب_جوب_ماركيرس": "progressbar.widgets.JobStatusBar.get_job_markers",
    "بروغرس_بار_ويدجيتس_ديناميك_ميساج": "progressbar.widgets.DynamicMessage",
    "بروغرس_بار_ويدجيتس_سامبليس_ميكسين": "progressbar.widgets.SamplesMixin",
    "بروغرس_بار_ويدجيتس_سامبليس_ميكسين_جلب_عينة_تيميس": "progressbar.widgets.SamplesMixin.get_sample_times",
    "بروغرس_بار_ويدجيتس_سامبليس_ميكسين_جلب_عينة_قيم": "progressbar.widgets.SamplesMixin.get_sample_values",
    "بروغرس_بار_ويدجيتس_سموثينج_ETA": "progressbar.widgets.SmoothingETA",
    "بروغرس_بار_ويدجيتس_سيمبل_بروجريس": "progressbar.widgets.SimpleProgress",
    "بروغرس_بار_ويدجيتس_غلاف": "progressbar.widgets.wrapper",
    "بروغرس_بار_ويدجيتس_فاريابل": "progressbar.widgets.Variable",
    "بروغرس_بار_ويدجيتس_فاريابل_ميكسين": "progressbar.widgets.VariableMixin",
    "بروغرس_بار_ويدجيتس_فورمات_كوستوم_نص": "progressbar.widgets.FormatCustomText",
    "بروغرس_بار_ويدجيتس_فورمات_كوستوم_نص_حدّث_مابينج": "progressbar.widgets.FormatCustomText.update_mapping",
    "بروغرس_بار_ويدجيتس_فورمات_لابيل": "progressbar.widgets.FormatLabel",
    "بروغرس_بار_ويدجيتس_فورمات_لابيل_بار": "progressbar.widgets.FormatLabelBar",
    "بروغرس_بار_ويدجيتس_فورمات_ونيت_قيمة": "progressbar.widgets.format_unit_value",
    "بروغرس_بار_ويدجيتس_فورمات_ويدجيت_ميكسين": "progressbar.widgets.FormatWidgetMixin",
    "بروغرس_بار_ويدجيتس_فورمات_ويدجيت_ميكسين_جلب_فورمات": "progressbar.widgets.FormatWidgetMixin.get_format",
    "بروغرس_بار_ويدجيتس_كاونتير": "progressbar.widgets.Counter",
    "بروغرس_بار_ويدجيتس_كورينت_وقت": "progressbar.widgets.CurrentTime",
    "بروغرس_بار_ويدجيتس_كورينت_وقت_كورينت_تاريخ_ووقت": "progressbar.widgets.CurrentTime.current_datetime",
    "بروغرس_بار_ويدجيتس_كورينت_وقت_كورينت_وقت": "progressbar.widgets.CurrentTime.current_time",
    "بروغرس_بار_ويدجيتس_كولوريد_ميكسين": "progressbar.widgets.ColoredMixin",
    "بروغرس_بار_ويدجيتس_ملف_ترانسفير_سبيد": "progressbar.widgets.FileTransferSpeed",
    "بروغرس_بار_ويدجيتس_مولتي_بروجريس_بار": "progressbar.widgets.MultiProgressBar",
    "بروغرس_بار_ويدجيتس_مولتي_بروجريس_بار_جلب_قيم": "progressbar.widgets.MultiProgressBar.get_values",
    "بروغرس_بار_ويدجيتس_مولتي_مدى_بار": "progressbar.widgets.MultiRangeBar",
    "بروغرس_بار_ويدجيتس_مولتي_مدى_بار_جلب_قيم": "progressbar.widgets.MultiRangeBar.get_values",
    "بروغرس_بار_ويدجيتس_نص_ور_لامبدا": "progressbar.widgets.string_or_lambda",
    "بروغرس_بار_ويدجيتس_وقت_سينسيتيف_ويدجيت_أساس": "progressbar.widgets.TimeSensitiveWidgetBase",
    "بروغرس_بار_ويدجيتس_ونيت_بروجريس": "progressbar.widgets.UnitProgress",
    "بروغرس_بار_ويدجيتس_ويدث_ويدجيت_ميكسين": "progressbar.widgets.WidthWidgetMixin",
    "بروغرس_بار_ويدجيتس_ويدث_ويدجيت_ميكسين_تشيك_حجم": "progressbar.widgets.WidthWidgetMixin.check_size",
    "بروغرس_بار_ويدجيتس_ويدجيت_أساس": "progressbar.widgets.WidgetBase",
    "بروغرس_بار_ويدجيتس_ويدجيت_أساس_وسيس_كولورس": "progressbar.widgets.WidgetBase.uses_colors",
    "بروغرس_بار_ينف_كولور_سوبورت": "progressbar.env.ColorSupport",
    "بروغرس_بار_ينف_كولور_سوبورت_فروم_ينف": "progressbar.env.ColorSupport.from_env",
    "بروغرس_بار_ينف_يس_انسي_تيرمينال": "progressbar.env.is_ansi_terminal",
    "بروغرس_بار_ينف_يس_تيرمينال": "progressbar.env.is_terminal",
    "بروغرس_بار_ينف_ينف_علم": "progressbar.env.env_flag",
}

PROGRESSBAR2_CONSTS = {
    "بروغرس_بار_تيرمينال_ESC": "progressbar.terminal.ESC",
    "بروغرس_بار_تيرمينال_تدفق_سطر_وفسيت_تدفق_غلاف_DOWN": "progressbar.terminal.stream.LineOffsetStreamWrapper.DOWN",
    "بروغرس_بار_تيرمينال_تدفق_سطر_وفسيت_تدفق_غلاف_UP": "progressbar.terminal.stream.LineOffsetStreamWrapper.UP",
    "بروغرس_بار_مولتي_رتّب_مفتاح_LABEL": "progressbar.multi.SortKey.LABEL",
    "بروغرس_بار_مولتي_رتّب_مفتاح_VALUE": "progressbar.multi.SortKey.VALUE",
    "بروغرس_بار_مولتي_رتّب_مفتاح_بيرسينتاج": "progressbar.multi.SortKey.PERCENTAGE",
    "بروغرس_بار_مولتي_رتّب_مفتاح_كريتيد": "progressbar.multi.SortKey.CREATED",
    "بروغرس_بار_ويدجيتس_سيمبل_بروجريس_افتراضي_فورمات": "progressbar.widgets.SimpleProgress.DEFAULT_FORMAT",
    "بروغرس_بار_ينف_COLOR_سوبورت": "progressbar.env.COLOR_SUPPORT",
    "بروغرس_بار_ينف_جوبيتير": "progressbar.env.JUPYTER",
    "بروغرس_بار_ينف_كولور_سوبورت_NONE": "progressbar.env.ColorSupport.NONE",
    "بروغرس_بار_ينف_كولور_سوبورت_XTERM": "progressbar.env.ColorSupport.XTERM",
    "بروغرس_بار_ينف_كولور_سوبورت_XTERM_256": "progressbar.env.ColorSupport.XTERM_256",
    "بروغرس_بار_ينف_كولور_سوبورت_XTERM_ترويكولور": "progressbar.env.ColorSupport.XTERM_TRUECOLOR",
    "بروغرس_بار_ينف_كولور_سوبورت_نوافذ": "progressbar.env.ColorSupport.WINDOWS",
}

IMPORT_MODULES = ['progressbar', 'progressbar.algorithms', 'progressbar.bar', 'progressbar.base', 'progressbar.env', 'progressbar.fast', 'progressbar.multi', 'progressbar.shortcuts', 'progressbar.terminal', 'progressbar.terminal.base', 'progressbar.terminal.os_specific.posix', 'progressbar.terminal.stream', 'progressbar.utils', 'progressbar.widgets']
IMPORT_CHECK = r"(?<![\w.])(?:progressbar)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROGRESSBAR2_HELP = [
    "# progressbar2 - أشرطة تقدم",
]

_PROGRESSBAR2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _progressbar2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROGRESSBAR2_CONSTS:
        return PROGRESSBAR2_CONSTS[word]
    if word in PROGRESSBAR2_FUNCS:
        return PROGRESSBAR2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROGRESSBAR2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROGRESSBAR2_TOKEN.sub(_progressbar2_replace, text)
