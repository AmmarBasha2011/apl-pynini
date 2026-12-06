"""مولّد تلقائياً — مكتبة pynini لـ APL.

مكتبة pynini للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pynini، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYNINI_FUNCS = {
    "بينيني_ليب_باراديجمس_باراديجم": "pynini.lib.paradigms.Paradigm",
    "بينيني_ليب_باراديجمس_باراديجم_اناليز": "pynini.lib.paradigms.Paradigm.analyze",
    "بينيني_ليب_باراديجمس_باراديجم_تاج": "pynini.lib.paradigms.Paradigm.tag",
    "بينيني_ليب_باراديجمس_باراديجم_ليماتيز": "pynini.lib.paradigms.Paradigm.lemmatize",
    "بينيني_ليب_باراديجمس_باراديجم_ينفليكت": "pynini.lib.paradigms.Paradigm.inflect",
    "بينيني_ليب_باراديجمس_بريفيكس": "pynini.lib.paradigms.prefix",
    "بينيني_ليب_باراديجمس_بويلد_ستيم_يدس": "pynini.lib.paradigms.build_stem_ids",
    "بينيني_ليب_باراديجمس_خطأ": "pynini.lib.paradigms.Error",
    "بينيني_ليب_باراديجمس_سوفيكس": "pynini.lib.paradigms.suffix",
    "بينيني_ليب_باراديجمس_ماك_بيت_ستار_يكسيبت_باونداري": "pynini.lib.paradigms.make_byte_star_except_boundary",
    "بينيني_ليب_بينوتيل_أدرج": "pynini.lib.pynutil.insert",
    "بينيني_ليب_بينوتيل_أضف_ويغت": "pynini.lib.pynutil.add_weight",
    "بينيني_ليب_بينوتيل_احذف": "pynini.lib.pynutil.delete",
    "بينيني_ليب_بينوتيل_اربط": "pynini.lib.pynutil.join",
    "بينيني_ليب_تاجير_تاجير": "pynini.lib.tagger.Tagger",
    "بينيني_ليب_تاجير_تاجير_تاج": "pynini.lib.tagger.Tagger.tag",
    "بينيني_ليب_تاجير_خطأ": "pynini.lib.tagger.Error",
    "بينيني_ليب_رول_كاسكاد_خطأ": "pynini.lib.rule_cascade.Error",
    "بينيني_ليب_رول_كاسكاد_رول_كاسكاد": "pynini.lib.rule_cascade.RuleCascade",
    "بينيني_ليب_رول_كاسكاد_رول_كاسكاد_توب_ريوريت": "pynini.lib.rule_cascade.RuleCascade.top_rewrite",
    "بينيني_ليب_رول_كاسكاد_رول_كاسكاد_توب_ريوريتيس": "pynini.lib.rule_cascade.RuleCascade.top_rewrites",
    "بينيني_ليب_رول_كاسكاد_رول_كاسكاد_ريوريتيس": "pynini.lib.rule_cascade.RuleCascade.rewrites",
    "بينيني_ليب_رول_كاسكاد_رول_كاسكاد_ضبط_روليس": "pynini.lib.rule_cascade.RuleCascade.set_rules",
    "بينيني_ليب_رول_كاسكاد_رول_كاسكاد_مطابقات": "pynini.lib.rule_cascade.RuleCascade.matches",
    "بينيني_ليب_رول_كاسكاد_رول_كاسكاد_واحد_توب_ريوريت": "pynini.lib.rule_cascade.RuleCascade.one_top_rewrite",
    "بينيني_ليب_رول_كاسكاد_رول_كاسكاد_وبتيمال_ريوريتيس": "pynini.lib.rule_cascade.RuleCascade.optimal_rewrites",
    "بينيني_ليب_ريوريت_توب_ريوريت": "pynini.lib.rewrite.top_rewrite",
    "بينيني_ليب_ريوريت_توب_ريوريتيس": "pynini.lib.rewrite.top_rewrites",
    "بينيني_ليب_ريوريت_خطأ": "pynini.lib.rewrite.Error",
    "بينيني_ليب_ريوريت_ريوريت_لاتيك": "pynini.lib.rewrite.rewrite_lattice",
    "بينيني_ليب_ريوريت_ريوريتيس": "pynini.lib.rewrite.rewrites",
    "بينيني_ليب_ريوريت_لاتيك_إلى_توب_نص": "pynini.lib.rewrite.lattice_to_top_string",
    "بينيني_ليب_ريوريت_لاتيك_إلى_دفا": "pynini.lib.rewrite.lattice_to_dfa",
    "بينيني_ليب_ريوريت_لاتيك_إلى_سترينجس": "pynini.lib.rewrite.lattice_to_strings",
    "بينيني_ليب_ريوريت_لاتيك_إلى_نشورتيست": "pynini.lib.rewrite.lattice_to_nshortest",
    "بينيني_ليب_ريوريت_لاتيك_إلى_واحد_توب_نص": "pynini.lib.rewrite.lattice_to_one_top_string",
    "بينيني_ليب_ريوريت_مطابقات": "pynini.lib.rewrite.matches",
    "بينيني_ليب_ريوريت_واحد_توب_ريوريت": "pynini.lib.rewrite.one_top_rewrite",
    "بينيني_ليب_ريوريت_وبتيمال_ريوريتيس": "pynini.lib.rewrite.optimal_rewrites",
    "بينيني_ليب_سترينجفيل_وريتيلين": "pynini.lib.stringfile.writeline",
    "بينيني_ليب_سترينجفيل_وريتيلينيس": "pynini.lib.stringfile.writelines",
    "بينيني_ليب_سترينجفيل_يسكاب": "pynini.lib.stringfile.escape",
    "بينيني_ليب_فيتوريس_خطأ": "pynini.lib.features.Error",
    "بينيني_ليب_فيتوريس_فيتور": "pynini.lib.features.Feature",
    "بينيني_ليب_فيتوريس_فيتور_فيكتور": "pynini.lib.features.FeatureVector",
    "بينيني_ليب_فيتوريس_فيتور_فيكتور_ونيفي": "pynini.lib.features.FeatureVector.unify",
    "بينيني_ليب_فيتوريس_كاتيجوري": "pynini.lib.features.Category",
    "بينيني_ليب_يديت_ترانسدوسير_خطأ": "pynini.lib.edit_transducer.Error",
    "بينيني_ليب_يديت_ترانسدوسير_ليفينشتين_اوتوماتون": "pynini.lib.edit_transducer.LevenshteinAutomaton",
    "بينيني_ليب_يديت_ترانسدوسير_ليفينشتين_اوتوماتون_كلوسيست_طابق": "pynini.lib.edit_transducer.LevenshteinAutomaton.closest_match",
    "بينيني_ليب_يديت_ترانسدوسير_ليفينشتين_اوتوماتون_كلوسيست_مطابقات": "pynini.lib.edit_transducer.LevenshteinAutomaton.closest_matches",
    "بينيني_ليب_يديت_ترانسدوسير_ليفينشتين_اوتوماتون_لاتيك": "pynini.lib.edit_transducer.LevenshteinAutomaton.lattice",
    "بينيني_ليب_يديت_ترانسدوسير_ليفينشتين_ديستانك": "pynini.lib.edit_transducer.LevenshteinDistance",
    "بينيني_ليب_يديت_ترانسدوسير_ليفينشتين_ديستانك_ديستانك": "pynini.lib.edit_transducer.LevenshteinDistance.distance",
    "بينيني_ليب_يديت_ترانسدوسير_يديت_ترانسدوسير": "pynini.lib.edit_transducer.EditTransducer",
    "بينيني_ليب_يديت_ترانسدوسير_يديت_ترانسدوسير_تشيك_لاتيك": "pynini.lib.edit_transducer.EditTransducer.check_lattice",
    "بينيني_ليب_يديت_ترانسدوسير_يديت_ترانسدوسير_لاتيك": "pynini.lib.edit_transducer.EditTransducer.lattice",
    "بينيني_يكسامبليس_أرقام_رقم": "pynini.examples.numbers.number",
    "بينيني_يكسامبليس_بلورالس_بلورال": "pynini.examples.plurals.plural",
    "بينيني_يكسامبليس_ت_9_T9": "pynini.examples.t9.T9",
    "بينيني_يكسامبليس_ت_9_T9_ديكود": "pynini.examples.t9.T9.decode",
    "بينيني_يكسامبليس_ت_9_T9_ينكود": "pynini.examples.t9.T9.encode",
    "بينيني_يكسامبليس_تشاتسبيك_ديبريفياتور": "pynini.examples.chatspeak.Deabbreviator",
    "بينيني_يكسامبليس_تشاتسبيك_ديبريفياتور_يكسباند": "pynini.examples.chatspeak.Deabbreviator.expand",
    "بينيني_يكسامبليس_تشاتسبيك_ديدوبليكاتور": "pynini.examples.chatspeak.Deduplicator",
    "بينيني_يكسامبليس_تشاتسبيك_ديدوبليكاتور_ديدوب_رول": "pynini.examples.chatspeak.Deduplicator.dedup_rule",
    "بينيني_يكسامبليس_تشاتسبيك_ديدوبليكاتور_يكسباند": "pynini.examples.chatspeak.Deduplicator.expand",
    "بينيني_يكسامبليس_تشاتسبيك_ريجيكسبس": "pynini.examples.chatspeak.Regexps",
    "بينيني_يكسامبليس_تشاتسبيك_ريجيكسبس_يكسباند": "pynini.examples.chatspeak.Regexps.expand",
    "بينيني_يكسامبليس_تشاتسبيك_ليكسيكون": "pynini.examples.chatspeak.Lexicon",
    "بينيني_يكسامبليس_تشاتسبيك_ليكسيكون_يكسباند": "pynini.examples.chatspeak.Lexicon.expand",
    "بينيني_يكسامبليس_تشاتسبيك_موديل_تشاتسبيك_موديل": "pynini.examples.chatspeak_model.ChatspeakModel",
    "بينيني_يكسامبليس_تشاتسبيك_موديل_تشاتسبيك_موديل_توكين_لاتيك": "pynini.examples.chatspeak_model.ChatspeakModel.token_lattice",
    "بينيني_يكسامبليس_تشاتسبيك_موديل_تشاتسبيك_موديل_ديكود": "pynini.examples.chatspeak_model.ChatspeakModel.decode",
    "بينيني_يكسامبليس_ج_2_ب_ج_2_ب": "pynini.examples.g2p.g2p",
    "بينيني_يكسامبليس_داتيس_تاج": "pynini.examples.dates.tag",
    "بينيني_يكسامبليس_داتيس_طابق": "pynini.examples.dates.match",
    "بينيني_يكسامبليس_كاس_ابلاتيف": "pynini.examples.case.ablative",
    "بينيني_يكسامبليس_كاس_ابيسيف": "pynini.examples.case.abessive",
    "بينيني_يكسامبليس_كاس_اديسيف": "pynini.examples.case.adessive",
    "بينيني_يكسامبليس_كاس_الاتيف": "pynini.examples.case.allative",
    "بينيني_يكسامبليس_كاس_يسيف": "pynini.examples.case.essive",
    "بينيني_يكسامبليس_كاس_يلاتيف": "pynini.examples.case.elative",
    "بينيني_يكسامبليس_كاس_ينيسيف": "pynini.examples.case.inessive",
    "بينيني_يكسامبليس_ويثير_ويثير_تابل": "pynini.examples.weather.WeatherTable",
    "بينيني_يكسامبليس_ويثير_ويثير_تابل_أضف_سيتي": "pynini.examples.weather.WeatherTable.add_city",
    "بينيني_يكسامبليس_ويثير_ويثير_تابل_جينيرات_ريبورت": "pynini.examples.weather.WeatherTable.generate_report",
    "بينيني_يكسامبليس_ويثير_ويثير_تابل_سيجما_حشو": "pynini.examples.weather.WeatherTable.sigma_pad",
    "بينيني_يكسامبليس_ويثير_ويثير_صف": "pynini.examples.weather.WeatherTuple",
    "بينيني_يكسبورت_جرم_شغّل": "pynini.export.grm.run",
    "بينيني_يكسبورت_جرم_يكسامبل_جينيراتور_مين": "pynini.export.grm_example.generator_main",
    "بينيني_يكسبورت_مولتي_جرم_شغّل": "pynini.export.multi_grm.run",
    "بينيني_يكسبورت_مولتي_جرم_يكسامبل_جينيراتور_مين": "pynini.export.multi_grm_example.generator_main",
    "بينيني_يكسبورت_يكسبورت_يكسبورتير": "pynini.export.export.Exporter",
    "بينيني_يكسبورت_يكسبورت_يكسبورتير_أغلق": "pynini.export.export.Exporter.close",
}

PYNINI_CONSTS = {
    "بينيني_NO_LABEL": "pynini.NO_LABEL",
    "بينيني_NO_STATE_ID": "pynini.NO_STATE_ID",
    "بينيني_NO_سيمبول": "pynini.NO_SYMBOL",
    "بينيني_ليب_تاجير_تاجير_LTAG_تيمبلات": "pynini.lib.tagger.Tagger.LTAG_TEMPLATE",
    "بينيني_ليب_تاجير_تاجير_RTAG_تيمبلات": "pynini.lib.tagger.Tagger.RTAG_TEMPLATE",
    "بينيني_ليب_يديت_ترانسدوسير_افتراضي_أدرج_COST": "pynini.lib.edit_transducer.DEFAULT_INSERT_COST",
    "بينيني_ليب_يديت_ترانسدوسير_افتراضي_احذف_COST": "pynini.lib.edit_transducer.DEFAULT_DELETE_COST",
    "بينيني_ليب_يديت_ترانسدوسير_افتراضي_سوبستيتوت_COST": "pynini.lib.edit_transducer.DEFAULT_SUBSTITUTE_COST",
    "بينيني_ليب_يديت_ترانسدوسير_يديت_ترانسدوسير_أدرج": "pynini.lib.edit_transducer.EditTransducer.INSERT",
    "بينيني_ليب_يديت_ترانسدوسير_يديت_ترانسدوسير_احذف": "pynini.lib.edit_transducer.EditTransducer.DELETE",
    "بينيني_ليب_يديت_ترانسدوسير_يديت_ترانسدوسير_سوبستيتوت": "pynini.lib.edit_transducer.EditTransducer.SUBSTITUTE",
}

IMPORT_MODULES = ['pynini', 'pynini.examples.case', 'pynini.examples.chatspeak', 'pynini.examples.chatspeak_model', 'pynini.examples.dates', 'pynini.examples.g2p', 'pynini.examples.numbers', 'pynini.examples.plurals', 'pynini.examples.t9', 'pynini.examples.weather', 'pynini.export.export', 'pynini.export.grm', 'pynini.export.grm_example', 'pynini.export.multi_grm', 'pynini.export.multi_grm_example', 'pynini.lib.edit_transducer', 'pynini.lib.features', 'pynini.lib.paradigms', 'pynini.lib.pynutil', 'pynini.lib.rewrite', 'pynini.lib.rule_cascade', 'pynini.lib.stringfile', 'pynini.lib.tagger']
IMPORT_CHECK = r"(?<![\w.])(?:pynini)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYNINI_HELP = [
    "# pynini - مكتبة pynini للغة APL",
]

_PYNINI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pynini_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYNINI_CONSTS:
        return PYNINI_CONSTS[word]
    if word in PYNINI_FUNCS:
        return PYNINI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYNINI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYNINI_TOKEN.sub(_pynini_replace, text)
