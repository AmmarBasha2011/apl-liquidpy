# مكتبة liquidpy للغة APL

مكتبة liquid للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `liquid`.

## التثبيت

```
عمار مكتبة تحميل liquidpy
```

أو من داخل مشروعك:

```apl
استورد liquid
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `liquid`، فلازم تكون متسطبة:

```
pip install liquidpy
```

## الكلمات اللي بتضيفها

**173 عنصراً عربياً** (الدوال: 128، الثوابت: 45).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليكويد_باتشينج_باتش_جينجا` | `liquid.patching.patch_jinja` | دالة |
| `ليكويد_باتشينج_بارس_فور` | `liquid.patching.parse_for` | دالة |
| `ليكويد_باتشينج_بارس_يف` | `liquid.patching.parse_if` | دالة |
| `ليكويد_باتشينج_دورة` | `liquid.patching.cycle` | دالة |
| `ليكويد_باتشينج_ونباتش_جينجا` | `liquid.patching.unpatch_jinja` | دالة |
| `ليكويد_تاجس_جيكيل_تضمين_ريلاتيف` | `liquid.tags.jekyll.include_relative` | دالة |
| `ليكويد_تاجس_ستاندارد_اسيجن` | `liquid.tags.standard.assign` | دالة |
| `ليكويد_تاجس_ستاندارد_تابليرو` | `liquid.tags.standard.tablerow` | دالة |
| `ليكويد_تاجس_ستاندارد_دورة` | `liquid.tags.standard.cycle` | دالة |
| `ليكويد_تاجس_ستاندارد_ديكريمينت` | `liquid.tags.standard.decrement` | دالة |
| `ليكويد_تاجس_ستاندارد_كابتور` | `liquid.tags.standard.capture` | دالة |
| `ليكويد_تاجس_ستاندارد_كاس` | `liquid.tags.standard.case` | دالة |
| `ليكويد_تاجس_ستاندارد_كومينت` | `liquid.tags.standard.comment` | دالة |
| `ليكويد_تاجس_ستاندارد_ونليس` | `liquid.tags.standard.unless` | دالة |
| `ليكويد_تاجس_ستاندارد_ينكريمينت` | `liquid.tags.standard.increment` | دالة |
| `ليكويد_تاجس_ستاندارد_ينلين_كومينت` | `liquid.tags.standard.inline_comment` | دالة |
| `ليكويد_تاجس_شوبيفي_تابليرو` | `liquid.tags.shopify.tablerow` | دالة |
| `ليكويد_تاجس_ماناجير_تاج_ماناجير` | `liquid.tags.manager.TagManager` | دالة |
| `ليكويد_تاجس_ماناجير_تاج_ماناجير_بارس` | `liquid.tags.manager.TagManager.parse` | دالة |
| `ليكويد_تاجس_ماناجير_تاج_ماناجير_ريجيستير` | `liquid.tags.manager.TagManager.register` | دالة |
| `ليكويد_تاجس_ماناجير_ديكود_راو` | `liquid.tags.manager.decode_raw` | دالة |
| `ليكويد_تاجس_ويلد_ادفيلتير` | `liquid.tags.wild.addfilter` | دالة |
| `ليكويد_تاجس_ويلد_بيثون` | `liquid.tags.wild.python` | دالة |
| `ليكويد_تاجس_ويلد_فروم` | `liquid.tags.wild.from_` | دالة |
| `ليكويد_تاجس_ويلد_يمبورت` | `liquid.tags.wild.import_` | دالة |
| `ليكويد_فيلتيرس_جيكيل_ابسولوت_ورل` | `liquid.filters.jekyll.absolute_url` | دالة |
| `ليكويد_فيلتيرس_جيكيل_اري_إلى_سينتينك_نص` | `liquid.filters.jekyll.array_to_sentence_string` | دالة |
| `ليكويد_فيلتيرس_جيكيل_تاريخ_إلى_كسملستشيما` | `liquid.filters.jekyll.date_to_xmlschema` | دالة |
| `ليكويد_فيلتيرس_جيكيل_جد` | `liquid.filters.jekyll.find` | دالة |
| `ليكويد_فيلتيرس_جيكيل_جد_يكسب` | `liquid.filters.jekyll.find_exp` | دالة |
| `ليكويد_فيلتيرس_جيكيل_جسونيفي` | `liquid.filters.jekyll.jsonify` | دالة |
| `ليكويد_فيلتيرس_جيكيل_جمّع_حسب_يكسبر` | `liquid.filters.jekyll.group_by_expr` | دالة |
| `ليكويد_فيلتيرس_جيكيل_جيكيل_رتّب` | `liquid.filters.jekyll.jekyll_sort` | دالة |
| `ليكويد_فيلتيرس_جيكيل_جيكيل_سلوجيفي` | `liquid.filters.jekyll.jekyll_slugify` | دالة |
| `ليكويد_فيلتيرس_جيكيل_رقم_من_كلمات` | `liquid.filters.jekyll.number_of_words` | دالة |
| `ليكويد_فيلتيرس_جيكيل_ريلاتيف_ورل` | `liquid.filters.jekyll.relative_url` | دالة |
| `ليكويد_فيلتيرس_جيكيل_عينة` | `liquid.filters.jekyll.sample` | دالة |
| `ليكويد_فيلتيرس_جيكيل_كجي_يسكاب` | `liquid.filters.jekyll.cgi_escape` | دالة |
| `ليكويد_فيلتيرس_جيكيل_كسمل_يسكاب` | `liquid.filters.jekyll.xml_escape` | دالة |
| `ليكويد_فيلتيرس_جيكيل_ماركدونيفي` | `liquid.filters.jekyll.markdownify` | دالة |
| `ليكويد_فيلتيرس_جيكيل_نورماليز_وهيتيسباك` | `liquid.filters.jekyll.normalize_whitespace` | دالة |
| `ليكويد_فيلتيرس_جيكيل_وري_يسكاب` | `liquid.filters.jekyll.uri_escape` | دالة |
| `ليكويد_فيلتيرس_جيكيل_وهير_يكسب` | `liquid.filters.jekyll.where_exp` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_ألحق` | `liquid.filters.standard.append` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_اتر` | `liquid.filters.standard.attr` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_احذف` | `liquid.filters.standard.remove` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_احذف_أول` | `liquid.filters.standard.remove_first` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_افتراضي` | `liquid.filters.standard.default` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_بريبيند` | `liquid.filters.standard.prepend` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_تاريخ_ووقت` | `liquid.filters.standard.DateTime` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_ترونكات` | `liquid.filters.standard.truncate` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_ترونكاتيوردس` | `liquid.filters.standard.truncatewords` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_تيميس` | `liquid.filters.standard.times` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_ديفيديد_حسب` | `liquid.filters.standard.divided_by` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_رتّب` | `liquid.filters.standard.sort` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_رتّب_طبيعي` | `liquid.filters.standard.sort_natural` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_ريبلاك_أول` | `liquid.filters.standard.replace_first` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_ريجيكس_ريبلاك` | `liquid.filters.standard.regex_replace` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_زائد` | `liquid.filters.standard.plus` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_ستريب_نيولينيس` | `liquid.filters.standard.strip_newlines` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_ستريب_هتمل` | `liquid.filters.standard.strip_html` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_سيل` | `liquid.filters.standard.ceil` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_فلور` | `liquid.filters.standard.floor` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_قسّم` | `liquid.filters.standard.split` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_كومباكت` | `liquid.filters.standard.compact` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_ليكويد_تاريخ` | `liquid.filters.standard.liquid_date` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_ليكويد_شريحة` | `liquid.filters.standard.liquid_slice` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_ليكويد_طبّق` | `liquid.filters.standard.liquid_map` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_مودولو` | `liquid.filters.standard.modulo` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_ناقص` | `liquid.filters.standard.minus` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_نيولين_إلى_بر` | `liquid.filters.standard.newline_to_br` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_ورل_ديكود` | `liquid.filters.standard.url_decode` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_ورل_ينكود` | `liquid.filters.standard.url_encode` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_ونيق` | `liquid.filters.standard.uniq` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_وهير` | `liquid.filters.standard.where` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_يسكاب_ونك` | `liquid.filters.standard.escape_once` | دالة |
| `ليكويد_فيلتيرس_ستاندارد_يمبتي_أسقط` | `liquid.filters.standard.EmptyDrop` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_ديفيديد_حسب` | `liquid.filters.shopify.divided_by` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_راوند` | `liquid.filters.shopify.round` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_رتّب` | `liquid.filters.shopify.sort` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_ريجيكت` | `liquid.filters.shopify.reject` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_ستريب_هتمل` | `liquid.filters.shopify.strip_html` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_شوبيفي_اربط` | `liquid.filters.shopify.shopify_join` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_شوبيفي_ترونكاتيوردس` | `liquid.filters.shopify.shopify_truncatewords` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_شوبيفي_رستريب` | `liquid.filters.shopify.shopify_rstrip` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_شوبيفي_شريحة` | `liquid.filters.shopify.shopify_slice` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_شوبيفي_طبّق` | `liquid.filters.shopify.shopify_map` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_شوبيفي_لستريب` | `liquid.filters.shopify.shopify_lstrip` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_عند_ليست` | `liquid.filters.shopify.at_least` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_ليكويد_طبّق` | `liquid.filters.shopify.liquid_map` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_ليكويد_يحتوي` | `liquid.filters.shopify.liquid_contains` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_ليكويد_يكوال` | `liquid.filters.shopify.liquid_equal` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_نيولين_إلى_بر` | `liquid.filters.shopify.newline_to_br` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_ورل_ديكود` | `liquid.filters.shopify.url_decode` | دالة |
| `ليكويد_فيلتيرس_شوبيفي_وهير` | `liquid.filters.shopify.where` | دالة |
| `ليكويد_فيلتيرس_لات_بيند_لات_بيند` | `liquid.filters.late_bind.late_bind` | دالة |
| `ليكويد_فيلتيرس_ماناجير_صفّي_ماناجير` | `liquid.filters.manager.FilterManager` | دالة |
| `ليكويد_فيلتيرس_ماناجير_صفّي_ماناجير_حدّث_إلى_ينف` | `liquid.filters.manager.FilterManager.update_to_env` | دالة |
| `ليكويد_فيلتيرس_ماناجير_صفّي_ماناجير_ريجيستير` | `liquid.filters.manager.FilterManager.register` | دالة |
| `ليكويد_فيلتيرس_ماناجير_صفّي_ماناجير_لات_بيند` | `liquid.filters.manager.FilterManager.late_bind` | دالة |
| `ليكويد_فيلتيرس_ويلد_استدعاء` | `liquid.filters.wild.call` | دالة |
| `ليكويد_فيلتيرس_ويلد_يتش` | `liquid.filters.wild.each` | دالة |
| `ليكويد_فيلتيرس_ويلد_يفيلس` | `liquid.filters.wild.ifelse` | دالة |
| `ليكويد_ليكويد_ليكويد` | `liquid.liquid.Liquid` | دالة |
| `ليكويد_ليكويد_ليكويد_ريندير` | `liquid.liquid.Liquid.render` | دالة |
| `ليكويد_ليكويد_ليكويد_ريندير_اسينك` | `liquid.liquid.Liquid.render_async` | دالة |
| `ليكويد_ليكويد_ليكويد_فروم_ينف` | `liquid.liquid.Liquid.from_env` | دالة |
| `ليكويد_وتيلس_اطّلع_توكينس` | `liquid.utils.peek_tokens` | دالة |
| `ليكويد_وتيلس_بارس_تاج_ارجس` | `liquid.utils.parse_tag_args` | دالة |
| `ليكويد_يكستس_جيكيل_ليكويد_جيكيل_يكستينسيون` | `liquid.exts.jekyll.LiquidJekyllExtension` | دالة |
| `ليكويد_يكستس_ستاندارد_ليكويد_ستاندارد_يكستينسيون` | `liquid.exts.standard.LiquidStandardExtension` | دالة |
| `ليكويد_يكستس_ستاندارد_ليكويد_ستاندارد_يكستينسيون_صفّي_تدفق` | `liquid.exts.standard.LiquidStandardExtension.filter_stream` | دالة |
| `ليكويد_يكستس_شوبيفي_شوبيفي_كود_جينيراتور` | `liquid.exts.shopify.ShopifyCodeGenerator` | دالة |
| `ليكويد_يكستس_شوبيفي_شوبيفي_كود_جينيراتور_فيسيت_اسيجن` | `liquid.exts.shopify.ShopifyCodeGenerator.visit_Assign` | دالة |
| `ليكويد_يكستس_شوبيفي_شوبيفي_كود_جينيراتور_فيسيت_يف` | `liquid.exts.shopify.ShopifyCodeGenerator.visit_If` | دالة |
| `ليكويد_يكستس_شوبيفي_شوبيفي_كونتيكست` | `liquid.exts.shopify.shopify_context` | دالة |
| `ليكويد_يكستس_شوبيفي_شوبيفي_هاش` | `liquid.exts.shopify.ShopifyHash` | دالة |
| `ليكويد_يكستس_شوبيفي_ليكويد_شوبيفي_يكستينسيون` | `liquid.exts.shopify.LiquidShopifyExtension` | دالة |
| `ليكويد_يكستس_شوبيفي_ليكويد_شوبيفي_يكستينسيون_بريبروسيس` | `liquid.exts.shopify.LiquidShopifyExtension.preprocess` | دالة |
| `ليكويد_يكستس_شوبيفي_ليكويد_شوبيفي_يكستينسيون_صفّي_تدفق` | `liquid.exts.shopify.LiquidShopifyExtension.filter_stream` | دالة |
| `ليكويد_يكستس_صفّي_كولون_صفّي_كولون_يكستينسيون` | `liquid.exts.filter_colon.FilterColonExtension` | دالة |
| `ليكويد_يكستس_صفّي_كولون_صفّي_كولون_يكستينسيون_صفّي_تدفق` | `liquid.exts.filter_colon.FilterColonExtension.filter_stream` | دالة |
| `ليكويد_يكستس_فرونت_ماتير_فرونت_ماتير_يكستينسيون` | `liquid.exts.front_matter.FrontMatterExtension` | دالة |
| `ليكويد_يكستس_فرونت_ماتير_فرونت_ماتير_يكستينسيون_بريبروسيس` | `liquid.exts.front_matter.FrontMatterExtension.preprocess` | دالة |
| `ليكويد_يكستس_ويلد_ليكويد_ويلد_يكستينسيون` | `liquid.exts.wild.LiquidWildExtension` | دالة |
| `ليكويد_يكستس_يكست_ليكويد_يكستينسيون` | `liquid.exts.ext.LiquidExtension` | دالة |
| `ليكويد_يكستس_يكست_ليكويد_يكستينسيون_بارس` | `liquid.exts.ext.LiquidExtension.parse` | دالة |
| `ليكويد_يكستس_يكست_ليكويد_يكستينسيون_بريبروسيس` | `liquid.exts.ext.LiquidExtension.preprocess` | دالة |
| `ليكويد_تاجس_ستاندارد_TOKEN_BLOCK_END` | `liquid.tags.standard.TOKEN_BLOCK_END` | ثابت |
| `ليكويد_تاجس_ستاندارد_TOKEN_COLON` | `liquid.tags.standard.TOKEN_COLON` | ثابت |
| `ليكويد_تاجس_ستاندارد_TOKEN_نص` | `liquid.tags.standard.TOKEN_STRING` | ثابت |
| `ليكويد_تاجس_ستاندارد_TYPE_تشيكينج` | `liquid.tags.standard.TYPE_CHECKING` | ثابت |
| `ليكويد_تاجس_ماناجير_TYPE_تشيكينج` | `liquid.tags.manager.TYPE_CHECKING` | ثابت |
| `ليكويد_تاجس_ماناجير_ينكودينج_ID` | `liquid.tags.manager.ENCODING_ID` | ثابت |
| `ليكويد_تاجس_ويلد_TOKEN_BLOCK_END` | `liquid.tags.wild.TOKEN_BLOCK_END` | ثابت |
| `ليكويد_تاجس_ويلد_TYPE_تشيكينج` | `liquid.tags.wild.TYPE_CHECKING` | ثابت |
| `ليكويد_ديفاولتس_FROM_FILE` | `liquid.defaults.FROM_FILE` | ثابت |
| `ليكويد_ديفاولتس_FRONT_ماتير_LANG` | `liquid.defaults.FRONT_MATTER_LANG` | ثابت |
| `ليكويد_ديفاولتس_MODE` | `liquid.defaults.MODE` | ثابت |
| `ليكويد_ديفاولتس_TYPE_تشيكينج` | `liquid.defaults.TYPE_CHECKING` | ثابت |
| `ليكويد_ديفاولتس_صفّي_WITH_COLON` | `liquid.defaults.FILTER_WITH_COLON` | ثابت |
| `ليكويد_ديفاولتس_فيلتيرس_AS_جلوبالس` | `liquid.defaults.FILTERS_AS_GLOBALS` | ثابت |
| `ليكويد_فيلتيرس_جيكيل_TYPE_تشيكينج` | `liquid.filters.jekyll.TYPE_CHECKING` | ثابت |
| `ليكويد_فيلتيرس_شوبيفي_ROUND_HALF_UP` | `liquid.filters.shopify.ROUND_HALF_UP` | ثابت |
| `ليكويد_فيلتيرس_ماناجير_TYPE_تشيكينج` | `liquid.filters.manager.TYPE_CHECKING` | ثابت |
| `ليكويد_فيلتيرس_ويلد_TYPE_تشيكينج` | `liquid.filters.wild.TYPE_CHECKING` | ثابت |
| `ليكويد_وتيلس_TOKEN_NAME` | `liquid.utils.TOKEN_NAME` | ثابت |
| `ليكويد_وتيلس_TOKEN_ينتيجير` | `liquid.utils.TOKEN_INTEGER` | ثابت |
| `ليكويد_وتيلس_TYPE_تشيكينج` | `liquid.utils.TYPE_CHECKING` | ثابت |
| `ليكويد_يكستس_ستاندارد_TOKEN_ADD` | `liquid.exts.standard.TOKEN_ADD` | ثابت |
| `ليكويد_يكستس_ستاندارد_TOKEN_COMMA` | `liquid.exts.standard.TOKEN_COMMA` | ثابت |
| `ليكويد_يكستس_ستاندارد_TOKEN_DOT` | `liquid.exts.standard.TOKEN_DOT` | ثابت |
| `ليكويد_يكستس_ستاندارد_TOKEN_NAME` | `liquid.exts.standard.TOKEN_NAME` | ثابت |
| `ليكويد_يكستس_ستاندارد_TOKEN_ربارين` | `liquid.exts.standard.TOKEN_RPAREN` | ثابت |
| `ليكويد_يكستس_ستاندارد_TOKEN_لبارين` | `liquid.exts.standard.TOKEN_LPAREN` | ثابت |
| `ليكويد_يكستس_ستاندارد_TOKEN_ينتيجير` | `liquid.exts.standard.TOKEN_INTEGER` | ثابت |
| `ليكويد_يكستس_ستاندارد_TYPE_تشيكينج` | `liquid.exts.standard.TYPE_CHECKING` | ثابت |
| `ليكويد_يكستس_شوبيفي_TOKEN_NAME` | `liquid.exts.shopify.TOKEN_NAME` | ثابت |
| `ليكويد_يكستس_شوبيفي_كارياج_ريتورن` | `liquid.exts.shopify.CARRIAGE_RETURN` | ثابت |
| `ليكويد_يكستس_شوبيفي_ينكودينج_ID` | `liquid.exts.shopify.ENCODING_ID` | ثابت |
| `ليكويد_يكستس_صفّي_كولون_TOKEN_BLOCK_END` | `liquid.exts.filter_colon.TOKEN_BLOCK_END` | ثابت |
| `ليكويد_يكستس_صفّي_كولون_TOKEN_COLON` | `liquid.exts.filter_colon.TOKEN_COLON` | ثابت |
| `ليكويد_يكستس_صفّي_كولون_TOKEN_NAME` | `liquid.exts.filter_colon.TOKEN_NAME` | ثابت |
| `ليكويد_يكستس_صفّي_كولون_TOKEN_PIPE` | `liquid.exts.filter_colon.TOKEN_PIPE` | ثابت |
| `ليكويد_يكستس_صفّي_كولون_TOKEN_اسيجن` | `liquid.exts.filter_colon.TOKEN_ASSIGN` | ثابت |
| `ليكويد_يكستس_صفّي_كولون_TOKEN_ربارين` | `liquid.exts.filter_colon.TOKEN_RPAREN` | ثابت |
| `ليكويد_يكستس_صفّي_كولون_TOKEN_فاريابل_END` | `liquid.exts.filter_colon.TOKEN_VARIABLE_END` | ثابت |
| `ليكويد_يكستس_صفّي_كولون_TOKEN_لبارين` | `liquid.exts.filter_colon.TOKEN_LPAREN` | ثابت |
| `ليكويد_يكستس_صفّي_كولون_TYPE_تشيكينج` | `liquid.exts.filter_colon.TYPE_CHECKING` | ثابت |
| `ليكويد_يكستس_فرونت_ماتير_FRONT_ماتير_LANG` | `liquid.exts.front_matter.FRONT_MATTER_LANG` | ثابت |
| `ليكويد_يكستس_فرونت_ماتير_TYPE_تشيكينج` | `liquid.exts.front_matter.TYPE_CHECKING` | ثابت |
| `ليكويد_يكستس_يكست_TYPE_تشيكينج` | `liquid.exts.ext.TYPE_CHECKING` | ثابت |
| `ليكويد_يكستس_يكست_ينكودينج_ID` | `liquid.exts.ext.ENCODING_ID` | ثابت |
