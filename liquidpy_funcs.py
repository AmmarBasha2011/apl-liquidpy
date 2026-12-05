"""مولّد تلقائياً — مكتبة liquidpy لـ APL.

مكتبة liquid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية liquid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIQUIDPY_FUNCS = {
    "ليكويد_باتشينج_باتش_جينجا": "liquid.patching.patch_jinja",
    "ليكويد_باتشينج_بارس_فور": "liquid.patching.parse_for",
    "ليكويد_باتشينج_بارس_يف": "liquid.patching.parse_if",
    "ليكويد_باتشينج_دورة": "liquid.patching.cycle",
    "ليكويد_باتشينج_ونباتش_جينجا": "liquid.patching.unpatch_jinja",
    "ليكويد_تاجس_جيكيل_تضمين_ريلاتيف": "liquid.tags.jekyll.include_relative",
    "ليكويد_تاجس_ستاندارد_اسيجن": "liquid.tags.standard.assign",
    "ليكويد_تاجس_ستاندارد_تابليرو": "liquid.tags.standard.tablerow",
    "ليكويد_تاجس_ستاندارد_دورة": "liquid.tags.standard.cycle",
    "ليكويد_تاجس_ستاندارد_ديكريمينت": "liquid.tags.standard.decrement",
    "ليكويد_تاجس_ستاندارد_كابتور": "liquid.tags.standard.capture",
    "ليكويد_تاجس_ستاندارد_كاس": "liquid.tags.standard.case",
    "ليكويد_تاجس_ستاندارد_كومينت": "liquid.tags.standard.comment",
    "ليكويد_تاجس_ستاندارد_ونليس": "liquid.tags.standard.unless",
    "ليكويد_تاجس_ستاندارد_ينكريمينت": "liquid.tags.standard.increment",
    "ليكويد_تاجس_ستاندارد_ينلين_كومينت": "liquid.tags.standard.inline_comment",
    "ليكويد_تاجس_شوبيفي_تابليرو": "liquid.tags.shopify.tablerow",
    "ليكويد_تاجس_ماناجير_تاج_ماناجير": "liquid.tags.manager.TagManager",
    "ليكويد_تاجس_ماناجير_تاج_ماناجير_بارس": "liquid.tags.manager.TagManager.parse",
    "ليكويد_تاجس_ماناجير_تاج_ماناجير_ريجيستير": "liquid.tags.manager.TagManager.register",
    "ليكويد_تاجس_ماناجير_ديكود_راو": "liquid.tags.manager.decode_raw",
    "ليكويد_تاجس_ويلد_ادفيلتير": "liquid.tags.wild.addfilter",
    "ليكويد_تاجس_ويلد_بيثون": "liquid.tags.wild.python",
    "ليكويد_تاجس_ويلد_فروم": "liquid.tags.wild.from_",
    "ليكويد_تاجس_ويلد_يمبورت": "liquid.tags.wild.import_",
    "ليكويد_فيلتيرس_جيكيل_ابسولوت_ورل": "liquid.filters.jekyll.absolute_url",
    "ليكويد_فيلتيرس_جيكيل_اري_إلى_سينتينك_نص": "liquid.filters.jekyll.array_to_sentence_string",
    "ليكويد_فيلتيرس_جيكيل_تاريخ_إلى_كسملستشيما": "liquid.filters.jekyll.date_to_xmlschema",
    "ليكويد_فيلتيرس_جيكيل_جد": "liquid.filters.jekyll.find",
    "ليكويد_فيلتيرس_جيكيل_جد_يكسب": "liquid.filters.jekyll.find_exp",
    "ليكويد_فيلتيرس_جيكيل_جسونيفي": "liquid.filters.jekyll.jsonify",
    "ليكويد_فيلتيرس_جيكيل_جمّع_حسب_يكسبر": "liquid.filters.jekyll.group_by_expr",
    "ليكويد_فيلتيرس_جيكيل_جيكيل_رتّب": "liquid.filters.jekyll.jekyll_sort",
    "ليكويد_فيلتيرس_جيكيل_جيكيل_سلوجيفي": "liquid.filters.jekyll.jekyll_slugify",
    "ليكويد_فيلتيرس_جيكيل_رقم_من_كلمات": "liquid.filters.jekyll.number_of_words",
    "ليكويد_فيلتيرس_جيكيل_ريلاتيف_ورل": "liquid.filters.jekyll.relative_url",
    "ليكويد_فيلتيرس_جيكيل_عينة": "liquid.filters.jekyll.sample",
    "ليكويد_فيلتيرس_جيكيل_كجي_يسكاب": "liquid.filters.jekyll.cgi_escape",
    "ليكويد_فيلتيرس_جيكيل_كسمل_يسكاب": "liquid.filters.jekyll.xml_escape",
    "ليكويد_فيلتيرس_جيكيل_ماركدونيفي": "liquid.filters.jekyll.markdownify",
    "ليكويد_فيلتيرس_جيكيل_نورماليز_وهيتيسباك": "liquid.filters.jekyll.normalize_whitespace",
    "ليكويد_فيلتيرس_جيكيل_وري_يسكاب": "liquid.filters.jekyll.uri_escape",
    "ليكويد_فيلتيرس_جيكيل_وهير_يكسب": "liquid.filters.jekyll.where_exp",
    "ليكويد_فيلتيرس_ستاندارد_ألحق": "liquid.filters.standard.append",
    "ليكويد_فيلتيرس_ستاندارد_اتر": "liquid.filters.standard.attr",
    "ليكويد_فيلتيرس_ستاندارد_احذف": "liquid.filters.standard.remove",
    "ليكويد_فيلتيرس_ستاندارد_احذف_أول": "liquid.filters.standard.remove_first",
    "ليكويد_فيلتيرس_ستاندارد_افتراضي": "liquid.filters.standard.default",
    "ليكويد_فيلتيرس_ستاندارد_بريبيند": "liquid.filters.standard.prepend",
    "ليكويد_فيلتيرس_ستاندارد_تاريخ_ووقت": "liquid.filters.standard.DateTime",
    "ليكويد_فيلتيرس_ستاندارد_ترونكات": "liquid.filters.standard.truncate",
    "ليكويد_فيلتيرس_ستاندارد_ترونكاتيوردس": "liquid.filters.standard.truncatewords",
    "ليكويد_فيلتيرس_ستاندارد_تيميس": "liquid.filters.standard.times",
    "ليكويد_فيلتيرس_ستاندارد_ديفيديد_حسب": "liquid.filters.standard.divided_by",
    "ليكويد_فيلتيرس_ستاندارد_رتّب": "liquid.filters.standard.sort",
    "ليكويد_فيلتيرس_ستاندارد_رتّب_طبيعي": "liquid.filters.standard.sort_natural",
    "ليكويد_فيلتيرس_ستاندارد_ريبلاك_أول": "liquid.filters.standard.replace_first",
    "ليكويد_فيلتيرس_ستاندارد_ريجيكس_ريبلاك": "liquid.filters.standard.regex_replace",
    "ليكويد_فيلتيرس_ستاندارد_زائد": "liquid.filters.standard.plus",
    "ليكويد_فيلتيرس_ستاندارد_ستريب_نيولينيس": "liquid.filters.standard.strip_newlines",
    "ليكويد_فيلتيرس_ستاندارد_ستريب_هتمل": "liquid.filters.standard.strip_html",
    "ليكويد_فيلتيرس_ستاندارد_سيل": "liquid.filters.standard.ceil",
    "ليكويد_فيلتيرس_ستاندارد_فلور": "liquid.filters.standard.floor",
    "ليكويد_فيلتيرس_ستاندارد_قسّم": "liquid.filters.standard.split",
    "ليكويد_فيلتيرس_ستاندارد_كومباكت": "liquid.filters.standard.compact",
    "ليكويد_فيلتيرس_ستاندارد_ليكويد_تاريخ": "liquid.filters.standard.liquid_date",
    "ليكويد_فيلتيرس_ستاندارد_ليكويد_شريحة": "liquid.filters.standard.liquid_slice",
    "ليكويد_فيلتيرس_ستاندارد_ليكويد_طبّق": "liquid.filters.standard.liquid_map",
    "ليكويد_فيلتيرس_ستاندارد_مودولو": "liquid.filters.standard.modulo",
    "ليكويد_فيلتيرس_ستاندارد_ناقص": "liquid.filters.standard.minus",
    "ليكويد_فيلتيرس_ستاندارد_نيولين_إلى_بر": "liquid.filters.standard.newline_to_br",
    "ليكويد_فيلتيرس_ستاندارد_ورل_ديكود": "liquid.filters.standard.url_decode",
    "ليكويد_فيلتيرس_ستاندارد_ورل_ينكود": "liquid.filters.standard.url_encode",
    "ليكويد_فيلتيرس_ستاندارد_ونيق": "liquid.filters.standard.uniq",
    "ليكويد_فيلتيرس_ستاندارد_وهير": "liquid.filters.standard.where",
    "ليكويد_فيلتيرس_ستاندارد_يسكاب_ونك": "liquid.filters.standard.escape_once",
    "ليكويد_فيلتيرس_ستاندارد_يمبتي_أسقط": "liquid.filters.standard.EmptyDrop",
    "ليكويد_فيلتيرس_شوبيفي_ديفيديد_حسب": "liquid.filters.shopify.divided_by",
    "ليكويد_فيلتيرس_شوبيفي_راوند": "liquid.filters.shopify.round",
    "ليكويد_فيلتيرس_شوبيفي_رتّب": "liquid.filters.shopify.sort",
    "ليكويد_فيلتيرس_شوبيفي_ريجيكت": "liquid.filters.shopify.reject",
    "ليكويد_فيلتيرس_شوبيفي_ستريب_هتمل": "liquid.filters.shopify.strip_html",
    "ليكويد_فيلتيرس_شوبيفي_شوبيفي_اربط": "liquid.filters.shopify.shopify_join",
    "ليكويد_فيلتيرس_شوبيفي_شوبيفي_ترونكاتيوردس": "liquid.filters.shopify.shopify_truncatewords",
    "ليكويد_فيلتيرس_شوبيفي_شوبيفي_رستريب": "liquid.filters.shopify.shopify_rstrip",
    "ليكويد_فيلتيرس_شوبيفي_شوبيفي_شريحة": "liquid.filters.shopify.shopify_slice",
    "ليكويد_فيلتيرس_شوبيفي_شوبيفي_طبّق": "liquid.filters.shopify.shopify_map",
    "ليكويد_فيلتيرس_شوبيفي_شوبيفي_لستريب": "liquid.filters.shopify.shopify_lstrip",
    "ليكويد_فيلتيرس_شوبيفي_عند_ليست": "liquid.filters.shopify.at_least",
    "ليكويد_فيلتيرس_شوبيفي_ليكويد_طبّق": "liquid.filters.shopify.liquid_map",
    "ليكويد_فيلتيرس_شوبيفي_ليكويد_يحتوي": "liquid.filters.shopify.liquid_contains",
    "ليكويد_فيلتيرس_شوبيفي_ليكويد_يكوال": "liquid.filters.shopify.liquid_equal",
    "ليكويد_فيلتيرس_شوبيفي_نيولين_إلى_بر": "liquid.filters.shopify.newline_to_br",
    "ليكويد_فيلتيرس_شوبيفي_ورل_ديكود": "liquid.filters.shopify.url_decode",
    "ليكويد_فيلتيرس_شوبيفي_وهير": "liquid.filters.shopify.where",
    "ليكويد_فيلتيرس_لات_بيند_لات_بيند": "liquid.filters.late_bind.late_bind",
    "ليكويد_فيلتيرس_ماناجير_صفّي_ماناجير": "liquid.filters.manager.FilterManager",
    "ليكويد_فيلتيرس_ماناجير_صفّي_ماناجير_حدّث_إلى_ينف": "liquid.filters.manager.FilterManager.update_to_env",
    "ليكويد_فيلتيرس_ماناجير_صفّي_ماناجير_ريجيستير": "liquid.filters.manager.FilterManager.register",
    "ليكويد_فيلتيرس_ماناجير_صفّي_ماناجير_لات_بيند": "liquid.filters.manager.FilterManager.late_bind",
    "ليكويد_فيلتيرس_ويلد_استدعاء": "liquid.filters.wild.call",
    "ليكويد_فيلتيرس_ويلد_يتش": "liquid.filters.wild.each",
    "ليكويد_فيلتيرس_ويلد_يفيلس": "liquid.filters.wild.ifelse",
    "ليكويد_ليكويد_ليكويد": "liquid.liquid.Liquid",
    "ليكويد_ليكويد_ليكويد_ريندير": "liquid.liquid.Liquid.render",
    "ليكويد_ليكويد_ليكويد_ريندير_اسينك": "liquid.liquid.Liquid.render_async",
    "ليكويد_ليكويد_ليكويد_فروم_ينف": "liquid.liquid.Liquid.from_env",
    "ليكويد_وتيلس_اطّلع_توكينس": "liquid.utils.peek_tokens",
    "ليكويد_وتيلس_بارس_تاج_ارجس": "liquid.utils.parse_tag_args",
    "ليكويد_يكستس_جيكيل_ليكويد_جيكيل_يكستينسيون": "liquid.exts.jekyll.LiquidJekyllExtension",
    "ليكويد_يكستس_ستاندارد_ليكويد_ستاندارد_يكستينسيون": "liquid.exts.standard.LiquidStandardExtension",
    "ليكويد_يكستس_ستاندارد_ليكويد_ستاندارد_يكستينسيون_صفّي_تدفق": "liquid.exts.standard.LiquidStandardExtension.filter_stream",
    "ليكويد_يكستس_شوبيفي_شوبيفي_كود_جينيراتور": "liquid.exts.shopify.ShopifyCodeGenerator",
    "ليكويد_يكستس_شوبيفي_شوبيفي_كود_جينيراتور_فيسيت_اسيجن": "liquid.exts.shopify.ShopifyCodeGenerator.visit_Assign",
    "ليكويد_يكستس_شوبيفي_شوبيفي_كود_جينيراتور_فيسيت_يف": "liquid.exts.shopify.ShopifyCodeGenerator.visit_If",
    "ليكويد_يكستس_شوبيفي_شوبيفي_كونتيكست": "liquid.exts.shopify.shopify_context",
    "ليكويد_يكستس_شوبيفي_شوبيفي_هاش": "liquid.exts.shopify.ShopifyHash",
    "ليكويد_يكستس_شوبيفي_ليكويد_شوبيفي_يكستينسيون": "liquid.exts.shopify.LiquidShopifyExtension",
    "ليكويد_يكستس_شوبيفي_ليكويد_شوبيفي_يكستينسيون_بريبروسيس": "liquid.exts.shopify.LiquidShopifyExtension.preprocess",
    "ليكويد_يكستس_شوبيفي_ليكويد_شوبيفي_يكستينسيون_صفّي_تدفق": "liquid.exts.shopify.LiquidShopifyExtension.filter_stream",
    "ليكويد_يكستس_صفّي_كولون_صفّي_كولون_يكستينسيون": "liquid.exts.filter_colon.FilterColonExtension",
    "ليكويد_يكستس_صفّي_كولون_صفّي_كولون_يكستينسيون_صفّي_تدفق": "liquid.exts.filter_colon.FilterColonExtension.filter_stream",
    "ليكويد_يكستس_فرونت_ماتير_فرونت_ماتير_يكستينسيون": "liquid.exts.front_matter.FrontMatterExtension",
    "ليكويد_يكستس_فرونت_ماتير_فرونت_ماتير_يكستينسيون_بريبروسيس": "liquid.exts.front_matter.FrontMatterExtension.preprocess",
    "ليكويد_يكستس_ويلد_ليكويد_ويلد_يكستينسيون": "liquid.exts.wild.LiquidWildExtension",
    "ليكويد_يكستس_يكست_ليكويد_يكستينسيون": "liquid.exts.ext.LiquidExtension",
    "ليكويد_يكستس_يكست_ليكويد_يكستينسيون_بارس": "liquid.exts.ext.LiquidExtension.parse",
    "ليكويد_يكستس_يكست_ليكويد_يكستينسيون_بريبروسيس": "liquid.exts.ext.LiquidExtension.preprocess",
}

LIQUIDPY_CONSTS = {
    "ليكويد_تاجس_ستاندارد_TOKEN_BLOCK_END": "liquid.tags.standard.TOKEN_BLOCK_END",
    "ليكويد_تاجس_ستاندارد_TOKEN_COLON": "liquid.tags.standard.TOKEN_COLON",
    "ليكويد_تاجس_ستاندارد_TOKEN_نص": "liquid.tags.standard.TOKEN_STRING",
    "ليكويد_تاجس_ستاندارد_TYPE_تشيكينج": "liquid.tags.standard.TYPE_CHECKING",
    "ليكويد_تاجس_ماناجير_TYPE_تشيكينج": "liquid.tags.manager.TYPE_CHECKING",
    "ليكويد_تاجس_ماناجير_ينكودينج_ID": "liquid.tags.manager.ENCODING_ID",
    "ليكويد_تاجس_ويلد_TOKEN_BLOCK_END": "liquid.tags.wild.TOKEN_BLOCK_END",
    "ليكويد_تاجس_ويلد_TYPE_تشيكينج": "liquid.tags.wild.TYPE_CHECKING",
    "ليكويد_ديفاولتس_FROM_FILE": "liquid.defaults.FROM_FILE",
    "ليكويد_ديفاولتس_FRONT_ماتير_LANG": "liquid.defaults.FRONT_MATTER_LANG",
    "ليكويد_ديفاولتس_MODE": "liquid.defaults.MODE",
    "ليكويد_ديفاولتس_TYPE_تشيكينج": "liquid.defaults.TYPE_CHECKING",
    "ليكويد_ديفاولتس_صفّي_WITH_COLON": "liquid.defaults.FILTER_WITH_COLON",
    "ليكويد_ديفاولتس_فيلتيرس_AS_جلوبالس": "liquid.defaults.FILTERS_AS_GLOBALS",
    "ليكويد_فيلتيرس_جيكيل_TYPE_تشيكينج": "liquid.filters.jekyll.TYPE_CHECKING",
    "ليكويد_فيلتيرس_شوبيفي_ROUND_HALF_UP": "liquid.filters.shopify.ROUND_HALF_UP",
    "ليكويد_فيلتيرس_ماناجير_TYPE_تشيكينج": "liquid.filters.manager.TYPE_CHECKING",
    "ليكويد_فيلتيرس_ويلد_TYPE_تشيكينج": "liquid.filters.wild.TYPE_CHECKING",
    "ليكويد_وتيلس_TOKEN_NAME": "liquid.utils.TOKEN_NAME",
    "ليكويد_وتيلس_TOKEN_ينتيجير": "liquid.utils.TOKEN_INTEGER",
    "ليكويد_وتيلس_TYPE_تشيكينج": "liquid.utils.TYPE_CHECKING",
    "ليكويد_يكستس_ستاندارد_TOKEN_ADD": "liquid.exts.standard.TOKEN_ADD",
    "ليكويد_يكستس_ستاندارد_TOKEN_COMMA": "liquid.exts.standard.TOKEN_COMMA",
    "ليكويد_يكستس_ستاندارد_TOKEN_DOT": "liquid.exts.standard.TOKEN_DOT",
    "ليكويد_يكستس_ستاندارد_TOKEN_NAME": "liquid.exts.standard.TOKEN_NAME",
    "ليكويد_يكستس_ستاندارد_TOKEN_ربارين": "liquid.exts.standard.TOKEN_RPAREN",
    "ليكويد_يكستس_ستاندارد_TOKEN_لبارين": "liquid.exts.standard.TOKEN_LPAREN",
    "ليكويد_يكستس_ستاندارد_TOKEN_ينتيجير": "liquid.exts.standard.TOKEN_INTEGER",
    "ليكويد_يكستس_ستاندارد_TYPE_تشيكينج": "liquid.exts.standard.TYPE_CHECKING",
    "ليكويد_يكستس_شوبيفي_TOKEN_NAME": "liquid.exts.shopify.TOKEN_NAME",
    "ليكويد_يكستس_شوبيفي_كارياج_ريتورن": "liquid.exts.shopify.CARRIAGE_RETURN",
    "ليكويد_يكستس_شوبيفي_ينكودينج_ID": "liquid.exts.shopify.ENCODING_ID",
    "ليكويد_يكستس_صفّي_كولون_TOKEN_BLOCK_END": "liquid.exts.filter_colon.TOKEN_BLOCK_END",
    "ليكويد_يكستس_صفّي_كولون_TOKEN_COLON": "liquid.exts.filter_colon.TOKEN_COLON",
    "ليكويد_يكستس_صفّي_كولون_TOKEN_NAME": "liquid.exts.filter_colon.TOKEN_NAME",
    "ليكويد_يكستس_صفّي_كولون_TOKEN_PIPE": "liquid.exts.filter_colon.TOKEN_PIPE",
    "ليكويد_يكستس_صفّي_كولون_TOKEN_اسيجن": "liquid.exts.filter_colon.TOKEN_ASSIGN",
    "ليكويد_يكستس_صفّي_كولون_TOKEN_ربارين": "liquid.exts.filter_colon.TOKEN_RPAREN",
    "ليكويد_يكستس_صفّي_كولون_TOKEN_فاريابل_END": "liquid.exts.filter_colon.TOKEN_VARIABLE_END",
    "ليكويد_يكستس_صفّي_كولون_TOKEN_لبارين": "liquid.exts.filter_colon.TOKEN_LPAREN",
    "ليكويد_يكستس_صفّي_كولون_TYPE_تشيكينج": "liquid.exts.filter_colon.TYPE_CHECKING",
    "ليكويد_يكستس_فرونت_ماتير_FRONT_ماتير_LANG": "liquid.exts.front_matter.FRONT_MATTER_LANG",
    "ليكويد_يكستس_فرونت_ماتير_TYPE_تشيكينج": "liquid.exts.front_matter.TYPE_CHECKING",
    "ليكويد_يكستس_يكست_TYPE_تشيكينج": "liquid.exts.ext.TYPE_CHECKING",
    "ليكويد_يكستس_يكست_ينكودينج_ID": "liquid.exts.ext.ENCODING_ID",
}

IMPORT_MODULES = ['liquid', 'liquid.defaults', 'liquid.exts.ext', 'liquid.exts.filter_colon', 'liquid.exts.front_matter', 'liquid.exts.jekyll', 'liquid.exts.shopify', 'liquid.exts.standard', 'liquid.exts.wild', 'liquid.filters.jekyll', 'liquid.filters.late_bind', 'liquid.filters.manager', 'liquid.filters.shopify', 'liquid.filters.standard', 'liquid.filters.wild', 'liquid.liquid', 'liquid.patching', 'liquid.tags.jekyll', 'liquid.tags.manager', 'liquid.tags.shopify', 'liquid.tags.standard', 'liquid.tags.wild', 'liquid.utils']
IMPORT_CHECK = r"(?<![\w.])(?:liquid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIQUIDPY_HELP = [
    "# liquidpy - مكتبة liquid للغة APL",
]

_LIQUIDPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _liquidpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIQUIDPY_CONSTS:
        return LIQUIDPY_CONSTS[word]
    if word in LIQUIDPY_FUNCS:
        return LIQUIDPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIQUIDPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIQUIDPY_TOKEN.sub(_liquidpy_replace, text)
