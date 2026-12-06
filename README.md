# مكتبة pynini للغة APL

مكتبة pynini للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pynini`.

## التثبيت

```
عمار مكتبة تحميل pynini
```

أو من داخل مشروعك:

```apl
استورد pynini
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pynini`، فلازم تكون متسطبة:

```
pip install pynini
```

## الكلمات اللي بتضيفها

**106 عنصراً عربياً** (الدوال: 95، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بينيني_ليب_باراديجمس_باراديجم` | `pynini.lib.paradigms.Paradigm` | دالة |
| `بينيني_ليب_باراديجمس_باراديجم_اناليز` | `pynini.lib.paradigms.Paradigm.analyze` | دالة |
| `بينيني_ليب_باراديجمس_باراديجم_تاج` | `pynini.lib.paradigms.Paradigm.tag` | دالة |
| `بينيني_ليب_باراديجمس_باراديجم_ليماتيز` | `pynini.lib.paradigms.Paradigm.lemmatize` | دالة |
| `بينيني_ليب_باراديجمس_باراديجم_ينفليكت` | `pynini.lib.paradigms.Paradigm.inflect` | دالة |
| `بينيني_ليب_باراديجمس_بريفيكس` | `pynini.lib.paradigms.prefix` | دالة |
| `بينيني_ليب_باراديجمس_بويلد_ستيم_يدس` | `pynini.lib.paradigms.build_stem_ids` | دالة |
| `بينيني_ليب_باراديجمس_خطأ` | `pynini.lib.paradigms.Error` | دالة |
| `بينيني_ليب_باراديجمس_سوفيكس` | `pynini.lib.paradigms.suffix` | دالة |
| `بينيني_ليب_باراديجمس_ماك_بيت_ستار_يكسيبت_باونداري` | `pynini.lib.paradigms.make_byte_star_except_boundary` | دالة |
| `بينيني_ليب_بينوتيل_أدرج` | `pynini.lib.pynutil.insert` | دالة |
| `بينيني_ليب_بينوتيل_أضف_ويغت` | `pynini.lib.pynutil.add_weight` | دالة |
| `بينيني_ليب_بينوتيل_احذف` | `pynini.lib.pynutil.delete` | دالة |
| `بينيني_ليب_بينوتيل_اربط` | `pynini.lib.pynutil.join` | دالة |
| `بينيني_ليب_تاجير_تاجير` | `pynini.lib.tagger.Tagger` | دالة |
| `بينيني_ليب_تاجير_تاجير_تاج` | `pynini.lib.tagger.Tagger.tag` | دالة |
| `بينيني_ليب_تاجير_خطأ` | `pynini.lib.tagger.Error` | دالة |
| `بينيني_ليب_رول_كاسكاد_خطأ` | `pynini.lib.rule_cascade.Error` | دالة |
| `بينيني_ليب_رول_كاسكاد_رول_كاسكاد` | `pynini.lib.rule_cascade.RuleCascade` | دالة |
| `بينيني_ليب_رول_كاسكاد_رول_كاسكاد_توب_ريوريت` | `pynini.lib.rule_cascade.RuleCascade.top_rewrite` | دالة |
| `بينيني_ليب_رول_كاسكاد_رول_كاسكاد_توب_ريوريتيس` | `pynini.lib.rule_cascade.RuleCascade.top_rewrites` | دالة |
| `بينيني_ليب_رول_كاسكاد_رول_كاسكاد_ريوريتيس` | `pynini.lib.rule_cascade.RuleCascade.rewrites` | دالة |
| `بينيني_ليب_رول_كاسكاد_رول_كاسكاد_ضبط_روليس` | `pynini.lib.rule_cascade.RuleCascade.set_rules` | دالة |
| `بينيني_ليب_رول_كاسكاد_رول_كاسكاد_مطابقات` | `pynini.lib.rule_cascade.RuleCascade.matches` | دالة |
| `بينيني_ليب_رول_كاسكاد_رول_كاسكاد_واحد_توب_ريوريت` | `pynini.lib.rule_cascade.RuleCascade.one_top_rewrite` | دالة |
| `بينيني_ليب_رول_كاسكاد_رول_كاسكاد_وبتيمال_ريوريتيس` | `pynini.lib.rule_cascade.RuleCascade.optimal_rewrites` | دالة |
| `بينيني_ليب_ريوريت_توب_ريوريت` | `pynini.lib.rewrite.top_rewrite` | دالة |
| `بينيني_ليب_ريوريت_توب_ريوريتيس` | `pynini.lib.rewrite.top_rewrites` | دالة |
| `بينيني_ليب_ريوريت_خطأ` | `pynini.lib.rewrite.Error` | دالة |
| `بينيني_ليب_ريوريت_ريوريت_لاتيك` | `pynini.lib.rewrite.rewrite_lattice` | دالة |
| `بينيني_ليب_ريوريت_ريوريتيس` | `pynini.lib.rewrite.rewrites` | دالة |
| `بينيني_ليب_ريوريت_لاتيك_إلى_توب_نص` | `pynini.lib.rewrite.lattice_to_top_string` | دالة |
| `بينيني_ليب_ريوريت_لاتيك_إلى_دفا` | `pynini.lib.rewrite.lattice_to_dfa` | دالة |
| `بينيني_ليب_ريوريت_لاتيك_إلى_سترينجس` | `pynini.lib.rewrite.lattice_to_strings` | دالة |
| `بينيني_ليب_ريوريت_لاتيك_إلى_نشورتيست` | `pynini.lib.rewrite.lattice_to_nshortest` | دالة |
| `بينيني_ليب_ريوريت_لاتيك_إلى_واحد_توب_نص` | `pynini.lib.rewrite.lattice_to_one_top_string` | دالة |
| `بينيني_ليب_ريوريت_مطابقات` | `pynini.lib.rewrite.matches` | دالة |
| `بينيني_ليب_ريوريت_واحد_توب_ريوريت` | `pynini.lib.rewrite.one_top_rewrite` | دالة |
| `بينيني_ليب_ريوريت_وبتيمال_ريوريتيس` | `pynini.lib.rewrite.optimal_rewrites` | دالة |
| `بينيني_ليب_سترينجفيل_وريتيلين` | `pynini.lib.stringfile.writeline` | دالة |
| `بينيني_ليب_سترينجفيل_وريتيلينيس` | `pynini.lib.stringfile.writelines` | دالة |
| `بينيني_ليب_سترينجفيل_يسكاب` | `pynini.lib.stringfile.escape` | دالة |
| `بينيني_ليب_فيتوريس_خطأ` | `pynini.lib.features.Error` | دالة |
| `بينيني_ليب_فيتوريس_فيتور` | `pynini.lib.features.Feature` | دالة |
| `بينيني_ليب_فيتوريس_فيتور_فيكتور` | `pynini.lib.features.FeatureVector` | دالة |
| `بينيني_ليب_فيتوريس_فيتور_فيكتور_ونيفي` | `pynini.lib.features.FeatureVector.unify` | دالة |
| `بينيني_ليب_فيتوريس_كاتيجوري` | `pynini.lib.features.Category` | دالة |
| `بينيني_ليب_يديت_ترانسدوسير_خطأ` | `pynini.lib.edit_transducer.Error` | دالة |
| `بينيني_ليب_يديت_ترانسدوسير_ليفينشتين_اوتوماتون` | `pynini.lib.edit_transducer.LevenshteinAutomaton` | دالة |
| `بينيني_ليب_يديت_ترانسدوسير_ليفينشتين_اوتوماتون_كلوسيست_طابق` | `pynini.lib.edit_transducer.LevenshteinAutomaton.closest_match` | دالة |
| `بينيني_ليب_يديت_ترانسدوسير_ليفينشتين_اوتوماتون_كلوسيست_مطابقات` | `pynini.lib.edit_transducer.LevenshteinAutomaton.closest_matches` | دالة |
| `بينيني_ليب_يديت_ترانسدوسير_ليفينشتين_اوتوماتون_لاتيك` | `pynini.lib.edit_transducer.LevenshteinAutomaton.lattice` | دالة |
| `بينيني_ليب_يديت_ترانسدوسير_ليفينشتين_ديستانك` | `pynini.lib.edit_transducer.LevenshteinDistance` | دالة |
| `بينيني_ليب_يديت_ترانسدوسير_ليفينشتين_ديستانك_ديستانك` | `pynini.lib.edit_transducer.LevenshteinDistance.distance` | دالة |
| `بينيني_ليب_يديت_ترانسدوسير_يديت_ترانسدوسير` | `pynini.lib.edit_transducer.EditTransducer` | دالة |
| `بينيني_ليب_يديت_ترانسدوسير_يديت_ترانسدوسير_تشيك_لاتيك` | `pynini.lib.edit_transducer.EditTransducer.check_lattice` | دالة |
| `بينيني_ليب_يديت_ترانسدوسير_يديت_ترانسدوسير_لاتيك` | `pynini.lib.edit_transducer.EditTransducer.lattice` | دالة |
| `بينيني_يكسامبليس_أرقام_رقم` | `pynini.examples.numbers.number` | دالة |
| `بينيني_يكسامبليس_بلورالس_بلورال` | `pynini.examples.plurals.plural` | دالة |
| `بينيني_يكسامبليس_ت_9_T9` | `pynini.examples.t9.T9` | دالة |
| `بينيني_يكسامبليس_ت_9_T9_ديكود` | `pynini.examples.t9.T9.decode` | دالة |
| `بينيني_يكسامبليس_ت_9_T9_ينكود` | `pynini.examples.t9.T9.encode` | دالة |
| `بينيني_يكسامبليس_تشاتسبيك_ديبريفياتور` | `pynini.examples.chatspeak.Deabbreviator` | دالة |
| `بينيني_يكسامبليس_تشاتسبيك_ديبريفياتور_يكسباند` | `pynini.examples.chatspeak.Deabbreviator.expand` | دالة |
| `بينيني_يكسامبليس_تشاتسبيك_ديدوبليكاتور` | `pynini.examples.chatspeak.Deduplicator` | دالة |
| `بينيني_يكسامبليس_تشاتسبيك_ديدوبليكاتور_ديدوب_رول` | `pynini.examples.chatspeak.Deduplicator.dedup_rule` | دالة |
| `بينيني_يكسامبليس_تشاتسبيك_ديدوبليكاتور_يكسباند` | `pynini.examples.chatspeak.Deduplicator.expand` | دالة |
| `بينيني_يكسامبليس_تشاتسبيك_ريجيكسبس` | `pynini.examples.chatspeak.Regexps` | دالة |
| `بينيني_يكسامبليس_تشاتسبيك_ريجيكسبس_يكسباند` | `pynini.examples.chatspeak.Regexps.expand` | دالة |
| `بينيني_يكسامبليس_تشاتسبيك_ليكسيكون` | `pynini.examples.chatspeak.Lexicon` | دالة |
| `بينيني_يكسامبليس_تشاتسبيك_ليكسيكون_يكسباند` | `pynini.examples.chatspeak.Lexicon.expand` | دالة |
| `بينيني_يكسامبليس_تشاتسبيك_موديل_تشاتسبيك_موديل` | `pynini.examples.chatspeak_model.ChatspeakModel` | دالة |
| `بينيني_يكسامبليس_تشاتسبيك_موديل_تشاتسبيك_موديل_توكين_لاتيك` | `pynini.examples.chatspeak_model.ChatspeakModel.token_lattice` | دالة |
| `بينيني_يكسامبليس_تشاتسبيك_موديل_تشاتسبيك_موديل_ديكود` | `pynini.examples.chatspeak_model.ChatspeakModel.decode` | دالة |
| `بينيني_يكسامبليس_ج_2_ب_ج_2_ب` | `pynini.examples.g2p.g2p` | دالة |
| `بينيني_يكسامبليس_داتيس_تاج` | `pynini.examples.dates.tag` | دالة |
| `بينيني_يكسامبليس_داتيس_طابق` | `pynini.examples.dates.match` | دالة |
| `بينيني_يكسامبليس_كاس_ابلاتيف` | `pynini.examples.case.ablative` | دالة |
| `بينيني_يكسامبليس_كاس_ابيسيف` | `pynini.examples.case.abessive` | دالة |
| `بينيني_يكسامبليس_كاس_اديسيف` | `pynini.examples.case.adessive` | دالة |
| `بينيني_يكسامبليس_كاس_الاتيف` | `pynini.examples.case.allative` | دالة |
| `بينيني_يكسامبليس_كاس_يسيف` | `pynini.examples.case.essive` | دالة |
| `بينيني_يكسامبليس_كاس_يلاتيف` | `pynini.examples.case.elative` | دالة |
| `بينيني_يكسامبليس_كاس_ينيسيف` | `pynini.examples.case.inessive` | دالة |
| `بينيني_يكسامبليس_ويثير_ويثير_تابل` | `pynini.examples.weather.WeatherTable` | دالة |
| `بينيني_يكسامبليس_ويثير_ويثير_تابل_أضف_سيتي` | `pynini.examples.weather.WeatherTable.add_city` | دالة |
| `بينيني_يكسامبليس_ويثير_ويثير_تابل_جينيرات_ريبورت` | `pynini.examples.weather.WeatherTable.generate_report` | دالة |
| `بينيني_يكسامبليس_ويثير_ويثير_تابل_سيجما_حشو` | `pynini.examples.weather.WeatherTable.sigma_pad` | دالة |
| `بينيني_يكسامبليس_ويثير_ويثير_صف` | `pynini.examples.weather.WeatherTuple` | دالة |
| `بينيني_يكسبورت_جرم_شغّل` | `pynini.export.grm.run` | دالة |
| `بينيني_يكسبورت_جرم_يكسامبل_جينيراتور_مين` | `pynini.export.grm_example.generator_main` | دالة |
| `بينيني_يكسبورت_مولتي_جرم_شغّل` | `pynini.export.multi_grm.run` | دالة |
| `بينيني_يكسبورت_مولتي_جرم_يكسامبل_جينيراتور_مين` | `pynini.export.multi_grm_example.generator_main` | دالة |
| `بينيني_يكسبورت_يكسبورت_يكسبورتير` | `pynini.export.export.Exporter` | دالة |
| `بينيني_يكسبورت_يكسبورت_يكسبورتير_أغلق` | `pynini.export.export.Exporter.close` | دالة |
| `بينيني_NO_LABEL` | `pynini.NO_LABEL` | ثابت |
| `بينيني_NO_STATE_ID` | `pynini.NO_STATE_ID` | ثابت |
| `بينيني_NO_سيمبول` | `pynini.NO_SYMBOL` | ثابت |
| `بينيني_ليب_تاجير_تاجير_LTAG_تيمبلات` | `pynini.lib.tagger.Tagger.LTAG_TEMPLATE` | ثابت |
| `بينيني_ليب_تاجير_تاجير_RTAG_تيمبلات` | `pynini.lib.tagger.Tagger.RTAG_TEMPLATE` | ثابت |
| `بينيني_ليب_يديت_ترانسدوسير_افتراضي_أدرج_COST` | `pynini.lib.edit_transducer.DEFAULT_INSERT_COST` | ثابت |
| `بينيني_ليب_يديت_ترانسدوسير_افتراضي_احذف_COST` | `pynini.lib.edit_transducer.DEFAULT_DELETE_COST` | ثابت |
| `بينيني_ليب_يديت_ترانسدوسير_افتراضي_سوبستيتوت_COST` | `pynini.lib.edit_transducer.DEFAULT_SUBSTITUTE_COST` | ثابت |
| `بينيني_ليب_يديت_ترانسدوسير_يديت_ترانسدوسير_أدرج` | `pynini.lib.edit_transducer.EditTransducer.INSERT` | ثابت |
| `بينيني_ليب_يديت_ترانسدوسير_يديت_ترانسدوسير_احذف` | `pynini.lib.edit_transducer.EditTransducer.DELETE` | ثابت |
| `بينيني_ليب_يديت_ترانسدوسير_يديت_ترانسدوسير_سوبستيتوت` | `pynini.lib.edit_transducer.EditTransducer.SUBSTITUTE` | ثابت |
